from __future__ import annotations

import pytest

from tests.fixtures.x86_precedence_fixtures import (
    HubDivergent,
    build_execution_context,
)


@pytest.fixture
def hub_divergent() -> HubDivergent:
    return HubDivergent()


@pytest.fixture
def build_context():
    return build_execution_context
