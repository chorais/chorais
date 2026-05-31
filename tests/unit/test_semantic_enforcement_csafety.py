from __future__ import annotations

from dataclasses import replace
import unittest

from chord.ir.types import (
    MapIR,
    MetadataIR,
    RunChorusIR,
    ScenaIR,
    StageIR,
    StringIR,
    TransitionIR,
    InvocationIR,
)
from chord.pipeline_v2 import (
    CapabilityMetadataV2,
    ScenaIRv2,
    compile_scena_ir_v2,
    enforce_semantic_safety,
)
from chord.pipeline_v2.types import TransitionIRv2


def _metadata_ir() -> MetadataIR:
    return MetadataIR(
        values={
            "schema_version": StringIR("effective-ir-v2/1.0"),
            "persona": MapIR(
                entries={
                    "persona_id": StringIR("persona.compiler"),
                    "policy_version": StringIR("v1"),
                    "scope": StringIR("compiler"),
                }
            ),
            "capability": MapIR(
                entries={
                    "capability_id": StringIR("cap.compiler"),
                    "provider_candidates": StringIR("builtin"),
                }
            ),
            "distributed": MapIR(
                entries={
                    "partition_key": StringIR("partition.alpha"),
                    "lease_key": StringIR("lease.alpha"),
                    "commit_key": StringIR("commit.alpha"),
                    "reconcile_key": StringIR("reconcile.alpha"),
                    "replay_collector": StringIR("collector.alpha"),
                    "vector": StringIR("v1"),
                }
            ),
            "determinism": MapIR(
                entries={
                    "profile_id": StringIR("determinism.v2"),
                    "ordering_profile": StringIR("source-order+lexical"),
                    "canonicalization_version": StringIR("1.0"),
                    "replay_mode": StringIR("strict"),
                }
            ),
            "replay": MapIR(entries={"schema": StringIR("replay-v2")}),
            "governance": MapIR(entries={"profile": StringIR("strict")}),
        }
    )


def _sample_scena_ir() -> ScenaIR:
    return ScenaIR(
        name="SafetyScena",
        version="1.0.0",
        run=RunChorusIR(name="RuntimeChorus", version="1.0"),
        metadata=_metadata_ir(),
        stages={
            "start__1": StageIR(
                id="start__1",
                name="Start",
                source_order=1,
                invocations=[InvocationIR(kind="tool", target="lint", arguments={"mode": StringIR("strict")}, source_order=0)],
                transitions=[TransitionIR(kind="goto", target_stage="end__2", source_order=0)],
            ),
            "end__2": StageIR(
                id="end__2",
                name="End",
                source_order=2,
                invocations=[],
                transitions=[],
            ),
        },
        entry_stage="start__1",
    )


class TestSemanticEnforcementCSafety(unittest.TestCase):
    def test_valid_pipeline_has_deterministic_report(self) -> None:
        result = compile_scena_ir_v2(_sample_scena_ir())
        report = enforce_semantic_safety(result.ir_v2, result.effective_ir_v2)
        self.assertEqual(report.summary["total"], 0)

        repeat = enforce_semantic_safety(result.ir_v2, result.effective_ir_v2)
        self.assertEqual(report.summary["digest"], repeat.summary["digest"])
        self.assertEqual(report.diagnostics, repeat.diagnostics)

    def test_unreachable_stage_and_transition(self) -> None:
        result = compile_scena_ir_v2(_sample_scena_ir())
        dead_stage = replace(
            result.ir_v2.stages[1],
            id="dead__9",
            name="Dead",
            source_order=9,
            transitions=(TransitionIRv2(kind="goto", target_stage_id="start__1", predicate=None, source_order=0),),
        )
        broken_ir = replace(result.ir_v2, stages=(result.ir_v2.stages[0], dead_stage))
        broken_effective = replace(result.effective_ir_v2, stages=(result.effective_ir_v2.stages[0], replace(result.effective_ir_v2.stages[1], id="dead__9", name="Dead", source_order=9, transitions=())))

        report = enforce_semantic_safety(broken_ir, broken_effective)
        codes = [item.code for item in report.diagnostics]
        self.assertIn("E-CSAF-STAGE-UNREACHABLE", codes)
        self.assertIn("E-CSAF-TRANSITION-UNREACHABLE", codes)

    def test_invalid_transition_target_and_nondeterministic_transitions(self) -> None:
        result = compile_scena_ir_v2(_sample_scena_ir())
        bad_stage = replace(
            result.ir_v2.stages[0],
            transitions=(
                TransitionIRv2(kind="goto", target_stage_id="missing", predicate=None, source_order=0),
                TransitionIRv2(kind="goto", target_stage_id="end__2", predicate=None, source_order=1),
            ),
        )
        broken_ir = replace(result.ir_v2, stages=(bad_stage, result.ir_v2.stages[1]))
        report = enforce_semantic_safety(broken_ir, result.effective_ir_v2)
        codes = [item.code for item in report.diagnostics]
        self.assertIn("E-CSAF-TRANSITION-INVALID-TARGET", codes)
        self.assertIn("E-CSAF-DET-NONDETERMINISTIC-TRANSITION", codes)

    def test_persona_capability_and_distributed_constraints(self) -> None:
        result = compile_scena_ir_v2(_sample_scena_ir())
        broken_ir = replace(
            result.ir_v2,
            persona=replace(result.ir_v2.persona, persona_id=""),
            capability=CapabilityMetadataV2(capability_id="cap.compiler", provider_candidates=("z", "a", "a")),
            distributed=replace(result.ir_v2.distributed, reconcile_key=""),
        )
        report = enforce_semantic_safety(broken_ir, result.effective_ir_v2)
        codes = [item.code for item in report.diagnostics]
        self.assertIn("E-CSAF-PERSONA-INVALID", codes)
        self.assertIn("E-CSAF-DET-NONDETERMINISTIC-CAP-ROUTING", codes)
        self.assertIn("E-CSAF-DIST-METADATA-INVALID", codes)

    def test_scena_surfaces_validation_and_binding_mismatch(self) -> None:
        result = compile_scena_ir_v2(_sample_scena_ir())
        new_extra = dict(result.ir_v2.metadata.extra)
        surfaces = dict(new_extra.get("scena_surfaces", {}))
        surfaces["run"] = {"target": "BrokenTarget"}
        surfaces["uses"] = {"persona": ["persona.compiler"], "unknown_kind": ["x"]}
        surfaces["allow"] = {"assemblies": ["alpha"]}
        surfaces["deny"] = {"assemblies": ["alpha"]}
        new_extra["scena_surfaces"] = surfaces
        broken_ir = replace(result.ir_v2, metadata=replace(result.ir_v2.metadata, extra=new_extra))

        report = enforce_semantic_safety(broken_ir, result.effective_ir_v2)
        codes = [item.code for item in report.diagnostics]
        self.assertIn("E-CSAF-RUN-BINDING-INVALID", codes)
        self.assertIn("E-CSAF-ASSEMBLY-EXPANSION-INVALID", codes)
        self.assertIn("E-CSAF-DIST-SAFETY-CONFLICT", codes)


if __name__ == "__main__":
    unittest.main()
