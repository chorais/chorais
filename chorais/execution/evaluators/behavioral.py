"""X.8.13.2 - Authoritative behavioral matrix canonicalization helpers.

This module provides deterministic behavioral matrix normalization,
evaluation, and replay validation helpers used by runtime/evaluator/replay
surfaces.
"""

from __future__ import annotations

from typing import Any, Mapping

from chorais.runtime.replay_contract import canonical_hash


_INVARIANT_ORDER: tuple[str, ...] = (
    "BM-I1",
    "BM-I2",
    "BM-I3",
    "BM-I4",
    "BM-I5",
    "BM-I6",
    "BM-I7",
    "BM-I8",
    "BM-I9",
    "BM-I10",
    "BM-I11",
    "BM-I12",
    "BM-I13",
)


def _canonicalize(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _canonicalize(value[key]) for key in sorted(value, key=lambda item: str(item))}
    if isinstance(value, tuple):
        return tuple(_canonicalize(item) for item in value)
    if isinstance(value, list):
        return [_canonicalize(item) for item in value]
    return value


def _normalize_chain(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        text = value.strip()
        return [text] if text else []
    if isinstance(value, Mapping):
        return [canonical_hash(_canonicalize(dict(value)))]
    normalized = sorted({str(item).strip() for item in value if str(item).strip()})
    return normalized


def _surface_without_compatibility_noise(value: Any) -> Any:
    if isinstance(value, Mapping):
        normalized: dict[str, Any] = {}
        for key in sorted(value, key=lambda item: str(item)):
            text = str(key)
            lower = text.lower()
            if lower.startswith("deprecated_") or lower.startswith("legacy_"):
                continue
            if lower.startswith("compatibility_"):
                continue
            normalized[text] = _surface_without_compatibility_noise(value[key])
        return normalized
    if isinstance(value, list):
        return [_surface_without_compatibility_noise(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_surface_without_compatibility_noise(item) for item in value)
    return value


def normalize_behavioural_matrix_binding(binding: Mapping[str, Any]) -> dict[str, Any]:
    """Normalize precedence arbitration binding into canonical behavioral input."""
    payload = _surface_without_compatibility_noise(dict(binding or {}))
    mode_raw = str(payload.get("mode") or "authoritative").strip().lower()
    mode = "authoritative" if mode_raw in {"authoritative", "dominant", "resolved"} else "escalate"

    if mode == "authoritative":
        outcome_raw = dict(payload.get("authoritative_outcome") or {})
        outcome = {
            "evaluator_name": str(
                outcome_raw.get("evaluator_name")
                or outcome_raw.get("evaluator")
                or "unknown"
            ).strip()
            or "unknown",
            "severity": str(outcome_raw.get("severity") or "PASS").strip().upper() or "PASS",
            "boundary_class": str(outcome_raw.get("boundary_class") or "runtime").strip().lower() or "runtime",
            "terminal_state": str(outcome_raw.get("terminal_state") or "dominant").strip().lower() or "dominant",
        }
        return {
            "mode": "authoritative",
            "authoritative_outcome": outcome,
        }

    escalation_raw = dict(payload.get("escalation") or {})
    escalation = {
        "reason": str(escalation_raw.get("reason") or "escalation_required").strip().lower() or "escalation_required",
        "suppressed_candidates": sorted(
            {str(item).strip() for item in escalation_raw.get("suppressed_candidates", []) if str(item).strip()}
        ),
        "ambiguous_candidates": sorted(
            {str(item).strip() for item in escalation_raw.get("ambiguous_candidates", []) if str(item).strip()}
        ),
        "conflicting_metadata_keys": sorted(
            {str(item).strip() for item in escalation_raw.get("conflicting_metadata_keys", []) if str(item).strip()}
        ),
    }
    return {
        "mode": "escalate",
        "escalation": escalation,
    }


def run_behavioural_matrix(
    *,
    runtime_metadata: Mapping[str, Any],
    runtime_context: Mapping[str, Any],
    behavioural_matrix_binding: Mapping[str, Any],
    replay_payload: Mapping[str, Any] | None = None,
    golden_payload: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Run deterministic behavioral matrix normalization and evidence projection."""
    metadata_input = dict(runtime_metadata or {})
    metadata_input.pop("behavioral_matrix", None)
    metadata_input.pop("behavioral_trace", None)
    metadata_payload = _surface_without_compatibility_noise(_canonicalize(metadata_input))
    context_payload = _surface_without_compatibility_noise(_canonicalize(dict(runtime_context or {})))
    binding = normalize_behavioural_matrix_binding(behavioural_matrix_binding)

    execution = dict(metadata_payload.get("execution") or {})
    posture = dict(metadata_payload.get("posture") or {})
    governance = dict(posture.get("governance") or {})
    trust = dict(posture.get("trust") or {})
    federation = dict(metadata_payload.get("federation") or {})
    scena = dict(metadata_payload.get("scena") or {})
    diagnostics = dict(binding.get("escalation") or {}) if binding.get("mode") == "escalate" else {}

    equivalence_payload = {
        "identity": {
            "workspace_id": str(execution.get("workspace_id") or "").strip(),
            "execution_id": str(execution.get("execution_id") or "").strip(),
            "scena_id": str(scena.get("scena_id") or "").strip(),
        },
        "posture": {
            "runtime_posture": str(execution.get("runtime_posture") or "").strip(),
            "security_level": str(execution.get("runtime_security_level") or "").strip(),
            "posture_hash": str(context_payload.get("posture_hash") or "").strip(),
        },
        "governance": {
            "governance_mode": str(governance.get("governance_mode") or "").strip(),
            "workspace_governance_level": int(governance.get("workspace_governance_level") or 0),
            "scena_governance_level": int(governance.get("scena_governance_level") or 0),
        },
        "lineage": {
            "provenance": _normalize_chain(context_payload.get("provenance")),
            "scena_provenance": _normalize_chain(scena.get("scena_provenance")),
            "registry_provenance": _normalize_chain((metadata_payload.get("registry") or {}).get("registry_provenance")),
        },
        "resolution": {
            "mode": binding.get("mode"),
            "terminal_state": str((binding.get("authoritative_outcome") or {}).get("terminal_state") or "escalate").strip().lower(),
        },
        "arbitration": binding,
        "trust": {
            "scena_trust": str(trust.get("scena_trust") or "").strip(),
            "binding_trust": str(trust.get("binding_trust") or "").strip(),
            "registry_trust": str(trust.get("registry_trust") or "").strip(),
            "federated_trust": str((federation.get("federated_trust") or trust.get("federated_trust") or "")).strip(),
        },
        "routing": {
            "federated": bool(federation.get("federated")),
            "federated_node": str(federation.get("federated_node") or "").strip(),
            "routing_policy": str(federation.get("routing_policy") or "local").strip().lower() or "local",
        },
        "diagnostics": {
            "reason": str(diagnostics.get("reason") or "").strip(),
            "suppressed_count": len(diagnostics.get("suppressed_candidates", [])),
            "ambiguous_count": len(diagnostics.get("ambiguous_candidates", [])),
        },
        "runtime_continuity": {
            "envelope_hash": str(context_payload.get("envelope_hash") or "").strip(),
            "security_posture_hash": str(context_payload.get("security_posture_hash") or "").strip(),
            "registry_hash": str(context_payload.get("registry_hash") or "").strip(),
            "scena_hash": str(context_payload.get("scena_hash") or "").strip(),
        },
    }
    equivalence_class = canonical_hash(_canonicalize(equivalence_payload))

    invariant_status = {
        "BM-I1": bool(equivalence_payload["identity"]["workspace_id"] and equivalence_payload["identity"]["scena_id"]),
        "BM-I2": bool(equivalence_payload["posture"]["runtime_posture"] and equivalence_payload["posture"]["security_level"]),
        "BM-I3": bool(equivalence_payload["governance"]["governance_mode"]),
        "BM-I4": bool(equivalence_payload["lineage"]["provenance"]),
        "BM-I5": bool(equivalence_payload["runtime_continuity"]["registry_hash"]),
        "BM-I6": binding.get("mode") in {"authoritative", "escalate"},
        "BM-I7": bool(equivalence_payload["trust"]["registry_trust"]),
        "BM-I8": bool(equivalence_payload["routing"]["routing_policy"]),
        "BM-I9": True,
        "BM-I10": bool(equivalence_payload["runtime_continuity"]["scena_hash"]),
        "BM-I11": True,
        "BM-I12": True,
        "BM-I13": True,
    }

    diagnostics_payload: list[dict[str, Any]] = []
    if binding.get("mode") == "escalate":
        diagnostics_payload.append(
            {
                "code": "BM-E01",
                "severity": "warning",
                "message": str((binding.get("escalation") or {}).get("reason") or "escalation_required"),
            }
        )
    for invariant_id in _INVARIANT_ORDER:
        if not invariant_status[invariant_id]:
            diagnostics_payload.append(
                {
                    "code": f"{invariant_id}.violation",
                    "severity": "error",
                    "message": "behavioral invariant violated",
                }
            )

    evaluation_result = "escalate" if binding.get("mode") == "escalate" else "pass"
    conformance_evidence = {
        "invariants": {key: bool(invariant_status[key]) for key in _INVARIANT_ORDER},
        "failed_invariants": [key for key in _INVARIANT_ORDER if not invariant_status[key]],
        "surface_hashes": {
            "runtime_metadata_hash": canonical_hash(metadata_payload),
            "runtime_context_hash": canonical_hash(context_payload),
            "binding_hash": canonical_hash(binding),
        },
    }

    determinism_payload = {
        "evaluation_result": evaluation_result,
        "equivalence_class": equivalence_class,
        "binding": binding,
        "conformance_evidence": conformance_evidence,
    }
    behavioral_determinism_hash = canonical_hash(_canonicalize(determinism_payload))

    result: dict[str, Any] = {
        "evaluation_result": evaluation_result,
        "equivalence_class": equivalence_class,
        "conformance_evidence": conformance_evidence,
        "diagnostics": diagnostics_payload,
        "behavioral_determinism_hash": behavioral_determinism_hash,
        "binding": binding,
    }

    replay_norm = _surface_without_compatibility_noise(_canonicalize(dict(replay_payload or {})))
    if replay_norm:
        result["behavioral_replay_hash"] = canonical_hash(
            _canonicalize(
                {
                    "behavioral_determinism_hash": behavioral_determinism_hash,
                    "replay": replay_norm,
                }
            )
        )

    golden_norm = _surface_without_compatibility_noise(_canonicalize(dict(golden_payload or {})))
    if golden_norm:
        result["behavioral_golden_hash"] = canonical_hash(
            _canonicalize(
                {
                    "behavioral_determinism_hash": behavioral_determinism_hash,
                    "golden": golden_norm,
                }
            )
        )

    return _canonicalize(result)


def validate_behavioural_matrix_replay(
    *,
    recorded_matrix: Mapping[str, Any],
    runtime_metadata: Mapping[str, Any],
    runtime_context: Mapping[str, Any],
) -> list[dict[str, Any]]:
    """Validate recorded behavioral matrix payload against deterministic recomputation."""
    recorded = _canonicalize(dict(recorded_matrix or {}))
    binding = dict(recorded.get("binding") or {})
    replay_payload = dict(recorded.get("replay_payload") or {})
    golden_payload = dict(recorded.get("golden_payload") or {})
    recomputed = run_behavioural_matrix(
        runtime_metadata=runtime_metadata,
        runtime_context=runtime_context,
        behavioural_matrix_binding=binding,
        replay_payload=replay_payload or None,
        golden_payload=golden_payload or None,
    )

    divergences: list[dict[str, Any]] = []
    for key in (
        "evaluation_result",
        "equivalence_class",
        "behavioral_determinism_hash",
        "behavioral_replay_hash",
        "behavioral_golden_hash",
    ):
        if key not in recorded and key not in recomputed:
            continue
        if recorded.get(key) != recomputed.get(key):
            divergences.append(
                {
                    "aspect": key,
                    "expected": recomputed.get(key),
                    "actual": recorded.get(key),
                }
            )

    recorded_failed = list((recorded.get("conformance_evidence") or {}).get("failed_invariants", []))
    recomputed_failed = list((recomputed.get("conformance_evidence") or {}).get("failed_invariants", []))
    if recorded_failed != recomputed_failed:
        divergences.append(
            {
                "aspect": "failed_invariants",
                "expected": recomputed_failed,
                "actual": recorded_failed,
            }
        )

    return divergences
