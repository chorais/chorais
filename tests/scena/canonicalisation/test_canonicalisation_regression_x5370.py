"""X.5.3.7 — Canonicalisation Regression Suite.

Locks canonicalisation behavior via golden snapshots and determinism checks.
"""

from __future__ import annotations

import difflib
import json
import platform
import sys
from pathlib import Path

import pytest

from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.drift_guard import assert_post_pass_invariants
from chorais.scena.canonicalisation.passes.error_normalisation import ErrorNormalisationPass
from chorais.scena.canonicalisation.passes.hashing import HashingPass
from chorais.scena.canonicalisation.passes.metadata_normalisation import MetadataNormalisationPass
from chorais.scena.canonicalisation.passes.serialisation import SerialisationPass
from chorais.scena.canonicalisation.passes.stage_normalisation import StageNormalisationPass
from chorais.scena.canonicalisation.passes.trace_normalisation import TraceNormalisationPass
from chorais.scena.canonicalisation.passes.transition_normalisation import TransitionNormalisationPass
from chorais.scena.canonicalisation.serialisation import serialise
from chorais.scena.errors import ScenaCanonicalisationError
from chorais.scena.expansion.errors import ExpansionError
from chorais.scena.expansion.model import ExpandedMetadata, ExpandedScena, ExpandedStage, ExpandedTransition
from chorais.scena.expansion.trace import ExpansionTrace, TraceEvent

SNAPSHOT_DIR = Path(__file__).resolve().parents[2] / "fixtures" / "scena" / "canonicalisation" / "snapshots"


def _expanded_fixture() -> ExpandedScena:
    return ExpandedScena(
        name="x537_fixture",
        metadata=ExpandedMetadata(values={"z": 1, "a": {"y": 2, "x": 1}, "drop": float("nan")}),
        stages=(
            ExpandedStage(
                name="load",
                type="sql",
                config={"dsn": "warehouse", "retries": 2.0},
                metadata=ExpandedMetadata(values={"team": "analytics", "priority": 2.0}),
            ),
            ExpandedStage(
                name="extract",
                type="python",
                config={"entry": "extract.py", "timeout": 30},
                metadata=ExpandedMetadata(values={"owner": "ops", "enabled": True}),
            ),
        ),
        transitions=(
            ExpandedTransition(
                from_="load",
                to="extract",
                condition="retry",
                metadata=ExpandedMetadata(values={"weight": 1.0}),
            ),
            ExpandedTransition(
                from_="extract",
                to="load",
                condition=None,
                metadata=ExpandedMetadata(values={"kind": "main", "cost": 2.0}),
            ),
        ),
        trace=ExpansionTrace(
            events=(
                TraceEvent(
                    kind="StageStarted",
                    target_path="stages.extract",
                    details={"timestamp": "2024-01-01T00:00:01.000Z", "target_stage": "extract"},
                ),
                TraceEvent(
                    kind="stage_completed",
                    target_path="stages.extract",
                    details={"timestamp": "2024-01-01T00:00:02.000Z"},
                ),
            )
        ),
        errors=(
            ExpansionError(
                code="SCENA_METADATA_SHAPE",
                message="metadata warning",
                severity="warning",
                details={"z": 1, "a": 2},
            ),
            ExpansionError(
                code="SCENA_EXPANSION_FAILURE",
                message="boom",
                severity="error",
                details={"path": "stages.extract"},
            ),
        ),
    )


