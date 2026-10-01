from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Mapping

from .provider_binding_v1 import ProviderRegistryRecordV1
from .runtime_classes import PersonaRuntimeContext, to_canonical_dict


_PROVIDER_BACKED_TOOL_SPECS: dict[str, dict[str, Any]] = {
    "llm_generate": {"capability": "llm.generate", "required": {"prompt"}, "optional": {"model", "temperature", "max_tokens"}},
    "llm_chat": {"capability": "llm.chat", "required": {"messages"}, "optional": {"model", "temperature"}},
    "embed": {"capability": "embed", "required": {"texts"}, "optional": {"dimension"}},
    "retrieve": {"capability": "retrieve", "required": {"query", "documents"}, "optional": {"top_k"}},
    "hybrid_search": {
        "capability": "hybrid.search",
        "required": {"query", "lexical_results", "vector_results"},
        "optional": {"lexical_weight", "vector_weight", "top_k"},
    },
    "rerank": {"capability": "rerank", "required": {"query", "documents"}, "optional": {"top_k"}},
    "chunk": {"capability": "chunk", "required": {"text", "max_chars"}, "optional": {"overlap_chars"}},
    "vector_store_query": {
        "capability": "vector_store.query",
        "required": {"query_vector", "items"},
        "optional": {"top_k"},
    },
    "vector_store_upsert": {"capability": "vector_store.upsert", "required": {"collection", "items"}, "optional": set()},
    "http_fetch": {"capability": "http.fetch", "required": {"url"}, "optional": {"method", "headers", "status_code", "response_body"}},
    "image_generate": {"capability": "image.generate", "required": {"prompt"}, "optional": {"size", "format"}},
    "audio_transcribe": {"capability": "audio.transcribe", "required": {"segments"}, "optional": {"language"}},
    "calendar_create_event": {
        "capability": "calendar.create_event",
        "required": {"title", "start_time", "end_time"},
        "optional": {"timezone"},
    },
    "slack_post_message": {"capability": "slack.post_message", "required": {"channel", "text"}, "optional": set()},
    "github_issue_create": {"capability": "github.issue_create", "required": {"repo", "title"}, "optional": {"body", "labels"}},
}

_PROVIDER_BACKED_TOOL_IDS: tuple[str, ...] = tuple(sorted(_PROVIDER_BACKED_TOOL_SPECS.keys()))


# R-E merge (M-R3: one implementation, one authority): this name was a
# field-identical duplicate of ``ProviderRegistryRecordV1``
# (provider_binding_v1.py). The V1 record is the canonical definition; this
# module keeps the public-name re-export for the frozen runtime API surface
# (x140/x141).
ProviderRegistryEntry = ProviderRegistryRecordV1


