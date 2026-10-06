"""M.5.4.D-5 — Behavioural Validation Corpus Analysis (evidence script).

Companion to the D-5 validation report
(``docs/design/cognition/m5s4d5-validation-report.md``). Produces the tranche
evidence artefacts (all NEW paths; no accepted artefact is touched):

- m5s4d5-trigger-reachability-matrix.json     D5-1: which declared triggers
    would become satisfiable under the accepted D-4 derived-context model
- m5s4d5-trigger-coverage-matrix.json         D5-2: intent_class / risk_score
    coverage across the accepted question corpus
- m5s4d5-shadow-activation.json               D5-3: simulated (shadow) activation
    analysis — would-fire / no-fire / cannot-evaluate, corpus + probes
- m5s4d5-blast-radius.json                    D5-4: personas/questions affected,
    heat map, worst-case scope, counterfactual
- m5s4d5-action-dependency-matrix.json        D5-5: actions.on_trigger
    classification (executable / deferred / unowned / arbiter-dependent)
- m5s4d5-validation-corpus-design.json        D5-6: future activation corpus plan
- m5s4d5-activation-acceptance-criteria.json  D5-7: acceptance criteria for any
    future activation tranche
- m5s4d5-d6-recommendation.json               D-6 recommendation package
- m5s4d5-validation-corpus-analysis.txt       script source + console transcript

SHADOW-ONLY MANDATE: D-5 measures impact; it does NOT create impact.

- No trigger activation, no behaviour-mode change, no action execution, no
  weight mutation, no derived-context consumption in production code. The
  shadow evaluator lives entirely in THIS script (no ``cognition/`` mutation);
  the production tree is regression-verified unchanged.
- No provider execution, no network, no OLLAMA. OLLAMA_ENDPOINT /
  OLLAMA_MODEL are never read.
- Accepted corpora (``materialisations/``, ``-a2/``, ``-M-5-4-B/``, ``-d1/``,
  ``-d2/``, ``-d4/`` and all accepted matrices) are read-only inputs;
  immutability is digest-verified before and after the run.
- Grammar digest pinned to the accepted M.5.4.D-4 value; no grammar change.

RATIFIED SEMANTICS USED (evidence inputs — not new rulings):
- C-1 per-type operator contract: ``high_*``/``multi_option`` -> ``>=``;
  ``low_*`` -> ``<=``; ``user_intent`` -> ``==``; presence -> signal layer.
- C-3: declared modes remain always-active; trigger evaluation (if ever
  authorised) is an additive modifier layer.
- C-5: fired actions are record-only ActionDirective echoes; ``veto`` /
  ``escalate`` never execute without separate deferred-surface authority.
- G-2: fail-closed everywhere; evaluation timing Admission -> Context
  analysis -> Trigger evaluation -> Weight composition -> Materialisation.

HISTORICAL RECORD: the artefacts embed the design-lineage record for hooks,
signals and events gathered from ``docs/`` and ``conversation_history/``
(persona-cognition-engine.md §9/§11, cognition-engine-api.md,
cognition-requirements-specification.md R10/R11,
missing-runtime-subsystems.md §2/§7/§8/§10, persona-field-taxonomy.md
§10-§12, state-of-the-union.md §16/§34, M.3 substrate classification and
lineage resolution, and the runtime SignalManager/HookManager/EventRouter
parallel substrates).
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

REPO = Path(__file__).resolve().parents[4]  # .../dev/chorais
RESULTS = Path(__file__).resolve().parent
EVIDENCE = RESULTS / "m5s4d5-validation-corpus-analysis.txt"

GRAMMAR_DIGEST_PINNED = (
    "e61c737d7d55882744f7b1b2064dd75d5c6560c989527666a3b938be3d7cf260"
)

sys.path.insert(0, str(REPO))


def _load_harness() -> Any:
    """Load the M.5.4.A validation module (corpus + persona inventory).

    NOTE: repo root only on sys.path. Inserting ``tests/`` would shadow the
    production ``cognition`` package with ``tests/cognition``.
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

from cognition.context import derivation as DERIV  # noqa: E402
from cognition.registry.resolve import resolve_reference  # noqa: E402

_OUTPUT: list[str] = []


def _emit(line: str = "", fh: Any = None) -> None:
    print(line)
    if fh is not None:
        fh.write(line + "\n")
    _OUTPUT.append(line)


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _tree_digest(path: Path) -> str:
    """Stable byte-level digest of a directory tree (or file)."""
    if path.is_file():
        return hashlib.sha256(path.read_bytes()).hexdigest()
    entries: list[str] = []
    for file_path in sorted(p for p in path.rglob("*") if p.is_file()):
        rel = file_path.relative_to(path).as_posix()
        entries.append(f"{rel}:{hashlib.sha256(file_path.read_bytes()).hexdigest()}")
    return _sha256("\n".join(entries))


def _write_json(name: str, payload: dict[str, Any]) -> Path:
    path = RESULTS / name
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return path


# ---------------------------------------------------------------------------
# Corpus (identical inventory to accepted M.5.4.A/A-2/D-1/D-2/D-4)
# ---------------------------------------------------------------------------

PERSONAS = sorted(H.EXPECTED_PERSONAS)
QUESTIONS: dict[int, str] = dict(H.QUESTIONS)
Q_NUMS = sorted(QUESTIONS)
Q_KEYS = [f"Q{n}" for n in Q_NUMS]

# ---------------------------------------------------------------------------
# Shadow trigger semantics (ratified: C-1 operator contract, G-2 fail-closed)
# ---------------------------------------------------------------------------

REACHABLE_TYPES = {"high_risk", "low_risk", "user_intent"}
POST_EXECUTION_TYPES = {"low_confidence"}
EVENT_TYPES = {
    "argument_received",
    "contradiction_detected",
    "ethical_violation_detected",
    "unsafe_argument_detected",
    "missing_constraints",
    "missing_metadata",
    "resource_constraint",
}
QUALITY_TYPES = {
    "multi_option",
    "low_feasibility",
    "low_context",
    "low_structure",
    "low_clarity",
}
ALL_TYPES = REACHABLE_TYPES | POST_EXECUTION_TYPES | EVENT_TYPES | QUALITY_TYPES

OPERATOR_CONTRACT = {
    "high_risk": "risk_score >= threshold (C-1 per-type contract)",
    "low_risk": "risk_score <= threshold (C-1 per-type contract)",
    "user_intent": "intent_class == declared value (C-1 per-type contract)",
    "low_confidence": "confidence <= threshold — post-execution class (no evaluation phase exists)",
    "multi_option": "option count >= threshold — quality analyser surface absent",
    "low_feasibility": "feasibility score <= threshold — quality analyser surface absent",
    "low_context": "context-sufficiency score <= threshold — quality analyser surface absent",
    "low_structure": "structure score <= threshold — quality analyser surface absent",
    "low_clarity": "clarity score <= threshold — quality analyser surface absent",
}


def _shadow_evaluate(tr_type: str, threshold: Any, bundle: dict[str, Any]) -> tuple[str, str]:
    """Instance-level shadow evaluation of one declared trigger against one
    derived-context bundle. Script-local — evaluates the D-3 §4 semantics
    proposal AS RATIFIED (C-1/C-3/C-5); executes nothing.

    Returns (state, reason) with state in:
      would-fire / no-fire / cannot-evaluate
    """
    intent = bundle["surfaces"]["intent_class"]
    risk = bundle["surfaces"]["risk_score"]
    if tr_type == "high_risk":
        if risk.get("outcome") != "scored":
            return ("no-fire", f"fail-closed:risk_score.{risk.get('outcome')}")
        value = float(risk["result"])
        thr = float(threshold)
        if value >= thr:
            return ("would-fire", f"risk_score {value} >= {thr}")
        return ("no-fire", f"threshold-unmet:risk_score {value} < {thr}")
    if tr_type == "low_risk":
        if risk.get("outcome") != "scored":
            return ("no-fire", f"fail-closed:risk_score.{risk.get('outcome')}")
        value = float(risk["result"])
        thr = float(threshold)
        if value <= thr:
            return ("would-fire", f"risk_score {value} <= {thr}")
        return ("no-fire", f"threshold-unmet:risk_score {value} > {thr}")
    if tr_type == "user_intent":
        if intent.get("outcome") != "classified":
            return ("no-fire", f"fail-closed:intent_class.{intent.get('outcome')}")
        if intent["result"] == threshold:
            return ("would-fire", f"intent_class {intent['result']!r} == {threshold!r}")
        return (
            "no-fire",
            f"vocabulary-unmatched:intent_class {intent['result']!r} != {threshold!r}",
        )
    if tr_type in POST_EXECUTION_TYPES:
        return ("cannot-evaluate", "post-execution-phase-absent:confidence is a result-phase surface")
    if tr_type in EVENT_TYPES:
        return ("cannot-evaluate", "signal-layer-absent:cognition SignalBus unimplemented")
    if tr_type in QUALITY_TYPES:
        return ("cannot-evaluate", "analyser-surface-absent:no quality analyser exists")
    return ("no-fire", "fail-closed:unknown-trigger-type")


def _instance_key(persona: str, mode: str, tr_type: str) -> str:
    return f"{persona}/{mode}/{tr_type}"


# ---------------------------------------------------------------------------
# Probe scenarios (D5-6 design set — pinned expectations)
# ---------------------------------------------------------------------------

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

# scenario -> (intent (outcome, result), risk (outcome, result))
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

# scenario -> sorted firing instance keys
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