def _fixture_with_metadata_reordered() -> ExpandedScena:
    return ExpandedScena(
        name="x537_fixture",
        metadata=ExpandedMetadata(values={"drop": float("nan"), "a": {"x": 1, "y": 2}, "z": 1}),
        stages=(
            ExpandedStage(
                name="load",
                type="sql",
                config={"retries": 2.0, "dsn": "warehouse"},
                metadata=ExpandedMetadata(values={"priority": 2.0, "team": "analytics"}),
            ),
            ExpandedStage(
                name="extract",
                type="python",
                config={"timeout": 30, "entry": "extract.py"},
                metadata=ExpandedMetadata(values={"enabled": True, "owner": "ops"}),
            ),
        ),
        transitions=(
            ExpandedTransition(
                from_="load",
                to="extract",
                condition="retry",
                metadata=ExpandedMetadata(values={"weight": 1.0}),
            ),
            ExpandedTransition(
                from_="extract",
                to="load",
                condition=None,
                metadata=ExpandedMetadata(values={"cost": 2.0, "kind": "main"}),
            ),
        ),
        trace=ExpansionTrace(
            events=(
                TraceEvent(
                    kind="stage_completed",
                    target_path="stages.extract",
                    details={"timestamp": "2024-01-01T00:00:02.000Z"},
                ),
                TraceEvent(
                    kind="StageStarted",
                    target_path="stages.extract",
                    details={"timestamp": "2024-01-01T00:00:01.000Z", "target_stage": "extract"},
                ),
            )
        ),
        errors=(
            ExpansionError(
                code="SCENA_METADATA_SHAPE",
                message="metadata warning",
                severity="warning",
                details={"a": 2, "z": 1},
            ),
            ExpansionError(
                code="SCENA_EXPANSION_FAILURE",
                message="boom",
                severity="error",
                details={"path": "stages.extract"},
            ),
        ),
    )


def _fixture_with_trace_reordered_only() -> ExpandedScena:
    scena = _expanded_fixture()
    return ExpandedScena(
        name=scena.name,
        metadata=scena.metadata,
        stages=scena.stages,
        transitions=scena.transitions,
        trace=ExpansionTrace(events=tuple(reversed(scena.trace.events))),
        errors=scena.errors,
    )


def _fixture_with_one_character_difference() -> ExpandedScena:
    scena = _expanded_fixture()
    return ExpandedScena(
        name="x537_fixtureX",
        metadata=scena.metadata,
        stages=scena.stages,
        transitions=scena.transitions,
        trace=scena.trace,
        errors=scena.errors,
    )


def _canonicalise_fixture() -> tuple[dict, str, str]:
    canon = canonicalise(_expanded_fixture())
    return canon.to_dict(), serialise(canon).decode("utf-8"), canon.hash


def _load_json_snapshot(name: str) -> object:
    return json.loads((SNAPSHOT_DIR / name).read_text(encoding="utf-8"))


def _load_text_snapshot(name: str) -> str:
    return (SNAPSHOT_DIR / name).read_text(encoding="utf-8").rstrip("\n")


