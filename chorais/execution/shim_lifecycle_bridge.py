"""X.7.7 shim lifecycle enforcement bridge.

Makes shim usage visible and lifecycle-bounded with authoritative enforcement.

X.8.7 extends this module with authoritative enforcement via
``evaluate_shim_lifecycle_authoritative`` and ``ShimLifecycleViolation``.
"""

from __future__ import annotations
from chorais.execution.evaluators.contract import EvaluatorMetadata, EvaluatorContext
from chorais.execution.precedence_engine import PrecedenceArbitrationEngine, EvaluatorSignal, PrecedenceResultState

from dataclasses import asdict, dataclass, field
from typing import Any, Mapping, MutableMapping


@dataclass(frozen=True)
class RegistryShimMetadata:
    shim_source: str
    shim_version: str = "1.0.0"
    shim_lifecycle_stage: str = "active"
    shim_reason: str = "compatibility"
    shim_path: str = "unknown"
    shim_deprecation_level: str = "info"
    shim_override_flags: dict[str, bool] = field(default_factory=dict)

    def canonical_payload(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["shim_override_flags"] = {
            key: bool(payload["shim_override_flags"][key])
            for key in sorted(payload["shim_override_flags"])
        }
        return payload


@dataclass(frozen=True)
class ShimLifecycleContext:
    category: str
    entry_name: str
    boundary: str
    source_type: str = "unknown"
    fallback_triggered: bool = False
    lifecycle_stage: str = "active"


def detect_shim_usage(entry: Any, context: ShimLifecycleContext) -> bool:
    if context.source_type in {"shim", "legacy_shim"}:
        return True

    name = context.entry_name.lower()
    if "shim" in name or "legacy" in name:
        return True

    if isinstance(entry, Mapping):
        if bool(entry.get("shim_used", False)):
            return True
        source = str(entry.get("source_type", "")).lower()
        if source in {"shim", "legacy_shim"}:
            return True

    return context.fallback_triggered



class RegistryShimForbiddenError(PermissionError):
    """Raised when a shim is in forbidden lifecycle stage."""

    def __init__(self, *, entry_name: str, category: str, diagnostic: dict[str, Any]) -> None:
        self.entry_name = entry_name
        self.category = category
        self.diagnostic = diagnostic
        super().__init__(
            f"Registry shim forbidden for {category}:{entry_name}"
        )

def evaluate_shim_lifecycle_authoritative(
    entry: Any,
    context: ShimLifecycleContext,
) -> list[dict[str, Any]]:
    """Authoritative shim lifecycle enforcement (X.8.7 / X.8.8.15).

    Raises :class:`RegistryShimForbiddenError` for ``forbidden`` stage and
    :class:`ShimLifecycleViolation` for ``removed`` stage.
    ``deprecated`` emits a warning diagnostic; ``active`` emits an info diagnostic.

    Returns:
        A list of diagnostic dicts when the stage does not cause a raise.

    Raises:
        ShimLifecycleViolation: When the shim stage is ``forbidden`` or ``removed``.
    """
    if not detect_shim_usage(entry, context):
        return []

    diagnostics: list[dict[str, Any]] = []
    stage = context.lifecycle_stage.lower().strip() or "active"

    if stage == "active":
        diagnostics.append(
            _diag(
                code="X8701",
                severity="info",
                category=context.category,
                entry_name=context.entry_name,
                message="Shim lifecycle stage is Active (authoritative mode)",
            )
        )
    elif stage == "deprecated":
        diagnostics.append(
            _diag(
                code="X8702",
                severity="warning",
                category=context.category,
                entry_name=context.entry_name,
                message="Shim lifecycle stage is Deprecated (authoritative mode)",
            )
        )
    elif stage == "forbidden":
        diag = _diag(
            code="X8703",
            severity="error",
            category=context.category,
            entry_name=context.entry_name,
            message="Shim lifecycle stage is Forbidden — execution rejected",
        )
        raise RegistryShimForbiddenError(
            entry_name=context.entry_name,
            category=context.category,
            diagnostic=diag,
        )
    elif stage == "removed":
        diag = _diag(
            code="X8704",
            severity="error",
            category=context.category,
            entry_name=context.entry_name,
            message="Shim lifecycle stage is Removed — execution rejected",
        )
        raise ShimLifecycleViolation(
            stage="removed",
            entry_name=context.entry_name,
            category=context.category,
            diagnostic=diag,
        )
    else:
        diagnostics.append(
            _diag(
                code="X8705",
                severity="warning",
                category=context.category,
                entry_name=context.entry_name,
                message=f"Shim lifecycle stage is unrecognised: {stage!r} (authoritative mode)",
            )
        )

    if context.fallback_triggered:
        diagnostics.append(
            _diag(
                code="X8708",
                severity="warning",
                category=context.category,
                entry_name=context.entry_name,
                message="Shim fallback path triggered unexpectedly (authoritative mode)",
            )
        )

    # Integrate authoritative precedence evaluation.
    # Pass empty diagnostics tuple: signal identity (provider_id, persona_id) drives arbitration.
    # The shim lifecycle plain-dict diagnostics are not EvaluatorDiagnostic objects.
    precedence_engine = PrecedenceArbitrationEngine()
    signals = [
        EvaluatorSignal(
            evaluator_name="shim_lifecycle",
            diagnostics=(),
            provider_id=context.entry_name,
            persona_id=context.category,
            node_id=None,
            transformed_subject=entry,
        )
    ]
    metadata = EvaluatorMetadata(provenance_metadata={"source_type": "shim"})
    precedence_context = EvaluatorContext(
        workspace_id="shim_lifecycle",
        posture="authoritative",
        security_level="enforced",
    )
    precedence_result = precedence_engine.arbitrate(
        signals=signals, metadata=metadata, context=precedence_context
    )

    if precedence_result.terminal_state != PrecedenceResultState.DOMINANT:
        raise ShimLifecycleViolation(
            stage="precedence_conflict",
            entry_name=context.entry_name,
            category=context.category,
            diagnostic={
                "message": "Shim lifecycle transition blocked by precedence conflict",
                "diagnostic_details": precedence_result.diagnostic_details,
            },
        )

    return _sort_diagnostics(diagnostics)


class ShimLifecycleViolation(RuntimeError):
    """Raised by ``evaluate_shim_lifecycle_authoritative`` for forbidden/removed shims.

    Attributes:
        stage:       The lifecycle stage that triggered the violation
                     (``'forbidden'`` or ``'removed'``).
        entry_name:  The entry point / provider name that was rejected.
        category:    The shim category (e.g. ``'providers'``, ``'pipes'``).
        diagnostic:  The structured diagnostic dict that triggered the raise.
    """

    def __init__(
        self,
        *,
        stage: str,
        entry_name: str,
        category: str,
        diagnostic: dict[str, Any],
    ) -> None:
        self.stage = stage
        self.entry_name = entry_name
        self.category = category
        self.diagnostic = diagnostic
        super().__init__(
            f"ShimLifecycleViolation: stage={stage!r} entry={entry_name!r}"
            f" category={category!r} — {diagnostic.get('message', '')}"
            f" Details: {diagnostic.get('diagnostic_details', '')}"
        )


def attach_shim_metadata(
    entry: Any,
    metadata: RegistryShimMetadata,
) -> Any:
    payload = metadata.canonical_payload()

    if isinstance(entry, MutableMapping):
        extensions = entry.setdefault("metadata_extensions", {})
        if isinstance(extensions, MutableMapping):
            extensions["shim_contract"] = payload
        # Compatibility-only alias: update if already present, do not synthesize.
        if "shim_metadata" in entry:
            entry["shim_metadata"] = payload
        return entry

    extensions = getattr(entry, "metadata_extensions", None)
    if isinstance(extensions, dict):
        extensions["shim_contract"] = payload
        return entry

    return entry


def attach_shim_coupling_metadata(entry: Any) -> Any:
    """Attach required coupling metadata for provenance/security/compat/governance."""
    if isinstance(entry, MutableMapping):
        extensions = entry.setdefault("metadata_extensions", {})
        if not isinstance(extensions, MutableMapping):
            return entry

        provenance = dict(extensions.get("provenance_contract", {}))
        provenance["source_type"] = "shim"
        extensions["provenance_contract"] = provenance
        if "provenance_metadata" in entry:
            entry["provenance_metadata"] = provenance

        security = dict(extensions.get("security_contract", {}))
        security["trust_level"] = "legacy"
        extensions["security_contract"] = security
        if "security_metadata" in entry:
            entry["security_metadata"] = security

        version = dict(extensions.get("version_contract", {}))
        version["compatibility_override"] = "shim"
        extensions["version_contract"] = version
        if "compatibility_metadata" in entry:
            entry["compatibility_metadata"] = version

        governance = dict(extensions.get("governance_contract", {}))
        governance["governance_override"] = "shim"
        extensions["governance_contract"] = governance
        # G3-C2 compatibility surface cleanup: do not write governance alias
        # metadata surfaces back onto registry entries.
        return entry

    extensions = getattr(entry, "metadata_extensions", None)
    if isinstance(extensions, dict):
        provenance = dict(extensions.get("provenance_contract", {}))
        provenance["source_type"] = "shim"
        extensions["provenance_contract"] = provenance

        security = dict(extensions.get("security_contract", {}))
        security["trust_level"] = "legacy"
        extensions["security_contract"] = security

        version = dict(extensions.get("version_contract", {}))
        version["compatibility_override"] = "shim"
        extensions["version_contract"] = version

        governance = dict(extensions.get("governance_contract", {}))
        governance["governance_override"] = "shim"
        extensions["governance_contract"] = governance

    return entry


def record_shim_diagnostics(
    target: Any,
    diagnostics: list[dict[str, Any]],
    *,
    attr_name: str = "shim_diagnostics",
) -> None:
    if not diagnostics:
        return

    ordered = _sort_diagnostics(diagnostics)

    if isinstance(target, MutableMapping):
        bucket = target.setdefault(attr_name, [])
        if isinstance(bucket, list):
            bucket.extend(ordered)
            bucket.sort(key=_sort_key)
        return

    bucket = getattr(target, attr_name, None)
    if isinstance(bucket, list):
        bucket.extend(ordered)
        bucket.sort(key=_sort_key)


def default_shim_metadata(
    *,
    shim_source: str,
    lifecycle_stage: str,
    shim_reason: str,
    shim_path: str,
    deprecation_level: str,
    override_flags: Mapping[str, bool] | None = None,
) -> RegistryShimMetadata:
    return RegistryShimMetadata(
        shim_source=shim_source,
        shim_lifecycle_stage=lifecycle_stage,
        shim_reason=shim_reason,
        shim_path=shim_path,
        shim_deprecation_level=deprecation_level,
        shim_override_flags=dict(override_flags or {}),
    )


def _diag(
    *,
    code: str,
    severity: str,
    category: str,
    entry_name: str,
    message: str,
    details: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    return {
        "code": code,
        "severity": severity,
        "category": category,
        "entry_name": entry_name,
        "message": message,
        "details": dict(details or {}),
    }


def _sort_key(item: Mapping[str, Any]) -> tuple[str, str, int, str]:
    severity = str(item.get("severity", "info")).lower()
    rank = {"error": 0, "warning": 1, "info": 2}.get(severity, 9)
    return (
        str(item.get("category", "")),
        str(item.get("entry_name", "")),
        rank,
        str(item.get("code", "")),
    )


def _sort_diagnostics(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(items, key=_sort_key)


def validate_shim_metadata(
    entry: Any,
    context: ShimLifecycleContext,
) -> list[dict[str, Any]]:
    """Authoritative shim metadata validation (X.8.8.12).

    Checks that a shim-originated entry carries canonical shim metadata
    (``metadata_extensions.shim_contract``). The ``shim_metadata`` alias is
    accepted as a compatibility read-through path.
    Returns a diagnostic list; never raises.
    """
    if not detect_shim_usage(entry, context):
        return []

    has_metadata = False
    if isinstance(entry, Mapping):
        extensions = entry.get("metadata_extensions")
        has_metadata = bool(isinstance(extensions, Mapping) and extensions.get("shim_contract"))
        if not has_metadata:
            has_metadata = bool(entry.get("shim_metadata"))
    else:
        extensions = getattr(entry, "metadata_extensions", None)
        has_metadata = bool(isinstance(extensions, Mapping) and extensions.get("shim_contract"))
        if not has_metadata:
            shim_meta = getattr(entry, "shim_metadata", None)
            has_metadata = bool(shim_meta)

    if not has_metadata:
        return _sort_diagnostics([
            _diag(
                code="X8709",
                severity="warning",
                category=context.category,
                entry_name=context.entry_name,
                message="Shim-originated entry is missing canonical shim metadata",
            )
        ])
    return []


__all__ = [
    "RegistryShimMetadata",
    "RegistryShimForbiddenError",
    "ShimLifecycleContext",
    "ShimLifecycleViolation",
    "detect_shim_usage",
    "evaluate_shim_lifecycle_authoritative",
    "validate_shim_metadata",
    "attach_shim_metadata",
    "attach_shim_coupling_metadata",
    "record_shim_diagnostics",
    "default_shim_metadata",
]
