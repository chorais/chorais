from __future__ import annotations

from dataclasses import replace
import unittest

from chord.ir.types import (
    MapIR,
    MetadataIR,
    ScenaIR,
    StageGovernanceIR,
    StageIR,
    StringIR,
    TransitionIR,
    InvocationIR,
    RunChorusIR,
)
from chord.pipeline_v2 import (
    CompilerPipelineV2Error,
    compile_scena_ir_v2,
    lower_scena_ir_to_ir_v2,
    project_effective_ir_v2_to_semantic_scena,
    project_ir_v2_to_effective_ir_v2,
)
from chord.pipeline_v2.ordering import canonical_digest
from chord.pipeline_v2.types import (
    CapabilityMetadataV2,
    DeterminismMetadataV2,
    DistributedLineageV2,
    InvocationIRv2,
    MetadataV2,
    PersonaMetadataV2,
    ScenaIRv2,
    StageIRv2,
    TransitionIRv2,
)


def _metadata_ir() -> MetadataIR:
    return MetadataIR(
        values={
            "schema_version": StringIR("effective-ir-v2/1.0"),
            "persona": MapIR(
                entries={
                    "persona_id": StringIR("compiler.impl"),
                    "policy_version": StringIR("v2.4"),
                    "scope": StringIR("compiler"),
                }
            ),
            "capability": MapIR(
                entries={
                    "capability_id": StringIR("compile.pipeline.v2"),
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
                }
            ),
            "determinism": MapIR(
                entries={
                    "profile_id": StringIR("determinism.v2.4"),
                    "ordering_profile": StringIR("source-order+lexical"),
                    "canonicalization_version": StringIR("1.0"),
                    "replay_mode": StringIR("strict"),
                }
            ),
            "replay": MapIR(entries={"schema": StringIR("replay-v2")}),
            "governance": MapIR(entries={"policy": StringIR("strict")}),
        }
    )


def _sample_scena_ir() -> ScenaIR:
    return ScenaIR(
        name="CompilerPipeline",
        version="2.4.0",
        run=RunChorusIR(name="Suite", version="1.0"),
        metadata=_metadata_ir(),
        stages={
            "validate__1": StageIR(
                id="validate__1",
                name="Validate",
                source_order=1,
                invocations=[
                    InvocationIR(kind="tool", target="lint", arguments={"mode": StringIR("strict")}, source_order=1),
                    InvocationIR(kind="memory", target="cache", arguments={"scope": StringIR("build")}, source_order=0),
                ],
                transitions=[
                    TransitionIR(kind="goto", target_stage="emit__2", source_order=0),
                ],
                governance=StageGovernanceIR(metadata={"gate": StringIR("compile")}),
            ),
            "emit__2": StageIR(
                id="emit__2",
                name="Emit",
                source_order=2,
                invocations=[InvocationIR(kind="tool", target="emit", arguments={}, source_order=0)],
                transitions=[],
            ),
        },
        entry_stage="validate__1",
    )


