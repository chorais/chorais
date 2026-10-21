"""WU-6 S7(b): ScenaBuilder context derives the L2 artefact through the chain.

The routing context must no longer bypass ast→validated→expanded→canonical:
``ScenaBuilder.build_context`` carries the canonical scena built via the single
authoritative chain (``chord.bootstrap.chord_to_scena.canonical_scena_from_file_ir``).
"""

from __future__ import annotations

import unittest
from pathlib import Path

from chorais.runtime.chord_loader import ChordLoader
from chorais.runtime.chord_validator import ChordValidator
from chorais.runtime.scena_persona_builder import ScenaBuilder
from chorais.scena.canonical import CanonicalScena


_TRANSITIONS_SOURCE = Path(__file__).resolve().parents[1] / "golden" / "transitions" / "input.chord"


class TestScenaBuilderCanonicalConsumption(unittest.TestCase):
    def test_build_context_carries_canonical_scena(self) -> None:
        loader = ChordLoader()
        load_result = loader.load_file(str(_TRANSITIONS_SOURCE))
        ast = loader.parse_chord_ast(load_result)
        validation_result = ChordValidator().validate(ast, filename="transitions.chord")
        self.assertTrue(validation_result.is_valid)
        file_ir = validation_result.file_ir
        self.assertIsNotNone(file_ir)
        assert file_ir is not None
        scena_key = next(iter(file_ir.scenas.keys()))

        context = ScenaBuilder().build_context(file_ir=file_ir, scena_key=scena_key)

        self.assertIsNone(context.canonical_scena_error)
        self.assertIsInstance(context.canonical_scena, CanonicalScena)
        canonical = context.canonical_scena
        self.assertTrue(canonical.stages)
        # The canonical artefact is the same chain product the execution spine
        # consumes (entry stage declared per WU-5 S10).
        self.assertIsNotNone(canonical.entry_stage)
        self.assertEqual(canonical.schema_version, "2.0.0")

    def test_build_context_records_chain_failure_evidence(self) -> None:
        # A mock file IR cannot traverse the chain; the failure must be
        # recorded as explicit evidence rather than swallowed silently.
        from unittest.mock import MagicMock

        builder = ScenaBuilder()
        scena_ir = MagicMock()
        file_ir = MagicMock()
        file_ir.scenas = {"test@1.0": scena_ir}

        context = builder.build_context(file_ir=file_ir, scena_key="test@1.0")

        self.assertIsNone(context.canonical_scena)
        self.assertIsNotNone(context.canonical_scena_error)
        self.assertIn(":", str(context.canonical_scena_error))


if __name__ == "__main__":
    unittest.main()