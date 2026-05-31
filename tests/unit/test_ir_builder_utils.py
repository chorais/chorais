import unittest

from chord.ir.builder import IRBuilder
from chord.ir.types import NameVersionRef, NumberIR, StringIR


class FakeCtx:
    def __init__(self, text: str):
        self._text = text

    def getText(self) -> str:
        return self._text


class TestIRBuilderUtilities(unittest.TestCase):
    def setUp(self):
        self.builder = IRBuilder()

    def test_get_identifier_from_str(self):
        self.assertEqual(self.builder.get_identifier("nodeA"), "nodeA")

    def test_get_identifier_from_dict(self):
        self.assertEqual(self.builder.get_identifier({"id": "nodeB"}), "nodeB")

    def test_get_identifier_from_ctx_object(self):
        self.assertEqual(self.builder.get_identifier(FakeCtx("nodeC")), "nodeC")

    def test_get_name_version_from_dict(self):
        nv = self.builder.get_name_version({"name": "Writer", "version": "1.2"})
        self.assertIsInstance(nv, NameVersionRef)
        self.assertEqual(nv.name, "Writer")
        self.assertEqual(nv.version, "1.2")

    def test_get_name_version_from_string(self):
        nv = self.builder.get_name_version("Debate@2.0")
        self.assertEqual(nv.name, "Debate")
        self.assertEqual(nv.version, "2.0")

    def test_get_optional_block(self):
        self.assertEqual(self.builder.get_optional_block({"body": [1, 2]}), [1, 2])
        self.assertEqual(self.builder.get_optional_block({"map": {"a": 1}}), {"a": 1})
        self.assertIsNone(self.builder.get_optional_block(None))

    def test_map_fields_with_dict(self):
        mapped = self.builder.map_fields({"x": 1, "y": "z"})
        self.assertIsInstance(mapped["x"], NumberIR)
        self.assertIsInstance(mapped["y"], StringIR)

    def test_map_fields_with_list_of_dicts(self):
        mapped = self.builder.map_fields([{"a": 1}, {"b": "c"}])
        self.assertIn("a", mapped)
        self.assertIn("b", mapped)
        self.assertIsInstance(mapped["a"], NumberIR)
        self.assertIsInstance(mapped["b"], StringIR)

    def test_list_values(self):
        values = self.builder.list_values([1, "two"])
        self.assertEqual(len(values), 2)
        self.assertIsInstance(values[0], NumberIR)
        self.assertIsInstance(values[1], StringIR)


if __name__ == "__main__":
    unittest.main()