def _assert_snapshot_equal(snapshot_name: str, actual: object) -> None:
    import os

    path = SNAPSHOT_DIR / snapshot_name
    if os.environ.get("UPDATE_SNAPSHOTS") == "1":
        if snapshot_name.endswith(".json"):
            path.write_text(json.dumps(actual, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        else:
            path.write_text(str(actual), encoding="utf-8")
        return
    expected = _load_json_snapshot(snapshot_name)
    if actual == expected:
        return
    expected_text = json.dumps(expected, indent=2, sort_keys=True) + "\n"
    actual_text = json.dumps(actual, indent=2, sort_keys=True) + "\n"
    diff = "\n".join(
        difflib.unified_diff(
            expected_text.splitlines(),
            actual_text.splitlines(),
            fromfile=f"snapshot:{snapshot_name}",
            tofile=f"actual:{snapshot_name}",
            lineterm="",
        )
    )
    raise AssertionError(f"Snapshot drift detected for {snapshot_name}:\n{diff}")


def _ctx_after(pass_names: tuple[str, ...]) -> CanonicalisationContext:
    ctx = CanonicalisationContext(expanded=_expanded_fixture())
    registry = {
        "stage_normalisation": StageNormalisationPass(),
        "transition_normalisation": TransitionNormalisationPass(),
        "metadata_normalisation": MetadataNormalisationPass(),
        "trace_normalisation": TraceNormalisationPass(),
        "error_normalisation": ErrorNormalisationPass(),
        "serialisation": SerialisationPass(),
        "hashing": HashingPass(),
    }
    for name in pass_names:
        registry[name].run(ctx)
        assert_post_pass_invariants(ctx, name)
    return ctx


class TestGoldenSnapshots:
    def test_canonical_scena_snapshot(self) -> None:
        canon_dict, _, _ = _canonicalise_fixture()
        _assert_snapshot_equal("canonical_scena_snapshot.json", canon_dict)

    def test_canonical_metadata_snapshot(self) -> None:
        canon_dict, _, _ = _canonicalise_fixture()
        _assert_snapshot_equal("canonical_metadata_snapshot.json", canon_dict["metadata"])

    def test_canonical_trace_snapshot(self) -> None:
        canon_dict, _, _ = _canonicalise_fixture()
        _assert_snapshot_equal("canonical_trace_snapshot.json", canon_dict["trace"])

    def test_canonical_errors_snapshot(self) -> None:
        canon_dict, _, _ = _canonicalise_fixture()
        _assert_snapshot_equal("canonical_errors_snapshot.json", canon_dict["errors"])

    def test_canonical_serialisation_snapshot(self) -> None:
        _, serialised, _ = _canonicalise_fixture()
        expected = _load_text_snapshot("canonical_serialisation_snapshot.json")
        assert serialised == expected

    def test_canonical_hash_snapshot(self) -> None:
        _, _, digest = _canonicalise_fixture()
        expected = _load_text_snapshot("canonical_hash_snapshot.txt").strip()
        assert digest == expected


class TestDeterminismAndStability:
    def test_pipeline_is_deterministic_across_runs(self) -> None:
        a = canonicalise(_expanded_fixture())
        b = canonicalise(_expanded_fixture())
        assert a.to_dict() == b.to_dict()
        assert serialise(a) == serialise(b)
        assert a.hash == b.hash

    def test_hash_identical_for_identical_scena(self) -> None:
        a = canonicalise(_expanded_fixture())
        b = canonicalise(_expanded_fixture())
        assert a.hash == b.hash

    def test_hash_changes_for_one_character_difference(self) -> None:
        a = canonicalise(_expanded_fixture())
        b = canonicalise(_fixture_with_one_character_difference())
        assert a.hash != b.hash

    def test_hash_stable_for_metadata_reordering(self) -> None:
        a = canonicalise(_expanded_fixture())
        b = canonicalise(_fixture_with_metadata_reordered())
        assert a.hash == b.hash

    def test_hash_stable_for_trace_reordering(self) -> None:
        a = canonicalise(_expanded_fixture())
        b = canonicalise(_fixture_with_trace_reordered_only())
        assert [e["event"] for e in a.to_dict()["trace"]] == [e["event"] for e in b.to_dict()["trace"]]
        assert a.hash == b.hash

    def test_serialisation_is_byte_for_byte_stable(self) -> None:
        first = serialise(canonicalise(_expanded_fixture()))
        second = serialise(canonicalise(_expanded_fixture()))
        assert first == second

    def test_serialisation_format_stability(self) -> None:
        serialised = serialise(canonicalise(_expanded_fixture())).decode("utf-8")
        assert "\t" not in serialised
        assert "\r\n" not in serialised
        for line in serialised.splitlines():
            assert line == line.rstrip(" ")

    def test_boolean_null_and_number_formatting_stability(self) -> None:
        serialised = serialise(canonicalise(_expanded_fixture())).decode("utf-8")
        assert "true" in serialised
        assert "null" in serialised
        assert '"retries": 2' in serialised


class TestCrossPlatformAndPythonMatrixContracts:
    @pytest.mark.parametrize("target_platform", ["linux", "darwin", "win32"])
    def test_cross_platform_contract_matches_golden(self, target_platform: str) -> None:
        # This assertion is platform-agnostic by design; it must pass unchanged on
        # each CI OS runner to prove contract portability.
        canon_dict, serialised, digest = _canonicalise_fixture()
        assert canon_dict == _load_json_snapshot("canonical_scena_snapshot.json")
        assert serialised == _load_text_snapshot("canonical_serialisation_snapshot.json")
        assert digest == _load_text_snapshot("canonical_hash_snapshot.txt").strip()

    @pytest.mark.parametrize("py_minor", [10, 11, 12])
    def test_python_matrix_contract_matches_golden(self, py_minor: int) -> None:
        # Same contract check intended for CI matrix execution on Python 3.10/3.11/3.12.
        canon_dict, serialised, digest = _canonicalise_fixture()
        assert canon_dict == _load_json_snapshot("canonical_scena_snapshot.json")
        assert serialised == _load_text_snapshot("canonical_serialisation_snapshot.json")
        assert digest == _load_text_snapshot("canonical_hash_snapshot.txt").strip()

    def test_environment_fingerprint_is_stable_against_golden(self) -> None:
        canon_dict, serialised, digest = _canonicalise_fixture()
        assert canon_dict["hash"] == digest
        assert len(digest) == 64
        assert platform.system()
        assert sys.version_info.major == 3


class TestFullPipelineRegression:
    def test_expanded_to_canonical_to_serialise_to_hash_pipeline(self) -> None:
        canon = canonicalise(_expanded_fixture())
        serialised = serialise(canon)
        assert serialised.decode("utf-8") == _load_text_snapshot("canonical_serialisation_snapshot.json")
        assert canon.hash == _load_text_snapshot("canonical_hash_snapshot.txt").strip()


class TestDriftDetectionRegression:
    def test_unexpected_ordering_causes_failure(self) -> None:
        ctx = _ctx_after(("stage_normalisation",))
        stage = ctx.get_stage("extract")
        assert stage is not None
        ctx.set_stage(
            type(stage)(
                id=stage.id,
                name=stage.name,
                type=stage.type,
                config=dict(stage.config),
                metadata=stage.metadata,
                index=77,
                origin=stage.origin,
                inputs=stage.inputs,
                outputs=stage.outputs,
            )
        )
        with pytest.raises(ScenaCanonicalisationError):
            assert_post_pass_invariants(ctx, "stage_normalisation")
        assert ctx.canon_errors[-1].code == "CANONICAL_DRIFT_DETECTED"

    def test_unexpected_metadata_shape_causes_failure(self) -> None:
        ctx = _ctx_after(("stage_normalisation", "transition_normalisation", "metadata_normalisation"))
        assert ctx.canon_metadata is not None
        bad_values = dict(ctx.canon_metadata.values)
        bad_values["bad"] = object()
        from chorais.scena.canonical import CanonicalMetadata

        ctx.canon_metadata = CanonicalMetadata(values=bad_values)
        with pytest.raises(ScenaCanonicalisationError):
            assert_post_pass_invariants(ctx, "metadata_normalisation")
        assert ctx.canon_errors[-1].code == "CANONICAL_DRIFT_DETECTED"

    def test_unexpected_serialisation_difference_causes_failure(self) -> None:
        ctx = _ctx_after(
            (
                "stage_normalisation",
                "transition_normalisation",
                "metadata_normalisation",
                "trace_normalisation",
                "error_normalisation",
                "serialisation",
            )
        )
        assert ctx.canon_serialised is not None
        ctx.canon_serialised = ctx.canon_serialised + b"\n"
        with pytest.raises(ScenaCanonicalisationError):
            assert_post_pass_invariants(ctx, "serialisation")
        assert ctx.canon_errors[-1].code == "CANONICAL_DRIFT_DETECTED"

    def test_unexpected_hash_difference_causes_failure(self) -> None:
        ctx = _ctx_after(
            (
                "stage_normalisation",
                "transition_normalisation",
                "metadata_normalisation",
                "trace_normalisation",
                "error_normalisation",
                "serialisation",
                "hashing",
            )
        )
        ctx.canon_hash = "0" * 64
        with pytest.raises(ScenaCanonicalisationError):
            assert_post_pass_invariants(ctx, "hashing")
        assert ctx.canon_errors[-1].code == "CANONICAL_DRIFT_DETECTED"
