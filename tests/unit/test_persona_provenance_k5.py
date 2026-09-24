"""Batch K / Phase K.5-K.6 — provenance tagging & provenance-aware enforcement.

Covers the K.5/K.6 unified opening prompt (Addendum 6 — Persona Metadata
Provenance Model) and the binding rulings:

- K.5-Q1 (posture defaults = DERIVED): posture-default values such as
  ``governance.retention`` are composition over authored profile/posture
  surfaces, tagged derived, kept in PersonaEffectiveIR and hydratable.
  INJECTED remains reserved for genuine system-side overlays (org/tenant/
  env/gating) — none exist in lowering today, so enforcement is defensive.
- K.5-Q2 (tag visibility): ``ValueIR.provenance`` is a compile-time, in-memory
  annotation with ``compare=False``/``repr=False`` — equality, repr and
  canonical serialization (RuntimePersona canonical dicts/JSON) are untouched.
- K.5-Q3 (enforcement surface): injected-strip applies at the three persona
  exits only — ``build_effective_persona`` (PersonaEffectiveIR),
  ``raise_persona_to_chord`` and ``RuntimeHydrationLayer``. Assembly/cluster/
  scena envelopes receive tags but are not stripped (ECOS-scoped).

Tagging points under test:
- authored by default (parser/lowering-authored values)
- uses merge → DERIVED, deep-copied (no aliasing of the ref persona graph)
- transitive uses merge → DERIVED (transitively re-tagged)
- ``_conflicts`` records → DERIVED; candidate values keep their original tags
- profile-sourced envelope values → DERIVED, including posture defaults
- default-profile injection (chorais@1.0) → DERIVED (K.4-R1 lineage)
- inline authored values win over profile values and stay AUTHORED

Enforcement points under test:
- raising emits authored + safe derived only; INJECTED stripped; "_conflicts"
  never raised; derived values ARE raised (resolved-form mandate, Addendum 7 §4)
- PersonaEffectiveIR envelope + mirrors exclude INJECTED
- RuntimePersona hydration excludes INJECTED on both paths
- round-trip text determinism (raise₂ == raise₁) and per-stage tag determinism
"""

from __future__ import annotations

import copy
import unittest

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.raising import raise_persona_to_chord
from chord.ir.types import (
    PROVENANCE_AUTHORED,
    PROVENANCE_DERIVED,
    PROVENANCE_INJECTED,
    ListIR,
    MapIR,
    PersonaIR,
    StringIR,
    is_injected,
)
from chord.parser.ast import parse_chord_text
from tests.fixtures.governance.canonical_fixtures import (
    canonical_postures,
    canonical_profiles,
)

from chorais.runtime.hydration import RuntimeHydrationLayer


# ---------------------------------------------------------------------------
# Sources
# ---------------------------------------------------------------------------

USES_SRC = """\
persona > Base@1.0 {
    cognition {
        reasoning_modality: "analytical"
    }
    config {
        io_multiplicity { mode "bounded" }
    }
}

persona > Mid@1.0 {
    cognition {
        description: "Mid"
    }
    uses {
        cognition Base@1.0
        config Base@1.0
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

persona > ConflictCaller@1.0 {
    cognition {
        description: "Caller"
        reasoning_modality: "creative"
    }
    uses {
        cognition Base@1.0
    }
}
"""

PROFILE_SRC = """\
persona > Governed@1.0 {
    cognition {
        description: "Governed"
    }
    config {
        identity { role "reviewer" }
        governance { max_stages 50 }
        use profile "base@1.0"
    }
}

persona > InlineWins@1.0 {
    cognition {
        description: "InlineWins"
    }
    config {
        governance { auditability "enhanced" }
        use profile "base@1.0"
    }
}

persona > Plain@1.0 {
    cognition {
        description: "Plain"
    }
}
"""


def _build(source: str) -> dict[str, PersonaIR]:
    ast = parse_chord_text(source, filename="k5.chord")
    file_ir = IRBuilder().build_file_ir(ast)
    return file_ir.personas


def _build_effective(
    source: str,
    persona_key: str,
    *,
    profiles=None,
) -> tuple[PersonaIR, object]:
    ast = parse_chord_text(source, filename="k5.chord")
    file_ir = IRBuilder().build_file_ir(ast)
    patched = copy.deepcopy(file_ir)
    if not patched.profiles:
        patched.profiles = profiles if profiles is not None else canonical_profiles()
    if not patched.postures:
        patched.postures = canonical_postures()
    persona_ir = patched.personas[persona_key]
    effective = EffectiveIRBuilder(patched).build_effective_persona(persona_ir)
    return persona_ir, effective


