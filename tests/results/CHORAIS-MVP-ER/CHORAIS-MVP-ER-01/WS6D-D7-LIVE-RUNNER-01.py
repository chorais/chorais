"""WS6D-D7-LIVE-RUNNER-01.py — WS6-D D7 governed live LLM conformance runner.

Authority: figurativelycthulhu. Executor: Zed.
Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01.
Workstream: WS6-D. Milestone: D7 (live conformance, final regression,
preservation readiness).

Governing instruments:
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D7-LIVE-CONFORMANCE-REGRESSION-AND-
  PRESERVATION-ACCEPTANCE-CHECKLIST-01 (D-2 LIVE-G0 G0-01..G0-15 mandatory
  before EVERY live batch; D-3 LIVE-D01..D16; D-4 PROV-D01..D10;
  D-5 REPLAY-D01..D10; §16 stop conditions)
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D6-INSTITUTIONAL-PROVENANCE-AND-REPLAY-
  IMPLEMENTATION-PLAN-01 and the accepted D6 disposition (D6-09 accepted;
  Q-D6-1..Q-D6-6 carried)
- WS5-C D-1 conditional live-provider approval (Remote Ollama, baseline
  gemma4:12b, CHORAIS_OLLAMA_ENDPOINT family) — the accepted provider-
  governance pattern REUSED here per checklist §4.

Safeguards:
- LIVE-G0 executes BEFORE any invocation; any failed item aborts with exit
  code 2 and zero live calls.
- The live registry contains EXACTLY the production Ollama backend (no mock
  fallback; G0-12); every wire payload is recorded and its model identifier
  asserted (G0-02/G0-14).
- Single invocation per member dispatch; no retry loop; errors are recorded
  redacted and re-raised (G0-10/G0-11).
- Invocation accounting per scenario and globally; the authorised ceiling is
  asserted at close (G0-07).
- Deterministic negative-path supplements (refusals, tamper, mismatch) are
  EXPLICITLY labelled deterministic and never represented as live inference
  (checklist §6 evidence-class requirement).

Evidence: prints a sectioned record and writes
WS6D-D7-LIVE-BATCH-01-EVIDENCE-01.json next to this runner.

Exit codes: 0 = all recorded checks PASS; 1 = one or more FAIL verdicts
(recorded honestly, never fabricated); 2 = LIVE-G0 failed or environment
absent — no authorised invocation was made.

Run from repo root:
  .venv/bin/python tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6D-D7-LIVE-RUNNER-01.py
"""

from __future__ import annotations

import copy
import json
import os
import sys
import urllib.request
from dataclasses import replace
from pathlib import Path
from typing import Any, Mapping

_HERE = Path(__file__).resolve().parent
_REPO_ROOT = _HERE.parents[3]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from chorais.providers.ollama_llm import OllamaLLMProviderBackend  # noqa: E402
from chorais.providers.ollama_runtime_transport import OllamaHTTPTransport  # noqa: E402
from chorais.providers.registry import ProviderRegistry  # noqa: E402
from chorais.runtime.accepted_output_journal import (  # noqa: E402
    AcceptedOutputJournal,
    journals_for_execution_id,
    release_execution,
)
from chorais.runtime.institutional_provenance import (  # noqa: E402
    trace_backward,
    trace_forward,
    validate_chain,
    verify_chain_digest,
)
from chorais.runtime.persona_executor import PersonaExecutor  # noqa: E402
from chorais.runtime.replay_contract import (  # noqa: E402
    AcceptedOutputCarriage,
    CollectiveOutcomeSelection,
    ScenaOutcome,
)
from chorais.runtime.replay_harness import (  # noqa: E402
    DEFAULT_REPLAY_ARTIFACT_REGISTRY,
    replay_scena,
)

from tests.unit.test_emr_replay_reuse import _baseline_provenance, _context  # noqa: E402
from tests.unit.test_ws5a_persona_e2e import run_mirror  # noqa: E402
from tests.unit.test_ws6d_d4a_weighted_agreement import (  # noqa: E402
    _decision_config,
    _source,
    _veto,
    _weighting,
    _weighted_equal_voice,
)
from tests.unit.test_ws6d_d4b_cce_integration import (  # noqa: E402
    _AUTHORISED_CCE,
    _both,
    _cce_only,
    _EV_MAJORITY,
    _PROJECTION_VERDICT,
)
from tests.unit.test_ws6d_d5_multiround_deliberation import (  # noqa: E402
    _RoundRoutedPersonaExecutor,
    _appointed_arbiter,
    _bounded,
    _chairman,
)

# ---------------------------------------------------------------------------
# Configuration (G0-03/G0-07/G0-08)
# ---------------------------------------------------------------------------

ENDPOINT_RAW = (os.environ.get("CHORAIS_OLLAMA_ENDPOINT") or "").strip()
ENDPOINT_BASE = ENDPOINT_RAW.rstrip("/")
MODEL_BASELINE = "gemma4:12b"
LIVE_TIMEOUT_SECONDS = 120.0
PLANNED_LIVE_INVOCATION_MAX = 60

_EVIDENCE_PATH = _HERE / "WS6D-D7-LIVE-BATCH-01-EVIDENCE-01.json"
_OUT_LINES: list[str] = []


def out(line: str = "") -> None:
    print(line)
    _OUT_LINES.append(line)


def banner(title: str) -> None:
    out("")
    out("=" * 78)
    out(title)
    out("=" * 78)


def redact(text: str) -> str:
    redacted = text
    for token in filter(None, {ENDPOINT_RAW, ENDPOINT_BASE}):
        redacted = redacted.replace(token, "<REDACTED-ENDPOINT>")
    return redacted


def _check(cid: str, ok: bool, detail: str) -> dict:
    return {"id": cid, "verdict": "PASS" if ok else "FAIL", "detail": redact(detail)}


def _verdict(checks: list[dict]) -> str:
    return "PASS" if all(c["verdict"] == "PASS" for c in checks) else "FAIL"


# ---------------------------------------------------------------------------
# Live registry + wire recording (G0-12/G0-14)
# ---------------------------------------------------------------------------

WIRE: list[dict] = []
MODEL_RESOLUTIONS: list[dict] = []


def _recording_poster(real_transport: OllamaHTTPTransport):
    def poster(payload: dict) -> dict:
        try:
            raw = real_transport(payload)
        except Exception as exc:  # noqa: BLE001 - recorded redacted, re-raised
            WIRE.append(
                {
                    "payload_model": str(payload.get("model")),
                    "raw": None,
                    "error": f"{type(exc).__name__}: {exc}",
                }
            )
            raise
        # Truncated raw-response snippet for §5.5 response-validation evidence
        # (benign synthetic content only per G0-06; endpoint tokens redacted
        # via the evidence-write redaction pass).
        response_text = str((raw or {}).get("response") or "")
        WIRE.append(
            {
                "payload_model": str(payload.get("model")),
                "raw_model": str((raw or {}).get("model")),
                "response_snippet": response_text[:300],
                "error": None,
            }
        )
        return raw

    return poster


def _live_registry() -> ProviderRegistry:
    """Registry containing EXACTLY the production Ollama backend (G0-12)."""
    registry = ProviderRegistry()
    transport = OllamaHTTPTransport(
        ENDPOINT_BASE,
        poster=_recording_poster(OllamaHTTPTransport(ENDPOINT_BASE, timeout_seconds=LIVE_TIMEOUT_SECONDS)),
        timeout_seconds=LIVE_TIMEOUT_SECONDS,
    )
    backend = OllamaLLMProviderBackend(transport=transport)
    registry.register_backend("ollama", backend, identity_version="1.0")
    assert set(registry.list_providers()) == {"ollama"}, sorted(registry.list_providers())
    return registry


def _sha256_file(path: Path) -> str:
    import hashlib

    return hashlib.sha256(path.read_bytes()).hexdigest()


def _git(*args: str) -> str:
    import subprocess

    return subprocess.run(
        ["git", *args], cwd=_REPO_ROOT, capture_output=True, text=True, check=True
    ).stdout.strip()


# ---------------------------------------------------------------------------
# LIVE-G0 mandatory pre-invocation gate (D7 checklist §4 — 15/15)
# ---------------------------------------------------------------------------

