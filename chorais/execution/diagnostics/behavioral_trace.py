"""X.8.13.2 behavioral trace projection.

Produces deterministic trace payloads from behavioral matrix evaluation outputs.
"""

from __future__ import annotations

from typing import Any, Mapping

from chorais.runtime.replay_contract import canonical_hash


def emit_behavioural_trace(
    *,
    phase: str,
    behavioural_matrix_result: Mapping[str, Any],
    runtime_metadata: Mapping[str, Any],
    runtime_context: Mapping[str, Any],
) -> dict[str, Any]:
    """Emit deterministic behavioral trace payload."""
    execution = dict(runtime_metadata.get("execution") or {})
    binding = dict(behavioural_matrix_result.get("binding") or {})
    evidence = dict(behavioural_matrix_result.get("conformance_evidence") or {})

    trace_payload = {
        "phase": str(phase).strip().lower(),
        "workspace_id": str(execution.get("workspace_id") or "").strip(),
        "execution_id": str(execution.get("execution_id") or "").strip(),
        "timestamp_recorded": str(execution.get("timestamp_recorded") or "").strip(),
        "behavioural_mode": str(binding.get("mode") or "").strip(),
        "evaluation_result": str(behavioural_matrix_result.get("evaluation_result") or "").strip(),
        "equivalence_class": str(behavioural_matrix_result.get("equivalence_class") or "").strip(),
        "determinism_hash": str(behavioural_matrix_result.get("behavioral_determinism_hash") or "").strip(),
        "failed_invariants": list(evidence.get("failed_invariants") or []),
        "runtime_posture_hash": str(runtime_context.get("posture_hash") or "").strip(),
        "runtime_security_posture_hash": str(runtime_context.get("security_posture_hash") or "").strip(),
    }
    trace_payload["trace_id"] = canonical_hash(trace_payload)
    return trace_payload
