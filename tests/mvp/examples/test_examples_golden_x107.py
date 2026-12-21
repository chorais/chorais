from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from chord.bootstrap.run_chord import run_chord_source
from chord.cli import main as chord_cli_main
from chorais.cli.main import main as cli_main
from chord.cli_helpers.pipeline import build_pipeline_artifacts
from chorais.runtime.runtime_classes import to_canonical_dict
from ensemble.personas.loader import PersonaBundleLoader
from ensemble.providers.loader import ProviderBundleLoader
from ensemble.scena_library.loader import ScenaLibraryLoader
from ensemble.docs.site_builder import build_site
from ensemble.examples import load_gallery_index
from ensemble.lsp.server import ChoraisLSPServer
from tests.fastlane._fastlane_helpers import digest


def _extract_json_payload(output: str) -> dict[str, object]:
    # chord CLI prefixes JSON payloads with a colored [diag] banner; fastlane diagnostics
    # tests use the same extract-first-JSON-object convention.
    start = output.find("{")
    if start < 0:
        raise AssertionError("Expected JSON payload in CLI output")
    return json.loads(output[start : output.rfind("}") + 1])


class TestExamplesGoldenX107(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parents[3]
        self.gallery = load_gallery_index(project_root=self.root)

    def test_gallery_index_and_example_metadata_are_deterministic(self) -> None:
        second = load_gallery_index(project_root=self.root)

        self.assertEqual(digest(self.gallery), digest(second))
        self.assertEqual(len(self.gallery.all_examples()), 8)
        self.assertEqual(
            [domain.domain for domain in self.gallery.domains],
            ["language", "providers", "personas", "scena_library", "cli", "lsp"],
        )

    def test_all_example_sources_lower_and_canonicalise_deterministically(self) -> None:
        for example in self.gallery.all_examples():
            with self.subTest(example=example.example_id):
                source = (self.root / example.source).read_text(encoding="utf-8")
                first = build_pipeline_artifacts(source, filename=f"{example.example_id}-first")
                second = build_pipeline_artifacts(source, filename=f"{example.example_id}-second")

                self.assertEqual(digest(first.file_ir), digest(second.file_ir))
                self.assertEqual(digest(first.effective_ir), digest(second.effective_ir))
                self.assertEqual(digest(to_canonical_dict(first.canonical_scena)), digest(to_canonical_dict(second.canonical_scena)))

    # WS1-I13 step (f): the mandated 3b loudness rule (runtime.stage.invocations_unexecuted,
    # authorised via WS1-SCOPE-CONSISTENCY-RECORD-01 / I-13) originally made invocation-bearing
    # tool+goto composite custom stages in these gallery examples fail loudly instead of
    # silently no-op'ing, with canonical error codes exactly {runtime.stage.invocations_unexecuted}.
    # MVP-R2 (AUTHORITY-CHORAIS-MVP-ER-01-MVP-R2-ANCHORED-TOOL-STAGE-EXAMPLES-AND-PRODUCTION-
    # CONFORMANCE-COMMISSION-01, S2 adjudication) re-authored the seven affected examples to the
    # accepted anchored form `stage X: tool { ... }` with registered production tools. They now
    # execute the governed tool pathway and fail deterministically at provider binding
    # ({runtime.binding.provider_not_found} — "Provider hint not found: provider.default"), the
    # honest CLI-posture result while registry-tool provider binding is not authorable through the
    # frozen grammar mapKey contract (successor obligation, RC-WS5A-TOOL-BINDING-01).
    # macro_strict_guard (untouched by MVP-R2) takes the no-transitions router path
    # (chord/bootstrap/run_chord.py terminates success before the error guard),
    # so its run-level status remains 'terminated' while the loud diagnostic is still
    # recorded — the same recorded limitation as the golden 'simple'/'governance' fixtures.
    EXPECTED_EXEC_STATUS = {
        "x107.language.basic_syntax": "error",
        "x107.language.governance_transitions": "error",
        "x107.providers.provider_selection_workflow": "error",
        "x107.personas.persona_compatibility_workflow": "error",
        "x107.scena_library.template_two_stage": "error",
        "x107.scena_library.macro_strict_guard": "terminated",
        "x107.cli.cli_pipeline_walkthrough": "error",
        "x107.lsp.lsp_editor_workflow": "error",
    }

    def _canonical_error_codes(self, result: dict[str, object]) -> set[str]:
        # canonical_errors entries are attr-or-dict depending on path.
        codes = set()
        for entry in result.get("canonical_errors", []) or []:
            code = getattr(entry, "code", None) or (entry.get("code") if isinstance(entry, dict) else None)
            if code:
                codes.add(code)
        return codes

    def test_all_example_sources_execute_deterministically(self) -> None:
        for example in self.gallery.all_examples():
            with self.subTest(example=example.example_id):
                source = (self.root / example.source).read_text(encoding="utf-8")
                first = to_canonical_dict(run_chord_source(source, filename=f"{example.example_id}-exec-1"))
                second = to_canonical_dict(run_chord_source(source, filename=f"{example.example_id}-exec-2"))
                expected_status = self.EXPECTED_EXEC_STATUS[example.example_id]

                self.assertEqual(first["status"], expected_status)
                self.assertEqual(second["status"], expected_status)
                if expected_status == "error":
                    # Loud failure must be attributable to the single governed refusal only:
                    # MVP-R2 anchored tool stages fail at provider binding (deterministic,
                    # fail-closed, zero provider calls) rather than the retired composite 3b diagnostic.
                    self.assertEqual(self._canonical_error_codes(first), {"runtime.binding.provider_not_found"})
                self.assertEqual(digest(first), digest(second))

    def test_cli_run_is_deterministic_for_all_examples(self) -> None:
        # Phase 8B.6 NATOS envelopes stamp execution_id/namespace/trace_id per invocation;
        # these are sanctioned per-run identity fields (cf. the forbidden-nondeterministic-key
        # convention in tests/test_golden_ingestion.py), so determinism is asserted modulo them.
        identity_fields = ("execution_id", "namespace", "trace_id")

        # WS1-I13 step (f) as amended by MVP-R2: the seven anchored-tool examples now fail
        # deterministically through the CLI at governed provider binding. The CLI returns
        # exit code 1 with a NATOS envelope_type 'runtime.error' whose nested runtime_result
        # carries the single typed refusal {runtime.binding.provider_not_found};
        # 'runtime.success' envelopes still report status 'terminated'
        # (recorded no-transitions router limitation, macro_strict_guard). stderr remains
        # empty and the payload stays deterministic modulo sanctioned identity fields.
        for example in self.gallery.all_examples():
            with self.subTest(example=example.example_id):
                source_path = self.root / example.source

                payloads = []
                for _ in range(2):
                    out = io.StringIO()
                    err = io.StringIO()
                    with redirect_stdout(out), redirect_stderr(err):
                        code = cli_main(["run", str(source_path)])

                    self.assertEqual(err.getvalue(), "")
                    payload = json.loads(out.getvalue())
                    envelope_type = payload.get("envelope_type")
                    self.assertIn(envelope_type, {"runtime.success", "runtime.error"})
                    self.assertEqual(code, 0 if envelope_type == "runtime.success" else 1)
                    runtime_result = payload.get("runtime_result", {})
                    if envelope_type == "runtime.error":
                        self.assertEqual(runtime_result.get("status"), "error")
                        self.assertEqual(
                            self._canonical_error_codes(runtime_result),
                            {"runtime.binding.provider_not_found"},
                        )
                    else:
                        self.assertEqual(runtime_result.get("status"), "terminated")
                    for field in identity_fields:
                        payload.pop(field, None)
                    payloads.append(payload)

                self.assertEqual(digest(payloads[0]), digest(payloads[1]))

    def test_cli_extensions_workflow_example_is_deterministic(self) -> None:
        source_path = self.root / "ensemble/examples/cli/cli_pipeline_walkthrough/source.chord"

        # The X.10.4 fmt/lint/graph surface was retired from the chorais CLI; the sanctioned
        # read-only diagnostics set is chord explain/inspect plus chorais validate-chord.
        command_payloads: dict[str, str] = {}
        for command, argv, runner in (
            ("explain", ["explain", str(source_path)], chord_cli_main),
            ("inspect-scena", ["inspect", "scena", str(source_path)], chord_cli_main),
            ("inspect-ir", ["inspect", "ir", str(source_path)], chord_cli_main),
            ("inspect-effective-ir", ["inspect", "effective-ir", str(source_path)], chord_cli_main),
            ("validate-chord", ["validate-chord", str(source_path)], cli_main),
        ):
            outs = []
            for _ in range(2):
                out = io.StringIO()
                err = io.StringIO()
                with redirect_stdout(out), redirect_stderr(err):
                    code = runner(argv)

                self.assertEqual(code, 0)
                self.assertEqual(err.getvalue(), "")
                outs.append(out.getvalue())
            self.assertEqual(digest(outs[0]), digest(outs[1]))
            command_payloads[command] = outs[0]

        explain_payload = _extract_json_payload(command_payloads["explain"])
        scena_payload = _extract_json_payload(command_payloads["inspect-scena"])
        effective_payload = _extract_json_payload(command_payloads["inspect-effective-ir"])
        validate_payload = _extract_json_payload(command_payloads["validate-chord"])

        self.assertEqual(validate_payload["runtime_validation"]["status"], "ok")
        self.assertEqual(set(explain_payload["artifacts"]), {"ir", "effective_ir", "scena"})
        self.assertIn("governance_envelope", json.dumps(effective_payload))
        goto_transitions = [
            item
            for item in scena_payload["artifact"]["transitions"]
            if item.get("from_") == "Start"
            and item.get("to") == "Done"
            and item.get("metadata", {}).get("values", {}).get("kind") == "goto"
        ]
        self.assertTrue(goto_transitions)

    def test_provider_persona_and_scena_library_workflows_are_deterministic(self) -> None:
        providers = ProviderBundleLoader()
        providers.load()

        personas = PersonaBundleLoader()
        personas.load()

        library = ScenaLibraryLoader()
        library.load()

        self.assertEqual(providers.list_provider_ids(), ("echo-basic", "upper-ops"))
        self.assertEqual(personas.list_persona_ids(), ("analyst-core", "operator-guard"))

        provider_selection = providers.select_provider(
            required_model="upper-v1",
            require_streaming=True,
            persona_id="analyst",
            governance_envelope="strict",
        )
        self.assertEqual(provider_selection, "upper-ops")

        persona_selection = personas.select_persona(
            required_decision_style="deliberative",
            governance_envelope="strict",
            provider_id="upper-ops",
        )
        self.assertEqual(persona_selection, "analyst-core")

        rendered_template_1 = library.render_template(
            "two_stage_handoff",
            {"scena_name": "GalleryTemplate", "source_mode": "expand"},
        )
        rendered_template_2 = library.render_template(
            "two_stage_handoff",
            {"scena_name": "GalleryTemplate", "source_mode": "expand"},
        )
        self.assertEqual(rendered_template_1, rendered_template_2)

        rendered_macro_1 = library.render_macro("strict_guard_check", {"scena_name": "GalleryMacro"})
        rendered_macro_2 = library.render_macro("strict_guard_check", {"scena_name": "GalleryMacro"})
        self.assertEqual(rendered_macro_1, rendered_macro_2)

    def test_lsp_example_and_docs_site_gallery_page_are_deterministic(self) -> None:
        lsp_source = (self.root / "ensemble/examples/lsp/lsp_editor_workflow/source.chord").read_text(
            encoding="utf-8"
        )
        uri = "file:///workspace/x107-lsp-workflow.chord"
        server = ChoraisLSPServer()
        server.did_open(uri, lsp_source)

        hover1 = server.hover(uri, line=14, character=10)
        hover2 = server.hover(uri, line=14, character=10)
        self.assertEqual(hover1, hover2)

        defs1 = server.definition(uri, line=16, character=10)
        defs2 = server.definition(uri, line=16, character=10)
        self.assertEqual(defs1, defs2)

        completions1 = server.completions(uri, line=0, character=0)
        completions2 = server.completions(uri, line=0, character=0)
        self.assertEqual(completions1, completions2)

        doc_symbols = server.document_symbols(uri)
        workspace_symbols = server.workspace_symbols(query="provider")
        self.assertTrue(doc_symbols)
        self.assertTrue(workspace_symbols)

        with tempfile.TemporaryDirectory() as out1, tempfile.TemporaryDirectory() as out2:
            build_a = build_site(project_root=self.root, output_dir=Path(out1))
            build_b = build_site(project_root=self.root, output_dir=Path(out2))

            gallery_a = (Path(out1) / "x10" / "example-gallery" / "index.html").read_text(encoding="utf-8")
            gallery_b = (Path(out2) / "x10" / "example-gallery" / "index.html").read_text(encoding="utf-8")

            self.assertEqual(build_a["digest"], build_b["digest"])
            self.assertEqual(digest(gallery_a), digest(gallery_b))
            self.assertIn("Chorais Example Gallery", gallery_a)
            self.assertIn("/x10/chord-example-cli-workflow/", gallery_a)


if __name__ == "__main__":
    unittest.main()
