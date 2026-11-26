from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlparse

from chord.cli_helpers.linting import lint_chord_source
from chord.ir.builder import IRBuilder
from chord.parser.ast import parse_chord_text
from chorais.memory.adapter import MemoryAdapter
from chorais.memory.models import EmbeddingVector, MemoryEntry, MemoryWriteEntry, ScoredEntry
from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.provider.backend.interface import ProviderBackend
from chorais.providers.models import ProviderBackendCapabilities, ProviderRequest, ProviderResponse
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.execution_engine import ExecutionEngine
from chorais.runtime.runtime_classes import to_canonical_dict
from chorais.runtime.scena_executor import execute_scena
from chorais.safety.registry import SafetyRegistry
from chorais.scena.registry import ScenaRegistry


class ScenaIntegrationError(RuntimeError):
    """Typed integration failure for CLI/LSP execution surfaces."""


class ScenaIntegrationNotFoundError(ScenaIntegrationError):
    """Raised when requested run_id/snapshot_id is unavailable."""


class ChordValidationTransportError(ScenaIntegrationError):
    """Raised when chord validation transport inputs are malformed/unreadable."""


class _IntegrationProviderBackend(ProviderBackend):
    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name or "model.integration",
            output_text=f"integration:{request.signal.text}",
            raw_output={"ok": True},
            latency_ms=1.0,
            metadata={"source": "integration"},
        )

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities()


class _IntegrationMemoryBackend(MemoryAdapter):
    def retrieve(self, query: str, context: Any) -> list[ScoredEntry]:
        del query, context
        return []

    def embed(self, text: str, context: Any) -> EmbeddingVector:
        del text, context
        return EmbeddingVector((0.0,))

    def write(self, entry: MemoryEntry | MemoryWriteEntry, context: Any) -> None:
        del entry, context
        return None


def build_integration_hub(
    *,
    default_governance_schema_version: str | None = None,
) -> RuntimeRegistryHub:
    providers = ProviderRegistry()
    providers.register_backend("provider.integration", _IntegrationProviderBackend(), identity_version="1.0")

    memory = MemoryRegistry()
    memory.register("default", _IntegrationMemoryBackend(), identity_version="1.0")

    return RuntimeRegistryHub(
        providers=providers,
        memory=memory,
        safety=SafetyRegistry(),
        scenas=ScenaRegistry(),
        default_governance_schema_version=default_governance_schema_version,
    )


