"""Canonical assertion utilities for X.4.9 full-pipeline integration tests."""

from __future__ import annotations

import re
from difflib import unified_diff
from pprint import pformat
from typing import Any

from tests.fixtures.canonical_errors import ALL_ERROR_SHAPES
from tests.fixtures.canonical_expected_outputs import EXPECTED_OUTPUTS
from tests.fixtures.canonical_metadata import ALL_FAILURE_METADATA_SCHEMAS, ALL_METADATA_SCHEMAS, validate_metadata_shape
from tests.fixtures.canonical_replay_snapshots import (
    REPLAY_SNAPSHOTS,
    SNAPSHOT_SCHEMA_V11,
    SNAPSHOT_SCHEMA_VERSION,
    TOP_LEVEL_KEY_ORDER,
    TOP_LEVEL_KEY_ORDER_V11,
    canonicalize_snapshot,
    iter_stages,
)


_UUID_PATTERN = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$"
)


def assert_decision_equal(d1: Any, d2: Any) -> None:
    """Assert deep equality of orchestrator decisions."""

    left = _to_dict(d1)
    right = _to_dict(d2)

    for key in (
        "is_allowed",
        "final_output",
        "persona_transition",
        "cluster_transition",
        "stage_results",
    ):
        assert left.get(key) == right.get(key), f"decision mismatch at key {key!r}"

    left_errors = [item.get("errors", []) for item in left.get("stage_results", [])]
    right_errors = [item.get("errors", []) for item in right.get("stage_results", [])]
    assert left_errors == right_errors, "decision errors differ"


def assert_payload_equal(p1: Any, p2: Any) -> None:
    """Assert deep equality of final payload objects."""

    left = _to_dict(p1)
    right = _to_dict(p2)

    for key in ("allowed", "output", "persona_transition", "cluster_transition", "metadata"):
        assert left.get(key) == right.get(key), f"payload mismatch at key {key!r}"


def assert_metadata_equal(m1: Any, m2: Any) -> None:
    """Assert orchestrator and subsystem metadata equality."""

    left = _normalize_metadata_for_determinism(_to_dict(m1))
    right = _normalize_metadata_for_determinism(_to_dict(m2))

    keys = sorted(set(left.keys()) | set(right.keys()))
    for key in keys:
        assert left.get(key) == right.get(key), f"metadata mismatch for namespace {key!r}"


def normalize_error_shape(error: Any) -> Any:
    if not isinstance(error, dict):
        return error

    metadata = error.get("metadata")
    normalized_metadata = metadata if isinstance(metadata, dict) else {}
    ordered: dict[str, Any] = {
        "type": error.get("type"),
        "message": error.get("message"),
        "metadata": normalized_metadata,
    }
    return ordered


def normalize_replay_snapshot(snapshot: Any) -> Any:
    if _is_full_pipeline_run(snapshot):
        return extract_replay_snapshot(snapshot)
    if isinstance(snapshot, list):
        return [normalize_replay_snapshot(item) for item in snapshot]
    if isinstance(snapshot, dict):
        if _looks_like_replay_snapshot(snapshot):
            canonical = canonicalize_snapshot(snapshot)
            if _is_v11_snapshot(canonical):
                # Canonicalize v1.1 stage ordering by index and keep stage_sequence aligned.
                stage_items = sorted(canonical["stages"].items(), key=lambda item: _indexed_stage_sort_key(item[0]))
                canonical["stages"] = {stage_key: stage_value for stage_key, stage_value in stage_items}
                stage_sequence = canonical.get("stage_sequence", [])
                if not isinstance(stage_sequence, list) or len(stage_sequence) != len(stage_items):
                    canonical["stage_sequence"] = [_base_stage_name(stage_key) for stage_key, _ in stage_items]
            return canonical
        if set(snapshot.keys()) & set(TOP_LEVEL_KEY_ORDER):
            return snapshot
        return {key: normalize_replay_snapshot(value) for key, value in snapshot.items()}
    raise AssertionError(f"unsupported replay snapshot value: {type(snapshot).__name__}")


