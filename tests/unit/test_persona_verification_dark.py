from __future__ import annotations

import unittest

from chorais.persona import (
    PersonaScenaIRSurface,
    CapabilityBindings,
    CapabilityIdentity,
    CapabilityInference,
    CapabilityLineage,
    CapabilityRecord,
    CapabilityResolution,
    PersonaRouteEdge,
    PersonaRouteNode,
    PersonaRoutingGraph,
    enforce_persona_semantic_safety,
)


class TestPersonaVerificationDark(unittest.TestCase):
    def test_dark_contract_violations_emit_expected_deterministic_diagnostics(self) -> None:
        graph = PersonaRoutingGraph(
            nodes=(
                PersonaRouteNode(persona_id="persona.root@1.0", capabilities=("tool.search",), metadata={}),
                PersonaRouteNode(persona_id="persona.unreachable@1.0", capabilities=("tool.dead",), metadata={"persona": {"scope": "x"}}),
            ),
            edges=(
                PersonaRouteEdge(
                    edge_id="edge.invalid",
                    from_persona_id="persona.root@1.0",
                    to_persona_id="persona.ghost@1.0",
                    precedence=10,
                ),
                PersonaRouteEdge(
                    edge_id="edge.unreachable",
                    from_persona_id="persona.dead@1.0",
                    to_persona_id="persona.root@1.0",
                    precedence=20,
                ),
            ),
        )

        bad_lineage = CapabilityLineage(
            root_persona_id="persona.root@1.0",
            resolved_persona_id="persona.root@1.0",
            persona_path=("persona.root@1.0", "persona.root@1.0"),
            edge_path=(),
            capability_path=("tool.search", "tool.search"),
            lineage_digest="bad",
        )
        resolution = CapabilityResolution(
            root_persona_id="persona.root@1.0",
            resolved_persona_id="persona.root@1.0",
            ordered_capabilities=(
                CapabilityRecord(identity=CapabilityIdentity(capability_id="tool.search"), lineage=bad_lineage, precedence=1),
                CapabilityRecord(identity=CapabilityIdentity(capability_id="tool.search"), lineage=bad_lineage, precedence=0),
            ),
            lineage=bad_lineage,
            metadata={
                "capability": {"resolved_count": 1, "resolved_ids": ["tool.search"]},
                "lineage": {"lineage_digest": "broken"},
            },
        )
        inferred = (
            CapabilityInference(capability_id="", source="persona.metadata", evidence="bad"),
            CapabilityInference(capability_id="tool.search", source="persona.metadata", evidence="dup"),
            CapabilityInference(capability_id="tool.search", source="persona.metadata", evidence="dup"),
        )
        bindings = CapabilityBindings(
            persona_binding={
                "persona_id": "persona.other@1.0",
                "lineage_digest": "broken",
                "capability_ids": ["tool.other"],
                "metadata": {},
            },
            scena_binding={
                "invocation_bindings": [
                    {"invocation_id": "b", "capability_id": "tool.other", "lineage_digest": "bad"},
                    {"invocation_id": "a", "capability_id": "", "lineage_digest": "bad"},
                ],
                "metadata": {},
            },
            ir_binding={
                "capability": {"capability_id": "tool.other", "provider_candidates": ["z", "a", "a"]},
                "extra": {"lineage": {"lineage_digest": "wrong"}},
            },
        )

        report = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            inferred=inferred,
            resolution=resolution,
            bindings=bindings,
            scena_invocations=(
                {"id": "a", "kind": "tool", "target": "search", "capability_id": "tool.search"},
            ),
            distributed_metadata={"partition_key": "only"},
            forbidden_persona_capabilities=(("persona.root@1.0", "tool.search"),),
        )

        codes = [item.code for item in report.diagnostics]
        expected_subset = {
            "E-PSAF-ROUTING-INVALID-TARGET",
            "E-PSAF-ROUTING-UNREACHABLE-NODE",
            "E-PSAF-ROUTING-UNREACHABLE-EDGE",
            "E-PSAF-LINEAGE-INVALID-INHERITANCE-CHAIN",
            "E-PSAF-CAP-INFERENCE-EMPTY",
            "E-PSAF-CAP-INFERENCE-DUPLICATE",
            "E-PSAF-CAP-RESOLUTION-DUPLICATE",
            "E-PSAF-CAP-LINEAGE-DIGEST",
            "E-PSAF-COMPAT-PERSONA-METADATA",
            "E-PSAF-COMPAT-FORBIDDEN-COMBINATION",
            "E-PSAF-BIND-SCENA-CAPABILITY",
            "E-PSAF-BIND-IR-CAPABILITY-ID",
            "E-PSAF-DET-IR-PROVIDER-ORDER",
            "E-PSAF-DIST-MISSING-KEY",
        }
        self.assertTrue(expected_subset.issubset(set(codes)))

        first_signature = [
            (d.code, d.family, d.severity, d.surface, d.path, d.message, tuple(sorted(d.metadata.items())))
            for d in report.diagnostics
        ]
        second = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            inferred=inferred,
            resolution=resolution,
            bindings=bindings,
            scena_invocations=(
                {"id": "a", "kind": "tool", "target": "search", "capability_id": "tool.search"},
            ),
            distributed_metadata={"partition_key": "only"},
            forbidden_persona_capabilities=(("persona.root@1.0", "tool.search"),),
        )
        second_signature = [
            (d.code, d.family, d.severity, d.surface, d.path, d.message, tuple(sorted(d.metadata.items())))
            for d in second.diagnostics
        ]
        self.assertEqual(first_signature, second_signature)
        self.assertEqual(report.summary["digest"], second.summary["digest"])


if __name__ == "__main__":
    unittest.main()
