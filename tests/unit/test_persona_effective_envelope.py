"""Batch K / Phase K.2 — PersonaIR schema lock & EffectiveIR persona envelope tests.

Covers the Phase K.2 opening prompt:
- PersonaIR schema contract: the seven canonical persona surfaces
  (cognition, config, overrides, imports, inheritance, visibility,
  capabilities) with NO ``uses`` field (Addendum 7 §4 — resolved form)
- PersonaEffectiveIR persona envelope fields: persona_cognition,
  persona_config, persona_overrides, persona_imports, persona_inheritance,
  persona_visibility, persona_capabilities (K.2 mandate §2)
- overrides["_conflicts"] excluded from the envelope (Addendum 7 §3)
- resolved cognition/config mirrored — uses merges were already resolved at
  K.1 lowering (Addendum 7 §4; no uses reconstruction)
- deep-copy isolation between PersonaIR and PersonaEffectiveIR
- provenance model (Addendum 6) is documentation-only in K.2: no
  provenance tagging exists on ValueIR yet (implementation K.5/K.6)

Grammar note: description/reasoning_modality/profile require COLON in the
hardened grammar; these tests use colon forms exclusively.
"""

from __future__ import annotations

import copy
import unittest
from dataclasses import fields as dc_fields

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import (
    ListIR,
    PersonaEffectiveIR,
    PersonaIR,
    StringIR,
)
from chord.parser.ast import parse_chord_text
from tests.fixtures.governance.canonical_fixtures import (
    canonical_postures,
    canonical_profiles,
)

