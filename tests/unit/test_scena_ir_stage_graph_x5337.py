from __future__ import annotations

import unittest
from dataclasses import dataclass

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import ChordFileIR, ChorusIR, RunChorusIR, ScenaIR, StageIR, StringIR
from chorais.scena.ast import ScenaAST
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles


@dataclass
class _ScenaRegistry:
    choruses: dict[str, object]

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)


class TestX5337ScenaStageGraphIR(unittest.TestCase):
    # C-category governance-hardened rewrite: explicit profile/posture required.

    def setUp(self) -> None:
        self.builder = IRBuilder()

    def test_build_scena_ir_populates_deterministic_stage_graph(self) -> None:
        ast = {
            "type": "scena",
            "name": {"name": "GraphHost", "version": "1.0"},
            "body": [
                {
                    "stages": [
                        {
                            "name": "alpha",
                            "source_order": 4,
                            "invocations": [
                                {
                                    "kind": "tool",
                                    "target": "compile",
                                    "arguments": {"z": "late", "a": "first"},
                                    "source_order": 9,
                                },
                                {
                                    "kind": "memory",
                                    "target": "session",
                                    "arguments": {"path": "notes"},
                                    "source_order": 1,
                                },
                            ],
                            "transitions": [
                                {
                                    "kind": "goto",
                                    "target_stage": "beta",
                                    "source_order": 3,
                                }
                            ],
                        },
                        {
                            "name": "beta",
                            "source_order": 1,
                            "governance": {"policy": "strict"},
                            "transitions": [
                                {
                                    "kind": "when",
                                    "target_stage": "alpha",
                                    "predicate": "ok",
                                    "source_order": 0,
                                }
                            ],
                        },
                    ]
                },
                {"entry_stage": "beta"},
            ],
        }

        scena = self.builder.build_scena_ir(ast)

        self.assertIsInstance(scena, ScenaIR)
        self.assertEqual(list(scena.stages.keys()), ["beta__1", "alpha__4"])
        self.assertEqual(scena.entry_stage, "beta__1")

        alpha = scena.stages["alpha__4"]
        beta = scena.stages["beta__1"]

        self.assertEqual([inv.kind for inv in alpha.invocations], ["memory", "tool"])
        self.assertEqual(alpha.transitions[0].target_stage, "beta__1")
        self.assertEqual(beta.transitions[0].target_stage, "alpha__4")
        self.assertEqual(beta.governance.metadata["policy"], StringIR("strict"))

    def test_host_style_scena_remains_backward_compatible(self) -> None:
        ast = {
            "type": "scena",
            "name": {"name": "HostOnly", "version": "1.0"},
            "body": [
                {"providers": {"llm": {"vendor": "openai"}}},
                {"run": {"chorus": "MainSuite@1.0"}},
            ],
        }

        scena = self.builder.build_scena_ir(ast)

        self.assertEqual(scena.stages, {})
        self.assertIsNone(scena.entry_stage)

    def test_entry_stage_must_reference_known_stage(self) -> None:
        ast = {
            "type": "scena",
            "name": {"name": "BadEntry", "version": "1.0"},
            "body": [
                {"stages": [{"name": "only"}]},
                {"entry_stage": "missing"},
            ],
        }

        with self.assertRaises(ValueError):
            self.builder.build_scena_ir(ast)

    def test_transition_target_must_reference_known_stage(self) -> None:
        # Since the inheritance batch, IRBuilder defers transition-target validation
        # to post-merge: a target may exist in a parent scena via `extends`, so
        # build_scena_ir no longer raises. The unknown-target ValueError is raised
        # when the merged EffectiveIR is converted to the semantic ScenaAST
        # (chorais/scena/ast.py), after inheritance resolution.
        ast = {
            "type": "scena",
            "name": {"name": "BadTransition", "version": "1.0"},
            "body": [
                {
                    "stages": [
                        {
                            "name": "a",
                            "transitions": [{"kind": "goto", "target_stage": "missing"}],
                        }
                    ]
                },
                {"run": {"chorus": "MainSuite@1.0"}},
            ],
        }

        scena = self.builder.build_scena_ir(ast)
        self.assertEqual(
            [t.target_stage for s in scena.stages.values() for t in s.transitions],
            ["missing"],
        )

        chorus = ChorusIR(name="MainSuite", version="1.0", profile_refs=["chorais@1.0"])
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={},
            profiles=canonical_profiles(),
            postures=canonical_postures(),
            choruses={"MainSuite@1.0": chorus},
            scenas={"BadTransition@1.0": scena},
        )
        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena,
            _ScenaRegistry(choruses={"MainSuite@1.0": chorus}),
        )

        with self.assertRaises(ValueError):
            ScenaAST.from_effective_ir(effective)

    def test_effective_ir_preserves_stage_graph_ordering(self) -> None:
        scena = ScenaIR(
            name="GraphHost",
            version="1.0",
            run=RunChorusIR(name="MainSuite", version="1.0"),
            profile_refs=["chorais@1.0"],
            stages={
                "alpha__4": StageIR(
                    id="alpha__4",
                    name="alpha",
                    source_order=4,
                ),
                "beta__1": StageIR(
                    id="beta__1",
                    name="beta",
                    source_order=1,
                ),
            },
            entry_stage="beta__1",
        )
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={},
            profiles=canonical_profiles(),
            postures=canonical_postures(),
            choruses={"MainSuite@1.0": ChorusIR(name="MainSuite", version="1.0", profile_refs=["chorais@1.0"])},
            scenas={"GraphHost@1.0": scena},
        )

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena,
            _ScenaRegistry(choruses={"MainSuite@1.0": object()}),
        )

        self.assertEqual(list(effective.stages.keys()), ["beta__1", "alpha__4"])
        self.assertEqual(effective.entry_stage, "beta__1")


if __name__ == "__main__":
    unittest.main()
