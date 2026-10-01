"""HITL-3 Batch M — M.2.1 R-D.1 chorus validation-path contract.

Pins that the validation-only chorus semantics path
(``EffectiveIRBuilder._validate_chorus_semantics``, executed through
``build_scena_effective_ir`` on the ``chord_to_scena`` bootstrap path)
preserves every exception-producing check that the formerly-discarded
``build_chorus_effective_ir`` call carried (Q-M2.1-1 Option C as refined by
Q-M2.1-2 Option A — R-D.1 Amendment 2):

- chorus assembly-reference validation   → ``EffectiveIRBuilderError``
  (exact canonical message)
- chorus governance-envelope validation  → ``GovernanceValidationError``
- member persona governance propagation  → ``GovernanceValidationError``
  (raised through the member build inside the validation path)
- graph-structure validation (Q-M2.1-2)  → ``UnknownGraphNodeError``
  (GraphNormalizer family; the per-assembly ``AssemblyEffectiveIR``
  construction is the validation carrier — no alternate production backstop
  exists for chorus-member assembly graphs)

and pins the retirement side of R-D.1:

- a governed chorus no longer creates ``governor:<chorus>`` bridge metadata
  (``Validation behaviour preserved / Effective object generation removed``).

The bootstrap end-to-end pin (``chord_to_scena``) proves the failure still
surfaces on the real compile path, wrapped as ``ChordIRError`` with the
original builder error as its cause.
"""

from __future__ import annotations

import unittest

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.errors import ChordIRError
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import (
    EffectiveIRBuilder,
    EffectiveIRBuilderError,
    GovernanceValidationError,
)
from chord.ir.normalizer import UnknownGraphNodeError
from chord.ir.types import ScenaEffectiveIR
from chord.parser.ast import parse_chord_text

_PROFILE_HEADER = """profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
"""

_SCENA_TAIL = """scena > Scene@1.0 {
  run {
    chorus: MainSuite@1.0
  }
  stage WorkerA > parallel {}
  entry_stage: WorkerA
}
"""


class _RegistryStub:
    """Minimal bootstrap-shaped registry (mirrors chord_to_scena wiring)."""

    def __init__(self, choruses: dict[str, object]) -> None:
        self.choruses = choruses

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, object]:
        return {}


def _file_ir(source: str):
    return IRBuilder().build_file_ir(parse_chord_text(source, filename="contract.chord"))


def _build_scena(source: str):
    file_ir = _file_ir(source)
    scena_ir = next(iter(file_ir.scenas.values()))
    builder = EffectiveIRBuilder(file_ir)
    effective = builder.build_scena_effective_ir(scena_ir, _RegistryStub(dict(file_ir.choruses)))
    return builder, effective


class TestChorusValidationPathContract(unittest.TestCase):
    """R-D.1: validation behaviour preserved, Effective object generation removed."""

    def test_valid_chorus_file_still_builds_scena_effective_ir(self) -> None:
        source = (
            _PROFILE_HEADER
            + """
assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

"""
            + _SCENA_TAIL
        )

        builder, effective = _build_scena(source)

        self.assertIsInstance(effective, ScenaEffectiveIR)

    def test_missing_chorus_assembly_reference_still_fails(self) -> None:
        source = (
            _PROFILE_HEADER
            + """
assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
    other Missing@9.9
  }
}

"""
            + _SCENA_TAIL
        )

        with self.assertRaises(EffectiveIRBuilderError) as ctx:
            _build_scena(source)

        expected = (
            "Chorus 'MainSuite@1.0' references assembly 'Missing@9.9' "
            "(alias 'other') which is not present in the file's assembly declarations."
        )
        self.assertEqual(str(ctx.exception), expected)

    def test_chorus_governance_envelope_failure_still_fails(self) -> None:
        source = (
            _PROFILE_HEADER
            + """
assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  use profile "missing@1.0"
  assemblies {
    main Main@1.0
  }
}

"""
            + _SCENA_TAIL
        )

        with self.assertRaises(GovernanceValidationError) as ctx:
            _build_scena(source)

        diagnostics = ctx.exception.diagnostics_as_dicts()
        self.assertEqual(diagnostics[0]["code"], "governance.profile.unknown_reference")
        self.assertEqual(diagnostics[0]["details"]["profile_ref"], "missing@1.0")

    def test_member_persona_governance_propagation_still_fails(self) -> None:
        source = (
            _PROFILE_HEADER
            + """
persona > cognition Analyst@1.0 {
  profile: "missing@1.0"
  description: "analyst"
}

assembly Main@1.0 {
  uses {
    persona Analyst@1.0 as worker
  }
  graph {
    node n1 using worker {
      args {
        prompt: "hello"
      }
    }
  }
}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

"""
            + _SCENA_TAIL
        )

        with self.assertRaises(GovernanceValidationError) as ctx:
            _build_scena(source)

        diagnostics = ctx.exception.diagnostics_as_dicts()
        self.assertEqual(diagnostics[0]["code"], "governance.profile.unknown_reference")
        self.assertEqual(diagnostics[0]["details"]["profile_ref"], "missing@1.0")

    def test_member_assembly_graph_structure_still_fails(self) -> None:
        """Q-M2.1-2 Option A: GraphNormalizer family survives the extraction."""
        source = (
            _PROFILE_HEADER
            + """
assembly Main@1.0 {
  graph {
    ghost -> nowhere
  }
}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

"""
            + _SCENA_TAIL
        )

        with self.assertRaises(UnknownGraphNodeError) as ctx:
            _build_scena(source)

        self.assertEqual(str(ctx.exception), "Unknown edge source node 'ghost'")

    def test_governed_chorus_no_longer_creates_governor_bridge(self) -> None:
        """R-D.1 retirement pin: no governor:<chorus> bridge metadata is created."""
        source = (
            _PROFILE_HEADER
            + """
assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  use profile "chorais@1.0"
  assemblies {
    main Main@1.0
  }
}

"""
            + _SCENA_TAIL
        )

        builder, effective = _build_scena(source)

        self.assertIsInstance(effective, ScenaEffectiveIR)
        self.assertNotIn("governor:MainSuite@1.0", builder.governance_metadata)

    def test_bootstrap_chord_to_scena_surfaces_builder_failure(self) -> None:
        """End-to-end: the validation failure still fails the real compile path."""
        source = (
            _PROFILE_HEADER
            + """
assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
    other Missing@9.9
  }
}

"""
            + _SCENA_TAIL
        )

        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(source, filename="contract.chord")

        self.assertIsInstance(ctx.exception.__cause__, EffectiveIRBuilderError)
        self.assertIn(
            "references assembly 'Missing@9.9' (alias 'other')",
            str(ctx.exception),
        )


if __name__ == "__main__":
    unittest.main()