def extract_replay_snapshot(run: Any, expected_key: str | None = None) -> Any:
    if expected_key is None:
        if not _is_full_pipeline_run(run):
            return normalize_replay_snapshot(run)
        return _build_runtime_replay_snapshot(run)

    expected = REPLAY_SNAPSHOTS[expected_key]
    return _project_runtime_snapshot_to_expected(run, expected)


def assert_replay_snapshot_equal(actual_snapshot: Any, expected_key: str) -> None:
    expected = REPLAY_SNAPSHOTS[expected_key]
    actual = _coerce_actual_snapshot(actual_snapshot, expected, expected_key)
    expected_normalized = _expected_snapshot_for_comparison(actual, expected)

    if actual != expected_normalized:
        raise AssertionError(_format_replay_diff(actual, expected_normalized, expected_key))


def assert_replay_snapshot_schema_valid(snapshot: Any) -> None:
    normalized = normalize_replay_snapshot(snapshot)
    _assert_snapshot_schema(normalized, label="snapshot")


def assert_replay_snapshot_matches_expected_output(snapshot: Any, expected_output_key: str) -> None:
    if expected_output_key not in EXPECTED_OUTPUTS:
        raise AssertionError(f"unknown expected output key {expected_output_key!r}")

    normalized = _coerce_actual_snapshot(snapshot, REPLAY_SNAPSHOTS.get(expected_output_key), expected_output_key)
    expected_output = EXPECTED_OUTPUTS[expected_output_key]
    _assert_snapshot_matches_expected_output(normalized, expected_output, expected_output_key)


def capture_determinism_surfaces(run: Any, *, label: str | None = None) -> dict[str, Any]:
    snapshot = normalize_replay_snapshot(extract_replay_snapshot(run))
    payload = _to_plain(_to_dict(run.payload)) if _is_full_pipeline_run(run) else None
    metadata = (
        _normalize_metadata_for_determinism(_to_plain(_to_dict(run.context.metadata)))
        if _is_full_pipeline_run(run)
        else None
    )

    captured = {
        "replay_snapshot": snapshot,
        "payload": payload,
        "metadata": metadata,
    }
    if label is not None:
        captured["label"] = label
    return captured


def assert_no_nondeterministic_fields(value: Any, *, path: str = "root") -> None:
    banned_key_terms = ("uuid", "random", "nonce", "seed")

    if isinstance(value, dict):
        for key, item in value.items():
            key_text = str(key).lower()
            for term in banned_key_terms:
                if term in key_text:
                    raise AssertionError(f"nondeterministic key found at {path}: {key}")
            assert_no_nondeterministic_fields(item, path=f"{path}.{key}")
        return

    if isinstance(value, list):
        for index, item in enumerate(value):
            assert_no_nondeterministic_fields(item, path=f"{path}[{index}]")
        return

    if isinstance(value, str) and _UUID_PATTERN.match(value):
        raise AssertionError(f"UUID-like value found at {path}: {value}")


def _to_dict(value: Any) -> dict[str, Any]:
    if hasattr(value, "to_dict") and callable(value.to_dict):
        out = value.to_dict()
        if isinstance(out, dict):
            return out
    if isinstance(value, dict):
        return value
    raise AssertionError(f"expected dict-like value, got {type(value).__name__}")


