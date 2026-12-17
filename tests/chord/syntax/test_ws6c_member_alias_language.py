"""WS6-C M1 — authored stage-member alias language conformance.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-CERTIFIED-IMPLEMENTATION-AND-
MILESTONE-EXECUTION-COMMISSION-01 (§8, Milestone M1).

Covers the M1 checklist: existing fixtures parse unchanged; valid aliased
member parses; alias survives AST and IR; duplicate alias rejected; alias/
canonical collision rejected; multiple instances with distinct aliases
accepted; chorus assembly restrictions unchanged; uses-block aliases remain
lookup sugar and are not conflated with member aliases.
"""

from __future__ import annotations

import unittest
from pathlib import Path

from chord.errors import ChordParseError
from chord.ir.builder import IRBuilder
from chord.ir.validator import (
    ChorusIRValidationError,
    IRValidator,
    ScenaIRValidationError,
)
from chord.parser.ast import parse_chord_file, parse_chord_text


FIXTURES = Path(__file__).resolve().parents[2] / "fixtures"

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


def _scena_source(members: str) -> str:
    return _PREAMBLE + f"""

scena > AliasProbe@1.0 {{
  stage Deliberate {{
{members}
    goto End
  }}
  stage End {{}}
  run {{ chorus: MainSuite@1.0 }}
}}
"""


def _build_file_ir(source: str):
    return IRBuilder().build_file_ir(parse_chord_text(source))


def _first_scena_ir(file_ir):
    return next(iter(file_ir.scenas.values()))


def _first_stage_invocations(file_ir):
    scena_ir = _first_scena_ir(file_ir)
    stage_ir = next(iter(scena_ir.stages.values()))
    return stage_ir.invocations


