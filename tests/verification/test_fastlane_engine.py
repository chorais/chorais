from __future__ import annotations

import time

import pytest

from cognition.engine.runtime import CognitionEngineRuntime
from tests.verification._helpers import build_context, minimal_cluster_model, minimal_persona_model


pytestmark = pytest.mark.integration


def test_fastlane_engine_minimal_runtime_under_two_seconds() -> None:
    runtime = CognitionEngineRuntime()
    persona = minimal_persona_model()
    cluster = minimal_cluster_model([persona.persona_id])
    context = build_context("fastlane engine")

    start = time.perf_counter()
    result = runtime.execute(cluster, [persona], context)
    elapsed = time.perf_counter() - start

    assert result.trace_hash
    assert elapsed < 2.0
