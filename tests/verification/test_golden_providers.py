from __future__ import annotations

import pytest

from cognition.provider.dispatcher import get_llm_client
from cognition.provider.render import render_text_prompt


pytestmark = pytest.mark.integration


def test_golden_providers_local_deterministic_output() -> None:
    client = get_llm_client("local")
    prompt = {"a": 1, "b": {"x": [1, 2, 3]}, "c": "hello"}

    out_a = client.generate(prompt)
    out_b = client.generate(prompt)

    assert out_a == out_b
    assert "[local-text" in out_a


def test_golden_provider_prompt_renderer_stable() -> None:
    payload = {"z": 1, "a": {"k": 2, "j": 1}}
    assert render_text_prompt(payload) == render_text_prompt(payload)
