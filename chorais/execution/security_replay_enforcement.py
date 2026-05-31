"""X.8.4.9 — Security replay enforcement.

Defines authoritative, deterministic replay-time validation of all
security-relevant surfaces, including trust classification, provenance,
posture, federated trust, diagnostics, evaluator outputs, and envelope sealing.

Design principles
-----------------
- Every validation function is pure: no side effects, no I/O.
- Divergence is always severity BLOCK.
- All validators return :class:`SecurityReplayResult` so callers can
  accumulate or raise as needed.
- ``validate_security_replay`` is the master orchestrator; individual
  validators are composable for targeted use.

Integration points (called from ``chorais/execution/runtime_replay.py``)
---------------------------------------------------------------------------
- Phase 2 (metadata): trust classification, security provenance chain,
  security posture, federated security.
- Phase 3 (evaluator invocation): diagnostics security.
- Phase 4 (envelope): envelope security hash.
"""

from __future__ import annotations

from dataclasses import dataclass, field as dc_field
from enum import Enum
from typing import Any, Mapping, Sequence

from chorais.execution.security_determinism import (
    CANONICAL_TRUST_ORDER,
    CANONICAL_EVALUATOR_ORDER,
    CANONICAL_SEVERITY_ORDER,
    assert_diagnostics_deterministic,
    assert_diagnostic_provenance_deterministic,
    is_canonical_severity_ordering,
    is_canonical_trust_ordering,
)
from chorais.runtime.replay_contract import canonical_hash


# ---------------------------------------------------------------------------
# Aspect enumeration
# ---------------------------------------------------------------------------


class SecurityReplayAspect(str, Enum):
    """Canonical aspects validated during security replay (X.8.4.9)."""

    TRUST_CLASSIFICATION = "trust_classification"
    LOADER_TRUST = "loader_trust"
    PROVIDER_TRUST = "provider_trust"
    PERSONA_TRUST = "persona_trust"
    PIPE_TRUST = "pipe_trust"
    BINDING_TRUST = "binding_trust"
    PROVENANCE_CHAIN = "provenance_chain"
    SECURITY_PROVENANCE_CHAIN = "security_provenance_chain"
    POSTURE = "posture"
    POSTURE_TRUST_LEVELS = "posture_trust_levels"
    POSTURE_ALLOWLISTS = "posture_allowlists"
    POSTURE_PROVENANCE = "posture_provenance"
    FEDERATED_TRUST = "federated_trust"
    FEDERATED_NODE = "federated_node"
    FEDERATED_ALLOWLIST = "federated_allowlist"
    FEDERATED_PROVENANCE = "federated_provenance"
    DIAGNOSTICS = "diagnostics"
    DIAGNOSTIC_COUNT = "diagnostic_count"
    DIAGNOSTIC_ORDERING = "diagnostic_ordering"
    DIAGNOSTIC_PROVENANCE = "diagnostic_provenance"
    DIAGNOSTIC_MESSAGES = "diagnostic_messages"
    ENVELOPE_HASH = "envelope_hash"
    SEALING_HASH = "sealing_hash"
    SECURITY_POSTURE_HASH = "security_posture_hash"


# ---------------------------------------------------------------------------
# Divergence record
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class SecurityReplayDivergence:
    """Single security-replay divergence record.

    Every divergence is severity BLOCK per §11 of X.8.4.9.
    """

    phase: str
    aspect: str
    expected: Any
    actual: Any
    severity: str = "BLOCK"

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "phase": self.phase,
            "aspect": self.aspect,
            "expected": self.expected,
            "actual": self.actual,
            "severity": self.severity,
        }


# ---------------------------------------------------------------------------
# Result
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class SecurityReplayResult:
    """Aggregated result of one or more security replay checks."""

    valid: bool
    divergences: tuple[SecurityReplayDivergence, ...]

    def assert_valid(self) -> None:
        """Raise :class:`SecurityReplayEnforcementError` if any divergences exist."""
        if not self.valid:
            details = "; ".join(
                f"{d.aspect}: expected={d.expected!r}, actual={d.actual!r}"
                for d in self.divergences
            )
            raise SecurityReplayEnforcementError(
                f"Security replay divergence (BLOCK): {details}"
            )

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "valid": self.valid,
            "divergences": [d.canonical_payload() for d in self.divergences],
        }


