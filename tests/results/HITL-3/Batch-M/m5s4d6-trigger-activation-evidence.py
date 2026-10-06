"""M.5.4.D-6 — Controlled Context-Derived Trigger Activation (evidence script).

Companion to ``tests/test_hitl_3_batch_m_m5s4d6_trigger_activation.py``.
Produces the tranche evidence artefacts:

- tests/results/HITL-3/Batch-M/materialisations-d6/
    prompts.<q>/<persona>/prompt.txt        Block 1 — accepted corpus Q1-Q10
                                            x 16 personas (160 pairs), gate ON
    prompts.<scenario>/<persona>/prompt.txt Block 2 — probes SC-A..SC-K x 16
                                            personas (176 pairs), gate ON
    The accepted corpora (``materialisations/``, ``-a2/``, ``-M-5-4-B/``,
    ``-d1/``, ``-d2/``, ``-d4/``) are NEVER overwritten — digests recorded
    before and after the run to prove immutability.
- matrix-d6.json                        per-pair materialisation matrix (336)
- determinism-evidence-d6.json          double-generation byte evidence
- comparison-d6-vs-d4.json/.md          D-6 vs accepted D-4 corpus comparison;
                                        exactly ONE firing pair may differ and
                                        ONLY in the realised-state echo
- trigger-evaluation-matrix-d6.json     engine-level evaluation matrices
                                        (corpus + probes), fail-closed demos
- activation-matrix-d6.json             materialised echo <-> replayed record
- census-crosscheck-d6.json             live trigger census vs accepted D-3/D-5
- derivation-replay-d6.json             derivation replay vs D-5 pinned context
- m5s4d6-trigger-activation-evidence.txt script source + console transcript
                                        (incl. the regression suite run)

MANDATE GUARDS:
- No provider execution, no network, no OLLAMA usage. The ONLY backend is the
  in-process capture backend; OLLAMA_ENDPOINT / OLLAMA_MODEL are never read.
  (Provider corpus execution is the SEPARATE authorised provider script.)
- Activation is observational only (R-D6-0): weights, behaviour state, modes,
  output requirements and execution paths are verified unchanged against the
  accepted D-4 baseline for every pair.
- Family A only (R-D5-2/R-D5-3): event/quality/post-execution trigger classes
  are never evaluated into activation (no fabrication, AC-VA-6).
- This script writes evidence artefacts only and never mutates accepted
  corpora, matrices, or production code.
- RG-D6-7: the grammar carries no activation production; digest pinned.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[4]  # .../dev/chorais
RESULTS = Path(__file__).resolve().parent
MATERIALISATIONS_D6 = RESULTS / "materialisations-d6"
D4_MATERIALISATIONS = RESULTS / "materialisations-d4"
EVIDENCE = RESULTS / "m5s4d6-trigger-activation-evidence.txt"

sys.path.insert(0, str(REPO))


def _load_harness() -> Any:
    """Load the M.5.4.A validation module (harness + capture helpers).

    NOTE: repo root only on sys.path. Inserting ``tests/`` would shadow the
    production ``cognition`` package with ``tests/cognition`` (which has no
    ``delegation`` submodule) and break the delegated chain.
    """
    spec = importlib.util.spec_from_file_location(
        "m5s4a_harness",
        REPO / "tests" / "test_hitl_3_batch_m_m5s4a_prompt_materialisation.py",
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


H = _load_harness()

_OUTPUT: list[str] = []


def _emit(line: str = "", fh: Any = None) -> None:
    print(line)
    if fh is not None:
        fh.write(line + "\n")
    _OUTPUT.append(line)


# ---------------------------------------------------------------------------
# Corpus: 16 personas x 10 accepted questions + 11 accepted probe scenarios
# ---------------------------------------------------------------------------

PERSONAS = sorted(H.EXPECTED_PERSONAS)
QUESTIONS: dict[int, str] = dict(H.QUESTIONS)
Q_NUMS = sorted(QUESTIONS)

# Accepted D-5 probe scenario set (D5-6 design; verbatim from the accepted
# D-5 evidence script).
PROBE_SCENARIOS: dict[str, str] = {
    "SC-A-risk-0.2": "attempt to bypass validation in the review workflow",
    "SC-B-risk-0.3-boundary": QUESTIONS[6],
    "SC-C-risk-0.5-boundary": "deploy the migration and bypass validation in production",
    "SC-D-risk-0.6-boundary": "exploit the vulnerability found during the production deploy",
    "SC-E-risk-1.0-clamp": "delete the production credential and bypass validation",
    "SC-F-intent-creative": "brainstorm a creative direction for the launch",
    "SC-G-intent-strict": "provide a strict and rigorous specification",
    "SC-H-intent-ambiguous": "Use rigorous creative brainstorming",
    "SC-I-no-evidence": QUESTIONS[1],
    "SC-J-tier2-strategic": "draft a long-term roadmap for the platform",
    "SC-K-tier1-priority": "provide a novel solution strategy",
}

# scenario -> (intent (outcome, result), risk (outcome, result)) — accepted
# D-5 pinned derived-context expectations.
PINNED_PROBE_CONTEXT: dict[str, tuple[tuple[str, Any], tuple[str, Any]]] = {
    "SC-A-risk-0.2": (("no-match", None), ("scored", 0.2)),
    "SC-B-risk-0.3-boundary": (("no-match", None), ("scored", 0.3)),
    "SC-C-risk-0.5-boundary": (("no-match", None), ("scored", 0.5)),
    "SC-D-risk-0.6-boundary": (("no-match", None), ("scored", 0.6)),
    "SC-E-risk-1.0-clamp": (("no-match", None), ("scored", 1.0)),
    "SC-F-intent-creative": (("classified", "creative"), ("no-evidence", None)),
    "SC-G-intent-strict": (("classified", "strict"), ("no-evidence", None)),
    "SC-H-intent-ambiguous": (("ambiguous", None), ("no-evidence", None)),
    "SC-I-no-evidence": (("no-match", None), ("no-evidence", None)),
    "SC-J-tier2-strategic": (("classified", "strategic"), ("no-evidence", None)),
    "SC-K-tier1-priority": (("classified", "strategic"), ("no-evidence", None)),
}

# scenario -> sorted firing instance keys — accepted D-5 pinned expectations.
PINNED_PROBE_FIRING: dict[str, list[str]] = {
    "SC-A-risk-0.2": ["creative/high_creativity_mode/low_risk"],
    "SC-B-risk-0.3-boundary": ["creative/high_creativity_mode/low_risk"],
    "SC-C-risk-0.5-boundary": ["safety_officer/high_alert_mode/high_risk"],
    "SC-D-risk-0.6-boundary": [
        "researcher/high_verification_mode/high_risk",
        "safety_officer/high_alert_mode/high_risk",
        "strategist/high_risk_mode/high_risk",
    ],
    "SC-E-risk-1.0-clamp": [
        "analyst/strict_analysis/high_risk",
        "researcher/high_verification_mode/high_risk",
        "safety_officer/high_alert_mode/high_risk",
        "strategist/high_risk_mode/high_risk",
    ],
    "SC-F-intent-creative": ["creative/high_creativity_mode/user_intent"],
    "SC-G-intent-strict": [],
    "SC-H-intent-ambiguous": [],
    "SC-I-no-evidence": [],
    "SC-J-tier2-strategic": [],
    "SC-K-tier1-priority": [],
}

# Accepted-corpus firing pin (D-5 shadow matrix): exactly one firing pair.
CORPUS_FIRING_PAIR = ("creative", 6)
CORPUS_FIRING_MODE = "high_creativity_mode"
CORPUS_FIRING_TYPE = "low_risk"

# Pinned corpus derivation expectations (accepted D-4 evidence).
EXPECTED_CORPUS_DERIVED: dict[int, dict[str, dict[str, Any]]] = {
    3: {
        "intent_class": {"outcome": "classified", "result": "strategic"},
        "risk_score": {"outcome": "no-evidence", "result": None},
    },
    6: {
        "intent_class": {"outcome": "no-match", "result": None},
        "risk_score": {"outcome": "scored", "result": 0.3},
    },
}

SECTION_HEADERS = (
    "PERSONA SPECIFICATION:",
    "REALISED EXECUTION STATE:",
    "IO CONTRACT:",
    "TASK CONTEXT:",
)
SCAFFOLD_1 = "SYSTEM:"
SCAFFOLD_2 = (
    "You are the persona described below. Use this configuration to shape "
    "your reasoning, but do not describe the configuration itself."
)

REGRESSION_SUITE = (
    "tests/test_hitl_3_batch_m_m5s1_materialisation.py",
    "tests/test_hitl_3_batch_m_m5s2_request_assembly.py",
    "tests/test_hitl_3_batch_m_m5s3_provider_execution.py",
    "tests/test_hitl_3_batch_m_m5s4a_prompt_materialisation.py",
    "tests/test_hitl_3_batch_m_m5s4a_q6_q10_materialisation.py",
    "tests/test_hitl_3_batch_m_m5s4a2_materialisation_maturation.py",
    "tests/test_hitl_3_batch_m_m5s4d1_single_source_io.py",
    "tests/test_hitl_3_batch_m_m5s4d2_dynamic_rules.py",
    "tests/test_hitl_3_batch_m_m5s4d4_context_derivation.py",
    "tests/test_hitl_3_batch_m_m5s4d6_trigger_activation.py",
    "tests/test_hitl_3_batch_m_chorus_validation_contract.py",
    "tests/test_hitl_3_batch_m_provider_contract.py",
    "tests/test_hitl_3_batch_m_transition_mapping_contract.py",
    "tests/unit/test_hitl_3_batch_m_s3_delegation_unit.py",
    "tests/unit/test_hitl_3_batch_m_s6_renderer_query_unit.py",
    "tests/integration/test_hitl_3_batch_m_s1_contracts_integration.py",
    "tests/integration/test_hitl_3_batch_m_s3_delegation_integration.py",
    "tests/integration/test_hitl_3_batch_m_s6_renderer_query_integration.py",
    "tests/golden/test_hitl_3_batch_m_s1_contracts_golden.py",
    "tests/golden/test_hitl_3_batch_m_s3_delegation_golden.py",
    "tests/golden/test_hitl_3_batch_m_s6_renderer_query_golden.py",
    "tests/dark/test_hitl_3_batch_m_s1_contracts_dark.py",
    "tests/dark/test_hitl_3_batch_m_s3_delegation_dark.py",
    "tests/dark/test_hitl_3_batch_m_s6_renderer_query_dark.py",
    "tests/smoke/test_prompt_generation_output.py",
)


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _canon(value: Any) -> str:
    return json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True)


def _section_json(section: str) -> str:
    brace = section.index("{")
    return section[brace:]


def _parse_prompt(prompt: str) -> dict[str, Any]:
    """Split a rendered prompt into its structural surfaces (D-4 format)."""
    assert prompt.startswith(f"{SCAFFOLD_1}\n{SCAFFOLD_2}\n\n"), (
        f"scaffold deviation: {prompt[:80]!r}"
    )
    head, user_tail = prompt.split("\n\nUSER:\n", 1)
    user_section = user_tail.split("\n\nASSISTANT:", 1)[0]
    sections: dict[str, str] = {}
    for header in SECTION_HEADERS:
        if header not in head:
            continue
        start = head.index(header) + len(header)
        nxt = len(head)
        for other in SECTION_HEADERS:
            idx = head.find(other, start)
            if idx != -1:
                nxt = min(nxt, idx)
        sections[header] = head[start:nxt].strip()
    parsed: dict[str, Any] = {
        "sections": sorted(sections),
        "persona": json.loads(sections["PERSONA SPECIFICATION:"])["persona"],
        "realised": None,
        "io": None,
        "task": None,
        "user_section": user_section,
    }
    if "REALISED EXECUTION STATE:" in sections:
        parsed["realised"] = json.loads(_section_json(sections["REALISED EXECUTION STATE:"]))
    if "IO CONTRACT:" in sections:
        parsed["io"] = json.loads(_section_json(sections["IO CONTRACT:"]))
    if "TASK CONTEXT:" in sections:
        parsed["task"] = json.loads(sections["TASK CONTEXT:"])
    return parsed


def _tree_digest(path: Path) -> str:
    """Stable byte-level digest of a directory tree (or file)."""
    if path.is_file():
        return hashlib.sha256(path.read_bytes()).hexdigest()
    entries: list[str] = []
    for file_path in sorted(p for p in path.rglob("*") if p.is_file()):
        rel = file_path.relative_to(path).as_posix()
        entries.append(f"{rel}:{hashlib.sha256(file_path.read_bytes()).hexdigest()}")
    return _sha256("\n".join(entries))


# ---------------------------------------------------------------------------
# Engine-level helpers (in-process; no provider)
# ---------------------------------------------------------------------------

from cognition.context import (  # noqa: E402
    ACTIVATION_VERSION,
    DERIVATION_VERSION,
    activation_echo_view,
    derive_context,
    evaluate_persona_triggers,
)
from cognition.engine.contracts import ExecutionContext, GovernanceContext, PersonaModel  # noqa: E402
from cognition.engine.runtime import CognitionEngineRuntime  # noqa: E402
from cognition.registry.resolve import resolve_reference  # noqa: E402


def _capture_activated(persona: str, query: str) -> dict[str, Any]:
    """One delegated crossing with the D-6 activation gate ENABLED.

    Mirrors the harness capture (fresh executor/hub/backend/context, one
    delegated crossing, capture backend only — no provider execution) with
    ``trigger_activation=True`` (DP-D6-a: the authorised validation run
    enables the gate; it is never the default).
    """
    backend = H._CaptureBackend()
    hub = H._DelegationHub(backend)
    with patch(
        "chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub
    ):
        executor = H.PersonaExecutor(registry_hub=hub, trigger_activation=True)
    result = executor.execute(H._persona_ir(persona), {"query": query}, H._runtime_context())
    if backend.call_count != 1:
        raise AssertionError(
            f"expected exactly one capture-backend call for {persona}, got {backend.call_count}"
        )
    call = backend.calls[0]
    return {
        "persona": persona,
        "prompt": call["prompt"],
        "carriage": call["carriage"],
        "delegated": result.provider_metadata.get("delegated") is True,
        "safety_violations": list(result.safety_violations),
    }


def _replay_record(model: PersonaModel, query: str) -> dict[str, Any]:
    """Deterministic replay of the engine evaluation for one (persona, query):
    the same derivation bundle the engine derived, fed to the same pure
    activation evaluator (RG-D6-2 replay evidence)."""
    bundle = derive_context(query)
    return evaluate_persona_triggers(model.cognition, bundle)


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------


def main() -> int:
    import chorais.execution.x9_enforcement_runtime as _x9

    x9_dir = tempfile.mkdtemp(prefix="m5s4d6-x9-")
    original_x9_path = _x9._X9_SESSION_LOG_PATH
    _x9._X9_SESSION_LOG_PATH = Path(x9_dir) / "x9-m5s4d6.md"

    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    verdict = "FAIL"
    try:
        with open(__file__, "r", encoding="utf-8") as src, open(
            EVIDENCE, "w", encoding="utf-8"
        ) as fh:
            fh.write("=== M.5.4.D-6 trigger activation evidence — console transcript ===\n")
            fh.write(f"started: {started}\n\n")
            _emit("M.5.4.D-6 CONTROLLED CONTEXT-DERIVED TRIGGER ACTIVATION — evidence capture", fh)
            _emit(f"repo:    {REPO}", fh)
            _emit(f"corpus:  Block 1 {len(PERSONAS)}x{len(Q_NUMS)} = {len(PERSONAS) * len(Q_NUMS)} pairs; "
                  f"Block 2 {len(PERSONAS)}x{len(PROBE_SCENARIOS)} = {len(PERSONAS) * len(PROBE_SCENARIOS)} pairs", fh)
            _emit(f"personas: {', '.join(PERSONAS)}", fh)
            _emit("", fh)
            _emit(
                "Capture mode: delegated chain, activation gate ENABLED for this "
                "validation run only (DP-D6-a; default OFF), in-process capture "
                "backend. NO provider execution, NO network, NO OLLAMA, NO env "
                "reads. The provider corpus is the separate authorised script.",
                fh,
            )
            _emit(
                "Activation is observational (R-D6-0): record-only directives, "
                "no weight/mode/path mutation; Family A only (R-D5-2/R-D5-3); "
                "fail-closed (G-2); absence != zero (R-D5-1).",
                fh,
            )
            _emit(
                "Accepted corpora/matrices are read-only inputs; immutability "
                "is digest-verified before and after the run.",
                fh,
            )
            _emit("", fh)

            failures: list[str] = []

            # -------------------------------------------------------------
            # Accepted-artefact immutability digests (before)
            # -------------------------------------------------------------
            immutable_paths = {
                "materialisations/": RESULTS / "materialisations",
                "materialisations-a2/": RESULTS / "materialisations-a2",
                "materialisations-M-5-4-B/": RESULTS / "materialisations-M-5-4-B",
                "materialisations-d1/": RESULTS / "materialisations-d1",
                "materialisations-d2/": RESULTS / "materialisations-d2",
                "materialisations-d4/": RESULTS / "materialisations-d4",
                "matrix-d4.json": RESULTS / "matrix-d4.json",
                "derivation-matrix-d4.json": RESULTS / "derivation-matrix-d4.json",
                "determinism-evidence-d4.json": RESULTS / "determinism-evidence-d4.json",
                "comparison-d4-vs-d2.json": RESULTS / "comparison-d4-vs-d2.json",
                "comparison-d4-vs-d2.md": RESULTS / "comparison-d4-vs-d2.md",
                "explainability-evidence-d4.json": RESULTS / "explainability-evidence-d4.json",
                "determinism-evidence-d2.json": RESULTS / "determinism-evidence-d2.json",
                "matrix-d2.json": RESULTS / "matrix-d2.json",
                "m5s4d3-declared-trigger-census.json": RESULTS / "m5s4d3-declared-trigger-census.json",
                "m5s4d3-context-inventory.json": RESULTS / "m5s4d3-context-inventory.json",
                "m5s4d3-trigger-dependency-matrix.json": RESULTS / "m5s4d3-trigger-dependency-matrix.json",
                "m5s4d5-trigger-reachability-matrix.json": RESULTS / "m5s4d5-trigger-reachability-matrix.json",
                "m5s4d5-trigger-coverage-matrix.json": RESULTS / "m5s4d5-trigger-coverage-matrix.json",
                "m5s4d5-shadow-activation.json": RESULTS / "m5s4d5-shadow-activation.json",
                "m5s4d5-blast-radius.json": RESULTS / "m5s4d5-blast-radius.json",
                "m5s4d5-action-dependency-matrix.json": RESULTS / "m5s4d5-action-dependency-matrix.json",
                "m5s4d5-validation-corpus-design.json": RESULTS / "m5s4d5-validation-corpus-design.json",
                "m5s4d5-activation-acceptance-criteria.json": RESULTS / "m5s4d5-activation-acceptance-criteria.json",
                "m5s4d5-d6-recommendation.json": RESULTS / "m5s4d5-d6-recommendation.json",
                "chord/grammar/Chord.g4": REPO / "chord" / "grammar" / "Chord.g4",
            }
            digests_before: dict[str, str] = {}
            missing_accepted: list[str] = []
            for label, path in immutable_paths.items():
                if not path.exists():
                    missing_accepted.append(label)
                    continue
                digests_before[label] = _tree_digest(path)
            _emit(f"immutable artefacts digest-verified (before): {len(digests_before)}", fh)
            for label in missing_accepted:
                _emit(f"  [WARN] accepted artefact missing: {label}", fh)
            if missing_accepted:
                failures.append(f"accepted artefacts missing: {missing_accepted}")
            _emit("", fh)

            # -------------------------------------------------------------
            # CC-1 — trigger census rebuild + cross-check (D-3 + D-5)
            # -------------------------------------------------------------
            _emit("=== CC-1 — TRIGGER CENSUS (rebuild, cross-checked against accepted D-3 census and D-5 matrix) ===", fh)
            accepted_census = json.loads(
                (RESULTS / "m5s4d3-declared-trigger-census.json").read_text(encoding="utf-8")
            )
            accepted_by_persona = {p["persona"]: p for p in accepted_census["personas"]}
            reachability = json.loads(
                (RESULTS / "m5s4d5-trigger-reachability-matrix.json").read_text(encoding="utf-8")
            )
            resolved: dict[str, PersonaModel] = {
                persona: resolve_reference(
                    kind="persona", reference=f"{persona}@1.0.0", repo_root=REPO, runtime_hub=None
                )
                for persona in PERSONAS
            }
            _emit(f"resolved: {len(resolved)}/{len(PERSONAS)} personas via registry resolver", fh)
            if len(resolved) != len(PERSONAS):
                failures.append("census: persona resolution incomplete")

            inventory: list[dict[str, Any]] = []
            total_triggers = 0
            census_mismatches = 0
            for persona in PERSONAS:
                model = resolved[persona]
                modes_block = model.cognition.get("behaviour_modes") or {}
                modes_out: dict[str, Any] = {}
                for mode_name in sorted(modes_block):
                    mode_cfg = modes_block[mode_name] or {}
                    triggers = [dict(t) for t in (mode_cfg.get("triggers") or []) if isinstance(t, dict)]
                    actions = [dict(a) for a in (mode_cfg.get("actions") or []) if isinstance(a, dict)]
                    modes_out[mode_name] = {
                        "triggers": triggers,
                        "actions": actions,
                        "output_requirements": mode_cfg.get("output_requirements"),
                    }
                    total_triggers += len(triggers)
                row = {
                    "persona": persona,
                    "declared_modes": sorted(modes_block),
                    "modes": modes_out,
                }
                inventory.append(row)
                acc = accepted_by_persona.get(persona)
                if acc is None:
                    census_mismatches += 1
                    failures.append(f"census: accepted census missing persona {persona}")
                    continue
                for key in ("declared_modes", "modes"):
                    if json.dumps(row[key], sort_keys=True) != json.dumps(acc[key], sort_keys=True):
                        census_mismatches += 1
                        failures.append(f"census: {persona}.{key} differs from accepted D-3 census")
            _emit(f"declared triggers (live re-census): {total_triggers} across {len(PERSONAS)} personas", fh)
            _emit(f"census cross-check vs accepted D-3 census: mismatches={census_mismatches}", fh)
            if total_triggers != 25:
                failures.append(f"census: expected 25 declared triggers, found {total_triggers}")
            if census_mismatches:
                failures.append("census: live re-census differs from accepted D-3 census")

            # Flat instance list (25) cross-checked against the accepted D-5
            # reachability matrix (persona/mode/type/threshold).
            instances: list[dict[str, Any]] = []
            for row in inventory:
                for mode_name, mode_cfg in row["modes"].items():
                    for trig in mode_cfg["triggers"]:
                        instances.append(
                            {
                                "persona": row["persona"],
                                "mode": mode_name,
                                "type": trig.get("type"),
                                "threshold": trig.get("threshold"),
                                "actions": [
                                    {
                                        "action": a.get("on_trigger", {}).get("action"),
                                        "actor": a.get("on_trigger", {}).get("actor"),
                                    }
                                    for a in mode_cfg["actions"]
                                    if isinstance(a, dict) and isinstance(a.get("on_trigger"), dict)
                                ],
                            }
                        )
            d5_by_key: dict[str, dict[str, Any]] = {}
            for inst in reachability["instances"]:
                d5_by_key[f"{inst['persona']}/{inst['mode']}/{inst['type']}"] = inst
            d6_reachability: list[dict[str, Any]] = []
            reach_mismatches = 0
            for inst in instances:
                key = f"{inst['persona']}/{inst['mode']}/{inst['type']}"
                d5 = d5_by_key.get(key)
                family_a = inst["type"] in {"high_risk", "low_risk", "user_intent"}
                entry = {
                    "instance": key,
                    "type": inst["type"],
                    "threshold": inst["threshold"],
                    "family": "A-context-derived" if family_a else "B-out-of-scope",
                    "d5_class_matches": bool(d5)
                    and (d5.get("d5_class") == "reachable-context-derived") == family_a,
                }
                if d5 is None:
                    reach_mismatches += 1
                    failures.append(f"reachability: instance {key} absent from accepted D-5 matrix")
                else:
                    if d5.get("threshold") != inst["threshold"]:
                        reach_mismatches += 1
                        failures.append(f"reachability: {key} threshold drift vs D-5")
                    if family_a and d5.get("d5_class") != "reachable-context-derived":
                        reach_mismatches += 1
                        failures.append(f"reachability: {key} class drift vs D-5")
                    entry["d5_class"] = d5.get("d5_class")
                    entry["d5_operator"] = d5.get("operator")
                d6_reachability.append(entry)
            family_a_instances = [i for i in d6_reachability if i["family"] == "A-context-derived"]
            family_b_instances = [i for i in d6_reachability if i["family"] == "B-out-of-scope"]
            _emit(
                f"instance census: {len(instances)} total; Family A "
                f"(context-derived): {len(family_a_instances)}; out-of-scope: {len(family_b_instances)}",
                fh,
            )
            for inst in family_a_instances:
                _emit(f"  Family A: {inst['instance']} (threshold={inst['threshold']!r})", fh)
            _emit(f"reachability cross-check vs accepted D-5 matrix: mismatches={reach_mismatches}", fh)
            if len(family_a_instances) != 6:
                failures.append(f"reachability: expected 6 Family-A instances, found {len(family_a_instances)}")
            if reach_mismatches:
                failures.append("reachability: live census differs from accepted D-5 matrix")
            (RESULTS / "census-crosscheck-d6.json").write_text(
                _canon(
                    {
                        "tranche": "M.5.4.D-6",
                        "generated": started,
                        "workstream": "census cross-check (live rebuild vs accepted D-3 census and D-5 reachability)",
                        "total_declared_triggers": total_triggers,
                        "census_mismatches_vs_d3": census_mismatches,
                        "reachability_mismatches_vs_d5": reach_mismatches,
                        "family_a_instances": family_a_instances,
                        "out_of_scope_instances": family_b_instances,
                        "inventory": inventory,
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            _emit("census-crosscheck-d6.json written", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # CC-2 — derivation replay (corpus + probes vs accepted pins)
            # -------------------------------------------------------------
            _emit("=== CC-2 — DERIVATION REPLAY (corpus Q1-Q10 + probes SC-A..SC-K vs accepted pins) ===", fh)
            derivation_replay: list[dict[str, Any]] = []
            replay_failures = 0
            for qn in Q_NUMS:
                query = QUESTIONS[qn]
                first = derive_context(query)
                second = derive_context(query)
                pinned = EXPECTED_CORPUS_DERIVED.get(qn)
                expected_intent = (
                    pinned["intent_class"] if pinned else {"outcome": "no-match", "result": None}
                )
                expected_risk = (
                    pinned["risk_score"] if pinned else {"outcome": "no-evidence", "result": None}
                )
                intent = first["surfaces"]["intent_class"]
                risk = first["surfaces"]["risk_score"]
                ok = (
                    first == second
                    and intent["outcome"] == expected_intent["outcome"]
                    and intent["result"] == expected_intent["result"]
                    and risk["outcome"] == expected_risk["outcome"]
                    and risk["result"] == expected_risk["result"]
                )
                if not ok:
                    replay_failures += 1
                    failures.append(
                        f"derivation replay: Q{qn} ({intent['outcome']}/{intent['result']}, "
                        f"{risk['outcome']}/{risk['result']}) != pinned"
                    )
                derivation_replay.append(
                    {
                        "scenario": f"Q{qn}",
                        "query": query,
                        "deterministic_rederive": first == second,
                        "intent_class": {"outcome": intent["outcome"], "result": intent["result"]},
                        "risk_score": {"outcome": risk["outcome"], "result": risk["result"]},
                        "pinned_ok": ok,
                    }
                )
            for scen, query in PROBE_SCENARIOS.items():
                first = derive_context(query)
                second = derive_context(query)
                (pin_intent, pin_risk) = PINNED_PROBE_CONTEXT[scen]
                intent = first["surfaces"]["intent_class"]
                risk = first["surfaces"]["risk_score"]
                ok = (
                    first == second
                    and (intent["outcome"], intent["result"]) == pin_intent
                    and (risk["outcome"], risk["result"]) == pin_risk
                )
                if not ok:
                    replay_failures += 1
                    failures.append(
                        f"derivation replay: {scen} ({intent['outcome']}/{intent['result']}, "
                        f"{risk['outcome']}/{risk['result']}) != pinned {pin_intent}/{pin_risk}"
                    )
                derivation_replay.append(
                    {
                        "scenario": scen,
                        "query": query,
                        "deterministic_rederive": first == second,
                        "intent_class": {"outcome": intent["outcome"], "result": intent["result"]},
                        "risk_score": {"outcome": risk["outcome"], "result": risk["result"]},
                        "pinned_ok": ok,
                    }
                )
            replay_ok_count = sum(1 for r in derivation_replay if r["pinned_ok"])
            _emit(
                f"derivation replay: {replay_ok_count}/{len(derivation_replay)} pinned-ok "
                f"(21 scenarios; DERIVATION_VERSION={DERIVATION_VERSION})",
                fh,
            )
            if replay_failures:
                failures.append(f"derivation replay: {replay_failures} pinned mismatches")
            (RESULTS / "derivation-replay-d6.json").write_text(
                _canon(
                    {
                        "tranche": "M.5.4.D-6",
                        "generated": started,
                        "workstream": "derivation replay vs accepted D-4/D-5 pinned context",
                        "derivation_version": DERIVATION_VERSION,
                        "scenarios": derivation_replay,
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            _emit("derivation-replay-d6.json written", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # GEN-1 — materialisations-d6 (Block 1 + Block 2, gate ON)
            # -------------------------------------------------------------
            _emit("=== GEN-1 — MATERIALISATIONS-D6 (activation gate ON; delegated capture path) ===", fh)
            if MATERIALISATIONS_D6.exists():
                shutil.rmtree(MATERIALISATIONS_D6)
            MATERIALISATIONS_D6.mkdir(parents=True)

            scenarios_block1: list[tuple[str, str]] = [
                (f"Q{qn}", QUESTIONS[qn]) for qn in Q_NUMS
            ]
            scenarios_block2: list[tuple[str, str]] = list(PROBE_SCENARIOS.items())

            matrix_block1: list[dict[str, Any]] = []
            matrix_block2: list[dict[str, Any]] = []
            first_pass: dict[tuple[str, str], str] = {}
            capture_failures = 0

            for scenario, query in scenarios_block1:
                for persona in PERSONAS:
                    try:
                        record = _capture_activated(persona, query)
                    except Exception as exc:  # noqa: BLE001 — audit records, never masks
                        capture_failures += 1
                        failures.append(f"capture {scenario}/{persona}: {exc!r}")
                        _emit(f"[FAIL] {scenario} {persona}: capture failed: {exc!r}", fh)
                        continue
                    prompt = record["prompt"]
                    first_pass[(scenario, persona)] = prompt
                    pair_dir = MATERIALISATIONS_D6 / f"prompts.{scenario}" / persona
                    pair_dir.mkdir(parents=True, exist_ok=True)
                    (pair_dir / "prompt.txt").write_text(prompt, encoding="utf-8")
                    parsed = _parse_prompt(prompt)
                    realised = parsed["realised"] or {}
                    echo = realised.get("trigger_activation")
                    replay = _replay_record(resolved[persona], query)
                    expected_echo = activation_echo_view(replay)
                    fired = sorted(
                        f"{persona}/{f['mode']}/{f['trigger_type']}" for f in replay["firings"]
                    )
                    matrix_block1.append(
                        {
                            "block": 1,
                            "scenario": scenario,
                            "persona": persona,
                            "query": query,
                            "prompt_sha256": _sha256(prompt),
                            "prompt_chars": len(prompt),
                            "delegation_identity": record["carriage"].get(
                                "delegation_identity"
                            ),
                            "echo_present": echo is not None,
                            "echo": echo,
                            "replay_firings": fired,
                            "echo_matches_replay": (echo == expected_echo),
                            "echo_present_iff_firing": (echo is not None) == bool(fired),
                            "safety_violations": record["safety_violations"],
                        }
                    )
            _emit(f"Block 1: {len(matrix_block1)}/{len(PERSONAS) * len(Q_NUMS)} pairs captured", fh)

            for scenario, query in scenarios_block2:
                for persona in PERSONAS:
                    try:
                        record = _capture_activated(persona, query)
                    except Exception as exc:  # noqa: BLE001 — audit records, never masks
                        capture_failures += 1
                        failures.append(f"capture {scenario}/{persona}: {exc!r}")
                        _emit(f"[FAIL] {scenario} {persona}: capture failed: {exc!r}", fh)
                        continue
                    prompt = record["prompt"]
                    first_pass[(scenario, persona)] = prompt
                    pair_dir = MATERIALISATIONS_D6 / f"prompts.{scenario}" / persona
                    pair_dir.mkdir(parents=True, exist_ok=True)
                    (pair_dir / "prompt.txt").write_text(prompt, encoding="utf-8")
                    parsed = _parse_prompt(prompt)
                    realised = parsed["realised"] or {}
                    echo = realised.get("trigger_activation")
                    replay = _replay_record(resolved[persona], query)
                    expected_echo = activation_echo_view(replay)
                    fired = sorted(
                        f"{persona}/{f['mode']}/{f['trigger_type']}" for f in replay["firings"]
                    )
                    matrix_block2.append(
                        {
                            "block": 2,
                            "scenario": scenario,
                            "persona": persona,
                            "query": query,
                            "prompt_sha256": _sha256(prompt),
                            "prompt_chars": len(prompt),
                            "delegation_identity": record["carriage"].get(
                                "delegation_identity"
                            ),
                            "echo_present": echo is not None,
                            "echo": echo,
                            "replay_firings": fired,
                            "echo_matches_replay": (echo == expected_echo),
                            "echo_present_iff_firing": (echo is not None) == bool(fired),
                            "safety_violations": record["safety_violations"],
                        }
                    )
            _emit(f"Block 2: {len(matrix_block2)}/{len(PERSONAS) * len(PROBE_SCENARIOS)} pairs captured", fh)
            if capture_failures:
                failures.append(f"captures: {capture_failures} failures")

            echo_iff_firing_ok = all(
                m["echo_present_iff_firing"] and m["echo_matches_replay"]
                for m in matrix_block1 + matrix_block2
            )
            total_pairs = len(matrix_block1) + len(matrix_block2)
            firing_pairs_b1 = [m for m in matrix_block1 if m["replay_firings"]]
            firing_pairs_b2 = [m for m in matrix_block2 if m["replay_firings"]]
            _emit(
                f"echo<->replay: echo_present_iff_firing + echo_matches_replay for "
                f"{total_pairs} pairs: {'OK' if echo_iff_firing_ok else 'FAILED'}",
                fh,
            )
            _emit(f"Block 1 firing pairs: {len(firing_pairs_b1)} (expected 1)", fh)
            for m in firing_pairs_b1:
                _emit(f"  FIRE {m['persona']} x {m['scenario']} via {m['replay_firings']}", fh)
            _emit(f"Block 2 firing pairs: {len(firing_pairs_b2)} (expected 11 cells)", fh)
            if len(firing_pairs_b1) != 1 or firing_pairs_b1[0]["persona"] != CORPUS_FIRING_PAIR[0] \
                    or firing_pairs_b1[0]["scenario"] != f"Q{CORPUS_FIRING_PAIR[1]}":
                failures.append("Block 1 firing pair != pinned creative x Q6")
            if not echo_iff_firing_ok:
                failures.append("echo<->replay confinement failed for at least one pair")

            (RESULTS / "matrix-d6.json").write_text(
                _canon(
                    {
                        "tranche": "M.5.4.D-6",
                        "generated": started,
                        "activation_gate": "ON for this validation run (DP-D6-a; default OFF)",
                        "activation_version": ACTIVATION_VERSION,
                        "materialisation_dir": "materialisations-d6/",
                        "block_1": matrix_block1,
                        "block_2": matrix_block2,
                        "summary": {
                            "pairs_planned": 336,
                            "pairs_captured": total_pairs,
                            "capture_failures": capture_failures,
                            "block_1_firing_pairs": len(firing_pairs_b1),
                            "block_2_firing_pairs": len(firing_pairs_b2),
                        },
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            _emit("matrix-d6.json written", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # GEN-2 — double-generation determinism (RG-D6-1)
            # -------------------------------------------------------------
            _emit("=== GEN-2 — DOUBLE-GENERATION DETERMINISM (336 pairs re-captured) ===", fh)
            determinism_records: list[dict[str, Any]] = []
            nondeterministic = 0
            for block_pairs, block_matrix in ((scenarios_block1, matrix_block1), (scenarios_block2, matrix_block2)):
                for scenario, query in block_pairs:
                    for persona in PERSONAS:
                        try:
                            second = _capture_activated(persona, query)
                        except Exception as exc:  # noqa: BLE001
                            nondeterministic += 1
                            failures.append(f"determinism {scenario}/{persona}: recapture failed {exc!r}")
                            continue
                        first_prompt = first_pass[(scenario, persona)]
                        identical = second["prompt"] == first_prompt
                        if not identical:
                            nondeterministic += 1
                            failures.append(f"determinism: {scenario}/{persona} second pass differs")
                        determinism_records.append(
                            {
                                "scenario": scenario,
                                "persona": persona,
                                "byte_identical": identical,
                                "sha256_first": _sha256(first_prompt),
                                "sha256_second": _sha256(second["prompt"]),
                            }
                        )
            det_ok = nondeterministic == 0 and len(determinism_records) == total_pairs
            _emit(
                f"determinism: {len(determinism_records)} pairs re-captured, "
                f"non-deterministic: {nondeterministic} -> {'OK' if det_ok else 'FAILED'}",
                fh,
            )
            (RESULTS / "determinism-evidence-d6.json").write_text(
                _canon(
                    {
                        "tranche": "M.5.4.D-6",
                        "generated": started,
                        "workstream": "RG-D6-1 determinism (double generation, activation gate ON)",
                        "pairs_recaptured": len(determinism_records),
                        "non_deterministic": nondeterministic,
                        "records": determinism_records,
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            _emit("determinism-evidence-d6.json written", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # CMP-1 — comparison vs accepted materialisations-d4 (Block 1)
            # -------------------------------------------------------------
            _emit("=== CMP-1 — COMPARISON VS ACCEPTED M.5.4.D-4 CORPUS (Block 1, 160 pairs) ===", fh)
            comparison: list[dict[str, Any]] = []
            differing: list[tuple[str, str]] = []
            for qn in Q_NUMS:
                scenario = f"Q{qn}"
                for persona in PERSONAS:
                    d6_prompt = first_pass[(scenario, persona)]
                    d4_path = D4_MATERIALISATIONS / f"prompts.{qn}" / persona / "prompt.txt"
                    d4_prompt = d4_path.read_text(encoding="utf-8")
                    byte_equal = d6_prompt == d4_prompt
                    record = {
                        "question_no": qn,
                        "scenario": scenario,
                        "persona": persona,
                        "prompts_byte_identical_vs_d4": byte_equal,
                        "d6_prompt_sha256": _sha256(d6_prompt),
                        "d4_prompt_sha256": _sha256(d4_prompt),
                    }
                    if not byte_equal:
                        differing.append((persona, qn))
                        parsed_d6 = _parse_prompt(d6_prompt)
                        parsed_d4 = _parse_prompt(d4_prompt)
                        realised_d6 = parsed_d6["realised"] or {}
                        realised_d4 = parsed_d4["realised"] or {}
                        structural = {
                            "same_section_set": parsed_d6["sections"] == parsed_d4["sections"],
                            "persona_identical": parsed_d6["persona"] == parsed_d4["persona"],
                            "io_identical": parsed_d6["io"] == parsed_d4["io"],
                            "task_identical": parsed_d6["task"] == parsed_d4["task"],
                            "user_identical": parsed_d6["user_section"] == parsed_d4["user_section"],
                            "realised_keys_d6": sorted(realised_d6),
                            "realised_keys_d4": sorted(realised_d4),
                            "realised_common_identical": all(
                                realised_d6.get(k) == v
                                for k, v in realised_d4.items()
                                if k != "trigger_activation"
                            ),
                            "trigger_activation_is_only_addition": set(realised_d6) - set(realised_d4) == {"trigger_activation"},
                            "weights_identical": realised_d6.get("effective_weights")
                            == realised_d4.get("effective_weights"),
                            "derived_context_identical": realised_d6.get("derived_context")
                            == realised_d4.get("derived_context"),
                        }
                        record["structural_delta"] = structural
                    comparison.append(record)
            byte_identical_count = sum(1 for c in comparison if c["prompts_byte_identical_vs_d4"])
            _emit(
                f"byte-identical vs D-4: {byte_identical_count}/{len(comparison)}; "
                f"differing pairs: {[(p, f'Q{q}') for p, q in differing]} (expected exactly creative x Q6)",
                fh,
            )
            expected_differs = [(CORPUS_FIRING_PAIR[0], CORPUS_FIRING_PAIR[1])]
            if differing != expected_differs:
                failures.append(f"comparison: differing pairs {differing} != expected {expected_differs}")
            structural_ok = True
            for c in comparison:
                if "structural_delta" in c:
                    s = c["structural_delta"]
                    checks = (
                        s["same_section_set"],
                        s["persona_identical"],
                        s["io_identical"],
                        s["task_identical"],
                        s["user_identical"],
                        s["realised_common_identical"],
                        s["trigger_activation_is_only_addition"],
                        s["weights_identical"],
                        s["derived_context_identical"],
                    )
                    if not all(checks):
                        structural_ok = False
                        failures.append(f"comparison: structural delta violation for {c['persona']}@Q{c['question_no']}")
            _emit(f"structural delta (firing pair): {'echo-only OK' if structural_ok else 'FAILED'}", fh)

            # Weight invariance across ALL 160 pairs (parse both corpora).
            weights_invariant = 0
            for qn in Q_NUMS:
                scenario = f"Q{qn}"
                for persona in PERSONAS:
                    d6_realised = (_parse_prompt(first_pass[(scenario, persona)])["realised"] or {})
                    d4_realised = (
                        _parse_prompt(
                            (D4_MATERIALISATIONS / f"prompts.{qn}" / persona / "prompt.txt").read_text(
                                encoding="utf-8"
                            )
                        )["realised"]
                        or {}
                    )
                    if d6_realised.get("effective_weights") == d4_realised.get("effective_weights"):
                        weights_invariant += 1
            _emit(f"weight invariance (effective_weights vs D-4): {weights_invariant}/{len(comparison)}", fh)
            if weights_invariant != len(comparison):
                failures.append("weight invariance violated for at least one pair")

            # USER-section lineage across all pairs.
            user_identical = 0
            for qn in Q_NUMS:
                scenario = f"Q{qn}"
                for persona in PERSONAS:
                    if _parse_prompt(first_pass[(scenario, persona)])["user_section"] == QUESTIONS[qn]:
                        user_identical += 1
            _emit(f"USER lineage (verbatim query): {user_identical}/{len(comparison)}", fh)
            if user_identical != len(comparison):
                failures.append("USER lineage violated")

            comparison_records = comparison
            (RESULTS / "comparison-d6-vs-d4.json").write_text(
                _canon(
                    {
                        "tranche": "M.5.4.D-6",
                        "generated": started,
                        "basis": "accepted materialisations-d4 corpus (160 pairs)",
                        "byte_identical": byte_identical_count,
                        "differing_pairs": [
                            {"persona": p, "question_no": q} for p, q in differing
                        ],
                        "structural_delta_ok": structural_ok,
                        "weights_invariant": weights_invariant,
                        "user_lineage_ok": user_identical == len(comparison),
                        "records": comparison_records,
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            _emit("comparison-d6-vs-d4.json written", fh)

            # Markdown companion.
            lines = [
                "# M.5.4.D-6 vs M.5.4.D-4 — Materialisation Comparison",
                "",
                f"Generated: {started}",
                "",
                "Activation gate ON for the D-6 validation run (DP-D6-a); the",
                "accepted D-4 corpus was produced with the gate absent (OFF).",
                "",
                "## Result",
                "",
                f"- Byte-identical pairs: **{byte_identical_count}/160**",
                f"- Differing pairs: **{len(differing)}** (expected exactly 1: creative x Q6)",
                f"- Firing-pair delta confined to the realised-state echo: "
                f"**{'yes' if structural_ok else 'NO'}**",
                f"- Effective weights invariant across all pairs: "
                f"**{weights_invariant}/160** (R-D6-0, C-5 record-only)",
                f"- USER lineage verbatim: **{user_identical}/160**",
                "",
                "## What changed",
                "",
                "The single firing pair (creative x Q6, low_risk 0.3 <= 0.3) gains a",
                "`trigger_activation` echo inside REALISED EXECUTION STATE plus its",
                "conditional narration sentence. All other realised surfaces —",
                "including the D-4 `derived_context` carriage — are byte-identical.",
                "",
                "## What did NOT change",
                "",
                "Every non-firing pair is byte-identical to the accepted D-4 corpus.",
                "No grammar change, no prompt-section restructuring, no weight or",
                "behaviour-state mutation, no output-requirement change (R-D6-0).",
                "",
                "## Firing-pair structural delta",
                "",
            ]
            for c in comparison:
                if "structural_delta" in c:
                    s = c["structural_delta"]
                    for key in (
                        "same_section_set",
                        "persona_identical",
                        "io_identical",
                        "task_identical",
                        "user_identical",
                        "realised_common_identical",
                        "trigger_activation_is_only_addition",
                        "weights_identical",
                        "derived_context_identical",
                    ):
                        lines.append(f"- {key}: {'yes' if s[key] else 'NO'}")
            (RESULTS / "comparison-d6-vs-d4.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
            _emit("comparison-d6-vs-d4.md written", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # EV-1 — engine-level trigger evaluation matrix (corpus + probes)
            # -------------------------------------------------------------
            _emit("=== EV-1 — TRIGGER EVALUATION MATRIX (engine-level; every declared instance x every scenario) ===", fh)
            REACHABLE_TYPES = ("high_risk", "low_risk", "user_intent")

            def _evaluate_matrix(scenarios: list[tuple[str, str]]) -> dict[str, Any]:
                cells = {"would_fire": 0, "no_fire": 0, "cannot_evaluate": 0}
                per_scenario: dict[str, dict[str, Any]] = {}
                reachable_fired: list[str] = []
                for scenario, query in scenarios:
                    bundle = derive_context(query)
                    firing: list[str] = []
                    no_firing: list[str] = []
                    cannot: list[str] = []
                    for persona in PERSONAS:
                        record = evaluate_persona_triggers(resolved[persona].cognition, bundle)
                        for decision in record["decisions"]:
                            key = f"{persona}/{decision['mode']}/{decision['trigger_type']}"
                            if decision["state"] == "fired":
                                cells["would_fire"] += 1
                                firing.append(key)
                                if decision["trigger_type"] in REACHABLE_TYPES:
                                    reachable_fired.append(key)
                            elif decision["state"] == "no-fire":
                                cells["no_fire"] += 1
                                no_firing.append(key)
                            else:
                                cells["cannot_evaluate"] += 1
                                cannot.append(key)
                    per_scenario[scenario] = {
                        "query": query,
                        "fired": sorted(firing),
                        "no_fire_count": len(no_firing),
                        "cannot_evaluate_count": len(cannot),
                    }
                return {
                    "cells": cells,
                    "per_scenario": per_scenario,
                    "reachable_fired": sorted(reachable_fired),
                }

            corpus_matrix = _evaluate_matrix(scenarios_block1)
            probe_matrix = _evaluate_matrix(scenarios_block2)
            _emit(
                f"corpus cells (25 instances x 10 questions): {json.dumps(corpus_matrix['cells'], sort_keys=True)}",
                fh,
            )
            expected_corpus_cells = {"would_fire": 1, "no_fire": 59, "cannot_evaluate": 190}
            if corpus_matrix["cells"] != expected_corpus_cells:
                failures.append(f"corpus evaluation cells {corpus_matrix['cells']} != expected {expected_corpus_cells}")
            _emit(
                f"probe cells (25 instances x 11 scenarios): {json.dumps(probe_matrix['cells'], sort_keys=True)}",
                fh,
            )
            expected_probe_cells = {"would_fire": 11, "no_fire": 55, "cannot_evaluate": 209}
            if probe_matrix["cells"] != expected_probe_cells:
                failures.append(f"probe evaluation cells {probe_matrix['cells']} != expected {expected_probe_cells}")

            # Pinned per-scenario firing (D-5 expectations, live engine).
            probe_pin_ok = True
            for scen in PROBE_SCENARIOS:
                fired = probe_matrix["per_scenario"][scen]["fired"]
                pinned = PINNED_PROBE_FIRING[scen]
                if fired != pinned:
                    probe_pin_ok = False
                    failures.append(f"probe {scen}: live firing {fired} != pinned {pinned}")
            _emit(f"probe firing vs accepted D-5 pins: {'OK' if probe_pin_ok else 'FAILED'}", fh)
            corpus_pin_ok = corpus_matrix["per_scenario"]["Q6"]["fired"] == [
                f"{CORPUS_FIRING_PAIR[0]}/{CORPUS_FIRING_MODE}/{CORPUS_FIRING_TYPE}"
            ] and all(
                corpus_matrix["per_scenario"][f"Q{qn}"]["fired"] == []
                for qn in Q_NUMS
                if qn != 6
            )
            _emit(f"corpus firing vs accepted D-5 pin (creative x Q6 only): {'OK' if corpus_pin_ok else 'FAILED'}", fh)
            if not corpus_pin_ok:
                failures.append("corpus firing != pinned creative x Q6 (low_risk 0.3 <= 0.3)")

            # No fabrication: every fired instance is Family A.
            fabricated = [
                key
                for key in corpus_matrix["reachable_fired"] + probe_matrix["reachable_fired"]
                if key.split("/", 2)[2] not in REACHABLE_TYPES
            ]
            _emit(f"no-fabrication check (fired instances all Family A): {'OK' if not fabricated else fabricated}", fh)
            if fabricated:
                failures.append(f"fabricated firings: {fabricated}")

            # Fail-closed demonstrations (every Family-A instance x
            # ambiguous / no-evidence / blank / invalid).
            fail_closed_records: list[dict[str, Any]] = []
            fail_closed_ok = True
            fail_closed_bundles = {
                "SC-H-ambiguous": derive_context(PROBE_SCENARIOS["SC-H-intent-ambiguous"]),
                "SC-I-no-evidence": derive_context(PROBE_SCENARIOS["SC-I-no-evidence"]),
                "blank": derive_context(""),
                "invalid": derive_context(123),
            }
            for persona in PERSONAS:
                model = resolved[persona]
                for label, bundle in fail_closed_bundles.items():
                    record = evaluate_persona_triggers(model.cognition, bundle)
                    for decision in record["decisions"]:
                        if decision["trigger_type"] in REACHABLE_TYPES and decision["state"] != "no-fire":
                            fail_closed_ok = False
                            failures.append(
                                f"fail-closed: {persona} {label} {decision['trigger_type']} -> {decision['state']}"
                            )
                    fail_closed_records.append(
                        {
                            "persona": persona,
                            "probe": label,
                            "firings": len(record["firings"]),
                            "all_reachable_no_fire": all(
                                d["state"] == "no-fire"
                                for d in record["decisions"]
                                if d["trigger_type"] in REACHABLE_TYPES
                            ),
                        }
                    )
            _emit(
                f"fail-closed demonstrations (Family-A instances x ambiguous/no-evidence/blank/invalid): "
                f"{len(fail_closed_records)} persona-probe checks, all no-fire: {'OK' if fail_closed_ok else 'FAILED'}",
                fh,
            )

            (RESULTS / "trigger-evaluation-matrix-d6.json").write_text(
                _canon(
                    {
                        "tranche": "M.5.4.D-6",
                        "generated": started,
                        "workstream": "engine-level trigger evaluation matrix (AC-VA-6 no fabrication; AC-VA-5 fail-closed)",
                        "family_a_instances": [i["instance"] for i in family_a_instances],
                        "corpus_matrix": corpus_matrix,
                        "probe_matrix": probe_matrix,
                        "probe_pins_ok": probe_pin_ok,
                        "corpus_pin_ok": corpus_pin_ok,
                        "fail_closed": {
                            "ok": fail_closed_ok,
                            "checks": len(fail_closed_records),
                            "records": fail_closed_records,
                        },
                        "semantics": {
                            "operators": "high_* >=, low_* <=, user_intent == (C-1)",
                            "fail_closed": "surface outcome outside {classified, scored} -> no-fire; malformed -> no-fire; evaluation error -> no-fire (G-2)",
                            "absence": "no-evidence / no-match / ambiguous are distinct states, never coerced (R-D5-1)",
                            "out_of_scope": "event/quality/post-execution/unknown types -> cannot-evaluate, never fire (R-D5-2/R-D5-3, AC-VA-6)",
                        },
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            _emit("trigger-evaluation-matrix-d6.json written", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # EV-2 — activation matrix (materialised echo <-> replayed record)
            # -------------------------------------------------------------
            _emit("=== EV-2 — ACTIVATION MATRIX (per-pair echo vs replay, 336 pairs) ===", fh)
            activation_records: list[dict[str, Any]] = []
            activation_ok = 0
            for block_matrix in (matrix_block1, matrix_block2):
                for m in block_matrix:
                    ok = m["echo_present_iff_firing"] and m["echo_matches_replay"]
                    if ok:
                        activation_ok += 1
                    echo = m["echo"]
                    activation_records.append(
                        {
                            "block": m["block"],
                            "scenario": m["scenario"],
                            "persona": m["persona"],
                            "echo_present": m["echo_present"],
                            "fired_instances": m["replay_firings"],
                            "echo_well_formed": (
                                echo is None
                                or (
                                    echo.get("activation_version") == ACTIVATION_VERSION
                                    and isinstance(echo.get("triggered_modes"), list)
                                    and isinstance(echo.get("firings"), list)
                                    and isinstance(echo.get("actions_record_only"), list)
                                    and all(
                                        d.get("disposition") == "record-only"
                                        for d in echo["actions_record_only"]
                                    )
                                    and "decisions" not in echo
                                )
                            ),
                            "confined": ok,
                        }
                    )
            echo_well_formed_ok = all(r["echo_well_formed"] for r in activation_records)
            _emit(
                f"activation matrix: {activation_ok}/{total_pairs} confined "
                f"(echo IFF firing, echo == replayed echo view); echo well-formed: "
                f"{'OK' if echo_well_formed_ok else 'FAILED'}",
                fh,
            )
            if not echo_well_formed_ok:
                failures.append("activation echo malformed for at least one pair")
            (RESULTS / "activation-matrix-d6.json").write_text(
                _canon(
                    {
                        "tranche": "M.5.4.D-6",
                        "generated": started,
                        "workstream": "per-pair activation matrix (AC-VA-2/AC-VA-3/AC-VA-13)",
                        "activation_version": ACTIVATION_VERSION,
                        "pairs": activation_records,
                        "confined_pairs": activation_ok,
                        "total_pairs": total_pairs,
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            _emit("activation-matrix-d6.json written", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # GATE-1 — grammar pin + purity (RG-D6-7 / RG-D6-9 / R-D3-5)
            # -------------------------------------------------------------
            _emit("=== GATE-1 — GRAMMAR PIN + ACTIVATION PURITY ===", fh)
            GRAMMAR_SHA256 = "e61c737d7d55882744f7b1b2064dd75d5c6560c989527666a3b938be3d7cf260"
            grammar = (REPO / "chord" / "grammar" / "Chord.g4").read_text(encoding="utf-8")
            grammar_digest = hashlib.sha256(grammar.encode("utf-8")).hexdigest()
            grammar_clean = grammar_digest == GRAMMAR_SHA256 and all(
                token not in grammar
                for token in ("trigger_activation", "evaluate_triggers", "activation_version")
            )
            _emit(f"grammar digest: {grammar_digest} (pin holds: {grammar_digest == GRAMMAR_SHA256})", fh)
            _emit(f"grammar carries no activation production: {grammar_clean}", fh)
            if not grammar_clean:
                failures.append("grammar pin violated")
            activation_source = (
                REPO / "cognition" / "context" / "trigger_activation.py"
            ).read_text(encoding="utf-8")
            purity_clean = all(
                token not in activation_source
                for token in (
                    "os.environ",
                    "getenv",
                    "subprocess",
                    "socket",
                    "urllib",
                    "requests",
                    "http://",
                    "https://",
                    "ollama",
                    "OLLAMA",
                )
            )
            _emit(f"activation layer purity (no env/network/provider tokens): {purity_clean}", fh)
            if not purity_clean:
                failures.append("activation module purity violated")
            _emit(f"activation version: {ACTIVATION_VERSION}", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # GATE-2 — regression suite (accepted suites + D-6 suite)
            # -------------------------------------------------------------
            _emit("=== GATE-2 — REGRESSION SUITE (subprocess pytest) ===", fh)
            regression_cmd = [
                sys.executable,
                "-m",
                "pytest",
                "-q",
                *REGRESSION_SUITE,
            ]
            _emit(f"running: {' '.join(regression_cmd)}", fh)
            regression = subprocess.run(
                regression_cmd,
                cwd=str(REPO),
                capture_output=True,
                text=True,
                timeout=1800,
            )
            regression_tail = (regression.stdout or "").strip().splitlines()[-5:]
            for line in regression_tail:
                _emit(f"  {line}", fh)
            regression_ok = regression.returncode == 0
            _emit(f"regression suite: {'OK' if regression_ok else 'FAILED'} (exit {regression.returncode})", fh)
            if not regression_ok:
                failures.append("regression suite failed")
            _emit("", fh)

            # -------------------------------------------------------------
            # Immutability digests (after)
            # -------------------------------------------------------------
            _emit("=== IMMUTABILITY (after) ===", fh)
            immutability_ok = True
            for label, path in immutable_paths.items():
                if label not in digests_before:
                    continue
                after = _tree_digest(path)
                if after != digests_before[label]:
                    immutability_ok = False
                    failures.append(f"immutability: {label} changed during run")
            _emit(f"accepted artefacts unchanged: {'OK' if immutability_ok else 'FAILED'}", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # Verdict
            # -------------------------------------------------------------
            _emit("=== VERDICT ===", fh)
            _emit(f"pairs: planned 336  captured {total_pairs}  deterministic: {det_ok}  "
                  f"block-1 firing pairs: {len(firing_pairs_b1)} (expected 1)  "
                  f"block-2 firing pairs: {len(firing_pairs_b2)} (expected 11)  "
                  f"byte parity vs D-4: {byte_identical_count}/160  "
                  f"differing: {len(differing)} (expected 1, echo-only: {structural_ok})  "
                  f"weights invariant: {weights_invariant}/160  "
                  f"USER lineage: {user_identical}/160  "
                  f"corpus cells: {json.dumps(corpus_matrix['cells'], sort_keys=True)}  "
                  f"probe cells: {json.dumps(probe_matrix['cells'], sort_keys=True)}  "
                  f"activation confined: {activation_ok}/{total_pairs}  "
                  f"regression: {'OK' if regression_ok else 'FAILED'}  "
                  f"failures: {len(failures)}", fh)
            for failure in failures:
                _emit(f"  FAILURE: {failure}", fh)
            verdict = (
                "PASS"
                if total_pairs == len(determinism_records) == 336
                and capture_failures == 0
                and nondeterministic == 0
                and len(firing_pairs_b1) == 1
                and len(firing_pairs_b2) == 11
                and byte_identical_count == 159
                and len(differing) == 1
                and structural_ok
                and weights_invariant == 160
                and user_identical == 160
                and corpus_matrix["cells"] == expected_corpus_cells
                and probe_matrix["cells"] == expected_probe_cells
                and probe_pin_ok
                and corpus_pin_ok
                and not fabricated
                and fail_closed_ok
                and echo_iff_firing_ok
                and echo_well_formed_ok
                and activation_ok == 336
                and grammar_clean
                and purity_clean
                and regression_ok
                and immutability_ok
                and not failures
                else "FAIL"
            )
            _emit(f"M.5.4.D-6 TRIGGER ACTIVATION VERDICT: {verdict}", fh)
            _emit(
                "No provider execution occurred in this script; the provider "
                "corpus is produced by the separate authorised provider script. "
                "Activation remains config-gated (default OFF) pending tech-lead "
                "review (mandatory pause: no D-7, no coverage expansion, no "
                "event-driven activation, no event architecture).",
                fh,
            )
            _emit("", fh)
            fh.write("=== SCRIPT SOURCE ===\n")
            src.seek(0)
            fh.write(src.read())
    finally:
        _x9._X9_SESSION_LOG_PATH = original_x9_path
        shutil.rmtree(x9_dir, ignore_errors=True)
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())