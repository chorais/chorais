"""Batch K / Phase K.1 — unified persona grammar lowering & raising tests.

Covers (Addendum 7 — Consolidated Clarification Directive):
- unified lowering of all persona body sections into PersonaIR
- Addendum 7 §1: identity/governance/compatibility extracted EXCLUSIVELY
  from config { }; profile config-first with cognition fallback (ruling P-1)
- Addendum 7 §5: transitive, declaration-ordered uses merge
- Addendum 7 §3: conflicts recorded under overrides["_conflicts"] with the
  accepted schema {key, source_ref, candidates, resolved, origin} and never
  raised
- Addendum 7 §4: raising emits the fully-resolved persona (no uses block),
  metadata raised back into config { }
- Addendum 7 §6: BATCHK-DEP-001 deprecation diagnostics for legacy split
  syntax, none for unified syntax
- round-trip determinism: parse -> IR -> raise -> parse -> IR -> raise
  produces textually identical raised source

K.3 additions (lowering/raising pipeline integration):
- deterministic collapse of repeated `use profile` entries (order-preserving,
  duplicate-free, round-trip-stable — spec §5.5, session log §9.8 drift fix)
- split-declaration collation dedups `profile_refs` (order-preserving)
- profile declared only in cognition raises inside `config { }` (P-1 fallback)

Grammar note: description/reasoning_modality/profile require COLON in the
hardened grammar; these tests use colon forms exclusively.
"""

from __future__ import annotations

import unittest

from chord.ir.builder import IRBuilder
from chord.ir.raising import raise_chord_file
from chord.ir.types import ListIR, MapIR, NumberIR, StringIR
from chord.parser.ast import parse_chord_text


def _build(source: str) -> tuple[IRBuilder, object]:
    ast = parse_chord_text(source, filename="test.chord")
    builder = IRBuilder()
    file_ir = builder.build_file_ir(ast)
    return builder, file_ir


UNIFIED_SRC = """\
persona > Base@1.0 {
    cognition {
        reasoning_modality: "analytical"
    }
    config {
        governance { max_stages 50 }
        io_multiplicity { mode "bounded" }
    }
}

persona > Shared@1.0 {
    config {
        profile: "shared-profile"
    }
}

persona > Analyst@1.0 {
    cognition {
        description: "Analyst persona"
    }
    config {
        identity { role "analyst" }
        compatibility { supported_envelopes ["gov-v1"] }
        profile: "analyst-profile"
        use profile "shared-profile"
    }
    inheritance {
        extends Base@1.0
    }
    visibility {
        scope "public"
    }
    imports {
        persona Shared@1.0
    }
    uses {
        cognition Base@1.0
        config Base@1.0
    }
    overrides {
        override Base@1.0 {
            config { governance { max_stages 30 } }
        }
    }
    capabilities {
        requires "risk-analysis"
    }
}
"""

CONFLICT_SRC = """\
persona > Base@1.0 {
    cognition {
        description: "Base persona"
        reasoning_modality: "analytical"
    }
    config {
        io_multiplicity { mode "bounded" }
    }
}

persona > Caller@1.0 {
    cognition {
        description: "Caller persona"
    }
    config {
        io_multiplicity { mode "pair" }
    }
    uses {
        cognition Base@1.0
        config Base@1.0
    }
}
"""

TRANSITIVE_SRC = """\
persona > Leaf@1.0 {
    cognition {
        description: "Leaf"
        reasoning_modality: "causal"
    }
    config {
        io_multiplicity { mode "single" }
    }
}

persona > Mid@1.0 {
    cognition {
        description: "Mid"
    }
    config {
        io_multiplicity { mode "pair" }
    }
    uses {
        cognition Leaf@1.0
        config Leaf@1.0
    }
}

persona > Top@1.0 {
    cognition {
        description: "Top"
    }
    uses {
        cognition Mid@1.0
        config Mid@1.0
    }
}
"""

PROFILE_WINS_SRC = """\
persona > Dual@1.0 {
    cognition {
        profile: "cognition-profile"
    }
    config {
        profile: "config-profile"
    }
}
"""

PROFILE_FALLBACK_SRC = """\
persona > CogOnly@1.0 {
    cognition {
        profile: "cognition-profile"
    }
}
"""

LEGACY_SRC = """\
persona > cognition Legacy@1.0 {
    description: "Legacy cognition"
}

persona > config LegacyCfg@1.0 {
    governance { max_stages 10 }
}
"""

