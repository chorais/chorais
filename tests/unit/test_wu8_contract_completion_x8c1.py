"""WU-8 Contract Completion (ECOS-A) — I-1 / I-2 / I-3 evidence suite (x8c1).

Covers:

* I-1 (X4 remediation): ScenaMerger must not mutate input fragments; merged
  block values must survive even when the last fragment carries no block;
  duplicate-stage last-wins resolution stays traced.
* I-2 (ADR-0078 C3): merge evidence (origins, merge_report, conflicts,
  inheritance_traces) is carried on ``CanonicalScena.provenance`` at the
  L1→L2 bridge — outside the canonical semantic form.
* I-3 (ADR-0078 C1): L1-only fields (``concurrency_determinism``,
  ``replay_metadata``) are recorded as hashed projection records
  ``{field, reason, digest_of_l1_form}``.

Provenance is evidence carriage, NOT canonical form: it is excluded from
``to_dict()`` / ``serialise()`` and therefore from the canonical structure
hash (governance-controlled golden surface unchanged).
"""

from __future__ import annotations

import dataclasses
import hashlib
import json

import pytest

from chord.bootstrap.chord_to_scena import (
    canonical_scena_from_file_ir,
    chord_to_scena,
)
from chord.ir.builder import IRBuilder
from chord.ir.types import (
    ConcurrencyDeterminismIR,
    MemoryConfigIR,
    MetadataIR,
    ProviderConfigIR,
    SafetyConfigIR,
    ScenaIR,
    StageIR,
    StringIR,
)
from chord.lowering.scena_merge import ScenaMerger
from chord.lowering.scena_provenance import build_canonical_provenance
from chord.parser.ast import parse_chord_text
from chorais.scena.canonical import (
    CanonicalProvenance,
    CanonicalScena,
)
from chorais.scena.canonicalisation.serialisation import serialise

# ---------------------------------------------------------------------------
# Sources
# ---------------------------------------------------------------------------

PROFILE_PREAMBLE = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}
"""

SOURCE_PLAIN = (
    PROFILE_PREAMBLE
    + """
scena > PlainFlow@1.0 {
    run { chorus: Suite@1.0 }
    metadata {
        owner: "platform-team"
    }

    stage Start {
        tool greet_user(text: "hello", provider_id: "llm")
        goto End
    }

    stage End {}
}
"""
)

SOURCE_MERGED = (
    PROFILE_PREAMBLE
    + """
scena > BaseFlow@1.0 {
    run { chorus: Suite@1.0 }
    metadata {
        owner: "platform-team"
        default_timeout: 30
    }

    stage Start {
        tool greet_user(text: "hello", provider_id: "llm")
        goto End
    }

    stage End {}
}