class TestWs6cMemberAliasLanguage(unittest.TestCase):
    # --- M1: existing behaviour unchanged ---------------------------------

    def test_existing_scena_fixtures_parse_and_validate_unchanged(self):
        validator = IRValidator()
        fixture_dir = FIXTURES / "scena"
        for path in sorted(fixture_dir.glob("*.chord")):
            with self.subTest(path=path.name):
                file_ir = IRBuilder().build_file_ir(parse_chord_file(str(path)))
                validator.validate_file(file_ir)
                scena_ir = _first_scena_ir(file_ir)
                for stage_ir in scena_ir.stages.values():
                    for inv in stage_ir.invocations:
                        self.assertIsNone(inv.alias)

    def test_unaliased_member_row_has_no_alias(self):
        file_ir = _build_file_ir(
            _scena_source('    persona Reviewer(question: "q")')
        )
        invocations = _first_stage_invocations(file_ir)
        self.assertEqual([(i.target, i.alias) for i in invocations], [("Reviewer", None)])

    # --- M1: valid alias parses and survives AST + IR ---------------------

    def test_valid_aliased_member_parses_and_survives_ast_and_ir(self):
        source = _scena_source('    persona Reviewer(question: "q") as Rev')
        ast = parse_chord_text(source)
        scena_ast = next(d for d in ast["declarations"] if d.get("type") == "scena")
        stages_body = next(item for item in scena_ast["body"] if "stages" in item)
        stage_asts = stages_body["stages"]
        invocation_asts = stage_asts[0]["invocations"]
        aliased = [i for i in invocation_asts if isinstance(i, dict) and i.get("alias")]
        self.assertEqual(len(aliased), 1)
        self.assertEqual(aliased[0]["target"], "Reviewer")
        self.assertEqual(aliased[0]["alias"], "Rev")

    def test_unaliased_ast_dict_omits_alias_key(self):
        ast = parse_chord_text(_scena_source('    persona Reviewer(question: "q")'))
        scena_ast = next(d for d in ast["declarations"] if d.get("type") == "scena")
        stages_body = next(item for item in scena_ast["body"] if "stages" in item)
        invocation_asts = stages_body["stages"][0]["invocations"]
        self.assertEqual(len(invocation_asts), 1)
        self.assertNotIn("alias", invocation_asts[0])

    def test_alias_suffix_follows_invocation_arguments(self):
        file_ir = _build_file_ir(_scena_source('    persona Reviewer(question: "q") as Rev'))
        invocations = _first_stage_invocations(file_ir)
        self.assertEqual(invocations[0].alias, "Rev")
        self.assertEqual(invocations[0].arguments.get("question").value, "q")

    # --- M1: uniqueness and collision (fail closed) ------------------------

    def test_duplicate_stage_alias_rejected(self):
        file_ir = _build_file_ir(
            _scena_source(
                '    persona Reviewer(question: "q") as Rev\n'
                '    persona Skeptic(question: "q") as Rev'
            )
        )
        with self.assertRaises(ScenaIRValidationError) as ctx:
            IRValidator().validate_file(file_ir)
        codes = [issue.code for issue in ctx.exception.issues]
        self.assertIn("scena.stage.duplicate_alias", codes)

    def test_alias_canonical_collision_rejected(self):
        file_ir = _build_file_ir(
            _scena_source(
                '    persona Reviewer(question: "q") as Skeptic\n'
                '    persona Skeptic(question: "q")'
            )
        )
        with self.assertRaises(ScenaIRValidationError) as ctx:
            IRValidator().validate_file(file_ir)
        codes = [issue.code for issue in ctx.exception.issues]
        self.assertIn("scena.stage.alias_canonical_collision", codes)

    def test_self_alias_permitted(self):
        """Documented design decision: aliasing a member to its own canonical
        name is unambiguous and permitted."""
        file_ir = _build_file_ir(
            _scena_source(
                '    persona Reviewer(question: "q") as Reviewer\n'
                '    persona Skeptic(question: "q")'
            )
        )
        IRValidator().validate_file(file_ir)
        invocations = _first_stage_invocations(file_ir)
        self.assertEqual(invocations[0].alias, "Reviewer")

    def test_distinct_aliases_on_same_canonical_persona_accepted(self):
        file_ir = _build_file_ir(
            _scena_source(
                '    persona Reviewer(question: "q") as RevOne\n'
                '    persona Reviewer(question: "q") as RevTwo'
            )
        )
        IRValidator().validate_file(file_ir)
        invocations = _first_stage_invocations(file_ir)
        self.assertEqual(
            [(i.target, i.alias) for i in invocations],
            [("Reviewer", "RevOne"), ("Reviewer", "RevTwo")],
        )

    def test_cross_stage_alias_reuse_accepted(self):
        source = _PREAMBLE + """

scena > AliasReuseProbe@1.0 {
  stage A {
    persona Reviewer(question: "q") as Rev
    goto B
  }
  stage B {
    persona Skeptic(question: "q") as Rev
    goto End
  }
  stage End {}
  run { chorus: MainSuite@1.0 }
}
"""
        IRValidator().validate_file(_build_file_ir(source))

    # --- M1: uses-block sugar is not conflated with member aliases ---------

    def test_uses_block_alias_remains_lookup_sugar(self):
        """Uses-block aliases are resolution sugar on dependency rows; they must
        not create member aliases on stage invocation rows."""
        source = _PREAMBLE + """

assembly AliasedUses@1.0 {
  uses {
    persona Reviewer@1.0 as reviewer
  }
}

chorus > UsesSuite@1.0 {
  assemblies {
    main Main@1.0
    aliased AliasedUses@1.0
  }
}

scena > UsesProbe@1.0 {
  stage Deliberate {
    persona Skeptic(question: "q")
    goto End
  }
  stage End {}
  run { chorus: UsesSuite@1.0 }
}
"""
        file_ir = _build_file_ir(source)
        IRValidator().validate_file(file_ir)
        invocations = _first_stage_invocations(file_ir)
        self.assertTrue(all(inv.alias is None for inv in invocations))
        assembly_ir = file_ir.assemblies["AliasedUses@1.0"]
        self.assertEqual(assembly_ir.uses[0].alias, "reviewer")

    # --- M1: chorus assembly restrictions unchanged -------------------------

    def test_chorus_duplicate_assembly_reference_still_rejected(self):
        invalid = FIXTURES / "chorus" / "invalid" / "routing_cycle.chord"
        with self.assertRaises(ChorusIRValidationError):
            IRValidator().validate_file(
                IRBuilder().build_file_ir(parse_chord_file(str(invalid)))
            )

    def test_alias_on_tool_row_is_carried_inert(self):
        """M1 authorises the grammar suffix for scenaInvocationStmt generally;
        tool rows carry the alias inertly. Member semantics attach in M2/M3."""
        source = _PREAMBLE + """

scena > ToolAliasProbe@1.0 {
  stage A {
    tool file_read(path: "input.txt", provider_id: "intrinsic.local") as Read
    goto End
  }
  stage End {}
  run { chorus: MainSuite@1.0 }
}
"""
        file_ir = _build_file_ir(source)
        invocations = _first_stage_invocations(file_ir)
        self.assertEqual(invocations[0].alias, "Read")


if __name__ == "__main__":
    unittest.main()