def _build_effective_mutated(
    source: str,
    persona_key: str,
    mutate,
):
    """Parse, patch registries, apply ``mutate(persona_ir)``, then build."""
    ast = parse_chord_text(source, filename="k5.chord")
    file_ir = IRBuilder().build_file_ir(ast)
    patched = copy.deepcopy(file_ir)
    if not patched.profiles:
        patched.profiles = canonical_profiles()
    if not patched.postures:
        patched.postures = canonical_postures()
    persona_ir = patched.personas[persona_key]
    mutate(persona_ir)
    effective = EffectiveIRBuilder(patched).build_effective_persona(persona_ir)
    return persona_ir, effective


def _provenance_map(values: dict) -> dict[str, str]:
    return {key: value.provenance for key, value in values.items()}


def _first_conflict_record(persona_ir: PersonaIR) -> MapIR:
    conflicts = persona_ir.overrides["_conflicts"]
    assert isinstance(conflicts, ListIR)
    return conflicts.items[0]


# ---------------------------------------------------------------------------
# K.5 — provenance tagging
# ---------------------------------------------------------------------------


class TestProvenanceTagging(unittest.TestCase):
    def test_authored_by_default(self):
        personas = _build(PROFILE_SRC)
        plain = personas["Plain@1.0"]
        for surface in (
            plain.cognition,
            plain.config,
            plain.identity,
            plain.governance,
            plain.compatibility,
            plain.inheritance,
            plain.visibility,
            plain.imports,
            plain.capabilities,
            plain.overrides,
        ):
            for value in surface.values():
                self.assertEqual(value.provenance, PROVENANCE_AUTHORED)

    def test_uses_merge_values_are_derived_and_not_aliased(self):
        personas = _build(USES_SRC)
        base = personas["Base@1.0"]
        mid = personas["Mid@1.0"]
        # merged value: derived + deep-copied (never aliases the source graph)
        merged = mid.cognition["reasoning_modality"]
        self.assertEqual(merged.provenance, PROVENANCE_DERIVED)
        self.assertIsNot(merged, base.cognition["reasoning_modality"])
        # caller's own values stay authored
        self.assertEqual(mid.cognition["description"].provenance, PROVENANCE_AUTHORED)
        # no source retagging: the referenced persona keeps authored tags
        self.assertEqual(
            base.cognition["reasoning_modality"].provenance, PROVENANCE_AUTHORED
        )

    def test_transitive_uses_merge_tags(self):
        top = _build(USES_SRC)["Top@1.0"]
        # own value stays authored
        self.assertEqual(top.cognition["description"].provenance, PROVENANCE_AUTHORED)
        # received from Base via Mid → derived (transitively re-tagged)
        self.assertEqual(
            top.cognition["reasoning_modality"].provenance, PROVENANCE_DERIVED
        )
        # Mid's own cognition was NOT retagged by Top's resolution
        mid = _build(USES_SRC)["Mid@1.0"]
        self.assertEqual(mid.cognition["description"].provenance, PROVENANCE_AUTHORED)

    def test_conflict_records_are_derived_and_candidates_keep_tags(self):
        caller = _build(USES_SRC)["ConflictCaller@1.0"]
        conflicts = caller.overrides["_conflicts"]
        self.assertEqual(conflicts.provenance, PROVENANCE_DERIVED)
        record = _first_conflict_record(caller)
        self.assertEqual(record.provenance, PROVENANCE_DERIVED)
        candidates = record.entries["candidates"]
        # candidate values keep their original (authored) tags
        self.assertEqual(candidates.provenance, PROVENANCE_AUTHORED)
        for candidate in candidates.items:
            self.assertEqual(candidate.provenance, PROVENANCE_AUTHORED)
        # caller wins; the resolved candidate is the caller's authored value
        self.assertEqual(record.entries["resolved"].provenance, PROVENANCE_AUTHORED)
        self.assertEqual(record.entries["origin"].value, "uses-merge")

    def test_profile_sourced_envelope_values_are_derived(self):
        _, effective = _build_effective(PROFILE_SRC, "Governed@1.0")
        envelope = effective.governance_envelope
        # profile-sourced: base@1.0 → derived
        self.assertEqual(envelope.governance["auditability"].provenance, PROVENANCE_DERIVED)
        self.assertEqual(envelope.governance["risk_class"].provenance, PROVENANCE_DERIVED)
        self.assertEqual(envelope.identity["owner"].provenance, PROVENANCE_DERIVED)
        self.assertEqual(envelope.compatibility["provider_tier"].provenance, PROVENANCE_DERIVED)
        # posture default: standard@1.0 retention = 90d → DERIVED (K.5-Q1)
        self.assertEqual(envelope.governance["retention"].value, "90d")
        self.assertEqual(envelope.governance["retention"].provenance, PROVENANCE_DERIVED)
        # inline authored: persona's own values stay authored
        self.assertEqual(envelope.governance["max_stages"].provenance, PROVENANCE_AUTHORED)
        self.assertEqual(envelope.identity["role"].provenance, PROVENANCE_AUTHORED)

    def test_posture_default_retention_is_derived_not_injected(self):
        # K.5-Q1 ruling (b): retention from standard@1.0 posture defaults is
        # DERIVED — composition over authored profile surfaces. It is kept in
        # PersonaEffectiveIR and hydratable.
        _, effective = _build_effective(PROFILE_SRC, "Governed@1.0")
        retention = effective.governance_metadata["retention"]
        self.assertEqual(retention.value, "90d")
        self.assertEqual(retention.provenance, PROVENANCE_DERIVED)
        self.assertFalse(is_injected(retention))
        rt = RuntimeHydrationLayer().hydrate_persona_effective(effective)
        self.assertEqual(rt.governance["retention"], "90d")

    def test_default_profile_values_are_derived(self):
        # No profile declared → default profile chorais@1.0 (K.4-R1 lineage):
        # default-profile metadata is derived, not INJECTED.
        _, effective = _build_effective(PROFILE_SRC, "Plain@1.0")
        self.assertEqual(effective.identity_metadata["owner"].value, "chorais")
        self.assertEqual(effective.identity_metadata["owner"].provenance, PROVENANCE_DERIVED)
        self.assertEqual(
            effective.governance_metadata["auditability"].provenance, PROVENANCE_DERIVED
        )
        self.assertEqual(
            effective.compatibility_metadata["provider_tier"].provenance,
            PROVENANCE_DERIVED,
        )

    def test_inline_authored_wins_over_profile_and_stays_authored(self):
        _, effective = _build_effective(PROFILE_SRC, "InlineWins@1.0")
        # inline auditability "enhanced" wins over profile auditability "standard"
        self.assertEqual(effective.governance_metadata["auditability"].value, "enhanced")
        self.assertEqual(
            effective.governance_metadata["auditability"].provenance, PROVENANCE_AUTHORED
        )
        # profile-only keys arrive derived
        self.assertEqual(
            effective.governance_metadata["risk_class"].provenance, PROVENANCE_DERIVED
        )
        self.assertEqual(
            effective.governance_metadata["retention"].provenance, PROVENANCE_DERIVED
        )

    def test_profile_registry_values_are_not_mutated(self):
        profiles = canonical_profiles()
        _build_effective(PROFILE_SRC, "Governed@1.0", profiles=profiles)
        # tag_derived_mapping deep-copies; the profile registry stays authored
        base = profiles["base@1.0"]
        self.assertEqual(base.governance["risk_class"].provenance, PROVENANCE_AUTHORED)
        self.assertEqual(base.identity["owner"].provenance, PROVENANCE_AUTHORED)