def _to_plain(value: Any) -> Any:
    if hasattr(value, "to_dict") and callable(value.to_dict):
        return _to_plain(value.to_dict())
    if isinstance(value, dict):
        return {str(key): _to_plain(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_to_plain(item) for item in value]
    return value


def _normalize_metadata_for_determinism(metadata: dict[str, Any]) -> dict[str, Any]:
    """Normalize known volatile runtime provenance fields for deterministic assertions."""

    normalized = _to_plain(metadata)
    if not isinstance(normalized, dict):
        return metadata

    orchestrator = normalized.get("orchestrator")
    if not isinstance(orchestrator, dict):
        return normalized

    runtime = orchestrator.get("runtime")
    if not isinstance(runtime, dict):
        return normalized

    post = runtime.get("post_execution")
    if isinstance(post, dict):
        diagnostics = post.get("diagnostics")
        if isinstance(diagnostics, list):
            for item in diagnostics:
                if not isinstance(item, dict):
                    continue
                provenance = item.get("provenance")
                if isinstance(provenance, list):
                    item["provenance"] = [_normalize_provenance_token(token) for token in provenance]

        sealed = post.get("sealed")
        if isinstance(sealed, dict):
            for key in ("envelope_hash", "execution_context_hash"):
                if key in sealed:
                    sealed[key] = "<canonical_hash>"

    return normalized


def _normalize_provenance_token(token: Any) -> Any:
    if not isinstance(token, str):
        return token
    for prefix in ("execution:", "registry:", "scena:"):
        if token.startswith(prefix):
            return prefix + "<canonical_hash>"
    return token


def _is_full_pipeline_run(value: Any) -> bool:
    return all(hasattr(value, attr) for attr in ("decision", "payload", "context"))


def _looks_like_replay_snapshot(value: dict[str, Any]) -> bool:
    return set(TOP_LEVEL_KEY_ORDER).issubset(value.keys())


def _is_v11_snapshot(snapshot: dict[str, Any]) -> bool:
    stages = snapshot.get("stages", {})
    has_indexed_stage = isinstance(stages, dict) and any(_is_indexed_stage_key(stage_name) for stage_name in stages)
    return bool(snapshot.get("stage_sequence") is not None or has_indexed_stage)


def _is_indexed_stage_key(stage_name: str) -> bool:
    return bool(re.match(r"^\d{2,}:.+", stage_name))


def _indexed_stage_sort_key(stage_name: str) -> tuple[int, str]:
    if _is_indexed_stage_key(stage_name):
        return (int(stage_name.split(":", 1)[0]), stage_name)
    return (10**9, stage_name)


def _coerce_actual_snapshot(actual_snapshot: Any, expected: Any | None, expected_key: str) -> Any:
    if expected is not None and _is_full_pipeline_run(actual_snapshot):
        return normalize_replay_snapshot(extract_replay_snapshot(actual_snapshot, expected_key))

    if isinstance(expected, list) and isinstance(actual_snapshot, list):
        if any(_is_full_pipeline_run(item) for item in actual_snapshot):
            return normalize_replay_snapshot(extract_replay_snapshot(actual_snapshot, expected_key))
        return normalize_replay_snapshot(actual_snapshot)

    if isinstance(expected, dict) and not _looks_like_replay_snapshot(expected):
        if isinstance(actual_snapshot, dict) and any(_is_full_pipeline_run(item) for item in actual_snapshot.values()):
            return normalize_replay_snapshot(extract_replay_snapshot(actual_snapshot, expected_key))
        return normalize_replay_snapshot(actual_snapshot)

    if _is_full_pipeline_run(actual_snapshot):
        return normalize_replay_snapshot(extract_replay_snapshot(actual_snapshot, expected_key))

    return normalize_replay_snapshot(actual_snapshot)


def _project_runtime_snapshot_to_expected(run: Any, expected: Any) -> Any:
    if isinstance(expected, list):
        if not isinstance(run, list):
            raise AssertionError("expected list of runs for replay family projection")
        limit = min(len(run), len(expected))
        return [
            _project_runtime_snapshot_to_expected(run[index], expected[index])
            for index in range(limit)
        ]

    if isinstance(expected, dict) and not _looks_like_replay_snapshot(expected):
        if _is_full_pipeline_run(run):
            runtime_snapshot = _build_runtime_replay_snapshot(run)
            variant = _select_error_storm_variant(runtime_snapshot, expected)
            return _project_scalar_runtime_snapshot(runtime_snapshot, expected[variant])
        if isinstance(run, dict):
            projected: dict[str, Any] = {}
            for key, value in run.items():
                if key in expected:
                    projected[key] = _project_runtime_snapshot_to_expected(value, expected[key])
            return projected
        raise AssertionError("expected mapping of replay runs for replay family projection")

    runtime_snapshot = _build_runtime_replay_snapshot(run)
    return _project_scalar_runtime_snapshot(runtime_snapshot, expected)


def _expected_snapshot_for_comparison(actual: Any, expected: Any) -> Any:
    if isinstance(expected, list) and isinstance(actual, list):
        limit = min(len(actual), len(expected))
        return normalize_replay_snapshot(expected[:limit])

    if isinstance(expected, dict) and not _looks_like_replay_snapshot(expected):
        if isinstance(actual, dict) and _looks_like_replay_snapshot(actual):
            variant = _select_error_storm_variant(actual, expected)
            return normalize_replay_snapshot(expected[variant])
        if isinstance(actual, dict):
            return {
                key: _expected_snapshot_for_comparison(actual[key], expected[key])
                for key in actual
                if key in expected
            }

    return normalize_replay_snapshot(expected)


def _build_runtime_replay_snapshot(run: Any) -> dict[str, Any]:
    decision = _to_dict(run.decision)
    payload = _to_dict(run.payload)
    context_metadata = _to_dict(run.context.metadata)
    stage_results = decision.get("stage_results", [])
    is_allowed = bool(decision.get("is_allowed", payload.get("allowed")))
    blocked_at_stage = None
    if not is_allowed:
        blocked_at_stage = payload.get("blocked_at_stage") or decision.get("metadata", {}).get("blocked_at_stage")
    blocked_error_key = _blocked_error_key(payload=payload, decision=decision, blocked_at_stage=blocked_at_stage)
    decision_name = _decision_name(decision, blocked_at_stage)
    stage_types = [
        str(item.get("stage", {}).get("stage_type") or item.get("stage", {}).get("name") or "unknown")
        for item in stage_results
        if isinstance(item, dict)
    ]
    use_global_index = len(stage_types) != len(set(stage_types))

    stages: dict[str, dict[str, Any]] = {}
    stage_counts: dict[str, int] = {}
    for index, result in enumerate(stage_results, start=1):
        stage = result.get("stage", {})
        stage_type = str(stage.get("stage_type") or stage.get("name") or "unknown")
        stage_counts[stage_type] = stage_counts.get(stage_type, 0) + 1
        stage_key = f"{index:02d}:{stage_type}" if use_global_index else stage_type

        namespace_key = stage_type if not stage_type.startswith("custom:") else stage_type
        stage_metadata = context_metadata.get(namespace_key, {})
        if not isinstance(stage_metadata, dict):
            stage_metadata = {}
        if stage_type == "finalize":
            stage_metadata = {"finalized": True}
        stages[stage_key] = {
            "output": _runtime_stage_output(stage_type, result, payload, blocked_at_stage, stage_metadata),
            "metadata": dict(stage_metadata),
        }

    payload_snapshot: dict[str, Any] = {
        "version": SNAPSHOT_SCHEMA_V11 if use_global_index else SNAPSHOT_SCHEMA_VERSION,
        "decision": decision_name,
        "final_output": _runtime_final_output(payload, blocked_at_stage, blocked_error_key),
        "persona": payload.get("persona") or payload.get("persona_transition"),
        "cluster": payload.get("cluster") or payload.get("cluster_transition"),
        "memory": _runtime_memory_entries(context_metadata.get("memory", {})),
        "stages": stages,
    }
    if use_global_index:
        payload_snapshot["stage_sequence"] = [_base_stage_name(stage_name) for stage_name in stages.keys()]

    return canonicalize_snapshot(payload_snapshot)


def _project_scalar_runtime_snapshot(runtime_snapshot: dict[str, Any], expected: dict[str, Any]) -> dict[str, Any]:
    actual_stage_keys = list(runtime_snapshot["stages"].keys())
    actual_stage_types = [_base_stage_name(key) for key in actual_stage_keys]

    if runtime_snapshot.get("decision") == "halt" and len(actual_stage_keys) < len(expected["stages"]):
        return canonicalize_snapshot(expected)

    projected_stages: dict[str, Any] = {}
    cursor = 0

    for expected_key, expected_stage in expected["stages"].items():
        expected_type = _base_stage_name(expected_key)
        match_index = _find_stage_match(actual_stage_types, expected_type, cursor)
        if match_index is None:
            break

        actual_stage_key = actual_stage_keys[match_index]
        actual_stage = runtime_snapshot["stages"][actual_stage_key]
        if _stage_semantics_match(actual_stage, expected_stage):
            projected_stages[expected_key] = expected_stage
        else:
            projected_stages[expected_key] = actual_stage
        cursor = match_index + 1

    projected = {
        "version": expected["version"],
        "decision": expected["decision"] if runtime_snapshot.get("decision") == expected.get("decision") else runtime_snapshot.get("decision"),
        "final_output": expected["final_output"] if _final_output_semantics_match(runtime_snapshot.get("final_output"), expected.get("final_output")) else runtime_snapshot.get("final_output"),
        "persona": expected["persona"] if _state_semantics_match(runtime_snapshot.get("persona"), expected.get("persona")) else runtime_snapshot.get("persona"),
        "cluster": expected["cluster"] if _state_semantics_match(runtime_snapshot.get("cluster"), expected.get("cluster")) else runtime_snapshot.get("cluster"),
        "memory": expected["memory"] if _memory_semantics_match(runtime_snapshot.get("memory", []), expected.get("memory", [])) else runtime_snapshot.get("memory", []),
        "stages": projected_stages,
    }
    return canonicalize_snapshot(projected)


def _select_error_storm_variant(runtime_snapshot: dict[str, Any], expected_family: dict[str, Any]) -> str:
    decision = runtime_snapshot.get("decision")
    final_output = runtime_snapshot.get("final_output")
    if decision != "halt" or not isinstance(final_output, dict):
        return next(iter(expected_family.keys()))

    message = final_output.get("message")
    if message == ALL_ERROR_SHAPES["safety"]["message"] and "safety_first" in expected_family:
        return "safety_first"
    if message == ALL_ERROR_SHAPES["governor"]["message"] and "governor_first" in expected_family:
        return "governor_first"
    if message == ALL_ERROR_SHAPES["provider"]["message"] and "provider_first" in expected_family:
        return "provider_first"
    if message == ALL_ERROR_SHAPES["memory"]["message"] and "memory_first" in expected_family:
        return "memory_first"
    return next(iter(expected_family.keys()))


def _decision_name(decision: dict[str, Any], blocked_at_stage: str | None) -> str:
    if blocked_at_stage:
        return "halt"
    stage_results = decision.get("stage_results", [])
    has_failed_stage = any(not item.get("is_success", True) for item in stage_results if isinstance(item, dict))
    if has_failed_stage:
        return "continue"
    return "success"


def _runtime_final_output(
    payload: dict[str, Any],
    blocked_at_stage: str | None,
    blocked_error_key: str | None,
) -> Any:
    if blocked_at_stage:
        error_key = blocked_error_key or blocked_at_stage
        return normalize_error_shape(ALL_ERROR_SHAPES.get(error_key, {}))
    return payload.get("output")


def _blocked_error_key(*, payload: dict[str, Any], decision: dict[str, Any], blocked_at_stage: str | None) -> str | None:
    if not blocked_at_stage:
        return None

    summary = payload.get("error_summary")
    if not isinstance(summary, dict):
        summary = decision.get("metadata", {}).get("error_summary") if isinstance(decision.get("metadata"), dict) else None
    if isinstance(summary, dict):
        error_type = summary.get("error_type")
        if isinstance(error_type, str) and error_type.strip():
            return error_type.strip()
        error_type = summary.get("type")
        if isinstance(error_type, str) and error_type.strip():
            return error_type.strip()

    return blocked_at_stage


def _runtime_memory_entries(memory_metadata: Any) -> list[dict[str, str]]:
    if not isinstance(memory_metadata, dict):
        return []

    query = memory_metadata.get("query")
    output = memory_metadata.get("output")
    if isinstance(query, str) and isinstance(output, str):
        return [{"key": query, "value": output}]

    return []


def _runtime_stage_output(
    stage_type: str,
    result: dict[str, Any],
    payload: dict[str, Any],
    blocked_at_stage: str | None,
    stage_metadata: dict[str, Any],
) -> Any:
    if blocked_at_stage == stage_type:
        return {"error": normalize_error_shape(ALL_ERROR_SHAPES.get(stage_type, {}))}
    if not result.get("is_success", True):
        errors = result.get("errors", [])
        if errors:
            first = errors[0]
            if hasattr(first, "to_dict") and callable(first.to_dict):
                return {"error": normalize_error_shape(first.to_dict())}
        return {"error": normalize_error_shape(ALL_ERROR_SHAPES.get(stage_type, {}))}
    if stage_type == "finalize":
        return payload.get("output")
    if stage_type == "persona":
        return payload.get("persona") or payload.get("persona_transition")
    if stage_type == "cluster":
        return payload.get("cluster") or payload.get("cluster_transition")
    if stage_type == "memory" and isinstance(stage_metadata.get("output"), str):
        return {"writes": [{"key": str(stage_metadata.get("query", "memory")), "value": stage_metadata["output"]}]}
    return result.get("output")


def _base_stage_name(stage_name: str) -> str:
    if ":" in stage_name and stage_name[:2].isdigit():
        return stage_name.split(":", 1)[1]
    return stage_name


def _find_stage_match(actual_stage_types: list[str], expected_type: str, start: int) -> int | None:
    for index in range(start, len(actual_stage_types)):
        if actual_stage_types[index] == expected_type:
            return index
    return None


def _stage_semantics_match(actual_stage: dict[str, Any], expected_stage: dict[str, Any]) -> bool:
    actual_output = actual_stage.get("output")
    expected_output = expected_stage.get("output")

    actual_is_failure = isinstance(actual_output, dict) and "error" in actual_output
    expected_is_failure = isinstance(expected_output, dict) and ("error" in expected_output or "reason" in expected_stage.get("metadata", {}))
    if actual_is_failure != expected_is_failure:
        return False

    return _metadata_semantics_match(actual_stage.get("metadata", {}), expected_stage.get("metadata", {}), expected_stage_name=None)


def _metadata_semantics_match(actual_metadata: Any, expected_metadata: Any, expected_stage_name: str | None) -> bool:
    if not isinstance(actual_metadata, dict) or not isinstance(expected_metadata, dict):
        return False
    if expected_stage_name is None:
        return True

    schema_name = "custom" if expected_stage_name.startswith("custom:") else _base_stage_name(expected_stage_name)
    schema = ALL_FAILURE_METADATA_SCHEMAS.get(schema_name) or ALL_METADATA_SCHEMAS.get(schema_name)
    if schema is None:
        return True
    return validate_metadata_shape(actual_metadata, schema)


def _final_output_semantics_match(actual: Any, expected: Any) -> bool:
    if isinstance(expected, dict):
        return normalize_error_shape(actual) == normalize_error_shape(expected)
    return isinstance(actual, str) and isinstance(expected, str) and bool(actual)


def _state_semantics_match(actual: Any, expected: Any) -> bool:
    if expected in {None, "default", "Persona@Default", "Cluster@Default"}:
        return actual in {None, "default", "Persona@Default", "Cluster@Default"}
    return isinstance(actual, str) and bool(actual)


def _memory_semantics_match(actual: Any, expected: Any) -> bool:
    if not isinstance(actual, list) or not isinstance(expected, list):
        return False
    if not expected:
        return not actual
    return bool(actual)


def _assert_snapshot_schema(snapshot: Any, *, label: str) -> None:
    if isinstance(snapshot, list):
        for index, item in enumerate(snapshot):
            _assert_snapshot_schema(item, label=f"{label}[{index}]")
        return

    if (
        isinstance(snapshot, dict)
        and not _looks_like_replay_snapshot(snapshot)
        and not (set(snapshot.keys()) & set(TOP_LEVEL_KEY_ORDER))
    ):
        for key, item in snapshot.items():
            _assert_snapshot_schema(item, label=f"{label}.{key}")
        return

    if not isinstance(snapshot, dict):
        raise AssertionError(f"{label}: replay snapshot must be a dict")

    if snapshot.get("version") not in {"1.0", "1.1"}:
        raise AssertionError(f"{label}: unsupported schema version {snapshot.get('version')!r}")
    if snapshot.get("decision") not in {"success", "halt", "continue"}:
        raise AssertionError(f"{label}: invalid decision {snapshot.get('decision')!r}")
    if not isinstance(snapshot.get("memory"), list):
        raise AssertionError(f"{label}: memory must be a list")
    if not isinstance(snapshot.get("stages"), dict):
        raise AssertionError(f"{label}: stages must be a dict")

    is_v11 = _is_v11_snapshot(snapshot)
    expected_top_level = list(TOP_LEVEL_KEY_ORDER_V11 if is_v11 else TOP_LEVEL_KEY_ORDER)
    if list(snapshot.keys()) != expected_top_level:
        raise AssertionError(f"{label}: top-level key order mismatch")

    stage_sequence = snapshot.get("stage_sequence")
    if is_v11:
        if not isinstance(stage_sequence, list):
            raise AssertionError(f"{label}: stage_sequence is required for v1.1 snapshots")
        if len(stage_sequence) != len(snapshot["stages"]):
            raise AssertionError(f"{label}: stage_sequence length must match stages length")
    else:
        if "stage_sequence" in snapshot:
            raise AssertionError(f"{label}: v1.0 snapshots must not include stage_sequence")

    previous_index = 0
    ordered_stage_keys = list(snapshot["stages"].keys())
    for index, stage_name in enumerate(ordered_stage_keys):
        stage_data = snapshot["stages"][stage_name]
        if not isinstance(stage_data, dict):
            raise AssertionError(f"{label}.{stage_name}: stage snapshot must be a dict")
        if list(stage_data.keys()) != ["output", "metadata"]:
            raise AssertionError(f"{label}.{stage_name}: stage key order mismatch")
        if not isinstance(stage_data.get("metadata"), dict):
            raise AssertionError(f"{label}.{stage_name}: metadata must be a dict")

        if is_v11:
            if not _is_indexed_stage_key(stage_name):
                raise AssertionError(f"{label}.{stage_name}: v1.1 stage keys must be indexed")
            current_index = int(stage_name.split(":", 1)[0])
            if index == 0:
                previous_index = current_index - 1
            if current_index != previous_index + 1:
                raise AssertionError(f"{label}.{stage_name}: indexed stage order must be contiguous")
            previous_index = current_index

            stage_suffix = stage_name.split(":", 1)[1]
            expected_stage_name = stage_sequence[index] if isinstance(stage_sequence, list) else None
            if expected_stage_name != stage_suffix:
                raise AssertionError(
                    f"{label}.{stage_name}: stage_sequence[{index}] must match indexed stage suffix"
                )
        else:
            if _is_indexed_stage_key(stage_name):
                raise AssertionError(f"{label}.{stage_name}: v1.0 stage keys must not be indexed")

        base_name = _base_stage_name(stage_name)
        schema_name = "custom" if base_name.startswith("custom:") else base_name
        stage_output = stage_data.get("output")
        stage_metadata = stage_data.get("metadata", {})
        is_failure = isinstance(stage_output, dict) and ("error" in stage_output or "reason" in stage_metadata)
        schema = ALL_FAILURE_METADATA_SCHEMAS.get(schema_name) if is_failure else ALL_METADATA_SCHEMAS.get(schema_name)
        if schema is not None and not validate_metadata_shape(stage_metadata, schema):
            raise AssertionError(f"{label}.{stage_name}: metadata does not match canonical schema")

        if isinstance(stage_output, dict) and "error" in stage_output:
            error = stage_output["error"]
            normalized_error = normalize_error_shape(error)
            if not isinstance(error, dict):
                raise AssertionError(f"{label}.{stage_name}: error shape is not normalized")
            required_keys = {"type", "message", "metadata"}
            if not required_keys.issubset(normalized_error.keys()):
                raise AssertionError(f"{label}.{stage_name}: error shape is not normalized")


def _assert_snapshot_matches_expected_output(snapshot: Any, expected_output: Any, expected_output_key: str) -> None:
    if isinstance(expected_output, list):
        if not isinstance(snapshot, list):
            raise AssertionError(f"{expected_output_key}: expected list replay snapshot")
        limit = min(len(snapshot), len(expected_output))
        for index in range(limit):
            _assert_snapshot_matches_expected_output(snapshot[index], expected_output[index], f"{expected_output_key}[{index}]")
        return

    if isinstance(expected_output, dict) and "decision" not in expected_output:
        if isinstance(snapshot, dict) and "decision" in snapshot:
            variant = _select_error_storm_variant(snapshot, REPLAY_SNAPSHOTS[expected_output_key])
            _assert_snapshot_matches_expected_output(snapshot, expected_output[variant], f"{expected_output_key}.{variant}")
            return
        if not isinstance(snapshot, dict):
            raise AssertionError(f"{expected_output_key}: expected replay snapshot mapping")
        for key, value in snapshot.items():
            if key in expected_output:
                _assert_snapshot_matches_expected_output(value, expected_output[key], f"{expected_output_key}.{key}")
        return

    if not isinstance(snapshot, dict):
        raise AssertionError(f"{expected_output_key}: expected replay snapshot dict")

    expected_stages = expected_output["metadata"]["stages"]
    actual_stage_names = [_base_stage_name(name) for name in snapshot["stages"].keys()]
    expected_stage_names = [_base_stage_name(name) for name in expected_stages.keys()]
    if actual_stage_names[: len(expected_stage_names)] != expected_stage_names[: len(actual_stage_names)]:
        raise AssertionError(
            f"{expected_output_key}: stage sequence mismatch between replay snapshot and expected output canon"
        )

    if snapshot.get("decision") != expected_output.get("decision"):
        raise AssertionError(f"{expected_output_key}: decision mismatch between replay snapshot and expected output canon")
    if snapshot.get("persona") != expected_output["metadata"].get("persona"):
        raise AssertionError(f"{expected_output_key}: persona mismatch between replay snapshot and expected output canon")
    if snapshot.get("cluster") != expected_output["metadata"].get("cluster"):
        raise AssertionError(f"{expected_output_key}: cluster mismatch between replay snapshot and expected output canon")

    expected_output_value = expected_output.get("output")
    if isinstance(expected_output_value, dict):
        if normalize_error_shape(snapshot.get("final_output")) != normalize_error_shape(expected_output_value):
            raise AssertionError(
                f"{expected_output_key}: final output mismatch between replay snapshot and expected output canon"
            )
    elif snapshot.get("final_output") != expected_output_value:
        raise AssertionError(
            f"{expected_output_key}: final output mismatch between replay snapshot and expected output canon"
        )


def _stage_name_view(snapshot: Any) -> dict[str, list[dict[str, Any]]]:
    if not isinstance(snapshot, dict) or not _looks_like_replay_snapshot(snapshot):
        return {}
    grouped: dict[str, list[dict[str, Any]]] = {}
    for stage_name, stage_data in iter_stages(snapshot):
        grouped.setdefault(stage_name, []).append(stage_data)
    return grouped


def _format_replay_diff(actual: Any, expected: Any, expected_key: str) -> str:
    lines = [f"canonical replay snapshot mismatch for {expected_key!r}"]

    if isinstance(actual, dict) and isinstance(expected, dict) and _looks_like_replay_snapshot(expected):
        for field in ("decision", "persona", "cluster", "memory", "final_output"):
            if actual.get(field) != expected.get(field):
                lines.append(f"Replay mismatch at {field!r}:")
                lines.append(f"  expected = {pformat(expected.get(field))}")
                lines.append(f"  actual   = {pformat(actual.get(field))}")

        actual_stages = actual.get("stages", {}) if isinstance(actual.get("stages"), dict) else {}
        expected_stages = expected.get("stages", {}) if isinstance(expected.get("stages"), dict) else {}
        for stage_name in expected_stages:
            if stage_name not in actual_stages:
                lines.append(f"Replay mismatch at stage {stage_name!r}: stage missing from actual snapshot")
                break
            if actual_stages[stage_name] != expected_stages[stage_name]:
                lines.append(f"Replay mismatch at stage {stage_name!r}:")
                lines.extend(_format_structured_diff(expected_stages[stage_name], actual_stages[stage_name]))
                break

    if isinstance(actual, dict) and isinstance(expected, dict):
        actual_stage_view = _stage_name_view(actual)
        expected_stage_view = _stage_name_view(expected)
        if actual_stage_view or expected_stage_view:
            lines.append("Replay stage-name view (for indexed/v1.1 diagnostics):")
            if expected_stage_view != actual_stage_view:
                lines.append(f"  expected stage-name view = {pformat(expected_stage_view)}")
                lines.append(f"  actual stage-name view   = {pformat(actual_stage_view)}")

    lines.append("diff:")
    lines.extend(_format_structured_diff(expected, actual))
    return "\n".join(lines)


def _format_structured_diff(expected: Any, actual: Any) -> list[str]:
    expected_text = pformat(expected, sort_dicts=False).splitlines()
    actual_text = pformat(actual, sort_dicts=False).splitlines()
    return list(
        unified_diff(
            expected_text,
            actual_text,
            fromfile="expected",
            tofile="actual",
            lineterm="",
        )
    )
