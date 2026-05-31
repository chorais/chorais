"""X.8.2.E — Precedence Evaluator canonicalization.

Defines the canonical precedence evaluator as the third evaluator in the
X.8.2.B pipeline ordering.

Responsibilities:
- deterministic conflict resolution across candidate entries
- precedence rank, source, workspace, trust, version, and federation ordering
- deterministic tie-breaking
- single-winner enforcement
- transformed subject emission with selected winner
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, ClassVar, Mapping

from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
    EvaluatorSubject,
)


class PrecedenceSourceType(str, Enum):
    WORKSPACE = "workspace"
    STDLIB = "stdlib"
    PLUGIN = "plugin"
    REMOTE = "remote"


_TRUST_RANK: dict[str, int] = {
    "unknown": 0,
    "untrusted": 1,
    "guest": 2,
    "external": 3,
    "partner": 4,
    "authorized": 5,
    "trusted": 6,
    "high_trust": 7,
}


@dataclass(frozen=True, slots=True)
class PrecedencePolicy:
    """Static precedence ordering and validation configuration."""

    source_priority: Mapping[str, int] = field(
        default_factory=lambda: {
            PrecedenceSourceType.WORKSPACE.value: 0,
            PrecedenceSourceType.STDLIB.value: 1,
            PrecedenceSourceType.PLUGIN.value: 2,
            PrecedenceSourceType.REMOTE.value: 3,
        }
    )
    rank_min: int = 0
    rank_max: int = 1024


@dataclass(frozen=True, slots=True)
class _Candidate:
    raw: Mapping[str, Any]
    name: str
    provenance_id: str
    run_id: str
    precedence_rank: int
    source_type: str
    workspace_id: str
    provenance_chain: tuple[str, ...]
    trust_level: str
    version: str
    federation_rank: int
    federation_scope: str


class PrecedenceEvaluator(BaseEvaluator):
    """Canonical precedence evaluator (X.8.2.E)."""

    evaluator_name: ClassVar[str] = "precedence"

    def __init__(self, *, policy: PrecedencePolicy | None = None) -> None:
        self._policy = policy or PrecedencePolicy()

    def evaluate(
        self,
        *,
        subject: EvaluatorSubject,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        diagnostics: list[EvaluatorDiagnostic] = []

        precedence = self._as_map(metadata.metadata_extensions.get("precedence_contract"))
        if not precedence:
            diagnostics.append(
                self._diag(
                    code="X7P01",
                    severity=EvaluatorSeverity.ERROR,
                    message="Missing precedence_contract metadata",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        malformed = self._validate_contract_shape(precedence, subject)
        diagnostics.extend(malformed)
        if malformed:
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        candidates_raw, candidate_err = self._extract_candidates(subject)
        if candidate_err is not None:
            diagnostics.append(candidate_err)
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        normalized_candidates: list[_Candidate] = []
        for idx, item in enumerate(candidates_raw):
            candidate, candidate_diag = self._normalize_candidate(
                raw=item,
                subject=subject,
                metadata=metadata,
                precedence=precedence,
                index=idx,
            )
            if candidate_diag is not None:
                diagnostics.append(candidate_diag)
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))
            normalized_candidates.append(candidate)

        if not normalized_candidates:
            diagnostics.append(
                self._diag(
                    code="X7P03",
                    severity=EvaluatorSeverity.BLOCK,
                    message="No precedence candidates available after normalization",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        allow_cross_workspace = bool(precedence.get("allow_cross_workspace", False))
        federation_rules = self._as_map(precedence.get("federated_precedence_rules"))
        allow_remote_override = bool(federation_rules.get("allow_remote_override", False))

        ordered = sorted(
            normalized_candidates,
            key=lambda c: self._sort_key(c, context=context, precedence=precedence),
        )

        if len(ordered) > 1:
            top = ordered[0]
            second = ordered[1]
            top_primary = self._primary_key(top, context=context, precedence=precedence)
            second_primary = self._primary_key(second, context=context, precedence=precedence)
            if top_primary == second_primary:
                diagnostics.append(
                    self._diag(
                        code="X7P80",
                        severity=EvaluatorSeverity.INFO,
                        message="Deterministic tie-break applied",
                        subject=subject,
                        details={
                            "winner": top.name,
                            "runner_up": second.name,
                        },
                    )
                )

            if self._sort_key(top, context=context, precedence=precedence) == self._sort_key(
                second,
                context=context,
                precedence=precedence,
            ):
                diagnostics.append(
                    self._diag(
                        code="X7P20",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Ambiguous precedence: deterministic single winner cannot be derived",
                        subject=subject,
                        details={"entries": [top.name, second.name]},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        winner = ordered[0]

        if context.workspace_id and not allow_cross_workspace:
            if winner.workspace_id and winner.workspace_id != context.workspace_id:
                has_workspace_match = any(c.workspace_id == context.workspace_id for c in ordered)
                if has_workspace_match:
                    diagnostics.append(
                        self._diag(
                            code="X7P30",
                            severity=EvaluatorSeverity.BLOCK,
                            message="Cross-workspace precedence violation",
                            subject=subject,
                            details={
                                "winner_workspace": winner.workspace_id,
                                "request_workspace": context.workspace_id,
                            },
                        )
                    )
                    return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if winner.source_type == PrecedenceSourceType.REMOTE.value and not allow_remote_override:
            has_local = any(c.source_type != PrecedenceSourceType.REMOTE.value for c in ordered)
            if has_local:
                diagnostics.append(
                    self._diag(
                        code="X7P40",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Remote entry cannot outrank local entries under federated precedence rules",
                        subject=subject,
                        details={"winner": winner.name},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        transformed = self._transform_subject(subject, winner, ordered)

        diagnostics.append(
            self._diag(
                code="X7P90",
                severity=EvaluatorSeverity.INFO,
                message="Deterministic precedence selection completed",
                subject=subject,
                details={
                    "winner": winner.name,
                    "source_type": winner.source_type,
                    "precedence_rank": winner.precedence_rank,
                    "candidate_count": len(ordered),
                },
            )
        )

        return EvaluatorResult(
            allowed=True,
            diagnostics=tuple(diagnostics),
            transformed_subject=transformed,
        )

    def _sort_key(
        self,
        candidate: _Candidate,
        *,
        context: EvaluatorContext,
        precedence: Mapping[str, Any],
    ) -> tuple[Any, ...]:
        source_priority = self._source_priority(precedence).get(candidate.source_type, 99)
        workspace_priority = 0
        if context.workspace_id:
            workspace_priority = 0 if candidate.workspace_id == context.workspace_id else 1
        trust_priority = -self._trust_rank(candidate.trust_level)
        version_priority = self._version_priority(candidate.version)
        federation_priority = candidate.federation_rank

        # Final deterministic tie-breakers.
        return (
            candidate.precedence_rank,
            source_priority,
            workspace_priority,
            trust_priority,
            version_priority,
            federation_priority,
            candidate.name,
            candidate.provenance_id,
            candidate.run_id,
        )

    def _primary_key(
        self,
        candidate: _Candidate,
        *,
        context: EvaluatorContext,
        precedence: Mapping[str, Any],
    ) -> tuple[Any, ...]:
        source_priority = self._source_priority(precedence).get(candidate.source_type, 99)
        workspace_priority = 0
        if context.workspace_id:
            workspace_priority = 0 if candidate.workspace_id == context.workspace_id else 1
        return (
            candidate.precedence_rank,
            source_priority,
            workspace_priority,
            -self._trust_rank(candidate.trust_level),
            self._version_priority(candidate.version),
            candidate.federation_rank,
        )

    def _normalize_candidate(
        self,
        *,
        raw: Mapping[str, Any],
        subject: EvaluatorSubject,
        metadata: EvaluatorMetadata,
        precedence: Mapping[str, Any],
        index: int,
    ) -> tuple[_Candidate | None, EvaluatorDiagnostic | None]:
        required = (
            "precedence_rank",
            "source_type",
            "workspace_id",
            "provenance_chain",
            "version",
            "federation_rank",
        )
        missing = [field for field in required if field not in raw]
        if missing:
            return None, self._diag(
                code="X7P10",
                severity=EvaluatorSeverity.ERROR,
                message="Malformed precedence metadata on candidate",
                subject=subject,
                details={"candidate_index": index, "missing_fields": missing},
            )

        try:
            rank = int(raw.get("precedence_rank"))
        except (TypeError, ValueError):
            return None, self._diag(
                code="X7P11",
                severity=EvaluatorSeverity.ERROR,
                message="Malformed precedence rank on candidate",
                subject=subject,
                details={"candidate_index": index},
            )

        rank_min, rank_max = self._rank_bounds(precedence)
        if rank < rank_min or rank > rank_max:
            return None, self._diag(
                code="X7P12",
                severity=EvaluatorSeverity.BLOCK,
                message="Precedence rank outside allowed range",
                subject=subject,
                details={"candidate_index": index, "rank": rank, "min": rank_min, "max": rank_max},
            )

        source_type = str(raw.get("source_type", "")).strip().lower()
        if source_type not in self._source_priority(precedence):
            return None, self._diag(
                code="X7P13",
                severity=EvaluatorSeverity.BLOCK,
                message="Invalid source_type in precedence candidate",
                subject=subject,
                details={"candidate_index": index, "source_type": source_type},
            )

        provenance_chain = self._as_str_tuple(raw.get("provenance_chain"))
        if not provenance_chain:
            return None, self._diag(
                code="X7P14",
                severity=EvaluatorSeverity.ERROR,
                message="Malformed provenance_chain in precedence candidate",
                subject=subject,
                details={"candidate_index": index},
            )

        provenance_id = str(raw.get("provenance_id", provenance_chain[-1])).strip()
        if not provenance_id:
            return None, self._diag(
                code="X7P15",
                severity=EvaluatorSeverity.ERROR,
                message="Missing provenance_id in precedence candidate",
                subject=subject,
                details={"candidate_index": index},
            )

        workspace_id = str(raw.get("workspace_id", "")).strip()
        version = str(raw.get("version", "")).strip()
        if not version:
            return None, self._diag(
                code="X7P16",
                severity=EvaluatorSeverity.ERROR,
                message="Missing version in precedence candidate",
                subject=subject,
                details={"candidate_index": index},
            )

        federation_rank_raw = raw.get("federation_rank")
        try:
            federation_rank = int(federation_rank_raw)
        except (TypeError, ValueError):
            return None, self._diag(
                code="X7P17",
                severity=EvaluatorSeverity.ERROR,
                message="Malformed federation_rank in precedence candidate",
                subject=subject,
                details={"candidate_index": index},
            )

        trust_level = str(raw.get("provenance_trust", self._default_trust(metadata))).strip().lower()
        if not trust_level:
            trust_level = "unknown"

        run_id = str(raw.get("run_id", "")).strip()
        if not run_id:
            run_id = str(raw.get("name", raw.get("id", f"candidate-{index}"))).strip()

        name = str(raw.get("name", raw.get("id", f"candidate-{index}"))).strip()
        if not name:
            name = f"candidate-{index}"

        return (
            _Candidate(
                raw=raw,
                name=name,
                provenance_id=provenance_id,
                run_id=run_id,
                precedence_rank=rank,
                source_type=source_type,
                workspace_id=workspace_id,
                provenance_chain=provenance_chain,
                trust_level=trust_level,
                version=version,
                federation_rank=federation_rank,
                federation_scope=str(raw.get("federation_scope", "local")).strip().lower() or "local",
            ),
            None,
        )

    def _validate_contract_shape(
        self,
        precedence: Mapping[str, Any],
        subject: EvaluatorSubject,
    ) -> list[EvaluatorDiagnostic]:
        diagnostics: list[EvaluatorDiagnostic] = []
        required_fields = (
            "source_type_priority",
            "rank_bounds",
            "federated_precedence_rules",
            "conflict_resolution_strategy",
        )
        missing = [field for field in required_fields if field not in precedence]
        if missing:
            diagnostics.append(
                self._diag(
                    code="X7P02",
                    severity=EvaluatorSeverity.ERROR,
                    message="Malformed precedence_contract metadata: missing required fields",
                    subject=subject,
                    details={"missing_fields": missing},
                )
            )

        bounds = self._as_map(precedence.get("rank_bounds"))
        if bounds and ("min" not in bounds or "max" not in bounds):
            diagnostics.append(
                self._diag(
                    code="X7P04",
                    severity=EvaluatorSeverity.ERROR,
                    message="Malformed rank_bounds: min/max are required",
                    subject=subject,
                    details={"rank_bounds": dict(bounds)},
                )
            )

        strategy = str(precedence.get("conflict_resolution_strategy", "")).strip().lower()
        if strategy and strategy not in {"single_winner", "deterministic_tiebreak"}:
            diagnostics.append(
                self._diag(
                    code="X7P05",
                    severity=EvaluatorSeverity.ERROR,
                    message="Unsupported conflict_resolution_strategy",
                    subject=subject,
                    details={"strategy": strategy},
                )
            )

        return diagnostics

    def _extract_candidates(
        self,
        subject: EvaluatorSubject,
    ) -> tuple[list[Mapping[str, Any]], EvaluatorDiagnostic | None]:
        if not isinstance(subject, Mapping):
            return [], self._diag(
                code="X7P06",
                severity=EvaluatorSeverity.ERROR,
                message="Precedence subject must be a mapping",
                subject=subject,
                details={"subject_type": type(subject).__name__},
            )

        raw_candidates = subject.get("candidates")
        if raw_candidates is None:
            if all(k in subject for k in ("precedence_rank", "source_type", "workspace_id", "provenance_chain", "version", "federation_rank")):
                return [subject], None
            return [], self._diag(
                code="X7P07",
                severity=EvaluatorSeverity.ERROR,
                message="Precedence subject missing candidates",
                subject=subject,
                details={},
            )

        if not isinstance(raw_candidates, (list, tuple)):
            return [], self._diag(
                code="X7P08",
                severity=EvaluatorSeverity.ERROR,
                message="Precedence candidates must be a sequence",
                subject=subject,
                details={"candidates_type": type(raw_candidates).__name__},
            )

        candidates: list[Mapping[str, Any]] = []
        for item in raw_candidates:
            if not isinstance(item, Mapping):
                return [], self._diag(
                    code="X7P09",
                    severity=EvaluatorSeverity.ERROR,
                    message="Each precedence candidate must be a mapping",
                    subject=subject,
                    details={"candidate_type": type(item).__name__},
                )
            candidates.append(item)
        return candidates, None

    @staticmethod
    def _as_map(value: Any) -> Mapping[str, Any]:
        return value if isinstance(value, Mapping) else {}

    @staticmethod
    def _as_str_tuple(value: Any) -> tuple[str, ...]:
        if not isinstance(value, (list, tuple, set, frozenset)):
            return ()
        out = tuple(str(v).strip() for v in value if str(v).strip())
        return out

    def _rank_bounds(self, precedence: Mapping[str, Any]) -> tuple[int, int]:
        bounds = self._as_map(precedence.get("rank_bounds"))
        try:
            minimum = int(bounds.get("min", self._policy.rank_min))
            maximum = int(bounds.get("max", self._policy.rank_max))
        except (TypeError, ValueError):
            return self._policy.rank_min, self._policy.rank_max
        return minimum, maximum

    def _source_priority(self, precedence: Mapping[str, Any]) -> dict[str, int]:
        override = self._as_map(precedence.get("source_type_priority"))
        out = dict(self._policy.source_priority)
        for key, value in override.items():
            try:
                out[str(key).strip().lower()] = int(value)
            except (TypeError, ValueError):
                continue
        return out

    @staticmethod
    def _default_trust(metadata: EvaluatorMetadata) -> str:
        provenance = metadata.provenance_metadata
        if isinstance(provenance, Mapping):
            return str(provenance.get("trust_level", "unknown")).strip().lower() or "unknown"
        return "unknown"

    @staticmethod
    def _trust_rank(level: str) -> int:
        return _TRUST_RANK.get(level.strip().lower(), 0)

    @staticmethod
    def _version_priority(version: str) -> tuple[int, ...]:
        # Highest version wins; convert to negative tuple for ascending sort.
        parts = []
        for item in version.split("."):
            if item.isdigit():
                parts.append(int(item))
            else:
                digits = "".join(ch for ch in item if ch.isdigit())
                parts.append(int(digits) if digits else 0)
        while len(parts) < 4:
            parts.append(0)
        return tuple(-n for n in parts[:4])

    def _transform_subject(
        self,
        subject: EvaluatorSubject,
        winner: _Candidate,
        ordered: list[_Candidate],
    ) -> EvaluatorSubject:
        if not isinstance(subject, Mapping):
            return dict(winner.raw)

        transformed = dict(subject)
        transformed["selected_candidate"] = dict(winner.raw)
        transformed["selected_candidate_name"] = winner.name
        transformed["selected_candidate_index"] = next(
            (idx for idx, candidate in enumerate(ordered) if candidate.name == winner.name),
            0,
        )
        transformed["precedence_resolution"] = {
            "winner": winner.name,
            "strategy": "deterministic_tiebreak",
            "candidate_count": len(ordered),
        }
        return transformed

    def _diag(
        self,
        *,
        code: str,
        severity: EvaluatorSeverity,
        message: str,
        subject: EvaluatorSubject,
        details: Mapping[str, Any],
    ) -> EvaluatorDiagnostic:
        entry_id = "*"
        category = "scenas"
        if isinstance(subject, Mapping):
            entry_id = str(subject.get("id") or subject.get("run_id") or subject.get("name") or "*")
            category = str(subject.get("category") or "scenas")
        return EvaluatorDiagnostic(
            code=code,
            severity=severity,
            evaluator_name=self.evaluator_name,
            message=message,
            boundary="x82e_precedence_evaluator",
            category=category,
            entry_id=entry_id,
            details=dict(details),
        )


__all__ = [
    "PrecedenceEvaluator",
    "PrecedencePolicy",
    "PrecedenceSourceType",
]