class TestProvenanceDeterminism(unittest.TestCase):
    def test_lowering_tag_map_is_deterministic(self):
        # same input → same tags, per persona and surface
        first = _build(USES_SRC)
        second = _build(USES_SRC)
        for key in ("Base@1.0", "Mid@1.0", "Top@1.0", "ConflictCaller@1.0"):
            for surface in ("cognition", "config", "overrides"):
                self.assertEqual(
                    _provenance_map(getattr(first[key], surface)),
                    _provenance_map(getattr(second[key], surface)),
                )

    def test_effective_envelope_tag_map_is_deterministic(self):
        _, eff1 = _build_effective(PROFILE_SRC, "Governed@1.0")
        _, eff2 = _build_effective(PROFILE_SRC, "Governed@1.0")
        for surface in (
            "identity_metadata",
            "governance_metadata",
            "compatibility_metadata",
        ):
            self.assertEqual(
                _provenance_map(getattr(eff1, surface)),
                _provenance_map(getattr(eff2, surface)),
            )
        self.assertEqual(
            _provenance_map(eff1.persona_cognition),
            _provenance_map(eff2.persona_cognition),
        )

    def test_round_trip_text_determinism_with_tags(self):
        top = _build(USES_SRC)["Top@1.0"]
        self.assertEqual(raise_persona_to_chord(top), raise_persona_to_chord(top))

    def test_round_trip_value_stability_and_tag_collapse(self):
        # lower → raise → re-parse → lower: values are provenance-blind equal;
        # tags deterministically collapse to authored because raising emits the
        # resolved form without provenance (compile-time signal only, K.5-Q2).
        top = _build(USES_SRC)["Top@1.0"]
        raised = raise_persona_to_chord(top)
        second = _build(raised)["Top@1.0"]
        # value-level stability (provenance-blind)
        self.assertEqual(dict(top.cognition), dict(second.cognition))
        self.assertEqual(dict(top.config), dict(second.config))
        # re-parsed raised source has no uses block → tags revert to authored
        for value in second.cognition.values():
            self.assertEqual(value.provenance, PROVENANCE_AUTHORED)
        for value in second.config.values():
            self.assertEqual(value.provenance, PROVENANCE_AUTHORED)