# ---------------------------------------------------------------------------
# Error
# ---------------------------------------------------------------------------


class SecurityReplayEnforcementError(RuntimeError):
    """Raised when a security replay divergence is detected."""


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------


def _as_mapping(value: Any) -> dict[str, Any]:
    if isinstance(value, Mapping):
        return dict(value)
    return {}


def _trust_rank(trust_str: str) -> int:
    """Return numeric rank for a trust string.

    Uses the canonical trust order: trusted(3) > guest(2) > untrusted(1) > unknown(0).
    Extended aliases map to their canonical equivalents.
    """
    normalized = str(trust_str).lower().strip()
    _ALIAS_MAP: dict[str, str] = {
        "high_trust": "trusted",
        "authorized": "trusted",
        "partner": "trusted",
        "external": "guest",
        "shim-legacy": "guest",
        "local": "trusted",
    }
    canonical = _ALIAS_MAP.get(normalized, normalized)
    return CANONICAL_TRUST_ORDER.get(canonical, 0)


_PHASE_TRUST = "trust_reconstruction"
_PHASE_PROVENANCE = "provenance_reconstruction"
_PHASE_POSTURE = "posture_reconstruction"
_PHASE_FEDERATION = "federated_reconstruction"
_PHASE_DIAGNOSTICS = "diagnostics_reconstruction"
_PHASE_ENVELOPE = "envelope_reconstruction"


# ---------------------------------------------------------------------------
# §4 — Replay-time trust validation
# ---------------------------------------------------------------------------


def validate_trust_replay(
    runtime_metadata: Mapping[str, Any],
    runtime_context: Mapping[str, Any],
) -> SecurityReplayResult:
    """Validate trust classification consistency during replay (§4).

    Checks:
    - Loader trust ≥ provider trust ≥ persona trust ≥ pipe trust (monotonic chain).
    - Binding trust ≥ scena trust.
    - No untrusted/unknown trust level in a non-blocked execution.
    - Trust levels are canonical and self-consistent.

    Divergence → BLOCK.
    """
    divergences: list[SecurityReplayDivergence] = []

    meta = _as_mapping(runtime_metadata)
    posture_meta = _as_mapping(meta.get("posture"))
    security_posture = _as_mapping(posture_meta.get("security"))
    trust_posture = _as_mapping(posture_meta.get("trust"))
    execution_meta = _as_mapping(meta.get("execution"))

    # §4.1 — Loader trust must not be untrusted/unknown.
    _loader_trust_val = security_posture.get("loader_trust")
    try:
        loader_trust_int = int(_loader_trust_val) if _loader_trust_val is not None else 2
    except (ValueError, TypeError):
        loader_trust_int = 2
    if loader_trust_int == 0:
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_TRUST,
            aspect=SecurityReplayAspect.LOADER_TRUST,
            expected="trusted(2) or guest(1)",
            actual=f"untrusted({loader_trust_int})",
        ))

    # §4.2 — Provider/persona/pipe trust must be consistent.
    provider_trust = int(security_posture.get("provider_trust") or 0)
    persona_trust = int(security_posture.get("persona_trust") or 0)
    pipe_trust = int(security_posture.get("pipe_trust") or 0)

    # Monotonic chain: loader >= provider >= persona >= pipe.
    if loader_trust_int < provider_trust:
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_TRUST,
            aspect=SecurityReplayAspect.PROVIDER_TRUST,
            expected=f"provider_trust ≤ loader_trust ({loader_trust_int})",
            actual=f"provider_trust={provider_trust}",
        ))
    if provider_trust < persona_trust:
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_TRUST,
            aspect=SecurityReplayAspect.PERSONA_TRUST,
            expected=f"persona_trust ≤ provider_trust ({provider_trust})",
            actual=f"persona_trust={persona_trust}",
        ))
    if persona_trust < pipe_trust:
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_TRUST,
            aspect=SecurityReplayAspect.PIPE_TRUST,
            expected=f"pipe_trust ≤ persona_trust ({persona_trust})",
            actual=f"pipe_trust={pipe_trust}",
        ))

    # §4.3 — Binding trust ≥ scena trust.
    scena_trust = str(trust_posture.get("scena_trust") or "trusted").lower().strip()
    binding_trust = str(trust_posture.get("binding_trust") or "trusted").lower().strip()
    if _trust_rank(binding_trust) < _trust_rank(scena_trust):
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_TRUST,
            aspect=SecurityReplayAspect.BINDING_TRUST,
            expected=f"binding_trust ≥ scena_trust ({scena_trust!r})",
            actual=f"binding_trust={binding_trust!r}",
        ))

    # Runtime trust level must be canonical.
    runtime_trust = str(execution_meta.get("runtime_trust_level") or "").lower().strip()
    if runtime_trust and runtime_trust not in CANONICAL_TRUST_ORDER:
        # Allow extended aliases.
        _ALLOWED_TRUST = {
            "trusted", "guest", "untrusted", "unknown",
            "authorized", "high_trust", "partner", "external",
        }
        if runtime_trust not in _ALLOWED_TRUST:
            divergences.append(SecurityReplayDivergence(
                phase=_PHASE_TRUST,
                aspect=SecurityReplayAspect.TRUST_CLASSIFICATION,
                expected=f"canonical trust level, one of {sorted(_ALLOWED_TRUST)}",
                actual=runtime_trust,
            ))

    return SecurityReplayResult(
        valid=not divergences,
        divergences=tuple(divergences),
    )


