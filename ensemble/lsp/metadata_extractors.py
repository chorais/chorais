from __future__ import annotations

import re
from typing import Any

from chorais.runtime.runtime_classes import to_canonical_dict

from .positions import make_range

_DECLARATION_PATTERN = re.compile(
    r"^\s*(profile|posture|assembly|chorus\s*>|scena\s*>)\s+([A-Za-z_][A-Za-z0-9_]*)@([0-9A-Za-z_.-]+)"
)
_STAGE_PATTERN = re.compile(r"^\s*stage\s+([A-Za-z_][A-Za-z0-9_]*)")


def extract_document_symbols(source: str, artifacts: Any) -> list[dict[str, Any]]:
    """Extract deterministic document symbols for declarations and stages."""

    lines = source.splitlines()
    symbols: list[dict[str, Any]] = []

    for idx, line in enumerate(lines):
        decl = _DECLARATION_PATTERN.search(line)
        if decl:
            raw_kind = decl.group(1)
            name = decl.group(2)
            version = decl.group(3)
            label_kind = "chorus" if raw_kind == "chorus >" else "scena" if raw_kind == "scena >" else raw_kind
            start = decl.start(2)
            end = start + len(name)
            symbols.append(
                {
                    "name": f"{label_kind}:{name}@{version}",
                    "kind": 5,
                    "range": make_range(idx, start, end),
                    "selectionRange": make_range(idx, start, end),
                }
            )

        stage = _STAGE_PATTERN.search(line)
        if stage:
            stage_name = stage.group(1)
            start = stage.start(1)
            end = start + len(stage_name)
            symbols.append(
                {
                    "name": f"stage:{stage_name}",
                    "kind": 12,
                    "range": make_range(idx, start, end),
                    "selectionRange": make_range(idx, start, end),
                }
            )

    symbols.sort(
        key=lambda item: (
            int(item["range"]["start"]["line"]),
            int(item["range"]["start"]["character"]),
            str(item["name"]),
        )
    )
    return symbols


def workspace_symbols_from_assets(
    *,
    provider_ids: tuple[str, ...],
    persona_ids: tuple[str, ...],
    template_ids: tuple[str, ...],
    macro_ids: tuple[str, ...],
    workspace_provider_ids: tuple[str, ...] = (),
    workspace_persona_ids: tuple[str, ...] = (),
    workspace_pipe_names: tuple[str, ...] = (),
    workspace_template_ids: tuple[str, ...] = (),
    workspace_assembly_ids: tuple[str, ...] = (),
    query: str | None = None,
) -> list[dict[str, Any]]:
    """Build deterministic workspace symbols for X.10 assets."""

    raw: list[tuple[str, str, int]] = []
    raw.extend((f"provider:{item}", "x10-provider", 5) for item in provider_ids)
    raw.extend((f"persona:{item}", "x10-persona", 5) for item in persona_ids)
    raw.extend((f"scena-template:{item}", "x10-template", 5) for item in template_ids)
    raw.extend((f"scena-macro:{item}", "x10-macro", 5) for item in macro_ids)
    raw.extend((f"workspace-provider:{item}", "workspace-provider", 5) for item in workspace_provider_ids)
    raw.extend((f"workspace-persona:{item}", "workspace-persona", 5) for item in workspace_persona_ids)
    raw.extend((f"workspace-pipe:{item}", "workspace-pipe", 5) for item in workspace_pipe_names)
    raw.extend((f"workspace-template:{item}", "workspace-template", 5) for item in workspace_template_ids)
    raw.extend((f"workspace-assembly:{item}", "workspace-assembly", 5) for item in workspace_assembly_ids)

    query_text = (query or "").strip().lower()
    filtered = []
    for name, container, kind in raw:
        if query_text and query_text not in name.lower():
            continue
        filtered.append({"name": name, "kind": kind, "containerName": container})

    filtered.sort(key=lambda item: (str(item["containerName"]), str(item["name"])))
    return filtered


def hover_payload_for_word(word: str, artifacts: Any) -> dict[str, Any] | None:
    """Build deterministic hover payload using AST/IR/scena metadata."""

    file_ir = artifacts.file_ir
    effective_ir = artifacts.effective_ir

    if word in file_ir.scenas:
        scena = file_ir.scenas[word]
        return {
            "kind": "markdown",
            "value": (
                f"**Scena** `{scena.name}@{scena.version}`\n\n"
                f"Stages: {len(scena.stages)}\n"
                f"Entry Stage: {scena.entry_stage}"
            ),
        }

    if word in file_ir.choruses:
        chorus = file_ir.choruses[word]
        return {
            "kind": "markdown",
            "value": f"**Chorus** `{chorus.name}@{chorus.version}`\n\nAssemblies: {len(chorus.assemblies)}",
        }

    for stage in sorted(effective_ir.stages.values(), key=lambda item: (item.source_order, item.name, item.id)):
        if stage.name == word:
            governance = to_canonical_dict(stage.governance).get("metadata", {}) if stage.governance else {}
            return {
                "kind": "markdown",
                "value": (
                    f"**Stage** `{stage.name}`\n\n"
                    f"Stage ID: `{stage.id}`\n"
                    f"Transitions: {len(stage.transitions)}\n"
                    f"Governance Metadata Keys: {sorted(governance.keys())}"
                ),
            }

    return None