class ProviderBackedToolError(RuntimeError):
    def __init__(
        self,
        *,
        code: str,
        message: str,
        tool_id: str,
        provider_id: str,
        metadata: Mapping[str, Any] | None = None,
        severity: str = "error",
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.tool_id = tool_id
        self.provider_id = provider_id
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
class ProviderBackedToolExecutor:
    def execute(
        self,
        *,
        tool_id: str,
        provider_id: str,
        arguments: Mapping[str, Any],
        context: PersonaRuntimeContext,
        provider_entry: ProviderRegistryEntry | None,
    ) -> dict[str, Any]:
        _ = context
        if tool_id not in _PROVIDER_BACKED_TOOL_SPECS:
            return self._error_response(
                tool_id=tool_id,
                provider_name="",
                provider_version="",
                canonical_args=to_canonical_dict({"value": dict(arguments)})["value"],
                error=ProviderBackedToolError(
                    code="runtime.tool.unsupported_capability",
                    message=f"Unsupported provider-backed tool {tool_id!r}",
                    tool_id=tool_id,
                    provider_id=provider_id,
                ),
            )

        spec = _PROVIDER_BACKED_TOOL_SPECS[tool_id]
        capability = str(spec["capability"])
        canonical_args = to_canonical_dict({"value": dict(arguments)})["value"]

        try:
            if provider_entry is None:
                raise ProviderBackedToolError(
                    code="runtime.tool.provider_not_found",
                    message=f"Provider not found: {provider_id}",
                    tool_id=tool_id,
                    provider_id=provider_id,
                )
            if not provider_entry.enabled:
                raise ProviderBackedToolError(
                    code="runtime.tool.provider_disabled",
                    message=f"Provider is disabled: {provider_id}",
                    tool_id=tool_id,
                    provider_id=provider_id,
                )
            if capability not in provider_entry.capabilities:
                raise ProviderBackedToolError(
                    code="runtime.tool.capability_mismatch",
                    message=f"Provider {provider_id} does not support capability {capability!r}",
                    tool_id=tool_id,
                    provider_id=provider_id,
                    metadata={"required_capability": capability},
                )

            validated = self._validate_args(
                tool_id=tool_id,
                provider_id=provider_id,
                arguments=canonical_args,
                required=set(spec["required"]),
                optional=set(spec["optional"]),
            )
            handler = getattr(self, f"_tool_{tool_id}")
            output_payload, extra = handler(validated)

            provider_binding = self._binding_envelope(provider_entry=provider_entry, capability=capability)
            invocation_envelope = self._invocation_envelope(tool_id=tool_id, provider_id=provider_id, capability=capability)
            replay = {
                "tool_name": tool_id,
                "provider_name": provider_entry.provider_name,
                "provider_version": provider_entry.provider_version,
                "tool_input": validated,
                "tool_output": output_payload,
                "tool_error": None,
            }
            metadata = self._build_metadata(
                tool_id=tool_id,
                status="success",
                provider_binding=provider_binding,
                tool_invocation=invocation_envelope,
                extra=extra,
            )
            return {
                "execution_status": "success",
                "tool_name": tool_id,
                "provider_binding": provider_binding,
                "tool_invocation": invocation_envelope,
                "output_payload": output_payload,
                "output_metadata": metadata,
                "replay_metadata": replay,
                "replay_sealing_contract": replay,
            }
        except ProviderBackedToolError as exc:
            provider_name = provider_entry.provider_name if provider_entry is not None else ""
            provider_version = provider_entry.provider_version if provider_entry is not None else ""
            return self._error_response(
                tool_id=tool_id,
                provider_name=provider_name,
                provider_version=provider_version,
                canonical_args=canonical_args,
                error=exc,
            )

    def _error_response(
        self,
        *,
        tool_id: str,
        provider_name: str,
        provider_version: str,
        canonical_args: Mapping[str, Any],
        error: ProviderBackedToolError,
    ) -> dict[str, Any]:
        replay = {
            "tool_name": tool_id,
            "provider_name": provider_name,
            "provider_version": provider_version,
            "tool_input": canonical_args,
            "tool_output": None,
            "tool_error": {
                "code": error.code,
                "message": error.message,
                "metadata": to_canonical_dict({"value": dict(error.metadata)})["value"],
            },
        }
        return {
            "execution_status": "error",
            "tool_name": tool_id,
            "error": {
                "severity": error.severity,
                "code": error.code,
                "origin": "workspace_adapter",
                "message": error.message,
                "metadata": to_canonical_dict(
                    {
                        "value": {
                            "tool_id": tool_id,
                            "provider_id": error.provider_id,
                            **dict(error.metadata),
                        }
                    }
                )["value"],
            },
            "replay_metadata": replay,
            "replay_sealing_contract": replay,
        }

    def _binding_envelope(self, *, provider_entry: ProviderRegistryEntry, capability: str) -> dict[str, Any]:
        envelope: dict[str, Any] = {
            "provider_name": provider_entry.provider_name,
            "provider_version": provider_entry.provider_version,
            "capability": capability,
        }
        if provider_entry.provider_parameters:
            envelope["provider_parameters"] = to_canonical_dict({"value": dict(provider_entry.provider_parameters)})["value"]
        return to_canonical_dict({"value": envelope})["value"]

    def _invocation_envelope(self, *, tool_id: str, provider_id: str, capability: str) -> dict[str, Any]:
        return {
            "tool_name": tool_id,
            "provider_id": provider_id,
            "capability": capability,
            "contract_version": "1.0",
        }

    def _build_metadata(
        self,
        *,
        tool_id: str,
        status: str,
        provider_binding: Mapping[str, Any],
        tool_invocation: Mapping[str, Any],
        extra: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        base = {
            "tool_name": tool_id,
            "tool_version": "1.0",
            "invocation_id": f"provider-backed:{tool_id}",
            "invocation_timestamp": "deterministic",
            "input_schema_version": "1.0",
            "output_schema_version": "1.0",
            "execution_status": status,
            "replay_metadata_version": "1.0",
            "provider_binding": provider_binding,
            "tool_invocation": tool_invocation,
        }
        if extra:
            base.update(dict(extra))
        return to_canonical_dict({"value": base})["value"]

    def _validate_args(
        self,
        *,
        tool_id: str,
        provider_id: str,
        arguments: Mapping[str, Any],
        required: set[str],
        optional: set[str],
    ) -> dict[str, Any]:
        provided = set(arguments.keys())
        missing = sorted(required - provided)
        if missing:
            raise ProviderBackedToolError(
                code="runtime.tool.invalid_arguments",
                message=f"Missing required arguments: {', '.join(missing)}",
                tool_id=tool_id,
                provider_id=provider_id,
                metadata={"missing": missing},
            )

        allowed = required | optional
        undeclared = sorted(provided - allowed)
        if undeclared:
            raise ProviderBackedToolError(
                code="runtime.tool.invalid_arguments",
                message=f"Undeclared arguments: {', '.join(undeclared)}",
                tool_id=tool_id,
                provider_id=provider_id,
                metadata={"undeclared": undeclared},
            )
        return dict(arguments)

    def _as_str(self, *, tool_id: str, provider_id: str, field_name: str, value: Any) -> str:
        if isinstance(value, str):
            return value
        raise ProviderBackedToolError(
            code="runtime.tool.invalid_arguments",
            message=f"{field_name} must be a string",
            tool_id=tool_id,
            provider_id=provider_id,
            metadata={"field": field_name},
        )

    def _as_int(self, *, tool_id: str, provider_id: str, field_name: str, value: Any, minimum: int | None = None) -> int:
        if not isinstance(value, int) or isinstance(value, bool):
            raise ProviderBackedToolError(
                code="runtime.tool.invalid_arguments",
                message=f"{field_name} must be an integer",
                tool_id=tool_id,
                provider_id=provider_id,
                metadata={"field": field_name},
            )
        if minimum is not None and value < minimum:
            raise ProviderBackedToolError(
                code="runtime.tool.invalid_arguments",
                message=f"{field_name} must be >= {minimum}",
                tool_id=tool_id,
                provider_id=provider_id,
                metadata={"field": field_name, "minimum": minimum},
            )
        return value

    def _as_number(self, *, tool_id: str, provider_id: str, field_name: str, value: Any) -> float:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ProviderBackedToolError(
                code="runtime.tool.invalid_arguments",
                message=f"{field_name} must be numeric",
                tool_id=tool_id,
                provider_id=provider_id,
                metadata={"field": field_name},
            )
        return float(value)

    def _as_list(self, *, tool_id: str, provider_id: str, field_name: str, value: Any) -> list[Any]:
        if isinstance(value, list):
            return value
        raise ProviderBackedToolError(
            code="runtime.tool.invalid_arguments",
            message=f"{field_name} must be a list",
            tool_id=tool_id,
            provider_id=provider_id,
            metadata={"field": field_name},
        )

    def _tool_llm_generate(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        prompt = self._as_str(tool_id="llm_generate", provider_id="", field_name="prompt", value=args["prompt"])
        model = str(args.get("model", "default"))
        response = f"{prompt.strip()} :: generated"
        opaque = {"provider_payload": {"model": model, "tokens_used": min(8192, len(prompt) + 12)}}
        return {"text": response, "opaque_output": opaque}, {"model": model}

    def _tool_llm_chat(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        messages = self._as_list(tool_id="llm_chat", provider_id="", field_name="messages", value=args["messages"])
        normalized: list[dict[str, str]] = []
        for item in messages:
            if not isinstance(item, Mapping):
                raise ProviderBackedToolError(
                    code="runtime.tool.invalid_arguments",
                    message="messages items must be objects",
                    tool_id="llm_chat",
                    provider_id="",
                )
            role = self._as_str(tool_id="llm_chat", provider_id="", field_name="role", value=item.get("role", ""))
            content = self._as_str(tool_id="llm_chat", provider_id="", field_name="content", value=item.get("content", ""))
            normalized.append({"role": role, "content": content})
        transcript = "\n".join(f"{m['role']}:{m['content']}" for m in normalized)
        assistant = normalized[-1]["content"] if normalized else ""
        return {
            "assistant_message": f"echo:{assistant}",
            "conversation": normalized,
            "opaque_output": {"provider_payload": transcript},
        }, {"turn_count": len(normalized)}

    def _tool_embed(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        texts = self._as_list(tool_id="embed", provider_id="", field_name="texts", value=args["texts"])
        dimension = int(args.get("dimension", 4))
        if dimension < 1:
            raise ProviderBackedToolError(
                code="runtime.tool.invalid_arguments",
                message="dimension must be >= 1",
                tool_id="embed",
                provider_id="",
            )
        vectors = [self._deterministic_vector(self._as_str(tool_id="embed", provider_id="", field_name="text", value=t), dimension) for t in texts]
        return {"vectors": vectors, "dimension": dimension, "count": len(vectors)}, {"vector_order": "input"}

    def _tool_retrieve(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        query = self._as_str(tool_id="retrieve", provider_id="", field_name="query", value=args["query"])
        docs = self._as_list(tool_id="retrieve", provider_id="", field_name="documents", value=args["documents"])
        top_k = int(args.get("top_k", 5))
        ranked: list[dict[str, Any]] = []
        for item in docs:
            if not isinstance(item, Mapping):
                continue
            doc_id = self._as_str(tool_id="retrieve", provider_id="", field_name="id", value=item.get("id", ""))
            text = self._as_str(tool_id="retrieve", provider_id="", field_name="text", value=item.get("text", ""))
            score = self._lexical_score(query, text)
            ranked.append({"id": doc_id, "text": text, "score": score})
        ranked.sort(key=lambda x: (-float(x["score"]), str(x["id"])))
        output = [dict(item, rank=index + 1) for index, item in enumerate(ranked[: max(1, top_k)])]
        return {"results": output}, {"ranking": "score_desc_id_asc"}

    def _tool_hybrid_search(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        _ = self._as_str(tool_id="hybrid_search", provider_id="", field_name="query", value=args["query"])
        lexical = self._as_list(tool_id="hybrid_search", provider_id="", field_name="lexical_results", value=args["lexical_results"])
        vector = self._as_list(tool_id="hybrid_search", provider_id="", field_name="vector_results", value=args["vector_results"])
        lexical_weight = float(args.get("lexical_weight", 0.5))
        vector_weight = float(args.get("vector_weight", 0.5))
        top_k = int(args.get("top_k", 5))

        merged: dict[str, dict[str, Any]] = {}
        for item in lexical:
            if isinstance(item, Mapping) and isinstance(item.get("id"), str):
                key = str(item["id"])
                merged.setdefault(key, {"id": key, "lexical_score": 0.0, "vector_score": 0.0})
                merged[key]["lexical_score"] = float(item.get("score", 0.0))
        for item in vector:
            if isinstance(item, Mapping) and isinstance(item.get("id"), str):
                key = str(item["id"])
                merged.setdefault(key, {"id": key, "lexical_score": 0.0, "vector_score": 0.0})
                merged[key]["vector_score"] = float(item.get("score", 0.0))

        ranked = []
        for value in merged.values():
            combined = round((lexical_weight * value["lexical_score"]) + (vector_weight * value["vector_score"]), 6)
            ranked.append({**value, "combined_score": combined})
        ranked.sort(key=lambda x: (-float(x["combined_score"]), str(x["id"])))
        return {"results": ranked[: max(1, top_k)]}, {"ranking": "combined_desc_id_asc"}

    def _tool_rerank(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        query = self._as_str(tool_id="rerank", provider_id="", field_name="query", value=args["query"])
        docs = self._as_list(tool_id="rerank", provider_id="", field_name="documents", value=args["documents"])
        top_k = int(args.get("top_k", len(docs) if docs else 1))
        scored: list[dict[str, Any]] = []
        for item in docs:
            if not isinstance(item, Mapping):
                continue
            doc_id = self._as_str(tool_id="rerank", provider_id="", field_name="id", value=item.get("id", ""))
            text = self._as_str(tool_id="rerank", provider_id="", field_name="text", value=item.get("text", ""))
            score = round(self._lexical_score(query, text) + (1.0 / max(1, len(text))), 6)
            scored.append({"id": doc_id, "text": text, "score": score})
        scored.sort(key=lambda x: (-float(x["score"]), str(x["id"])))
        reranked = [dict(item, rank=index + 1) for index, item in enumerate(scored[: max(1, top_k)])]
        return {"results": reranked}, {"ranking": "score_desc_id_asc"}

    def _tool_chunk(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        text = self._as_str(tool_id="chunk", provider_id="", field_name="text", value=args["text"])
        max_chars = int(args["max_chars"])
        overlap_chars = int(args.get("overlap_chars", 0))
        if max_chars < 1 or overlap_chars < 0 or overlap_chars >= max_chars:
            raise ProviderBackedToolError(
                code="runtime.tool.invalid_arguments",
                message="Invalid chunk sizing parameters",
                tool_id="chunk",
                provider_id="",
            )
        chunks: list[dict[str, Any]] = []
        start = 0
        index = 0
        while start < len(text):
            end = min(len(text), start + max_chars)
            part = text[start:end]
            chunks.append({"index": index, "start": start, "end": end, "text": part})
            if end == len(text):
                break
            start = end - overlap_chars
            index += 1
        return {"chunks": chunks, "count": len(chunks)}, {"chunk_order": "index_asc"}

    def _tool_vector_store_query(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        query_vector_raw = self._as_list(tool_id="vector_store_query", provider_id="", field_name="query_vector", value=args["query_vector"])
        query_vector = [self._as_number(tool_id="vector_store_query", provider_id="", field_name="query_vector_item", value=v) for v in query_vector_raw]
        items = self._as_list(tool_id="vector_store_query", provider_id="", field_name="items", value=args["items"])
        top_k = int(args.get("top_k", 5))

        scored: list[dict[str, Any]] = []
        for item in items:
            if not isinstance(item, Mapping):
                continue
            item_id = self._as_str(tool_id="vector_store_query", provider_id="", field_name="id", value=item.get("id", ""))
            vec_raw = self._as_list(tool_id="vector_store_query", provider_id="", field_name="vector", value=item.get("vector", []))
            vector = [self._as_number(tool_id="vector_store_query", provider_id="", field_name="vector_item", value=v) for v in vec_raw]
            if len(vector) != len(query_vector):
                raise ProviderBackedToolError(
                    code="runtime.tool.invalid_arguments",
                    message="vector dimensions must match query_vector",
                    tool_id="vector_store_query",
                    provider_id="",
                )
            score = round(sum(a * b for a, b in zip(query_vector, vector)), 6)
            scored.append({"id": item_id, "score": score})
        scored.sort(key=lambda x: (-float(x["score"]), str(x["id"])))
        return {"results": scored[: max(1, top_k)]}, {"ranking": "score_desc_id_asc"}

    def _tool_vector_store_upsert(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        collection = self._as_str(tool_id="vector_store_upsert", provider_id="", field_name="collection", value=args["collection"])
        items = self._as_list(tool_id="vector_store_upsert", provider_id="", field_name="items", value=args["items"])
        ids: list[str] = []
        for item in items:
            if not isinstance(item, Mapping):
                raise ProviderBackedToolError(
                    code="runtime.tool.invalid_arguments",
                    message="items must contain objects",
                    tool_id="vector_store_upsert",
                    provider_id="",
                )
            ids.append(self._as_str(tool_id="vector_store_upsert", provider_id="", field_name="id", value=item.get("id", "")))
        ids_sorted = sorted(ids)
        return {
            "collection": collection,
            "upserted_count": len(ids_sorted),
            "upserted_ids": ids_sorted,
            "status": "ok",
        }, {"id_order": "lexical"}

    def _tool_http_fetch(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        url = self._as_str(tool_id="http_fetch", provider_id="", field_name="url", value=args["url"])
        method = str(args.get("method", "GET")).upper()
        headers_raw = args.get("headers", {})
        if not isinstance(headers_raw, Mapping):
            raise ProviderBackedToolError(
                code="runtime.tool.invalid_arguments",
                message="headers must be an object",
                tool_id="http_fetch",
                provider_id="",
            )
        headers = {str(k): str(v) for k, v in headers_raw.items()}
        status_code = int(args.get("status_code", 200))
        body = str(args.get("response_body", ""))
        if status_code != 200:
            raise ProviderBackedToolError(
                code="runtime.tool.http_error",
                message=f"HTTP status {status_code}",
                tool_id="http_fetch",
                provider_id="",
                metadata={"status_code": status_code},
            )
        return {
            "url": url,
            "method": method,
            "status_code": status_code,
            "headers": to_canonical_dict({"value": headers})["value"],
            "opaque_output": {"response_body": body},
        }, {"status_family": "2xx"}

    def _tool_image_generate(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        prompt = self._as_str(tool_id="image_generate", provider_id="", field_name="prompt", value=args["prompt"])
        size = str(args.get("size", "1024x1024"))
        fmt = str(args.get("format", "png"))
        image_id = hashlib.sha256(f"{prompt}|{size}|{fmt}".encode("utf-8")).hexdigest()[:16]
        return {
            "opaque_output": {
                "image_id": image_id,
                "asset_ref": f"image://{image_id}.{fmt}",
                "size": size,
            }
        }, {"format": fmt}

    def _tool_audio_transcribe(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        segments_raw = self._as_list(tool_id="audio_transcribe", provider_id="", field_name="segments", value=args["segments"])
        language = str(args.get("language", "en"))
        segments: list[dict[str, Any]] = []
        for item in segments_raw:
            if not isinstance(item, Mapping):
                raise ProviderBackedToolError(
                    code="runtime.tool.invalid_arguments",
                    message="segments items must be objects",
                    tool_id="audio_transcribe",
                    provider_id="",
                )
            start_ms = int(item.get("start_ms", 0))
            end_ms = int(item.get("end_ms", 0))
            text = self._as_str(tool_id="audio_transcribe", provider_id="", field_name="text", value=item.get("text", ""))
            segments.append({"start_ms": start_ms, "end_ms": end_ms, "text": text})
        segments.sort(key=lambda x: (int(x["start_ms"]), int(x["end_ms"]), str(x["text"])))
        transcript = " ".join(str(item["text"]) for item in segments).strip()
        return {"language": language, "segments": segments, "transcript": transcript}, {"segment_order": "start_ms_asc"}

    def _tool_calendar_create_event(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        title = self._as_str(tool_id="calendar_create_event", provider_id="", field_name="title", value=args["title"])
        start_time = self._as_str(tool_id="calendar_create_event", provider_id="", field_name="start_time", value=args["start_time"])
        end_time = self._as_str(tool_id="calendar_create_event", provider_id="", field_name="end_time", value=args["end_time"])
        timezone = str(args.get("timezone", "UTC"))
        self._parse_datetime(start_time, tool_id="calendar_create_event")
        self._parse_datetime(end_time, tool_id="calendar_create_event")
        event_token = hashlib.sha256(f"{title}|{start_time}|{end_time}|{timezone}".encode("utf-8")).hexdigest()[:12]
        return {
            "event_id": f"evt_{event_token}",
            "title": title,
            "start_time": start_time,
            "end_time": end_time,
            "timezone": timezone,
            "status": "created",
        }, {"event_metadata_version": "1"}

    def _tool_slack_post_message(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        channel = self._as_str(tool_id="slack_post_message", provider_id="", field_name="channel", value=args["channel"])
        text = self._as_str(tool_id="slack_post_message", provider_id="", field_name="text", value=args["text"])
        message_token = hashlib.sha256(f"{channel}|{text}".encode("utf-8")).hexdigest()[:10]
        return {
            "channel": channel,
            "message_id": f"msg_{message_token}",
            "status": "posted",
        }, {"confirmation": "deterministic"}

    def _tool_github_issue_create(self, args: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        repo = self._as_str(tool_id="github_issue_create", provider_id="", field_name="repo", value=args["repo"])
        title = self._as_str(tool_id="github_issue_create", provider_id="", field_name="title", value=args["title"])
        body = str(args.get("body", ""))
        labels_raw = args.get("labels", [])
        if not isinstance(labels_raw, list) or not all(isinstance(item, str) for item in labels_raw):
            raise ProviderBackedToolError(
                code="runtime.tool.invalid_arguments",
                message="labels must be a list of strings",
                tool_id="github_issue_create",
                provider_id="",
            )
        labels = sorted(set(labels_raw))
        token = hashlib.sha256(f"{repo}|{title}|{body}|{','.join(labels)}".encode("utf-8")).hexdigest()
        number = int(token[:6], 16) % 100000
        return {
            "repo": repo,
            "issue_number": number,
            "title": title,
            "labels": labels,
            "status": "created",
        }, {"issue_fingerprint": token[:12]}

    def _deterministic_vector(self, text: str, dimension: int) -> list[float]:
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        values: list[float] = []
        for idx in range(dimension):
            raw = digest[idx % len(digest)]
            values.append(round(raw / 255.0, 6))
        return values

    def _lexical_score(self, query: str, text: str) -> float:
        q_terms = [item for item in query.lower().split() if item]
        if not q_terms:
            return 0.0
        haystack = text.lower()
        hits = sum(1 for term in q_terms if term in haystack)
        return round(hits / float(len(q_terms)), 6)

    def _parse_datetime(self, value: str, *, tool_id: str) -> datetime:
        try:
            return datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError as exc:
            raise ProviderBackedToolError(
                code="runtime.tool.invalid_arguments",
                message=f"Invalid datetime format for {tool_id}",
                tool_id=tool_id,
                provider_id="",
            ) from exc


@dataclass(slots=True)
class ProviderBackedWorkspaceAdapter:
    registry: dict[str, ProviderRegistryEntry] = field(default_factory=dict)
    executor: ProviderBackedToolExecutor = field(default_factory=ProviderBackedToolExecutor)

    def __post_init__(self) -> None:
        if self.registry:
            return
        all_capabilities = tuple(sorted({str(spec["capability"]) for spec in _PROVIDER_BACKED_TOOL_SPECS.values()}))
        self.registry = {
            "provider.default": ProviderRegistryEntry(
                provider_id="provider.default",
                provider_name="Provider Default",
                provider_version="1.0.0",
                capabilities=all_capabilities,
                enabled=True,
                provider_parameters={"region": "global"},
            ),
            "provider.disabled": ProviderRegistryEntry(
                provider_id="provider.disabled",
                provider_name="Provider Disabled",
                provider_version="1.0.0",
                capabilities=all_capabilities,
                enabled=False,
            ),
            "provider.embedding-only": ProviderRegistryEntry(
                provider_id="provider.embedding-only",
                provider_name="Provider EmbeddingOnly",
                provider_version="1.0.0",
                capabilities=("embed",),
                enabled=True,
            ),
        }

    def execute_tool(
        self,
        *,
        tool_id: str,
        provider_id: str,
        arguments: Mapping[str, Any],
        context: PersonaRuntimeContext,
    ) -> Any:
        entry = self.registry.get(provider_id)
        return self.executor.execute(
            tool_id=tool_id,
            provider_id=provider_id,
            arguments=arguments,
            context=context,
            provider_entry=entry,
        )

    def discover_provider(self, provider_id: str, *, context: PersonaRuntimeContext) -> Mapping[str, Any] | None:
        _ = context
        entry = self.registry.get(provider_id)
        if entry is None:
            return None
        return {
            "supported_tools": list(_PROVIDER_BACKED_TOOL_IDS),
            "supported_models": ["default-model"],
            "supports_streaming": True,
            "supports_structured_output": True,
            "metadata": {
                "provider_name": entry.provider_name,
                "provider_version": entry.provider_version,
                "enabled": entry.enabled,
                "capabilities": list(entry.capabilities),
                "provider_parameters": to_canonical_dict({"value": dict(entry.provider_parameters)})["value"],
            },
        }


__all__ = [
    "ProviderBackedToolError",
    "ProviderBackedToolExecutor",
    "ProviderBackedWorkspaceAdapter",
    "ProviderRegistryEntry",
]