ENVELOPE_SRC = """\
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
    cognition {
        description: "Shared"
    }
}

persona > Analyst@1.0 {
    cognition {
        description: "Analyst persona"
    }
    config {
        identity { role "analyst" }
        compatibility { supported_envelopes ["gov-v1"] }
        io_multiplicity { mode "pair" }
        use profile "base@1.0"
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


def _build_effective(source: str) -> tuple[PersonaIR, PersonaEffectiveIR]:
    ast = parse_chord_text(source, filename="k2.chord")
    file_ir = IRBuilder().build_file_ir(ast)
    patched = copy.deepcopy(file_ir)
    if not patched.profiles:
        patched.profiles = canonical_profiles()
    if not patched.postures:
        patched.postures = canonical_postures()
    persona_ir = patched.personas["Analyst@1.0"]
    effective = EffectiveIRBuilder(patched).build_effective_persona(persona_ir)
    return persona_ir, effective


class TestPersonaIRSchemaLock(unittest.TestCase):
    def test_persona_ir_has_seven_canonical_surfaces(self):
        names = {f.name for f in dc_fields(PersonaIR)}
        required = {
            "cognition",
            "config",
            "overrides",
            "imports",
            "inheritance",
            "visibility",
            "capabilities",
        }
        self.assertLessEqual(required, names)

    def test_persona_ir_has_no_uses_field(self):
        # Addendum 7 §4: uses merges resolve into cognition/config at
        # lowering; the schema must not carry a uses surface.
        names = {f.name for f in dc_fields(PersonaIR)}
        self.assertNotIn("uses", names)

    def test_persona_ir_retains_k1_dedicated_fields(self):
        # GC ruling 1 (K.2): K.1 dedicated fields stay; identity/governance/
        # compatibility live in their dedicated fields while the config dict
        # itself never carries the extracted keys.
        names = {f.name for f in dc_fields(PersonaIR)}
        dedicated = {"profile", "profile_refs", "identity", "governance", "compatibility"}
        self.assertLessEqual(dedicated, names)


class TestPersonaEffectiveIRSchemaLock(unittest.TestCase):
    def test_effective_ir_has_seven_persona_envelope_fields(self):
        names = {f.name for f in dc_fields(PersonaEffectiveIR)}
        required = {
            "persona_cognition",
            "persona_config",
            "persona_overrides",
            "persona_imports",
            "persona_inheritance",
            "persona_visibility",
            "persona_capabilities",
        }
        self.assertLessEqual(required, names)

    def test_effective_ir_has_no_uses_field(self):
        names = {f.name for f in dc_fields(PersonaEffectiveIR)}
        self.assertNotIn("uses", names)

    def test_effective_ir_retains_pre_k2_fields(self):
        names = {f.name for f in dc_fields(PersonaEffectiveIR)}
        legacy = {
            "fields",
            "profile",
            "identity_metadata",
            "governance_metadata",
            "compatibility_metadata",
            "governance_envelope",
        }
        self.assertLessEqual(legacy, names)

    def test_legacy_construction_sites_default_new_fields(self):
        # GC ruling 4 (K.2): legacy PersonaEffectiveIR construction (e.g. the
        # H.2 inheritance path) remains additive-safe with empty defaults.
        effective = PersonaEffectiveIR(name="X", version="1.0", fields={})
        for field_name in (
            "persona_cognition",
            "persona_config",
            "persona_overrides",
            "persona_imports",
            "persona_inheritance",
            "persona_visibility",
            "persona_capabilities",
        ):
            self.assertEqual(getattr(effective, field_name), {})


class TestPersonaEnvelopePopulation(unittest.TestCase):
    def test_envelope_mirrors_persona_ir_surfaces(self):
        persona_ir, effective = _build_effective(ENVELOPE_SRC)

        self.assertEqual(effective.persona_cognition, persona_ir.cognition)
        self.assertEqual(effective.persona_config, persona_ir.config)
        self.assertEqual(effective.persona_imports, persona_ir.imports)
        self.assertEqual(effective.persona_inheritance, persona_ir.inheritance)
        self.assertEqual(effective.persona_visibility, persona_ir.visibility)
        self.assertEqual(effective.persona_capabilities, persona_ir.capabilities)
        self.assertEqual(
            effective.persona_overrides,
            {k: v for k, v in persona_ir.overrides.items() if k != "_conflicts"},
        )

    def test_envelope_cognition_is_resolved_form(self):
        # Addendum 7 §4: uses merges are resolved at lowering; the envelope
        # receives merged cognition (own field + Base's reasoning_modality).
        _, effective = _build_effective(ENVELOPE_SRC)
        self.assertEqual(effective.persona_cognition["description"].value, "Analyst persona")
        self.assertEqual(effective.persona_cognition["reasoning_modality"].value, "analytical")

    def test_envelope_config_free_of_extracted_metadata(self):
        # K.2 mandate §1: identity/governance/compatibility are authored and
        # raised under config { } but stored in dedicated PersonaIR fields;
        # the mirrored config dict carries neither them nor profile refs.
        _, effective = _build_effective(ENVELOPE_SRC)
        for extracted in ("identity", "governance", "compatibility", "profile"):
            self.assertNotIn(extracted, effective.persona_config)
        self.assertIn("io_multiplicity", effective.persona_config)

    def test_envelope_overrides_exclude_conflicts_namespace(self):
        # Addendum 7 §3: overrides["_conflicts"] is internal-only; the
        # authored override entry is preserved.
        persona_ir, effective = _build_effective(ENVELOPE_SRC)
        self.assertIn("_conflicts", persona_ir.overrides)
        self.assertNotIn("_conflicts", effective.persona_overrides)
        self.assertIn("Base@1.0", effective.persona_overrides)

    def test_envelope_no_uses_blocks_anywhere(self):
        _, effective = _build_effective(ENVELOPE_SRC)
        surfaces = (
            effective.persona_cognition,
            effective.persona_config,
            effective.persona_imports,
            effective.persona_inheritance,
            effective.persona_visibility,
            effective.persona_capabilities,
            effective.persona_overrides,
        )
        for surface in surfaces:
            self.assertNotIn("uses", surface)
        self.assertEqual(
            effective.persona_inheritance,
            {"extends": ListIR(items=[StringIR(value="Base@1.0")])},
        )
        self.assertEqual(
            effective.persona_imports,
            {"persona": ListIR(items=[StringIR(value="Shared@1.0")])},
        )

    def test_envelope_fields_are_deep_copies(self):
        persona_ir, effective = _build_effective(ENVELOPE_SRC)

        # Forward isolation: mutating the envelope must not touch PersonaIR.
        effective.persona_cognition["description"] = StringIR(value="MUTATED")
        effective.persona_config["injected"] = StringIR(value="MUTATED")
        self.assertEqual(persona_ir.cognition["description"].value, "Analyst persona")
        self.assertNotIn("injected", persona_ir.config)

        # Reverse isolation: mutating PersonaIR must not touch the envelope.
        persona_ir.visibility["scope"] = StringIR(value="private")
        self.assertEqual(effective.persona_visibility["scope"].value, "public")

    def test_pre_k2_envelope_fields_still_populated(self):
        # Existing envelope surfaces (fields, identity_metadata from the
        # resolved governance envelope) remain intact alongside K.2 fields.
        _, effective = _build_effective(ENVELOPE_SRC)
        self.assertIn("description", effective.fields)
        self.assertIn("role", effective.identity_metadata)
        self.assertEqual(effective.identity_metadata["role"].value, "analyst")


if __name__ == "__main__":
    unittest.main()