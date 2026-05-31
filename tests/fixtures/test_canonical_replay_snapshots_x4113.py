"""X.4.10.13 validation tests for canonical replay snapshots."""

from __future__ import annotations

import re
import unittest
from typing import Any

from tests.fixtures.canonical_error_storm import ERROR_STORM_HALTING_EXPECTATIONS
from tests.fixtures.canonical_errors import (
    ALL_ERROR_SHAPES,
    CLUSTER_ERROR_SHAPE,
    GOVERNOR_ERROR_SHAPE,
    MEMORY_ERROR_SHAPE,
    PERSONA_ERROR_SHAPE,
    PROVIDER_ERROR_SHAPE,
    SAFETY_ERROR_SHAPE,
)
from tests.fixtures.canonical_long_pipeline import LONG_PIPELINE_20, LONG_PIPELINE_50
from tests.fixtures.canonical_metadata import ALL_FAILURE_METADATA_SCHEMAS, ALL_METADATA_SCHEMAS, validate_metadata_shape
from tests.fixtures.canonical_multi_turn import CLUSTER_EVOLUTION_10, PERSONA_EVOLUTION_10, PROVIDER_OUTPUTS_10
from tests.fixtures.canonical_replay_snapshots import (
    REPLAY_SNAPSHOT_LIBRARY_VERSION,
    REPLAY_SNAPSHOTS,
    SNAPSHOT_CUSTOM_STAGES,
    SNAPSHOT_GOVERNOR_BLOCK,
    SNAPSHOT_HAPPY_PATH,
    SNAPSHOT_LONG_PIPELINE_20,
    SNAPSHOT_LONG_PIPELINE_50,
    SNAPSHOT_MEMORY_HALT,
    SNAPSHOT_PERSONA_FAILURE,
    SNAPSHOT_CLUSTER_FAILURE,
    SNAPSHOT_PROVIDER_HALT,
    SNAPSHOT_SAFETY_BLOCK,
    SNAPSHOT_SCHEMA_VERSION,
    SNAPSHOT_ERROR_STORM,
    SNAPSHOT_METADATA_VOLUME,
    SNAPSHOTS_MULTI_TURN,
    TOP_LEVEL_KEY_ORDER,
    serialize_snapshot,
    snapshots_equal,
)
from tests.fixtures.canonical_transitions import (
    CLUSTER_A,
    CLUSTER_DEFAULT,
    PERSONA_A,
    PERSONA_DEFAULT,
)


_UUID_PATTERN = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$"
)


def _base_stage_name(stage_name: str) -> str:
    if ":" in stage_name and stage_name[:2].isdigit():
        return stage_name.split(":", 1)[1]
    return stage_name


def _iter_scalar_snapshots() -> list[dict[str, Any]]:
    return [
        SNAPSHOT_HAPPY_PATH,
        SNAPSHOT_SAFETY_BLOCK,
        SNAPSHOT_GOVERNOR_BLOCK,
        SNAPSHOT_PROVIDER_HALT,
        REPLAY_SNAPSHOTS["provider_continue"],
        SNAPSHOT_MEMORY_HALT,
        REPLAY_SNAPSHOTS["memory_continue"],
        SNAPSHOT_PERSONA_FAILURE,
        SNAPSHOT_CLUSTER_FAILURE,
        REPLAY_SNAPSHOTS["persona_cluster"],
        SNAPSHOT_CUSTOM_STAGES,
        SNAPSHOT_LONG_PIPELINE_20,
        SNAPSHOT_LONG_PIPELINE_50,
        SNAPSHOT_METADATA_VOLUME,
    ]