USE_PROFILE_COLLAPSE_SRC = """\
persona > RefUser@1.0 {
    config {
        use profile "alpha@1.0"
        use profile "beta@1.0"
        use profile "alpha@1.0"
        use profile "gamma@1.0"
        use profile "beta@1.0"
    }
}
"""

SPLIT_REFS_SRC = """\
persona > cognition SplitUser@1.0 {
    description: "Split user"
}

persona > config SplitUser@1.0 {
    use profile "alpha@1.0"
    use profile "beta@1.0"
}

persona > config SplitUser@1.0 {
    use profile "alpha@1.0"
    use profile "gamma@1.0"
}
"""


class TestUnifiedPersonaLowering(unittest.TestCase):
    def test_unified_persona_lowers_all_sections(self):
        _, file_ir = _build(UNIFIED_SRC)
        analyst = file_ir.personas["Analyst@1.0"]

        self.assertEqual(analyst.name, "Analyst")
        self.assertEqual(analyst.version, "1.0")
        # cognition: own field + merged field from Base via uses
        self.assertEqual(analyst.cognition["description"].value, "Analyst persona")
        self.assertEqual(analyst.cognition["reasoning_modality"].value, "analytical")
        # config: merged io_multiplicity from Base (survives extraction)
        self.assertIn("io_multiplicity", analyst.config)
        # extracted metadata fields
        self.assertEqual(analyst.profile, "analyst-profile")
        self.assertEqual(analyst.profile_refs, ["shared-profile"])
        self.assertEqual(analyst.identity["role"].value, "analyst")
        self.assertEqual(
            analyst.compatibility["supported_envelopes"].items[0].value, "gov-v1"
        )
        # governance is NOT carried across uses (extracted at Base's build)
        self.assertEqual(analyst.governance, {})
        self.assertEqual(
            analyst.inheritance,
            {"extends": ListIR(items=[StringIR(value="Base@1.0")])},
        )
        self.assertEqual(
            analyst.visibility,
            {"scope": StringIR(value="public")},
        )
        self.assertEqual(
            analyst.imports,
            {"persona": ListIR(items=[StringIR(value="Shared@1.0")])},
        )
        self.assertEqual(
            analyst.capabilities,
            {"requires": ListIR(items=[StringIR(value="risk-analysis")])},
        )
        self.assertEqual(set(analyst.overrides), {"Base@1.0"})
        self.assertNotIn("_conflicts", analyst.overrides)

    def test_metadata_extracted_exclusively_from_config(self):
        _, file_ir = _build(UNIFIED_SRC)
        base = file_ir.personas["Base@1.0"]
        analyst = file_ir.personas["Analyst@1.0"]

        self.assertEqual(base.governance, {"max_stages": NumberIR(value=50)})
        self.assertNotIn("governance", base.config)
        self.assertEqual(
            base.config["io_multiplicity"],
            MapIR(entries={"mode": StringIR(value="bounded")}),
        )
        # identity/compatibility removed from config after extraction
        self.assertNotIn("identity", analyst.config)
        self.assertNotIn("compatibility", analyst.config)

    def test_profile_config_wins_over_cognition(self):
        _, file_ir = _build(PROFILE_WINS_SRC)
        dual = file_ir.personas["Dual@1.0"]

        self.assertEqual(dual.profile, "config-profile")
        # config wins; cognition's profile entry remains in cognition
        # (extraction only pops cognition when config lacks profile)
        self.assertIn("profile", dual.cognition)
        self.assertNotIn("profile", dual.config)

    def test_profile_cognition_fallback(self):
        _, file_ir = _build(PROFILE_FALLBACK_SRC)
        cog_only = file_ir.personas["CogOnly@1.0"]

        self.assertEqual(cog_only.profile, "cognition-profile")
        self.assertNotIn("profile", cog_only.cognition)
        self.assertEqual(cog_only.config, {})

    def test_uses_merge_is_transitive_and_ordered(self):
        _, file_ir = _build(TRANSITIVE_SRC)
        mid = file_ir.personas["Mid@1.0"]
        top = file_ir.personas["Top@1.0"]

        # Mid resolves Leaf first (declaration order)
        self.assertEqual(mid.cognition["reasoning_modality"].value, "causal")
        self.assertEqual(
            mid.config["io_multiplicity"],
            MapIR(entries={"mode": StringIR(value="pair")}),
        )
        self.assertEqual(len(mid.overrides["_conflicts"].items), 2)

        # Top receives merged(Mid) where Mid already resolved Leaf:
        # reasoning_modality arrives from Leaf VIA Mid (transitive),
        # io_multiplicity is Mid's RESOLVED value, not Leaf's raw value.
        self.assertEqual(top.cognition["reasoning_modality"].value, "causal")
        self.assertEqual(top.cognition["description"].value, "Top")
        self.assertEqual(
            top.config["io_multiplicity"],
            MapIR(entries={"mode": StringIR(value="pair")}),
        )
        # Top records only its own merge conflicts (does not inherit Mid's):
        # Top declares no config, so Mid's config merges silently; the only
        # Top-level conflict is the cognition description clash with Mid.
        self.assertEqual(len(top.overrides["_conflicts"].items), 1)
        self.assertEqual(
            top.overrides["_conflicts"].items[0].entries["key"].value, "description"
        )

    def test_uses_conflict_recorded_under_reserved_namespace(self):
        builder, file_ir = _build(CONFLICT_SRC)
        caller = file_ir.personas["Caller@1.0"]

        # Caller's explicit declarations win
        self.assertEqual(caller.cognition["description"].value, "Caller persona")
        self.assertEqual(
            caller.config["io_multiplicity"],
            MapIR(entries={"mode": StringIR(value="pair")}),
        )
        # New keys merge silently, no conflict
        self.assertEqual(caller.cognition["reasoning_modality"].value, "analytical")

        self.assertEqual(builder.diagnostics, [])
        conflicts = caller.overrides["_conflicts"]
        self.assertIsInstance(conflicts, ListIR)
        self.assertEqual(len(conflicts.items), 2)

        cognition_conflict = conflicts.items[0]
        self.assertEqual(cognition_conflict.entries["key"].value, "description")
        self.assertEqual(cognition_conflict.entries["source_ref"].value, "Base@1.0")
        self.assertEqual(
            cognition_conflict.entries["candidates"],
            ListIR(items=[
                StringIR(value="Caller persona"),
                StringIR(value="Base persona"),
            ]),
        )
        self.assertEqual(cognition_conflict.entries["resolved"].value, "Caller persona")
        self.assertEqual(cognition_conflict.entries["origin"].value, "uses-merge")

        config_conflict = conflicts.items[1]
        self.assertEqual(config_conflict.entries["key"].value, "io_multiplicity")
        self.assertEqual(
            config_conflict.entries["candidates"],
            ListIR(items=[
                MapIR(entries={"mode": StringIR(value="pair")}),
                MapIR(entries={"mode": StringIR(value="bounded")}),
            ]),
        )
        self.assertEqual(
            config_conflict.entries["resolved"],
            MapIR(entries={"mode": StringIR(value="pair")}),
        )
        self.assertEqual(config_conflict.entries["origin"].value, "uses-merge")

    def test_legacy_syntax_emits_deprecation_diagnostics(self):
        builder, file_ir = _build(LEGACY_SRC)
        codes = [d["code"] for d in builder.diagnostics]
        self.assertEqual(codes, ["BATCHK-DEP-001", "BATCHK-DEP-001"])
        for diag in builder.diagnostics:
            self.assertEqual(diag["severity"], "warning")
            self.assertEqual(diag["category"], "persona")
            self.assertIn("deprecated", diag["message"])
            self.assertIn("unified syntax", diag["message"])
        # Legacy lowering still preserves the split cognition/config shape
        legacy_cog = file_ir.personas["Legacy@1.0"]
        self.assertEqual(
            legacy_cog.cognition["description"].value, "Legacy cognition"
        )
        legacy_cfg = file_ir.personas["LegacyCfg@1.0"]
        self.assertEqual(legacy_cfg.governance, {"max_stages": NumberIR(value=10)})

    def test_unified_syntax_emits_no_diagnostics(self):
        builder, _ = _build(UNIFIED_SRC)
        self.assertEqual(builder.diagnostics, [])
        # Per-file reset: a builder reused after a legacy build is clean again
        legacy_builder, _ = _build(LEGACY_SRC)
        self.assertEqual(len(legacy_builder.diagnostics), 2)
        unified_ast = parse_chord_text(UNIFIED_SRC, filename="again.chord")
        legacy_builder.build_file_ir(unified_ast)
        self.assertEqual(legacy_builder.diagnostics, [])

    def test_raising_emits_fully_resolved_persona(self):
        _, file_ir = _build(UNIFIED_SRC)
        raised = raise_chord_file(file_ir)

        # Addendum 7 §4: no uses reconstruction
        self.assertNotIn("uses {", raised)
        # Addendum 7 §2: metadata raised into config block
        self.assertIn('identity: {role: "analyst"}', raised)
        self.assertIn('compatibility: {supported_envelopes: ["gov-v1"]}', raised)
        self.assertIn('governance: {max_stages: 50}', raised)
        self.assertIn('profile: "analyst-profile"', raised)
        self.assertIn('use profile "shared-profile"', raised)
        # Addendum 7 §3: reserved namespace never raised
        self.assertNotIn("_conflicts", raised)
        # Batch-K extras raise in canonical form
        self.assertIn("extends Base@1.0", raised)
        self.assertIn('scope "public"', raised)
        self.assertIn("persona Shared@1.0", raised)
        self.assertIn('requires "risk-analysis"', raised)
        self.assertIn("override Base@1.0 {", raised)

    def test_round_trip_determinism(self):
        _, file_ir1 = _build(UNIFIED_SRC)
        raised1 = raise_chord_file(file_ir1)

        _, file_ir2 = _build(raised1)
        raised2 = raise_chord_file(file_ir2)

        self.assertEqual(raised2, raised1)


