"""RC-WS5A Option C — Instrument 2 Phase A baseline runner.

Executes the ten affected shipped examples through the ordinary documented CLI
(no plugin posture) and records the actual failure identity of each.

Per AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-PRODUCTION-CONFORMANCE-REGRESSION-FIXTURE-AUTHORITY-01
Phase A: "Execute the affected examples through the ordinary CLI. Record actual
failures." Read-only with respect to product source; evidence-only.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[5]
EVIDENCE = Path(__file__).resolve().parent
CLI = [str(REPO / ".venv" / "bin" / "python"), "-m", "chorais.cli.main"]
BRIDGE_ENV = "CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"

# RC-TST-AC01 inventory — the ten examples corrected by MVP-R2.
EXAMPLES = [
    ("onboarding-1", "ensemble/onboarding/examples/example1_basic/input.chord"),
    ("onboarding-2", "ensemble/onboarding/examples/example2_provider_persona/input.chord"),
    ("onboarding-3", "ensemble/onboarding/examples/example3_scena_library/input.chord"),
    ("gallery-basic-syntax", "ensemble/examples/language/basic_syntax/source.chord"),
    ("gallery-governance-transitions", "ensemble/examples/language/governance_transitions/source.chord"),
    ("gallery-persona-compatibility", "ensemble/examples/personas/persona_compatibility_workflow/source.chord"),
    ("gallery-provider-selection", "ensemble/examples/providers/provider_selection_workflow/source.chord"),
    ("gallery-cli-pipeline", "ensemble/examples/cli/cli_pipeline_walkthrough/source.chord"),
    ("gallery-lsp-editor", "ensemble/examples/lsp/lsp_editor_workflow/source.chord"),
    ("gallery-scena-template-two-stage", "ensemble/examples/scena_library/template_two_stage/source.chord"),
]


def run_one(label: str, rel: str) -> dict:
    env = dict(os.environ)
    env.pop(BRIDGE_ENV, None)
    env.pop("PYTHONPATH", None)
    proc = subprocess.run(
        CLI + ["run", rel, "--output", "json"],
        cwd=REPO,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=600,
    )
    (EVIDENCE / f"phase-a-{label}.json").write_text(proc.stdout, encoding="utf-8")
    (EVIDENCE / f"phase-a-{label}.err").write_text(proc.stderr, encoding="utf-8")

    doc: dict = {}
    try:
        doc = json.loads(proc.stdout) if proc.stdout.strip() else {}
    except json.JSONDecodeError:
        pass
    codes: list[str] = []
    tool_events: list[str] = []

    def walk(obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k in ("code", "error_code") and isinstance(v, str):
                    codes.append(v)
                if k == "event" and isinstance(v, str) and "tool" in v.lower():
                    tool_events.append(v)
                walk(v)
        elif isinstance(obj, list):
            for item in obj:
                walk(item)

    walk(doc)
    result = {
        "label": label,
        "example": rel,
        "exit": proc.returncode,
        "error_codes": sorted(set(codes)),
        "tool_events": sorted(set(tool_events)),
        "stdout_bytes": len(proc.stdout),
    }
    (EVIDENCE / f"phase-a-{label}-summary.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return result


def main() -> int:
    results = [run_one(label, rel) for label, rel in EXAMPLES]
    summary = {
        "phase": "A",
        "instrument": "AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-PRODUCTION-CONFORMANCE-REGRESSION-FIXTURE-AUTHORITY-01",
        "cli": CLI + ["run", "<example>", "--output", "json"],
        "plugin_posture": False,
        "results": results,
    }
    (EVIDENCE / "phase-a-baseline-summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    for r in results:
        print(f"{r['label']:36s} exit={r['exit']} codes={r['error_codes']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