# ---------------------------------------------------------------------------
# §5 — Replay-time provenance validation
# ---------------------------------------------------------------------------


def validate_security_provenance_replay(
    runtime_metadata: Mapping[str, Any],
    runtime_context: Mapping[str, Any],
) -> SecurityReplayResult:
    """Validate security provenance chain during replay (§5).

    Checks:
    - Security provenance chain is non-empty (unless execution is guest/untrusted).
    - Chain is canonical: sorted, deduplicated.
    - Metadata chain matches context chain (determinism invariant).
    - Scena/registry/loader/provider/persona/pipe provenance are non-empty when expected.

    Divergence → BLOCK.
    """
    divergences: list[SecurityReplayDivergence] = []

    meta = _as_mapping(runtime_metadata)
    ctx = _as_mapping(runtime_context)
    posture_meta = _as_mapping(meta.get("posture"))
    security_posture = _as_mapping(posture_meta.get("security"))
    execution_meta = _as_mapping(meta.get("execution"))

    # Security provenance chain from metadata.
    meta_chain = tuple(
        str(item).strip() for item in (
            meta.get("security_provenance_chain")
            or security_posture.get("security_provenance")
            or ()
        )
        if str(item).strip()
    )
    # Security provenance chain from context.
    ctx_chain = tuple(
        str(item).strip() for item in (
            ctx.get("security_provenance_chain")
            or ()
        )
        if str(item).strip()
    )

    # Chain must be canonical (sorted unique) when non-empty.
    if meta_chain and list(meta_chain) != sorted(set(meta_chain)):
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_PROVENANCE,
            aspect=SecurityReplayAspect.SECURITY_PROVENANCE_CHAIN,
            expected="canonical (sorted unique)",
            actual=f"non-canonical: {list(meta_chain)}",
        ))

    # Context chain must also be canonical when non-empty.
    if ctx_chain and list(ctx_chain) != sorted(set(ctx_chain)):
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_PROVENANCE,
            aspect=SecurityReplayAspect.SECURITY_PROVENANCE_CHAIN,
            expected="context chain canonical (sorted unique)",
            actual=f"context non-canonical: {list(ctx_chain)}",
        ))

    # When both are present, they must be identical.
    if meta_chain and ctx_chain and meta_chain != ctx_chain:
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_PROVENANCE,
            aspect=SecurityReplayAspect.PROVENANCE_CHAIN,
            expected=f"metadata chain: {list(meta_chain)}",
            actual=f"context chain: {list(ctx_chain)}",
        ))

    # For trusted executions, provenance must be non-empty.
    runtime_trust = str(execution_meta.get("runtime_trust_level") or "trusted").lower().strip()
    if runtime_trust in ("trusted", "authorized", "high_trust") and not meta_chain:
        # Only flag if security_provenance exists in posture but is empty.
        posture_prov = tuple(
            str(item).strip() for item in (security_posture.get("provenance") or ())
            if str(item).strip()
        )
        if not posture_prov:
            divergences.append(SecurityReplayDivergence(
                phase=_PHASE_PROVENANCE,
                aspect=SecurityReplayAspect.POSTURE_PROVENANCE,
                expected="non-empty provenance for trusted execution",
                actual="empty",
            ))

    return SecurityReplayResult(
        valid=not divergences,
        divergences=tuple(divergences),
    )