scena > ChildFlow@1.0 extends BaseFlow@1.0 {
    metadata {
        owner: "support-team"
    }

    stage Start {
        tool greet_user(text: "hi there", provider_id: "llm")
        goto End
    }

    stage Escalate {
        tool escalate_to_human(reason: "manual", provider_id: "internal")
        goto End
    }
}
"""
)

# ---------------------------------------------------------------------------
# I-1 — ScenaMerger defect remediation (X4)
# ---------------------------------------------------------------------------


def _merge(frag0: ScenaIR, frag1: ScenaIR) -> ScenaIR:
    return ScenaMerger().merge_scenas({"S@1.0": [frag0, frag1]})["S@1.0"]


def test_i1_merge_does_not_mutate_input_fragments_metadata():
    frag0 = ScenaIR(name="S", version="1.0", metadata=MetadataIR(values={"a": 1}))
    frag1 = ScenaIR(name="S", version="1.0", metadata=MetadataIR(values={"b": 2}))

    merged = _merge(frag0, frag1)

    assert frag0.metadata.values == {"a": 1}
    assert frag1.metadata.values == {"b": 2}
    assert merged.metadata.values == {"a": 1, "b": 2}
    assert merged.metadata is not frag0.metadata
    assert merged.metadata is not frag1.metadata


@pytest.mark.parametrize(
    ("block_attr", "block_cls"),
    [
        ("metadata", MetadataIR),
        ("providers", ProviderConfigIR),
        ("memory", MemoryConfigIR),
        ("safety", SafetyConfigIR),
    ],
)
def test_i1_block_isolation_all_four_blocks(block_attr: str, block_cls: type):
    frag0 = ScenaIR(name="S", version="1.0")
    setattr(frag0, block_attr, block_cls(values={"k": "parent"}))
    frag1 = ScenaIR(name="S", version="1.0")
    setattr(frag1, block_attr, block_cls(values={"k": "child"}))

    merged = _merge(frag0, frag1)

    input_block = getattr(frag1, block_attr)
    assert input_block.values == {"k": "child"}, "input fragment must be untouched"
    merged_block = getattr(merged, block_attr)
    assert merged_block is not input_block
    assert merged_block.values == {"k": "child"}


def test_i1_merged_values_survive_when_last_fragment_block_is_none():
    frag0 = ScenaIR(name="S", version="1.0", metadata=MetadataIR(values={"a": 1}))
    frag1 = ScenaIR(name="S", version="1.0")
    frag1.metadata = None  # simulate a fragment with no metadata block at all

    merged = _merge(frag0, frag1)

    assert merged.metadata is not None
    assert merged.metadata.values == {"a": 1}
    # The None-block input fragment must stay untouched.
    assert frag1.metadata is None


def test_i1_duplicate_stage_name_last_wins_and_is_traced():
    frag0 = ScenaIR(
        name="S",
        version="1.0",
        stages={"A": StageIR(id="A", name="A", source_order=0)},
    )
    frag1 = ScenaIR(
        name="S",
        version="1.0",
        stages={"A": StageIR(id="A", name="A", source_order=1)},
    )

    merged = _merge(frag0, frag1)

    # Last-wins: the winning StageIR wholesale replaces the earlier one and is
    # a fresh deep copy (never aliased to either input).
    assert list(merged.stages.keys()) == ["A"]
    assert merged.stages["A"].source_order == 1
    assert merged.stages["A"] is not frag0.stages["A"]
    assert merged.stages["A"] is not frag1.stages["A"]
    # The wholesale replacement is traced.
    assert merged.merge_report["override_map"]["stages.A"] == "fragment:1"
    assert any(
        t["from_path"] == "fragment:0"
        and t["to_path"] == "fragment:1"
        and t["reason"] == "override"
        for t in merged.inheritance_traces
    )
    assert merged.origins["stages.A"] == "fragment:1"


def test_i1_merge_report_shape_is_exact():
    frag = ScenaIR(name="S", version="1.0", stages={"A": StageIR(id="A", name="A")})

    merged = ScenaMerger().merge_scenas({"S@1.0": [frag]})["S@1.0"]

    assert set(merged.merge_report.keys()) == {
        "parent_chain",
        "fragment_order",
        "override_map",
    }
    assert merged.merge_report["parent_chain"] == []
    assert merged.merge_report["fragment_order"] == ["fragment:0"]
    assert merged.merge_report["override_map"] == {}


def test_i1_single_fragment_merge_preserves_values_without_mutation():
    frag = ScenaIR(name="S", version="1.0", metadata=MetadataIR(values={"a": 1}))

    merged = ScenaMerger().merge_scenas({"S@1.0": [frag]})["S@1.0"]

    assert frag.metadata.values == {"a": 1}
    assert merged.metadata is not frag.metadata
    assert merged.metadata.values == {"a": 1}


# ---------------------------------------------------------------------------
# I-2 — canonical provenance carriage (ADR-0078 C3)
# ---------------------------------------------------------------------------


def test_i2_provenance_attached_on_plain_scena():
    canonical = chord_to_scena(SOURCE_PLAIN, filename="plain.chord")

    assert isinstance(canonical, CanonicalScena)
    provenance = canonical.provenance
    assert isinstance(provenance, CanonicalProvenance)
    assert provenance.merge_report["parent_chain"] == ()
    assert provenance.merge_report["fragment_order"] == ("fragment:0",)
    assert provenance.origins["metadata.owner"] == "fragment:0"
    assert provenance.origins["stages.Start"] == "fragment:0"
    assert provenance.conflicts == ()
    assert provenance.inheritance_traces == ()


def test_i2_provenance_attached_on_merged_scena():
    ast = parse_chord_text(SOURCE_MERGED, filename="merged.chord")
    file_ir = IRBuilder().build_file_ir(ast)
    child_ir = file_ir.scenas["ChildFlow@1.0"]

    canonical = canonical_scena_from_file_ir(file_ir, child_ir, filename="merged.chord")

    provenance = canonical.provenance
    assert provenance.merge_report["parent_chain"] == ("BaseFlow@1.0",)
    assert provenance.origins["metadata.default_timeout"] == "extends:BaseFlow@1.0"
    assert provenance.origins["metadata.owner"] == "fragment:0"
    assert provenance.merge_report["override_map"]["metadata.owner"] == "fragment:0"
    assert any(
        t["reason"] == "override" and t["to_path"] == "fragment:0"
        for t in provenance.inheritance_traces
    )
    assert provenance.conflicts == ()


def test_i2_provenance_records_conflicts():
    source = (
        PROFILE_PREAMBLE
        + """
scena > BaseFlow@1.0 {
    run { chorus: Suite@1.0 }
    metadata {
        owner: "platform-team"
    }
}

