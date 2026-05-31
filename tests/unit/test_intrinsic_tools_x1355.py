from __future__ import annotations

import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from chorais.runtime.intrinsic_tools import IntrinsicWorkspaceAdapter
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationRequest,
    to_canonical_json,
)
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker


class TestIntrinsicToolsX1355(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.workspace = IntrinsicWorkspaceAdapter()
        self.invoker = DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=self.workspace),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
        )

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _context(self, *, tools: tuple[str, ...]) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=tools, providers=("intrinsic.local",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
        )

    def _request(self, *, tool_id: str, arguments: dict) -> ToolInvocationRequest:
        return ToolInvocationRequest(
            tool_id=tool_id,
            provider_id="intrinsic.local",
            arguments=arguments,
            stage_id="stage-1",
            invocation_index=0,
            call_kind="tool",
            persona_id="Persona@Test",
            policies={"stage": {}, "tool": {"allowed": True}},
            redaction_metadata=None,
        )

    def _invoke(self, *, tool_id: str, arguments: dict):
        return self.invoker.invoke(
            self._request(tool_id=tool_id, arguments=arguments),
            context=self._context(tools=(tool_id,)),
            state=RuntimeState(current_stage_id="stage-1"),
        )

    def _assert_replay_fields(self, payload: dict) -> None:
        replay = payload["replay_metadata"]
        self.assertIn("tool_input", replay)
        self.assertIn("tool_output", replay)
        self.assertIn("tool_error", replay)

    def _create_minimal_docx(self, path: Path) -> None:
        content_types = """<?xml version='1.0' encoding='UTF-8'?>
<Types xmlns='http://schemas.openxmlformats.org/package/2006/content-types'>
  <Default Extension='rels' ContentType='application/vnd.openxmlformats-package.relationships+xml'/>
  <Default Extension='xml' ContentType='application/xml'/>
  <Override PartName='/word/document.xml' ContentType='application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml'/>
</Types>
"""
        rels = """<?xml version='1.0' encoding='UTF-8'?>
<Relationships xmlns='http://schemas.openxmlformats.org/package/2006/relationships'>
  <Relationship Id='rId1' Type='http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument' Target='word/document.xml'/>
</Relationships>
"""
        document = """<?xml version='1.0' encoding='UTF-8'?>
<w:document xmlns:w='http://schemas.openxmlformats.org/wordprocessingml/2006/main'>
  <w:body>
    <w:p><w:r><w:t>alpha</w:t></w:r></w:p>
    <w:p><w:r><w:t>beta</w:t></w:r></w:p>
  </w:body>
</w:document>
"""
        with zipfile.ZipFile(path, "w") as zf:
            zf.writestr("[Content_Types].xml", content_types)
            zf.writestr("_rels/.rels", rels)
            zf.writestr("word/document.xml", document)

    def _create_minimal_pdf(self, path: Path, text: str) -> None:
        path.write_bytes(f"%PDF-1.1\nBT ({text}) Tj\nET\n%%EOF\n".encode("latin-1"))

    def test_file_search_golden_sorted(self) -> None:
        (self.root / "b.md").write_text("b", encoding="utf-8")
        (self.root / "a.md").write_text("a", encoding="utf-8")
        (self.root / "x.txt").write_text("x", encoding="utf-8")

        result = self._invoke(
            tool_id="file_search",
            arguments={"root_path": str(self.root), "pattern": "*.md", "recursive": True, "pattern_kind": "glob"},
        )
        self.assertTrue(result.success)
        matches = result.output["output_payload"]["matches"]
        self.assertEqual(matches, ("a.md", "b.md"))
        self._assert_replay_fields(dict(result.output))

    def test_file_search_dark_missing_dir(self) -> None:
        result = self._invoke(
            tool_id="file_search",
            arguments={"root_path": str(self.root / "missing"), "pattern": "*.md"},
        )
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.tool.file_not_found")

    def test_file_read_golden_utf8(self) -> None:
        target = self.root / "hello.txt"
        target.write_text("hello", encoding="utf-8")

        result = self._invoke(tool_id="file_read", arguments={"path": str(target), "mode": "text", "encoding": "utf-8"})
        self.assertTrue(result.success)
        self.assertEqual(result.output["output_payload"]["content"], "hello")

    def test_file_read_dark_missing_and_unreadable(self) -> None:
        missing = self._invoke(tool_id="file_read", arguments={"path": str(self.root / "missing.txt")})
        self.assertFalse(missing.success)
        self.assertEqual(missing.error["code"], "runtime.tool.file_not_found")

        unreadable = self.root / "binary.bin"
        unreadable.write_bytes(b"\xff\xfe\xfd")
        decode_fail = self._invoke(tool_id="file_read", arguments={"path": str(unreadable), "mode": "text", "encoding": "utf-8"})
        self.assertFalse(decode_fail.success)
        self.assertEqual(decode_fail.error["code"], "runtime.tool.decode_error")

    def test_json_validate_golden_and_dark(self) -> None:
        ok = self._invoke(tool_id="json_validate", arguments={"json_text": '{"a": 1}'})
        self.assertTrue(ok.success)
        self.assertEqual(ok.output["output_payload"]["parsed_json"]["a"], 1)

        bad = self._invoke(tool_id="json_validate", arguments={"json_text": '{"a": }'})
        self.assertFalse(bad.success)
        self.assertEqual(bad.error["code"], "runtime.tool.invalid_json")

    def test_csv_parse_golden_and_dark(self) -> None:
        ok = self._invoke(tool_id="csv_parse", arguments={"csv_text": "id,name\n1,A\n2,B\n", "has_header": True})
        self.assertTrue(ok.success)
        rows = ok.output["output_payload"]["rows"]
        self.assertEqual(rows[0]["id"], "1")
        self.assertEqual(rows[1]["name"], "B")

        bad = self._invoke(tool_id="csv_parse", arguments={"csv_text": "a,b\n1\n", "has_header": True, "strict_row_length": True})
        self.assertFalse(bad.success)
        self.assertEqual(bad.error["code"], "runtime.tool.invalid_csv")

    def test_pdf_extract_golden_and_dark(self) -> None:
        good_pdf = self.root / "good.pdf"
        self._create_minimal_pdf(good_pdf, "hello-pdf")
        ok = self._invoke(tool_id="pdf_extract", arguments={"path": str(good_pdf)})
        self.assertTrue(ok.success)
        self.assertIn("hello-pdf", ok.output["output_payload"]["text"])

        bad_pdf = self.root / "bad.pdf"
        bad_pdf.write_bytes(b"not-a-pdf")
        bad = self._invoke(tool_id="pdf_extract", arguments={"path": str(bad_pdf)})
        self.assertFalse(bad.success)
        self.assertEqual(bad.error["code"], "runtime.tool.invalid_pdf")

    def test_docx_extract_golden(self) -> None:
        target = self.root / "good.docx"
        self._create_minimal_docx(target)

        result = self._invoke(tool_id="docx_extract", arguments={"path": str(target)})
        self.assertTrue(result.success)
        self.assertEqual(result.output["output_payload"]["paragraphs"][0]["text"], "alpha")
        self.assertEqual(result.output["output_payload"]["paragraphs"][1]["text"], "beta")

    def test_sleep_golden(self) -> None:
        result = self._invoke(tool_id="sleep", arguments={"milliseconds": 50})
        self.assertTrue(result.success)
        self.assertEqual(result.output["output_payload"]["slept_milliseconds"], 50)

    def test_retry_golden_and_dark(self) -> None:
        ok = self._invoke(tool_id="retry", arguments={"max_attempts": 3, "success_on_attempt": 3, "operation_name": "flaky"})
        self.assertTrue(ok.success)
        payload = ok.output["output_payload"]
        self.assertEqual(payload["attempt_count"], 3)
        self.assertEqual(payload["final_status"], "success")

        bad = self._invoke(tool_id="retry", arguments={"max_attempts": -1, "success_on_attempt": 1})
        self.assertFalse(bad.success)
        self.assertEqual(bad.error["code"], "runtime.tool.invalid_arguments")

    def test_rate_limit_dark_invalid_and_deterministic_metadata(self) -> None:
        bad = self._invoke(tool_id="rate_limit", arguments={"key": "a", "threshold": 0, "window_ms": 1000})
        self.assertFalse(bad.success)
        self.assertEqual(bad.error["code"], "runtime.tool.invalid_arguments")

        one = self._invoke(
            tool_id="rate_limit",
            arguments={"key": "k", "threshold": 2, "window_ms": 1000, "now_ms": 1000},
        )
        two = self._invoke(
            tool_id="rate_limit",
            arguments={"key": "k2", "threshold": 2, "window_ms": 1000, "now_ms": 1000},
        )
        self.assertTrue(one.success)
        self.assertTrue(two.success)
        self.assertEqual(
            to_canonical_json({"value": one.output["output_metadata"]}),
            to_canonical_json({"value": two.output["output_metadata"]}),
        )

    def test_environment_query_and_process_info(self) -> None:
        result = self._invoke(tool_id="environment_query", arguments={"keys": ["PATH", "HOME"], "whitelist": ["HOME", "PATH"]})
        self.assertTrue(result.success)
        keys = list(result.output["output_payload"]["values"].keys())
        self.assertEqual(keys, sorted(keys))

        proc = self._invoke(tool_id="process_info", arguments={"fields": ["pid", "ppid", "cpu_time_seconds"]})
        self.assertTrue(proc.success)
        self.assertIn("pid", proc.output["output_payload"]["process"])

    def test_file_write_with_overwrite_flag(self) -> None:
        target = self.root / "note.txt"
        first = self._invoke(
            tool_id="file_write",
            arguments={"path": str(target), "mode": "text", "overwrite": True, "content": "hello"},
        )
        self.assertTrue(first.success)

        denied = self._invoke(
            tool_id="file_write",
            arguments={"path": str(target), "mode": "text", "overwrite": False, "content": "new"},
        )
        self.assertFalse(denied.success)
        self.assertEqual(denied.error["code"], "runtime.tool.write_conflict")


if __name__ == "__main__":
    unittest.main()
