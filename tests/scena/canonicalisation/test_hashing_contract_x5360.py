"""Tests for X.5.3.6 — Canonical Hashing Contract."""

from __future__ import annotations

import hashlib
from dataclasses import replace

import pytest

from chorais.scena.canonical import CanonicalScena
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.engine import default_engine
from chorais.scena.canonicalisation.hashing import compute_hash
from chorais.scena.canonicalisation.passes.hashing import HashingPass
from chorais.scena.canonicalisation.serialisation import serialise
from chorais.scena.errors import ScenaCanonicalisationError
from chorais.scena.expansion.model import ExpandedMetadata, ExpandedScena, ExpandedStage, ExpandedTransition


def _expanded_fixture() -> ExpandedScena:
    return ExpandedScena(
        name="demo",
        stages=(
            ExpandedStage(name="extract", type="python", config={"z": 1, "a": 2}),
            ExpandedStage(name="load", type="sql", config={"dsn": "warehouse"}),
        ),
        transitions=(ExpandedTransition(from_="extract", to="load", condition="ok"),),
        metadata=ExpandedMetadata(values={"team": "analytics", "enabled": True}),
    )


def test_compute_hash_returns_sha256_lower_hex() -> None:
    digest = compute_hash(CanonicalScena(name="demo"))
    assert len(digest) == 64
    assert all(c in "0123456789abcdef" for c in digest)


def test_compute_hash_scope_matches_serialised_hashless_bytes() -> None:
    scena = CanonicalScena(name="demo", hash="f" * 64)
    expected = hashlib.sha256(serialise(replace(scena, hash=""))).hexdigest()
    assert compute_hash(scena) == expected


def test_compute_hash_excludes_hash_field_itself() -> None:
    base = CanonicalScena(name="demo", metadata=None, hash="")
    populated = replace(base, hash="a" * 64)
    assert compute_hash(base) == compute_hash(populated)


def test_compute_hash_deterministic_for_identical_semantics() -> None:
    scena_a = CanonicalScena(name="demo")
    scena_b = CanonicalScena(name="demo")
    assert compute_hash(scena_a) == compute_hash(scena_b)


def test_default_engine_uses_concrete_hashing_pass() -> None:
    engine = default_engine()
    assert isinstance(engine.passes[6], HashingPass)


def test_canonicalise_populates_canonical_hash() -> None:
    canon = canonicalise(_expanded_fixture())
    assert len(canon.hash) == 64
    assert all(c in "0123456789abcdef" for c in canon.hash)
    assert canon.hash == compute_hash(canon)


def test_canonical_hash_stable_for_equivalent_expanded_inputs() -> None:
    expanded_a = _expanded_fixture()
    expanded_b = ExpandedScena(
        name="demo",
        stages=(
            ExpandedStage(name="load", type="sql", config={"dsn": "warehouse"}),
            ExpandedStage(name="extract", type="python", config={"a": 2, "z": 1}),
        ),
        transitions=(ExpandedTransition(from_="extract", to="load", condition="ok"),),
        metadata=ExpandedMetadata(values={"enabled": True, "team": "analytics"}),
    )
    canon_a = canonicalise(expanded_a)
    canon_b = canonicalise(expanded_b)
    assert canon_a.hash == canon_b.hash


def test_hashing_failure_raises_and_emits_canonical_error(monkeypatch: pytest.MonkeyPatch) -> None:
    def _boom(_: CanonicalScena) -> str:
        raise ScenaCanonicalisationError(code="SCENA_CANON_HASH_FAILED", message="boom")

    monkeypatch.setattr("chorais.scena.canonicalisation.passes.hashing.compute_hash", _boom)

    ctx = CanonicalisationContext(expanded=_expanded_fixture())
    pass_ = HashingPass()

    with pytest.raises(ScenaCanonicalisationError):
        pass_.run(ctx)

    assert ctx.canon_errors
    assert ctx.canon_errors[-1].code == "HASHING_FAILED"
