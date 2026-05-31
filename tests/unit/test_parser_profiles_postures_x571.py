from __future__ import annotations

import unittest

from antlr4 import CommonTokenStream, InputStream

from chord.parser.ast import parse_chord_text
from chord.parser.generated.ChordLexer import ChordLexer
from chord.parser.generated.ChordParser import ChordParser


class TestX571ProfileAndPostureParser(unittest.TestCase):
    def _syntax_error_count(self, text: str) -> int:
        lexer = ChordLexer(InputStream(text))
        parser = ChordParser(CommonTokenStream(lexer))
        parser.chordFile()
        return parser.getNumberOfSyntaxErrors()

    def test_profile_and_posture_top_level_declarations_parse(self) -> None:
        text = """
profile baseline@1.0 {
    posture: "chorais@1.0.0"
    identity: { kind "agent" }
    governance: { risk_class "low" }
    behavioral: { risk_score 0 }
    lifecycle: { expiry { required false } }
    forensics: { trace_retention { minimum_level "none" } }
    ethics: { ethical_posture "minimal" }
    compatibility: { postures ["chorais@1.0.0"] }
    metadata: { owner "platform" }
}

posture raise-aligned@1.0 {
    requires: { identity ["kind", "owner"] }
    forbids: { identity ["anonymous"] }
    defaults: { governance { risk_class "medium" } }
    compatibility: { postures ["raise-aligned@1.0"] }
    metadata: { source "stdlib" }
}
"""
        ast = parse_chord_text(text)
        self.assertEqual(len(ast["declarations"]), 2)

        profile_decl = ast["declarations"][0]
        self.assertEqual(profile_decl["type"], "profile_decl")
        self.assertEqual(profile_decl["name"], {"name": "baseline", "version": "1.0"})

        posture_decl = ast["declarations"][1]
        self.assertEqual(posture_decl["type"], "posture_decl")
        self.assertEqual(posture_decl["name"], {"name": "raise-aligned", "version": "1.0"})

    def test_use_profile_in_persona_cluster_assembly_parses(self) -> None:
        text = """
persona > config Analyst@1.0 {
    use profile "baseline@1.0"
    identity: { kind "agent" }
    governance: { risk_class "low" }
    compatibility: { postures ["chorais@1.0.0"] }
}

cluster > config Team@1.0 {
    use profile "baseline@1.0"
    identity: { kind "system" }
    governance: { risk_class "medium" }
    compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {
    use profile "baseline@1.0"
    identity: { kind "agent" }
    governance: { risk_class "medium" }
    compatibility: { postures ["chorais@1.0.0"] }
}
"""
        ast = parse_chord_text(text)
        self.assertEqual(len(ast["declarations"]), 3)

        persona = ast["declarations"][0]
        self.assertEqual(persona["type"], "persona_config")
        self.assertIn({"use_profile": "baseline@1.0"}, persona["body"])

        cluster = ast["declarations"][1]
        self.assertEqual(cluster["type"], "cluster_config")
        self.assertIn({"use_profile": "baseline@1.0"}, cluster["body"])

        assembly = ast["declarations"][2]
        self.assertEqual(assembly["type"], "assembly")
        self.assertIn({"use_profile": "baseline@1.0"}, assembly["body"])

    def test_use_profile_and_governance_compatibility_in_chorus_and_scena(self) -> None:
        text = """
chorus > Suite@1.0 {
    assemblies: { main Main@1.0 }
    use profile "baseline@1.0"
    governance: { posture "chorais@1.0.0" }
    compatibility: { postures ["chorais@1.0.0"] }
}

scena > Host@1.0 {
    run { chorus: Suite@1.0 }
    governance: { posture "chorais@1.0.0" }
    compatibility: { postures ["chorais@1.0.0"] }
}
"""
        ast = parse_chord_text(text)
        self.assertEqual(len(ast["declarations"]), 2)

        chorus = ast["declarations"][0]
        section_names = [next(iter(section)) for section in chorus["body"]]
        self.assertIn("use_profile", section_names)
        self.assertIn("governance", section_names)
        self.assertIn("compatibility", section_names)

        scena = ast["declarations"][1]
        scena_section_names = [next(iter(section)) for section in scena["body"]]
        self.assertIn("governance", scena_section_names)
        self.assertIn("compatibility", scena_section_names)

    def test_malformed_profile_declaration_reports_syntax_error(self) -> None:
        text = """
profile {
    posture: "chorais@1.0.0"
}
"""
        self.assertGreater(self._syntax_error_count(text), 0)

    def test_malformed_posture_declaration_reports_syntax_error(self) -> None:
        text = """
posture raise-aligned@ {
    defaults: { governance { risk_class "medium" } }
}
"""
        self.assertGreater(self._syntax_error_count(text), 0)

    def test_use_profile_in_unsupported_location_reports_syntax_error(self) -> None:
        text = """
persona > cognition Researcher@1.0 {
    use profile "baseline@1.0"
    description: "not allowed here"
}
"""
        self.assertGreater(self._syntax_error_count(text), 0)

    def test_invalid_top_level_keyword_usage_reports_syntax_error(self) -> None:
        text = """
posture > invalid@1.0 {
    defaults: { governance { risk_class "medium" } }
}
"""
        self.assertGreater(self._syntax_error_count(text), 0)


if __name__ == "__main__":
    unittest.main()