class TestB24Lowering(unittest.TestCase):
    def _assert_canonical_error(self, error: CompilerPipelineV2Error, *, code: str, family: str, boundary: str) -> None:
        envelope = error.envelope
        self.assertEqual(envelope.code, code)
        self.assertEqual(envelope.family, family)
        self.assertEqual(envelope.semantic_boundary, boundary)
        self.assertEqual(list(envelope.metadata.keys()), sorted(envelope.metadata.keys()))

    def test_scena_to_ir_v2_mapping_and_metadata_propagation(self) -> None:
        ir_v2 = lower_scena_ir_to_ir_v2(_sample_scena_ir())

        self.assertEqual(ir_v2.name, "CompilerPipeline")
        self.assertEqual(ir_v2.entry_stage_id, "validate__1")
        self.assertEqual(ir_v2.persona.persona_id, "compiler.impl")
        self.assertEqual(ir_v2.distributed.partition_key, "partition.alpha")
        self.assertEqual(ir_v2.determinism.profile_id, "determinism.v2.4")

    def test_scena_to_ir_v2_deterministic_ordering(self) -> None:
        ir_v2 = lower_scena_ir_to_ir_v2(_sample_scena_ir())
        stage = next(stage for stage in ir_v2.stages if stage.id == "validate__1")
        self.assertEqual([inv.kind for inv in stage.invocations], ["memory", "tool"])

    def test_lowering_unknown_transition_target_raises_canonical_error(self) -> None:
        scena = _sample_scena_ir()
        scena.stages["validate__1"].transitions.append(TransitionIR(kind="goto", target_stage="missing", source_order=2))
        with self.assertRaises(CompilerPipelineV2Error) as err:
            lower_scena_ir_to_ir_v2(scena)
        self._assert_canonical_error(
            err.exception,
            code="E-IR-IDENTITY-UNKNOWN-TRANSITION-TARGET",
            family="E-IR-IDENTITY",
            boundary="scena_to_ir_v2",
        )

    def test_lowering_missing_schema_version_raises_canonical_error(self) -> None:
        scena = _sample_scena_ir()
        del scena.metadata.values["schema_version"]
        with self.assertRaises(CompilerPipelineV2Error) as err:
            lower_scena_ir_to_ir_v2(scena)
        self._assert_canonical_error(
            err.exception,
            code="E-IR-METADATA-MISSING-SCHEMA-VERSION",
            family="E-IR-METADATA",
            boundary="scena_to_ir_v2",
        )

    def test_lowering_missing_determinism_profile_raises_canonical_error(self) -> None:
        scena = _sample_scena_ir()
        scena.metadata.values["determinism"] = MapIR(
            entries={
                "profile_id": StringIR(""),
                "ordering_profile": StringIR("source-order+lexical"),
                "canonicalization_version": StringIR("1.0"),
                "replay_mode": StringIR("strict"),
            }
        )
        with self.assertRaises(CompilerPipelineV2Error) as err:
            lower_scena_ir_to_ir_v2(scena)
        self._assert_canonical_error(
            err.exception,
            code="E-IR-METADATA-MISSING-DETERMINISM-PROFILE",
            family="E-IR-METADATA",
            boundary="scena_to_ir_v2",
        )

    def test_lowering_unknown_entry_stage_raises_canonical_error(self) -> None:
        scena = _sample_scena_ir()
        scena.entry_stage = "missing"
        with self.assertRaises(CompilerPipelineV2Error) as err:
            lower_scena_ir_to_ir_v2(scena)
        self._assert_canonical_error(
            err.exception,
            code="E-IR-IDENTITY-UNKNOWN-ENTRY-STAGE",
            family="E-IR-IDENTITY",
            boundary="scena_to_ir_v2",
        )


class TestB24Projection(unittest.TestCase):
    def _assert_canonical_error(self, error: CompilerPipelineV2Error, *, code: str, family: str) -> None:
        envelope = error.envelope
        self.assertEqual(envelope.code, code)
        self.assertEqual(envelope.family, family)
        self.assertEqual(envelope.semantic_boundary, "ir_v2_to_effective_ir_v2")
        self.assertEqual(list(envelope.metadata.keys()), sorted(envelope.metadata.keys()))

    def test_ir_v2_to_effective_ir_v2_projection(self) -> None:
        ir_v2 = lower_scena_ir_to_ir_v2(_sample_scena_ir())
        effective = project_ir_v2_to_effective_ir_v2(ir_v2)
        self.assertEqual(effective.name, ir_v2.name)
        self.assertEqual(effective.metadata.schema_version, "effective-ir-v2/1.0")
        self.assertEqual(effective.persona.persona_id, "compiler.impl")

    def test_projection_missing_schema_version_raises_canonical_error(self) -> None:
        ir_v2 = lower_scena_ir_to_ir_v2(_sample_scena_ir())
        broken = replace(ir_v2, metadata=replace(ir_v2.metadata, schema_version=""))
        with self.assertRaises(CompilerPipelineV2Error) as err:
            project_ir_v2_to_effective_ir_v2(broken)
        self._assert_canonical_error(err.exception, code="E-EIR-METADATA-MISSING-SCHEMA-VERSION", family="E-EIR-METADATA")

    def test_projection_invalid_schema_version_raises_canonical_error(self) -> None:
        ir_v2 = lower_scena_ir_to_ir_v2(_sample_scena_ir())
        broken = replace(ir_v2, metadata=replace(ir_v2.metadata, schema_version="invalid/1.0"))
        with self.assertRaises(CompilerPipelineV2Error) as err:
            project_ir_v2_to_effective_ir_v2(broken)
        self._assert_canonical_error(err.exception, code="E-EIR-METADATA-INVALID-SCHEMA-VERSION", family="E-EIR-METADATA")

    def test_projection_unknown_entry_stage_raises_canonical_error(self) -> None:
        ir_v2 = lower_scena_ir_to_ir_v2(_sample_scena_ir())
        broken = replace(ir_v2, entry_stage_id="missing")
        with self.assertRaises(CompilerPipelineV2Error) as err:
            project_ir_v2_to_effective_ir_v2(broken)
        self._assert_canonical_error(err.exception, code="E-EIR-PROJECTION-UNKNOWN-ENTRY-STAGE", family="E-EIR-PROJECTION")


