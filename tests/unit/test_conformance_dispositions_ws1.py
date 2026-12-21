"""WS-1 conformance-disposition register verification (EBC-1, commission §7 B6).

Machine-checks the register in ``chord/conformance/dispositions.py`` against
the live repository so the register cannot silently drift:

1. Every introspected ``ScenaEffectiveIR`` / ``StageIR`` field has a disposition.
2. Every ``scenaTypeAnchor`` alternative in ``chord/grammar/Chord.g4`` is covered
   (the grammar is parsed, not hand-listed).
3. Every value-IR type (the ``ValueIR`` closure + ``InterpolationIR``) is covered.
4. Entry validity: fate vocabulary, DEFERRED destinations, REJECTED-LOUD tokens.
5. Every REJECTED-LOUD diagnostic token is verifiable in repository source —
   loudness is proven implemented, not claimed.
6. Reverse check: every ``effective_ir.*`` / ``stage_ir.*`` key exists on the
   live dataclass (catches field renames leaving stale keys).
7. Audit-required construct families are present.
"""

from __future__ import annotations

import dataclasses
import re
from pathlib import Path

import pytest

from chord.conformance import (
    CONFORMANCE_FATES,
    DISPOSITIONS,
    ConformanceDispositionError,
    disposition_for,
)
from chord.ir.effective_builder import ScenaEffectiveIR, StageIR
from chord.ir.types import InterpolationIR, ValueIR

REPO_ROOT = Path(__file__).resolve().parents[2]


def _walk_source_files() -> list[Path]:
    roots = [REPO_ROOT / "chorais", REPO_ROOT / "chord"]
    files: list[Path] = []
    for root in roots:
        files.extend(p for p in root.rglob("*.py") if "__pycache__" not in p.parts)
    return files


# ---------------------------------------------------------------------------
# 1. Introspected effective-IR and stage-IR coverage
# ---------------------------------------------------------------------------


def test_every_scena_effective_ir_field_has_disposition() -> None:
    for field in dataclasses.fields(ScenaEffectiveIR):
        construct_id = f"effective_ir.{field.name}"
        assert construct_id in DISPOSITIONS, f"unlisted executable construct: {construct_id}"


def test_every_stage_ir_field_has_disposition() -> None:
    for field in dataclasses.fields(StageIR):
        construct_id = f"stage_ir.{field.name}"
        assert construct_id in DISPOSITIONS, f"unlisted executable construct: {construct_id}"


# ---------------------------------------------------------------------------
# 2. Grammar-anchor coverage (parsed from Chord.g4, not hand-listed)
# ---------------------------------------------------------------------------


def _grammar_anchor_alternatives() -> set[str]:
    grammar = (REPO_ROOT / "chord" / "grammar" / "Chord.g4").read_text(encoding="utf-8")
    match = re.search(r"scenaTypeAnchor\s*\n?\s*:(?P<body>.*?);", grammar, re.DOTALL)
    assert match, "scenaTypeAnchor rule not found in Chord.g4"
    body = match.group("body")
    alternatives = {alt.strip().lower() for alt in body.split("|") if alt.strip()}
    assert alternatives, "no scenaTypeAnchor alternatives parsed"
    return alternatives


def test_every_grammar_stage_anchor_has_disposition() -> None:
    for anchor in _grammar_anchor_alternatives():
        construct_id = f"stage_anchor.{anchor}"
        assert construct_id in DISPOSITIONS, f"unlisted grammar anchor: {construct_id}"


# ---------------------------------------------------------------------------
# 3. Value-IR type coverage
# ---------------------------------------------------------------------------


def _value_ir_type_names() -> set[str]:
    names = {"InterpolationIR"}
    stack = [ValueIR]
    while stack:
        current = stack.pop()
        for subclass in current.__subclasses__():
            if subclass.__module__ == "chord.ir.types":
                names.add(subclass.__name__)
                stack.append(subclass)
    return names


def test_every_value_ir_type_has_disposition() -> None:
    for type_name in _value_ir_type_names():
        construct_id = f"value_ir.{type_name}"
        assert construct_id in DISPOSITIONS, f"unlisted value-IR type: {construct_id}"


# ---------------------------------------------------------------------------
# 4. Entry validity
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("construct_id", sorted(DISPOSITIONS))
def test_entry_validity(construct_id: str) -> None:
    entry = DISPOSITIONS[construct_id]
    assert entry.construct_id == construct_id
    assert entry.fate in CONFORMANCE_FATES, f"{construct_id}: unknown fate {entry.fate!r}"
    assert entry.origin_fate, f"{construct_id}: missing origin_fate provenance"
    assert entry.summary, f"{construct_id}: missing summary"
    if entry.fate == "DEFERRED-AUTHORISED":
        assert entry.destination, f"{construct_id}: DEFERRED-AUTHORISED requires a destination"
    if entry.fate == "REJECTED-LOUD":
        assert entry.diagnostic_token, f"{construct_id}: REJECTED-LOUD requires a diagnostic_token"


