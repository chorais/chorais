from __future__ import annotations

import pytest

from tests.fixtures.x86_precedence_fixtures import (
    HubCanonical,
    build_execution_context,
)


@pytest.fixture
def hub_canonical() -> HubCanonical:
    return HubCanonical()


@pytest.fixture
def build_context():
    return build_execution_context