class TestB24Determinism(unittest.TestCase):
    def test_repeated_run_equivalence_and_digest_stability(self) -> None:
        first = compile_scena_ir_v2(_sample_scena_ir())
        second = compile_scena_ir_v2(_sample_scena_ir())

        self.assertEqual(first.ir_v2, second.ir_v2)
        self.assertEqual(first.effective_ir_v2, second.effective_ir_v2)
        self.assertEqual(first.semantic_scena_v2.digests, second.semantic_scena_v2.digests)

    def test_replay_equivalence_surfaces_present(self) -> None:
        result = compile_scena_ir_v2(_sample_scena_ir())
        replay = result.evaluator_runtime_envelope["metadata"]["replay"]
        self.assertIn("semantic_digest", replay)
        self.assertIn("ordering_digest", replay)
        self.assertIn("transition_vector_digest", replay)

    def test_runtime_envelope_deterministic_across_runs(self) -> None:
        first = compile_scena_ir_v2(_sample_scena_ir())
        second = compile_scena_ir_v2(_sample_scena_ir())
        self.assertEqual(first.evaluator_runtime_envelope, second.evaluator_runtime_envelope)
        self.assertEqual(first.scena_evaluator_envelope, second.scena_evaluator_envelope)


class TestB24Distributed(unittest.TestCase):
    def test_distributed_lineage_and_handoff_metadata(self) -> None:
        result = compile_scena_ir_v2(_sample_scena_ir())
        distributed = result.evaluator_runtime_envelope["metadata"]["distributed"]
        self.assertEqual(distributed["partition_key"], "partition.alpha")
        self.assertEqual(distributed["replay_collector"], "collector.alpha")


class TestB24ContractCompliance(unittest.TestCase):
    def test_scena_evaluator_contract_semantics(self) -> None:
        result = compile_scena_ir_v2(_sample_scena_ir())
        metadata = result.scena_evaluator_envelope["metadata"]
        self.assertEqual(metadata["schema_version"], "effective-ir-v2/1.0")
        self.assertEqual(metadata["profile_id"], "determinism.v2.4")
        self.assertEqual(metadata["routing_markers"]["entry_stage"], "validate__1")
        self.assertEqual(metadata["routing_markers"]["run_target"], "Suite@1.0")
        self.assertEqual(metadata["determinism_markers"]["semantic_digest"], result.semantic_scena_v2.digests["semantic"])
        self.assertEqual(metadata["persona"]["persona_id"], "compiler.impl")
        self.assertEqual(metadata["capability"]["capability_id"], "compile.pipeline.v2")
        self.assertEqual(metadata["capability"]["provider_candidates"], ["builtin"])

    def test_evaluator_runtime_contract_semantics(self) -> None:
        result = compile_scena_ir_v2(_sample_scena_ir())
        metadata = result.evaluator_runtime_envelope["metadata"]
        execution_intent = result.evaluator_runtime_envelope["execution_intent"]

        self.assertEqual(metadata["determinism_profile"]["profile_id"], "determinism.v2.4")
        self.assertEqual(metadata["determinism_profile"]["semantic_digest"], result.semantic_scena_v2.digests["semantic"])
        self.assertEqual(metadata["determinism_profile"]["metadata_digest"], result.semantic_scena_v2.digests["metadata"])
        self.assertEqual(metadata["persona"]["scope"], "compiler")
        self.assertEqual(metadata["capability"]["provider_candidates"], ["builtin"])
        self.assertEqual(metadata["distributed"]["partition_key"], "partition.alpha")
        self.assertEqual(metadata["replay"]["mode"], "strict")
        self.assertEqual(
            metadata["replay"]["transition_vector_digest"],
            canonical_digest(execution_intent["transition_vector"]),
        )