def test_disposition_for_unknown_construct_raises() -> None:
    with pytest.raises(ConformanceDispositionError):
        disposition_for("effective_ir.definitely_not_a_field")


# ---------------------------------------------------------------------------
# 5. REJECTED-LOUD tokens verifiable in repository source
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "construct_id",
    sorted(cid for cid, entry in DISPOSITIONS.items() if entry.fate == "REJECTED-LOUD"),
)
def test_rejected_loud_token_verifiable_in_source(construct_id: str) -> None:
    token = DISPOSITIONS[construct_id].diagnostic_token
    assert token
    matching = [path for path in _walk_source_files() if token in path.read_text(encoding="utf-8")]
    assert matching, f"{construct_id}: diagnostic token {token!r} not found in repository source"


# ---------------------------------------------------------------------------
# 6. Reverse check — keys exist on the live dataclasses (rename guard)
# ---------------------------------------------------------------------------


def test_effective_ir_keys_exist_on_dataclass() -> None:
    field_names = {field.name for field in dataclasses.fields(ScenaEffectiveIR)}
    for construct_id in DISPOSITIONS:
        if construct_id.startswith("effective_ir."):
            assert construct_id.removeprefix("effective_ir.") in field_names, (
                f"stale disposition key: {construct_id} does not exist on ScenaEffectiveIR"
            )


def test_stage_ir_keys_exist_on_dataclass() -> None:
    field_names = {field.name for field in dataclasses.fields(StageIR)}
    for construct_id in DISPOSITIONS:
        if construct_id.startswith("stage_ir."):
            assert construct_id.removeprefix("stage_ir.") in field_names, (
                f"stale disposition key: {construct_id} does not exist on StageIR"
            )


# ---------------------------------------------------------------------------
# 7. Audit-required construct families present
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "construct_id",
    [
        "stage_anchor.tool",
        "stage_anchor.custom",
        "stage_anchor.persona",
        "stage_anchor.cluster",
        "stage_anchor.memory",
        "stage_ir.invocations",
        "stage_ir.with_blocks",
        "stage_ir.wait_for",
        "stage_ir.barrier_stages",
        "stage_ir.timeout_ms",
        "stage_ir.deterministic",
        "effective_ir.providers",
        "effective_ir.memory",
        "effective_ir.entry_stage",
        "invocation.kind.tool",
        "invocation.kind.custom",
        "invocation_arg.provider_id",
        "engine.expansion.dual",
        "validation.validate_minor_offpath",
        "probe.sp13_parallel_readiness",
        "probe.sp14_join_semantics",
    ],
)
def test_audit_required_family_present(construct_id: str) -> None:
    assert construct_id in DISPOSITIONS, f"audit-required construct missing: {construct_id}"


def test_ws4_admitted_scheduling_qualifiers_are_consumed() -> None:
    """WS-4 L-ADMIT (dated addendum): the admitted scheduling-qualifier set is
    carried into stage config and CONSUMED by the runtime.  Zero grammar,
    parser, AST or EffectiveIR changes (strategy-first determination)."""
    for field_name in (
        "parallel_mode",
        "parallel_actions",
        "wait_for",
        "aggregate_mode",
        "timeout_ms",
        "timeout_mode",
        "parallel_strategy",
        "deterministic",
        "dependency_edges",
    ):
        entry = DISPOSITIONS[f"stage_ir.{field_name}"]
        assert entry.fate == "CONSUMED", f"stage_ir.{field_name} must be CONSUMED under WS-4 admission, got {entry.fate}"


def test_ws4_excluded_scheduling_qualifiers_remain_rejected_loud() -> None:
    """WS-4 L-ADMIT: barrier synchronisation has no runtime consumer in the
    admitted scope and stays REJECTED-LOUD (no silent executable-construct
    disappearance).  with-blocks were graduated under WS-LE LE-M3 (commission
    §16): the register entry is now CONSUMED for tool-kind stages with
    roster-bearing targets, while the same-code loud gate remains in force
    for unsupported forms (non-tool kinds, roster-less/unresolvable targets)."""
    barrier_entry = DISPOSITIONS["stage_ir.barrier_stages"]
    assert barrier_entry.fate == "REJECTED-LOUD"
    assert barrier_entry.diagnostic_token == "scena.materialisation.unsupported_barrier_qualifier"
    with_blocks_entry = DISPOSITIONS["stage_ir.with_blocks"]
    assert with_blocks_entry.fate == "CONSUMED"
    assert with_blocks_entry.diagnostic_token == "scena.materialisation.unsupported_with_blocks"
    assert "LE-M3" in with_blocks_entry.ws1_change
    foreach_entry = DISPOSITIONS["stage_ir.foreach_blocks"]
    assert foreach_entry.fate == "CONSUMED"
    assert foreach_entry.diagnostic_token is None
