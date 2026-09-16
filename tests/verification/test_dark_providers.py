from __future__ import annotations

import pytest

from cognition.provider.dispatcher import get_llm_client
from cognition.provider.openai import OpenAIClient


pytestmark = pytest.mark.integration


def test_dark_providers_invalid_name_falls_back_to_local() -> None:
    client = get_llm_client("invalid-provider-name")
    output = client.generate({"prompt": "x"})
    assert "local" in output


def test_dark_openai_missing_api_key_returns_deterministic_error() -> None:
    client = OpenAIClient(model="gpt-4o-mini", api_key="")
    output = client.generate({"prompt": "x"})
    assert output.startswith("[openai:missing_api_key]")