class TestUseProfileCollapseK3(unittest.TestCase):
    """K.3 acceptance criterion C — deterministic use-profile collapse (spec §5.5)."""

    def test_use_profile_entries_collapse_preserving_order(self):
        builder, file_ir = _build(USE_PROFILE_COLLAPSE_SRC)
        user = file_ir.personas["RefUser@1.0"]

        # Order of first appearance preserved; duplicates dropped.
        self.assertEqual(
            user.profile_refs,
            ["alpha@1.0", "beta@1.0", "gamma@1.0"],
        )
        # use_profile is extracted out of config (never stays a config key)
        self.assertNotIn("use_profile", user.config)
        self.assertEqual(builder.diagnostics, [])

    def test_map_fields_collapses_repeated_use_profile_into_list_ir(self):
        builder = IRBuilder()
        fields = [
            {"use_profile": "alpha@1.0"},
            {"use_profile": "beta@1.0"},
            {"use_profile": "alpha@1.0"},
            {"use_profile": "gamma@1.0"},
            {"use_profile": "beta@1.0"},
        ]
        out = builder.build_persona_fields(fields)
        self.assertIsInstance(out["use_profile"], ListIR)
        self.assertEqual(
            [item.value for item in out["use_profile"].items],
            ["alpha@1.0", "beta@1.0", "gamma@1.0"],
        )
        # Single occurrence keeps the scalar representation (back-compat)
        single = builder.build_persona_fields([{"use_profile": "solo@1.0"}])
        self.assertIsInstance(single["use_profile"], StringIR)
        self.assertEqual(single["use_profile"].value, "solo@1.0")

    def test_split_declaration_refs_collapse_ordered(self):
        builder, file_ir = _build(SPLIT_REFS_SRC)
        split = file_ir.personas["SplitUser@1.0"]

        # Collation of the three legacy split declarations dedups refs
        # in first-appearance order: alpha, beta (decl 1) then gamma (decl 2).
        self.assertEqual(
            split.profile_refs,
            ["alpha@1.0", "beta@1.0", "gamma@1.0"],
        )
        codes = [d["code"] for d in builder.diagnostics]
        self.assertEqual(codes, ["BATCHK-DEP-001"] * 3)

    def test_use_profile_round_trip_stable(self):
        _, file_ir1 = _build(USE_PROFILE_COLLAPSE_SRC)
        raised1 = raise_chord_file(file_ir1)

        # Collapsed refs raise one line per ref, in order
        raised_refs = [
            line.strip() for line in raised1.splitlines() if "use profile" in line
        ]
        self.assertEqual(
            raised_refs,
            ['use profile "alpha@1.0"', 'use profile "beta@1.0"', 'use profile "gamma@1.0"'],
        )

        # Re-parse collapses identically; raise₂ == raise₁
        _, file_ir2 = _build(raised1)
        self.assertEqual(
            file_ir2.personas["RefUser@1.0"].profile_refs,
            ["alpha@1.0", "beta@1.0", "gamma@1.0"],
        )
        raised2 = raise_chord_file(file_ir2)
        self.assertEqual(raised2, raised1)

    def test_cognition_only_profile_raises_into_config(self):
        _, file_ir = _build(PROFILE_FALLBACK_SRC)
        raised = raise_chord_file(file_ir)

        cog_only = file_ir.personas["CogOnly@1.0"]
        self.assertEqual(cog_only.profile, "cognition-profile")
        # P-1 fallback raising: profile raises inside config { }, not cognition
        self.assertIn("config {", raised)
        self.assertIn('profile: "cognition-profile"', raised)
        self.assertNotIn("cognition {", raised)


if __name__ == "__main__":
    unittest.main()