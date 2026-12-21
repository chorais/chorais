"""WS-1 8b: semantic-fidelity unit tests (materialisation, Locus B).

Covers the EBC-1 materialisation obligations implemented in
``chorais/scena/ast.py`` (``ScenaAST.from_effective_ir``) and exercised
end-to-end through ``chord.bootstrap.chord_to_scena``:

  6b  scheduling-qualifier loudness (parallel/timeout/deterministic fail
      loudly; qualifier-free control materialises)
      [WS-4 L-ADMIT addendum, 2026-12-13: the admitted qualifier set now
      materialises into closed-vocabulary stage-config keys; only the
      barrier qualifier remains REJECTED-LOUD]
  6b  aggregate with-block loudness (persona-scoped invocations fail
      loudly, naming the scoped targets)
  6b  as-block flattening (explicit-anchor form materialises tool rows)
  2a  unresolved interpolation IR serialises to authored ``${...}``
  2a  raw heredoc materialises content; interpolated heredoc fails loudly
  1b  providers/memory blocks wire into canonical metadata keys
  1d  non-default authored entry stage seeds the canonical metadata hint
  4a  authored provider selection extraction from tool invocations
"""

from __future__ import annotations

import unittest

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.errors import ChordIRError
from chord.ir.types import (
    HeredocIR,
    InterpolatedStringIR,
    InterpolationIR,
    InvocationIR,
    MapIR,
    MemoryConfigEffectiveIR,
    ProviderConfigEffectiveIR,
    ReferenceIR,
    RegistryOverlayEffectiveIR,
    RunChorusEffectiveIR,
    ScenaEffectiveIR,
    StageIR,
    StringIR,
)
from chorais.scena.ast import ScenaAST
from chorais.scena.canonical import ENTRY_STAGE_METADATA_KEY


# ---------------------------------------------------------------------------
# Full-chain helpers (composition template verified against the 6a golden
# fixture and the 6b qualifier probes).
# ---------------------------------------------------------------------------

_TEMPLATE_HEADER = """profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Probe@1.0 {}

chorus > Suite@1.0 {
  assemblies {
    main Probe@1.0
  }
}
"""


def _composition(stage_body: str, *, entry_stage: str | None = None) -> str:
    entry = f"  entry_stage: {entry_stage}\n" if entry_stage else ""
    return (
        _TEMPLATE_HEADER
        + "scena > Probe@1.0.0 {\n"
        + stage_body
        + "\n"
        + entry
        + "  run {\n    chorus: Suite@1.0\n  }\n}\n"
    )


_QUALIFIER_SOURCES = {
    "parallel+timeout": (
        "  stage Worker > parallel timeout 30s continue {\n"
        "    tool AnalyzeData\n"
        "  }\n",
        "Worker",
    ),
    "parallel-fanout": (
        "  stage Fanout > parallel {\n"
        "    tool EmitVariantA\n"
        "    tool EmitVariantB\n"
        "  }\n",
        "Fanout",
    ),
    "deterministic": (
        "  stage SealStage > deterministic {\n"
        "    tool CanonHash\n"
        "  }\n",
        "SealStage",
    ),
}

_BARRIER_SOURCE = (
    "  stage Sync > barrier Gate1 {\n"
    "    tool CanonHash\n"
    "    goto End\n"
    "  }\n"
    "\n"
    "  stage End {}\n"
)


def _tool_stage_effective(
    invocations: list[InvocationIR],
    *,
    stage_type: str = "tool",
    entry_stage: str | None = None,
    **overrides: object,
) -> ScenaEffectiveIR:
    """Minimal two-stage effective IR with one authored stage."""
    stages = {
        "stage_work": StageIR(
            id="stage_work",
            name="Work",
            source_order=0,
            stage_type=stage_type,
            invocations=invocations,
            transitions=[],
        ),
        "stage_end": StageIR(
            id="stage_end",
            name="End",
            source_order=1,
            invocations=[],
            transitions=[],
        ),
    }
    kwargs: dict[str, object] = {
        "name": "ws1_probe",
        "version": "1.0.0",
        "registry": RegistryOverlayEffectiveIR(entries={}),
        "run": RunChorusEffectiveIR(name="Suite", version="1.0"),
        "metadata": {},
        "stages": stages,
        "entry_stage": entry_stage,
    }
    kwargs.update(overrides)
    return ScenaEffectiveIR(**kwargs)