scena > ChildFlow@1.0 extends BaseFlow@1.0 {
    metadata {
        owner: 42
    }
}
"""
    )

    ast = parse_chord_text(source, filename="conflict.chord")
    file_ir = IRBuilder().build_file_ir(ast)
    child_ir = file_ir.scenas["ChildFlow@1.0"]

    canonical = canonical_scena_from_file_ir(
        file_ir, child_ir, filename="conflict.chord"
    )

    conflicts = canonical.provenance.conflicts
    assert len(conflicts) == 1
    assert conflicts[0]["code"] == "SCENA_INHERITANCE_METADATA_TYPE_MISMATCH"


def test_i2_provenance_is_frozen():
    canonical = chord_to_scena(SOURCE_PLAIN)
    provenance = canonical.provenance

    with pytest.raises(TypeError):
        provenance.origins["metadata.owner"] = "tampered"
    with pytest.raises(TypeError):
        provenance.merge_report["parent_chain"] = ("tampered",)
    with pytest.raises(dataclasses.FrozenInstanceError):
        provenance.origins = {}


def test_i2_provenance_excluded_from_canonical_form():
    canonical = chord_to_scena(SOURCE_PLAIN)

    payload = canonical.to_dict()
    assert "provenance" not in payload
    assert b"provenance" not in serialise(canonical)
    # The stored canonical hash is untouched by provenance carriage: a copy
    # with the provenance stripped is hash-identical.
    stripped = dataclasses.replace(canonical, provenance=None)
    assert stripped.hash == canonical.hash


def test_i2_deserialise_yields_no_provenance():
    canonical = chord_to_scena(SOURCE_PLAIN)

    # Provenance is deliberately not part of the canonical round-trip form.
    from chorais.scena.canonicalisation.serialisation import deserialise

    canonical_bytes = serialise(canonical)
    rebuilt = deserialise(canonical_bytes)
    # Provenance is not reconstructible from the canonical form — it is
    # boundary-attached evidence, deliberately outside the round-trip.
    assert rebuilt.provenance is None
    assert "provenance" not in rebuilt.to_dict()
    assert rebuilt.name == canonical.name


# ---------------------------------------------------------------------------
# I-3 — hashed projection records (ADR-0078 C1)
# ---------------------------------------------------------------------------


def _expected_digest(l1_form: object) -> str:
    if dataclasses.is_dataclass(l1_form) and not isinstance(l1_form, type):
        payload = dataclasses.asdict(l1_form)
    else:
        payload = l1_form  # plain L1 containers are already JSON-encodable
    canonical_json = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()


def test_i3_projection_records_present_with_contract_shape():
    canonical = chord_to_scena(SOURCE_PLAIN)

    records = {r.field: r for r in canonical.provenance.projection_records}
    assert set(records) == {"concurrency_determinism", "replay_metadata"}
    for record in records.values():
        assert record.reason == "not_representable_in_L2_canonical_form"
        assert len(record.digest_of_l1_form) == 64
        int(record.digest_of_l1_form, 16)  # hex digest


def test_i3_projection_digest_is_deterministic():
    first = chord_to_scena(SOURCE_PLAIN)
    second = chord_to_scena(SOURCE_PLAIN)

    assert first.provenance.projection_records == second.provenance.projection_records


def test_i3_builder_digest_reflects_l1_form():
    scena = ScenaIR(name="S", version="1.0")
    scena.concurrency_determinism = ConcurrencyDeterminismIR(
        expected_runs=3,
        expected_unique_hashes=2,
        determinism_score=0.75,
    )
    scena.replay_metadata = {"rpl.mode": StringIR(value="strict")}

    provenance = build_canonical_provenance(scena)

    records = {r.field: r for r in provenance.projection_records}
    assert records["concurrency_determinism"].digest_of_l1_form == _expected_digest(
        scena.concurrency_determinism
    )
    # Independent expectation for the ValueIR projection: a StringIR records
    # its inherited provenance tag alongside its value.
    expected_payload = {"rpl.mode": {"provenance": "authored", "value": "strict"}}
    canonical_json = json.dumps(expected_payload, sort_keys=True, separators=(",", ":"))
    assert records["replay_metadata"].digest_of_l1_form == hashlib.sha256(
        canonical_json.encode("utf-8")
    ).hexdigest()


def test_i3_builder_digest_covers_defaults():
    scena = ScenaIR(name="S", version="1.0")

    provenance = build_canonical_provenance(scena)

    records = {r.field: r for r in provenance.projection_records}
    assert records["concurrency_determinism"].digest_of_l1_form == _expected_digest(
        ConcurrencyDeterminismIR()
    )
    # Empty replay_metadata projects to an empty JSON object.
    assert records["replay_metadata"].digest_of_l1_form == hashlib.sha256(
        b"{}"
    ).hexdigest()


def test_i3_builder_digest_is_sensitive_to_l1_changes():
    base = ScenaIR(name="S", version="1.0")
    changed = ScenaIR(name="S", version="1.0")
    changed.concurrency_determinism = ConcurrencyDeterminismIR(expected_runs=9)

    base_records = {r.field: r for r in build_canonical_provenance(base).projection_records}
    changed_records = {
        r.field: r for r in build_canonical_provenance(changed).projection_records
    }

    assert (
        base_records["concurrency_determinism"].digest_of_l1_form
        != changed_records["concurrency_determinism"].digest_of_l1_form
    )