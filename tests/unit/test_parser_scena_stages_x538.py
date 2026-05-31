from __future__ import annotations

import unittest

from chord.ir.builder import IRBuilder
from chord.parser.ast import parse_chord_text


def _first_scena(ast: dict) -> dict:
    return next(decl for decl in ast["declarations"] if decl.get("type") == "scena")


class TestParserScenaStagesX538(unittest.TestCase):
    def test_parse_single_stage_with_tool_and_goto(self) -> None:
        text = """
assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > StageHost@1.0 {
  stage A {
    tool echo("hello")
    goto B
  }

  stage B {
  }

  run {
    chorus: MainSuite@1.0
  }
}
"""
        ast = parse_chord_text(text)
        scena = _first_scena(ast)

        sections = scena["body"]
        stages = next(section["stages"] for section in sections if "stages" in section)
        self.assertEqual([stage["name"] for stage in stages], ["A", "B"])

        stage_a = stages[0]
        self.assertEqual(stage_a["invocations"][0]["kind"], "tool")
        self.assertEqual(stage_a["invocations"][0]["target"], "echo")
        self.assertEqual(stage_a["invocations"][0]["arguments"], {"arg0": "hello"})
        self.assertEqual(stage_a["transitions"][0]["kind"], "goto")
        self.assertEqual(stage_a["transitions"][0]["target_stage"], "B")

    def test_parse_memory_invocation_when_and_on_error(self) -> None:
        text = """
assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > StageHost@1.0 {
  stage Work @policy(strict) {
    memory write(scope: "journal", value: 123)
    when is_done -> Complete
    on_error Failed
  }

  stage Complete {}
  stage Failed {}

  run {
    chorus: MainSuite@1.0
  }
}
"""
        ast = parse_chord_text(text)
        scena = _first_scena(ast)
        stages = next(section["stages"] for section in scena["body"] if "stages" in section)

        work = stages[0]
        self.assertEqual(work["governance"], {"policy": "policy", "profile": "strict"})
        self.assertEqual(work["invocations"][0]["kind"], "memory")
        self.assertEqual(work["invocations"][0]["target"], "write")
        self.assertEqual(work["invocations"][0]["arguments"], {"scope": "journal", "value": 123})

        transitions = work["transitions"]
        self.assertEqual([t["kind"] for t in transitions], ["when", "on_error"])
        self.assertEqual(transitions[0]["predicate"], "is_done")
        self.assertEqual(transitions[0]["target_stage"], "Complete")
        self.assertEqual(transitions[1]["target_stage"], "Failed")

    def test_stage_source_order_preserved(self) -> None:
        text = """
assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > StageHost@1.0 {
  stage Z {}
  stage A {}
  stage M {}

  run {
    chorus: MainSuite@1.0
  }
}
"""
        ast = parse_chord_text(text)
        scena = _first_scena(ast)
        stages = next(section["stages"] for section in scena["body"] if "stages" in section)

        self.assertEqual([stage["name"] for stage in stages], ["Z", "A", "M"])
        self.assertEqual([stage["source_order"] for stage in stages], [0, 1, 2])

    def test_backward_compat_host_style_scena_still_parses(self) -> None:
        text = """
assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > HostOnly@1.0 {
  ingress {
    api {
      entrypoint: 443
      exposure: "public"
    }
  }
  run {
    chorus: MainSuite@1.0
  }
}
"""
        ast = parse_chord_text(text)
        scena = _first_scena(ast)
        section_names = [next(iter(section)) for section in scena["body"]]

        self.assertEqual(section_names, ["ingress", "run"])

    def test_ir_builder_consumes_stage_ast_shape(self) -> None:
        text = """
assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > StageHost@1.0 {
  stage Start {
    tool bootstrap(mode: "safe")
    goto End
  }

  stage End {}

  run {
    chorus: MainSuite@1.0
  }
}
"""
        ast = parse_chord_text(text)
        file_ir = IRBuilder().build_file_ir(ast)
        scena_ir = next(iter(file_ir.scenas.values()))

        self.assertEqual(scena_ir.entry_stage, "start__0")
        self.assertEqual(list(scena_ir.stages.keys()), ["start__0", "end__1"])
        start_stage = scena_ir.stages["start__0"]
        self.assertEqual(start_stage.invocations[0].kind, "tool")
        self.assertEqual(start_stage.transitions[0].target_stage, "end__1")


if __name__ == "__main__":
    unittest.main()