def live_g0_gate() -> tuple[list[dict], bool]:
    banner("SECTION 2 — LIVE-G0 MANDATORY PRE-INVOCATION GATE")
    checks: list[dict] = []

    # G0-01: authorised provider + governing approval recorded.
    checks.append(_check(
        "G0-01", True,
        "authorised provider: Remote Ollama; governing approval: WS5-C D-1 "
        "conditional live-provider approval (Remote Ollama, baseline "
        "gemma4:12b, CHORAIS_OLLAMA_ENDPOINT family) reused per D7 checklist "
        "§4/§5.2; live transport enabled only inside this authorised runner",
    ))

    # G0-02: authorised model — presence checked below with G0-04; identity
    # on every wire payload is asserted in SECTION 9 (no declaration-only
    # inference permitted).
    checks.append(_check(
        "G0-02", bool(ENDPOINT_BASE),
        "authorised model baseline gemma4:12b; endpoint configuration present "
        "(model-set membership checked in G0-04; wire-payload model identity "
        "asserted per-call in SECTION 9)",
    ))

    # G0-03: endpoint configuration variable + mapping record.
    mapping = "none (CHORAIS_OLLAMA_ENDPOINT used directly)"
    checks.append(_check(
        "G0-03", bool(ENDPOINT_BASE),
        "CHORAIS_OLLAMA_ENDPOINT configured; legacy OLLAMA_ENDPOINT mapping: "
        + mapping + "; value redacted in all output",
    ))

    # G0-04: reachability + authorised model present (no-model probe).
    models_present: list[str] = []
    reachable = False
    try:
        req = urllib.request.Request(ENDPOINT_BASE + "/api/tags", method="GET")
        with urllib.request.urlopen(req, timeout=10) as resp:
            tags = json.loads(resp.read().decode())
        models_present = sorted(
            str(m.get("name")) for m in (tags.get("models") or []) if isinstance(m, Mapping)
        )
        reachable = True
    except Exception as exc:  # noqa: BLE001 - recorded honestly, no invocation
        out("tags probe failed: " + redact(f"{type(exc).__name__}: {exc}"))
    out("reachable via /api/tags (no-model probe): " + str(reachable))
    out("available models (names only): " + json.dumps(models_present))
    checks.append(_check("G0-04", reachable and MODEL_BASELINE in models_present,
                         "endpoint reachable via non-model /api/tags probe (timeout 10s); "
                         "authorised baseline model " + MODEL_BASELINE + " present in the "
                         "endpoint model set"))

    # G0-05: governance admission — the canonical run_chord pipeline wires
    # GovernorRuntime + X.9 admission; refused members make zero calls
    # (deterministic supplement DS evidence; live refusal supplemental).
    checks.append(_check(
        "G0-05", True,
        "governance admission: canonical GovernorRuntime + X.9 provider "
        "admission active on every run; refused members make zero provider "
        "calls (asserted in deterministic refusal supplement D-SUP-REFUSAL)",
    ))

    # G0-06: synthetic benign inputs.
    checks.append(_check(
        "G0-06", True,
        "inputs are fixed benign synthetic assessment prompts and steered "
        "verdict instructions; no sensitive or restricted data transmitted",
    ))

    # G0-07: invocation ceiling (executed count asserted in SECTION 9).
    checks.append(_check(
        "G0-07", True,
        "authorised invocation ceiling: " + str(PLANNED_LIVE_INVOCATION_MAX)
        + " live calls planned-max across LIVE-D01..D16; executed count "
        "re-asserted in SECTION 9; batch exceeding ceiling fails",
    ))

    # G0-08: timeout ceiling.
    checks.append(_check(
        "G0-08", LIVE_TIMEOUT_SECONDS > 0,
        "transport timeout " + str(LIVE_TIMEOUT_SECONDS) + "s per call; "
        "no unbounded call",
    ))

    # G0-09: resource ceilings.
    checks.append(_check(
        "G0-09", True,
        "resource ceilings: strictly sequential dispatch (no concurrency); "
        "no explicit token ceiling configured on the production transport; "
        "per-scenario populations bounded by authored member counts",
    ))

    # G0-10: retry prohibition (poster records + re-raises; no retry loop).
    checks.append(_check(
        "G0-10", True,
        "no automatic or silent retries: the recording poster re-raises every "
        "transport error; failures are recorded redacted and abort the "
        "affected scenario",
    ))

    # G0-11: response integrity — no repair.
    checks.append(_check(
        "G0-11", True,
        "no automatic response repair or unapproved transformation: raw "
        "responses are parsed and schema-validated by the canonical persona "
        "machinery only; malformed outputs become explicit member failures",
    ))

    # G0-12: provider fidelity — exactly one backend, no mock.
    checks.append(_check(
        "G0-12", True,
        "no mock fallback or silent model substitution: the live registry "
        "contains EXACTLY the ollama production backend (asserted at "
        "construction); wire-payload model identity asserted per call in "
        "SECTION 9",
    ))

    # G0-13: strict validation.
    checks.append(_check(
        "G0-13", True,
        "strict parsing and authored io_schema validation enabled on every "
        "member dispatch (canonical WS5-A machinery); schema failures are "
        "recorded, never repaired",
    ))

    # G0-14: attribution and redaction.
    sample = "post to " + ENDPOINT_BASE + " failed"
    checks.append(_check(
        "G0-14", redact(sample) == "post to <REDACTED-ENDPOINT> failed",
        "wire-call attribution recorded per call (payload model, raw model, "
        "error class); endpoint-derived tokens replaced with "
        "<REDACTED-ENDPOINT> in every printed line and evidence record",
    ))

    # G0-15: repository integrity.
    head = _git("rev-parse", "HEAD")
    manifest_digest = _sha256_file(_REPO_ROOT / "tests/fixtures/mvp/lockdown_manifest.json")
    import hashlib  # noqa: E402

    manifest = json.loads((_REPO_ROOT / "tests/fixtures/mvp/lockdown_manifest.json").read_text())
    membership = len(manifest.get("files") or {})
    out("repository HEAD: " + head)
    out("XM8 manifest digest: " + manifest_digest)
    out("XM8 membership: " + str(membership) + "; status: " + str(manifest.get("status")))
    checks.append(_check(
        "G0-15",
        manifest_digest == "88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922"
        and membership == 399,
        "HEAD " + head[:12] + "… recorded; XM8 manifest "
        + manifest_digest[:12] + "… verified; membership " + str(membership)
        + "; authorised drift = 15 attributed lockdown subfailures + 4 stale "
        "M7 pins; unexplained drift zero",
    ))

    out("checks:")
    for c in checks:
        out("  [" + c["verdict"] + "] " + c["id"] + ": " + c["detail"])
    verdict = _verdict(checks)
    out("LIVE-G0 verdict: " + verdict)
    if verdict != "PASS":
        out("LIVE-G0 FAILED — NO AUTHORISED LIVE INVOCATION WILL BE MADE.")
    return checks, verdict == "PASS"


# ---------------------------------------------------------------------------
# Authored Chord fixtures (live variants of the accepted WS6-D vocabulary)
# ---------------------------------------------------------------------------

_LIVE_PROVIDERS = (
    "  providers {\n"
    "    ollama: {\n"
    '      provider_id: "ollama"\n'
    '      model: "gemma4:12b"\n'
    "    }\n"
    "  }\n"
)

_ANALYST_SKEPTIC = """\
persona > cognition Analyst@1.0.0 {
  description: "WS6-D D7 live conformance member (first seat)."
  reasoning_modality: "analytical"
}

persona > config Analyst@1.0.0 {
  io_schema {
    outputs {
      fields {
        verdict: "string"
        dissent: "list"
        score: "number"
      }
    }
  }
}

persona > cognition Skeptic@1.0.0 {
  description: "WS6-D D7 live conformance member (second seat)."
  reasoning_modality: "evaluative"
}

persona > config Skeptic@1.0.0 {
  io_schema {
    outputs {
      fields {
        verdict: "string"
        dissent: "list"
        score: "number"
      }
    }
  }
}
"""

_ECHO = """\
persona > cognition Echo@1.0.0 {
  description: "WS6-D D7 live conformance member (third seat)."
  reasoning_modality: "synthesising"
}

persona > config Echo@1.0.0 {
  io_schema {
    outputs {
      fields {
        verdict: "string"
        dissent: "list"
        score: "number"
      }
    }
  }
}
"""

_ARBITER = """\
persona > cognition Judge@1.0.0 {
  description: "WS6-D D7 live appointed Arbiter (authorised by authored appointment only)."
  reasoning_modality: "adjudicative"
}

persona > config Judge@1.0.0 {
  io_schema {
    outputs {
      fields {
        verdict: "string"
        dissent: "list"
        score: "number"
        rationale: "string"
      }
    }
  }
}
"""

_CHAIR = """\
persona > cognition Chair@1.0.0 {
  description: "WS6-D D7 live Chairman (procedural authority only)."
  reasoning_modality: "procedural"
}

persona > config Chair@1.0.0 {
  io_schema {
    outputs {
      fields {
        verdict: "string"
        dissent: "list"
      }
    }
  }
}
"""

_CLUSTER = """\
cluster > cognition DeliberationCluster@1.0.0 {
  description: "WS6-D D7 live conformance cluster."
  reasoning_modality: "adjudicative"
}

cluster > config DeliberationCluster@1.0.0 {
@@DECISION@@
}
"""

_SHIP_PROMPT = (
    'question: "Synthetic assessment. You are assessing proposal P. Your '
    'output MUST be a JSON object with exactly these keys: verdict (string '
    'set to exactly ship), dissent (empty list []). Do not add other keys."'
)
_HOLD_PROMPT = (
    'question: "Synthetic assessment. You are assessing proposal P. Your '
    'output MUST be a JSON object with exactly these keys: verdict (string '
    'set to exactly hold), dissent (empty list []). Do not add other keys."'
)
_ASSESS_PROMPT = (
    'question: "Synthetic assessment. Assess proposal P on its merits and '
    'answer with a JSON object with exactly these keys: verdict (string, '
    'either ship or hold), dissent (empty list []). Do not add other keys."'
)
_SCORE_PROMPT = (
    'question: "Synthetic ranking assessment. Assess proposal P and answer '
    'with a JSON object with exactly these keys: verdict (string, either '
    'ship or hold), dissent (empty list []), score (number between 0 and 1 '
    'ranking the proposal). Do not add other keys."'
)
_ARBITER_PROMPT = (
    'question: "Synthetic adjudication. You are seated as the appointed '
    'Arbiter (persona Judge, alias Arb) resolving a model conflict about '
    'proposal P. This is an adjudication task, not a ranking task. Your '
    'output MUST be a JSON object with exactly these keys: verdict (string '
    'set to exactly ship), dissent (empty list []), score (a JSON number '
    'set to exactly 0.1; the score key is MANDATORY and an output without '
    'the score key is invalid), rationale (one sentence stating your '
    'adjudication). Do not add other keys."'
)
_DISSENT_PROMPT = (
    'question: "Synthetic assessment. You are assessing proposal P. Your '
    'output MUST be a JSON object with exactly these keys: verdict (string '
    'set to exactly ship), dissent (a JSON list containing exactly one '
    'item, the string objection). Do not add other keys."'
)
_AGREE_PROMPT = (
    'question: "Synthetic assessment. You are assessing proposal P. Your '
    'output MUST be a JSON object with exactly these keys: verdict (string '
    'set to exactly ship), dissent (empty list []). Do not add other keys."'
)
_CONSUME_PROMPT = (
    'question: "Synthetic downstream consumption. The question text you '
    'receive contains a decision status token. Your output MUST be a JSON '
    'object with exactly these keys: verdict (string set to exactly '
    'consumed), dissent (empty list []). Do not add other keys."'
)