def parse_scena_input(scena_spec_or_run_id: str) -> tuple[str | dict[str, Any], str]:
    candidate = Path(scena_spec_or_run_id)
    if candidate.exists() and candidate.is_file():
        try:
            spec = json.loads(candidate.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ScenaIntegrationError(f"unable to read scena spec JSON: {exc}") from exc
        if not isinstance(spec, dict):
            raise ScenaIntegrationError("scena spec file must contain a JSON object")
        return spec, "spec"
    return scena_spec_or_run_id, "run_id"


def format_scena_execution_payload(result: Any) -> dict[str, Any]:
    payload = to_canonical_dict(result)
    if not isinstance(payload, dict):
        raise ScenaIntegrationError("execution payload is malformed")

    node_results = payload.get("node_results", {})
    node_result_payloads = node_results if isinstance(node_results, dict) else {}
    provenance_chain = payload.get("provenance_chain", {})
    diagnostics = payload.get("diagnostics", [])

    snapshot_ids = sorted(
        set(
            [
                str(payload.get("provenance_summary", {}).get("scena_start_snapshot_id", "")),
                str(payload.get("provenance_summary", {}).get("scena_end_snapshot_id", "")),
            ]
            + [
                str(item)
                for item in (provenance_chain.get("snapshot_index", {}) if isinstance(provenance_chain, dict) else {}).keys()
            ]
        )
        - {""}
    )

    return {
        "scena_result": {
            "run_id": str(payload.get("run_id", "")),
            "status": str(payload.get("status", "")),
            "outputs": payload.get("outputs", {}),
            "node_results": node_result_payloads,
        },
        "provenance_chain": provenance_chain,
        "diagnostics": diagnostics,
        "snapshot_ids": snapshot_ids,
    }


def execute_scena_transport(
    scena_spec_or_run_id: str | dict[str, Any],
    *,
    hub: RuntimeRegistryHub,
    initial_context: Any | None = None,
) -> dict[str, Any]:
    if isinstance(scena_spec_or_run_id, str):
        run_id = scena_spec_or_run_id.strip()
        if not run_id:
            raise ScenaIntegrationError("run_id must be a non-empty string")
        get_scena = getattr(hub, "get_scena", None)
        if callable(get_scena):
            try:
                get_scena(run_id)
            except Exception as exc:
                raise ScenaIntegrationNotFoundError(f"unknown run_id '{run_id}'") from exc

    result = execute_scena(scena_spec_or_run_id, hub=hub, initial_context=initial_context)
    payload = format_scena_execution_payload(result)
    try:
        json.dumps(payload, sort_keys=True, separators=(",", ":"))
    except TypeError as exc:
        raise ScenaIntegrationError("execution transport payload is not JSON-serializable") from exc
    return payload


def _uri_to_path(uri: str) -> Path:
    parsed = urlparse(uri)
    if parsed.scheme != "file":
        raise ChordValidationTransportError("only file:// URIs are supported")
    return Path(unquote(parsed.path))


def _load_chord_source(*, file_path: str | None = None, uri: str | None = None, text: str | None = None) -> tuple[str, str | None]:
    if text is not None:
        return text, uri or file_path
    if file_path:
        path = Path(file_path)
    elif uri:
        path = _uri_to_path(uri)
    else:
        raise ChordValidationTransportError("either text+uri or file_path must be provided")
    try:
        return path.read_text(encoding="utf-8"), str(path)
    except OSError as exc:
        raise ChordValidationTransportError(f"unable to read chord source: {exc}") from exc


def _surface_inventory(source: str, *, filename: str | None = None) -> dict[str, int] | None:
    try:
        ast = parse_chord_text(source, filename=filename)
        file_ir = IRBuilder().build_file_ir(ast)
    except Exception:
        return None
    return {
        "persona": len(file_ir.personas),
        "cluster": len(file_ir.clusters),
        "assembly": len(file_ir.assemblies),
        "chorus": len(file_ir.choruses),
        "scena": len(file_ir.scenas),
    }


def validate_chord_transport(
    *,
    surface: str,
    file_path: str | None = None,
    uri: str | None = None,
    text: str | None = None,
) -> dict[str, Any]:
    source, filename = _load_chord_source(file_path=file_path, uri=uri, text=text)
    validation = lint_chord_source(source, filename=filename)
    inventory = _surface_inventory(source, filename=filename)

    requested = surface.strip().lower()
    allowed_surfaces = {"persona", "cluster", "assembly", "chorus", "scena", "file"}
    if requested not in allowed_surfaces:
        raise ChordValidationTransportError(f"unsupported chord validation surface '{surface}'")

    if requested != "file":
        if inventory is None:
            raise ChordValidationTransportError("source is malformed and cannot be surface-identified")

    payload = {
        "surface": requested,
        "runtime_validation": validation,
        "surface_inventory": inventory or {},
        "source": {
            "uri": uri,
            "file_path": file_path,
            "filename": filename,
        },
    }
    try:
        json.dumps(payload, sort_keys=True, separators=(",", ":"))
    except TypeError as exc:
        raise ChordValidationTransportError("validation payload is not JSON-serializable") from exc
    return payload


def render_payload(payload: dict[str, Any], *, pretty: bool, as_json: bool) -> str:
    if as_json:
        return json.dumps(payload, sort_keys=True, indent=2)
    if pretty:
        return json.dumps(payload, sort_keys=True, indent=2)
    return json.dumps(payload, sort_keys=True)


__all__ = [
    "ChordValidationTransportError",
    "ScenaIntegrationError",
    "ScenaIntegrationNotFoundError",
    "build_integration_hub",
    "execute_scena_transport",
    "format_scena_execution_payload",
    "parse_scena_input",
    "render_payload",
    "validate_chord_transport",
]
