from __future__ import annotations

import time

import pytest

from cognition.provider.dispatcher import get_llm_client


pytestmark = pytest.mark.integration


def test_fastlane_providers_local_under_two_seconds() -> None:
    client = get_llm_client("local")
    start = time.perf_counter()
    out = client.generate({"input": "fastlane"})
    elapsed = time.perf_counter() - start

    assert out
    assert elapsed < 2.0