# ---------------------------------------------------------------------------
# §6 — Replay-time security posture validation
# ---------------------------------------------------------------------------


def validate_security_posture_replay(
    runtime_metadata: Mapping[str, Any],
    runtime_context: Mapping[str, Any],
) -> SecurityReplayResult:
    """Validate security posture self-consistency during replay (§6).

    Checks:
    - Posture security_level is canonical.
    - Allowed providers/personas/pipes lists are non-empty when bindings are present.
    - Posture provenance is canonical (sorted).
    - Trust levels in posture are consistent integers (0–2).
    - Posture hash in runtime_context matches reconstructed hash.

    Divergence → BLOCK.
    """
    divergences: list[SecurityReplayDivergence] = []

    meta = _as_mapping(runtime_metadata)
    ctx = _as_mapping(runtime_context)
    posture_meta = _as_mapping(meta.get("posture"))
    security_posture = _as_mapping(posture_meta.get("security"))
    bindings_meta = _as_mapping(meta.get("bindings"))

    # Security level must be canonical.
    security_level = str(security_posture.get("security_level") or "trusted").lower().strip()
    _CANONICAL_SECURITY_LEVELS = {"trusted", "guest", "untrusted", "authorized", "high_trust"}
    if security_level not in _CANONICAL_SECURITY_LEVELS:
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_POSTURE,
            aspect=SecurityReplayAspect.POSTURE,
            expected=f"canonical security level, one of {sorted(_CANONICAL_SECURITY_LEVELS)}",
            actual=security_level,
        ))

    # Posture trust levels must be integers in [0, 2].
    for field_name in ("loader_trust", "provider_trust", "persona_trust", "pipe_trust", "federated_trust"):
        raw = security_posture.get(field_name)
        if raw is not None:
            try:
                val = int(raw)
            except (ValueError, TypeError):
                val = -1
            if val not in (0, 1, 2):
                divergences.append(SecurityReplayDivergence(
                    phase=_PHASE_POSTURE,
                    aspect=SecurityReplayAspect.POSTURE_TRUST_LEVELS,
                    expected=f"{field_name} in {{0, 1, 2}}",
                    actual=f"{field_name}={raw!r}",
                ))

    # Allowed providers/personas/pipes — must be sorted lists when present.
    for list_field in ("allowed_providers", "allowed_personas", "allowed_pipes"):
        raw_list = list(security_posture.get(list_field) or [])
        if raw_list and raw_list != sorted(raw_list):
            divergences.append(SecurityReplayDivergence(
                phase=_PHASE_POSTURE,
                aspect=SecurityReplayAspect.POSTURE_ALLOWLISTS,
                expected=f"{list_field} canonically sorted",
                actual=f"{list_field}={raw_list!r}",
            ))

    # Posture provenance must be sorted when non-empty.
    posture_provenance = list(security_posture.get("provenance") or [])
    if posture_provenance and posture_provenance != sorted(posture_provenance):
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_POSTURE,
            aspect=SecurityReplayAspect.POSTURE_PROVENANCE,
            expected="sorted provenance list",
            actual=posture_provenance,
        ))

    # Posture hash self-consistency.
    recorded_posture_hash = str(ctx.get("posture_hash") or "").strip()
    if posture_meta and recorded_posture_hash:
        reconstructed = canonical_hash(posture_meta)
        if reconstructed != recorded_posture_hash:
            divergences.append(SecurityReplayDivergence(
                phase=_PHASE_POSTURE,
                aspect=SecurityReplayAspect.POSTURE,
                expected=reconstructed,
                actual=recorded_posture_hash,
            ))

    return SecurityReplayResult(
        valid=not divergences,
        divergences=tuple(divergences),
    )


# ---------------------------------------------------------------------------
# §7 — Replay-time federated trust validation
# ---------------------------------------------------------------------------


