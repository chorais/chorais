from __future__ import annotations

import io
import re
import shlex
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from chord.bootstrap.run_chord import run_chord_source
from chord.cli import main as chord_cli_main
from chord.ir.builder import IRBuilder
from chord.parser.ast import parse_chord_text
from chorais.runtime.runtime_classes import to_canonical_dict
from tests.fastlane._fastlane_helpers import digest

ROOT = Path(__file__).resolve().parents[2]
DOC_ROOT = ROOT / "fugue_docs" / "specs"

CHORD_DOCS_WITH_EXAMPLES = (
    DOC_ROOT / "chord" / "chord-language-spec.md",
    DOC_ROOT / "chord" / "chord-governance-blocks.md",
    DOC_ROOT / "chord" / "chord-profiles-and-postures.md",
)
CLI_DOC = DOC_ROOT / "chord" / "chord-cli.md"

_DEFAULT_PROFILE = """\
profile chorais@1.0 {
  posture: \"chorais@1.0.0\"
  compatibility: { postures [\"chorais@1.0.0\"] }
}
"""

_DEFAULT_ASSEMBLY = "assembly Main@1.0 {}\n"

_DEFAULT_CHORUS = """\
chorus > Suite@1.0 {
  assemblies {
    main Main@1.0
  }
}
"""


def _extract_fenced_blocks(path: Path, language: str) -> list[str]:
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(rf"```{re.escape(language)}\n(.*?)\n```", re.DOTALL)
    return [block.strip() for block in pattern.findall(text)]


def _extract_first_chorus_name(source: str) -> str:
    match = re.search(r"chorus\s*>\s*([A-Za-z_][A-Za-z0-9_]*)@", source)
    if match:
        return match.group(1)
    return "Suite"


def _make_runnable_chord_source(snippet: str) -> str:
    parts: list[str] = []

    if not re.search(r"^\s*profile\s+\S+@", snippet, flags=re.MULTILINE):
        parts.append(_DEFAULT_PROFILE.strip())

    if not re.search(r"^\s*assembly\s+[A-Za-z_][A-Za-z0-9_]*@", snippet, flags=re.MULTILINE):
        parts.append(_DEFAULT_ASSEMBLY.strip())

    if not re.search(r"^\s*chorus\s*>", snippet, flags=re.MULTILINE):
        parts.append(_DEFAULT_CHORUS.strip())

    parts.append(snippet.strip())

    if not re.search(r"^\s*scena\s*>", snippet, flags=re.MULTILINE):
        chorus_name = _extract_first_chorus_name("\n\n".join(parts))
        parts.append(
            f"""scena > ExampleHarness@1.0.0 {{
  stage Start {{
    tool bootstrap(mode: \"safe\")
  }}

  run {{
    chorus: {chorus_name}@1.0
  }}
}}"""
        )

    return "\n\n".join(parts) + "\n"


class TestXM7DocumentationChordExamples(unittest.TestCase):
    def test_all_chord_spec_examples_are_runnable_and_deterministic(self) -> None:
        for doc_path in CHORD_DOCS_WITH_EXAMPLES:
            blocks = _extract_fenced_blocks(doc_path, "chord")
            self.assertTrue(blocks, f"expected chord code blocks in {doc_path}")

            for index, block in enumerate(blocks):
                with self.subTest(doc=str(doc_path), block=index + 1):
                    runnable = _make_runnable_chord_source(block)
                    first_ast = parse_chord_text(runnable, filename=f"{doc_path.name}#block-{index+1}")
                    second_ast = parse_chord_text(runnable, filename=f"{doc_path.name}#block-{index+1}")

                    first_file_ir = IRBuilder().build_file_ir(first_ast)
                    second_file_ir = IRBuilder().build_file_ir(second_ast)

                    self.assertEqual(digest(first_file_ir), digest(second_file_ir))

                    if re.search(r"^\s*scena\s*>", block, flags=re.MULTILINE):
                        first_runtime = run_chord_source(runnable, filename=f"{doc_path.name}#block-{index+1}")
                        second_runtime = run_chord_source(runnable, filename=f"{doc_path.name}#block-{index+1}")
                        self.assertEqual(
                            digest(to_canonical_dict(first_runtime)),
                            digest(to_canonical_dict(second_runtime)),
                        )


class TestXM7DocumentationCliExamples(unittest.TestCase):
    def test_cli_doc_bash_examples_execute(self) -> None:
        blocks = _extract_fenced_blocks(CLI_DOC, "bash")
        commands = []
        for block in blocks:
            for line in block.splitlines():
                stripped = line.strip()
                if stripped.startswith("chord run "):
                    commands.append(stripped)

        self.assertTrue(commands, "expected chord run commands in chord-cli.md")

        source = (ROOT / "tests" / "golden" / "simple" / "input.chord").read_text(encoding="utf-8")

        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "doc-example.chord"
            source_path.write_text(source, encoding="utf-8")

            for command in commands:
                tokens = shlex.split(command)
                argv = ["run", str(source_path), *tokens[3:]]

                first_out = io.StringIO()
                first_err = io.StringIO()
                with redirect_stdout(first_out), redirect_stderr(first_err):
                    first_code = chord_cli_main(argv)

                second_out = io.StringIO()
                second_err = io.StringIO()
                with redirect_stdout(second_out), redirect_stderr(second_err):
                    second_code = chord_cli_main(argv)

                self.assertEqual(first_code, 0)
                self.assertEqual(second_code, 0)
                self.assertEqual(first_err.getvalue(), "")
                self.assertEqual(second_err.getvalue(), "")
                self.assertEqual(digest(first_out.getvalue()), digest(second_out.getvalue()))


if __name__ == "__main__":
    unittest.main()
