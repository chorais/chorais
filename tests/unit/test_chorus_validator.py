from __future__ import annotations

import unittest
from pathlib import Path

from chord.ir.builder import IRBuilder
from chord.ir.validator import (
    ChorusAssemblyReferenceError,
    ChorusRoutingError,
    IRValidator,
)
from chord.parser.ast import parse_chord_file


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "chorus"


def _load_file_ir(path: Path):
    return IRBuilder().build_file_ir(parse_chord_file(str(path)))


class TestChorusValidatorFromFixtures(unittest.TestCase):
    def test_minimal_fixture_validates(self):
        IRValidator().validate_file(_load_file_ir(FIXTURES / "minimal.chord"))

    def test_full_fixture_validates(self):
        IRValidator().validate_file(_load_file_ir(FIXTURES / "full.chord"))

    def test_invalid_routing_unknown_alias_fixture_rejected(self):
        with self.assertRaises(ChorusRoutingError):
            IRValidator().validate_file(_load_file_ir(FIXTURES / "invalid" / "routing_unknown_alias.chord"))

    def test_invalid_routing_cycle_fixture_rejected(self):
        with self.assertRaises(ChorusRoutingError):
            IRValidator().validate_file(_load_file_ir(FIXTURES / "invalid" / "routing_cycle.chord"))

    def test_invalid_assembly_reference_fixture_rejected(self):
        with self.assertRaises(ChorusAssemblyReferenceError):
            IRValidator().validate_file(_load_file_ir(FIXTURES / "invalid" / "assembly_reference.chord"))


if __name__ == "__main__":
    unittest.main()