class TestB24ProjectionErrors(unittest.TestCase):
    def test_projection_unknown_target_stage_raises(self) -> None:
        broken = ScenaIRv2(
            name="Broken",
            version="1.0",
            entry_stage_id="a__0",
            run_target="Suite@1.0",
            stages=(
                StageIRv2(
                    id="a__0",
                    name="A",
                    source_order=0,
                    invocations=(InvocationIRv2(kind="tool", target="echo", arguments={}, source_order=0),),
                    transitions=(TransitionIRv2(kind="goto", target_stage_id="missing", predicate=None, source_order=0),),
                ),
            ),
            metadata=MetadataV2(schema_version="effective-ir-v2/1.0"),
            persona=PersonaMetadataV2(persona_id="p", policy_version="v", scope="s"),
            capability=CapabilityMetadataV2(capability_id="c", provider_candidates=("builtin",)),
            distributed=DistributedLineageV2(
                partition_key="p",
                lease_key="l",
                commit_key="c",
                reconcile_key="r",
                replay_collector="rc",
            ),
            determinism=DeterminismMetadataV2(
                profile_id="d",
                ordering_profile="o",
                canonicalization_version="1.0",
                replay_mode="strict",
            ),
        )
        with self.assertRaises(CompilerPipelineV2Error) as err:
            project_ir_v2_to_effective_ir_v2(broken)
        self.assertEqual(err.exception.envelope.code, "E-EIR-PROJECTION-UNKNOWN-TARGET-STAGE")

    def test_projection_requires_provider_candidates_when_invocations_exist(self) -> None:
        broken = ScenaIRv2(
            name="Broken",
            version="1.0",
            entry_stage_id="a__0",
            run_target="Suite@1.0",
            stages=(
                StageIRv2(
                    id="a__0",
                    name="A",
                    source_order=0,
                    invocations=(InvocationIRv2(kind="tool", target="echo", arguments={}, source_order=0),),
                    transitions=(),
                ),
            ),
            metadata=MetadataV2(schema_version="effective-ir-v2/1.0"),
            persona=PersonaMetadataV2(persona_id="p", policy_version="v", scope="s"),
            capability=CapabilityMetadataV2(capability_id="c"),
            distributed=DistributedLineageV2(
                partition_key="p",
                lease_key="l",
                commit_key="c",
                reconcile_key="r",
                replay_collector="rc",
            ),
            determinism=DeterminismMetadataV2(
                profile_id="d",
                ordering_profile="o",
                canonicalization_version="1.0",
                replay_mode="strict",
            ),
        )
        with self.assertRaises(CompilerPipelineV2Error) as err:
            project_ir_v2_to_effective_ir_v2(broken)
        self.assertEqual(err.exception.envelope.code, "E-EIR-CAPABILITY-PROVIDERS-REQUIRED")


class TestB24ContractMapping(unittest.TestCase):
    def test_lowering_maps_scena_operational_surfaces_into_metadata(self) -> None:
        ir_v2 = lower_scena_ir_to_ir_v2(_sample_scena_ir())
        extra = ir_v2.metadata.extra
        self.assertIn("scena_surfaces", extra)
        self.assertIn("persona_surfaces", extra)
        self.assertIn("capability_surfaces", extra)

        scena_surfaces = extra["scena_surfaces"]
        self.assertIn("resources", scena_surfaces)
        self.assertIn("providers", scena_surfaces)
        self.assertIn("memory", scena_surfaces)
        self.assertIn("safety", scena_surfaces)
        self.assertIn("ingress", scena_surfaces)
        self.assertIn("allow", scena_surfaces)
        self.assertIn("deny", scena_surfaces)
        self.assertIn("registry", scena_surfaces)
        self.assertIn("run", scena_surfaces)


class TestB24PersonaCapabilityEnforcement(unittest.TestCase):
    def _base_effective(self):
        return compile_scena_ir_v2(_sample_scena_ir()).effective_ir_v2

    def test_semantic_projection_requires_persona_markers(self) -> None:
        effective = self._base_effective()
        broken = replace(effective, persona=replace(effective.persona, persona_id=""))
        with self.assertRaises(CompilerPipelineV2Error) as err:
            project_effective_ir_v2_to_semantic_scena(broken)
        self.assertEqual(err.exception.envelope.code, "E-SCENA-SEMANTIC-MISSING-PERSONA")
        self.assertEqual(err.exception.envelope.family, "E-SCENA-SEMANTIC")

    def test_semantic_projection_requires_capability_id_for_invocations(self) -> None:
        effective = self._base_effective()
        broken = replace(effective, capability=replace(effective.capability, capability_id=""))
        with self.assertRaises(CompilerPipelineV2Error) as err:
            project_effective_ir_v2_to_semantic_scena(broken)
        self.assertEqual(err.exception.envelope.code, "E-SCENA-SEMANTIC-MISSING-CAPABILITY")
        self.assertEqual(err.exception.envelope.family, "E-SCENA-SEMANTIC")

    def test_semantic_projection_requires_provider_candidates_for_provider_bound_invocations(self) -> None:
        effective = self._base_effective()
        broken = replace(effective, capability=replace(effective.capability, provider_candidates=()))
        with self.assertRaises(CompilerPipelineV2Error) as err:
            project_effective_ir_v2_to_semantic_scena(broken)
        self.assertEqual(err.exception.envelope.code, "E-SCENA-SEMANTIC-CAPABILITY-PROVIDERS-REQUIRED")
        self.assertEqual(err.exception.envelope.family, "E-SCENA-SEMANTIC")


if __name__ == "__main__":
    unittest.main()