class TestWS4AdmittedQualifierCarriageX1A(unittest.TestCase):
    """WS-4 L-ADMIT (dated addendum, 2026-12-13): the admitted
    scheduling-qualifier set materialises into closed-vocabulary
    stage-config keys under zero grammar/AST/EffectiveIR changes.

    The runtime remains the single loud validator for strategy and
    timeout values (parse_strategy / resolve_join_deadlines), so
    materialisation carries authored values through unvalidated.
    """

    def test_admitted_qualifier_sources_materialise(self) -> None:
        expected_keys = {
            "parallel+timeout": ("execution_parallel", "timeout_ms", "timeout_mode"),
            "parallel-fanout": ("execution_parallel", "parallel_invocations"),
            "deterministic": ("deterministic",),
        }
        for label, (stage_body, stage_name) in _QUALIFIER_SOURCES.items():
            with self.subTest(label=label):
                canonical = chord_to_scena(
                    _composition(stage_body, entry_stage=stage_name),
                    filename=f"{label}.chord",
                )
                config = canonical.to_dict()["stages"][0]["config"]
                for key in expected_keys[label]:
                    self.assertIn(key, config)

    def test_parallel_timeout_carriage(self) -> None:
        stage_body, stage_name = _QUALIFIER_SOURCES["parallel+timeout"]
        canonical = chord_to_scena(
            _composition(stage_body, entry_stage=stage_name),
            filename="parallel_timeout.chord",
        )
        config = canonical.to_dict()["stages"][0]["config"]
        self.assertTrue(config["execution_parallel"])
        self.assertEqual(config["timeout_ms"], 30000)
        self.assertEqual(config["timeout_mode"], "continue")

    def test_parallel_fanout_carriage(self) -> None:
        stage_body, stage_name = _QUALIFIER_SOURCES["parallel-fanout"]
        canonical = chord_to_scena(
            _composition(stage_body, entry_stage=stage_name),
            filename="parallel_fanout.chord",
        )
        config = canonical.to_dict()["stages"][0]["config"]
        self.assertTrue(config["execution_parallel"])
        targets = [row["target"] for row in config["parallel_invocations"]]
        self.assertEqual(targets, ["emit_variant_a", "emit_variant_b"])
        # to_dict normalises lists to tuples via _to_python_value.
        self.assertEqual(config["invocations"], ())

    def test_deterministic_carriage(self) -> None:
        stage_body, stage_name = _QUALIFIER_SOURCES["deterministic"]
        canonical = chord_to_scena(
            _composition(stage_body, entry_stage=stage_name),
            filename="deterministic.chord",
        )
        config = canonical.to_dict()["stages"][0]["config"]
        self.assertTrue(config["deterministic"])

    def test_wait_qualifier_carriage(self) -> None:
        source = _composition(
            "  stage Joiner > wait Alpha, Beta {\n"
            "    tool CanonHash\n"
            "    goto End\n"
            "  }\n"
            "\n"
            "  stage End {}\n",
            entry_stage="Joiner",
        )
        canonical = chord_to_scena(source, filename="wait_joiner.chord")
        config = canonical.to_dict()["stages"][0]["config"]
        self.assertEqual(config["wait_for"], ("Alpha", "Beta"))

    def test_aggregate_qualifier_carriage(self) -> None:
        source = _composition(
            "  stage Collector > aggregate {\n"
            "    tool CanonHash\n"
            "    goto End\n"
            "  }\n"
            "\n"
            "  stage End {}\n",
            entry_stage="Collector",
        )
        canonical = chord_to_scena(source, filename="aggregate.chord")
        config = canonical.to_dict()["stages"][0]["config"]
        self.assertTrue(config["aggregate_mode"])

    def test_strategy_qualifier_carriage(self) -> None:
        source = _composition(
            "  stage Racer > parallel strategy race {\n"
            "    tool EmitVariantA\n"
            "  }\n"
            "\n"
            "  stage End {}\n",
            entry_stage="Racer",
        )
        canonical = chord_to_scena(source, filename="strategy.chord")
        config = canonical.to_dict()["stages"][0]["config"]
        self.assertTrue(config["execution_parallel"])
        self.assertEqual(config["parallel_strategy"], "race")