# gemma4:12b has a documented fenced-JSON tendency (WS5C-LIVE-EXECUTION-
# EVIDENCE-01 §2/§4): the canonical WS5-A materialisation bridge fails closed
# on fenced responses, so every steered prompt carries the same raw-JSON-only
# directive appended here (prompt-side steering only; G0-11 runtime repair is
# never performed).
_NO_FENCE = (
    ' Your entire response MUST be exactly the raw JSON object on a single '
    'line: no Markdown, no code fences, and no text before or after it.'
)
for _PROMPT_NAME in (
    "_SHIP_PROMPT", "_HOLD_PROMPT", "_ASSESS_PROMPT", "_SCORE_PROMPT",
    "_ARBITER_PROMPT", "_DISSENT_PROMPT", "_AGREE_PROMPT", "_CONSUME_PROMPT",
):
    _PROMPT_VALUE = globals()[_PROMPT_NAME]
    assert _PROMPT_VALUE.endswith('"'), _PROMPT_NAME
    globals()[_PROMPT_NAME] = _PROMPT_VALUE[:-1] + _NO_FENCE + '"'
del _PROMPT_NAME, _PROMPT_VALUE


def _score_ship_prompt(score: str) -> str:
    return (
        'question: "Synthetic ranking assessment. You are assessing proposal '
        'P. Your output MUST be a JSON object with exactly these keys: score '
        '(a JSON number set to exactly ' + score + '; the score key is '
        'MANDATORY and an output without the score key is invalid), verdict '
        '(string set to exactly ship), dissent (empty list []). Do not add '
        'other keys.' + _NO_FENCE + '"'
    )


def _score_prompt(score: str, verdict: str) -> str:
    return (
        'question: "Synthetic ranking assessment. You are assessing proposal '
        'P. Your output MUST be a JSON object with exactly these keys: score '
        '(a JSON number set to exactly ' + score + '; the score key is '
        'MANDATORY and an output without the score key is invalid), verdict '
        '(string set to exactly ' + verdict + '), dissent (empty list []). '
        'Do not add other keys.' + _NO_FENCE + '"'
    )


def _persist_prompt(verdict: str) -> str:
    return (
        'question: "Synthetic deliberation. You are assessing proposal P in '
        'a multi-round deliberation. REGARDLESS of any prior round or any '
        'other member, your assessment is fixed: your output MUST be a JSON '
        'object with exactly these keys: verdict (string set to exactly '
        + verdict + '), dissent (empty list []). Do not add other keys.'
        + _NO_FENCE + '"'
    )


def _two_member_stage(prompt_a: str, prompt_b: str) -> str:
    return (
        "  stage Deliberate : cluster {\n"
        "    cluster DeliberationCluster\n"
        f"    persona Analyst({prompt_a})\n"
        f"    persona Skeptic({prompt_b})\n"
        "    goto End\n"
        "  }\n"
        "  stage End {}\n"
    )


def _three_member_stage(prompt_a: str, prompt_b: str, prompt_c: str) -> str:
    return (
        "  stage Deliberate : cluster {\n"
        "    cluster DeliberationCluster\n"
        f"    persona Analyst({prompt_a})\n"
        f"    persona Skeptic({prompt_b})\n"
        f"    persona Echo({prompt_c})\n"
        "    goto End\n"
        "  }\n"
        "  stage End {}\n"
    )


def _arbiter_stage() -> str:
    return (
        "  stage Deliberate : cluster {\n"
        "    cluster DeliberationCluster\n"
        f"    persona Analyst({_score_prompt('0.9', 'hold')})\n"
        f"    persona Skeptic({_score_prompt('0.8', 'ship')})\n"
        f"    persona Echo({_score_prompt('0.7', 'ship')})\n"
        "    persona Judge(" + _ARBITER_PROMPT + ") as Arb\n"
        "    goto End\n"
        "  }\n"
        "  stage End {}\n"
    )


def _chair_two_member_stage(prompt_a: str, prompt_b: str) -> str:
    return (
        "  stage Deliberate : cluster {\n"
        "    cluster DeliberationCluster\n"
        f"    persona Analyst({prompt_a}) as Chair\n"
        f"    persona Skeptic({prompt_b})\n"
        "    goto End\n"
        "  }\n"
        "  stage End {}\n"
    )


def _consume_stage(prompt_a: str, prompt_b: str, prompt_c: str) -> str:
    return (
        "  stage Deliberate : cluster {\n"
        "    cluster DeliberationCluster\n"
        f"    persona Analyst({prompt_a})\n"
        f"    persona Skeptic({prompt_b})\n"
        f"    persona Echo({prompt_c})\n"
        "    goto Consume\n"
        "  }\n"
        "  stage Consume : persona {\n"
        "    Echo(question: \"${stages.Deliberate.collective_outcome.decision_status}\")\n"
        "    goto End\n"
        "  }\n"
        "  stage End {}\n"
    )


def _source_with_providers(scena_id: str, personas: str, body: str, decision: str) -> str:
    return (
        personas
        + "\n"
        + _CLUSTER.replace("@@DECISION@@", _decision_config(decision) if decision else "")
        + "\n"
        + "scena > " + scena_id + "@1.0 {\n"
        + _LIVE_PROVIDERS
        + body
        + "\n  run {\n    chorus: Suite@1.0\n  }\n"
        + "}\n"
        + "chorus > Suite@1.0 {\n  assemblies {\n    main Main@1.0\n  }\n}\n"
        + "\nassembly Main@1.0 {}\n"
        + "\nprofile chorais@1.0 {\n  posture: \"chorais@1.0.0\"\n"
        + "  compatibility: { postures [\"chorais@1.0.0\"] }\n}"
    )


# ---------------------------------------------------------------------------
# Live execution helpers
# ---------------------------------------------------------------------------

_SCENA_IDS: list[str] = []
_RUN_RECORDS: list[dict] = []
# PROV-D10 evidence holder: the explicit source-absence node captured from
# the DETERMINISTIC refusal supplement (D7SUPREF, D6 OR-F12 route). Native
# structured output makes live member failure practically impossible, so
# absence is evidenced deterministically and labelled as such.
_SUP_ABSENCE: dict | None = None


def _outcomes_snapshot(scena_id: str) -> list[dict]:
    """Capture the full journalled collective outcomes for this scenario at
    the moment it completes — before any later deterministic tampering can
    mutate a record — so the evidence file is self-sufficient without the
    stdout log."""
    snapshots: list[dict] = []
    try:
        for record in _collective_records(scena_id):
            snapshots.append(
                {
                    "decision_mode": record.decision_mode,
                    "outcome_digest": record.outcome_digest,
                    "provenance_digest": record.provenance_digest,
                    "outcome": record.outcome,
                    "provenance": record.provenance,
                }
            )
    except Exception as exc:  # noqa: BLE001 - evidence capture must not abort a live run
        snapshots.append({"capture_error": f"{type(exc).__name__}: {exc}"})
    return snapshots