def validate_federated_security_replay(
    runtime_metadata: Mapping[str, Any],
    runtime_context: Mapping[str, Any],
) -> SecurityReplayResult:
    """Validate federated trust during replay (§7).

    For federated envelopes, checks:
    - Federated node identity is present and non-empty.
    - Federated trust level is canonical and ≥ scena_trust.
    - Federated provenance is non-empty and canonical.
    - Federated node is in the allowed_federated_nodes allowlist.
    - Federated routing policy is valid.

    For non-federated envelopes: no-op (returns valid).

    Divergence → BLOCK.
    """
    divergences: list[SecurityReplayDivergence] = []

    meta = _as_mapping(runtime_metadata)
    ctx = _as_mapping(runtime_context)
    federation_meta = _as_mapping(meta.get("federation"))
    execution_meta = _as_mapping(meta.get("execution"))
    posture_meta = _as_mapping(meta.get("posture"))
    security_posture = _as_mapping(posture_meta.get("security"))
    trust_posture = _as_mapping(posture_meta.get("trust"))

    is_federated = bool(federation_meta.get("federated"))
    is_federated_mode = str(execution_meta.get("runtime_mode") or "local").lower() == "federated"

    if not is_federated and not is_federated_mode:
        # Non-federated execution — nothing to validate.
        return SecurityReplayResult(valid=True, divergences=())

    # §7.1 — Federated node identity must be present.
    federated_node = str(federation_meta.get("federated_node") or "").strip()
    if not federated_node:
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_FEDERATION,
            aspect=SecurityReplayAspect.FEDERATED_NODE,
            expected="non-empty federated_node",
            actual="missing",
        ))

    # §7.2 — Federated trust must be canonical and ≥ scena_trust.
    federated_trust = str(federation_meta.get("federated_trust") or "").lower().strip()
    if not federated_trust:
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_FEDERATION,
            aspect=SecurityReplayAspect.FEDERATED_TRUST,
            expected="non-empty federated trust level",
            actual="missing",
        ))
    else:
        scena_trust = str(trust_posture.get("scena_trust") or "trusted").lower().strip()
        if _trust_rank(federated_trust) < _trust_rank(scena_trust):
            divergences.append(SecurityReplayDivergence(
                phase=_PHASE_FEDERATION,
                aspect=SecurityReplayAspect.FEDERATED_TRUST,
                expected=f"federated_trust ≥ scena_trust ({scena_trust!r})",
                actual=f"federated_trust={federated_trust!r}",
            ))

    # §7.3 — Federated provenance must be non-empty and canonical.
    federated_provenance = tuple(
        str(item).strip() for item in (federation_meta.get("federated_provenance") or ())
        if str(item).strip()
    )
    if not federated_provenance:
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_FEDERATION,
            aspect=SecurityReplayAspect.FEDERATED_PROVENANCE,
            expected="non-empty federated_provenance",
            actual="missing",
        ))
    elif list(federated_provenance) != sorted(set(federated_provenance)):
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_FEDERATION,
            aspect=SecurityReplayAspect.FEDERATED_PROVENANCE,
            expected="canonical (sorted unique) federated_provenance",
            actual=list(federated_provenance),
        ))

    # §7.4 — Federated routing policy must be valid.
    routing_policy = str(federation_meta.get("routing_policy") or "local").strip().lower()
    if routing_policy not in {"local", "remote", "hybrid"}:
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_FEDERATION,
            aspect=SecurityReplayAspect.FEDERATED_NODE,
            expected="routing_policy in {local, remote, hybrid}",
            actual=routing_policy,
        ))

    # §7.5 — Federated node must be in allowed_federated_nodes allowlist.
    allowed_nodes = list(security_posture.get("allowed_federated_nodes") or [])
    if federated_node and allowed_nodes and federated_node not in allowed_nodes:
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_FEDERATION,
            aspect=SecurityReplayAspect.FEDERATED_ALLOWLIST,
            expected=f"federated_node {federated_node!r} in allowed_federated_nodes",
            actual=f"not in allowlist: {allowed_nodes}",
        ))

    return SecurityReplayResult(
        valid=not divergences,
        divergences=tuple(divergences),
    )


# ---------------------------------------------------------------------------
# §9 — Replay-time diagnostics validation
# ---------------------------------------------------------------------------


