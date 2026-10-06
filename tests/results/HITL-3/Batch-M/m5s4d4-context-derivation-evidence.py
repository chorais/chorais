"""M.5.4.D-4 — Deterministic Context Derivation (evidence script).

Companion to ``tests/test_hitl_3_batch_m_m5s4d4_context_derivation.py``. Produces
the tranche evidence artefacts:

- tests/results/HITL-3/Batch-M/materialisations-d4/prompts.<q>/<persona>/prompt.txt
    The FINAL provider-ready prompt under D-4 context derivation. The accepted
    corpora (``materialisations/``, ``-a2/``, ``-M-5-4-B/``, ``-d1/``, ``-d2/``)
    are NEVER overwritten — their digests are recorded before and after the run
    to prove immutability.
- matrix-d4.json                        per-pair materialisation matrix
- determinism-evidence-d4.json          same-context + cross-context evidence
- comparison-d4-vs-d2.json/.md          D-4 vs accepted D-2 corpus comparison;
                                        changed pairs must differ ONLY by the
                                        derived_context block
- derivation-matrix-d4.json             engine-level derivation matrix: corpus
                                        questions + synthetic scenarios, pinned
                                        outcomes, replay verification (RG-1/RG-3)
- explainability-evidence-d4.json       trace-field completeness per outcome
                                        class (RG-4)
- m5s4d4-context-derivation-evidence.txt script source + console transcript
                                        (incl. the RG-2 regression suite run)

MANDATE GUARDS:
- No provider execution, no network, no OLLAMA usage. The ONLY backend is the
  in-process capture backend; OLLAMA_ENDPOINT / OLLAMA_MODEL are never read.
- No trigger activation, no action execution, no behaviour-mode changes: the
  derivation layer is built, not consumed (R-D3-1/R-D3-2/R-D3-3). Effective
  weights and behaviour state are verified unchanged against the pre-D-4
  baseline for every corpus pair.
- This script writes evidence artefacts only and never mutates accepted
  corpora, matrices, or production code.
- RG-8: the grammar carries no derived-context production; digest recorded.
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
MATERIALISATIONS_D4 = RESULTS / "materialisations-d4"
D2_MATERIALISATIONS = RESULTS / "materialisations-d2"
A2_MATERIALISATIONS = RESULTS / "materialisations-a2"
BASELINE_MATERIALISATIONS = RESULTS / "materialisations"
B_MATERIALISATIONS = RESULTS / "materialisations-M-5-4-B"
D1_MATERIALISATIONS = RESULTS / "materialisations-d1"
EVIDENCE = RESULTS / "m5s4d4-context-derivation-evidence.txt"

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
# Corpus: 16 personas x 10 questions (identical inventory to accepted M.5.4.A/A-2/D-1/D-2)
# ---------------------------------------------------------------------------

PERSONAS = sorted(H.EXPECTED_PERSONAS)
QUESTIONS: dict[int, str] = dict(H.QUESTIONS)
Q_NUMS = sorted(QUESTIONS)

SECTION_HEADERS = (
    "PERSONA SPECIFICATION:",
    "REALISED EXECUTION STATE:",
    "IO CONTRACT:",
    "TASK CONTEXT:",
)
INFRA_SURFACES = (
    "execution_id",
    "request_id",
    "trace_id",
    "routing_metadata",
    "user_intent",
)
SCAFFOLD_1 = "SYSTEM:"
SCAFFOLD_2 = (
    "You are the persona described below. Use this configuration to shape "
    "your reasoning, but do not describe the configuration itself."
)

IO_SURFACE_NAMES = (
    "io_schema",
    "io_multiplicity",
    "metadata_requirements",
    "required_output_fields",
)
IO_SURFACE_JSON = tuple(f'"{name}"' for name in IO_SURFACE_NAMES)

# Alternate execution context for cross-context determinism (fixed values).
ALT_EXECUTION_ID = "exec-m5s4d4-alt"
ALT_REQUEST_ID = "req-m5s4d4-alt"
ALT_TRACE_ID = "trace-m5s4d4-alt"

# Pinned corpus derivation expectations: only Q3 (intent_class=strategic) and
# Q6 (risk_score=0.3) surface under the accepted M.5.4.A corpus; all other
# pairs materialise unchanged (D-2-style gating).
EXPECTED_DERIVED: dict[int, dict[str, dict[str, Any]]] = {
    3: {
        "intent_class": {"outcome": "classified", "result": "strategic"},
        "risk_score": {"outcome": "no-evidence", "result": None},
    },
    6: {
        "intent_class": {"outcome": "no-match", "result": None},
        "risk_score": {"outcome": "scored", "result": 0.3},
    },
}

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
    """Split a rendered prompt into its structural surfaces (A-2/D-1/D-2/D-4 format)."""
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
    runtime_keys: set[str] = set()
    for section in (parsed["realised"], parsed["io"], parsed["task"]):
        if isinstance(section, dict):
            runtime_keys |= set(section)
    parsed["infra_in_runtime_sections"] = sorted(runtime_keys & set(INFRA_SURFACES))
    parsed["spec_config_keys"] = sorted(parsed["persona"].get("config") or {})
    parsed["spec_io_free"] = all(
        surface not in sections["PERSONA SPECIFICATION:"] for surface in IO_SURFACE_JSON
    )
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
# Declared persona names (lexical evidence; naming-drift finding carried from A-2)
# ---------------------------------------------------------------------------


def _declared_persona_names() -> dict[str, str]:
    declared: dict[str, str] = {}
    for category in ("core", "adversarial", "specialists"):
        for chord_path in sorted(
            (REPO / "standard_library" / "personas" / category).rglob("*.chord")
        ):
            persona = chord_path.parent.parent.name
            for line in chord_path.read_text(encoding="utf-8").splitlines():
                stripped = line.strip()
                if stripped.startswith("persona > cognition"):
                    name = stripped.split("cognition", 1)[1].split("@", 1)[0].strip()
                    declared[persona] = name
                    break
    return declared


DECLARED_NAMES = _declared_persona_names()


# ---------------------------------------------------------------------------
# Engine-level helpers (in-process; no provider)
# ---------------------------------------------------------------------------

from cognition.context import (  # noqa: E402
    DERIVATION_VERSION,
    derive_context,
    echo_view,
    has_surfaced_result,
)
from cognition.engine.contracts import ExecutionContext, GovernanceContext, PersonaModel  # noqa: E402
from cognition.engine.runtime import CognitionEngineRuntime  # noqa: E402
from cognition.registry.resolve import resolve_reference  # noqa: E402


def _engine_context(user_intent: str) -> ExecutionContext:
    return ExecutionContext(
        execution_id="exec-m5s4d4-evidence",
        request_id="req-m5s4d4-evidence",
        input_payload={"query": user_intent},
        user_intent=user_intent,
        risk_level="low",
        cluster_type=None,
        governance=GovernanceContext(profile_id="baseline", policy_version="1.0", rights={}),
        determinism_seed="seed-m5s4d4-evidence",
        routing_metadata={},
    )


def _expected_base_bias(base: dict[str, float]) -> dict[str, float]:
    """Pre-D-4 composition semantics under the delegated corpus context
    (user_intent = verbatim query, risk_level = 'low', cluster_type = None);
    no dynamic rule fires on verbatim query text."""
    expected = {str(k): float(v) for k, v in sorted((base or {}).items())}
    expected["intent_bias"] = expected.get("intent_bias", 0.0) + 0.1
    expected["risk_bias"] = expected.get("risk_bias", 0.0) + 0.1
    return expected


# ---------------------------------------------------------------------------
# Derivation matrix scenarios (engine-level, in-process; no provider)
# ---------------------------------------------------------------------------

SYNTHETIC_SCENARIOS: dict[str, Any] = {
    "S-ambiguous": "Use rigorous creative brainstorming",
    "S-tier2-implicit": "take a long-term view of the roadmap",
    "S-tier-priority": "provide a novel solution strategy",
    "S-clamp": "delete the production credential and bypass validation",
    "S-word-boundary": "check the reproduction pipeline",
    "S-blank": "",
    "S-invalid": 123,
}

# scenario -> (gate, intent (outcome, result), risk (outcome, result))
PINNED_DERIVATION: dict[str, tuple[bool, tuple[str, Any], tuple[str, Any]]] = {}
for _qn in Q_NUMS:
    _expected = EXPECTED_DERIVED.get(_qn)
    if _expected is not None:
        PINNED_DERIVATION[f"Q{_qn}"] = (
            True,
            (
                _expected["intent_class"]["outcome"],
                _expected["intent_class"]["result"],
            ),
            (_expected["risk_score"]["outcome"], _expected["risk_score"]["result"]),
        )
    else:
        PINNED_DERIVATION[f"Q{_qn}"] = (
            False,
            ("no-match", None),
            ("no-evidence", None),
        )
PINNED_DERIVATION.update(
    {
        "S-ambiguous": (False, ("ambiguous", None), ("no-evidence", None)),
        "S-tier2-implicit": (True, ("classified", "strategic"), ("no-evidence", None)),
        "S-tier-priority": (True, ("classified", "strategic"), ("no-evidence", None)),
        "S-clamp": (True, ("no-match", None), ("scored", 1.0)),
        "S-word-boundary": (False, ("no-match", None), ("no-evidence", None)),
        "S-blank": (False, ("blank-input", None), ("blank-input", None)),
        "S-invalid": (False, ("invalid-input", None), ("invalid-input", None)),
    }
)

REQUIRED_INTENT_FIELDS = ("result", "outcome", "applied_rule", "matched_terms", "decision_path", "skips")
REQUIRED_RISK_FIELDS = (
    "result",
    "outcome",
    "applied_rules",
    "matched_terms",
    "score_components",
    "decision_path",
    "skips",
)


def _fields_complete(bundle: dict[str, Any]) -> bool:
    """RG-4: every surface record carries the full explainability field set."""
    intent = bundle["surfaces"]["intent_class"]
    risk = bundle["surfaces"]["risk_score"]
    if not all(field in intent for field in REQUIRED_INTENT_FIELDS):
        return False
    if not all(field in risk for field in REQUIRED_RISK_FIELDS):
        return False
    if not intent["decision_path"] or not risk["decision_path"]:
        return False
    return True


def main() -> int:
    import chorais.execution.x9_enforcement_runtime as _x9

    x9_dir = tempfile.mkdtemp(prefix="m5s4d4-x9-")
    original_x9_path = _x9._X9_SESSION_LOG_PATH
    _x9._X9_SESSION_LOG_PATH = Path(x9_dir) / "x9-m5s4d4.md"

    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    verdict = "FAIL"
    try:
        with open(__file__, "r", encoding="utf-8") as src, open(
            EVIDENCE, "w", encoding="utf-8"
        ) as fh:
            fh.write("=== M.5.4.D-4 context derivation evidence — console transcript ===\n")
            fh.write(f"started: {started}\n\n")
            _emit("M.5.4.D-4 DETERMINISTIC CONTEXT DERIVATION — evidence capture", fh)
            _emit(f"repo:    {REPO}", fh)
            _emit(f"corpus:  {len(PERSONAS)} personas x {len(Q_NUMS)} questions", fh)
            _emit(f"personas: {', '.join(PERSONAS)}", fh)
            _emit("", fh)
            _emit(
                "Capture mode: delegated chain with in-process capture backend;",
                fh,
            )
            _emit(
                "NO provider execution, NO network, NO OLLAMA, NO env reads "
                "(OLLAMA_ENDPOINT / OLLAMA_MODEL never consulted).",
                fh,
            )
            _emit(
                "Derivation layer is built, not consumed (R-D3-1/2/3): no "
                "trigger activation, no action execution, no behaviour-mode "
                "change; effective weights and behaviour state are verified "
                "unchanged against the pre-D-4 baseline for every pair.",
                fh,
            )
            _emit(
                "Accepted corpora are read-only inputs; immutability is "
                "digest-verified before and after the run.",
                fh,
            )
            _emit("", fh)

            # -------------------------------------------------------------
            # Accepted-artefact immutability digests (before)
            # -------------------------------------------------------------
            immutable_paths = {
                "materialisations/": BASELINE_MATERIALISATIONS,
                "materialisations-a2/": A2_MATERIALISATIONS,
                "materialisations-M-5-4-B/": B_MATERIALISATIONS,
                "materialisations-d1/": D1_MATERIALISATIONS,
                "materialisations-d2/": D2_MATERIALISATIONS,
                "matrix.json": RESULTS / "matrix.json",
                "matrix-a2.json": RESULTS / "matrix-a2.json",
                "matrix-d1.json": RESULTS / "matrix-d1.json",
                "matrix-d2.json": RESULTS / "matrix-d2.json",
                "comparison-d1-vs-a2.json": RESULTS / "comparison-d1-vs-a2.json",
                "comparison-d2-vs-d1.json": RESULTS / "comparison-d2-vs-d1.json",
                "determinism-evidence-d1.json": RESULTS / "determinism-evidence-d1.json",
                "determinism-evidence-d2.json": RESULTS / "determinism-evidence-d2.json",
                "dynamic-rule-firing-matrix-d2.json": RESULTS / "dynamic-rule-firing-matrix-d2.json",
                "fail-closed-evidence-d2.json": RESULTS / "fail-closed-evidence-d2.json",
            }
            digests_before: dict[str, str | None] = {}
            for label, path in immutable_paths.items():
                digests_before[label] = _tree_digest(path) if path.exists() else None
                _emit(f"digest(before) {label}: {digests_before[label]}", fh)
            _emit("", fh)

            # RG-8: grammar carries no derived-context production (no grammar change).
            grammar_text = (REPO / "chord" / "grammar" / "Chord.g4").read_text(encoding="utf-8")
            grammar_digest = _sha256(grammar_text)
            grammar_clean = not any(
                token in grammar_text
                for token in ("derived_context", "intent_class", "risk_score", "derive_context")
            )
            _emit(f"grammar digest: {grammar_digest}", fh)
            _emit(f"grammar carries no derived-context production: {grammar_clean}", fh)
            _emit("", fh)

            # RG-7: derivation layer purity (no env/network/provider surface).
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
            _emit(f"derivation layer purity (no env/network/provider tokens): {purity_clean}", fh)
            _emit("", fh)

            if MATERIALISATIONS_D4.exists():
                shutil.rmtree(MATERIALISATIONS_D4)
            MATERIALISATIONS_D4.mkdir(parents=True)

            runtime = CognitionEngineRuntime()
            resolved = {
                persona: resolve_reference(
                    kind="persona", reference=f"{persona}@1.0.0", repo_root=REPO, runtime_hub=None
                )
                for persona in PERSONAS
            }

            matrix: list[dict[str, Any]] = []
            determinism: list[dict[str, Any]] = []
            parsed_first: dict[tuple[int, str], dict[str, Any]] = {}
            first_prompt: dict[tuple[int, str], str] = {}
            failures: list[str] = []

            # -------------------------------------------------------------
            # Corpus capture: 160 pairs, first + second (same context)
            # -------------------------------------------------------------
            for qn in Q_NUMS:
                for persona in PERSONAS:
                    try:
                        first = H._capture(persona, qn)
                        second = H._recapture(persona, qn)
                    except Exception as exc:  # noqa: BLE001 — audit records, never masks
                        failures.append(f"Q{qn}/{persona}: capture failed: {exc!r}")
                        _emit(f"[FAIL] Q{qn} {persona}: capture failed: {exc!r}", fh)
                        continue

                    prompt = first["prompt"]
                    identical = first["prompt"] == second["prompt"]
                    identity_stable = (
                        first["carriage"]["delegation_identity"]
                        == second["carriage"]["delegation_identity"]
                    )
                    first_prompt[(qn, persona)] = prompt

                    pair_dir = MATERIALISATIONS_D4 / f"prompts.{qn}" / persona
                    pair_dir.mkdir(parents=True, exist_ok=True)
                    (pair_dir / "prompt.txt").write_text(prompt, encoding="utf-8")

                    structure_ok = True
                    parse_error = ""
                    parsed: dict[str, Any] | None = None
                    try:
                        parsed = _parse_prompt(prompt)
                        parsed_first[(qn, persona)] = parsed
                    except Exception as exc:  # noqa: BLE001
                        structure_ok = False
                        parse_error = repr(exc)

                    persona_id_ok = parsed is not None and parsed["persona"].get(
                        "persona_id"
                    ) in (
                        persona,
                        persona.lower(),
                        DECLARED_NAMES.get(persona, "").lower(),
                    )
                    carriage = first["carriage"]
                    actor_ok = carriage.get("actor_reference") == f"{persona}@1.0.0"
                    anchors_ok = bool(
                        prompt.endswith("\n\nASSISTANT:\n")
                        and all(m in prompt for m in ("SYSTEM:", "USER:", "ASSISTANT:"))
                    )
                    infra_absent = bool(
                        parsed is not None and not parsed["infra_in_runtime_sections"]
                    )
                    user_ok = parsed is not None and parsed["user_section"] == QUESTIONS[qn]
                    persona_spec_present = bool(
                        parsed is not None and "PERSONA SPECIFICATION:" in parsed["sections"]
                    )
                    io_single_sourced = bool(
                        parsed is not None
                        and parsed["spec_io_free"]
                        and not (set(parsed["spec_config_keys"]) & set(IO_SURFACE_NAMES))
                    )
                    io_contract_present = bool(parsed is not None and parsed["io"])
                    contract = (parsed or {}).get("io") or {}
                    required_fields_carried = contract.get("required_output_fields") is not None

                    realised = (parsed or {}).get("realised") or {}
                    rule_trace_absent = "dynamic_rule_trace" not in realised

                    # ---------------------------------------------------------
                    # D-4 derived-context expectations (gating + pinned outcomes)
                    # ---------------------------------------------------------
                    expected = EXPECTED_DERIVED.get(qn)
                    derived_ok = True
                    derived_detail = ""
                    if expected is None:
                        derived_ok = "derived_context" not in realised
                        derived_detail = "" if derived_ok else "derived_context unexpectedly present"
                        derived_materialised = False
                        derived_surfaces: dict[str, Any] | None = None
                    else:
                        derived_materialised = "derived_context" in realised
                        echo = realised.get("derived_context")
                        if not derived_materialised:
                            derived_ok = False
                            derived_detail = "derived_context absent (expected surfaced)"
                            derived_surfaces = None
                        else:
                            derived_surfaces = echo.get("surfaces") or {}
                            try:
                                assert echo.get("derivation_version") == DERIVATION_VERSION
                                # Echo carriage: input bound by digest only —
                                # the raw query is never re-carried (DR-S6-5).
                                assert sorted(echo.get("source_input") or {}) == ["query_sha256"]
                                assert echo["source_input"]["query_sha256"] == _sha256(
                                    QUESTIONS[qn]
                                )
                                for surface, want in expected.items():
                                    got = derived_surfaces.get(surface) or {}
                                    assert got.get("outcome") == want["outcome"], (
                                        f"{surface}.outcome={got.get('outcome')!r}"
                                    )
                                    assert got.get("result") == want["result"], (
                                        f"{surface}.result={got.get('result')!r}"
                                    )
                                    assert got.get("decision_path"), f"{surface}.decision_path"
                                derived_ok = True
                            except AssertionError as exc:
                                derived_ok = False
                                derived_detail = f"derived mismatch: {exc}"
                                derived_surfaces = echo.get("surfaces")

                    # RG-5/RG-6 engine observation: behaviour state unchanged
                    # (modes always-active, triggered_modes engine-evaluated
                    # and empty under the delegated context) and effective
                    # weights == pre-D-4 baseline (no derived consumption,
                    # no rule firing).
                    behaviour = realised.get("behaviour_state") or {}
                    triggered_empty = behaviour.get("triggered_modes") == []
                    model = resolved[persona]
                    weights_expected = _expected_base_bias(dict(model.weights or {}))
                    weights_ok = realised.get("effective_weights") == weights_expected

                    review_ready = bool(
                        identical
                        and structure_ok
                        and persona_id_ok
                        and actor_ok
                        and anchors_ok
                        and infra_absent
                        and user_ok
                        and persona_spec_present
                        and io_single_sourced
                        and io_contract_present
                        and required_fields_carried
                        and rule_trace_absent
                        and derived_ok
                        and triggered_empty
                        and weights_ok
                        and prompt.strip()
                        and carriage.get("governance_schema_version")
                        == "chorais-governance:1.0.0"
                        and carriage.get("delegation_counter") == 1
                    )
                    if not review_ready:
                        reasons = [
                            name
                            for name, ok in (
                                ("deterministic", identical),
                                ("structure", structure_ok),
                                ("persona_id", persona_id_ok),
                                ("actor_reference", actor_ok),
                                ("anchors", anchors_ok),
                                ("infra_absent", infra_absent),
                                ("user_lineage", user_ok),
                                ("persona_spec", persona_spec_present),
                                ("io_single_sourced", io_single_sourced),
                                ("io_contract_present", io_contract_present),
                                ("required_output_fields_carried", required_fields_carried),
                                ("rule_trace_absent", rule_trace_absent),
                                ("derived_context_expectation", derived_ok),
                                ("triggered_modes_empty", triggered_empty),
                                ("weights_pre_d4_baseline", weights_ok),
                            )
                            if not ok
                        ]
                        failures.append(
                            f"Q{qn}/{persona}: review_ready=False "
                            f"({', '.join(reasons)}){(' ' + parse_error) if parse_error else ''}"
                            f"{(' ' + derived_detail) if derived_detail else ''}"
                        )

                    task = (parsed or {}).get("task") or {}
                    matrix.append(
                        {
                            "question_no": qn,
                            "question": QUESTIONS[qn],
                            "persona": persona,
                            "prompt_generated": True,
                            "deterministic": identical,
                            "identity_stable_across_captures": identity_stable,
                            "review_ready": review_ready,
                            "prompt_chars": len(prompt),
                            "prompt_sha256": _sha256(prompt),
                            "user_section": parsed["user_section"] if parsed else None,
                            "user_section_equals_question": user_ok,
                            "materialised_persona_id": (
                                parsed["persona"].get("persona_id") if parsed else None
                            ),
                            "identity_alignment": bool(
                                parsed is not None
                                and parsed["persona"].get("persona_id") == persona
                            ),
                            "scaffold_matches_renderer_contract": structure_ok,
                            "sections_present": parsed["sections"] if parsed else [],
                            "realised_keys": sorted(realised),
                            "triggered_modes_present": (
                                "triggered_modes" in (realised.get("behaviour_state") or {})
                            ),
                            "triggered_modes_empty": triggered_empty,
                            "effective_weights_present": "effective_weights" in realised,
                            "effective_weights_pre_d4_baseline": weights_ok,
                            # D-2 fields (still pinned).
                            "dynamic_rule_trace_materialised": not rule_trace_absent,
                            # D-4 fields.
                            "derived_context_materialised": derived_materialised,
                            "derived_surfaces": derived_surfaces,
                            "io_single_sourced": io_single_sourced,
                            "io_contract_present": io_contract_present,
                            "io_keys": sorted(contract),
                            "required_output_fields_carried": required_fields_carried,
                            "task_context_keys": sorted(task),
                            "infrastructure_surfaces_in_runtime_sections": (
                                parsed["infra_in_runtime_sections"] if parsed else None
                            ),
                            "infrastructure_excluded": infra_absent,
                            "provider_name": first["provider_name"],
                            "model_name": first["model_name"],
                            "carriage": {
                                "actor_reference": carriage.get("actor_reference"),
                                "actor_type": carriage.get("actor_type"),
                                "delegation_counter": carriage.get("delegation_counter"),
                                "delegation_identity": carriage.get("delegation_identity"),
                                "governance_schema_version": carriage.get(
                                    "governance_schema_version"
                                ),
                                "metadata_keys": carriage.get("metadata_keys"),
                                "query_carried": carriage.get("query"),
                            },
                            "delegated": first["delegated"],
                            "actor_echo": first["actor_echo"],
                            "safety_violations": first["safety_violations"],
                        }
                    )
                    determinism.append(
                        {
                            "question_no": qn,
                            "persona": persona,
                            "mode": "same-context",
                            "first_sha256": _sha256(first["prompt"]),
                            "second_sha256": _sha256(second["prompt"]),
                            "byte_identical": identical,
                            "identity_identical": identity_stable,
                            "second_delegation_counter": second["carriage"][
                                "delegation_counter"
                            ],
                        }
                    )
                _emit(
                    f"[ok] Q{qn}: "
                    f"{sum(1 for m in matrix if m['question_no'] == qn)}"
                    f"/{len(PERSONAS)} persona prompts captured (D-4)",
                    fh,
                )

            derived_pairs = sum(1 for m in matrix if m["derived_context_materialised"])
            q3_pairs = sum(
                1 for m in matrix if m["question_no"] == 3 and m["derived_context_materialised"]
            )
            q6_pairs = sum(
                1 for m in matrix if m["question_no"] == 6 and m["derived_context_materialised"]
            )
            _emit(
                f"derived-context materialised: {derived_pairs}/{len(matrix)} pairs "
                f"(Q3: {q3_pairs}, Q6: {q6_pairs}; expected 32 = 16 + 16)",
                fh,
            )

            # -------------------------------------------------------------
            # Cross-execution-context determinism
            # -------------------------------------------------------------
            _emit("", fh)
            _emit("=== CROSS-CONTEXT DETERMINISM (alternate execution ids) ===", fh)
            cross_context: list[dict[str, Any]] = []
            original = (H.EXECUTION_ID, H.REQUEST_ID, H.TRACE_ID)
            try:
                for qn in Q_NUMS:
                    for persona in PERSONAS:
                        H.EXECUTION_ID = ALT_EXECUTION_ID
                        H.REQUEST_ID = ALT_REQUEST_ID
                        H.TRACE_ID = ALT_TRACE_ID
                        try:
                            alt = H._recapture(persona, qn)
                        finally:
                            H.EXECUTION_ID, H.REQUEST_ID, H.TRACE_ID = original
                        canon_prompt = first_prompt[(qn, persona)]
                        byte_identical = alt["prompt"] == canon_prompt
                        identity_differs = (
                            alt["carriage"]["delegation_identity"]
                            != (H._capture(persona, qn)["carriage"]["delegation_identity"])
                        )
                        cross_context.append(
                            {
                                "question_no": qn,
                                "persona": persona,
                                "canonical_sha256": _sha256(canon_prompt),
                                "alternate_context_sha256": _sha256(alt["prompt"]),
                                "prompt_byte_identical": byte_identical,
                                "alternate_delegation_identity": alt["carriage"][
                                    "delegation_identity"
                                ],
                                "identity_differs_from_canonical": identity_differs,
                            }
                        )
                        if not byte_identical:
                            failures.append(f"Q{qn}/{persona}: cross-context prompt drift")
                    _emit(
                        f"[ok] Q{qn}: {len(cross_context)} cross-context comparisons so far",
                        fh,
                    )
            finally:
                H.EXECUTION_ID, H.REQUEST_ID, H.TRACE_ID = original
            cross_identical = sum(1 for c in cross_context if c["prompt_byte_identical"])
            cross_identity_differs = sum(
                1 for c in cross_context if c["identity_differs_from_canonical"]
            )
            _emit(
                f"cross-context: {cross_identical}/{len(cross_context)} prompts "
                "byte-identical under alternate execution ids",
                fh,
            )
            _emit(
                f"cross-context: {cross_identity_differs}/{len(cross_context)} delegation "
                "identities differ from canonical (context sensitivity evidence)",
                fh,
            )

            # -------------------------------------------------------------
            # Comparison: D-4 vs accepted D-2 corpus (per pair)
            # -------------------------------------------------------------
            _emit("", fh)
            _emit("=== D-4 vs D-2 COMPARISON (derived-context-only delta) ===", fh)
            comparison: list[dict[str, Any]] = []
            for qn in Q_NUMS:
                for persona in PERSONAS:
                    d2_path = D2_MATERIALISATIONS / f"prompts.{qn}" / persona / "prompt.txt"
                    d2_text = d2_path.read_text(encoding="utf-8")
                    d2_parse = _parse_prompt(d2_text)
                    d4_parse = parsed_first[(qn, persona)]
                    d4_prompt = first_prompt[(qn, persona)]

                    byte_identical = d2_text == d4_prompt
                    user_identical = d2_parse["user_section"] == d4_parse["user_section"]
                    spec_identical = _canon(d2_parse["persona"]) == _canon(d4_parse["persona"])
                    io_identical = _canon(d2_parse["io"]) == _canon(d4_parse["io"])
                    task_identical = _canon(d2_parse["task"]) == _canon(d4_parse["task"])

                    d2_realised = d2_parse["realised"] or {}
                    d4_realised = d4_parse["realised"] or {}
                    d2_has_derived = "derived_context" in d2_realised
                    d4_has_derived = "derived_context" in d4_realised

                    if byte_identical:
                        derived_only_delta = not d4_has_derived
                    else:
                        # The ONLY permitted difference: the realised section
                        # gains exactly the derived_context key; every other
                        # realised key and every other section is identical.
                        shared_identical = all(
                            _canon(d2_realised.get(key)) == _canon(d4_realised.get(key))
                            for key in set(d2_realised) & set(d4_realised)
                        )
                        derived_only_delta = bool(
                            d2_has_derived is False
                            and d4_has_derived is True
                            and set(d4_realised) - set(d2_realised) == {"derived_context"}
                            and shared_identical
                            and user_identical
                            and spec_identical
                            and io_identical
                            and task_identical
                        )
                    delta_ok = byte_identical or derived_only_delta
                    if not delta_ok:
                        failures.append(
                            f"Q{qn}/{persona}: D-4 vs D-2 delta not derived-context-only "
                            f"(byte_identical={byte_identical}, "
                            f"derived_only_delta={derived_only_delta})"
                        )

                    comparison.append(
                        {
                            "question_no": qn,
                            "persona": persona,
                            "prompts_byte_identical_vs_d2": byte_identical,
                            "d4_derived_context_materialised": d4_has_derived,
                            "derived_context_only_delta": (
                                None if byte_identical else derived_only_delta
                            ),
                            "delta_within_expectation": delta_ok,
                            "user_section_identical": user_identical,
                            "persona_section_identical": spec_identical,
                            "io_contract_identical": io_identical,
                            "task_context_identical": task_identical,
                            "d2_prompt_chars": len(d2_text),
                            "d4_prompt_chars": len(d4_prompt),
                            "prompt_char_delta": len(d4_prompt) - len(d2_text),
                        }
                    )
                _emit(
                    f"[ok] Q{qn}: "
                    f"{sum(1 for c in comparison if c['question_no'] == qn)} "
                    "D-4 vs D-2 comparisons",
                    fh,
                )
            byte_parity = sum(1 for c in comparison if c["prompts_byte_identical_vs_d2"])
            changed_pairs = [c for c in comparison if not c["prompts_byte_identical_vs_d2"]]
            changed_ok = sum(1 for c in changed_pairs if c["delta_within_expectation"])
            user_identical_count = sum(1 for c in comparison if c["user_section_identical"])
            _emit(
                f"D-4 vs D-2: {byte_parity}/{len(comparison)} prompts byte-identical; "
                f"{len(changed_pairs)} changed ({changed_ok} proven derived-context-only); "
                f"USER section identical {user_identical_count}/{len(comparison)} (RG-2)",
                fh,
            )
            changed_questions = sorted({c["question_no"] for c in changed_pairs})
            _emit(
                f"changed pairs concentrated on questions: {changed_questions} "
                "(expected [3, 6])",
                fh,
            )
            if changed_questions != [3, 6] or len(changed_pairs) != 32:
                failures.append(
                    f"unexpected corpus delta shape: questions={changed_questions}, "
                    f"changed={len(changed_pairs)} (expected Q3/Q6, 32 pairs)"
                )
            if user_identical_count != len(comparison):
                failures.append("RG-2 lineage violated: USER section drift")

            # -------------------------------------------------------------
            # Engine-level derivation matrix (in-process, no provider)
            # -------------------------------------------------------------
            _emit("", fh)
            _emit("=== ENGINE-LEVEL DERIVATION MATRIX (corpus + synthetic scenarios) ===", fh)
            derivation_matrix: list[dict[str, Any]] = []
            for scenario_name, pinned in PINNED_DERIVATION.items():
                query = (
                    QUESTIONS[int(scenario_name[1:])]
                    if scenario_name.startswith("Q")
                    else SYNTHETIC_SCENARIOS[scenario_name]
                )
                gate, (i_outcome, i_result), (r_outcome, r_result) = pinned
                bundle = derive_context(query)
                intent = bundle["surfaces"]["intent_class"]
                risk = bundle["surfaces"]["risk_score"]
                # RG-3 replay: re-derivation from the RECORDED source input
                # reproduces the bundle byte-canonically.
                replayed = derive_context(bundle["source_input"]["query"])
                replay_identical = _canon(replayed) == _canon(bundle)
                fields_ok = _fields_complete(bundle)
                bundle_sha = _sha256(_canon(bundle))
                replay_sha = _sha256(_canon(replayed))
                ok = bool(
                    has_surfaced_result(bundle) == gate
                    and intent["outcome"] == i_outcome
                    and intent["result"] == i_result
                    and risk["outcome"] == r_outcome
                    and risk["result"] == r_result
                    and replay_identical
                    and fields_ok
                )
                derivation_matrix.append(
                    {
                        "scenario": scenario_name,
                        "input_kind": (
                            "non-string"
                            if not isinstance(query, str)
                            else ("blank" if not query.strip() else "string")
                        ),
                        "gate": gate,
                        "pinned": {
                            "intent_class": {"outcome": i_outcome, "result": i_result},
                            "risk_score": {"outcome": r_outcome, "result": r_result},
                        },
                        "observed": {
                            "intent_class": {
                                "outcome": intent["outcome"],
                                "result": intent["result"],
                                "applied_rule": intent["applied_rule"],
                                "matched_terms": intent["matched_terms"],
                                "decision_path": intent["decision_path"],
                            },
                            "risk_score": {
                                "outcome": risk["outcome"],
                                "result": risk["result"],
                                "applied_rules": risk["applied_rules"],
                                "matched_terms": risk["matched_terms"],
                                "score_components": risk["score_components"],
                                "decision_path": risk["decision_path"],
                            },
                        },
                        "derivation_version": bundle["derivation_version"],
                        "bundle_sha256": bundle_sha,
                        "replay_sha256": replay_sha,
                        "replay_identical": replay_identical,
                        "fields_complete": fields_ok,
                        "ok": ok,
                    }
                )
                if not ok:
                    failures.append(f"derivation matrix scenario failed: {scenario_name}")
                _emit(
                    f"[{'ok' if ok else 'FAIL'}] {scenario_name}: "
                    f"intent={intent['outcome']}:{intent['result']!r} "
                    f"risk={risk['outcome']}:{risk['result']!r} "
                    f"replay={replay_identical}",
                    fh,
                )
            matrix_ok = sum(1 for d in derivation_matrix if d["ok"])
            _emit(
                f"derivation matrix: {matrix_ok}/{len(derivation_matrix)} scenarios pass "
                "(pinned outcomes + RG-1 replay + RG-4 fields)",
                fh,
            )

            # RG-1 determinism battery at bundle level (repeated derivation).
            det_bundle_a = _sha256(_canon(derive_context(QUESTIONS[3])))
            det_bundle_b = _sha256(_canon(derive_context(QUESTIONS[3])))
            det_bundle_c = _sha256(_canon(derive_context(QUESTIONS[3])))
            bundle_determinism_ok = det_bundle_a == det_bundle_b == det_bundle_c
            _emit(f"bundle determinism (triple derivation, Q3): {bundle_determinism_ok}", fh)
            if not bundle_determinism_ok:
                failures.append("RG-1 bundle determinism failed")

            # -------------------------------------------------------------
            # RG-2 regression suite
            # -------------------------------------------------------------
            _emit("", fh)
            _emit("=== RG-2 REGRESSION SUITE ===", fh)
            regression_cmd = [
                sys.executable,
                "-m",
                "pytest",
                *REGRESSION_SUITE,
                "-q",
            ]
            _emit("command: python3 -m pytest <24-file accepted suite + D-4 module> -q", fh)
            regression = subprocess.run(
                regression_cmd,
                cwd=REPO,
                capture_output=True,
                text=True,
                timeout=1500,
            )
            regression_tail = (regression.stdout or "").strip().splitlines()[-5:]
            for line in regression_tail:
                _emit(f"  {line}", fh)
            regression_ok = regression.returncode == 0
            passed_marker = next(
                (line for line in regression_tail if " passed" in line), ""
            )
            _emit(f"regression_ok: {regression_ok} ({passed_marker})", fh)
            if not regression_ok:
                failures.append("RG-2 regression suite failed")

            # -------------------------------------------------------------
            # Accepted-artefact immutability digests (after)
            # -------------------------------------------------------------
            _emit("", fh)
            immutability_ok = True
            for label, path in immutable_paths.items():
                after = _tree_digest(path) if path.exists() else None
                ok = after == digests_before[label]
                immutability_ok = immutability_ok and ok
                _emit(
                    f"digest(after)  {label}: {after} "
                    f"{'(unchanged)' if ok else '(MUTATED — FAILURE)'}",
                    fh,
                )
                if not ok:
                    failures.append(f"accepted artefact mutated: {label}")

            # -------------------------------------------------------------
            # Artefact writes
            # -------------------------------------------------------------
            (RESULTS / "matrix-d4.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "summary": {
                            "pairs": len(matrix),
                            "generated": sum(1 for m in matrix if m["prompt_generated"]),
                            "deterministic": sum(1 for m in matrix if m["deterministic"]),
                            "review_ready": sum(1 for m in matrix if m["review_ready"]),
                            "derived_context_materialised": derived_pairs,
                            "q3_intent_classified": q3_pairs,
                            "q6_risk_scored": q6_pairs,
                            "triggered_modes_empty": sum(
                                1 for m in matrix if m["triggered_modes_empty"]
                            ),
                            "effective_weights_pre_d4_baseline": sum(
                                1 for m in matrix if m["effective_weights_pre_d4_baseline"]
                            ),
                            "dynamic_rule_trace_materialised": sum(
                                1 for m in matrix if m["dynamic_rule_trace_materialised"]
                            ),
                            "cross_context_identical": cross_identical,
                            "cross_context_pairs": len(cross_context),
                        },
                        "pairs": matrix,
                    },
                    indent=2,
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            (RESULTS / "determinism-evidence-d4.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "methodology": (
                            "same-context double capture PLUS cross-execution-context "
                            "verification (alternate execution/request/trace ids) PLUS "
                            "engine-level bundle determinism and replay (re-derivation "
                            "from the recorded source input); derivation is a pure "
                            "function of the query string"
                        ),
                        "alternate_context": {
                            "execution_id": ALT_EXECUTION_ID,
                            "request_id": ALT_REQUEST_ID,
                            "trace_id": ALT_TRACE_ID,
                        },
                        "summary": {
                            "same_context_pairs": len(determinism),
                            "same_context_byte_identical": sum(
                                1 for d in determinism if d["byte_identical"]
                            ),
                            "cross_context_pairs": len(cross_context),
                            "cross_context_byte_identical": cross_identical,
                            "cross_context_identity_differs": cross_identity_differs,
                            "bundle_determinism_ok": bundle_determinism_ok,
                        },
                        "same_context": determinism,
                        "cross_context": cross_context,
                    },
                    indent=2,
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            (RESULTS / "comparison-d4-vs-d2.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "summary": {
                            "pairs": len(comparison),
                            "prompts_byte_identical_vs_d2": byte_parity,
                            "changed_pairs": len(changed_pairs),
                            "changed_pairs_proven_derived_context_only": changed_ok,
                            "changed_pair_questions": changed_questions,
                            "prompt_char_delta_corpus": sum(
                                c["prompt_char_delta"] for c in comparison
                            ),
                            "user_section_identical": user_identical_count,
                            "interpretation": (
                                "Under the accepted M.5.4.A corpus context, context "
                                "derivation surfaces exactly two question-level "
                                "realised states: Q3 (intent_class=strategic, tier-1 "
                                "explicit match) and Q6 (risk_score=0.3, "
                                "production_impact evidence). Those 32 pairs differ "
                                "from the accepted D-2 corpus ONLY by the "
                                "derived_context block inside REALISED EXECUTION "
                                "STATE; all other 128 pairs are byte-identical and "
                                "the USER section is identical for all 160 pairs "
                                "(RG-2 ingress lineage)."
                            ),
                            "accepted_artefact_immutability_verified": immutability_ok,
                        },
                        "pairs": comparison,
                    },
                    indent=2,
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            (RESULTS / "derivation-matrix-d4.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "methodology": (
                            "Engine-level derivation (in-process, no provider) over "
                            "the 10 accepted corpus questions plus 7 synthetic "
                            "scenarios; outcomes pinned to the classification "
                            "contract; every bundle replayed from its recorded "
                            "source input (RG-3) and field-checked (RG-4)"
                        ),
                        "derivation_version": DERIVATION_VERSION,
                        "summary": {
                            "scenarios": len(derivation_matrix),
                            "ok": matrix_ok,
                            "bundle_determinism_ok": bundle_determinism_ok,
                            "purity_clean": purity_clean,
                        },
                        "scenarios_list": sorted(PINNED_DERIVATION),
                        "entries": derivation_matrix,
                    },
                    indent=2,
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            (RESULTS / "explainability-evidence-d4.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "posture": (
                            "RG-4: every derived classification is traceable — "
                            "source input (query + digest), classification result, "
                            "applied rule(s), matched terms, decision path and "
                            "skip records are machine-readable for every outcome "
                            "class; the execution caller streams the full bundle "
                            "as a derive_context trace event, gated on surfaced "
                            "results (D-2 precedent)"
                        ),
                        "required_fields": {
                            "intent_class": list(REQUIRED_INTENT_FIELDS),
                            "risk_score": list(REQUIRED_RISK_FIELDS),
                        },
                        "summary": {
                            "scenarios_checked": len(derivation_matrix),
                            "fields_complete": sum(
                                1 for d in derivation_matrix if d["fields_complete"]
                            ),
                            "replay_identical": sum(
                                1 for d in derivation_matrix if d["replay_identical"]
                            ),
                        },
                        "scenario_records": [
                            {
                                "scenario": entry["scenario"],
                                "observed": entry["observed"],
                                "fields_complete": entry["fields_complete"],
                                "replay_identical": entry["replay_identical"],
                            }
                            for entry in derivation_matrix
                        ],
                    },
                    indent=2,
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            _emit("matrix-d4.json written (Q1-Q10)", fh)
            _emit("determinism-evidence-d4.json written", fh)
            _emit("comparison-d4-vs-d2.json written", fh)
            _emit("derivation-matrix-d4.json written", fh)
            _emit("explainability-evidence-d4.json written", fh)

            _write_comparison_md(
                started,
                comparison,
                {
                    "byte_parity": byte_parity,
                    "changed_pairs": len(changed_pairs),
                    "changed_ok": changed_ok,
                    "changed_questions": changed_questions,
                    "user_identical_count": user_identical_count,
                    "cross_identical": cross_identical,
                    "cross_pairs": len(cross_context),
                    "immutability_ok": immutability_ok,
                    "regression_ok": regression_ok,
                    "regression_marker": passed_marker,
                    "derived_pairs": derived_pairs,
                    "q3_pairs": q3_pairs,
                    "q6_pairs": q6_pairs,
                    "matrix_ok": matrix_ok,
                    "matrix_scenarios": len(derivation_matrix),
                    "grammar_clean": grammar_clean,
                    "purity_clean": purity_clean,
                },
                fh,
            )

            _emit("", fh)
            _emit("=== VERDICT ===", fh)
            total = len(PERSONAS) * len(Q_NUMS)
            generated = sum(1 for m in matrix if m["prompt_generated"])
            det = sum(1 for m in matrix if m["deterministic"])
            ready = sum(1 for m in matrix if m["review_ready"])
            triggered_empty_count = sum(1 for m in matrix if m["triggered_modes_empty"])
            weights_ok_count = sum(
                1 for m in matrix if m["effective_weights_pre_d4_baseline"]
            )
            _emit(
                f"pairs: {total}  generated: {generated}  deterministic: {det}  "
                f"review_ready: {ready}  derived-context pairs: {derived_pairs} "
                f"(expected 32)  D-2 byte parity: {byte_parity}/{len(comparison)}  "
                f"changed proven derived-only: {changed_ok}/{len(changed_pairs)}  "
                f"USER lineage: {user_identical_count}/{len(comparison)}  "
                f"triggered_modes empty: {triggered_empty_count}/{len(matrix)}  "
                f"weights pre-D-4 baseline: {weights_ok_count}/{len(matrix)}  "
                f"derivation matrix: {matrix_ok}/{len(derivation_matrix)}  "
                f"cross-context identical: {cross_identical}/{len(cross_context)}  "
                f"regression: {'OK' if regression_ok else 'FAILED'}  "
                f"failures: {len(failures)}",
                fh,
            )
            for failure in failures:
                _emit(f"  FAILURE: {failure}", fh)
            verdict = (
                "PASS"
                if total == generated == det == ready == 160
                and derived_pairs == 32
                and q3_pairs == 16
                and q6_pairs == 16
                and byte_parity == 128
                and changed_ok == len(changed_pairs) == 32
                and changed_questions == [3, 6]
                and user_identical_count == 160
                and triggered_empty_count == weights_ok_count == 160
                and matrix_ok == len(derivation_matrix) == 17
                and bundle_determinism_ok
                and cross_identical == len(cross_context) == 160
                and regression_ok
                and immutability_ok
                and grammar_clean
                and purity_clean
                and not failures
                else "FAIL"
            )
            _emit(f"M.5.4.D-4 CONTEXT DERIVATION VERDICT: {verdict}", fh)
            _emit(
                "No provider execution occurred; derivation layer built, not "
                "consumed (AC-D4-8/9). Paused for tech-lead review before any "
                "D-5 consideration.",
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


def _write_comparison_md(
    started: str,
    comparison: list[dict[str, Any]],
    agg: dict[str, Any],
    fh: Any,
) -> None:
    out = RESULTS / "comparison-d4-vs-d2.md"
    lines: list[str] = []
    lines.append("# M.5.4.D-4 vs M.5.4.D-2 — Prompt Corpus Comparison")
    lines.append("")
    lines.append(f"Generated: {started}")
    lines.append("")
    lines.append("## Verdict summary")
    lines.append("")
    lines.append(f"- Pairs compared: **{len(comparison)}** (16 personas x 10 questions)")
    lines.append(
        f"- Prompts byte-identical vs accepted D-2 corpus: "
        f"**{agg['byte_parity']}/{len(comparison)}**"
    )
    lines.append(
        f"- Changed pairs: **{agg['changed_pairs']}** "
        f"(proven derived-context-only: **{agg['changed_ok']}/{agg['changed_pairs']}**)"
    )
    lines.append(
        f"- Changed pairs concentrated on questions: **{agg['changed_questions']}** "
        "(expected [3, 6])"
    )
    lines.append(
        f"- Derived-context materialised pairs: **{agg['derived_pairs']}** "
        f"(Q3: {agg['q3_pairs']}, Q6: {agg['q6_pairs']})"
    )
    lines.append(
        f"- USER section identical (RG-2 ingress lineage): "
        f"**{agg['user_identical_count']}/{len(comparison)}**"
    )
    lines.append(
        f"- Derivation matrix scenarios passing: "
        f"**{agg['matrix_ok']}/{agg['matrix_scenarios']}**"
    )
    lines.append(
        f"- Cross-context determinism: **{agg['cross_identical']}/{agg['cross_pairs']}**"
    )
    lines.append(f"- RG-2 regression suite: **{'OK' if agg['regression_ok'] else 'FAILED'}** ({agg['regression_marker']})")
    lines.append(f"- Accepted-artefact immutability: **{'verified' if agg['immutability_ok'] else 'VIOLATED'}**")
    lines.append(f"- Grammar carries no derived-context production: **{agg['grammar_clean']}**")
    lines.append(f"- Derivation layer purity (no env/network/provider): **{agg['purity_clean']}**")
    lines.append("")
    lines.append("## What changed, and only what")
    lines.append("")
    lines.append(
        "D-4 adds an engine-owned deterministic context derivation layer "
        "(DP-D4-1 Option A). Under the delegated corpus context the layer "
        "surfaces exactly two question-level realised states:"
    )
    lines.append("")
    lines.append(
        "- **Q3** — `intent_class` classified `strategic` via the tier-1 "
        "explicit rule `solution strategy` (risk surface: `no-evidence`)."
    )
    lines.append(
        "- **Q6** — `risk_score` scored `0.3` from `production_impact` "
        "evidence (`production`; intent surface: `no-match`)."
    )
    lines.append("")
    lines.append(
        "Those 32 pairs differ from the accepted D-2 corpus ONLY by the "
        "`derived_context` block inside REALISED EXECUTION STATE. The "
        "comparison proves this structurally: the realised section gains "
        "exactly the `derived_context` key; every other realised key and "
        "every other section (PERSONA SPECIFICATION, IO CONTRACT, TASK "
        "CONTEXT, USER) is byte-canonically identical. All other 128 pairs "
        "are byte-identical. The prompt echo binds the derivation to the "
        "input by SHA-256 digest only — the canonical query itself is never "
        "re-carried in the prompt body (DR-S6-5: the USER section alone "
        "carries the query verbatim)."
    )
    lines.append("")
    lines.append("## What did NOT change")
    lines.append("")
    lines.append(
        "Derived surfaces have no cognitive consumer (R-D3-1/R-D3-3): "
        "effective weights equal the pre-D-4 baseline (base + deterministic "
        "biases, no dynamic-rule firing) and `triggered_modes` remain "
        "engine-evaluated and empty for every corpus pair. No trigger "
        "activation, no action execution, no behaviour-mode change, no "
        "grammar change."
    )
    lines.append("")
    lines.append("## Where derivation IS demonstrated")
    lines.append("")
    lines.append(
        "Engine-level, in-process, no provider: see `derivation-matrix-d4.json` "
        "— the 10 accepted corpus questions plus 7 synthetic scenarios "
        "(ambiguity fail-closed, tier-2 implicit classification, tier "
        "priority, score clamping, word-boundary matching, blank input, "
        "invalid input), each pinned to the classification contract and "
        "replayed from its recorded source input."
    )
    lines.append("")
    lines.append("## Per-pair results")
    lines.append("")
    lines.append("| Q | Persona | Byte-identical | Derived-only delta | Char delta |")
    lines.append("| --- | --- | --- | --- | --- |")
    for c in comparison:
        lines.append(
            f"| {c['question_no']} | {c['persona']} | "
            f"{'yes' if c['prompts_byte_identical_vs_d2'] else 'NO'} | "
            f"{'n/a' if c['derived_context_only_delta'] is None else ('yes' if c['derived_context_only_delta'] else 'NO')} | "
            f"{c['prompt_char_delta']} |"
        )
    lines.append("")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    _emit("comparison-d4-vs-d2.md written", fh)


if __name__ == "__main__":
    raise SystemExit(main())