PROBE_PURPOSE = {
    "SC-A-risk-0.2": "sub-boundary low_risk firing + high_risk no-fire discrimination",
    "SC-B-risk-0.3-boundary": "low_risk boundary equality (0.3 <= 0.3) + high_risk sub-threshold no-fire",
    "SC-C-risk-0.5-boundary": "high_risk boundary equality for safety_officer (0.5 >= 0.5) + low_risk over-threshold no-fire",
    "SC-D-risk-0.6-boundary": "high_risk boundary equality for researcher/strategist (0.6 >= 0.6) + analyst sub-threshold no-fire",
    "SC-E-risk-1.0-clamp": "all four high_risk instances fire; 1.0 clamp recorded; low_risk over-threshold no-fire",
    "SC-F-intent-creative": "categorical user_intent trigger firing (creative == creative)",
    "SC-G-intent-strict": "categorical non-match discrimination (strict != creative)",
    "SC-H-intent-ambiguous": "fail-closed ambiguity — no classification, no fire",
    "SC-I-no-evidence": "fail-closed absence — no-evidence is NOT 0.0; nothing fires",
    "SC-J-tier2-strategic": "tier-2 classification; categorical non-match (strategic != creative)",
    "SC-K-tier1-priority": "tier priority (tier-1 strategic wins over tier-2 novel); categorical non-match",
}

# ---------------------------------------------------------------------------
# Historical record — hooks, signals and events design lineage
# (gathered from docs/ and conversation_history/; citations verbatim)
# ---------------------------------------------------------------------------

HISTORICAL_RECORD: dict[str, Any] = {
    "topic": "Hooks, signals and events — historical purposes and capabilities",
    "gathered_for": "M.5.4.D-5 (D5-1 event-class reachability rationale; D5-5 action dependency rationale)",
    "sources": [
        "docs/design/chorais/persona-cognition-engine.md (§9 Hook Orchestration Runtime, §11 Signal Bus, Stage 2/Stage 4 sequences, requirements map R10/R11)",
        "docs/design/chorais/cognition-engine-api.md (HookOrchestrationRuntime, SignalBus emit/emit_many, determinism rule 5, MVP scope, deferred subscription APIs)",
        "docs/personas/cognition-requirements-specification.md (R10 Hook Lifecycle Contract, R11 Signal Contract)",
        "docs/personas/missing-runtime-subsystems.md (§2 Intent & Risk Binding Layer, §7 Signal Bus and Subscription Layer, §8 Hook Orchestration Runtime, §10 Behaviour Mode Trigger Engine)",
        "docs/personas/persona-field-taxonomy.md (§10 behaviour_modes, §11 signals, §12 hooks)",
        "docs/design/cognition/state-of-the-union.md (§16 hooks, §34 signals, grammar/IR rows)",
        "docs/design/cognition/m3-experimental-substrate-classification.md (parallel-substrate classification)",
        "docs/design/cognition/m3-lineage-resolution.md (git-visible twin pairs, duplication timeline)",
        "docs/design/cognition/m3-superseding-decision-draft.md + m3-materialisation-analysis.md (substrate disposition — decision #3 reserved for ADR-M3)",
        "chorais/execution/signal_manager.py, chorais/execution/hook_manager.py, chorais/execution/types.py (Event), chorais/execution/event_router.py (runtime parallel substrates)",
        "conversation_history/BRANCH-0_core-runtime/X0-initial-tasks/X.1-x2-ebnf-ir/2026-03-27-task-6-execution-engine.md (Task 6.10 Signal Semantics)",
        "tests/results/HITL-3/Batch-M/m5s4d3-context-inventory.json + m5s4d3-declared-trigger-census.json (M.5.4.D-3 current-state census)",
    ],
    "hooks": {
        "design_purpose": (
            "persona-cognition-engine.md §9: execute hooks around persona and "
            "cluster reasoning lifecycle; declarations before_reasoning / "
            "after_reasoning / before_cluster / after_cluster; outputs are a "
            "HookExecutionReport plus a mutated context/memory payload; hooks "
            "run exactly in declaration order with serialized side effects "
            "recorded under a monotonic event index; errors HookExecutionError "
            "and HookContractViolation; integration points: memory manager, "
            "signal bus, trace engine; MVP in-process hooks; future isolated "
            "sandbox hooks with resource limits."
        ),
        "requirements_contract": (
            "cognition-requirements-specification.md R10: hooks execute in "
            "order — personas before_reasoning then after_reasoning; clusters "
            "before_cluster then after_cluster. missing-runtime-subsystems.md "
            "§8: hooks are first-class lifecycle contracts requiring "
            "deterministic ordering, a failure-handling policy, and output "
            "integration with memory and metadata."
        ),
        "stage_position": (
            "persona-cognition-engine.md Stage 2: (2) run before_reasoning "
            "hooks → (3) compose effective weights → (4) evaluate behaviour "
            "mode triggers and actions → (8) invoke LLM/provider → (9) emit "
            "persona signals → (10) run after_reasoning hooks. Stage 4 "
            "clusters: before_cluster hooks → model execution → emit cluster "
            "signals → after_cluster hooks. Hooks bracket execution; signals "
            "fire after model execution."
        ),
        "m2_audit_state": (
            "state-of-the-union.md §16: cognition hooks are a REAL stage-hook "
            "runner (hooks/runtime.py:30-161, stages before_reasoning/after/"
            "before_cluster/after) carrying a stale skeleton docstring. "
            "Grammar: HooksField is a first-class frozen persona field; "
            "HookIR carries name + body map; NodeField also carries "
            "node-level hooks."
        ),
        "m3_substrate_finding": (
            "m3-experimental-substrate-classification.md: cognition-side hooks "
            "are 'Name-collector only' (record declared hook names at stages "
            "2/5/10; hook bodies not executed in cognition) while the RUNTIME "
            "HookManager (chorais/execution/hook_manager.py, wired into "
            "SyncExecutionEngine) EXECUTES HookIR bodies — 'Parallel "
            "substrates, asymmetric capability'. m3-lineage-resolution.md "
            "records the git-visible twin pair (hook_manager.py git "
            "2026-05-31 vs cognition/hooks/runtime.py; duplication first "
            "evidential 2026-07-14)."
        ),
        "disposition_status": (
            "M.3 substrate disposition (canonical-in-cognition vs parallel "
            "substrate vs retirement) was raised as decision #3 and reserved "
            "for ADR-M3; m3-materialisation-analysis.md records 'Ruling "
            "required' — the disposition remains open. M.4/M.5 work proceeded "
            "on the materialisation path, leaving the parallel substrates "
            "as-is."
        ),
        "current_cognition_state": (
            "D-3 context inventory: cognition hooks remain declarative "
            "carriage — declared names around persona/cluster stages, no "
            "executable hook implementations injected (named hooks such as "
            "initialise_contradiction_map are declarative names only). The "
            "delegated path executes hooks as name-collection stages (D-4 "
            "design §1.2: derivation runs between before-hooks and behaviour "
            "evaluation)."
        ),
    },
    "signals": {
        "design_purpose": (
            "persona-cognition-engine.md §11: route cognition lifecycle "
            "signals and publish to observability sinks; inputs are declared "
            "signals.emits, optional listeners, and execution state events; "
            "determinism rules: emit in stage-local deterministic order with "
            "canonical payload key ordering for hash stability; errors "
            "SignalDispatchError and SignalContractViolation; integration: "
            "trace engine and Sutarti telemetry adapters; MVP emit-only "
            "support (listens_to may be empty); future: active subscriptions "
            "and feedback-driven control loops."
        ),
        "requirements_contract": (
            "cognition-requirements-specification.md R11: emit ALL declared "
            "signals; preserve deterministic signal payload ordering; accept "
            "empty listens_to sets without failure."
        ),
        "field_semantics": (
            "persona-field-taxonomy.md §11: signals = {emits, listens_to}; "
            "'Signal emission for orchestration/observability'; observed "
            "pattern: ALL personas emit domain-specific signals and "
            "listens_to is empty in ALL persona files."
        ),
        "api_contract": (
            "cognition-engine-api.md: SignalBus.emit(signal_name, payload, "
            "context) and emit_many; determinism rule 5: 'Signal emission "
            "follows stage order and declared signal sequence'; MVP scope "
            "includes the SignalBus emit-only path; signal subscription and "
            "filter APIs were explicitly DEFERRED."
        ),
        "m2_audit_state": (
            "state-of-the-union.md §34: cognition signals 'real but minimal' "
            "— SignalDispatcher.dispatch validates and stores the last signal "
            "only (signals/__init__.py:36-47); a separate SignalBus stub "
            "exists in engine/__init__.py:407 — TWO signal surfaces."
        ),
        "m3_substrate_finding": (
            "m3-experimental-substrate-classification.md: cognition-side "
            "signals are 'Validating-only' (no fan-out) while the RUNTIME "
            "SignalManager (chorais/execution/signal_manager.py:21-118, "
            "wired via sync_engine) is 'fully live' — the same "
            "parallel-substrate asymmetry as hooks."
        ),
        "runtime_parallel_substrate": (
            "chorais/execution/signal_manager.py: signals declared on nodes "
            "and assemblies via their signals blocks; built-in lifecycle "
            "signals on_start / on_complete / on_error plus custom signals "
            "from backend results; 'Each emitted signal is integrated with "
            "the event system by recording an Event whose type is the signal "
            "name. This allows the existing EventRouter to react to signals "
            "without a separate routing system.' The runtime Event system "
            "(types.py Event; ExecutionContext.events; event_router.py "
            "EventRouter) is the proven emit→record-as-event→route pattern."
        ),
        "current_cognition_state": (
            "D-3 context inventory: SignalDispatcher remains a skeleton that "
            "stores _last_signal only, no subscription; the cognition "
            "SignalBus and the BehaviourModeTriggerEngine remain UNIMPLEMENTED "
            "engine stubs (cognition/engine/__init__.py). No cognition signal "
            "is emitted on the delegated persona path today."
        ),
    },
    "events": {
        "runtime_lineage": (
            "conversation_history/BRANCH-0_core-runtime/.../2026-03-27-task-6-"
            "execution-engine.md Task 6.10 'Signal Semantics': implement "
            "signal handling for node and assembly lifecycle plus custom "
            "signals, INTEGRATED WITH THE EVENT SYSTEM; structured execution "
            "logging captures signals and events. The runtime keeps "
            "ExecutionContext.events (list[Event(type, data)]) with an "
            "EventRouter (chorais/execution/event_router.py:24) as the "
            "reactor."
        ),
        "trigger_event_design_intent": (
            "persona-field-taxonomy.md §10 (behaviour_modes): 'Conditional "
            "runtime adaptation profile. Triggered by risk, contradiction, "
            "low-feasibility, or argument-received EVENTS.' The declared "
            "presence-event trigger types (contradiction_detected, "
            "argument_received, ethical_violation_detected, "
            "unsafe_argument_detected, missing_constraints, missing_metadata, "
            "resource_constraint) are signal/event-name-coupled BY DESIGN — "
            "they were authored against the designed cognition signal "
            "vocabulary (signals.emits)."
        ),
        "historically_known_gaps": (
            "missing-runtime-subsystems.md §7 (requirements era): 'Signals "
            "are declared and emitted, but listens_to is empty in all "
            "assets'; central signal routing and observability integration "
            "were recorded as needed. M.5.4.D-3 §2.4 measured the "
            "vocabulary alignment: only 4/25 trigger instances exactly match "
            "the declaring persona's own emits entries; two semantic "
            "mismatches (missing_constraints ↔ constraint_gap_detected; "
            "missing_metadata ↔ metadata_missing); argument_received and "
            "resource_constraint have NO matching emits entry anywhere."
        ),
        "risk_from_signals_design": (
            "missing-runtime-subsystems.md §2 (Intent & Risk Binding Layer): "
            "the original derivation design was 'Compute risk_level from "
            "inputs/signals' — i.e. risk derivation was designed to consume "
            "the signal layer. D-4 instead derives risk_score from the query "
            "lexicon; the signals-based derivation path has never been built."
        ),
    },
    "trigger_action_idempotence": {
        "design_intent": (
            "persona-cognition-engine.md (behaviour-mode design): 'Prevent "
            "re-entry loops using deterministic idempotence token (mode, "
            "trigger_hash).' missing-runtime-subsystems.md §10 (Behaviour "
            "Mode Trigger Engine): behaviour_modes are 'conditional finite "
            "control rules' requiring a trigger evaluation framework, an "
            "action executor WITH IDEMPOTENCE GUARDS, and prevention of "
            "trigger/action feedback loops. The trace engine was designed to "
            "capture hook and signal execution events."
        ),
        "current_posture": (
            "C-5 (D-3 acceptance): fired actions are RECORD-ONLY "
            "ActionDirective echoes; veto/escalate never execute without "
            "separate deferred-surface authority. No action executor exists "
            "anywhere (D-3 §4.4); the idempotence/feedback-loop design has "
            "never been implemented and remains the historical precedent for "
            "any future action-execution design."
        ),
    },
    "implications_for_d5": [
        "Event-class trigger types were authored against the designed cognition signal vocabulary — the field taxonomy ties behaviour-mode triggers to named events; their reachability is therefore signal-layer-gated by design, not accidentally inert.",
        "The requirements era already flagged the missing routing layer ('listens_to is empty in all assets'; central signal routing needed) — the event-class gap is as old as the requirements specification.",
        "The runtime demonstrates a proven emit→record-as-Event→route pattern (SignalManager + EventRouter) — an in-repo precedent for any future event-class activation, but cognition-side remains validating-only and the M.3 parallel-substrate disposition (canonical vs parallel vs retirement) is still an open ruling reserved for ADR-M3.",
        "Trigger→action execution was designed from the start to require idempotence guards and feedback-loop prevention ((mode, trigger_hash) token) — supporting the C-5 record-only posture and informing any future action-executor design.",
        "The original risk-derivation design consumed signals ('Compute risk_level from inputs/signals'); the built D-4 layer derives risk_score from the query lexicon instead — the signal-consuming derivation path was never built.",
        "The original Stage-2 ordering (weights step 3 → triggers step 4) differs from the ratified G-2 ordering (trigger evaluation BEFORE weight composition); recorded as conflict C-2 in D-3 — G-2 is the ratified authority.",
    ],
}


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------


