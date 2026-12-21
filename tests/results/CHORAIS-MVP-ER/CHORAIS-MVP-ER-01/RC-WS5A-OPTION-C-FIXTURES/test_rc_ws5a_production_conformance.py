"""RC-WS5A production-conformance regression fixtures.

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-PRODUCTION-CONFORMANCE-REGRESSION-FIXTURE-AUTHORITY-01

Phase C (current): each of the ten affected shipped examples is executed through
the ordinary documented CLI (``python -m chorais.cli.main run <file> --output json``,
NO plugin posture, no PYTHONPATH injection) and must succeed as an ordinary
positive conformance test.

Lifecycle evidence:
- Phase A (pre-Option C): all ten failed with ``runtime.binding.provider_not_found``
  (strict ``xfail`` markers, 10 xfailed) — see ``PHASE-A-BASELINE-RECORD.md`` and
  ``phase-a-*`` artifacts.
- Phase B (post-Option C, marker still strict): all ten reported XPASS(strict),
  i.e. the suite failed loudly on the unexpected success — transition evidence.
- Phase C (this state): the strict marker is REMOVED; all ten pass as ordinary
  tests (RC-TST-AC07/AC08). Permanent xfail for a corrected example is
  prohibited (instrument §16).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[5]
CLI_ENV_OVERRIDES = {
    "PYTHONPATH": None,
    "CHORAIS_LOCAL_DEVELOPMENT_PLUGINS": None,
}

FAILURE_IDENTITY = "runtime.binding.provider_not_found"

# RC-TST-AC01 inventory: the ten affected shipped examples (from MVP-R2 R2-D01).
AFFECTED_EXAMPLES = [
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


def _ordinary_cli_env() -> dict:
    env = dict(os.environ)
    for key, value in CLI_ENV_OVERRIDES.items():
        if value is None:
            env.pop(key, None)
        else:
            env[key] = value
    return env


def _run_ordinary_cli(example_path: str) -> dict:
    """Run one shipped example through the ordinary documented CLI.

    No plugin posture, no PYTHONPATH injection: FM-M9 ordinary-CLI acceptance.
    """
    proc = subprocess.run(
        [
            str(REPO_ROOT / ".venv" / "bin" / "python"),
            "-m",
            "chorais.cli.main",
            "run",
            example_path,
            "--output",
            "json",
        ],
        cwd=REPO_ROOT,
        env=_ordinary_cli_env(),
        capture_output=True,
        text=True,
        timeout=300,
    )
    return {"proc": proc, "example": example_path}


@pytest.mark.integration
class TestRCWS5AProductionConformance:
    @pytest.mark.parametrize(
        "label,example_path", AFFECTED_EXAMPLES, ids=[label for label, _ in AFFECTED_EXAMPLES]
    )
    def test_shipped_example_executes_through_ordinary_cli(self, label: str, example_path: str):
        result = _run_ordinary_cli(example_path)
        proc = result["proc"]

        # Phase C acceptance: the example must run successfully through the
        # ordinary CLI with the provider-binding failure identity fully absent.
        assert proc.returncode == 0, (
            f"{label}: ordinary CLI exited {proc.returncode}; "
            f"stderr tail: {proc.stderr[-500:]}"
        )
        envelope = json.loads(proc.stdout)
        runtime_result = envelope["runtime_result"]
        canonical_errors = runtime_result.get("canonical_errors", [])
        assert canonical_errors == [], (
            f"{label}: canonical errors present: "
            f"{[e.get('code') for e in canonical_errors]}"
        )
        assert FAILURE_IDENTITY not in proc.stdout, (
            f"{label}: provider-binding failure identity present in output"
        )
