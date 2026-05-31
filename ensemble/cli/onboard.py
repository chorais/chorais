from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Iterable

from chord.bootstrap.run_chord import run_chord_source
from chord.cli_helpers import (
    build_pipeline_artifacts,
    build_scena_transition_graph_text,
    format_chord_source,
    lint_chord_source,
)
from chorais.runtime.runtime_classes import to_canonical_dict

_REPO_ROOT = Path(__file__).resolve().parents[2]
_ASSET_ROOT = _REPO_ROOT / "ensemble" / "onboarding"

_ONBOARDING_EXAMPLES: tuple[tuple[str, str, str], ...] = (
    (
        "example1_basic",
        "Language Basics",
        "ensemble/onboarding/examples/example1_basic/input.chord",
    ),
    (
        "example2_provider_persona",
        "Provider + Persona Workflow",
        "ensemble/onboarding/examples/example2_provider_persona/input.chord",
    ),
    (
        "example3_scena_library",
        "Scena Library Workflow",
        "ensemble/onboarding/examples/example3_scena_library/input.chord",
    ),
)


def run_onboarding(*, example: str | None = None, show_commands: bool = False) -> str:
    selected = _resolve_example(example)
    source_path = _REPO_ROOT / selected[2]
    source = source_path.read_text(encoding="utf-8")

    lines: list[str] = []
    lines.append("=== Chorais First-Run Onboarding (X.10.8) ===")
    lines.append("")

    lines.extend(_asset_lines("intro.txt"))
    lines.append("")
    lines.extend(_asset_lines("pipeline_overview.txt"))
    lines.append("")
    lines.extend(_asset_lines("providers_personas.txt"))
    lines.append("")
    lines.extend(_asset_lines("scena_library.txt"))
    lines.append("")
    lines.extend(_asset_lines("cli_walkthrough.txt"))
    lines.append("")
    lines.extend(_asset_lines("lsp_walkthrough.txt"))
    lines.append("")

    lines.append("Curated onboarding examples:")
    for example_id, title, rel_path in _ONBOARDING_EXAMPLES:
        lines.append(f"- {example_id}: {title} ({rel_path})")
    lines.append("")

    lines.append(f"Selected example: {selected[0]} ({selected[1]})")
    lines.append(f"Selected source: {selected[2]}")

    if show_commands:
        lines.append("")
        lines.append("Walkthrough commands:")
        for command in _walkthrough_commands(selected[0], selected[2]):
            lines.append(f"- {command}")

    lines.append("")
    lines.extend(_build_walkthrough_summary(source=source, source_label=selected[2]))

    lines.append("")
    lines.append("Docs site navigation:")
    lines.append("- Example Gallery: /x10/example-gallery/")
    lines.append("- Onboarding Overview: /x10/chord-onboarding/")
    lines.append("- CLI Guide: /x10/chord-onboarding-cli/")
    lines.append("- Examples Guide: /x10/chord-onboarding-examples/")
    lines.append("- LSP Setup: /x10/chord-onboarding-lsp/")
    lines.append("- Ecosystem Overview: /x10/chord-onboarding-ecosystem-overview/")

    return "\n".join(lines) + "\n"


def _build_walkthrough_summary(*, source: str, source_label: str) -> list[str]:
    fmt_output = format_chord_source(source, filename=source_label)
    lint_payload = lint_chord_source(source, filename=source_label)
    artifacts_a = build_pipeline_artifacts(source, filename=f"{source_label}#pass-a")
    artifacts_b = build_pipeline_artifacts(source, filename=f"{source_label}#pass-b")
    runtime_a = to_canonical_dict(run_chord_source(source, filename=f"{source_label}#runtime-a"))
    runtime_b = to_canonical_dict(run_chord_source(source, filename=f"{source_label}#runtime-b"))

    canonical_a = to_canonical_dict(artifacts_a.canonical_scena)
    canonical_b = to_canonical_dict(artifacts_b.canonical_scena)

    canonical_digest_a = _digest(canonical_a)
    canonical_digest_b = _digest(canonical_b)
    runtime_digest_a = _digest(runtime_a)
    runtime_digest_b = _digest(runtime_b)

    graph_text = build_scena_transition_graph_text(artifacts_a.effective_ir).strip()

    lines: list[str] = []
    lines.append("Interactive walkthrough summary (text-only):")
    lines.append(f"- fmt chars: {len(fmt_output)}")
    lines.append(f"- lint status: {lint_payload.get('status', 'unknown')}")
    lines.append(f"- explain sections: ast, ir, effective_ir, scena, canonical_scena")
    lines.append("- graph transitions:")
    lines.extend(f"  {line}" for line in graph_text.splitlines())
    lines.append(f"- canonical digest run A: {canonical_digest_a}")
    lines.append(f"- canonical digest run B: {canonical_digest_b}")
    lines.append(f"- runtime digest run A: {runtime_digest_a}")
    lines.append(f"- runtime digest run B: {runtime_digest_b}")
    lines.append(f"- deterministic canonicalisation: {str(canonical_digest_a == canonical_digest_b).lower()}")
    lines.append(f"- deterministic runtime result: {str(runtime_digest_a == runtime_digest_b).lower()}")
    return lines


def _resolve_example(example: str | None) -> tuple[str, str, str]:
    if example is None:
        return _ONBOARDING_EXAMPLES[0]

    for item in _ONBOARDING_EXAMPLES:
        if item[0] == example:
            return item

    supported = ", ".join(name for name, _title, _path in _ONBOARDING_EXAMPLES)
    raise ValueError(f"unknown onboarding example '{example}'. expected one of: {supported}")


def _walkthrough_commands(example_id: str, source_path: str) -> Iterable[str]:
    return (
        f"ensemble onboard --example {example_id}",
        f"chord fmt {source_path}",
        f"chord lint {source_path}",
        f"chord explain {source_path}",
        f"chord graph {source_path}",
    )


def _asset_lines(name: str) -> list[str]:
    return (_ASSET_ROOT / name).read_text(encoding="utf-8").strip().splitlines()


def _digest(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()
