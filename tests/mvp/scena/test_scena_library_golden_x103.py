from __future__ import annotations

import unittest

from chord.bootstrap.run_chord import run_chord_source
from chorais.runtime.runtime_classes import to_canonical_dict
from ensemble.scena_library import ScenaLibraryLoader
from tests.fastlane._fastlane_helpers import digest
from tests.mvp.test_xm7_full_system_validation import _run_unified_pipeline


def _pipeline_digest(source: str, *, filename: str) -> dict[str, str]:
    payload = _run_unified_pipeline(source, filename=filename)

    return {
        "effective_ir": digest(payload["effective_ir"]),
        "scena_ast": digest(payload["scena_ast"]),
        "canonical_scena": digest(payload["canonical_scena"]),
    }


class TestScenaLibraryGoldenX103(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = ScenaLibraryLoader()
        self.registry.load()

    def test_registry_loading_and_selection_are_deterministic(self) -> None:
        self.assertEqual(self.registry.list_library_ids(), ("core-patterns",))
        self.assertEqual(
            self.registry.list_template_ids(),
            ("policy_guarded_stage", "single_stage_bootstrap", "two_stage_handoff"),
        )
        self.assertEqual(
            self.registry.list_macro_ids(),
            ("quickstart_bootstrap", "strict_guard_check"),
        )
        self.assertEqual(
            self.registry.select_template(compatibility_target="xm3-frozen"),
            "policy_guarded_stage",
        )
        self.assertEqual(self.registry.select_macro(template_id="single_stage_bootstrap"), "quickstart_bootstrap")

    def test_template_expansion_is_deterministic(self) -> None:
        params = {"scena_name": "TemplateGolden", "tool_mode": "safe"}
        first = self.registry.render_template("single_stage_bootstrap", params)
        second = self.registry.render_template("single_stage_bootstrap", params)
        self.assertEqual(first, second)
        self.assertIn("scena > TemplateGolden@1.0.0", first)

    def test_macro_expansion_is_deterministic(self) -> None:
        params = {"scena_name": "MacroGolden"}
        first = self.registry.render_macro("quickstart_bootstrap", params)
        second = self.registry.render_macro("quickstart_bootstrap", params)
        self.assertEqual(first, second)
        self.assertIn("tool bootstrap(mode: \"safe\")", first)

    def test_lowering_and_canonicalisation_remain_deterministic(self) -> None:
        source = self.registry.render_template(
            "two_stage_handoff",
            {"scena_name": "LoweringGolden", "source_mode": "expand"},
        )
        first = _pipeline_digest(source, filename="x103-template-first")
        second = _pipeline_digest(source, filename="x103-template-second")
        self.assertEqual(first, second)

    def test_execution_sync_mock_path_is_deterministic(self) -> None:
        source = self.registry.render_macro("strict_guard_check", {"scena_name": "ExecGolden"})

        first = to_canonical_dict(run_chord_source(source, filename="x103-exec-first"))
        second = to_canonical_dict(run_chord_source(source, filename="x103-exec-second"))

        self.assertEqual(first["status"], "terminated")
        self.assertEqual(second["status"], "terminated")
        self.assertEqual(digest(first), digest(second))


if __name__ == "__main__":
    unittest.main()
