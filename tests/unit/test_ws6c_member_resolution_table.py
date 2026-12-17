"""WS6-C M2 — Effective IR PPRST (member resolution symbol table) conformance.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-CERTIFIED-IMPLEMENTATION-AND-
MILESTONE-EXECUTION-COMMISSION-01 (§9, Milestone M2).

Covers the M2 checklist: registry schema version recorded; stage-scoped
aliases resolve uniquely; stable IDs deterministic (member reordering does
not change aliased IDs; persona-version change does not change logical IDs);
alias/stage/programme rename creates a new identity; correct alias-to-
canonical identity carriage; legacy unaliased compatibility (existing
runtime key rule replicated, behaviour untouched); exactly one candidate per
executable WS6-C symbol; reserved predicate fields never activated
(unsupported non-empty predicate fails explicitly); dormant selection
policy; no general CSP execution; no Registry modification; no silent
fallback; immutable resolution contract (deep-copy isolation).
"""

from __future__ import annotations

import copy
import hashlib
import json
import unittest
from dataclasses import dataclass

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import (
    AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY,
    AUTHORED_PERSONA_ARGUMENT_KEY,
    MEMBER_RESOLUTION_TABLE_SCHEMA_VERSION,
    EffectiveIRBuilder,
    MemberRegistryError,
)
from chord.parser.ast import parse_chord_text


_PREAMBLE = """\
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

persona > cognition Reviewer@1.0 { description: "reviewer" }
persona > cognition Skeptic@1.0 { description: "skeptic" }

assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}
"""


def _source(scena_name: str, stages: str) -> str:
    return _PREAMBLE + f"""

scena > {scena_name} {{
{stages}
  run {{ chorus: MainSuite@1.0 }}
}}
"""


def _build_effective(source: str):
    file_ir = IRBuilder().build_file_ir(parse_chord_text(source))
    scena = next(iter(file_ir.scenas.values()))

    @dataclass
    class _Registry:
        choruses: dict

        def get_chorus(self, key):
            return self.choruses.get(key)

        def merged_registry_entries(self):
            return {}

    effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
        scena, _Registry(choruses=file_ir.choruses)
    )
    return effective


def _expected_logical_id(
    programme_scope: str, stage_identity: str, authored_symbol: str
) -> str:
    payload = {
        "authored_symbol": authored_symbol,
        "programme_scope": programme_scope,
        "stage_identity": stage_identity,
    }
    canonical = json.dumps(
        payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    )
    return "member:" + hashlib.sha256(canonical.encode("utf-8")).hexdigest()


_ALIASED_SINGLE = """\
  stage Deliberate {
    persona Reviewer(question: "q") as Rev
    persona Skeptic(question: "q")
    goto End
  }
  stage End {}
"""

_ALIASED_REORDERED = """\
  stage Deliberate {
    persona Skeptic(question: "q")
    persona Reviewer(question: "q") as Rev
    goto End
  }
  stage End {}
"""