# ---------------------------------------------------------------------------
# K.6 — provenance-aware enforcement (three persona exits)
# ---------------------------------------------------------------------------


class TestProvenanceEnforcement(unittest.TestCase):
    @staticmethod
    def _mark_injected(value) -> None:
        value.provenance = PROVENANCE_INJECTED

    def test_raising_excludes_injected_from_cognition_and_config(self):
        base = _build(USES_SRC)["Base@1.0"]
        self._mark_injected(base.cognition["reasoning_modality"])
        self._mark_injected(base.config["io_multiplicity"])
        raised = raise_persona_to_chord(base)
        self.assertNotIn("reasoning_modality", raised)
        self.assertNotIn("io_multiplicity", raised)

    def test_raising_excludes_injected_extracted_metadata(self):
        governed = _build(PROFILE_SRC)["Governed@1.0"]
        self._mark_injected(governed.identity["role"])
        self._mark_injected(governed.governance["max_stages"])
        raised = raise_persona_to_chord(governed)
        self.assertNotIn('"role"', raised)
        self.assertNotIn("max_stages", raised)

    def test_raising_excludes_injected_on_all_raiseable_blocks(self):
        base = _build(USES_SRC)["Base@1.0"]
        base.visibility["scope"] = StringIR("public")
        base.imports["persona"] = ListIR(items=[StringIR("Other@1.0")])
        base.capabilities["requires"] = ListIR(items=[StringIR("cap-x")])
        base.overrides["Base@1.0"] = StringIR("drop-me")
        self._mark_injected(base.visibility["scope"])
        self._mark_injected(base.imports["persona"])
        self._mark_injected(base.capabilities["requires"])
        self._mark_injected(base.overrides["Base@1.0"])
        raised = raise_persona_to_chord(base)
        self.assertNotIn("visibility {", raised)
        self.assertNotIn("imports {", raised)
        self.assertNotIn("capabilities {", raised)
        self.assertNotIn("override Base@1.0", raised)
        self.assertNotIn("drop-me", raised)

    def test_raising_emits_derived_values(self):
        # resolved-form mandate: derived (uses-merged) values ARE raised
        top = _build(USES_SRC)["Top@1.0"]
        self.assertEqual(
            top.cognition["reasoning_modality"].provenance, PROVENANCE_DERIVED
        )
        raised = raise_persona_to_chord(top)
        self.assertIn('reasoning_modality: "analytical"', raised)

    def test_conflicts_never_raised_even_when_derived(self):
        caller = _build(USES_SRC)["ConflictCaller@1.0"]
        self.assertIn("_conflicts", caller.overrides)
        self.assertEqual(
            caller.overrides["_conflicts"].provenance, PROVENANCE_DERIVED
        )
        raised = raise_persona_to_chord(caller)
        self.assertNotIn("_conflicts", raised)

    def test_effective_persona_excludes_injected_envelope_entries(self):
        # simulate a system-side overlay entering an inline authored block:
        # the persona exit (build_effective_persona) must strip it from the
        # stored envelope and metadata mirrors, preserving derived metadata.
        _, effective = _build_effective_mutated(
            PROFILE_SRC,
            "Governed@1.0",
            lambda p: setattr(p.identity["role"], "provenance", PROVENANCE_INJECTED),
        )
        for block in (
            effective.governance_envelope.identity,
            effective.governance_envelope.governance,
            effective.governance_envelope.compatibility,
            effective.identity_metadata,
            effective.governance_metadata,
            effective.compatibility_metadata,
        ):
            for value in block.values():
                self.assertFalse(
                    is_injected(value), "INJECTED entry surfaced at persona exit"
                )
        # the injected-role value was stripped from the persona exit…
        self.assertNotIn("role", effective.governance_envelope.identity)
        self.assertNotIn("role", effective.identity_metadata)
        # …while derived profile/posture metadata is preserved
        self.assertIn("owner", effective.identity_metadata)
        self.assertIn("retention", effective.governance_metadata)

    def test_envelope_strip_helper_drops_injected_entries(self):
        _, effective = _build_effective(PROFILE_SRC, "Governed@1.0")
        builder = EffectiveIRBuilder.__new__(EffectiveIRBuilder)
        envelope = copy.deepcopy(effective.governance_envelope)
        ghost = StringIR("org-secret")
        ghost.provenance = PROVENANCE_INJECTED
        envelope.governance["org_overlay"] = ghost
        stripped = builder._strip_envelope_injected(envelope)
        self.assertNotIn("org_overlay", stripped.governance)
        self.assertIn("retention", stripped.governance)
        self.assertIn("auditability", stripped.governance)
        self.assertEqual(stripped.posture_ref, envelope.posture_ref)
        self.assertEqual(list(stripped.profiles), list(envelope.profiles))

    def test_hydration_persona_path_excludes_injected(self):
        governed = _build(PROFILE_SRC)["Governed@1.0"]
        self._mark_injected(governed.cognition["description"])
        rt = RuntimeHydrationLayer().hydrate_persona(governed)
        self.assertNotIn("description", dict(rt.cognition))

    def test_hydration_effective_path_excludes_injected(self):
        _, effective = _build_effective(PROFILE_SRC, "Governed@1.0")
        self._mark_injected(effective.identity_metadata["owner"])
        ghost = StringIR("ghost")
        ghost.provenance = PROVENANCE_INJECTED
        effective.persona_config["ghost"] = ghost
        rt = RuntimeHydrationLayer().hydrate_persona_effective(effective)
        self.assertNotIn("owner", dict(rt.identity))
        self.assertNotIn("ghost", dict(rt.config))
        # derived metadata still hydrates (authored + safe derived only)
        self.assertEqual(rt.governance["retention"], "90d")

    def test_effective_persona_mirrors_have_no_injected_entries(self):
        # defensive sweep: nothing injects in lowering today, so every stored
        # entry must be authored or derived (Addendum 6 §2/§3)
        _, effective = _build_effective(PROFILE_SRC, "Governed@1.0")
        for block in (
            effective.identity_metadata,
            effective.governance_metadata,
            effective.behavioral_metadata,
            effective.lifecycle_metadata,
            effective.forensics_metadata,
            effective.ethical_metadata,
            effective.compatibility_metadata,
            effective.persona_cognition,
            effective.persona_config,
            effective.persona_overrides,
            effective.persona_imports,
            effective.persona_inheritance,
            effective.persona_visibility,
            effective.persona_capabilities,
        ):
            for value in block.values():
                self.assertFalse(is_injected(value))
                self.assertIn(
                    value.provenance, (PROVENANCE_AUTHORED, PROVENANCE_DERIVED)
                )