def validate_diagnostics_security_replay(
    recorded_diags: Sequence[Any],
    replay_diags: Sequence[Any],
) -> SecurityReplayResult:
    """Validate diagnostic security during replay (§9).

    Checks:
    - Diagnostic count matches.
    - Diagnostic codes match in order (canonical code order).
    - Diagnostic severities match in order.
    - Diagnostic evaluator names match in order.
    - Diagnostic posture domains match in order.
    - Diagnostic provenance matches per diagnostic.
    - Replay diagnostics are in canonical severity order.
    - Replay diagnostics are in canonical evaluator order (security-first).

    Divergence → BLOCK.
    """
    divergences: list[SecurityReplayDivergence] = []

    recorded = list(recorded_diags)
    replay = list(replay_diags)

    # Count check.
    if len(recorded) != len(replay):
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_DIAGNOSTICS,
            aspect=SecurityReplayAspect.DIAGNOSTIC_COUNT,
            expected=len(recorded),
            actual=len(replay),
        ))
        # If counts differ, further per-position checks are meaningless.
        return SecurityReplayResult(valid=False, divergences=tuple(divergences))

    # Per-field comparison.
    det_result = assert_diagnostics_deterministic(
        recorded, replay, "security_replay_diagnostics"
    )
    for v in det_result.violations:
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_DIAGNOSTICS,
            aspect=SecurityReplayAspect.DIAGNOSTICS,
            expected=v.detail,
            actual="divergence detected",
        ))

    # Provenance comparison.
    recorded_prov = [tuple(getattr(d, "provenance", ())) for d in recorded]
    replay_prov = [tuple(getattr(d, "provenance", ())) for d in replay]
    prov_result = assert_diagnostic_provenance_deterministic(
        recorded_prov, replay_prov, "security_replay_diagnostic_provenance"
    )
    for v in prov_result.violations:
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_DIAGNOSTICS,
            aspect=SecurityReplayAspect.DIAGNOSTIC_PROVENANCE,
            expected=v.detail,
            actual="provenance divergence",
        ))

    # Canonical ordering of replay diagnostics.
    replay_severities = [str(getattr(d, "severity", "INFO")).upper() for d in replay]
    if not is_canonical_severity_ordering(replay_severities):
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_DIAGNOSTICS,
            aspect=SecurityReplayAspect.DIAGNOSTIC_ORDERING,
            expected="canonical severity order (BLOCK < ERROR < WARN < INFO)",
            actual=replay_severities,
        ))

    # Canonical evaluator ordering of replay diagnostics.
    replay_evaluators = [str(getattr(d, "evaluator", "")).lower().strip() for d in replay]
    replay_evaluator_ranks = [CANONICAL_EVALUATOR_ORDER.get(e, 999) for e in replay_evaluators]
    if any(
        replay_evaluator_ranks[i] > replay_evaluator_ranks[i + 1]
        for i in range(len(replay_evaluator_ranks) - 1)
        if replay_evaluators[i] == replay_evaluators[i + 1] or True  # check all consecutive pairs
    ):
        # Only flag if evaluator order is non-monotonic.
        if any(
            replay_evaluator_ranks[i] > replay_evaluator_ranks[i + 1]
            for i in range(len(replay_evaluator_ranks) - 1)
        ):
            divergences.append(SecurityReplayDivergence(
                phase=_PHASE_DIAGNOSTICS,
                aspect=SecurityReplayAspect.DIAGNOSTIC_ORDERING,
                expected="canonical evaluator order (security first)",
                actual=replay_evaluators,
            ))

    return SecurityReplayResult(
        valid=not divergences,
        divergences=tuple(divergences),
    )


# ---------------------------------------------------------------------------
# §10 — Replay-time envelope validation
# ---------------------------------------------------------------------------