class TestWS4BarrierLoudnessX1A(unittest.TestCase):
    """WS-4 L-ADMIT (dated addendum): barrier synchronisation has no runtime
    consumer in the admitted realisation scope and remains REJECTED-LOUD."""

    def test_barrier_qualifier_fails_loudly(self) -> None:
        with self.assertRaises(ChordIRError) as caught:
            chord_to_scena(
                _composition(_BARRIER_SOURCE, entry_stage="Sync"),
                filename="barrier.chord",
            )
        message = str(caught.exception)
        self.assertIn("scena.materialisation.unsupported_barrier_qualifier", message)
        self.assertIn("'Sync'", message)
        self.assertIn("Gate1", message)

    def test_qualifier_free_control_materialises(self) -> None:
        source = _composition(
            "  stage Generate: tool {\n"
            "    tool LlmGenerate(provider_id: \"provider.default\", prompt: \"hello tool anchor\")\n"
            "    goto End\n"
            "  }\n"
            "\n"
            "  stage End {}\n",
        )
        canonical = chord_to_scena(source, filename="control.chord")
        payload = canonical.to_dict()
        stage_names = [stage["name"] for stage in payload["stages"]]
        self.assertEqual(stage_names, ["Generate", "End"])
        generate = payload["stages"][0]["config"]
        self.assertEqual(generate["kind"], "tool")
        self.assertEqual(
            generate["invocations"][0]["target"], "llm_generate"
        )
        self.assertEqual(
            generate["invocations"][0]["provider_id"], "provider.default"
        )
        self.assertEqual(
            generate["invocations"][0]["arguments"],
            {"prompt": "hello tool anchor"},
        )


class TestWithBlockLoudnessX1A(unittest.TestCase):
    """6b companion: persona-scoped with-blocks fail loudly, fail-closed.

    Graduated under WS-LE LE-M3 (commission §16 with-materialisation
    graduation): named unresolvable targets now fail loudly at lowering with
    classification ``with.target.unknown`` (fail-closed, no silent fan-out,
    target named). The historical REJECTED-LOUD evidence for the pre-LE-M3
    materialisation gate is preserved in
    WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-REPORT-01.
    """

    def test_two_with_blocks_fail_loudly_naming_targets(self) -> None:
        source = _composition(
            "  stage Work {\n"
            "    with Zeta { tool Foo }\n"
            "    with Alpha { tool Foo }\n"
            "  }\n",
            entry_stage="Work",
        )
        with self.assertRaises(ChordIRError) as caught:
            chord_to_scena(source, filename="with_blocks.chord")
        message = str(caught.exception)
        self.assertIn("with.target.unknown", message)
        self.assertIn("Zeta", message)
        self.assertIn("fail-closed", message)


class TestAsBlockFlatteningX1A(unittest.TestCase):
    """6b companion: as-block invocations flatten into the invocation list."""

    def test_as_tool_block_materialises_tool_row(self) -> None:
        source = _composition(
            "  stage Anchor {\n"
            "    as tool { tool LlmGenerate }\n"
            "  }\n",
            entry_stage="Anchor",
        )
        canonical = chord_to_scena(source, filename="as_block.chord")
        payload = canonical.to_dict()
        rows = payload["stages"][0]["config"]["invocations"]
        tool_rows = [row for row in rows if row["kind"] == "tool"]
        self.assertEqual(len(tool_rows), 1)
        self.assertEqual(tool_rows[0]["target"], "llm_generate")


