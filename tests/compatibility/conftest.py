from __future__ import annotations

from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[2]
TRANCHE_ROOT = ROOT / "fugue_docs" / "tickets" / "tranche-X.8.6"
DECOR_ROOT = ROOT / "fugue_docs" / "decors" / "tranche-X.8.6"


@pytest.fixture
def tranche_root() -> Path:
    return TRANCHE_ROOT


@pytest.fixture
def decor_root() -> Path:
    return DECOR_ROOT