# ---------------------------------------------------------------------------
# Serialization safety (K.5-Q2)
# ---------------------------------------------------------------------------


class TestProvenanceSerializationSafety(unittest.TestCase):
    def test_equality_and_repr_ignore_provenance(self):
        a = StringIR("x")
        b = StringIR("x")
        b.provenance = PROVENANCE_DERIVED
        self.assertEqual(a, b)
        self.assertNotIn("provenance", repr(a))
        self.assertNotIn("provenance", repr(b))
        m1 = MapIR(entries={"k": StringIR("v")})
        m2 = copy.deepcopy(m1)
        m2.entries["k"].provenance = PROVENANCE_INJECTED
        self.assertEqual(m1, m2)

    def test_canonical_serialization_ignores_tags(self):
        _, effective = _build_effective(PROFILE_SRC, "Governed@1.0")
        layer = RuntimeHydrationLayer()
        rt1 = layer.hydrate_persona_effective(effective)
        canonical1 = rt1.to_canonical_json()
        # flipping tags must not change the canonical form (K.5-Q2)
        for value in effective.persona_config.values():
            value.provenance = PROVENANCE_DERIVED
        rt2 = layer.hydrate_persona_effective(effective)
        self.assertEqual(rt2.to_canonical_json(), canonical1)


if __name__ == "__main__":
    unittest.main()