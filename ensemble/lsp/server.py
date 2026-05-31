from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from chord.cli_helpers.formatter import format_chord_source
from chord.cli_helpers.pipeline import build_pipeline_artifacts
from ensemble.lsp.hub_snapshot import build_ecosystem_hub_snapshot

from .completion_provider import build_completion_items
from .diagnostics_adapter import diagnostics_from_source
from .document_store import DocumentStore
from .metadata_extractors import (
    extract_document_symbols,
    hover_payload_for_word,
    workspace_symbols_from_assets,
)
from .positions import word_at_position
from .resolvers import code_actions_for_document, find_definitions
from .syntax_tokeniser import tokenize_source


@dataclass(frozen=True)
class _AssetIndices:
    providers: tuple[str, ...]
    personas: tuple[str, ...]
    templates: tuple[str, ...]
    macros: tuple[str, ...]
    workspace_personas: tuple[str, ...]
    workspace_providers: tuple[str, ...]
    workspace_pipes: tuple[str, ...]
    workspace_templates: tuple[str, ...]
    workspace_assemblies: tuple[str, ...]


class ChoraisLSPServer:
    """Deterministic additive LSP server for Chord/Chorais (X.10.5)."""

    def __init__(self, *, workspace_roots: list[str] | None = None) -> None:
        self._documents = DocumentStore()
        self._assets = self._load_asset_indices(workspace_roots=workspace_roots)

    @staticmethod
    def _load_asset_indices(*, workspace_roots: list[str] | None = None) -> _AssetIndices:
        snapshot = build_ecosystem_hub_snapshot(workspace_roots=workspace_roots)

        return _AssetIndices(
            providers=snapshot.providers,
            personas=snapshot.personas,
            templates=snapshot.templates,
            macros=snapshot.macros,
            workspace_personas=snapshot.workspace_personas,
            workspace_providers=snapshot.workspace_providers,
            workspace_pipes=snapshot.workspace_pipes,
            workspace_templates=snapshot.workspace_templates,
            workspace_assemblies=snapshot.workspace_assemblies,
        )

    def did_open(self, uri: str, text: str, *, version: int = 1) -> None:
        self._documents.open(uri, text, version=version)

    def did_change(self, uri: str, text: str, *, version: int | None = None) -> None:
        self._documents.update(uri, text, version=version)

    def tokenize(self, uri: str) -> list[dict[str, object]]:
        source = self._documents.get(uri).text
        return tokenize_source(source)

    def diagnostics(self, uri: str) -> list[dict[str, object]]:
        doc = self._documents.get(uri)
        return diagnostics_from_source(doc.text, filename=uri)

    def hover(self, uri: str, *, line: int, character: int) -> dict[str, object] | None:
        doc = self._documents.get(uri)
        word = word_at_position(doc.text, line, character)
        if not word:
            return None

        artifacts = build_pipeline_artifacts(doc.text, filename=uri)
        payload = hover_payload_for_word(word, artifacts)
        if payload is None:
            return None

        return {"contents": payload}

    def definition(self, uri: str, *, line: int, character: int) -> list[dict[str, Any]]:
        doc = self._documents.get(uri)
        return find_definitions(doc.text, line=line, character=character, uri=uri)

    def code_actions(self, uri: str) -> list[dict[str, Any]]:
        diagnostics = self.diagnostics(uri)
        return code_actions_for_document(diagnostics)

    def formatting(self, uri: str) -> str:
        doc = self._documents.get(uri)
        return format_chord_source(doc.text, filename=uri)

    def document_symbols(self, uri: str) -> list[dict[str, Any]]:
        doc = self._documents.get(uri)
        artifacts = build_pipeline_artifacts(doc.text, filename=uri)
        return extract_document_symbols(doc.text, artifacts)

    def workspace_symbols(self, query: str | None = None) -> list[dict[str, Any]]:
        return workspace_symbols_from_assets(
            provider_ids=self._assets.providers,
            persona_ids=self._assets.personas,
            template_ids=self._assets.templates,
            macro_ids=self._assets.macros,
            workspace_provider_ids=self._assets.workspace_providers,
            workspace_persona_ids=self._assets.workspace_personas,
            workspace_pipe_names=self._assets.workspace_pipes,
            workspace_template_ids=self._assets.workspace_templates,
            workspace_assembly_ids=self._assets.workspace_assemblies,
            query=query,
        )

    def completions(self, uri: str, *, line: int, character: int) -> list[dict[str, Any]]:
        doc = self._documents.get(uri)
        return build_completion_items(
            doc.text,
            line=line,
            character=character,
            provider_ids=tuple(sorted(set(self._assets.providers + self._assets.workspace_providers))),
            persona_ids=tuple(sorted(set(self._assets.personas + self._assets.workspace_personas))),
            template_ids=tuple(sorted(set(self._assets.templates + self._assets.workspace_templates))),
        )

    def handle_request(self, method: str, params: dict[str, Any]) -> Any:
        """Simple request dispatcher for deterministic LSP-style handlers."""

        method_map = {
            "textDocument/didOpen": self._handle_did_open,
            "textDocument/didChange": self._handle_did_change,
            "textDocument/semanticTokens/full": self._handle_tokens,
            "textDocument/diagnostic": self._handle_diagnostics,
            "textDocument/hover": self._handle_hover,
            "textDocument/definition": self._handle_definition,
            "textDocument/codeAction": self._handle_code_actions,
            "textDocument/formatting": self._handle_formatting,
            "textDocument/documentSymbol": self._handle_document_symbols,
            "workspace/symbol": self._handle_workspace_symbols,
            "textDocument/completion": self._handle_completions,
        }

        handler = method_map.get(method)
        if handler is None:
            raise ValueError(f"unsupported method: {method}")
        return handler(params)

    def _handle_did_open(self, params: dict[str, Any]) -> None:
        uri = str(params.get("uri", ""))
        text = str(params.get("text", ""))
        version_raw = params.get("version", 1)
        version = version_raw if isinstance(version_raw, int) else 1
        self.did_open(uri, text, version=version)
        return None

    def _handle_did_change(self, params: dict[str, Any]) -> None:
        uri = str(params.get("uri", ""))
        text = str(params.get("text", ""))
        version_raw = params.get("version")
        version = version_raw if isinstance(version_raw, int) else None
        self.did_change(uri, text, version=version)
        return None

    def _handle_tokens(self, params: dict[str, Any]) -> dict[str, Any]:
        uri = str(params.get("uri", ""))
        return {"data": self.tokenize(uri)}

    def _handle_diagnostics(self, params: dict[str, Any]) -> dict[str, Any]:
        uri = str(params.get("uri", ""))
        return {"items": self.diagnostics(uri)}

    def _handle_hover(self, params: dict[str, Any]) -> dict[str, Any] | None:
        uri = str(params.get("uri", ""))
        line_raw = params.get("line", 0)
        character_raw = params.get("character", 0)
        line = line_raw if isinstance(line_raw, int) else 0
        character = character_raw if isinstance(character_raw, int) else 0
        return self.hover(uri, line=line, character=character)

    def _handle_definition(self, params: dict[str, Any]) -> list[dict[str, Any]]:
        uri = str(params.get("uri", ""))
        line_raw = params.get("line", 0)
        character_raw = params.get("character", 0)
        line = line_raw if isinstance(line_raw, int) else 0
        character = character_raw if isinstance(character_raw, int) else 0
        return self.definition(uri, line=line, character=character)

    def _handle_code_actions(self, params: dict[str, Any]) -> list[dict[str, Any]]:
        uri = str(params.get("uri", ""))
        return self.code_actions(uri)

    def _handle_formatting(self, params: dict[str, Any]) -> dict[str, Any]:
        uri = str(params.get("uri", ""))
        return {"text": self.formatting(uri)}

    def _handle_document_symbols(self, params: dict[str, Any]) -> list[dict[str, Any]]:
        uri = str(params.get("uri", ""))
        return self.document_symbols(uri)

    def _handle_workspace_symbols(self, params: dict[str, Any]) -> list[dict[str, Any]]:
        query_raw = params.get("query")
        query = str(query_raw) if query_raw is not None else None
        return self.workspace_symbols(query=query)

    def _handle_completions(self, params: dict[str, Any]) -> list[dict[str, Any]]:
        uri = str(params.get("uri", ""))
        line_raw = params.get("line", 0)
        character_raw = params.get("character", 0)
        line = line_raw if isinstance(line_raw, int) else 0
        character = character_raw if isinstance(character_raw, int) else 0
        return self.completions(uri, line=line, character=character)