class TestInterpolationSerialisationX1A(unittest.TestCase):
    """2a: unresolved interpolation IR serialises to authored surface form."""

    def test_unresolved_interpolation_renders_authored_marker(self) -> None:
        invocation = InvocationIR(
            kind="tool",
            target="t1",
            arguments={
                "msg": InterpolatedStringIR(
                    parts=[
                        "prefix-",
                        InterpolationIR(
                            reference=ReferenceIR(path=["config", "name"])
                        ),
                        "-suffix",
                    ]
                ),
                "num": InterpolatedStringIR(
                    parts=[
                        InterpolationIR(
                            reference=ReferenceIR(path=["x", "y"]),
                            format="0.2f",
                        )
                    ]
                ),
            },
        )
        ast = ScenaAST.from_effective_ir(
            _tool_stage_effective([invocation], entry_stage=None)
        )
        arguments = ast.stages[0].config["invocations"][0]["arguments"]
        self.assertEqual(arguments["msg"], "prefix-${config.name}-suffix")
        self.assertEqual(arguments["num"], "${x.y:0.2f}")
        self.assertIsInstance(arguments["msg"], str)

    def test_raw_heredoc_materialises_content(self) -> None:
        invocation = InvocationIR(
            kind="tool",
            target="t1",
            arguments={
                "body": HeredocIR(
                    tag=None,
                    raw=True,
                    terminator="EOF",
                    content="raw content",
                    interpolations=None,
                )
            },
        )
        ast = ScenaAST.from_effective_ir(
            _tool_stage_effective([invocation], entry_stage=None)
        )
        arguments = ast.stages[0].config["invocations"][0]["arguments"]
        self.assertEqual(arguments["body"], "raw content")

    def test_heredoc_with_interpolations_fails_loudly(self) -> None:
        invocation = InvocationIR(
            kind="tool",
            target="t1",
            arguments={
                "body": HeredocIR(
                    tag=None,
                    raw=True,
                    terminator="EOF",
                    content="hi ${a}",
                    interpolations=[ReferenceIR(path=["a"])],
                )
            },
        )
        with self.assertRaisesRegex(
            ValueError, "Heredoc IR with unresolved interpolations"
        ):
            ScenaAST.from_effective_ir(
                _tool_stage_effective([invocation], entry_stage=None)
            )


class TestProvidersMemoryCarriageX1A(unittest.TestCase):
    """1b: authored providers/memory blocks wire into canonical metadata keys."""

    def test_blocks_merge_over_metadata_embedded_values(self) -> None:
        ast = ScenaAST.from_effective_ir(
            _tool_stage_effective(
                [],
                metadata={
                    "providers": MapIR(
                        entries={
                            "vendor-a": StringIR("meta-embedded"),
                            "vendor-b": StringIR("meta2"),
                        }
                    )
                },
                providers=ProviderConfigEffectiveIR(
                    values={"vendor-a": StringIR("block-wins")}
                ),
                memory=MemoryConfigEffectiveIR(values={"session": StringIR("rw")}),
            )
        )
        self.assertEqual(
            ast.metadata.values["providers"],
            {"vendor-a": "block-wins", "vendor-b": "meta2"},
        )
        # WS3-D D2 (AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-...-01 §6): memory
        # values normalise into the canonical scope-keyed slot shape consumed
        # by the runtime context builder (chorais/scena/ast.py::
        # _memory_scopes_from_authored_block); a non-dict legacy value is an
        # empty slot with session/writable defaults — accepted contract
        # (test_ws3d_scena_output_realisation Part B).
        self.assertEqual(
            ast.metadata.values["memory_scopes"],
            {"session": {"slots": {"session": {"writable": True}}}},
        )

    def test_absent_blocks_leave_metadata_keys_absent(self) -> None:
        ast = ScenaAST.from_effective_ir(_tool_stage_effective([]))
        self.assertNotIn("providers", ast.metadata.values)
        self.assertNotIn("memory_scopes", ast.metadata.values)


