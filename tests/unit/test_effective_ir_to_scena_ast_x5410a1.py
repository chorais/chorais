from __future__ import annotations

import unittest

from chord.ir.types import (
    DependencyIR,
    InvocationIR,
    RegistryOverlayEffectiveIR,
    RunChorusEffectiveIR,
    ScenaEffectiveIR,
    StageGovernanceIR,
    StageIR,
    StringIR,
    TransitionIR,
)
from chorais.scena.ast import ScenaAST


def _effective_with_stage_graph() -> ScenaEffectiveIR:
    return ScenaEffectiveIR(
        name="bridge_demo",
        version="1.0.0",
        registry=RegistryOverlayEffectiveIR(entries={"tenant": StringIR("alpha")}),
        run=RunChorusEffectiveIR(name="MainSuite", version="1.0"),
        uses=[DependencyIR(dependency_type="expansion", name="base", version="1.0.0")],
        metadata={"owner": StringIR("platform")},
        stages={
            "stage_b": StageIR(
                id="stage_b",
                name="B",
                source_order=1,
                invocations=[],
                transitions=[],
            ),
            "stage_a": StageIR(
                id="stage_a",
                name="A",
                source_order=0,
                governance=StageGovernanceIR(metadata={"policy": StringIR("strict")}),
                invocations=[
                    InvocationIR(
                        kind="tool",
                        target="echo",
                        arguments={"msg": StringIR("hello")},
                        source_order=1,
                    ),
                    InvocationIR(
                        kind="memory",
                        target="write",
                        arguments={"scope": StringIR("notes")},
                        source_order=0,
                    ),
                ],
                transitions=[
                    TransitionIR(
                        kind="when",
                        target_stage="stage_b",
                        predicate="ready",
                        source_order=1,
                    ),
                    TransitionIR(
                        kind="goto",
                        target_stage="stage_b",
                        predicate=None,
                        source_order=0,
                    ),
                ],
            ),
        },
        entry_stage="stage_a",
    )


class TestEffectiveIrToScenaAstX5410A1(unittest.TestCase):
    def test_maps_stages_transitions_and_invocations(self) -> None:
        ast = ScenaAST.from_effective_ir(_effective_with_stage_graph())

        self.assertEqual([stage.name for stage in ast.stages], ["A", "B"])
        stage_a = ast.stages[0]
        self.assertEqual(stage_a.type, "custom")
        self.assertEqual(stage_a.order, 0)

        self.assertEqual(
            [inv["kind"] for inv in stage_a.config["invocations"]],
            ["memory", "tool"],
        )
        self.assertEqual(stage_a.config["invocations"][0]["target"], "write")
        self.assertEqual(stage_a.config["transitions"][0]["kind"], "goto")
        self.assertEqual(stage_a.config["transitions"][1]["kind"], "when")

        # Top-level transition projection is deterministic and name-resolved.
        self.assertEqual([(t.from_, t.to, t.condition) for t in ast.transitions], [
            ("A", "B", None),
            ("A", "B", "ready"),
        ])

    def test_preserves_governance_metadata(self) -> None:
        ast = ScenaAST.from_effective_ir(_effective_with_stage_graph())
        stage_a = ast.stages[0]
        self.assertIsNotNone(stage_a.metadata)
        self.assertEqual(stage_a.metadata.values["governance"]["policy"], "strict")

    def test_is_deterministic(self) -> None:
        ir = _effective_with_stage_graph()
        a = ScenaAST.from_effective_ir(ir).to_dict()
        b = ScenaAST.from_effective_ir(ir).to_dict()
        self.assertEqual(a, b)

    def test_backward_compatible_with_host_style_effective_ir(self) -> None:
        ir = ScenaEffectiveIR(
            name="host_only",
            version="1.0.0",
            registry=RegistryOverlayEffectiveIR(entries={"overlay": StringIR("x")}),
            run=RunChorusEffectiveIR(name="MainSuite", version="1.0"),
            metadata={},
        )
        ast = ScenaAST.from_effective_ir(ir)
        self.assertEqual(ast.stages, ())
        self.assertEqual(ast.transitions, ())
        self.assertEqual(len(ast.overlays), 1)

    def test_raises_on_missing_transition_target(self) -> None:
        ir = _effective_with_stage_graph()
        ir.stages["stage_a"].transitions.append(
            TransitionIR(kind="goto", target_stage="missing", source_order=2)
        )
        with self.assertRaises(ValueError):
            ScenaAST.from_effective_ir(ir)

    def test_raises_on_duplicate_stage_names(self) -> None:
        ir = _effective_with_stage_graph()
        ir.stages["stage_dup"] = StageIR(id="stage_dup", name="A", source_order=2)
        with self.assertRaises(ValueError):
            ScenaAST.from_effective_ir(ir)


if __name__ == "__main__":
    unittest.main()