class TestWs6cMemberResolutionTable(unittest.TestCase):
    def _stage(self, effective, name="Deliberate"):
        for stage in effective.stages.values():
            if stage.name == name:
                return stage
        self.fail(f"stage {name} not found")

    # --- schema and shape -------------------------------------------------

    def test_schema_version_recorded(self):
        effective = _build_effective(_source("AliasProbe@1.0", _ALIASED_SINGLE))
        table = self._stage(effective).member_resolution_table
        self.assertEqual(
            table.get("schema_version"), MEMBER_RESOLUTION_TABLE_SCHEMA_VERSION
        )
        self.assertEqual(MEMBER_RESOLUTION_TABLE_SCHEMA_VERSION,
                         "ws6c-member-registry:1.0")

    def test_aliased_symbol_shape_and_origins(self):
        effective = _build_effective(_source("AliasProbe@1.0", _ALIASED_SINGLE))
        symbols = self._stage(effective).member_resolution_table["symbols"]
        # Exact reference keys only — no canonical-name fallback entries.
        self.assertEqual(set(symbols), {"Rev", "Skeptic"})

        rev = symbols["Rev"]
        self.assertEqual(rev["symbol"], {"name": "Rev", "scope": "Deliberate",
                                         "kind": "member"})
        self.assertEqual(rev["identity_origin"], "authored_alias")
        self.assertEqual(rev["reference_key"], "Rev")
        self.assertEqual(rev["canonical_persona"],
                         {"name": "Reviewer", "version": "1.0"})
        self.assertEqual(rev["stage_identity"], "Deliberate")

        contract = rev["resolution_contract"]
        self.assertEqual(contract["resolver"],
                         {"name": "persona_registry", "version": 1})
        self.assertEqual(contract["target"], {"object_types": ["persona"]})
        self.assertEqual(contract["query"], {"canonical_ref": "Reviewer@1.0"})
        self.assertEqual(
            contract["predicates"],
            {"schema_version": 1, "expression": None, "status": "reserved"},
        )
        self.assertEqual(contract["cardinality"],
                         {"candidates": "one", "selected": "exactly_one"})
        self.assertEqual(contract["selection"],
                         {"policy": "authored_exact_ref", "policy_version": 1})

        self.assertEqual(rev["candidates"],
                         [{"registry_object_id": "persona:reviewer@1.0"}])
        self.assertEqual(
            rev["binding"],
            {
                "logical_member_id": _expected_logical_id(
                    "AliasProbe@1.0", "Deliberate", "Rev"
                ),
                "selected_registry_object_id": "persona:reviewer@1.0",
                "execution_binding_id": None,
            },
        )
        self.assertEqual(rev["recovery"],
                         {"rediscovery_permitted": False, "recovery_policy": None})

    def test_legacy_unaliased_origin_and_key_rule(self):
        effective = _build_effective(_source("AliasProbe@1.0", _ALIASED_SINGLE))
        skeptic = self._stage(effective).member_resolution_table["symbols"]["Skeptic"]
        self.assertEqual(skeptic["identity_origin"], "positional_legacy")
        self.assertEqual(skeptic["reference_key"], "Skeptic")
        self.assertEqual(
            skeptic["binding"]["logical_member_id"],
            _expected_logical_id("AliasProbe@1.0", "Deliberate", "Skeptic"),
        )

    def test_duplicate_target_legacy_keys_positional(self):
        stages = """\
  stage Deliberate {
    persona Reviewer(question: "q")
    persona Reviewer(question: "q2")
    goto End
  }
  stage End {}
"""
        effective = _build_effective(_source("AliasProbe@1.0", stages))
        symbols = self._stage(effective).member_resolution_table["symbols"]
        self.assertEqual(set(symbols), {"Reviewer#0", "Reviewer#1"})
        for key in ("Reviewer#0", "Reviewer#1"):
            self.assertEqual(symbols[key]["identity_origin"], "positional_legacy")
        self.assertNotEqual(
            symbols["Reviewer#0"]["binding"]["logical_member_id"],
            symbols["Reviewer#1"]["binding"]["logical_member_id"],
        )

    def test_tool_only_stage_has_empty_symbols(self):
        stages = """\
  stage Probe {
    tool file_read(path: "input.txt", provider_id: "intrinsic.local")
    goto End
  }
  stage End {}
"""
        effective = _build_effective(_source("AliasProbe@1.0", stages))
        table = self._stage(effective, "Probe").member_resolution_table
        self.assertEqual(table["symbols"], {})

    # --- stable identity (Strategy A) -------------------------------------

    def test_repeated_builds_deterministic(self):
        first = _build_effective(_source("AliasProbe@1.0", _ALIASED_SINGLE))
        second = _build_effective(_source("AliasProbe@1.0", _ALIASED_SINGLE))
        self.assertEqual(
            self._stage(first).member_resolution_table,
            self._stage(second).member_resolution_table,
        )

    def test_member_reordering_preserves_aliased_ids(self):
        ordered = _build_effective(_source("AliasProbe@1.0", _ALIASED_SINGLE))
        reordered = _build_effective(_source("AliasProbe@1.0", _ALIASED_REORDERED))
        rev_ordered = self._stage(ordered).member_resolution_table["symbols"]["Rev"]
        rev_reordered = self._stage(reordered).member_resolution_table["symbols"]["Rev"]
        self.assertEqual(
            rev_ordered["binding"]["logical_member_id"],
            rev_reordered["binding"]["logical_member_id"],
        )

    def test_persona_version_change_preserves_logical_id(self):
        source_v1 = _PREAMBLE.replace(
            "persona > cognition Reviewer@1.0",
            "persona > cognition Reviewer@1.1",
        ) + """

scena > AliasProbe@1.0 {
  stage Deliberate {
    persona Reviewer(question: "q") as Rev
    goto End
  }
  stage End {}
  run { chorus: MainSuite@1.0 }
}
"""
        base = _build_effective(_source("AliasProbe@1.0",
            """\
  stage Deliberate {
    persona Reviewer(question: "q") as Rev
    goto End
  }
  stage End {}
"""))
        changed = _build_effective(source_v1)
        rev_base = self._stage(base).member_resolution_table["symbols"]["Rev"]
        rev_changed = self._stage(changed).member_resolution_table["symbols"]["Rev"]
        self.assertEqual(
            rev_base["binding"]["logical_member_id"],
            rev_changed["binding"]["logical_member_id"],
        )
        self.assertEqual(
            rev_changed["binding"]["selected_registry_object_id"],
            "persona:reviewer@1.1",
        )

    def test_alias_rename_creates_new_identity(self):
        renamed = _ALIASED_SINGLE.replace("as Rev", "as Revisor")
        base = _build_effective(_source("AliasProbe@1.0", _ALIASED_SINGLE))
        other = _build_effective(_source("AliasProbe@1.0", renamed))
        symbols_base = self._stage(base).member_resolution_table["symbols"]
        symbols_other = self._stage(other).member_resolution_table["symbols"]
        self.assertNotEqual(
            symbols_base["Rev"]["binding"]["logical_member_id"],
            symbols_other["Revisor"]["binding"]["logical_member_id"],
        )

    def test_stage_rename_creates_new_identity(self):
        renamed = _ALIASED_SINGLE.replace("stage Deliberate", "stage Scrutiny")
        base = _build_effective(_source("AliasProbe@1.0", _ALIASED_SINGLE))
        other = _build_effective(_source("AliasProbe@1.0", renamed))
        self.assertNotEqual(
            self._stage(base).member_resolution_table["symbols"]["Rev"]
            ["binding"]["logical_member_id"],
            self._stage(other, "Scrutiny").member_resolution_table["symbols"]["Rev"]
            ["binding"]["logical_member_id"],
        )

    def test_programme_scope_change_creates_new_identity(self):
        base = _build_effective(_source("AliasProbe@1.0", _ALIASED_SINGLE))
        other = _build_effective(_source("AliasProbe@2.0", _ALIASED_SINGLE))
        self.assertNotEqual(
            self._stage(base).member_resolution_table["symbols"]["Rev"]
            ["binding"]["logical_member_id"],
            self._stage(other).member_resolution_table["symbols"]["Rev"]
            ["binding"]["logical_member_id"],
        )

    def test_cross_stage_alias_reuse_permitted_distinct_ids(self):
        stages = """\
  stage Deliberate {
    persona Reviewer(question: "q") as Rev
    goto End
  }
  stage Recheck {
    persona Skeptic(question: "q") as Rev
    goto End
  }
  stage End {}
"""
        effective = _build_effective(_source("AliasProbe@1.0", stages))
        delib = self._stage(effective, "Deliberate").member_resolution_table["symbols"]
        recheck = self._stage(effective, "Recheck").member_resolution_table["symbols"]
        self.assertEqual(delib["Rev"]["symbol"]["scope"], "Deliberate")
        self.assertEqual(recheck["Rev"]["symbol"]["scope"], "Recheck")
        self.assertNotEqual(
            delib["Rev"]["binding"]["logical_member_id"],
            recheck["Rev"]["binding"]["logical_member_id"],
        )

    def test_two_instances_same_canonical_persona_distinct_aliases(self):
        stages = """\
  stage Deliberate {
    persona Reviewer(question: "q") as RevOne
    persona Reviewer(question: "q2") as RevTwo
    goto End
  }
  stage End {}
"""
        effective = _build_effective(_source("AliasProbe@1.0", stages))
        symbols = self._stage(effective).member_resolution_table["symbols"]
        self.assertEqual(set(symbols), {"RevOne", "RevTwo"})
        for key in ("RevOne", "RevTwo"):
            self.assertEqual(symbols[key]["canonical_persona"],
                             {"name": "Reviewer", "version": "1.0"})
        self.assertNotEqual(
            symbols["RevOne"]["binding"]["logical_member_id"],
            symbols["RevTwo"]["binding"]["logical_member_id"],
        )

    # --- carriage ---------------------------------------------------------

    def test_alias_rides_persona_carriage_map(self):
        effective = _build_effective(_source("AliasProbe@1.0", _ALIASED_SINGLE))
        for inv in self._stage(effective).invocations:
            carriage = inv.arguments[AUTHORED_PERSONA_ARGUMENT_KEY]
            alias_entry = carriage.entries.get(AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY)
            if inv.alias == "Rev":
                self.assertIsNotNone(alias_entry)
                self.assertEqual(alias_entry.value, "Rev")
            else:
                self.assertIsNone(alias_entry)

    # --- fail-closed and immutability --------------------------------------

    def test_unsupported_non_empty_predicate_fails_explicitly(self):
        import chord.ir.effective_builder as eb

        original = eb.MEMBER_RESOLUTION_RESERVED_PREDICATES
        eb.MEMBER_RESOLUTION_RESERVED_PREDICATES = {
            "schema_version": 1,
            "expression": "capability == 'review'",
            "status": "reserved",
        }
        try:
            with self.assertRaises(MemberRegistryError):
                _build_effective(_source("AliasProbe@1.0", _ALIASED_SINGLE))
        finally:
            eb.MEMBER_RESOLUTION_RESERVED_PREDICATES = original

    def test_table_deep_copy_isolation(self):
        first = _build_effective(_source("AliasProbe@1.0", _ALIASED_SINGLE))
        second = _build_effective(_source("AliasProbe@1.0", _ALIASED_SINGLE))
        table_one = self._stage(first).member_resolution_table
        table_two = self._stage(second).member_resolution_table
        self.assertIsNot(table_one, table_two)
        self.assertIsNot(table_one["symbols"], table_two["symbols"])
        table_one["symbols"]["Rev"]["binding"]["logical_member_id"] = "mutated"
        self.assertNotEqual(
            table_two["symbols"]["Rev"]["binding"]["logical_member_id"],
            "mutated",
        )

    def test_source_scena_table_untouched_by_copy(self):
        source = _source("AliasProbe@1.0", _ALIASED_SINGLE)
        file_ir = IRBuilder().build_file_ir(parse_chord_text(source))
        scena = next(iter(file_ir.scenas.values()))

        @dataclass
        class _Registry:
            choruses: dict

            def get_chorus(self, key):
                return self.choruses.get(key)

            def merged_registry_entries(self):
                return {}

        EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena, _Registry(choruses=file_ir.choruses)
        )
        for stage in scena.stages.values():
            self.assertEqual(stage.member_resolution_table, {})


if __name__ == "__main__":
    unittest.main()