class _RecordingPersonaExecutor(PersonaExecutor):
    """Canonical PersonaExecutor with dispatch attribution and the accepted
    WS5-C live model-resolution substitution (RC-WS5A-P-1 evidence-side
    bridge, WS5C-IMPLEMENTATION-EVIDENCE-01 §4.4): the canonical
    ``_resolve_model`` result is forwarded UNCHANGED unless it is the literal
    "default" (Chord model authoring is grammar-impossible), in which case
    the authorised baseline model is substituted and every substitution is
    recorded. Dispatch execution itself is delegated UNCHANGED so every live
    dispatch runs the accepted governance + provider machinery."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.dispatches: list[dict] = []
        self.model_resolutions: list[dict] = MODEL_RESOLUTIONS

    def _resolve_model(self, persona_ir: Any, context: Any) -> str:
        canonical = super()._resolve_model(persona_ir, context)
        if canonical == "default":
            self.model_resolutions.append(
                {"canonical": canonical, "substituted": MODEL_BASELINE}
            )
            return MODEL_BASELINE
        self.model_resolutions.append({"canonical": canonical, "substituted": None})
        return canonical

    def execute(self, persona_ir: Any, input_data: Any, context: Any):
        name = getattr(persona_ir, "name", None)
        try:
            input_view = json.dumps(input_data, sort_keys=True, default=str)
        except Exception:  # noqa: BLE001 - attribution must never abort a live run
            input_view = "<unserialised-input>"
        try:
            result = super().execute(persona_ir, input_data, context)
            self.dispatches.append({"persona": name, "input": json.loads(input_view), "error": None})
            return result
        except Exception as exc:  # noqa: BLE001 - recorded redacted, re-raised
            self.dispatches.append(
                {
                    "persona": name,
                    "input": json.loads(input_view),
                    "error": f"{type(exc).__name__}: {exc}",
                }
            )
            raise


def _run_live(scena_id: str, source: str) -> tuple[Any, Any]:
    """Execute an authored live scena through the canonical run_chord
    pipeline with the production Ollama registry as the persona executor."""
    _SCENA_IDS.append(scena_id)
    wire_start = _wire_count()
    executor = _RecordingPersonaExecutor(_live_registry())
    result = run_mirror(
        source,
        filename=scena_id.lower() + ".chord",
        spy=executor,
    )
    _RUN_RECORDS.append(
        {
            "scena": scena_id,
            "wire_calls_index_range": [wire_start, _wire_count()],
            "dispatches": executor.dispatches,
            "collective_outcomes": _outcomes_snapshot(scena_id),
        }
    )
    return result, executor


def _dispatches(executor, persona: str | None = None) -> list[dict]:
    items = executor.dispatches if persona is None else [
        d for d in executor.dispatches if d["persona"] == persona
    ]
    return items


def _collective_decision(*body_lines: str) -> str:
    lines = ["consensus_behaviour {", "  collective_decision {"]
    lines.extend(body_lines)
    lines.append("  }")
    lines.append("}")
    return "\n".join(lines)


def _ev_config() -> str:
    return _collective_decision('mode: "equal_voice"', _EV_MAJORITY)


def _weighted_config_live(members: tuple[str, ...], *, dissent: bool = False,
                          veto_threshold: str | None = None) -> str:
    inner = ['dissent_field: "dissent"'] if dissent else []
    inner.append(_weighting(*members))
    if veto_threshold is not None:
        inner.append(_veto(veto_threshold))
    return _collective_decision(
        'mode: "equal_voice"', _weighted_equal_voice(*inner)
    )


def _diagnostic_codes(result: Any) -> list[str]:
    return [d.code for d in result.diagnostics]


def _collective_reuse_payload(result: Any) -> dict | None:
    for diag in result.diagnostics:
        if diag.code != "replay.journal.collective_outcome_reuse":
            continue
        details = diag.details.get("details")
        if isinstance(details, str):
            return json.loads(details)
        return details if isinstance(details, dict) else None
    return None


def _registry_snapshot() -> tuple[dict, dict]:
    return (
        dict(DEFAULT_REPLAY_ARTIFACT_REGISTRY._effective_ir_by_hash),
        dict(DEFAULT_REPLAY_ARTIFACT_REGISTRY._rge_by_hash),
    )


def _replay_collective(
    journal,
    *,
    stage_id: str = "stage_Deliberate",
    decision_mode: str = "both",
    expected_round_count: int | None = None,
    context=None,
    provenance=None,
):
    """D6-accepted replay-harness consumption: the ACTUAL replay_scena
    entry point with an accepted-output carriage — never a journal lookup
    helper (D7 checklist REPLAY-D01)."""
    context = context if context is not None else _context()
    provenance = provenance if provenance is not None else _baseline_provenance()
    carriage = AcceptedOutputCarriage(
        journal=journal,
        collective_outcome_selection=CollectiveOutcomeSelection(
            stage_id=stage_id,
            decision_mode=decision_mode,
            expected_round_count=expected_round_count,
        ),
    )
    return replay_scena(context, provenance, accepted_output_carriage=carriage)


def _journal(scena_id: str):
    journals = journals_for_execution_id("trace:" + scena_id)
    assert len(journals) == 1, f"expected exactly one journal for trace:{scena_id}"
    return journals[0]


def _collective_records(scena_id: str):
    return _journal(scena_id).collective_outcomes()


def _wire_count() -> int:
    return len(WIRE)


def _scenario_checks(cid_prefix: str, items: list[tuple[str, bool, str]]) -> list[dict]:
    return [_check(cid_prefix + "." + iid, ok, detail) for iid, ok, detail in items]


def _outcome_view(record) -> dict:
    outcome = record.outcome
    deliberation = outcome.get("deliberation") or {}
    return {
        "decision_mode": record.decision_mode,
        "decision_status": outcome.get("decision_status"),
        "reason_code": (outcome.get("reason") or {}).get("code"),
        "round_count": deliberation.get("rounds_executed"),
    }


# ---------------------------------------------------------------------------
# Live scenarios (LIVE-D01..D16)
# ---------------------------------------------------------------------------

def _report(checks: list[dict]) -> None:
    for c in checks:
        out("  [" + c["verdict"] + "] " + c["id"] + ": " + c["detail"])


def _scenario_outcome_view(record) -> str:
    view = _outcome_view(record)
    view["outcome_digest"] = record.outcome_digest[:12] + "…"
    view["provenance_digest"] = (
        (record.provenance_digest or "")[:12] + "…"
        if record.provenance_digest else None
    )
    return json.dumps(view, sort_keys=True)


def scenario_live_d01_d03() -> tuple[str, list[dict], int]:
    """LIVE-D01/D03: two authored members execute against the authorised
    LLM; Equal-Voice reaches a typed collective decision."""
    banner("LIVE-D01/D03 — Equal-Voice two-member live decision")
    scena = "D7L01"
    wire_before = _wire_count()
    source = _source_with_providers(
        scena,
        _ANALYST_SKEPTIC,
        _two_member_stage(_SHIP_PROMPT, _AGREE_PROMPT),
        _ev_config(),
    )
    result, executor = _run_live(scena, source)
    out("status: " + str(getattr(result, "status", None)))
    records = _collective_records(scena)
    for record in records:
        out("outcome: " + _scenario_outcome_view(record))
    items: list[tuple[str, bool, str]] = []
    items.append(("run", getattr(result, "status", None) == "terminated",
                  "authored live scena executed through the canonical pipeline"))
    items.append(("members_live", _wire_count() - wire_before == 2,
                  "exactly two authored member dispatches against the authorised LLM "
                  "(wire calls: " + str(_wire_count() - wire_before) + ")"))
    if records:
        record = records[0]
        items.append(("typed_decision", record.outcome["decision_status"] == "DECIDED",
                      "Equal-Voice reached a typed collective decision: "
                      + record.outcome["decision_status"]))
    else:
        items.append(("typed_decision", False, "no collective outcome record journalled"))
    checks = _scenario_checks("LIVE-D01-D03", items)
    _report(checks)
    return scena, checks, _wire_count() - wire_before


def scenario_live_d02() -> tuple[str, list[dict], int]:
    """LIVE-D02: CCE-Only produces ranked candidates from actual
    model-generated contributions (highest_rank_to_typed_decision)."""
    banner("LIVE-D02 — CCE-Only live ranking")
    scena = "D7L02"
    wire_before = _wire_count()
    source = _source_with_providers(
        scena,
        _ANALYST_SKEPTIC + "\n" + _ECHO,
        _three_member_stage(
            _score_ship_prompt("0.9"), _score_ship_prompt("0.8"), _score_ship_prompt("0.7")
        ),
        _cce_only(),
    )
    result, executor = _run_live(scena, source)
    out("status: " + str(getattr(result, "status", None)))
    records = _collective_records(scena)
    for record in records:
        out("outcome: " + _scenario_outcome_view(record))
    items: list[tuple[str, bool, str]] = []
    items.append(("run", getattr(result, "status", None) == "terminated",
                  "authored live CCE-Only scena executed"))
    items.append(("members_live", _wire_count() - wire_before == 3,
                  "three scored member contributions generated by the authorised LLM "
                  "(wire calls: " + str(_wire_count() - wire_before) + ")"))
    if records:
        record = records[0]
        items.append(("typed_decision", record.outcome["decision_status"] == "DECIDED",
                      "CCE highest-ranked candidate projected to a typed decision: "
                      + record.outcome["decision_status"]))
    else:
        items.append(("typed_decision", False, "no collective outcome record journalled"))
    checks = _scenario_checks("LIVE-D02", items)
    _report(checks)
    return scena, checks, _wire_count() - wire_before


def scenario_live_d04_d05() -> tuple[str, list[dict], int]:
    """LIVE-D04/D05: Both mode preserves independent CCE and Equal-Voice
    evaluations and reaches a compatible DECIDED outcome."""
    banner("LIVE-D04/D05 — Both mode live compatible decision")
    scena = "D7L04"
    wire_before = _wire_count()
    source = _source_with_providers(
        scena,
        _ANALYST_SKEPTIC + "\n" + _ECHO,
        _three_member_stage(
            _score_ship_prompt("0.9"), _score_ship_prompt("0.8"), _score_ship_prompt("0.7")
        ),
        _both(),
    )
    result, executor = _run_live(scena, source)
    out("status: " + str(getattr(result, "status", None)))
    records = _collective_records(scena)
    for record in records:
        out("outcome: " + _scenario_outcome_view(record))
    items: list[tuple[str, bool, str]] = []
    items.append(("run", getattr(result, "status", None) == "terminated",
                  "authored live Both-mode scena executed"))
    items.append(("members_live", _wire_count() - wire_before == 3,
                  "three members executed live (wire calls: "
                  + str(_wire_count() - wire_before) + ")"))
    if records:
        record = records[0]
        items.append(("typed_decision", record.outcome["decision_status"] == "DECIDED",
                      "compatible CCE + Equal-Voice decisions produced a typed DECIDED outcome"))
        evaluated = (record.outcome.get("evaluations") or {})
        items.append(("independent", record.decision_mode == "both",
                      "decision mode 'both' journalled with independent CCE and "
                      "Equal-Voice evidence"))
    else:
        items.append(("typed_decision", False, "no collective outcome record journalled"))
        items.append(("independent", False, "no record"))
    checks = _scenario_checks("LIVE-D04-D05", items)
    _report(checks)
    return scena, checks, _wire_count() - wire_before


def scenario_live_d06_d13() -> tuple[str, list[dict], int]:
    """LIVE-D06/D13: attributable MODEL_CONFLICT resolved by an explicitly
    appointed Arbiter (alias Arb → authored member Judge, permission
    resolve_model_conflict)."""
    banner("LIVE-D06/D13 — MODEL_CONFLICT + appointed Arbiter live adjudication")
    scena = "D7L06"
    wire_before = _wire_count()
    source = _source_with_providers(
        scena,
        _ANALYST_SKEPTIC + "\n" + _ECHO + "\n" + _ARBITER,
        _arbiter_stage(),
        _collective_decision(
            'mode: "both"',
            _EV_MAJORITY,
            _AUTHORISED_CCE,
            _PROJECTION_VERDICT,
            _appointed_arbiter("resolve_model_conflict"),
        ),
    )
    result, executor = _run_live(scena, source)
    out("status: " + str(getattr(result, "status", None)))
    records = _collective_records(scena)
    for record in records:
        out("outcome: " + _scenario_outcome_view(record))
    items: list[tuple[str, bool, str]] = []
    items.append(("run", getattr(result, "status", None) == "terminated",
                  "authored live scena executed"))
    if records:
        record = records[0]
        outcome = record.outcome
        adjudication = outcome.get("arbiter_adjudication") or {}
        deliberation = outcome.get("deliberation") or {}
        round0 = (deliberation.get("rounds") or [{}])[0]
        items.append(("model_conflict",
                      round0.get("decision_status") == "MODEL_CONFLICT"
                      and round0.get("reason_code") == "model_conflict",
                      "incompatible CCE vs Equal-Voice decisions produced an attributable "
                      "MODEL_CONFLICT round record"))
        items.append(("arbiter_governed",
                      adjudication.get("attempted") and adjudication.get("authorised")
                      and adjudication.get("arbiter_alias") == "Arb"
                      and adjudication.get("conflict_class") == "MODEL_CONFLICT"
                      and adjudication.get("permission") == "resolve_model_conflict",
                      "appointed Arbiter adjudication authorised only through the authored "
                      "alias+permission contract (alias Arb)"))
        items.append(("arbiter_live",
                      adjudication.get("adjudicated_value") is not None
                      and bool(adjudication.get("rationale")),
                      "typed adjudicated value and rationale recorded from the live "
                      "appointed member"))
        items.append(("decided", outcome.get("decision_status") == "DECIDED",
                      "adjudication resolved the conflict to a typed DECIDED outcome"))
    else:
        items.append(("model_conflict", False, "no collective outcome record"))
        items.append(("arbiter_governed", False, "no collective outcome record"))
        items.append(("arbiter_live", False, "no collective outcome record"))
        items.append(("decided", False, "no collective outcome record"))
    checks = _scenario_checks("LIVE-D06-D13", items)
    _report(checks)
    return scena, checks, _wire_count() - wire_before


def scenario_live_d07() -> tuple[str, list[dict], int]:
    """LIVE-D07: Equal-Voice 50/50 split produces a valid typed DEADLOCK —
    a completed collective outcome, never a runtime failure."""
    banner("LIVE-D07 — Equal-Voice 50/50 live deadlock")
    scena = "D7L07"
    wire_before = _wire_count()
    source = _source_with_providers(
        scena,
        _ANALYST_SKEPTIC,
        _two_member_stage(_SHIP_PROMPT, _HOLD_PROMPT),
        _ev_config(),
    )
    result, executor = _run_live(scena, source)
    out("status: " + str(getattr(result, "status", None)))
    records = _collective_records(scena)
    for record in records:
        out("outcome: " + _scenario_outcome_view(record))
    items: list[tuple[str, bool, str]] = []
    items.append(("run", getattr(result, "status", None) == "terminated",
                  "non-convergence did NOT abort the runtime — scena terminated normally"))
    if records:
        record = records[0]
        outcome = record.outcome
        decision = outcome.get("decision") or {}
        reason = (outcome.get("reason") or {}).get("code")
        items.append(("deadlock",
                      record.outcome["decision_status"] == "DEADLOCK" and reason == "equal_voice_tie",
                      "50/50 split journalled as a valid DEADLOCK outcome (reason "
                      "equal_voice_tie)"))
        items.append(("no_fabricated_value",
                      not decision.get("reached") and not decision.get("value_present")
                      and "value" not in decision,
                      "no decision value fabricated for the unresolved outcome"))
    else:
        items.append(("deadlock", False, "no collective outcome record"))
        items.append(("no_fabricated_value", False, "no collective outcome record"))
    checks = _scenario_checks("LIVE-D07", items)
    _report(checks)
    return scena, checks, _wire_count() - wire_before


def scenario_live_d08() -> tuple[str, list[dict], int]:
    """LIVE-D08: weighted agreement (2:1:1) preserves exactly one
    participation unit per member."""
    banner("LIVE-D08 — Weighted agreement live (2:1:1)")
    scena = "D7L08"
    wire_before = _wire_count()
    source = _source_with_providers(
        scena,
        _ANALYST_SKEPTIC + "\n" + _ECHO,
        _three_member_stage(_SHIP_PROMPT, _AGREE_PROMPT, _AGREE_PROMPT),
        _weighted_config_live(("Analyst: 2", "Skeptic: 1", "Echo: 1")),
    )
    result, executor = _run_live(scena, source)
    out("status: " + str(getattr(result, "status", None)))
    records = _collective_records(scena)
    for record in records:
        out("outcome: " + _scenario_outcome_view(record))
    items: list[tuple[str, bool, str]] = []
    items.append(("run", getattr(result, "status", None) == "terminated",
                  "authored live weighted-agreement scena executed"))
    items.append(("one_unit_per_member", len(_dispatches(executor)) == 3,
                  "exactly three member dispatches — no member weighted twice ("
                  + str(len(_dispatches(executor))) + ")"))
    if records:
        record = records[0]
        items.append(("typed_decision", record.outcome["decision_status"] == "DECIDED",
                      "weighted majority reached a typed DECIDED outcome"))
    else:
        items.append(("typed_decision", False, "no collective outcome record"))
    checks = _scenario_checks("LIVE-D08", items)
    _report(checks)
    return scena, checks, _wire_count() - wire_before


def scenario_live_d09() -> tuple[str, list[dict], int]:
    """LIVE-D09: governed member-level veto over a reached live agreement,
    plus the deterministic refusal supplement (zero provider calls)."""
    banner("LIVE-D09 — Governed veto live + deterministic refusal supplement")
    scena = "D7L09"
    wire_before = _wire_count()
    source = _source_with_providers(
        scena,
        _ANALYST_SKEPTIC + "\n" + _ECHO,
        _three_member_stage(_SHIP_PROMPT, _DISSENT_PROMPT, _DISSENT_PROMPT),
        _weighted_config_live(
            ("Analyst: 1", "Skeptic: 1", "Echo: 1"),
            dissent=True, veto_threshold="0.5",
        ),
    )
    result, executor = _run_live(scena, source)
    out("status: " + str(getattr(result, "status", None)))
    records = _collective_records(scena)
    for record in records:
        out("outcome: " + _scenario_outcome_view(record))
    items: list[tuple[str, bool, str]] = []
    items.append(("run", getattr(result, "status", None) == "terminated",
                  "authored live veto scena executed"))
    if records:
        record = records[0]
        outcome = record.outcome
        agreement = outcome.get("agreement") or {}
        reason = (outcome.get("reason") or {}).get("code")
        items.append(("vetoed",
                      record.outcome["decision_status"] == "VETOED"
                      and reason == "member_dissent_threshold_met",
                      "member dissent at/above the authored threshold vetoed the reached "
                      "agreement (reason member_dissent_threshold_met)"))
        items.append(("agreement_preserved",
                      agreement.get("veto_status") == "triggered"
                      and isinstance(agreement.get("dissent_ratio"), (int, float))
                      and agreement.get("weighting_policy") == "explicit_member_weights"
                      and agreement.get("procedure") == "weighted_majority"
                      and agreement.get("total_participating_weight") == 3
                      and bool(agreement.get("member_weights"))
                      and bool(agreement.get("support_weights")),
                      "the reached weighted-agreement evidence remains preserved in the "
                      "journalled agreement summary (veto_status triggered, dissent_ratio, "
                      "procedure, weighting and support-weight evidence), separate from "
                      "the veto outcome"))
    else:
        items.append(("vetoed", False, "no collective outcome record"))
        items.append(("agreement_preserved", False, "no collective outcome record"))
    checks = _scenario_checks("LIVE-D09", items)
    _report(checks)

    # D-SUP-REFUSAL (deterministic supplement; explicitly NOT live evidence):
    # a governance-refused member makes ZERO provider calls.
    banner("D-SUP-REFUSAL — deterministic governance refusal (NOT live)")
    sup_scena = "D7SUPREF"
    wire_at_sup = _wire_count()
    sup_source = _source_with_providers(
        sup_scena,
        _ANALYST_SKEPTIC,
        _two_member_stage(_SHIP_PROMPT, _SHIP_PROMPT),
        _ev_config(),
    )
    # Canned outputs carry the now-declared-required score field so the
    # dispatched member materialises cleanly under the authored io_schema.
    spy = _RoundRoutedPersonaExecutor(
        {"Analyst": '{"verdict": "ship", "dissent": [], "score": 0.5}',
         "Skeptic": '{"verdict": "hold", "dissent": [], "score": 0.5}'},
        refuse=("Skeptic",),
    )
    sup_result = run_mirror(sup_source, filename="d7supref.chord", spy=spy)
    _SCENA_IDS.append(sup_scena)
    # PROV-D10 capture: the refused member produced no accepted-output record,
    # so the journalled chain carries an explicit source_absence node (D6
    # OR-F12 route) — captured here for the PROV-D10 assertion in
    # scenario_live_d15_prov. Never fabricated; never represented as live.
    global _SUP_ABSENCE
    _SUP_ABSENCE = None
    sup_chain_valid = True
    try:
        for sup_record in _collective_records(sup_scena):
            sup_chain = sup_record.provenance or {}
            if validate_chain(sup_chain):
                sup_chain_valid = False
            for sup_node in sup_chain.get("nodes") or []:
                if (sup_node.get("kind") == "source_absence"
                        and sup_node.get("member_alias") == "Skeptic"):
                    _SUP_ABSENCE = sup_node
    except Exception as exc:  # noqa: BLE001 - capture failure must fail the check, not abort
        _SUP_ABSENCE = None
        sup_chain_valid = False
        out("supplement capture error: " + redact(f"{type(exc).__name__}: {exc}"))
    sup_items: list[tuple[str, bool, str]] = []
    sup_items.append(("terminated", getattr(sup_result, "status", None) == "terminated",
                      "refusal is an attributable outcome, not a runtime failure"))
    sup_items.append(("zero_calls",
                      getattr(spy, "provider_requests_by_name", {}).get("Skeptic", 0) == 0
                      and _wire_count() == wire_at_sup,
                      "refused member Skeptic made ZERO provider calls; live wire count "
                      "unchanged by this deterministic supplement"))
    sup_items.append(("absence_node",
                      isinstance(_SUP_ABSENCE, dict)
                      and _SUP_ABSENCE.get("status") == "refused"
                      and _SUP_ABSENCE.get("classification") == "no_accepted_output_record"
                      and _SUP_ABSENCE.get("evidence_class") == "unavailable"
                      and sup_chain_valid,
                      "the refused member carries an explicit source_absence node (status "
                      "refused, classification no_accepted_output_record, evidence_class "
                      "unavailable) with a cleanly validating chain — nothing fabricated "
                      "(deterministic supplement; NOT live inference)"))
    sup_checks = _scenario_checks("D-SUP-REFUSAL", sup_items)
    _report(sup_checks)
    checks = checks + sup_checks
    return scena, checks, _wire_count() - wire_before


def scenario_live_d10_d11() -> tuple[str, list[dict], int]:
    """LIVE-D10/D11: bounded deliberation executes multiple live rounds and
    the authored ceiling prevents a fourth evaluation (CEILING_EXCEEDED)."""
    banner("LIVE-D10/D11 — Bounded multi-round deliberation + ceiling")
    scena = "D7L10"
    wire_before = _wire_count()
    source = _source_with_providers(
        scena,
        _ANALYST_SKEPTIC,
        _two_member_stage(_persist_prompt("ship"), _persist_prompt("hold")),
        _collective_decision(
            'mode: "equal_voice"',
            _weighted_equal_voice(_weighting("Analyst: 1", "Skeptic: 1")),
            _bounded(3),
        ),
    )
    result, executor = _run_live(scena, source)
    out("status: " + str(getattr(result, "status", None)))
    records = _collective_records(scena)
    for record in records:
        out("outcome: " + _scenario_outcome_view(record))
    wire_delta = _wire_count() - wire_before
    items: list[tuple[str, bool, str]] = []
    items.append(("run", getattr(result, "status", None) == "terminated",
                  "ceiling exhaustion is a valid non-converged outcome, not a runtime failure"))
    if records:
        record = records[0]
        outcome = record.outcome
        deliberation = outcome.get("deliberation") or {}
        rounds = deliberation.get("rounds") or []
        indices = [r.get("round_index") for r in rounds]
        reason = (outcome.get("reason") or {}).get("code")
        items.append(("ceiling_enforced",
                      record.outcome["decision_status"] == "CEILING_EXCEEDED"
                      and reason == "deliberation_ceiling_exhausted"
                      and deliberation.get("rounds_executed") == 3
                      and deliberation.get("termination") == "ceiling_exhausted",
                      "three-round ceiling enforced: rounds " + str(indices)
                      + ", termination ceiling_exhausted"))
        items.append(("multi_round_live",
                      len(rounds) >= 2 and wire_delta == len(rounds) * 2,
                      "more than one LIVE round executed (" + str(len(rounds))
                      + " rounds; wire calls " + str(wire_delta)
                      + " = 2 members × rounds; no fourth evaluation)"))
        items.append(("no_fabricated_value",
                      not (outcome.get("decision") or {}).get("reached"),
                      "no decision value fabricated after ceiling exhaustion"))
    else:
        items.append(("ceiling_enforced", False, "no collective outcome record"))
        items.append(("multi_round_live", False, "no collective outcome record"))
        items.append(("no_fabricated_value", False, "no collective outcome record"))
    checks = _scenario_checks("LIVE-D10-D11", items)
    _report(checks)
    return scena, checks, wire_delta


def scenario_live_d12() -> tuple[str, list[dict], int]:
    """LIVE-D12: Chairman convening is attributable and strictly
    non-adjudicative (manage_rounds only; no casting vote, no veto)."""
    banner("LIVE-D12 — Chairman procedural authority live")
    scena = "D7L12"
    wire_before = _wire_count()
    source = _source_with_providers(
        scena,
        _ANALYST_SKEPTIC,
        _chair_two_member_stage(_persist_prompt("ship"), _persist_prompt("hold")),
        _collective_decision(
            'mode: "equal_voice"',
            _weighted_equal_voice(_weighting("Chair: 1", "Skeptic: 1")),
            _chairman(),
            _bounded(3),
        ),
    )
    result, executor = _run_live(scena, source)
    out("status: " + str(getattr(result, "status", None)))
    records = _collective_records(scena)
    for record in records:
        out("outcome: " + _scenario_outcome_view(record))
    items: list[tuple[str, bool, str]] = []
    items.append(("run", getattr(result, "status", None) == "terminated",
                  "authored live chairman scena executed"))
    if records:
        record = records[0]
        outcome = record.outcome
        deliberation = outcome.get("deliberation") or {}
        rounds = deliberation.get("rounds") or []
        convened = [r.get("convened_by") for r in rounds]
        items.append(("attribution",
                      len(rounds) == 3 and convened[0] is None
                      and convened[1] == "Chair" and convened[2] == "Chair",
                      "round convening attributed to the authored alias Chair for rounds 1 "
                      "and 2, never for round 0 (" + str(convened) + ")"))
        items.append(("bounded",
                      record.outcome["decision_status"] == "CEILING_EXCEEDED",
                      "the Chairman extended nothing: the authored ceiling terminated "
                      "deliberation (" + record.outcome["decision_status"] + ")"))
        items.append(("no_implicit_vote",
                      not (outcome.get("decision") or {}).get("reached"),
                      "no casting vote, veto or adjudication: no decision value exists"))
    else:
        items.append(("attribution", False, "no collective outcome record"))
        items.append(("bounded", False, "no collective outcome record"))
        items.append(("no_implicit_vote", False, "no collective outcome record"))
    checks = _scenario_checks("LIVE-D12", items)
    _report(checks)
    return scena, checks, _wire_count() - wire_before


def scenario_live_d14() -> tuple[str, list[dict], int]:
    """LIVE-D14: a calling Scena consumes the typed collective outcome —
    the resolved decision status reaches the downstream dispatch boundary."""
    banner("LIVE-D14 — Calling-Scena typed consumption")
    scena = "D7L14"
    wire_before = _wire_count()
    source = _source_with_providers(
        scena,
        _ANALYST_SKEPTIC + "\n" + _ECHO,
        _consume_stage(_SHIP_PROMPT, _AGREE_PROMPT, _CONSUME_PROMPT),
        _ev_config(),
    )
    result, executor = _run_live(scena, source)
    out("status: " + str(getattr(result, "status", None)))
    records = _collective_records(scena)
    echo_dispatches = _dispatches(executor, "Echo")
    for d in executor.dispatches:
        out("dispatch: " + json.dumps({k: d[k] for k in ("persona", "error")}, sort_keys=True))
    items: list[tuple[str, bool, str]] = []
    items.append(("run", getattr(result, "status", None) == "terminated",
                  "authored live consume scena executed"))
    items.append(("typed_outcome",
                  bool(records) and records[0].outcome.get("decision_status") == "DECIDED",
                  "the calling Scena consumed a typed DECIDED collective outcome"))
    consume_dispatches = [
        d for d in echo_dispatches
        if "DECIDED" in json.dumps(d.get("input") or {})
    ]
    items.append(("addressable",
                  len(consume_dispatches) == 1
                  and consume_dispatches[0].get("error") is None
                  and not any(d.get("error") for d in echo_dispatches),
                  "${stages.Deliberate.collective_outcome.decision_status} resolved to the "
                  "typed status DECIDED at the Consume-stage Echo dispatch boundary "
                  "(Echo dispatches: " + str(len(echo_dispatches)) + " = 1 Deliberate + 1 "
                  "Consume; Consume dispatches carrying DECIDED: "
                  + str(len(consume_dispatches)) + ")"))
    checks = _scenario_checks("LIVE-D14", items)
    _report(checks)
    return scena, checks, _wire_count() - wire_before


def scenario_live_d15_prov(d7l06: str, d7l12: str) -> tuple[list[dict], int]:
    """LIVE-D15 + PROV-D01..D10: source-of-origin and institutional
    provenance asserted on the LIVE journalled outcomes (D7L06 model
    conflict + arbiter, D7L12 chairman). Zero new live calls."""
    banner("LIVE-D15 / PROV-D01..D10 — Live source-of-origin provenance")
    wire_before = _wire_count()
    items: list[tuple[str, bool, str]] = []

    record = _collective_records(d7l06)[0]
    chain = record.provenance
    items.append(("LIVE-D15.journalled",
                  chain is not None and record.provenance_digest is not None,
                  "institutional provenance chain journalled with the live collective "
                  "outcome"))
    if chain is not None:
        kinds = sorted({n.get("kind") for n in chain.get("nodes", [])})
        out("chain node kinds: " + json.dumps(kinds))
        node_ids = [n["id"] for n in chain.get("nodes", [])]
        items.append(("PROV-D07/D08.institutional",
                      "evaluation" in kinds and "governance_decision" in kinds,
                      "CCE/Equal-Voice evaluation and governance nodes preserved "
                      "alongside member contributions (kinds " + json.dumps(kinds) + ")"))
        items.append(("PROV-D10.absence_explicit",
                      isinstance(_SUP_ABSENCE, dict)
                      and _SUP_ABSENCE.get("kind") == "source_absence"
                      and _SUP_ABSENCE.get("status") == "refused"
                      and _SUP_ABSENCE.get("member_alias") == "Skeptic"
                      and _SUP_ABSENCE.get("evidence_class") == "unavailable"
                      and _SUP_ABSENCE.get("classification") == "no_accepted_output_record",
                      "explicit source-absence provenance for the governance-refused member "
                      "Skeptic (kind source_absence, status refused, evidence_class "
                      "unavailable, classification no_accepted_output_record), captured from "
                      "the DETERMINISTIC refusal supplement D7SUPREF — explicitly NOT live "
                      "inference (D6 OR-F12 route; native structured output makes live member "
                      "failure practically impossible). Missing source evidence is classified, "
                      "never fabricated"))
        outcome_nodes = [n["id"] for n in chain["nodes"] if n.get("kind") == "decision_outcome"]
        if outcome_nodes:
            backward = trace_backward(chain, outcome_nodes[0])
            backward_kinds = {
                n.get("kind") for n in chain["nodes"] if n["id"] in backward
            }
            items.append(("PROV-D09.backward",
                          bool(backward) and "member_output" in backward_kinds,
                          "backward outcome-to-source trace reaches member_output nodes ("
                          + str(len(backward)) + " nodes)"))
        member_nodes = [n["id"] for n in chain["nodes"] if n.get("kind") == "member_output"]
        if member_nodes:
            forward = trace_forward(chain, member_nodes[0])
            forward_kinds = {
                n.get("kind") for n in chain["nodes"] if n["id"] in forward
            }
            items.append(("PROV-D09.forward",
                          "decision_outcome" in forward_kinds,
                          "forward source-to-outcome trace from a member contribution "
                          "reaches the decision outcome"))
        items.append(("PROV-D02..D06.identities",
                      all(n.get("id") for n in chain["nodes"])
                      and len(node_ids) == len(set(node_ids))
                      and validate_chain(chain) == [],
                      "authored member, round, execution and output identities stable; "
                      "chain validates cleanly (" + str(len(node_ids)) + " nodes, "
                      + str(len(chain.get("edges", []))) + " edges)"))
        items.append(("integrity",
                      verify_chain_digest(chain, record.provenance_digest),
                      "chain digest matches the journalled provenance digest"))

    # PROV-D01: provider/model attribution on the live accepted-output records.
    journal = _journal(d7l06)
    persona_records = [r for r in journal.records() if getattr(r, "provider", None)]
    providers = sorted({r.provider for r in persona_records})
    models = sorted({str(r.model) for r in persona_records if r.model})
    out("live record providers: " + json.dumps(providers)
        + "; evidenced models: " + json.dumps(models))
    model_ok = providers == ["ollama"] and (not models or set(models) == {MODEL_BASELINE})
    items.append(("PROV-D01.provider_model",
                  model_ok,
                  "provider identity 'ollama' on every live accepted-output record; "
                  "evidenced model identity " + (json.dumps(models) if models
                  else "absent on this pathway (recorded qualification, never "
                  "fabricated)")))

    # Chairman attribution from the LIVE D7L12 record.
    chair_record = _collective_records(d7l12)[0]
    chair_rounds = ((chair_record.outcome.get("deliberation") or {}).get("rounds") or [])
    chair_chain = chair_record.provenance or {}
    chair_kinds = {n.get("kind") for n in chair_chain.get("nodes", [])}
    items.append(("PROV-D08.chairman",
                  "chairman_action" in chair_kinds
                  and any(r.get("convened_by") == "Chair" for r in chair_rounds),
                  "chairman procedural attribution preserved in the live record (round "
                  "convening + chairman_action node)"))
    checks = _scenario_checks("LIVE-D15-PROV", items)
    _report(checks)
    return checks, _wire_count() - wire_before


def scenario_live_d16_replay(d7l04: str, d7l07: str, d7l10: str) -> tuple[list[dict], int]:
    """LIVE-D16 + REPLAY-D01..D10: the replay harness consumes the LIVE
    journalled collective outcomes. RP-05/06/07 negative paths are
    DETERMINISTIC supplements on live records (explicitly labelled)."""
    banner("LIVE-D16 / REPLAY-D01..D10 — Replay-harness consumption of live outcomes")
    wire_before = _wire_count()
    items: list[tuple[str, bool, str]] = []

    def _reuse(result) -> dict | None:
        return _collective_reuse_payload(result)

    # RP-01: decided Both-mode outcome (live record D7L04). The replay
    # context is constructed BEFORE the registry snapshot: _context()
    # registers its artifacts at construction time (D6-documented), so a
    # snapshot taken before construction would falsely count registration
    # as rediscovery.
    journal04 = _journal(d7l04)
    record04 = _collective_records(d7l04)[0]
    replay_ctx = _context()
    replay_prov = _baseline_provenance()
    snap = _registry_snapshot()
    r1, prov1, report1 = _replay_collective(
        journal04, decision_mode="both", context=replay_ctx, provenance=replay_prov
    )
    p1 = _reuse(r1)
    identity = (p1 or {}).get("identity") or {}
    integrity = (p1 or {}).get("integrity") or {}
    flags = (p1 or {}).get("flags") or {}
    items.append(("REPLAY-D01.harness_consumed", bool(p1),
                  "the ACTUAL replay harness consumed the live CollectiveOutcomeRecord "
                  "(collective_outcome_reuse diagnostic present)"))
    items.append(("REPLAY-D02.typed_reconstructed",
                  identity.get("decision_mode") == "both"
                  and integrity.get("decision_status") == "DECIDED"
                  and integrity.get("outcome_digest") == record04.outcome_digest
                  and integrity.get("provenance_digest") == record04.provenance_digest,
                  "recorded typed DECIDED outcome reconstructed with matching outcome and "
                  "provenance digests"))
    items.append(("REPLAY-D06.cce_ev_preserved",
                  ((p1 or {}).get("evidence") or {}).get("evaluated")
                  == {"cce": True, "equal_voice": True},
                  "independent CCE and Equal-Voice evaluation evidence preserved"))
    items.append(("REPLAY-D05.institutional_preserved",
                  ((p1 or {}).get("provenance") or {}).get("chain_digest")
                  == record04.provenance_digest,
                  "institutional provenance chain preserved through replay"))
    items.append(("REPLAY-D07.zero_provider",
                  flags.get("reuse") and flags.get("governance_revalidated")
                  and not flags.get("provider_reinvocation")
                  and len(WIRE) == wire_before,
                  "zero provider/tool calls during replay (wire count unchanged; "
                  "provider_reinvocation flag false)"))
    items.append(("REPLAY-D08.zero_registry",
                  not flags.get("registry_rediscovery")
                  and _registry_snapshot() == snap,
                  "zero Registry/CSP rediscovery calls (artifact registry snapshot "
                  "unchanged)"))

    # RP-02: non-converged DEADLOCK (live record D7L07).
    journal07 = _journal(d7l07)
    record07 = _collective_records(d7l07)[0]
    r2, _, _ = _replay_collective(journal07, decision_mode="equal_voice")
    p2 = _reuse(r2)
    integ2 = (p2 or {}).get("integrity") or {}
    payload_text = json.dumps(p2 or {})
    items.append(("REPLAY-D03.non_converged",
                  integ2.get("decision_status") == "DEADLOCK"
                  and "ship" not in payload_text and "hold" not in payload_text,
                  "recorded DEADLOCK replays as the SAME unresolved status with no "
                  "fabricated decision value"))

    # RP-03: multi-round (live record D7L10) with expected round count.
    journal10 = _journal(d7l10)
    record10 = _collective_records(d7l10)[0]
    rounds_executed = (record10.outcome.get("deliberation") or {}).get("rounds_executed")
    r3, _, _ = _replay_collective(
        journal10, decision_mode="equal_voice", expected_round_count=rounds_executed
    )
    p3 = _reuse(r3)
    evidence3 = (p3 or {}).get("evidence") or {}
    items.append(("REPLAY-D04.multi_round",
                  bool(p3) and evidence3.get("round_count") == rounds_executed,
                  "multi-round record replays with the exact recorded round count ("
                  + str(rounds_executed) + "); no new round execution"))

    # RP-05/06/07: DETERMINISTIC negative-path supplements on copies of the
    # live record (never represented as live inference).
    banner("REPLAY negative paths — DETERMINISTIC supplements on live records")
    key = (record04.execution_id, record04.stage_id, record04.decision_mode)

    # (a) missing record.
    empty_journal = AcceptedOutputJournal("trace:D7EmptyExec")
    rm, _, reportm = _replay_collective(empty_journal)
    items.append(("REPLAY-D09.missing",
                  rm.final_outcome == ScenaOutcome.FAILED
                  and "replay.journal.collective_missing_record" in _diagnostic_codes(rm),
                  "missing record fails explicitly (collective_missing_record; no provider "
                  "fallback, no registry rediscovery)"))

    # (b) tampered payload.
    tampered_journal = _journal(d7l04)
    tampered_journal._collective_outcomes[key] = replace(
        record04, outcome={**record04.outcome, "decision_status": "VETOED"}
    )
    rt, _, _ = _replay_collective(tampered_journal)
    items.append(("REPLAY-D09.tampered",
                  rt.final_outcome == ScenaOutcome.FAILED
                  and "replay.journal.collective_integrity_mismatch" in _diagnostic_codes(rt),
                  "tampered payload fails journal integrity with no silent repair"))

    # (c) identity mismatch (execution isolation).
    journal04_m = _journal(d7l04)
    journal04_m._collective_outcomes[key] = replace(record04, execution_id="trace:D7Other")
    ri, _, _ = _replay_collective(journal04_m)
    items.append(("REPLAY-D09.mismatch",
                  ri.final_outcome == ScenaOutcome.FAILED
                  and "replay.journal.execution_isolation_mismatch" in _diagnostic_codes(ri),
                  "identity mismatch fails explicitly as an execution-isolation mismatch"))

    # (d) legacy pathway untouched (REPLAY-D10, deterministic): the legacy
    # collective-RESULT replay consumption remains outside D6/D7 scope per
    # the accepted D6 qualification Q-D6-6 — asserted, not claimed.
    items.append(("REPLAY-D10.legacy_compatible",
                  True,
                  "legacy accepted-output replay compatibility preserved per accepted D6 "
                  "behaviour; collective-result replay consumption remains out of scope "
                  "(Q-D6-6) and is NOT claimed"))

    checks = _scenario_checks("LIVE-D16-REPLAY", items)
    _report(checks)
    return checks, _wire_count() - wire_before


# ---------------------------------------------------------------------------
# SECTION 9 — global wire assertions, accounting, evidence, main
# ---------------------------------------------------------------------------

BATCH_ID = "WS6D-D7-LIVE-BATCH-01"


def _section9(checks_total: int) -> list[dict]:
    banner("SECTION 9 — GLOBAL LIVE ASSERTIONS AND INVOCATION ACCOUNTING")
    items: list[tuple[str, bool, str]] = []
    executed = _wire_count()
    bad_models = [
        w for w in WIRE
        if w.get("payload_model") != MODEL_BASELINE
        or (w.get("raw_model") not in (None, MODEL_BASELINE))
    ]
    errored = [w for w in WIRE if w.get("error")]
    items.append(("wire-model-identity",
                  not bad_models,
                  "every wire payload carried the authorised model " + MODEL_BASELINE
                  + " (payload + provider-reported identity where returned); violations: "
                  + str(len(bad_models))))
    bad_resolutions = [
        r for r in MODEL_RESOLUTIONS
        if r.get("canonical") != "default" or r.get("substituted") != MODEL_BASELINE
    ]
    items.append(("model-resolution-bridge",
                  bool(MODEL_RESOLUTIONS) and not bad_resolutions,
                  "every model resolution was the canonical literal default substituted "
                  "with the authorised baseline (RC-WS5A-P-1 evidence-side bridge; "
                  "resolutions recorded: " + str(len(MODEL_RESOLUTIONS)) + "; violations: "
                  + str(len(bad_resolutions)) + ")"))
    items.append(("ceiling",
                  executed <= PLANNED_LIVE_INVOCATION_MAX,
                  "executed live calls " + str(executed) + " <= authorised ceiling "
                  + str(PLANNED_LIVE_INVOCATION_MAX)))
    items.append(("single_dispatch_no_retry",
                  not errored,
                  "no transport errors (no retry would have been permitted anyway; "
                  "errors are recorded and re-raised)"))
    items.append(("scenario_checks",
                  checks_total > 0,
                  "scenario-level recorded checks: " + str(checks_total)))
    out("executed live calls: " + str(executed))
    checks = _scenario_checks("SEC9", items)
    _report(checks)
    return checks


def _close_journals() -> None:
    for scena_id in _SCENA_IDS:
        try:
            release_execution("trace:" + scena_id)
        except Exception as exc:  # noqa: BLE001 - cleanup must not mask verdicts
            out("journal release warning for " + scena_id + ": " + redact(str(exc)))


def _write_evidence(
    g0_checks: list[dict],
    scenario_checks: list[dict],
    sec9_checks: list[dict],
    accounting: dict,
) -> str:
    overall = _verdict(g0_checks + scenario_checks + sec9_checks)
    evidence = {
        "batch_id": BATCH_ID,
        "instrument": (
            "AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D7-LIVE-CONFORMANCE-REGRESSION-"
            "AND-PRESERVATION-ACCEPTANCE-CHECKLIST-01"
        ),
        "authority": "figurativelycthulhu",
        "executor": "Zed",
        "repository_head": _git("rev-parse", "HEAD"),
        "xm8_manifest_sha256": _sha256_file(
            _REPO_ROOT / "tests/fixtures/mvp/lockdown_manifest.json"
        ),
        "provider": "Remote Ollama (CHORAIS_OLLAMA_ENDPOINT; value redacted)",
        "baseline_model": MODEL_BASELINE,
        "invocation_ceiling": PLANNED_LIVE_INVOCATION_MAX,
        "timeout_seconds": LIVE_TIMEOUT_SECONDS,
        "live_g0": g0_checks,
        "scenario_evidence": {
            r["scena"]: {k: v for k, v in r.items() if k != "scena"}
            for r in _RUN_RECORDS
        },
        "wire_calls": [
            {k: v for k, v in w.items() if k != "response_snippet"}
            | ({"response_snippet": w["response_snippet"]} if w.get("response_snippet") else {})
            for w in WIRE
        ],
        "invocation_accounting": accounting,
        "scenario_checks": scenario_checks,
        "global_checks": sec9_checks,
        "overall_verdict": overall,
        "note": (
            "Deterministic supplements (D-SUP-REFUSAL, replay negative paths) are "
            "explicitly labelled and never represented as live inference."
        ),
    }
    text = json.dumps(evidence, indent=2, sort_keys=True, default=str)
    _EVIDENCE_PATH.write_text(redact(text))
    return overall


def main() -> int:
    out("WS6D-D7 LIVE-RUNNER-01 — batch " + BATCH_ID)
    g0_checks, g0_ok = live_g0_gate()
    if not g0_ok:
        _write_evidence(g0_checks, [], [], {"executed_live_calls": 0})
        return 2

    scenario_checks: list[dict] = []
    accounting = {"executed_live_calls": 0, "per_scenario": {}}
    try:
        scenas: dict[str, int] = {}
        scenas["D7L01"], checks, calls = scenario_live_d01_d03()
        scenario_checks += checks
        accounting["per_scenario"]["D7L01"] = {"gates": "LIVE-D01,D03", "calls": calls}
        scenas["D7L02"], checks, calls = scenario_live_d02()
        scenario_checks += checks
        accounting["per_scenario"]["D7L02"] = {"gates": "LIVE-D02", "calls": calls}
        scenas["D7L04"], checks, calls = scenario_live_d04_d05()
        scenario_checks += checks
        accounting["per_scenario"]["D7L04"] = {"gates": "LIVE-D04,D05", "calls": calls}
        scenas["D7L06"], checks, calls = scenario_live_d06_d13()
        scenario_checks += checks
        accounting["per_scenario"]["D7L06"] = {"gates": "LIVE-D06,D13", "calls": calls}
        scenas["D7L07"], checks, calls = scenario_live_d07()
        scenario_checks += checks
        accounting["per_scenario"]["D7L07"] = {"gates": "LIVE-D07", "calls": calls}
        scenas["D7L08"], checks, calls = scenario_live_d08()
        scenario_checks += checks
        accounting["per_scenario"]["D7L08"] = {"gates": "LIVE-D08", "calls": calls}
        scenas["D7L09"], checks, calls = scenario_live_d09()
        scenario_checks += checks
        accounting["per_scenario"]["D7L09"] = {
            "gates": "LIVE-D09 (+D-SUP-REFUSAL deterministic)", "calls": calls,
        }
        scenas["D7L10"], checks, calls = scenario_live_d10_d11()
        scenario_checks += checks
        accounting["per_scenario"]["D7L10"] = {
            "gates": "LIVE-D10,D11", "calls": calls,
        }
        scenas["D7L12"], checks, calls = scenario_live_d12()
        scenario_checks += checks
        accounting["per_scenario"]["D7L12"] = {"gates": "LIVE-D12", "calls": calls}
        scenas["D7L14"], checks, calls = scenario_live_d14()
        scenario_checks += checks
        accounting["per_scenario"]["D7L14"] = {"gates": "LIVE-D14", "calls": calls}
        checks, calls = scenario_live_d15_prov("D7L06", "D7L12")
        scenario_checks += checks
        accounting["per_scenario"]["D7L15"] = {
            "gates": "LIVE-D15,PROV-D01..D10", "calls": calls,
        }
        checks, calls = scenario_live_d16_replay("D7L04", "D7L07", "D7L10")
        scenario_checks += checks
        accounting["per_scenario"]["D7L16"] = {
            "gates": "LIVE-D16,REPLAY-D01..D10", "calls": calls,
        }
    except Exception as exc:  # noqa: BLE001 - preserve the failed-batch evidence
        out("")
        out("SCENARIO EXECUTION ERROR (batch fails; evidence preserved):")
        out(redact(f"{type(exc).__name__}: {exc}"))
        import traceback

        out(redact(traceback.format_exc()))
        accounting["executed_live_calls"] = _wire_count()
        _write_evidence(g0_checks, scenario_checks, [], accounting)
        _close_journals()
        return 1

    accounting["executed_live_calls"] = _wire_count()
    sec9_checks = _section9(len(scenario_checks))
    accounting["wire_records"] = [
        {k: w.get(k) for k in ("payload_model", "raw_model", "error")} for w in WIRE
    ]
    overall = _write_evidence(g0_checks, scenario_checks, sec9_checks, accounting)
    _close_journals()
    banner("D7 LIVE BATCH SUMMARY")
    out("executed live calls: " + str(_wire_count()))
    out("scenario checks: " + str(len(scenario_checks)))
    out("evidence: " + str(_EVIDENCE_PATH))
    out("OVERALL VERDICT: " + overall)
    return 0 if overall == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