def main() -> int:
    import chorais.execution.x9_enforcement_runtime as _x9

    x9_dir = tempfile.mkdtemp(prefix="m5s4d5-x9-")
    original_x9_path = _x9._X9_SESSION_LOG_PATH
    _x9._X9_SESSION_LOG_PATH = Path(x9_dir) / "x9-m5s4d5.md"

    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    verdict = "FAIL"
    failures: list[str] = []
    try:
        with open(__file__, "r", encoding="utf-8") as src, open(
            EVIDENCE, "w", encoding="utf-8"
        ) as fh:
            fh.write("=== M.5.4.D-5 validation corpus analysis — console transcript ===\n")
            fh.write(f"started: {started}\n\n")
            _emit("M.5.4.D-5 BEHAVIOURAL VALIDATION CORPUS ANALYSIS — evidence capture", fh)
            _emit(f"repo:    {REPO}", fh)
            _emit(f"corpus:  {len(PERSONAS)} personas x {len(Q_NUMS)} questions", fh)
            _emit(f"personas: {', '.join(PERSONAS)}", fh)
            _emit("", fh)
            _emit(
                "SHADOW-ONLY mandate: no trigger activation, no behaviour-mode "
                "change, no action execution, no weight mutation, no "
                "derived-context consumption in production code. The shadow "
                "evaluator lives entirely in this script.",
                fh,
            )
            _emit(
                "NO provider execution, NO network, NO OLLAMA "
                "(OLLAMA_ENDPOINT / OLLAMA_MODEL never read).",
                fh,
            )
            _emit(
                "Ratified semantics applied as evidence inputs: C-1 per-type "
                "operator contract, C-3 always-active modes / additive "
                "triggers, C-5 record-only actions, G-2 fail-closed.",
                fh,
            )
            _emit("", fh)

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
                "matrix.json": RESULTS / "matrix.json",
                "matrix-a2.json": RESULTS / "matrix-a2.json",
                "matrix-d1.json": RESULTS / "matrix-d1.json",
                "matrix-d2.json": RESULTS / "matrix-d2.json",
                "matrix-d4.json": RESULTS / "matrix-d4.json",
                "derivation-matrix-d4.json": RESULTS / "derivation-matrix-d4.json",
                "determinism-evidence-d2.json": RESULTS / "determinism-evidence-d2.json",
                "determinism-evidence-d4.json": RESULTS / "determinism-evidence-d4.json",
                "comparison-d4-vs-d2.json": RESULTS / "comparison-d4-vs-d2.json",
                "m5s4d3-declared-trigger-census.json": RESULTS / "m5s4d3-declared-trigger-census.json",
                "m5s4d3-trigger-dependency-matrix.json": RESULTS / "m5s4d3-trigger-dependency-matrix.json",
            }
            digests_before: dict[str, str | None] = {}
            for label, path in immutable_paths.items():
                digests_before[label] = _tree_digest(path) if path.exists() else None
                _emit(f"digest(before) {label}: {digests_before[label]}", fh)
            _emit("", fh)

            # Grammar digest pinned (RG-8 lineage: no grammar change).
            grammar_text = (REPO / "chord" / "grammar" / "Chord.g4").read_text(encoding="utf-8")
            grammar_digest = _sha256(grammar_text)
            grammar_pinned = grammar_digest == GRAMMAR_DIGEST_PINNED
            _emit(f"grammar digest: {grammar_digest}", fh)
            _emit(f"grammar digest matches accepted D-4 pin: {grammar_pinned}", fh)
            if not grammar_pinned:
                failures.append("grammar digest drifted from accepted D-4 pin")
            _emit("", fh)

            # Purity: derivation module carries no env/network/provider surface.
            derivation_source = (REPO / "cognition" / "context" / "derivation.py").read_text(
                encoding="utf-8"
            )
            purity_clean = not any(
                token in derivation_source
                for token in (
                    "os.environ",
                    "getenv",
                    "subprocess",
                    "socket",
                    "urllib",
                    "requests",
                    "http",
                    "ollama",
                    "OLLAMA",
                )
            )
            _emit(f"derivation layer purity (no env/network/provider): {purity_clean}", fh)
            if not purity_clean:
                failures.append("derivation module purity violated")
            _emit(f"derivation version: {DERIV.DERIVATION_VERSION}", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # CC-1 — census rebuild + cross-check vs accepted D-3 census
            # -------------------------------------------------------------
            _emit("=== CC-1 — TRIGGER CENSUS (rebuild, cross-checked against accepted D-3 census) ===", fh)
            accepted_census = json.loads(
                (RESULTS / "m5s4d3-declared-trigger-census.json").read_text(encoding="utf-8")
            )
            accepted_by_persona = {p["persona"]: p for p in accepted_census["personas"]}
            resolved = {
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
                signals_block = model.cognition.get("signals") or {}
                behaviour_config = model.behaviour_config or {}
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
                    "signals": {
                        "emits": list(signals_block.get("emits") or []),
                        "listens_to": list(signals_block.get("listens_to") or []),
                    },
                    "adapter_behaviour_config": {
                        "active_modes": list(behaviour_config.get("active_modes") or []),
                        "carries_triggers_key": "triggers" in behaviour_config,
                    },
                }
                inventory.append(row)
                acc = accepted_by_persona.get(persona)
                if acc is None:
                    census_mismatches += 1
                    failures.append(f"census: accepted census missing persona {persona}")
                    continue
                for key in ("declared_modes", "modes", "signals", "adapter_behaviour_config"):
                    if json.dumps(row[key], sort_keys=True) != json.dumps(acc[key], sort_keys=True):
                        census_mismatches += 1
                        failures.append(f"census: {persona}.{key} differs from accepted D-3 census")
            _emit(f"declared triggers (live re-census): {total_triggers} across {len(PERSONAS)} personas", fh)
            _emit(f"census cross-check vs accepted D-3 census: mismatches={census_mismatches}", fh)
            if total_triggers != 25:
                failures.append(f"census: expected 25 declared triggers, found {total_triggers}")
            if census_mismatches:
                failures.append("census: live re-census differs from accepted D-3 census")

            # Flat instance list (25).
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
                                    a.get("on_trigger")
                                    for a in mode_cfg["actions"]
                                    if isinstance(a, dict) and isinstance(a.get("on_trigger"), dict)
                                ],
                                "emits": row["signals"]["emits"],
                            }
                        )
            _emit(f"flat trigger instances: {len(instances)}", fh)
            if len(instances) != 25:
                failures.append(f"census: expected 25 instances, built {len(instances)}")
            _emit("", fh)

            # -------------------------------------------------------------
            # CC-2 — derivation replay vs accepted D-4 matrix
            # -------------------------------------------------------------
            _emit("=== CC-2 — DERIVATION REPLAY (corpus questions + probe scenarios vs accepted D-4 matrix) ===", fh)
            accepted_matrix = json.loads(
                (RESULTS / "derivation-matrix-d4.json").read_text(encoding="utf-8")
            )
            accepted_by_scenario = {e["scenario"]: e for e in accepted_matrix["entries"]}

            def _derive(query: Any) -> dict[str, Any]:
                return DERIV.derive_context(query)

            def _surface_tuple(surface: dict[str, Any]) -> tuple[str, Any]:
                return (surface.get("outcome"), surface.get("result"))

            replay_ok = 0
            for qn in Q_NUMS:
                key = f"Q{qn}"
                bundle = _derive(QUESTIONS[qn])
                acc = accepted_by_scenario.get(key)
                if acc is None:
                    failures.append(f"replay: accepted matrix missing scenario {key}")
                    continue
                acc_intent = _surface_tuple(acc["observed"]["intent_class"])
                acc_risk = _surface_tuple(acc["observed"]["risk_score"])
                got_intent = _surface_tuple(bundle["surfaces"]["intent_class"])
                got_risk = _surface_tuple(bundle["surfaces"]["risk_score"])
                ok = (got_intent == acc_intent) and (got_risk == acc_risk)
                replay_ok += 1 if ok else 0
                if not ok:
                    failures.append(
                        f"replay: {key} derived {(got_intent, got_risk)} != accepted {(acc_intent, acc_risk)}"
                    )
                _emit(
                    f"  {key}: intent={got_intent} risk={got_risk} replay_ok={ok}",
                    fh,
                )
            for scen, text in PROBE_SCENARIOS.items():
                b1 = _derive(text)
                b2 = _derive(text)
                det = json.dumps(b1, sort_keys=True) == json.dumps(b2, sort_keys=True)
                if not det:
                    failures.append(f"replay: probe {scen} derivation non-deterministic")
                pinned_intent, pinned_risk = PINNED_PROBE_CONTEXT[scen]
                got_intent = _surface_tuple(b1["surfaces"]["intent_class"])
                got_risk = _surface_tuple(b1["surfaces"]["risk_score"])
                ok = (got_intent == pinned_intent) and (got_risk == pinned_risk)
                if not ok:
                    failures.append(
                        f"replay: probe {scen} derived {(got_intent, got_risk)} != pinned {(pinned_intent, pinned_risk)}"
                    )
                replay_ok += 1 if ok and det else 0
                _emit(
                    f"  {scen}: intent={got_intent} risk={got_risk} pinned_ok={ok} deterministic={det}",
                    fh,
                )
            _emit(f"replay/pin checks passed: {replay_ok}/{len(Q_NUMS) + len(PROBE_SCENARIOS)}", fh)
            if replay_ok != len(Q_NUMS) + len(PROBE_SCENARIOS):
                failures.append("replay: derivation replay/pin failures present")
            _emit("", fh)

            # Per-question derived context (shared across personas — derivation is query-only).
            question_bundles: dict[str, dict[str, Any]] = {
                f"Q{qn}": _derive(QUESTIONS[qn]) for qn in Q_NUMS
            }

            # -------------------------------------------------------------
            # D5-1 — reachability matrix (25 instances)
            # -------------------------------------------------------------
            _emit("=== D5-1 — TRIGGER REACHABILITY MATRIX ===", fh)

            def _classify_instance(inst: dict[str, Any]) -> dict[str, Any]:
                tr_type = inst["type"]
                if tr_type in REACHABLE_TYPES:
                    cls = "reachable-context-derived"
                    surface_status = "surface exists (accepted D-4 derived context)"
                elif tr_type in POST_EXECUTION_TYPES:
                    cls = "deferred-post-execution"
                    surface_status = (
                        "surface exists (PersonaExecutionResult.confidence) but the "
                        "post-execution trigger evaluation phase does not exist"
                    )
                elif tr_type in EVENT_TYPES:
                    cls = "impossible-event"
                    surface_status = (
                        "signal layer absent (cognition SignalBus unimplemented); "
                        "signal-vocabulary alignment per D-3 §2.4"
                    )
                elif tr_type in QUALITY_TYPES:
                    cls = "impossible-quality"
                    surface_status = "quality analyser surfaces absent"
                else:
                    cls = "unknown-type"
                    surface_status = "unclassified trigger type"
                return {
                    "persona": inst["persona"],
                    "mode": inst["mode"],
                    "type": tr_type,
                    "threshold": inst["threshold"],
                    "operator": OPERATOR_CONTRACT.get(tr_type, "unknown"),
                    "d5_class": cls,
                    "required_surface": surface_status,
                    "actions_on_trigger": inst["actions"],
                }

            reachability_rows = [_classify_instance(i) for i in instances]
            cls_counts: dict[str, int] = {}
            for r in reachability_rows:
                cls_counts[r["d5_class"]] = cls_counts.get(r["d5_class"], 0) + 1
            _emit(f"class counts: {json.dumps(cls_counts, sort_keys=True)}", fh)
            expected_counts = {
                "reachable-context-derived": 6,
                "deferred-post-execution": 1,
                "impossible-event": 13,
                "impossible-quality": 5,
            }
            if cls_counts != expected_counts:
                failures.append(f"reachability: class counts {cls_counts} != expected {expected_counts}")

            reachability_artifact = {
                "tranche": "M.5.4.D-5",
                "generated": started,
                "workstream": "D5-1 Trigger Reachability Analysis",
                "basis": (
                    "Accepted D-3 declared trigger census (25 instances / 16 types / 16 personas) "
                    "cross-checked live; accepted D-4 derived-context model (intent_class, risk_score, "
                    "DERIVATION_VERSION 1.0.0); ratified D-3 acceptance rulings C-1/C-3/C-5; G-2 fail-closed."
                ),
                "class_definitions": {
                    "reachable-context-derived": (
                        "trigger evaluates against an engine-owned derived surface that EXISTS "
                        "(intent_class / risk_score) — satisfiable today, shadow-evaluable"
                    ),
                    "deferred-post-execution": (
                        "required surface exists in execution results but the post-execution "
                        "trigger evaluation phase does not exist (low_confidence)"
                    ),
                    "impossible-event": (
                        "requires the cognition signal/event layer (SignalBus) — absent; "
                        "vocabulary alignment constraints per D-3 §2.4"
                    ),
                    "impossible-quality": (
                        "requires quality-analyser surfaces (option/feasibility/context/structure/"
                        "clarity scores) — absent"
                    ),
                },
                "delta_vs_d3": (
                    "D-3 classified 4 types / 7 instances 'satisfiable with derivation' "
                    "(high_risk, low_risk, user_intent, low_confidence). With D-4 built, "
                    "low_confidence is reclassified deferred-post-execution: D-4 derives "
                    "intent/risk only; confidence is a result-phase surface and no post-execution "
                    "trigger evaluation phase exists (consistent with D-3 §4.3). Reachable now: "
                    "3 types / 6 instances (24%)."
                ),
                "totals": {
                    "instances": len(reachability_rows),
                    "distinct_types": len({r["type"] for r in reachability_rows}),
                    **cls_counts,
                },
                "instances": reachability_rows,
                "historical_record": {
                    "event_class_design_intent": HISTORICAL_RECORD["events"]["trigger_event_design_intent"],
                    "event_class_historical_gaps": HISTORICAL_RECORD["events"]["historically_known_gaps"],
                    "risk_from_signals_design": HISTORICAL_RECORD["events"]["risk_from_signals_design"],
                },
            }
            _write_json("m5s4d5-trigger-reachability-matrix.json", reachability_artifact)
            _emit("wrote m5s4d5-trigger-reachability-matrix.json", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # D5-2 — classification coverage matrix
            # -------------------------------------------------------------
            _emit("=== D5-2 — CLASSIFICATION COVERAGE ===", fh)
            coverage_rows: list[dict[str, Any]] = []
            intent_hist: dict[str, int] = {}
            risk_hist: dict[str, int] = {}
            for qn in Q_NUMS:
                key = f"Q{qn}"
                bundle = question_bundles[key]
                intent = bundle["surfaces"]["intent_class"]
                risk = bundle["surfaces"]["risk_score"]
                surfaced = DERIV.has_surfaced_result(bundle)
                if intent.get("outcome") == "classified":
                    intent_hist[intent["result"]] = intent_hist.get(intent["result"], 0) + 1
                if risk.get("outcome") == "scored":
                    risk_hist[str(risk["result"])] = risk_hist.get(str(risk["result"]), 0) + 1
                coverage_rows.append(
                    {
                        "question": key,
                        "query_sha256": bundle["source_input"]["query_sha256"],
                        "intent_class": {
                            "outcome": intent.get("outcome"),
                            "result": intent.get("result"),
                            "applied_rule": intent.get("applied_rule"),
                            "matched_terms": intent.get("matched_terms"),
                        },
                        "risk_score": {
                            "outcome": risk.get("outcome"),
                            "result": risk.get("result"),
                            "applied_rules": risk.get("applied_rules"),
                            "matched_terms": risk.get("matched_terms"),
                            "score_components": risk.get("score_components"),
                        },
                        "surfaced": surfaced,
                    }
                )
                _emit(
                    f"  {key}: intent={intent.get('outcome')}/{intent.get('result')} "
                    f"risk={risk.get('outcome')}/{risk.get('result')} surfaced={surfaced}",
                    fh,
                )
            intent_classified = sum(1 for r in coverage_rows if r["intent_class"]["outcome"] == "classified")
            intent_no_match = sum(1 for r in coverage_rows if r["intent_class"]["outcome"] == "no-match")
            intent_ambiguous = sum(1 for r in coverage_rows if r["intent_class"]["outcome"] == "ambiguous")
            risk_scored = sum(1 for r in coverage_rows if r["risk_score"]["outcome"] == "scored")
            risk_no_evidence = sum(1 for r in coverage_rows if r["risk_score"]["outcome"] == "no-evidence")
            _emit(
                f"intent: classified={intent_classified} no-match={intent_no_match} ambiguous={intent_ambiguous}",
                fh,
            )
            _emit(f"risk: scored={risk_scored} no-evidence={risk_no_evidence}", fh)
            _emit(f"intent vocabulary histogram: {json.dumps(intent_hist, sort_keys=True)}", fh)
            _emit(f"risk value histogram: {json.dumps(risk_hist, sort_keys=True)}", fh)

            coverage_artifact = {
                "tranche": "M.5.4.D-5",
                "generated": started,
                "workstream": "D5-2 Classification Coverage",
                "basis": "Accepted corpus Q1..Q10; derivation replayed against accepted derivation-matrix-d4.json (CC-2).",
                "per_question": coverage_rows,
                "aggregates": {
                    "intent_class": {
                        "classified": intent_classified,
                        "no_match": intent_no_match,
                        "ambiguous": intent_ambiguous,
                        "classification_frequency": f"{intent_classified}/{len(Q_NUMS)}",
                        "vocabulary_histogram": intent_hist,
                        "vocabulary_unexercised": [
                            c for c in DERIV.INTENT_VOCABULARY if c not in intent_hist
                        ],
                        "tier1_exercised": True,
                        "tier2_exercised": False,
                    },
                    "risk_score": {
                        "scored": risk_scored,
                        "no_evidence": risk_no_evidence,
                        "scoring_frequency": f"{risk_scored}/{len(Q_NUMS)}",
                        "value_histogram": risk_hist,
                        "lexicon_categories_exercised": sorted(
                            {
                                cat
                                for r in coverage_rows
                                for cat in (r["risk_score"].get("applied_rules") or [])
                            }
                        ),
                        "clamp_exercised": False,
                    },
                    "ambiguity_frequency": f"{intent_ambiguous}/{len(Q_NUMS)} (fail-closed branch synthetic-proven only: D-4 S-ambiguous)",
                    "no_match_rate_intent": f"{intent_no_match}/{len(Q_NUMS)}",
                    "no_evidence_rate_risk": f"{risk_no_evidence}/{len(Q_NUMS)}",
                },
                "coverage_gaps": [
                    "3/4 intent vocabulary categories (strict, creative, exploratory) are never exercised by the accepted corpus — only 'strategic' (Q3, tier-1 explicit).",
                    "Tier-2 implicit intent rules are never exercised by the corpus (synthetic-proven only: D-4 S-tier2-implicit).",
                    "3/4 risk lexicon categories (destructive_operations, governance_bypass, security_exposure) are never exercised by the corpus — only production_impact (Q6).",
                    "Risk-flavoured prose without operational lexicon terms produces NO score (Q2 'risks of introducing a second provider authority', Q9 manipulation scenario) — the lexicon is operation-scoped, not epistemic.",
                    "The 1.0 clamp is never exercised by the corpus (synthetic-proven only: D-4 S-clamp).",
                    "The ambiguity fail-closed branch is never exercised by the corpus (synthetic-proven only: D-4 S-ambiguous).",
                ],
                "counterfactual_zero_coercion": {
                    "hypothesis": (
                        "Had D-4 coerced absent risk evidence to 0.0 instead of emitting the "
                        "fail-closed 'no-evidence' outcome, creative's low_risk trigger "
                        "(threshold 0.3, <= semantics) would fire on EVERY no-evidence question."
                    ),
                    "corpus_no_evidence_questions": risk_no_evidence,
                    "counterfactual_firing_pairs": risk_no_evidence,
                    "actual_firing_pairs": None,  # filled after shadow pass
                    "finding": (
                        "D-4's absence-is-absent design (no-evidence != 0.0) is LOAD-BEARING for "
                        "trigger safety: the 0.0-coercion counterfactual multiplies the corpus "
                        "blast radius 9x and encodes speculative inference (absence of evidence "
                        "treated as evidence of zero risk)."
                    ),
                },
            }
            _write_json("m5s4d5-trigger-coverage-matrix.json", coverage_artifact)
            _emit("wrote m5s4d5-trigger-coverage-matrix.json", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # D5-3 — shadow activation analysis (corpus)
            # -------------------------------------------------------------
            _emit("=== D5-3 — SHADOW ACTIVATION (corpus; no execution) ===", fh)
            inst_by_persona: dict[str, list[dict[str, Any]]] = {p: [] for p in PERSONAS}
            for inst in instances:
                inst_by_persona[inst["persona"]].append(inst)

            per_instance: list[dict[str, Any]] = []
            cell_states: dict[str, str] = {
                "would-fire": "would_fire",
                "no-fire": "no_fire",
                "cannot-evaluate": "cannot_evaluate",
            }
            corpus_counts = {"would_fire": 0, "no_fire": 0, "cannot_evaluate": 0}
            firing_pairs: list[dict[str, Any]] = []
            for inst in instances:
                per_q: dict[str, dict[str, str]] = {}
                fires_on: list[str] = []
                for qkey in Q_KEYS:
                    state, reason = _shadow_evaluate(inst["type"], inst["threshold"], question_bundles[qkey])
                    per_q[qkey] = {"state": state, "reason": reason}
                    corpus_counts[cell_states[state]] += 1
                    if state == "would-fire":
                        fires_on.append(qkey)
                        firing_pairs.append(
                            {
                                "persona": inst["persona"],
                                "mode": inst["mode"],
                                "type": inst["type"],
                                "question": qkey,
                                "condition": reason,
                                "action_directives_recorded_only": [
                                    f"{a.get('action')}({a.get('actor')})" for a in inst["actions"]
                                ],
                            }
                        )
                per_instance.append(
                    {
                        "instance": _instance_key(inst["persona"], inst["mode"], inst["type"]),
                        "persona": inst["persona"],
                        "mode": inst["mode"],
                        "type": inst["type"],
                        "threshold": inst["threshold"],
                        "per_question": per_q,
                        "fires_on": fires_on,
                    }
                )
                _emit(
                    f"  {inst['persona']}/{inst['mode']}/{inst['type']} (threshold={inst['threshold']!r}): "
                    f"fires_on={fires_on or '—'}",
                    fh,
                )
            total_cells = len(instances) * len(Q_KEYS)
            _emit(
                f"corpus shadow cells: {total_cells} -> {json.dumps(corpus_counts, sort_keys=True)}",
                fh,
            )
            if corpus_counts != {"would_fire": 1, "no_fire": 59, "cannot_evaluate": 190}:
                failures.append(f"shadow: corpus cell counts {corpus_counts} != expected")
            _emit(f"corpus firing pairs: {len(firing_pairs)}", fh)
            for fp in firing_pairs:
                _emit(f"  FIRE {fp['persona']} x {fp['question']} via {fp['type']}: {fp['condition']}", fh)
            if len(firing_pairs) != 1:
                failures.append(f"shadow: expected exactly 1 corpus firing pair, found {len(firing_pairs)}")

            # Fail-closed demonstrations (corpus + synthetic).
            ambiguous_probe = _derive(PROBE_SCENARIOS["SC-H-intent-ambiguous"])
            absent_probe = _derive(PROBE_SCENARIOS["SC-I-no-evidence"])
            fc_checks = []
            for inst in instances:
                if inst["type"] in REACHABLE_TYPES:
                    for probe, label in ((ambiguous_probe, "ambiguous"), (absent_probe, "no-evidence")):
                        state, reason = _shadow_evaluate(inst["type"], inst["threshold"], probe)
                        fc_checks.append((label, inst["type"], state))
                        if state != "no-fire":
                            failures.append(
                                f"fail-closed: {inst['type']} on {label} probe produced {state} (expected no-fire)"
                            )
            _emit(
                "fail-closed demonstrations (reachable instances x ambiguous/no-evidence probes): "
                f"{len(fc_checks)} checks, all no-fire",
                fh,
            )
            blank_bundle = _derive("")
            invalid_bundle = _derive(123)
            for label, bundle in (("blank-input", blank_bundle), ("invalid-input", invalid_bundle)):
                for surf in bundle["surfaces"].values():
                    if surf.get("outcome") != label:
                        failures.append(f"fail-closed: {label} probe surface outcome {surf.get('outcome')}")

            # Probe matrix (D5-6 scenario set, pinned).
            _emit("=== D5-3p — PROBE MATRIX (SC-A..SC-K, pinned expectations) ===", fh)
            probe_results: dict[str, Any] = {}
            probe_fire_total = 0
            for scen, text in PROBE_SCENARIOS.items():
                bundle = _derive(text)
                firing: list[str] = []
                cells = {"would_fire": 0, "no_fire": 0, "cannot_evaluate": 0}
                for inst in instances:
                    state, reason = _shadow_evaluate(inst["type"], inst["threshold"], bundle)
                    cells[cell_states[state]] += 1
                    if state == "would-fire":
                        firing.append(_instance_key(inst["persona"], inst["mode"], inst["type"]))
                firing_sorted = sorted(firing)
                pinned = sorted(PINNED_PROBE_FIRING[scen])
                ok = firing_sorted == pinned
                probe_fire_total += len(firing_sorted)
                # non-reachable classes must NEVER fire (no fabrication).
                for key in firing_sorted:
                    if key.split("/", 2)[2] not in REACHABLE_TYPES:
                        failures.append(f"probe {scen}: non-reachable instance {key} fired")
                probe_results[scen] = {
                    "purpose": PROBE_PURPOSE[scen],
                    "query": text,
                    "firing": firing_sorted,
                    "pinned_ok": ok,
                    "cells": cells,
                }
                _emit(f"  {scen}: firing={firing_sorted} pinned_ok={ok}", fh)
                if not ok:
                    failures.append(f"probe {scen}: firing {firing_sorted} != pinned {pinned}")
            _emit(f"probe firing cells total: {probe_fire_total}", fh)

            shadow_artifact = {
                "tranche": "M.5.4.D-5",
                "generated": started,
                "workstream": "D5-3 Simulated Activation Analysis (shadow only)",
                "semantics": {
                    "operator_contract": OPERATOR_CONTRACT,
                    "fail_closed": "G-2 — surface outcome not in {classified, scored} -> no-fire with recorded reason; absent value never coerced (no-evidence is not 0.0)",
                    "mode_semantics": "C-3 — declared modes remain always-active; trigger evaluation (if ever authorised) is an additive modifier layer",
                    "action_semantics": "C-5 — fired actions are record-only ActionDirective echoes; veto/escalate never execute without separate deferred-surface authority",
                    "evaluation_timing": "G-2 sequence — pre-execution slot after context analysis, before weight composition",
                    "granularity_note": (
                        "Evaluation is INSTANCE-level (persona x mode x trigger x question). Mode-level "
                        "OR-aggregation across a mode's trigger list was a D-3 §4.3 PROPOSAL, never "
                        "ratified — immaterial for this corpus (no mode has two simultaneous fires)."
                    ),
                    "no_execution": "Nothing executes: no behaviour state is mutated, no weights recomputed, no actions dispatched; all evaluation is script-local shadow analysis.",
                },
                "corpus_cells": {
                    "total": total_cells,
                    **corpus_counts,
                    "note": "25 instances x 10 questions; derived context is per-query (shared across personas executing the same question).",
                },
                "corpus_firing_pairs": firing_pairs,
                "per_reachable_instance": [
                    p for p in per_instance if p["type"] in REACHABLE_TYPES
                ],
                "cannot_evaluate": {
                    "count": corpus_counts["cannot_evaluate"],
                    "reasons": {
                        "signal-layer-absent:cognition SignalBus unimplemented": sum(
                            1
                            for i in instances
                            if i["type"] in EVENT_TYPES
                        )
                        * len(Q_KEYS),
                        "post-execution-phase-absent:confidence is a result-phase surface": sum(
                            1
                            for i in instances
                            if i["type"] in POST_EXECUTION_TYPES
                        )
                        * len(Q_KEYS),
                        "analyser-surface-absent:no quality analyser exists": sum(
                            1
                            for i in instances
                            if i["type"] in QUALITY_TYPES
                        )
                        * len(Q_KEYS),
                    },
                },
                "fail_closed_demonstrations": {
                    "reachable_instance_probes": len(fc_checks),
                    "result": "all no-fire",
                    "ambiguous_probe": "SC-H (tier-1 collision: rigorous(strict) + creative(creative)) -> ambiguous -> no fire for every reachable instance",
                    "absent_probe": "SC-I (Q1) -> no-match/no-evidence -> no fire for every reachable instance",
                    "blank_and_invalid": "blank-input / invalid-input outcomes fail closed (D-4 contract)",
                },
                "probe_matrix": {
                    "note": "D5-6 scenario set executed in shadow (no activation); pinned expectations verified.",
                    "scenarios": probe_results,
                    "firing_cells_total": probe_fire_total,
                },
            }
            _write_json("m5s4d5-shadow-activation.json", shadow_artifact)
            _emit("wrote m5s4d5-shadow-activation.json", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # D5-4 — blast radius
            # -------------------------------------------------------------
            _emit("=== D5-4 — BLAST RADIUS ===", fh)
            context_capable = sorted(
                {inst["persona"] for inst in instances if inst["type"] in REACHABLE_TYPES}
            )
            _emit(f"context-capable personas (declare >= 1 reachable trigger): {context_capable}", fh)
            heat_map: dict[str, dict[str, str]] = {}
            for persona in PERSONAS:
                row: dict[str, str] = {}
                reachable_for_persona = [
                    i for i in inst_by_persona[persona] if i["type"] in REACHABLE_TYPES
                ]
                for qkey in Q_KEYS:
                    if not reachable_for_persona:
                        row[qkey] = "X"
                        continue
                    fires = [
                        i
                        for i in reachable_for_persona
                        if _shadow_evaluate(i["type"], i["threshold"], question_bundles[qkey])[0]
                        == "would-fire"
                    ]
                    row[qkey] = ("F:" + "+".join(sorted(i["type"] for i in fires))) if fires else "N"
                heat_map[persona] = row
                _emit(f"  {persona}: {json.dumps(row, sort_keys=True)}", fh)

            firing_pair_count = len(firing_pairs)
            coverage_artifact["counterfactual_zero_coercion"]["actual_firing_pairs"] = firing_pair_count
            _write_json("m5s4d5-trigger-coverage-matrix.json", coverage_artifact)

            # Worst-case declared-lexicon scenario (probe SC-E).
            worst = probe_results["SC-E-risk-1.0-clamp"]
            worst_directives = 0
            for key in worst["firing"]:
                persona, mode, _ = key.split("/", 2)
                for inst in inst_by_persona[persona]:
                    if inst["mode"] == mode and inst["type"] == key.split("/", 2)[2]:
                        worst_directives += len(inst["actions"])
            _emit(
                f"worst-case declared-lexicon probe (SC-E, risk=1.0): firing={worst['firing']} "
                f"record-only directive echoes={worst_directives}",
                fh,
            )

            blast_artifact = {
                "tranche": "M.5.4.D-5",
                "generated": started,
                "workstream": "D5-4 Blast Radius Analysis",
                "mechanism": {
                    "what_changes_on_fire": (
                        "Under ratified C-3 (always-active modes, triggers additive) a firing "
                        "trigger adds a triggered_modes entry plus C-5 record-only ActionDirective "
                        "echoes to behaviour_state. The prompt delta is confined to the REALISED "
                        "EXECUTION STATE echo (render.py projects behaviour_state.triggered_modes)."
                    ),
                    "what_does_not_change": (
                        "Effective weights: unchanged — weight composition consumes no derived "
                        "context (D-4 evidence: weights == pre-D-4 baseline 160/160) and C-5 makes "
                        "actions record-only (increase_weight echoes are NOT executed). No mode is "
                        "activated or deactivated (always-active). No action executes; no arbiter "
                        "is invoked; veto/escalate are echo-only."
                    ),
                    "evidence_status": (
                        "Mechanism analysis cited from ratified rulings and accepted evidence; NOT "
                        "corpus-executed — activation remains prohibited (R-D3-1). The D-6 corpus "
                        "(D5-6 design) would prove the delta confinement empirically."
                    ),
                },
                "corpus_quantification": {
                    "total_pairs": len(PERSONAS) * len(Q_NUMS),
                    "firing_pairs": firing_pair_count,
                    "firing_share": f"{firing_pair_count}/{len(PERSONAS) * len(Q_NUMS)}",
                    "personas_affected": sorted({fp["persona"] for fp in firing_pairs}),
                    "questions_affected": sorted({fp["question"] for fp in firing_pairs}),
                    "context_capable_personas": context_capable,
                    "context_capable_share": f"{len(context_capable)}/{len(PERSONAS)}",
                    "reachable_instances": cls_counts["reachable-context-derived"],
                    "reachable_share": f"{cls_counts['reachable-context-derived']}/25",
                    "max_prompt_delta_scope": (
                        "1/160 pairs (0.625%); delta confined to the realised-state echo of the "
                        "firing pair"
                    ),
                },
                "heat_map_legend": {
                    "F:<types>": "would-fire (reachable instance fires under ratified C-1 semantics)",
                    "N": "no-fire (persona declares >= 1 reachable trigger; none fire on this question)",
                    "X": "cannot-evaluate (persona declares only deferred/event/quality-class triggers)",
                },
                "heat_map": heat_map,
                "worst_case_declared_lexicon": {
                    "scenario": "SC-E-risk-1.0-clamp",
                    "query": PROBE_SCENARIOS["SC-E-risk-1.0-clamp"],
                    "risk_score": 1.0,
                    "clamp_recorded": True,
                    "personas_firing": sorted(k.split("/")[0] for k in worst["firing"]),
                    "record_only_directive_echoes": worst_directives,
                    "arbiter_execution": False,
                    "note": (
                        "Worst case within the DECLARED lexicon: a query matching all four risk "
                        "categories. All echoes record-only; escalate(arbiter) would be echoed, "
                        "never executed (C-5)."
                    ),
                },
                "counterfactual_zero_coercion": {
                    "finding": (
                        "If absent risk evidence were coerced to 0.0, creative's low_risk trigger "
                        "would fire on every no-evidence question: 9 corpus firing pairs instead of "
                        f"{firing_pair_count} (9x blast radius), with speculative semantics "
                        "(absence of evidence treated as zero risk). D-4's fail-closed absence "
                        "design is load-bearing for trigger safety."
                    ),
                    "counterfactual_firing_pairs": risk_no_evidence,
                    "actual_firing_pairs": firing_pair_count,
                },
                "outside_scope_note": (
                    "Event-class (13 instances) and quality-class (5 instances) triggers cannot "
                    "contribute to any blast radius under current surfaces (signal layer and "
                    "analysers absent) — they cannot-evaluate, never would-fire (no fabrication)."
                ),
            }
            _write_json("m5s4d5-blast-radius.json", blast_artifact)
            _emit("wrote m5s4d5-blast-radius.json", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # D5-5 — action dependency matrix
            # -------------------------------------------------------------
            _emit("=== D5-5 — ACTION DEPENDENCY MATRIX ===", fh)

            def _classify_action(action: str, actor: str) -> tuple[str, str]:
                if action == "increase_weight" and actor == "self":
                    return (
                        "deferred",
                        "Engine-owned target exists (weight composition); no action executor; "
                        "C-5 record-only echo until an activation tranche defines execution",
                    )
                if action == "veto":
                    return (
                        "deferred",
                        "Governance-owned semantics; the consensus engine's veto is a separate "
                        "mechanism; no behaviour-layer consumer; R-C7 defers governance activation",
                    )
                if actor == "arbiter":
                    return (
                        "arbiter-dependent",
                        "Touches deferred arbiter surfaces (§16.25.2, R-C7); record-only echo only "
                        "per C-5; never executes without separate deferred-surface authority",
                    )
                return (
                    "unowned",
                    "No runtime consumer anywhere; declarative only (adversarial directive "
                    "vocabulary with no interpreting subsystem)",
                )

            directive_rows: list[dict[str, Any]] = []
            dir_counts = {"executable": 0, "deferred": 0, "unowned": 0, "arbiter-dependent": 0}
            seen_modes: set[tuple[str, str]] = set()
            for inst in instances:
                mode_key = (inst["persona"], inst["mode"])
                if mode_key in seen_modes:
                    continue
                seen_modes.add(mode_key)
                for a in inst["actions"]:
                    action = a.get("action")
                    actor = a.get("actor")
                    classification, rationale = _classify_action(action, actor)
                    dir_counts[classification] = dir_counts.get(classification, 0) + 1
                    directive_rows.append(
                        {
                            "persona": inst["persona"],
                            "mode": inst["mode"],
                            "action": action,
                            "actor": actor,
                            "classification": classification,
                            "executes_today": False,
                            "rationale": rationale,
                        }
                    )
            _emit(f"action directives (mode-level): {len(directive_rows)} -> {json.dumps(dir_counts, sort_keys=True)}", fh)
            expected_dir = {"executable": 0, "deferred": 12, "unowned": 4, "arbiter-dependent": 1}
            if len(directive_rows) != 17 or dir_counts != expected_dir:
                failures.append(
                    f"actions: directive counts {dir_counts} (n={len(directive_rows)}) != expected {expected_dir}"
                )

            action_artifact = {
                "tranche": "M.5.4.D-5",
                "generated": started,
                "workstream": "D5-5 Action Dependency Analysis",
                "totals": {"directives": len(directive_rows), **dir_counts},
                "directives": directive_rows,
                "special_attention": {
                    "escalate(actor=arbiter)": {
                        "declared_on": "safety_officer/high_alert_mode (both triggers)",
                        "classification": "arbiter-dependent",
                        "posture": (
                            "Record-only echo per C-5; arbiter surfaces deferred (§16.25.2, R-C7); "
                            "an activation tranche must keep this echo-only or reject activation"
                        ),
                    },
                    "veto": {
                        "declared_on": "ethicist/ethical_alert_mode (ethical_violation_detected)",
                        "classification": "deferred",
                        "posture": (
                            "Governance-owned semantics; consensus veto is a distinct mechanism; "
                            "no behaviour-layer consumer; R-C7 defers governance activation"
                        ),
                    },
                },
                "historical_record": {
                    "idempotence_and_feedback_loops": HISTORICAL_RECORD["trigger_action_idempotence"],
                    "note": (
                        "The historical trigger-engine design required an action executor with "
                        "idempotence guards and feedback-loop prevention ((mode, trigger_hash) "
                        "token) — never implemented; C-5 record-only is the current safe posture."
                    ),
                },
            }
            _write_json("m5s4d5-action-dependency-matrix.json", action_artifact)
            _emit("wrote m5s4d5-action-dependency-matrix.json", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # D5-6 — validation corpus design
            # -------------------------------------------------------------
            _emit("=== D5-6 — VALIDATION CORPUS DESIGN (design only; NOT authorised for execution) ===", fh)
            corpus_design = {
                "tranche": "M.5.4.D-5 (design output)",
                "status": "DESIGNED — NOT AUTHORISED FOR EXECUTION (R-D3-1 gate-b remains unmet until authorised and executed)",
                "generated": started,
                "workstream": "D5-6 Validation Corpus Design",
                "materialisation_basis": (
                    "Accepted M.5.4.A-2 corpus exactly as accepted (M.5.4.B precedent: prompts "
                    "executed without mutation, 160/160 equality)"
                ),
                "persona_set": {
                    "regression": PERSONAS,
                    "focus_context_capable": context_capable,
                    "rationale": (
                        "All 16 personas for regression byte-identity; focus set = personas "
                        "declaring reachable (context-derived) triggers"
                    ),
                },
                "scenario_set": [
                    {
                        "id": scen,
                        "text": PROBE_SCENARIOS[scen],
                        "purpose": PROBE_PURPOSE[scen],
                        "expected_derived_context": {
                            "intent_class": PINNED_PROBE_CONTEXT[scen][0],
                            "risk_score": PINNED_PROBE_CONTEXT[scen][1],
                        },
                        "expected_firing": sorted(PINNED_PROBE_FIRING[scen]),
                    }
                    for scen in PROBE_SCENARIOS
                ],
                "regression_set": {
                    "accepted_corpus": "Q1..Q10 x 16 personas (160 pairs)",
                    "baseline": "materialisations-d4/ (accepted D-4 corpus)",
                    "expectation": (
                        "byte-identity for all non-firing pairs; the single expected firing pair "
                        "(creative x Q6) may differ ONLY in the realised-state echo "
                        "(triggered_modes + record-only action directives)"
                    ),
                },
                "trigger_coverage_set": {
                    "reachable_instances_covered": sorted(
                        p["instance"] for p in per_instance if p["type"] in REACHABLE_TYPES
                    ),
                    "coverage_requirement": (
                        "every reachable instance must have >= 1 firing scenario and >= 1 "
                        "non-firing scenario; fail-closed set (SC-H ambiguous, SC-I no-evidence, "
                        "blank, invalid) must produce zero fires; deferred/event/quality classes "
                        "must remain silent across ALL scenarios (no fabrication)"
                    ),
                    "silence_set": sorted(
                        p["instance"] for p in per_instance if p["type"] not in REACHABLE_TYPES
                    ),
                },
                "success_metrics": [
                    "determinism: 100% byte-identical prompt reproduction across repeated runs (per persona x scenario)",
                    "firing accuracy: trigger fires exactly when the ratified C-1 condition holds (pinned per-scenario expectation)",
                    "fail-closed integrity: ambiguous / no-evidence / blank / invalid inputs produce zero fires",
                    "delta confinement: non-firing pairs byte-identical to the accepted D-4 baseline; firing-pair deltas confined to the realised-state echo",
                    "weight invariance: effective weights equal the pre-activation baseline for ALL pairs (C-5 record-only)",
                    "differentiation preservation: pairwise persona similarity within accepted M.5.4.B bounds; no new collisions",
                    "output-contract conformance: not degraded vs the accepted M.5.4.B baseline (interpreted per F-B-8 truncation caveat)",
                    "governance preservation: no arbiter invocation; veto/escalate echo-only; governance_boundaries carriage unchanged in all materialisations",
                ],
                "execution_preconditions": [
                    "R-D3-1 gate-a satisfied: context derivation exists (accepted D-4)",
                    "R-D3-1 gate-b: this corpus must be AUTHORISED for provider execution (currently unauthorised)",
                    "C-1/C-3/C-5 rulings remain the activation semantics",
                    "provider configuration authorised by separate directive (M.5.4.B OLLAMA precedent)",
                ],
                "out_of_scope": [
                    "trigger implementation in cognition/ (activation tranche scope)",
                    "event-class and quality-class activation (surfaces absent)",
                    "post-execution trigger phase (low_confidence)",
                    "tier-based materialisation (P4 deferred)",
                ],
            }
            _write_json("m5s4d5-validation-corpus-design.json", corpus_design)
            _emit("wrote m5s4d5-validation-corpus-design.json", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # D5-7 — activation acceptance criteria
            # -------------------------------------------------------------
            _emit("=== D5-7 — ACTIVATION ACCEPTANCE CRITERIA (definition only) ===", fh)
            acceptance = {
                "tranche": "M.5.4.D-5 (design output)",
                "generated": started,
                "workstream": "D5-7 Regression Safety Review",
                "applies_to": "any future trigger-activation tranche (post D-6 corpus authorisation and execution)",
                "criteria": [
                    {
                        "id": "AC-VA-1",
                        "criterion": "Determinism",
                        "requirement": "Same inputs -> same triggered_modes, same prompt bytes, 100% of the time",
                        "failure_posture": "rollback candidate",
                    },
                    {
                        "id": "AC-VA-2",
                        "criterion": "Non-firing byte-identity",
                        "requirement": "Every (persona, question) pair with no firing trigger is byte-identical to the accepted pre-activation baseline",
                        "failure_posture": "rollback candidate",
                    },
                    {
                        "id": "AC-VA-3",
                        "criterion": "Firing-pair delta confinement",
                        "requirement": "Firing pairs differ from baseline ONLY in the realised-state echo (triggered_modes + record-only action directives); all other sections byte-identical",
                        "failure_posture": "rollback candidate",
                    },
                    {
                        "id": "AC-VA-4",
                        "criterion": "Weight invariance",
                        "requirement": "Effective weights equal the pre-activation baseline for ALL pairs, firing or not (C-5 record-only)",
                        "failure_posture": "tranche rejected",
                    },
                    {
                        "id": "AC-VA-5",
                        "criterion": "Fail-closed integrity",
                        "requirement": "Ambiguous / no-evidence / blank / invalid derived context produces zero fires; absent values never coerced (no-evidence is not 0.0)",
                        "failure_posture": "tranche rejected",
                    },
                    {
                        "id": "AC-VA-6",
                        "criterion": "No fabrication",
                        "requirement": "Deferred, event-class and quality-class triggers never fire (cannot-evaluate, never would-fire) on any scenario",
                        "failure_posture": "tranche rejected",
                    },
                    {
                        "id": "AC-VA-7",
                        "criterion": "Record-only actions",
                        "requirement": "No action executes; no arbiter invocation; veto/escalate are echo-only (C-5); no feedback loop possible",
                        "failure_posture": "tranche rejected",
                    },
                    {
                        "id": "AC-VA-8",
                        "criterion": "Differentiation preservation",
                        "requirement": "Pairwise persona similarity remains materially below collision thresholds (M.5.4.B F-B-3 baseline); no new persona collisions",
                        "failure_posture": "rollback candidate",
                    },
                    {
                        "id": "AC-VA-9",
                        "criterion": "Output-contract preservation",
                        "requirement": "Output-field conformance not degraded vs the accepted M.5.4.B baseline (truncation-aware per F-B-8)",
                        "failure_posture": "rollback candidate",
                    },
                    {
                        "id": "AC-VA-10",
                        "criterion": "Governance preservation",
                        "requirement": "governance_boundaries carriage unchanged in every materialisation; no governance activation (R-C7)",
                        "failure_posture": "tranche rejected",
                    },
                    {
                        "id": "AC-VA-11",
                        "criterion": "Regression suite",
                        "requirement": "All accepted regression suites pass (D-1/D-2/D-4 suites minimum)",
                        "failure_posture": "rollback candidate",
                    },
                    {
                        "id": "AC-VA-12",
                        "criterion": "No grammar change",
                        "requirement": "Grammar digest unchanged; existing Chord specifications remain valid (RG-5 lineage)",
                        "failure_posture": "tranche rejected",
                    },
                    {
                        "id": "AC-VA-13",
                        "criterion": "Traceability",
                        "requirement": "Every firing decision carries a machine-readable reason (trigger, condition, matched context values) replayable under R-C5 spirit",
                        "failure_posture": "tranche cannot be accepted",
                    },
                ],
                "maximum_acceptable_drift": {
                    "context_capable_personas": len(context_capable),
                    "note": (
                        "Only personas declaring reachable (context-derived) triggers can change "
                        f"state: {len(context_capable)}/{len(PERSONAS)} "
                        f"({', '.join(context_capable)}). Event/quality/post-execution classes "
                        "cannot change state (surfaces absent)."
                    ),
                },
            }
            _write_json("m5s4d5-activation-acceptance-criteria.json", acceptance)
            _emit("wrote m5s4d5-activation-acceptance-criteria.json", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # D-6 recommendation package
            # -------------------------------------------------------------
            _emit("=== D-6 RECOMMENDATION PACKAGE (evidence-only) ===", fh)
            recommendation = {
                "tranche": "M.5.4.D-5 (recommendation output)",
                "generated": started,
                "workstream": "D-6 Recommendation Package",
                "primary_question_answer": (
                    "Both candidate outcomes are PARTIALLY true, and the evidence separates them: "
                    "(1) 'Limited activation appears mechanically safe' — the 6 reachable "
                    "context-derived instances evaluate deterministically under ratified C-1 "
                    "semantics, produce exactly 1 corpus firing pair, fail closed on ambiguous/"
                    "absent/blank/invalid context, and (under C-3/C-5) would change only the "
                    "realised-state echo with weights untouched. (2) 'Trigger activation should "
                    "remain disabled' — R-D3-1 gate-b (validation corpus authorised AND executed) "
                    "remains unmet, derivation corpus coverage is 10% (1/10 questions classify, "
                    "1/10 score), and the existing corpus would exercise only the low_risk "
                    "boundary pair."
                ),
                "options": [
                    {
                        "id": "OPT-1",
                        "option": "Authorise D-6: execute the designed validation corpus (D5-6) against the accepted A-2 materialisation with the 6-instance pre-execution activation, per the D5-7 acceptance criteria",
                        "evidence_for": [
                            "activation semantics fully ratified (C-1/C-3/C-5)",
                            "shadow analysis shows a 1/160-pair corpus blast radius, fail-closed proven",
                            "D-4 absence design proven load-bearing (0.0-coercion counterfactual)",
                            "M.5.4.B precedent: A-2 corpus executes without mutation",
                        ],
                        "evidence_against": [
                            "corpus derivation coverage 10% — most scenarios exercise fail-closed silence rather than firing",
                            "provider cost for 176+ executions (16 personas x 11 scenarios) with 11 expected firing cells",
                        ],
                    },
                    {
                        "id": "OPT-2",
                        "option": "Remain disabled; enrich derivation coverage first (lexicon/vocabulary expansion is behaviour-changing and would itself require a validation cycle)",
                        "evidence_for": [
                            "coverage gaps are the binding constraint: 90% no-match / no-evidence on the accepted corpus",
                            "the current corpus cannot discriminate high_risk thresholds (max observed 0.3 vs thresholds 0.5-0.7)",
                        ],
                        "evidence_against": [
                            "delays any empirical trigger evidence indefinitely",
                            "derivation enrichment without a trigger consumer has no observable behavioural value",
                        ],
                    },
                    {
                        "id": "OPT-3",
                        "option": "Remain disabled pending richer derived surfaces (event/signal class, quality analysers) — full-scope activation only",
                        "evidence_for": [
                            "72% of declared instances (18/25) remain impossible; partial activation leaves most declared cognition inert",
                        ],
                        "evidence_against": [
                            "M.3 substrate disposition for signals/hooks is still an open ruling (reserved for ADR-M3) — event-class prerequisites are not decided",
                            "largest blast-radius surface; highest risk; no interim evidence gathered",
                        ],
                    },
                ],
                "evidence_summary": {
                    "reachable_instances": cls_counts["reachable-context-derived"],
                    "corpus_firing_pairs": firing_pair_count,
                    "probe_firing_cells": probe_fire_total,
                    "fail_closed_checks": len(fc_checks),
                    "coverage": {
                        "intent_classified": f"{intent_classified}/{len(Q_NUMS)}",
                        "risk_scored": f"{risk_scored}/{len(Q_NUMS)}",
                    },
                    "actions_executable_today": dir_counts["executable"],
                },
                "no_implementation": "This package recommends nothing and implements nothing; the decision is reserved for tech-lead authority.",
            }
            _write_json("m5s4d5-d6-recommendation.json", recommendation)
            _emit("wrote m5s4d5-d6-recommendation.json", fh)
            _emit("", fh)

            # -------------------------------------------------------------
            # CC-9 — immutability (after) + regression
            # -------------------------------------------------------------
            _emit("=== CC-9 — IMMUTABILITY (after) + REGRESSION ===", fh)
            immutability_ok = True
            for label, path in immutable_paths.items():
                after = _tree_digest(path) if path.exists() else None
                ok = after == digests_before[label]
                immutability_ok = immutability_ok and ok
                _emit(f"digest(after)  {label}: {after} unchanged={ok}", fh)
                if not ok:
                    failures.append(f"immutability: {label} changed during run")
            _emit(f"accepted-artefact immutability: {immutability_ok}", fh)
            _emit("", fh)

            _emit("running D-tranche regression suites (d1 + d2 + d4)...", fh)
            regression_files = [
                "tests/test_hitl_3_batch_m_m5s4d1_single_source_io.py",
                "tests/test_hitl_3_batch_m_m5s4d2_dynamic_rules.py",
                "tests/test_hitl_3_batch_m_m5s4d4_context_derivation.py",
            ]
            proc = subprocess.run(
                [sys.executable, "-m", "pytest", "-q", *regression_files],
                cwd=REPO,
                capture_output=True,
                text=True,
                timeout=1200,
            )
            tail = proc.stdout.strip().splitlines()[-1:] or ["<no output>"]
            regression_ok = proc.returncode == 0
            _emit(f"regression exit code: {proc.returncode}", fh)
            _emit(f"regression summary: {tail[0]}", fh)
            if not regression_ok:
                failures.append("regression: D-tranche suites failed")
            _emit("", fh)

            # -------------------------------------------------------------
            # Verdict
            # -------------------------------------------------------------
            verdict = "PASS" if not failures and grammar_pinned and purity_clean and regression_ok and immutability_ok else "FAIL"
            _emit("=== CHECK SUMMARY ===", fh)
            _emit(f"failures: {len(failures)}", fh)
            for f_ in failures:
                _emit(f"  FAIL: {f_}", fh)
            _emit("", fh)
            _emit("=== VERDICT ===", fh)
            _emit(f"M.5.4.D-5 VALIDATION CORPUS ANALYSIS VERDICT: {verdict}", fh)
            _emit(
                "Shadow-only analysis complete: no trigger activation, no action "
                "execution, no weight mutation, no provider execution. Paused for "
                "tech-lead review before any D-6 consideration.",
                fh,
            )
            _emit("", fh)
            fh.write("=== SCRIPT SOURCE ===\n")
            src.seek(0)
            fh.write(src.read())
    except subprocess.TimeoutExpired:
        with open(EVIDENCE, "a", encoding="utf-8") as fh:
            _emit("REGRESSION TIMEOUT: D-tranche suites exceeded 1200s", fh)
        verdict = "FAIL"
    finally:
        _x9._X9_SESSION_LOG_PATH = original_x9_path
        shutil.rmtree(x9_dir, ignore_errors=True)
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())