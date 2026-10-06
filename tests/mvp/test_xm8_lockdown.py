from __future__ import annotations

import hashlib
import io
import json
import shlex
import re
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
from tests.mvp.test_xm7_documentation_examples import (
    CHORD_DOCS_WITH_EXAMPLES,
    CLI_DOC,
    _extract_fenced_blocks,
    _make_runnable_chord_source,
)
from tests.mvp.test_xm7_full_system_validation import (
    GOLDEN_ROOT,
    _load_text,
    _project_artifacts,
    _run_unified_pipeline,
)

ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = ROOT / "tests" / "fixtures" / "mvp" / "lockdown_manifest.json"


def _load_manifest() -> dict[str, object]:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class TestXM8Lockdown(unittest.TestCase):
    def test_manifest_matches_frozen_hashes_and_versions(self) -> None:
        manifest = _load_manifest()

        self.assertEqual(manifest["version"], "X.M.8")
        self.assertEqual(manifest["status"], "locked")
        self.assertEqual(
            manifest["locked_surfaces"],
            {
                "grammar_version": "HITL-3-BATCH-M",
                "ebnf_version": "HITL-3-BATCH-M",
                "ir_version": "HITL-3-BATCH-M",
                "scena_version": "X.M.3",
                "governance_metadata_version": "X.M.3",
                "runtime_surface_version": "X.M.4",
                "documentation_version": "X.M.8",
                "test_corpus_version": "X.M.8",
            },
        )

        files = manifest["files"]
        self.assertIsInstance(files, dict)
        self.assertTrue(files, "expected a non-empty lockdown manifest")

        for rel_path, expected_hash in files.items():
            with self.subTest(path=rel_path):
                path = ROOT / rel_path
                self.assertTrue(path.is_file(), f"missing locked file: {rel_path}")
                self.assertEqual(_sha256(path), expected_hash)

    def test_documentation_examples_remain_runnable_and_deterministic(self) -> None:
        for doc_path in CHORD_DOCS_WITH_EXAMPLES:
            blocks = _extract_fenced_blocks(doc_path, "chord")
            self.assertTrue(blocks, f"expected chord code blocks in {doc_path}")

            for index, block in enumerate(blocks):
                with self.subTest(doc=str(doc_path), block=index + 1):
                    runnable = _make_runnable_chord_source(block)
                    first_ast = parse_chord_text(runnable, filename=f"{doc_path.name}#block-{index + 1}")
                    second_ast = parse_chord_text(runnable, filename=f"{doc_path.name}#block-{index + 1}")

                    first_file_ir = IRBuilder().build_file_ir(first_ast)
                    second_file_ir = IRBuilder().build_file_ir(second_ast)

                    self.assertEqual(digest(first_file_ir), digest(second_file_ir))

                    if re.search(r"^\s*scena\s*>", block, flags=re.MULTILINE):
                        first = run_chord_source(runnable, filename=f"{doc_path.name}#block-{index + 1}")
                        second = run_chord_source(runnable, filename=f"{doc_path.name}#block-{index + 1}")
                        self.assertEqual(
                            digest(to_canonical_dict(first)),
                            digest(to_canonical_dict(second)),
                        )

        blocks = _extract_fenced_blocks(CLI_DOC, "bash")
        commands = []
        for block in blocks:
            for line in block.splitlines():
                stripped = line.strip()
                if stripped.startswith("chord run "):
                    commands.append(stripped)

        self.assertTrue(commands, "expected chord run commands in chord-cli.md")

        source = _load_text(GOLDEN_ROOT / "simple" / "input.chord")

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

    def test_pipeline_artifacts_remain_deterministic(self) -> None:
        source_path = GOLDEN_ROOT / "simple" / "input.chord"
        source = _load_text(source_path)

        first_pipeline = _run_unified_pipeline(source, filename=str(source_path))
        second_pipeline = _run_unified_pipeline(source, filename=str(source_path))
        self.assertEqual(digest(first_pipeline), digest(second_pipeline))

        first_artifacts = _project_artifacts()
        second_artifacts = _project_artifacts()
        self.assertEqual(digest(first_artifacts), digest(second_artifacts))
