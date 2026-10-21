"""Hand-authored debugger-v1 payload fixtures (RET-1).

The debugger-v1 suites previously sourced their envelope payloads from the
dormant ``chord.pipeline_v2`` compile path (retired with RET-1 items D/G).
These payloads are the debugger's own input contract — timeline plus
``scena_evaluator_envelope`` plus ``evaluator_runtime_envelope`` — authored
directly so retained debugger coverage no longer depends on dormant
machinery. Values mirror the payload shapes the debugger engines consume.
"""


def debugger_envelope_payloads() -> tuple[dict[str, object], dict[str, object]]:
    """Return a deterministic (scena_evaluator_envelope, evaluator_runtime_envelope) pair."""
    scena_evaluator_envelope: dict[str, object] = {
        "name": "RuntimeDebuggerPipeline",
        "version": "1.0.0",
        "stages": ["Scena", "IR", "Effective"],
        "metadata": {
            "schema_version": "debugger-payload/1.0",
            "profile_id": "determinism.debugger.v1",
            "routing_markers": {"entry_stage": "scena__0", "run_target": "Suite@1.0"},
            "determinism_markers": {
                "ordering_profile": "source-order+lexical",
                "canonicalization_version": "1.0",
                "semantic_digest": "debugger-fixture-semantic",
            },
            "persona": {
                "persona_id": "runtime.debugger",
                "policy_version": "v1",
                "scope": "runtime",
            },
            "capability": {
                "capability_id": "runtime.debugger.inspect",
                "provider_candidates": ["builtin"],
            },
            "distributed": {
                "partition_key": "partition.alpha",
                "reconcile_key": "reconcile.alpha",
                "commit_key": "commit.alpha",
                "replay_collector": "collector.alpha",
                "vector": [],
            },
            "replay": {"schema": "debugger-payload-replay/1.0"},
        },
    }
    evaluator_runtime_envelope: dict[str, object] = {
        "execution_intent": {
            "run_target": "Suite@1.0",
            "entry_stage": "scena__0",
            "stage_vector": ["Scena", "IR", "Effective"],
            "transition_vector": [
                {"from": "Scena", "to": "IR", "kind": "goto"},
                {"from": "IR", "to": "Effective", "kind": "goto"},
            ],
        },
        "metadata": {
            "determinism_profile": {
                "profile_id": "determinism.debugger.v1",
                "ordering_profile": "source-order+lexical",
                "canonicalization_version": "1.0",
                "semantic_digest": "debugger-fixture-semantic",
                "metadata_digest": "debugger-fixture-metadata",
            },
            "persona": {
                "persona_id": "runtime.debugger",
                "policy_version": "v1",
                "scope": "runtime",
            },
            "capability": {
                "capability_id": "runtime.debugger.inspect",
                "provider_candidates": ["builtin"],
            },
            "distributed": {
                "partition_key": "partition.alpha",
                "lease_key": "lease.alpha",
                "commit_key": "commit.alpha",
                "reconcile_key": "reconcile.alpha",
                "replay_collector": "collector.alpha",
                "vector": [],
            },
            "replay": {
                "mode": "strict",
                "semantic_digest": "debugger-fixture-semantic",
                "ordering_digest": "debugger-fixture-ordering",
                "transition_vector_digest": "debugger-fixture-transitions",
            },
        },
        "source_envelope_digest": "debugger-fixture-source-envelope",
    }
    return scena_evaluator_envelope, evaluator_runtime_envelope


__all__ = ["debugger_envelope_payloads"]