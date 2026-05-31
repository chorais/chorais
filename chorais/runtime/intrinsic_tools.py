from __future__ import annotations

import base64
import csv
import fnmatch
import io
import json
import os
import re
import time
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Mapping
from xml.etree import ElementTree

from .runtime_classes import PersonaRuntimeContext, to_canonical_dict


_INTRINSIC_TOOL_IDS: tuple[str, ...] = (
    "file_search",
    "file_read",
    "file_write",
    "json_validate",
    "csv_parse",
    "pdf_extract",
    "docx_extract",
    "environment_query",
    "process_info",
    "sleep",
    "retry",
    "rate_limit",
)


class IntrinsicToolError(RuntimeError):
    def __init__(
        self,
        *,
        code: str,
        message: str,
        tool_id: str,
        metadata: Mapping[str, Any] | None = None,
        severity: str = "error",
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.tool_id = tool_id
        self.metadata = dict(metadata or {})
        self.severity = severity

    def to_canonical_error(self, *, provider_id: str) -> dict[str, Any]:
        payload = {
            "tool_id": self.tool_id,
            "provider_id": provider_id,
            **dict(self.metadata),
        }
        return {
            "severity": self.severity,
            "code": self.code,
            "message": self.message,
            "origin": "workspace_adapter",
            "metadata": to_canonical_dict({"value": payload})["value"],
        }


@dataclass(slots=True)
class IntrinsicToolExecutor:
    rate_limit_state: dict[str, list[float]] = field(default_factory=dict)

    def execute(self, *, tool_id: str, arguments: Mapping[str, Any], context: PersonaRuntimeContext) -> dict[str, Any]:
        if tool_id not in _INTRINSIC_TOOL_IDS:
            raise IntrinsicToolError(
                code="runtime.tool.unsupported_capability",
                message=f"Unsupported intrinsic tool {tool_id!r}",
                tool_id=tool_id,
            )

        canonical_args = to_canonical_dict({"value": dict(arguments)})["value"]
        handler = getattr(self, f"_tool_{tool_id}")
        try:
            output_payload, tool_metadata = handler(canonical_args, context)
        except IntrinsicToolError:
            raise
        except Exception as exc:  # pragma: no cover - defensive envelope guard
            raise IntrinsicToolError(
                code="runtime.tool.invocation_failed",
                message=str(exc) or exc.__class__.__name__,
                tool_id=tool_id,
            ) from exc

        replay = {
            "tool_name": tool_id,
            "provider_name": None,
            "provider_version": None,
            "tool_input": canonical_args,
            "tool_output": output_payload,
            "tool_error": None,
        }
        metadata = self._build_metadata(tool_id=tool_id, status="success", extra=tool_metadata)
        return {
            "execution_status": "success",
            "tool_name": tool_id,
            "output_payload": output_payload,
            "output_metadata": metadata,
            "replay_metadata": replay,
            "replay_sealing_contract": replay,
        }

    def _build_metadata(self, *, tool_id: str, status: str, extra: Mapping[str, Any] | None = None) -> dict[str, Any]:
        base = {
            "tool_name": tool_id,
            "tool_version": "1.0",
            "invocation_id": f"intrinsic:{tool_id}",
            "invocation_timestamp": "deterministic",
            "input_schema_version": "1.0",
            "output_schema_version": "1.0",
            "execution_status": status,
            "replay_metadata_version": "1.0",
        }
        if extra:
            base.update(dict(extra))
        return to_canonical_dict({"value": base})["value"]

    def _validate_args(
        self,
        *,
        tool_id: str,
        arguments: Mapping[str, Any],
        required: set[str],
        optional: set[str],
    ) -> dict[str, Any]:
        provided = set(arguments.keys())
        missing = sorted(required - provided)
        if missing:
            raise IntrinsicToolError(
                code="runtime.tool.invalid_arguments",
                message=f"Missing required arguments: {', '.join(missing)}",
                tool_id=tool_id,
                metadata={"missing": missing},
            )

        allowed = required | optional
        undeclared = sorted(provided - allowed)
        if undeclared:
            raise IntrinsicToolError(
                code="runtime.tool.invalid_arguments",
                message=f"Undeclared arguments: {', '.join(undeclared)}",
                tool_id=tool_id,
                metadata={"undeclared": undeclared},
            )
        return dict(arguments)

    def _as_bool(self, tool_id: str, field_name: str, value: Any) -> bool:
        if isinstance(value, bool):
            return value
        raise IntrinsicToolError(
            code="runtime.tool.invalid_arguments",
            message=f"{field_name} must be a boolean",
            tool_id=tool_id,
            metadata={"field": field_name},
        )

    def _as_int(self, tool_id: str, field_name: str, value: Any, *, minimum: int | None = None) -> int:
        if not isinstance(value, int) or isinstance(value, bool):
            raise IntrinsicToolError(
                code="runtime.tool.invalid_arguments",
                message=f"{field_name} must be an integer",
                tool_id=tool_id,
                metadata={"field": field_name},
            )
        if minimum is not None and value < minimum:
            raise IntrinsicToolError(
                code="runtime.tool.invalid_arguments",
                message=f"{field_name} must be >= {minimum}",
                tool_id=tool_id,
                metadata={"field": field_name, "minimum": minimum},
            )
        return value

    def _as_str(self, tool_id: str, field_name: str, value: Any) -> str:
        if isinstance(value, str):
            return value
        raise IntrinsicToolError(
            code="runtime.tool.invalid_arguments",
            message=f"{field_name} must be a string",
            tool_id=tool_id,
            metadata={"field": field_name},
        )

    def _tool_file_search(self, arguments: Mapping[str, Any], context: PersonaRuntimeContext) -> tuple[dict[str, Any], dict[str, Any]]:
        _ = context
        args = self._validate_args(
            tool_id="file_search",
            arguments=arguments,
            required={"root_path", "pattern"},
            optional={"recursive", "pattern_kind"},
        )
        root = Path(self._as_str("file_search", "root_path", args["root_path"]))
        pattern = self._as_str("file_search", "pattern", args["pattern"])
        recursive = self._as_bool("file_search", "recursive", args.get("recursive", True))
        pattern_kind = self._as_str("file_search", "pattern_kind", args.get("pattern_kind", "glob")).lower()

        if not root.exists() or not root.is_dir():
            raise IntrinsicToolError(
                code="runtime.tool.file_not_found",
                message=f"Directory not found: {root}",
                tool_id="file_search",
                metadata={"root_path": str(root)},
            )

        if pattern_kind not in {"glob", "regex"}:
            raise IntrinsicToolError(
                code="runtime.tool.invalid_arguments",
                message="pattern_kind must be 'glob' or 'regex'",
                tool_id="file_search",
            )

        matcher: Callable[[str], bool]
        if pattern_kind == "glob":
            matcher = lambda name: fnmatch.fnmatch(name, pattern)
        else:
            try:
                regex = re.compile(pattern)
            except re.error as exc:
                raise IntrinsicToolError(
                    code="runtime.tool.invalid_arguments",
                    message=f"Invalid regex pattern: {exc}",
                    tool_id="file_search",
                ) from exc
            matcher = lambda name: regex.search(name) is not None

        iterator = root.rglob("*") if recursive else root.glob("*")
        results: list[str] = []
        for path in iterator:
            if path.is_file():
                rel = str(path.relative_to(root)).replace("\\", "/")
                if matcher(rel):
                    results.append(rel)
        results.sort()

        return {"matches": results, "root_path": str(root), "count": len(results)}, {"match_order": "lexical"}

    def _tool_file_read(self, arguments: Mapping[str, Any], context: PersonaRuntimeContext) -> tuple[dict[str, Any], dict[str, Any]]:
        _ = context
        args = self._validate_args(
            tool_id="file_read",
            arguments=arguments,
            required={"path"},
            optional={"mode", "encoding"},
        )
        path = Path(self._as_str("file_read", "path", args["path"]))
        mode = self._as_str("file_read", "mode", args.get("mode", "text")).lower()
        encoding = self._as_str("file_read", "encoding", args.get("encoding", "utf-8"))

        if not path.exists() or not path.is_file():
            raise IntrinsicToolError(
                code="runtime.tool.file_not_found",
                message=f"File not found: {path}",
                tool_id="file_read",
                metadata={"path": str(path)},
            )

        if mode == "text":
            try:
                content = path.read_text(encoding=encoding)
            except UnicodeDecodeError as exc:
                raise IntrinsicToolError(
                    code="runtime.tool.decode_error",
                    message=f"Failed to decode file with encoding {encoding!r}",
                    tool_id="file_read",
                ) from exc
            except OSError as exc:
                raise IntrinsicToolError(
                    code="runtime.tool.io_error",
                    message=str(exc),
                    tool_id="file_read",
                ) from exc
            return {"mode": "text", "encoding": encoding, "content": content}, {}

        if mode == "bytes":
            try:
                data = path.read_bytes()
            except OSError as exc:
                raise IntrinsicToolError(
                    code="runtime.tool.io_error",
                    message=str(exc),
                    tool_id="file_read",
                ) from exc
            return {"mode": "bytes", "content_base64": base64.b64encode(data).decode("ascii"), "size_bytes": len(data)}, {}

        raise IntrinsicToolError(
            code="runtime.tool.invalid_arguments",
            message="mode must be 'text' or 'bytes'",
            tool_id="file_read",
        )

    def _tool_file_write(self, arguments: Mapping[str, Any], context: PersonaRuntimeContext) -> tuple[dict[str, Any], dict[str, Any]]:
        _ = context
        args = self._validate_args(
            tool_id="file_write",
            arguments=arguments,
            required={"path", "mode", "overwrite"},
            optional={"encoding", "content", "content_base64"},
        )
        path = Path(self._as_str("file_write", "path", args["path"]))
        mode = self._as_str("file_write", "mode", args["mode"]).lower()
        overwrite = self._as_bool("file_write", "overwrite", args["overwrite"])

        if path.exists() and not overwrite:
            raise IntrinsicToolError(
                code="runtime.tool.write_conflict",
                message=f"File exists and overwrite is false: {path}",
                tool_id="file_write",
                metadata={"path": str(path)},
            )

        path.parent.mkdir(parents=True, exist_ok=True)
        if mode == "text":
            content = self._as_str("file_write", "content", args.get("content", ""))
            encoding = self._as_str("file_write", "encoding", args.get("encoding", "utf-8"))
            path.write_text(content, encoding=encoding)
            return {"path": str(path), "mode": "text", "written_bytes": len(content.encode(encoding))}, {}

        if mode == "bytes":
            encoded = self._as_str("file_write", "content_base64", args.get("content_base64", ""))
            try:
                data = base64.b64decode(encoded.encode("ascii"), validate=True)
            except Exception as exc:
                raise IntrinsicToolError(
                    code="runtime.tool.invalid_arguments",
                    message="content_base64 must be valid base64",
                    tool_id="file_write",
                ) from exc
            path.write_bytes(data)
            return {"path": str(path), "mode": "bytes", "written_bytes": len(data)}, {}

        raise IntrinsicToolError(
            code="runtime.tool.invalid_arguments",
            message="mode must be 'text' or 'bytes'",
            tool_id="file_write",
        )

    def _tool_json_validate(self, arguments: Mapping[str, Any], context: PersonaRuntimeContext) -> tuple[dict[str, Any], dict[str, Any]]:
        _ = context
        args = self._validate_args(
            tool_id="json_validate",
            arguments=arguments,
            required={"json_text"},
            optional=set(),
        )
        text = self._as_str("json_validate", "json_text", args["json_text"])
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError as exc:
            raise IntrinsicToolError(
                code="runtime.tool.invalid_json",
                message=f"Malformed JSON at line {exc.lineno} column {exc.colno}",
                tool_id="json_validate",
                metadata={"line": exc.lineno, "column": exc.colno},
            ) from exc
        return {"valid": True, "parsed_json": to_canonical_dict({"value": parsed})["value"]}, {}

    def _tool_csv_parse(self, arguments: Mapping[str, Any], context: PersonaRuntimeContext) -> tuple[dict[str, Any], dict[str, Any]]:
        _ = context
        args = self._validate_args(
            tool_id="csv_parse",
            arguments=arguments,
            required={"csv_text"},
            optional={"delimiter", "has_header", "strict_row_length"},
        )
        text = self._as_str("csv_parse", "csv_text", args["csv_text"])
        delimiter = self._as_str("csv_parse", "delimiter", args.get("delimiter", ","))
        has_header = self._as_bool("csv_parse", "has_header", args.get("has_header", True))
        strict_row_length = self._as_bool("csv_parse", "strict_row_length", args.get("strict_row_length", True))
        if len(delimiter) != 1:
            raise IntrinsicToolError(
                code="runtime.tool.invalid_arguments",
                message="delimiter must be a single character",
                tool_id="csv_parse",
            )

        reader = csv.reader(io.StringIO(text), delimiter=delimiter)
        rows = list(reader)
        if not rows:
            return {"rows": [], "headers": []}, {}

        headers: list[str] = []
        data_rows: list[list[str]] = rows
        if has_header:
            headers = [str(cell) for cell in rows[0]]
            data_rows = rows[1:]

        expected_len = len(headers) if has_header else len(rows[0])
        parsed_rows: list[dict[str, Any]] = []
        for idx, row in enumerate(data_rows):
            if strict_row_length and len(row) != expected_len:
                raise IntrinsicToolError(
                    code="runtime.tool.invalid_csv",
                    message=f"Row {idx} length mismatch",
                    tool_id="csv_parse",
                    metadata={"row_index": idx, "expected_length": expected_len, "actual_length": len(row)},
                )
            if has_header:
                parsed_rows.append({headers[i]: row[i] if i < len(row) else "" for i in range(len(headers))})
            else:
                parsed_rows.append({"row": list(row)})

        return {"headers": headers, "rows": parsed_rows, "row_count": len(parsed_rows)}, {"row_order": "input"}

    def _tool_pdf_extract(self, arguments: Mapping[str, Any], context: PersonaRuntimeContext) -> tuple[dict[str, Any], dict[str, Any]]:
        _ = context
        args = self._validate_args(
            tool_id="pdf_extract",
            arguments=arguments,
            required={"path"},
            optional=set(),
        )
        path = Path(self._as_str("pdf_extract", "path", args["path"]))
        if not path.exists() or not path.is_file():
            raise IntrinsicToolError(
                code="runtime.tool.file_not_found",
                message=f"File not found: {path}",
                tool_id="pdf_extract",
            )
        data = path.read_bytes()
        if not data.startswith(b"%PDF-"):
            raise IntrinsicToolError(
                code="runtime.tool.invalid_pdf",
                message="Not a valid PDF header",
                tool_id="pdf_extract",
            )

        decoded = data.decode("latin-1", errors="ignore")
        text_bits = [self._unescape_pdf_text(item) for item in re.findall(r"\((.*?)\)\s*Tj", decoded, flags=re.DOTALL)]
        if not text_bits:
            raise IntrinsicToolError(
                code="runtime.tool.invalid_pdf",
                message="No extractable text objects found",
                tool_id="pdf_extract",
            )
        pages = [{"page_index": idx, "text": text} for idx, text in enumerate(text_bits)]
        combined = "\n".join(item["text"] for item in pages)
        return {"text": combined, "pages": pages, "page_count": len(pages)}, {"page_order": "stream"}

    def _unescape_pdf_text(self, value: str) -> str:
        return value.replace(r"\(", "(").replace(r"\)", ")").replace(r"\\", "\\")

    def _tool_docx_extract(self, arguments: Mapping[str, Any], context: PersonaRuntimeContext) -> tuple[dict[str, Any], dict[str, Any]]:
        _ = context
        args = self._validate_args(
            tool_id="docx_extract",
            arguments=arguments,
            required={"path"},
            optional=set(),
        )
        path = Path(self._as_str("docx_extract", "path", args["path"]))
        if not path.exists() or not path.is_file():
            raise IntrinsicToolError(
                code="runtime.tool.file_not_found",
                message=f"File not found: {path}",
                tool_id="docx_extract",
            )

        try:
            with zipfile.ZipFile(path, "r") as zf:
                xml = zf.read("word/document.xml")
        except Exception as exc:
            raise IntrinsicToolError(
                code="runtime.tool.invalid_docx",
                message="DOCX container or document.xml is invalid",
                tool_id="docx_extract",
            ) from exc

        try:
            root = ElementTree.fromstring(xml)
        except ElementTree.ParseError as exc:
            raise IntrinsicToolError(
                code="runtime.tool.invalid_docx",
                message="DOCX XML parse failed",
                tool_id="docx_extract",
            ) from exc

        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        paragraphs: list[str] = []
        for p in root.findall(".//w:p", ns):
            texts = [node.text or "" for node in p.findall(".//w:t", ns)]
            paragraph = "".join(texts)
            if paragraph:
                paragraphs.append(paragraph)
        return {
            "paragraphs": [{"index": idx, "text": text} for idx, text in enumerate(paragraphs)],
            "text": "\n".join(paragraphs),
        }, {"paragraph_order": "document"}

    def _tool_environment_query(self, arguments: Mapping[str, Any], context: PersonaRuntimeContext) -> tuple[dict[str, Any], dict[str, Any]]:
        _ = context
        args = self._validate_args(
            tool_id="environment_query",
            arguments=arguments,
            required={"keys"},
            optional={"whitelist"},
        )
        keys = args["keys"]
        if not isinstance(keys, list) or not all(isinstance(k, str) for k in keys):
            raise IntrinsicToolError(
                code="runtime.tool.invalid_arguments",
                message="keys must be a list of strings",
                tool_id="environment_query",
            )
        whitelist = args.get("whitelist", keys)
        if not isinstance(whitelist, list) or not all(isinstance(k, str) for k in whitelist):
            raise IntrinsicToolError(
                code="runtime.tool.invalid_arguments",
                message="whitelist must be a list of strings",
                tool_id="environment_query",
            )
        allowed = set(whitelist)
        data = {key: os.environ.get(key, "") for key in sorted(set(keys)) if key in allowed}
        return {"values": data, "queried_keys": sorted(set(keys))}, {"key_order": "lexical"}

    def _tool_process_info(self, arguments: Mapping[str, Any], context: PersonaRuntimeContext) -> tuple[dict[str, Any], dict[str, Any]]:
        _ = context
        args = self._validate_args(
            tool_id="process_info",
            arguments=arguments,
            required=set(),
            optional={"fields"},
        )
        fields = args.get("fields", ["pid", "ppid", "memory_rss_bytes", "cpu_time_seconds", "executable"])
        if not isinstance(fields, list) or not all(isinstance(item, str) for item in fields):
            raise IntrinsicToolError(
                code="runtime.tool.invalid_arguments",
                message="fields must be a list of strings",
                tool_id="process_info",
            )
        allowed = {
            "pid": os.getpid(),
            "ppid": os.getppid(),
            "memory_rss_bytes": self._memory_rss_bytes(),
            "cpu_time_seconds": self._cpu_time_seconds(),
            "executable": os.path.basename(os.environ.get("_", "python")),
        }
        payload = {key: allowed[key] for key in sorted(set(fields)) if key in allowed}
        return {"process": payload}, {"field_order": "lexical"}

    def _memory_rss_bytes(self) -> int:
        try:
            import resource

            return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss) * 1024
        except Exception:
            return 0

    def _cpu_time_seconds(self) -> float:
        times = os.times()
        return round(float(times.user + times.system), 6)

    def _tool_sleep(self, arguments: Mapping[str, Any], context: PersonaRuntimeContext) -> tuple[dict[str, Any], dict[str, Any]]:
        _ = context
        args = self._validate_args(
            tool_id="sleep",
            arguments=arguments,
            required={"milliseconds"},
            optional=set(),
        )
        ms = self._as_int("sleep", "milliseconds", args["milliseconds"], minimum=0)
        time.sleep(ms / 1000.0)
        return {"slept_milliseconds": ms}, {"sleep_units": "milliseconds"}

    def _tool_retry(self, arguments: Mapping[str, Any], context: PersonaRuntimeContext) -> tuple[dict[str, Any], dict[str, Any]]:
        _ = context
        args = self._validate_args(
            tool_id="retry",
            arguments=arguments,
            required={"max_attempts", "success_on_attempt"},
            optional={"operation_name"},
        )
        max_attempts = self._as_int("retry", "max_attempts", args["max_attempts"], minimum=0)
        success_on_attempt = self._as_int("retry", "success_on_attempt", args["success_on_attempt"], minimum=1)
        operation_name = self._as_str("retry", "operation_name", args.get("operation_name", "deterministic-operation"))

        attempts: list[dict[str, Any]] = []
        success = False
        for idx in range(1, max_attempts + 1):
            current_success = idx >= success_on_attempt
            attempts.append({"attempt": idx, "success": current_success})
            if current_success:
                success = True
                break
        return {
            "operation_name": operation_name,
            "max_attempts": max_attempts,
            "attempts": attempts,
            "final_status": "success" if success else "failed",
            "attempt_count": len(attempts),
        }, {"attempt_order": "ascending"}

    def _tool_rate_limit(self, arguments: Mapping[str, Any], context: PersonaRuntimeContext) -> tuple[dict[str, Any], dict[str, Any]]:
        _ = context
        args = self._validate_args(
            tool_id="rate_limit",
            arguments=arguments,
            required={"key", "threshold", "window_ms"},
            optional={"now_ms"},
        )
        key = self._as_str("rate_limit", "key", args["key"])
        threshold = self._as_int("rate_limit", "threshold", args["threshold"], minimum=1)
        window_ms = self._as_int("rate_limit", "window_ms", args["window_ms"], minimum=1)

        if "now_ms" in args:
            now_ms = float(self._as_int("rate_limit", "now_ms", args["now_ms"], minimum=0))
        else:
            now_ms = float(int(time.time() * 1000))

        window_start = now_ms - float(window_ms)
        entries = [ts for ts in self.rate_limit_state.get(key, []) if ts >= window_start]
        entries.append(now_ms)
        self.rate_limit_state[key] = entries

        allowed = len(entries) <= threshold
        remaining = max(0, threshold - len(entries))
        return {
            "key": key,
            "threshold": threshold,
            "window_ms": window_ms,
            "event_count": len(entries),
            "allowed": allowed,
            "remaining": remaining,
        }, {"window_start_ms": int(window_start)}


@dataclass(slots=True)
class IntrinsicWorkspaceAdapter:
    executor: IntrinsicToolExecutor = field(default_factory=IntrinsicToolExecutor)

    def execute_tool(
        self,
        *,
        tool_id: str,
        provider_id: str,
        arguments: Mapping[str, Any],
        context: PersonaRuntimeContext,
    ) -> Any:
        _ = provider_id
        return self.executor.execute(tool_id=tool_id, arguments=arguments, context=context)

    def discover_provider(self, provider_id: str, *, context: PersonaRuntimeContext) -> Mapping[str, Any] | None:
        if not provider_id.startswith("intrinsic"):
            return None
        supported = tuple(sorted(set(context.capability_profile.tools).intersection(_INTRINSIC_TOOL_IDS)))
        return {
            "supported_tools": list(supported),
            "supported_models": [],
            "supports_streaming": False,
            "supports_structured_output": True,
            "metadata": {"provider_family": "intrinsic", "provider_id": provider_id},
        }


__all__ = [
    "IntrinsicToolError",
    "IntrinsicToolExecutor",
    "IntrinsicWorkspaceAdapter",
]