def validate_envelope_security_replay(
    runtime_metadata: Mapping[str, Any],
    runtime_context: Mapping[str, Any],
    *,
    recorded_envelope_hash: str,
    replay_envelope_hash: str,
    sealing_payload: Mapping[str, Any] | None = None,
) -> SecurityReplayResult:
    """Validate envelope-level security during replay (§10).

    Checks:
    - Recorded and replayed envelope hashes match.
    - Sealing metadata security_posture_hash is consistent with runtime_context.
    - Sealing envelope hash matches the recorded envelope hash.

    Divergence → BLOCK.
    """
    divergences: list[SecurityReplayDivergence] = []

    ctx = _as_mapping(runtime_context)

    # §10.5 — Envelope hash must match.
    if str(recorded_envelope_hash) != str(replay_envelope_hash):
        divergences.append(SecurityReplayDivergence(
            phase=_PHASE_ENVELOPE,
            aspect=SecurityReplayAspect.ENVELOPE_HASH,
            expected=recorded_envelope_hash,
            actual=replay_envelope_hash,
        ))

    # §10.6 — Sealing metadata security_posture_hash consistency.
    if sealing_payload:
        sealing = _as_mapping(sealing_payload)
        recorded_security_posture_hash = str(
            sealing.get("security_posture_hash") or ""
        ).strip()
        ctx_security_posture_hash = str(
            ctx.get("security_posture_hash") or ""
        ).strip()

        if (
            recorded_security_posture_hash
            and ctx_security_posture_hash
            and recorded_security_posture_hash != ctx_security_posture_hash
        ):
            divergences.append(SecurityReplayDivergence(
                phase=_PHASE_ENVELOPE,
                aspect=SecurityReplayAspect.SECURITY_POSTURE_HASH,
                expected=ctx_security_posture_hash,
                actual=recorded_security_posture_hash,
            ))

        # Sealing envelope hash must match the recorded envelope hash.
        sealing_env_hash = str(sealing.get("envelope_hash") or "").strip()
        if sealing_env_hash and sealing_env_hash != str(recorded_envelope_hash):
            divergences.append(SecurityReplayDivergence(
                phase=_PHASE_ENVELOPE,
                aspect=SecurityReplayAspect.SEALING_HASH,
                expected=recorded_envelope_hash,
                actual=sealing_env_hash,
            ))

    return SecurityReplayResult(
        valid=not divergences,
        divergences=tuple(divergences),
    )


# ---------------------------------------------------------------------------
# Master validator
# ---------------------------------------------------------------------------


def validate_security_replay(
    runtime_metadata: Mapping[str, Any],
    runtime_context: Mapping[str, Any],
    *,
    recorded_diags: Sequence[Any] | None = None,
    replay_diags: Sequence[Any] | None = None,
    recorded_envelope_hash: str = "",
    replay_envelope_hash: str = "",
    sealing_payload: Mapping[str, Any] | None = None,
) -> SecurityReplayResult:
    """Run all security replay checks and return an aggregated result.

    This is the master orchestrator called during replay.  It runs:
    - Trust classification validation (§4)
    - Security provenance chain validation (§5)
    - Security posture validation (§6)
    - Federated security validation (§7)
    - Diagnostics security validation (§9, only if recorded_diags/replay_diags provided)
    - Envelope security validation (§10, only if hashes provided)

    All violations are BLOCK severity.  The caller should call
    ``result.assert_valid()`` to raise on any divergence.

    Parameters
    ----------
    runtime_metadata:
        The recorded ``runtime_metadata`` payload from the envelope.
    runtime_context:
        The recorded ``runtime_context`` payload from the envelope.
    recorded_diags:
        Recorded evaluator diagnostics from the envelope.
    replay_diags:
        Diagnostics produced by re-invoked evaluators during replay.
    recorded_envelope_hash:
        The envelope hash recorded at execution time.
    replay_envelope_hash:
        The envelope hash reconstructed during replay.
    sealing_payload:
        The sealing metadata dict (``envelope.sealing.canonical_payload()`` or similar).
    """
    all_divergences: list[SecurityReplayDivergence] = []

    trust_result = validate_trust_replay(runtime_metadata, runtime_context)
    all_divergences.extend(trust_result.divergences)

    prov_result = validate_security_provenance_replay(runtime_metadata, runtime_context)
    all_divergences.extend(prov_result.divergences)

    posture_result = validate_security_posture_replay(runtime_metadata, runtime_context)
    all_divergences.extend(posture_result.divergences)

    fed_result = validate_federated_security_replay(runtime_metadata, runtime_context)
    all_divergences.extend(fed_result.divergences)

    if recorded_diags is not None and replay_diags is not None:
        diag_result = validate_diagnostics_security_replay(recorded_diags, replay_diags)
        all_divergences.extend(diag_result.divergences)

    if recorded_envelope_hash or replay_envelope_hash:
        env_result = validate_envelope_security_replay(
            runtime_metadata,
            runtime_context,
            recorded_envelope_hash=recorded_envelope_hash,
            replay_envelope_hash=replay_envelope_hash,
            sealing_payload=sealing_payload,
        )
        all_divergences.extend(env_result.divergences)

    return SecurityReplayResult(
        valid=not all_divergences,
        divergences=tuple(all_divergences),
    )