class TestCanonicalReplaySnapshotsX4113(unittest.TestCase):
    """X.4.10.13 replay snapshot canon validation."""

    def test_snapshot_schema_is_correct(self) -> None:
        self.assertEqual(REPLAY_SNAPSHOT_LIBRARY_VERSION, "x4.10.13")
        self.assertEqual(SNAPSHOT_SCHEMA_VERSION, "1.0")

        def assert_schema(snapshot: dict[str, Any], label: str) -> None:
            is_v11 = "stage_sequence" in snapshot
            expected_top = list(TOP_LEVEL_KEY_ORDER) + (["stage_sequence"] if is_v11 else [])
            self.assertEqual(list(snapshot.keys()), expected_top, msg=f"{label}: top-level key order mismatch")
            self.assertIn(snapshot["version"], {"1.0", "1.1"}, msg=f"{label}: wrong schema version")
            self.assertIn(snapshot["decision"], {"success", "halt", "continue"}, msg=f"{label}: bad decision")
            self.assertIsInstance(snapshot["memory"], list, msg=f"{label}: memory must be a list")
            self.assertIsInstance(snapshot["stages"], dict, msg=f"{label}: stages must be dict")

            if is_v11:
                self.assertEqual(snapshot["version"], "1.1", msg=f"{label}: v1.1 snapshot must declare version 1.1")
                self.assertIsInstance(snapshot["stage_sequence"], list, msg=f"{label}: stage_sequence must be a list")
                self.assertEqual(len(snapshot["stage_sequence"]), len(snapshot["stages"]), msg=f"{label}: stage_sequence length mismatch")

            for stage_name, stage_snapshot in snapshot["stages"].items():
                self.assertIsInstance(stage_snapshot, dict, msg=f"{label}:{stage_name}: stage snapshot must be dict")
                self.assertEqual(list(stage_snapshot.keys()), ["output", "metadata"], msg=f"{label}:{stage_name}: stage keys order mismatch")
                self.assertIsInstance(stage_snapshot["metadata"], dict, msg=f"{label}:{stage_name}: metadata must be dict")

        for i, snapshot in enumerate(_iter_scalar_snapshots()):
            assert_schema(snapshot, f"scalar[{i}]")

        for i, snapshot in enumerate(SNAPSHOTS_MULTI_TURN):
            assert_schema(snapshot, f"multi_turn[{i}]")

        for variant, snapshot in SNAPSHOT_ERROR_STORM.items():
            assert_schema(snapshot, f"error_storm[{variant}]")

    def test_snapshot_serialization_is_deterministic(self) -> None:
        banned_terms = ("uuid", "random", "nonce", "seed")

        def scan(value: Any, path: str = "root") -> None:
            if isinstance(value, dict):
                for key, item in value.items():
                    text = str(key).lower()
                    for term in banned_terms:
                        self.assertNotIn(term, text, msg=f"nondeterministic key at {path}: {key}")
                    scan(item, f"{path}.{key}")
                return
            if isinstance(value, list):
                for idx, item in enumerate(value):
                    scan(item, f"{path}[{idx}]")
                return
            if isinstance(value, str):
                self.assertIsNone(_UUID_PATTERN.match(value), msg=f"UUID-like value at {path}: {value}")

        all_snapshots = _iter_scalar_snapshots() + SNAPSHOTS_MULTI_TURN + list(SNAPSHOT_ERROR_STORM.values())
        for i, snapshot in enumerate(all_snapshots):
            with self.subTest(snapshot=i):
                s1 = serialize_snapshot(snapshot)
                s2 = serialize_snapshot(snapshot)
                self.assertEqual(s1, s2)
                self.assertTrue(snapshots_equal(snapshot, snapshot))
                scan(snapshot)

        stage_keys_20 = list(SNAPSHOT_LONG_PIPELINE_20["stages"].keys())
        stage_keys_50 = list(SNAPSHOT_LONG_PIPELINE_50["stages"].keys())
        self.assertEqual(SNAPSHOT_LONG_PIPELINE_20["version"], "1.1")
        self.assertEqual(SNAPSHOT_LONG_PIPELINE_50["version"], "1.1")
        self.assertEqual(len(stage_keys_20), len(LONG_PIPELINE_20))
        self.assertEqual(len(stage_keys_50), len(LONG_PIPELINE_50))
        self.assertEqual(stage_keys_20[0], f"01:{LONG_PIPELINE_20[0]}")
        self.assertEqual(stage_keys_20[-1], f"20:{LONG_PIPELINE_20[-1]}")
        self.assertEqual(stage_keys_50[0], f"01:{LONG_PIPELINE_50[0]}")
        self.assertEqual(stage_keys_50[-1], f"50:{LONG_PIPELINE_50[-1]}")
        self.assertEqual(SNAPSHOT_LONG_PIPELINE_20["stage_sequence"], LONG_PIPELINE_20)
        self.assertEqual(SNAPSHOT_LONG_PIPELINE_50["stage_sequence"], LONG_PIPELINE_50)

        for index, key in enumerate(stage_keys_20):
            self.assertEqual(key.split(":", 1)[1], SNAPSHOT_LONG_PIPELINE_20["stage_sequence"][index])
        for index, key in enumerate(stage_keys_50):
            self.assertEqual(key.split(":", 1)[1], SNAPSHOT_LONG_PIPELINE_50["stage_sequence"][index])

    def test_snapshot_metadata_matches_canonical_schemas(self) -> None:
        all_snapshots = _iter_scalar_snapshots() + SNAPSHOTS_MULTI_TURN + list(SNAPSHOT_ERROR_STORM.values())
        for i, snapshot in enumerate(all_snapshots):
            for stage_name, stage_data in snapshot["stages"].items():
                with self.subTest(snapshot=i, stage=stage_name):
                    base = _base_stage_name(stage_name)
                    schema_name = "custom" if base.startswith("custom:") else base
                    metadata = stage_data["metadata"]
                    stage_output = stage_data["output"]
                    if not isinstance(metadata, dict):
                        self.fail(f"{stage_name}: metadata must be dict")

                    is_failure = isinstance(stage_output, dict) and ("error" in stage_output or "reason" in metadata)
                    if is_failure and schema_name in ALL_FAILURE_METADATA_SCHEMAS:
                        self.assertTrue(
                            validate_metadata_shape(metadata, ALL_FAILURE_METADATA_SCHEMAS[schema_name]),
                            msg=f"{stage_name}: failure metadata schema mismatch",
                        )
                    elif schema_name in ALL_METADATA_SCHEMAS:
                        self.assertTrue(
                            validate_metadata_shape(metadata, ALL_METADATA_SCHEMAS[schema_name]),
                            msg=f"{stage_name}: success metadata schema mismatch",
                        )

    def test_snapshot_errors_match_canonical_error_shapes(self) -> None:
        self.assertEqual(SNAPSHOT_SAFETY_BLOCK["final_output"], SAFETY_ERROR_SHAPE)
        self.assertEqual(SNAPSHOT_GOVERNOR_BLOCK["final_output"], GOVERNOR_ERROR_SHAPE)
        self.assertEqual(SNAPSHOT_PROVIDER_HALT["final_output"], PROVIDER_ERROR_SHAPE)
        self.assertEqual(SNAPSHOT_MEMORY_HALT["final_output"], MEMORY_ERROR_SHAPE)
        self.assertEqual(SNAPSHOT_PERSONA_FAILURE["final_output"], PERSONA_ERROR_SHAPE)
        self.assertEqual(SNAPSHOT_CLUSTER_FAILURE["final_output"], CLUSTER_ERROR_SHAPE)

        for variant, halt_stage in ERROR_STORM_HALTING_EXPECTATIONS.items():
            with self.subTest(variant=variant):
                self.assertEqual(SNAPSHOT_ERROR_STORM[variant]["final_output"], ALL_ERROR_SHAPES[halt_stage])
                self.assertEqual(SNAPSHOT_ERROR_STORM[variant]["decision"], "halt")

    def test_snapshot_persona_cluster_match_transitions(self) -> None:
        for key in (
            "happy_path",
            "provider_continue",
            "memory_continue",
            "persona_cluster",
            "custom_stages",
            "long_pipeline_20",
            "long_pipeline_50",
            "metadata_volume",
        ):
            with self.subTest(key=key):
                snapshot = REPLAY_SNAPSHOTS[key]
                self.assertEqual(snapshot["persona"], PERSONA_A)
                self.assertEqual(snapshot["cluster"], CLUSTER_A)

        for key in (
            "safety_block",
            "governor_block",
            "provider_halt",
            "memory_halt",
            "persona_failure",
        ):
            with self.subTest(key=key):
                snapshot = REPLAY_SNAPSHOTS[key]
                self.assertEqual(snapshot["persona"], PERSONA_DEFAULT)
                self.assertEqual(snapshot["cluster"], CLUSTER_DEFAULT)

        cluster_failure = REPLAY_SNAPSHOTS["cluster_failure"]
        self.assertEqual(cluster_failure["persona"], PERSONA_A)
        self.assertEqual(cluster_failure["cluster"], CLUSTER_DEFAULT)

        self.assertEqual(len(SNAPSHOTS_MULTI_TURN), len(PERSONA_EVOLUTION_10))
        for i, snapshot in enumerate(SNAPSHOTS_MULTI_TURN):
            with self.subTest(turn=i):
                self.assertEqual(snapshot["persona"], PERSONA_EVOLUTION_10[i])
                self.assertEqual(snapshot["cluster"], CLUSTER_EVOLUTION_10[i])
                self.assertEqual(snapshot["final_output"], PROVIDER_OUTPUTS_10[i])
                self.assertEqual(len(snapshot["memory"]), i + 1)

    def test_snapshot_registry_contains_expected_keys(self) -> None:
        expected_keys = {
            "happy_path",
            "safety_block",
            "governor_block",
            "provider_halt",
            "provider_continue",
            "memory_halt",
            "memory_continue",
            "persona_failure",
            "cluster_failure",
            "persona_cluster",
            "custom_stages",
            "replay_snapshot",
            "long_pipeline_20",
            "long_pipeline_50",
            "multi_turn",
            "error_storm",
            "metadata_volume",
        }
        self.assertEqual(set(REPLAY_SNAPSHOTS.keys()), expected_keys)
        self.assertIs(REPLAY_SNAPSHOTS["multi_turn"], SNAPSHOTS_MULTI_TURN)
        self.assertIs(REPLAY_SNAPSHOTS["error_storm"], SNAPSHOT_ERROR_STORM)


if __name__ == "__main__":
    unittest.main()