class TestEntryStageSeedingX1A(unittest.TestCase):
    """1d: non-default authored entry stage seeds the canonical metadata hint."""

    def _two_stage_effective(self, entry_stage: str | None) -> ScenaEffectiveIR:
        return ScenaEffectiveIR(
            name="entry_probe",
            version="1.0.0",
            registry=RegistryOverlayEffectiveIR(entries={}),
            run=RunChorusEffectiveIR(name="Suite", version="1.0"),
            metadata={},
            stages={
                "stage_a": StageIR(
                    id="stage_a", name="A", source_order=0
                ),
                "stage_b": StageIR(
                    id="stage_b", name="B", source_order=1
                ),
            },
            entry_stage=entry_stage,
        )

    def test_non_default_entry_stage_seeds_hint_chain(self) -> None:
        ast = ScenaAST.from_effective_ir(self._two_stage_effective("stage_b"))
        self.assertEqual(ast.metadata.values[ENTRY_STAGE_METADATA_KEY], "B")
        self.assertEqual(ast.entry_stage, "stage_b")

    def test_default_entry_stage_is_not_seeded_but_still_carried(self) -> None:
        ast = ScenaAST.from_effective_ir(self._two_stage_effective("stage_a"))
        self.assertNotIn(ENTRY_STAGE_METADATA_KEY, ast.metadata.values)
        self.assertEqual(ast.entry_stage, "stage_a")

    def test_unauthored_entry_stage_is_not_seeded(self) -> None:
        ast = ScenaAST.from_effective_ir(self._two_stage_effective(None))
        self.assertNotIn(ENTRY_STAGE_METADATA_KEY, ast.metadata.values)
        self.assertIsNone(ast.entry_stage)


class TestProviderExtractionX1A(unittest.TestCase):
    """4a: authored provider selection extraction from tool invocations."""

    def test_authored_provider_extracted_from_first_invocation(self) -> None:
        invocations = [
            InvocationIR(
                kind="tool",
                target="llm_generate",
                source_order=0,
                arguments={
                    "provider_id": StringIR("vendor-a"),
                    "prompt": StringIR("hi"),
                },
            ),
            InvocationIR(
                kind="tool",
                target="file_read",
                source_order=1,
                arguments={"path": StringIR("x")},
            ),
        ]
        ast = ScenaAST.from_effective_ir(
            _tool_stage_effective(invocations)
        )
        config = ast.stages[0].config
        first, second = config["invocations"]
        self.assertEqual(first["provider_id"], "vendor-a")
        self.assertEqual(first["arguments"], {"prompt": "hi"})
        self.assertNotIn("provider_id", second)
        self.assertEqual(second["arguments"], {"path": "x"})
        self.assertEqual(config["provider_id"], "vendor-a")
        self.assertEqual(config["tool_ids"], ["llm_generate", "file_read"])
        self.assertIs(config["sequential_only"], True)

    def test_tool_stage_without_authored_provider_defaults(self) -> None:
        invocations = [
            InvocationIR(
                kind="tool",
                target="t1",
                source_order=0,
                arguments={"q": StringIR("v")},
            )
        ]
        ast = ScenaAST.from_effective_ir(
            _tool_stage_effective(invocations)
        )
        config = ast.stages[0].config
        self.assertEqual(config["provider_id"], "default")
        self.assertNotIn("provider_id", config["invocations"][0])

    def test_custom_stage_has_no_stage_level_provider_id(self) -> None:
        invocations = [
            InvocationIR(
                kind="tool",
                target="t1",
                source_order=0,
                arguments={"provider_id": StringIR("vendor-a")},
            )
        ]
        ast = ScenaAST.from_effective_ir(
            _tool_stage_effective(invocations, stage_type="custom")
        )
        config = ast.stages[0].config
        self.assertNotIn("provider_id", config)
        self.assertEqual(config["invocations"][0]["provider_id"], "vendor-a")


if __name__ == "__main__":
    unittest.main()
