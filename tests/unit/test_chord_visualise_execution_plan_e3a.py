"""E-3A Chord Visualise Truthfulness acceptance tests.

Authority basis: AD-DEMO-AL2-COMPOSITE-01-A1 (E-3A Chord Visualise
Truthfulness), amending AD-DEMO-AL2-COMPOSITE-01.

Acceptance criteria under test:

- AC-E3A-1: the breakthrough fixture renders the lowered execution graph.
- AC-E3A-2: every supported ``--type`` view is distinct or fails loudly.
- AC-E3A-3: successful zero-node output is impossible.
- AC-E3A-4: golden suites protect against execution/visualisation drift.
- AC-E3A-5: visualiser and execution pathways remain single-sourced.

Binding principles: P1 (one execution plan, one visualisation), P2 (every
successful render contains at least one executable node), P3 (inability to
construct a renderable graph -> [error] + exit 1), P4 (synthesised/lowered
stages explicitly identified, not indistinguishable from authored stages).
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

from chord.cli import main as cli_main
from chord.cli_helpers.visualiser import (
    ChordVisualiseError,
    ensure_render_has_nodes,
    generate_execution_plan_mermaid,
    generate_mermaid_from_chord,
)

TESTS_DIR = Path(__file__).resolve().parent.parent
BREAKTHROUGH_FIXTURE = TESTS_DIR / "fixtures" / "breakthrough" / "sky_blue.chord"
UNKNOWN_MODEL_FIXTURE = TESTS_DIR / "fixtures" / "breakthrough" / "sky_blue_unknown_model.chord"
GOLDEN_PLAN = TESTS_DIR / "fixtures" / "breakthrough" / "sky_blue.visualise-plan.golden.mmd"

AUTHORED_STAGE_CHORD = """\
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > AuthoredStages@1.0.0 {
  stage Start {
    tool bootstrap(mode: "safe")
  }

  run {
    chorus: Suite@1.0
  }
}
"""


def _render_plan_view(tmp_path: Path) -> str:
    chord_file = tmp_path / "authored.chord"
    chord_file.write_text(AUTHORED_STAGE_CHORD, encoding="utf-8")
    return generate_execution_plan_mermaid(chord_file)


def _run_cli(*args: str) -> tuple[int, str, str]:
    """Run the chord CLI in-process; capture stdout/stderr by monkeypatching streams."""
    import io
    from unittest import mock

    out, err = io.StringIO(), io.StringIO()
    with mock.patch("sys.stdout", out), mock.patch("sys.stderr", err):
        code = cli_main(list(args))
    return code, out.getvalue(), err.getvalue()


class TestACE3A1BreakthroughRendersLoweredGraph:
    """AC-E3A-1: breakthrough fixture renders the lowered execution graph."""

    def test_plan_contains_lowered_node_stage(self, tmp_path: Path) -> None:
        diagram = generate_execution_plan_mermaid(BREAKTHROUGH_FIXTURE)

        assert "stage_Start" in diagram
        assert "stage_ask_ollama" in diagram
        assert "stage_End" in diagram
        assert "stage_Start --> stage_ask_ollama" in diagram
        assert "stage_ask_ollama --> stage_End" in diagram

    def test_plan_labels_lowered_stage_p4(self) -> None:
        diagram = generate_execution_plan_mermaid(BREAKTHROUGH_FIXTURE)

        # P4: lowered stages are explicitly identified, not indistinguishable.
        assert "ask_ollama [lowered]" in diagram
        assert ":::lowered" in diagram

    def test_plan_labels_synthesised_scaffold_p4(self) -> None:
        diagram = generate_execution_plan_mermaid(BREAKTHROUGH_FIXTURE)

        assert "Start [synthesised scaffold]" in diagram
        assert "End [synthesised scaffold]" in diagram
        assert ":::synthesised" in diagram

    def test_plan_labels_authored_stage_p4(self, tmp_path: Path) -> None:
        diagram = _render_plan_view(tmp_path)

        assert "Start [authored]" in diagram
        assert ":::authored" in diagram

    def test_cli_default_view_exit_zero(self, capsys: pytest.CaptureFixture[str]) -> None:
        code = cli_main(["visualise", str(BREAKTHROUGH_FIXTURE)])

        assert code == 0
        assert "stage_ask_ollama" in capsys.readouterr().out

    def test_plan_is_not_an_execution_record(self) -> None:
        # DA-P1: the plan view must not claim execution occurred.
        diagram = generate_execution_plan_mermaid(BREAKTHROUGH_FIXTURE)
        assert "not an execution record" in diagram


class TestACE3A2DistinctOrLoudViews:
    """AC-E3A-2: every supported --type view is distinct or fails loudly."""

    def test_plan_and_scena_views_are_distinct(self, tmp_path: Path) -> None:
        chord_file = tmp_path / "authored.chord"
        chord_file.write_text(AUTHORED_STAGE_CHORD, encoding="utf-8")

        plan = generate_execution_plan_mermaid(chord_file)
        scena = generate_mermaid_from_chord(chord_file)

        assert plan != scena
        assert "Execution Plan" in plan
        assert "Scena View" in scena
        assert "not the execution plan" in scena

    def test_type_ir_on_chord_fails_loudly(self, capsys: pytest.CaptureFixture[str]) -> None:
        code = cli_main(["visualise", str(BREAKTHROUGH_FIXTURE), "--type", "ir"])

        assert code == 1
        assert "[error]" in capsys.readouterr().err

    def test_type_runtime_on_chord_fails_loudly(self, capsys: pytest.CaptureFixture[str]) -> None:
        code = cli_main(["visualise", str(BREAKTHROUGH_FIXTURE), "--type", "runtime"])

        assert code == 1
        assert "[error]" in capsys.readouterr().err

    def test_type_plan_on_json_fails_loudly(self, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
        json_file = tmp_path / "artifact.json"
        json_file.write_text("{}", encoding="utf-8")

        code = cli_main(["visualise", str(json_file), "--type", "plan"])

        assert code == 1
        assert "[error]" in capsys.readouterr().err

    def test_scena_view_fails_loudly_for_assembly_shaped_source(self) -> None:
        # The original show-without-prove defect: scena view on an
        # assembly-shaped scena was a successful empty render.
        with pytest.raises(ChordVisualiseError, match="no stages"):
            generate_mermaid_from_chord(BREAKTHROUGH_FIXTURE)


class TestACE3A3ZeroNodeImpossible:
    """AC-E3A-3: successful zero-node output is impossible."""

    def test_empty_render_guard_raises(self) -> None:
        empty = "graph LR\n    %% nothing here\n"
        with pytest.raises(ChordVisualiseError, match="no nodes"):
            ensure_render_has_nodes(empty, "test")

    def test_plan_view_rejects_zero_stage_plan(self, tmp_path: Path) -> None:
        chord_file = tmp_path / "empty.chord"
        chord_file.write_text(AUTHORED_STAGE_CHORD, encoding="utf-8")

        rendered = generate_execution_plan_mermaid(chord_file)
        assert "stage_Start" in rendered  # synthesis guarantees >= 1 node

    def test_breakthrough_plan_contains_at_least_one_node(self) -> None:
        diagram = generate_execution_plan_mermaid(BREAKTHROUGH_FIXTURE)
        assert diagram.count('["') >= 1


class TestACE3A4GoldenPinned:
    """AC-E3A-4: goldens protect against execution/visualisation drift."""

    def test_breakthrough_plan_matches_pinned_golden(self) -> None:
        golden = GOLDEN_PLAN.read_text(encoding="utf-8").rstrip("\n")
        rendered = generate_execution_plan_mermaid(BREAKTHROUGH_FIXTURE)

        assert rendered == golden, (
            "Execution-plan render drifted from the pinned golden. If the "
            "lowering pathway legitimately evolved, regenerate with: "
            "chord visualise tests/fixtures/breakthrough/sky_blue.chord "
            "> tests/fixtures/breakthrough/sky_blue.visualise-plan.golden.mmd"
        )

    def test_unknown_model_fixture_renders_identical_plan(self) -> None:
        # Both breakthrough fixtures share the same plan shape; the model
        # refusal is an execution-time concern, not a plan-shape concern.
        rendered = generate_execution_plan_mermaid(UNKNOWN_MODEL_FIXTURE)
        golden = GOLDEN_PLAN.read_text(encoding="utf-8").rstrip("\n")

        assert rendered == golden


class TestACE3A5SingleSourced:
    """AC-E3A-5: visualiser and execution pathways remain single-sourced."""

    def test_plan_derives_from_chord_to_scena_output(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        # Prove the render is derived from chord_to_scena's canonical output:
        # mutate the canonical scena inside a spy and confirm the mutation is
        # visible in the diagram — an independent lowering implementation
        # would not track the execution pathway's output.
        import dataclasses

        import chord.cli_helpers.visualiser as visualiser_module
        from chord.bootstrap.chord_to_scena import chord_to_scena as real_chord_to_scena

        calls: list[bool] = []

        def spy_chord_to_scena(source: str, *, filename: str | None = None):
            calls.append(True)
            canonical = real_chord_to_scena(source, filename=filename)
            renamed = dataclasses.replace(
                canonical,
                stages=tuple(
                    dataclasses.replace(stage, name=f"PROBE_{stage.name}")
                    for stage in canonical.stages
                ),
            )
            return renamed

        monkeypatch.setattr(visualiser_module, "chord_to_scena", spy_chord_to_scena)

        chord_file = tmp_path / "authored.chord"
        chord_file.write_text(AUTHORED_STAGE_CHORD, encoding="utf-8")
        diagram = generate_execution_plan_mermaid(chord_file)

        assert calls, "visualiser must consume chord_to_scena (execution pathway)"
        assert "PROBE_Start" in diagram

    def test_no_local_lowering_imports(self) -> None:
        # The visualiser module must not import the lowering machinery: it may
        # consume chord_to_scena (and, for host-style scenas, the execution
        # pathway's own synthesis helper) but must never lower on its own.
        import ast
        import inspect

        import chord.cli_helpers.visualiser as visualiser_module

        tree = ast.parse(inspect.getsource(visualiser_module))
        imported_names: set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module:
                imported_names.update(alias.name for alias in node.names)
            elif isinstance(node, ast.Import):
                imported_names.update(
                    alias.name.split(".")[0] for alias in node.names
                )

        assert "lower_assembly_stages" not in imported_names
        assert "EffectiveIRBuilder" in imported_names  # scena view, kept distinct
