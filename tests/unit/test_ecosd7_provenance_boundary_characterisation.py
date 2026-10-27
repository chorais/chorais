"""ECOS-D:7 — envelope-exit provenance-boundary characterisation (C-2 remainder).

Characterises the as-found provenance-boundary asymmetry recorded by the
ECOS-C successor input C-2 (K.5-Q3, carried into ECOS-D under D-R4 RE-SCOPE):

- persona exit: ``INJECTED`` envelope values are stripped (K.5-Q3 enforcement,
  ``tests/unit/test_persona_provenance_k5.py``).
- assembly exit: ``INJECTED`` envelope values survive to the effective
  envelope — no strip caller exists on the assembly path
  (``chord/ir/effective_builder.py`` ``build_effective_assembly``; the static
  census likewise finds attach-only envelope sites for cluster and scena).

``INJECTED`` is reserved for genuine system-side overlays (K.5-Q1: org/
tenant/env/gating); chord lowering never produces it, so this test constructs
the overlay side directly — tagging parsed values before the effective build,
the same defensive posture the K.5 suite documents.

This is a CHARACTERISATION of the found architecture (ECOS-D:7 record §4/§5),
not a defect assertion. If a successor tranche unifies envelope-exit
enforcement, the assembly assertions here must be updated to the stripped
form — the test will then document the unified boundary instead of the gap.
"""

from __future__ import annotations

import copy
import unittest

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import PROVENANCE_INJECTED, is_injected
from chord.parser.ast import parse_chord_text
from tests.fixtures.governance.canonical_fixtures import (
    canonical_postures,
    canonical_profiles,
)


_PROFILE = """\
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
"""

_ASSEMBLY_SRC = _PROFILE + """\

assembly ProvBound@1.0 {
  description: "provenance boundary characterisation"
  compatibility { system_overlay_marker: "org-side" }
}
"""

_PERSONA_SRC = _PROFILE + """\

persona > ProvBound@1.0 {
  cognition {
    description: "provenance boundary characterisation"
  }
  config {
    compatibility { system_overlay_marker: "org-side" }
  }
}
"""


def _tag_compatibility_injected(entity_ir) -> None:
    for value in entity_ir.compatibility.values():
        value.provenance = PROVENANCE_INJECTED


def _build(source: str, kind: str, key: str, mutate=None):
    ast = parse_chord_text(source, filename="ecosd7.chord")
    file_ir = IRBuilder().build_file_ir(ast)
    patched = copy.deepcopy(file_ir)
    if not patched.profiles:
        patched.profiles = canonical_profiles()
    if not patched.postures:
        patched.postures = canonical_postures()
    registry = patched.assemblies if kind == "assembly" else patched.personas
    entity_ir = registry[key]
    if mutate is not None:
        mutate(entity_ir)
    builder = EffectiveIRBuilder(patched)
    effective = (
        builder.build_effective_assembly(entity_ir)
        if kind == "assembly"
        else builder.build_effective_persona(entity_ir)
    )
    return entity_ir, effective


class TestEnvelopeExitProvenanceBoundary(unittest.TestCase):
    def test_assembly_exit_does_not_strip_injected_envelope_values(self) -> None:
        """C-2 gap characterisation: the assembly envelope exit receives the
        provenance tag but performs no strip — the system-side overlay value
        survives to the effective envelope and its mirror."""
        _, effective = _build(_ASSEMBLY_SRC, "assembly", "ProvBound@1.0", _tag_compatibility_injected)

        envelope = effective.governance_envelope
        self.assertIn(
            "system_overlay_marker",
            envelope.compatibility,
            "assembly exit retains injected envelope entries (unified enforcement absent)",
        )
        self.assertTrue(
            is_injected(envelope.compatibility["system_overlay_marker"]),
            "the surviving entry is the INJECTED-tagged system-side overlay value",
        )

    def test_persona_exit_strips_injected_envelope_values(self) -> None:
        """Contrast: the persona exit strips INJECTED (K.5-Q3 enforcement,
        unchanged) — the same overlay value does not survive."""
        _, effective = _build(_PERSONA_SRC, "persona", "ProvBound@1.0", _tag_compatibility_injected)

        self.assertNotIn(
            "system_overlay_marker",
            effective.governance_envelope.compatibility,
            "persona exit strips injected envelope entries (K.5-Q3)",
        )
        self.assertNotIn(
            "system_overlay_marker",
            effective.compatibility_metadata,
            "persona compatibility mirror excludes injected entries",
        )


if __name__ == "__main__":
    unittest.main()