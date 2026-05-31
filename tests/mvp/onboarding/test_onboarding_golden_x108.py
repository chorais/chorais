from __future__ import annotations

import hashlib
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from chord.bootstrap.run_chord import run_chord_source
from ensemble.cli.main import main as cli_main
from chord.cli_helpers.pipeline import build_pipeline_artifacts
from chorais.runtime.runtime_classes import to_canonical_dict
from ensemble.docs.site_builder import build_site


def _digest(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


class TestOnboardingGoldenX108(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parents[3]
        self.examples_root = self.root / "ensemble" / "onboarding" / "examples"

    def test_onboard_command_runs_and_is_deterministic(self) -> None:
        out1 = io.StringIO()
        err1 = io.StringIO()
        with redirect_stdout(out1), redirect_stderr(err1):
            code1 = cli_main(["onboard", "--example", "example1_basic", "--show-commands"])

        out2 = io.StringIO()
        err2 = io.StringIO()
        with redirect_stdout(out2), redirect_stderr(err2):
            code2 = cli_main(["onboard", "--example", "example1_basic", "--show-commands"])

        self.assertEqual(code1, 0)
        self.assertEqual(code2, 0)
        self.assertEqual(err1.getvalue(), "")
        self.assertEqual(err2.getvalue(), "")
        self.assertEqual(_digest(out1.getvalue()), _digest(out2.getvalue()))

        text = out1.getvalue()
        self.assertIn("chord is the declarative source language", text.lower())
        self.assertIn("deterministic canonicalisation", text.lower())
        self.assertIn("example1_basic", text)

    def test_curated_onboarding_examples_match_expected_canonical_digests(self) -> None:
        example_dirs = sorted(
            [item for item in self.examples_root.iterdir() if item.is_dir()],
            key=lambda item: item.name,
        )
        self.assertEqual([item.name for item in example_dirs], [
            "example1_basic",
            "example2_provider_persona",
            "example3_scena_library",
        ])

        for directory in example_dirs:
            with self.subTest(example=directory.name):
                source_path = directory / "input.chord"
                expected_path = directory / "expected_canonical.json"
                walkthrough_path = directory / "walkthrough.md"

                self.assertTrue(source_path.exists())
                self.assertTrue(expected_path.exists())
                self.assertTrue(walkthrough_path.exists())

                source = source_path.read_text(encoding="utf-8")
                expected = json.loads(expected_path.read_text(encoding="utf-8"))

                first = build_pipeline_artifacts(source, filename=str(source_path))
                second = build_pipeline_artifacts(source, filename=str(source_path))
                self.assertEqual(
                    _digest(to_canonical_dict(first.canonical_scena)),
                    _digest(to_canonical_dict(second.canonical_scena)),
                )

                runtime1 = to_canonical_dict(run_chord_source(source, filename=str(source_path)))
                runtime2 = to_canonical_dict(run_chord_source(source, filename=str(source_path)))
                self.assertEqual(_digest(runtime1), _digest(runtime2))

                canonical_digest = _digest(to_canonical_dict(first.canonical_scena))
                runtime_digest = _digest(runtime1)

                self.assertEqual(canonical_digest, expected["canonical_scena_digest"])
                self.assertEqual(runtime_digest, expected["runtime_result_digest"])

    def test_docs_site_includes_onboarding_pages(self) -> None:
        with tempfile.TemporaryDirectory() as out_dir:
            build = build_site(project_root=self.root, output_dir=Path(out_dir))
            self.assertIn("x10", build["versions"])

            onboarding_pages = [
                "chord-onboarding",
                "chord-onboarding-cli",
                "chord-onboarding-examples",
                "chord-onboarding-lsp",
                "chord-onboarding-ecosystem-overview",
            ]
            for slug in onboarding_pages:
                page = Path(out_dir) / "x10" / slug / "index.html"
                self.assertTrue(page.exists(), msg=f"missing docs page for {slug}")

            index_page = (Path(out_dir) / "index.html").read_text(encoding="utf-8")
            self.assertIn("/x10/chord-onboarding/", index_page)


if __name__ == "__main__":
    unittest.main()
