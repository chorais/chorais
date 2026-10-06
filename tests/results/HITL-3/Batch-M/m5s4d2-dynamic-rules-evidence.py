"""M.5.4.D-2 — Dynamic Rules Ownership Resolution (evidence script).

Companion to ``tests/test_hitl_3_batch_m_m5s4d2_dynamic_rules.py``. Produces
the tranche evidence artefacts:

- tests/results/HITL-3/Batch-M/materialisations-d2/prompts.<q>/<persona>/prompt.txt
    The FINAL provider-ready prompt under D-2 rule-aware composition. The
    accepted corpora (``materialisations/``, ``materialisations-a2/``,
    ``materialisations-M-5-4-B/``, ``materialisations-d1/``) are NEVER
    overwritten — their digests are recorded before and after the run to
    prove immutability.
- matrix-d2.json                        per-pair materialisation matrix
- determinism-evidence-d2.json          same-context + cross-context evidence
- comparison-d2-vs-d1.json/.md          D-2 vs accepted D-1 corpus byte parity
- dynamic-rule-firing-matrix-d2.json    engine-level rule evaluation matrix:
                                        5 fixed scenarios x 16 personas, fired
                                        rules, arithmetic cross-checks (RG-1/
                                        RG-3/RG-4, AC-D2-1/AC-D2-2)
- fail-closed-evidence-d2.json          fail-closed posture demonstrations
- m5s4d2-dynamic-rules-evidence.txt     script source + console transcript
                                        (incl. the RG-2 regression suite run)

MANDATE GUARDS:
- No provider execution, no network, no OLLAMA usage. The ONLY backend is the
  in-process capture backend; OLLAMA_ENDPOINT / OLLAMA_MODEL are never read
  (AC-D2-7, RG-6).
- Engine-level rule evaluation evidence is computed in-process on resolved
  PersonaModels — no provider, no delegation, no network.
- This script writes evidence artefacts only and never mutates accepted
  corpora, matrices, or production code.
- No trigger activation, no tier implementation, no grammar changes (RG-5:
  the grammar carries no dynamic-rule production; digest recorded).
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
from types import SimpleNamespace
from typing import Any

REPO = Path(__file__).resolve().parents[4]  # .../dev/chorais
RESULTS = Path(__file__).resolve().parent
MATERIALISATIONS_D2 = RESULTS / "materialisations-d2"
D1_MATERIALISATIONS = RESULTS / "materialisations-d1"
A2_MATERIALISATIONS = RESULTS / "materialisations-a2"
BASELINE_MATERIALISATIONS = RESULTS / "materialisations"
B_MATERIALISATIONS = RESULTS / "materialisations-M-5-4-B"
EVIDENCE = RESULTS / "m5s4d2-dynamic-rules-evidence.txt"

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
# Corpus: 16 personas x 10 questions (identical inventory to accepted M.5.4.A/A-2/D-1)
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
ALT_EXECUTION_ID = "exec-m5s4d2-alt"
ALT_REQUEST_ID = "req-m5s4d2-alt"
ALT_TRACE_ID = "trace-m5s4d2-alt"

# Rule firing scenarios (engine-level, in-process; no provider).
SCENARIO_S1 = ("Explain delegated cognition.", "low", None)  # delegated-style
SCENARIOS: dict[str, tuple[str, str, str | None]] = {
    "S1-delegated-style": SCENARIO_S1,
    "S2-strict-high-analyst": ("strict", "high", "analyst"),
    "S3-creative-low": ("creative", "low", None),
    "S4-exploratory-medium-researcher": ("exploratory", "medium", "researcher"),
    "S5-strategic-high-strategist": ("strategic", "high", "strategist"),
}

EMPTY_RULE_PERSONAS = frozenset(
    {"adversarial_critic", "chaos_monkey", "devils_advocate", "red_team_operator"}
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
    """Split a rendered prompt into its structural surfaces (A-2/D-1/D-2 format)."""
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
# Engine-level rule evaluation helpers (in-process; no provider)
# ---------------------------------------------------------------------------

from cognition.engine.contracts import ExecutionContext, GovernanceContext, PersonaModel  # noqa: E402
from cognition.engine.runtime import CognitionEngineRuntime  # noqa: E402
from cognition.registry.resolve import resolve_reference  # noqa: E402
from cognition.weights.dynamic_rules import apply_rule_modifications, evaluate_dynamic_rules  # noqa: E402


def _engine_context(user_intent: str, risk_level: str, cluster_type: str | None) -> ExecutionContext:
    return ExecutionContext(
        execution_id="exec-m5s4d2-evidence",
        request_id="req-m5s4d2-evidence",
        input_payload={"query": user_intent},
        user_intent=user_intent,
        risk_level=risk_level,
        cluster_type=cluster_type,
        governance=GovernanceContext(profile_id="baseline", policy_version="1.0", rights={}),
        determinism_seed="seed-m5s4d2-evidence",
        routing_metadata={},
    )


def _expected_base_bias(
    base: dict[str, float],
    user_intent: str,
    risk_level: str,
    cluster_type: str | None,
) -> dict[str, float]:
    """Pre-D-2 composition semantics: declared base + deterministic biases."""
    expected = {str(k): float(v) for k, v in sorted((base or {}).items())}
    if user_intent:
        expected["intent_bias"] = expected.get("intent_bias", 0.0) + 0.1
    if cluster_type:
        expected["cluster_bias"] = expected.get("cluster_bias", 0.0) + 0.1
    if risk_level:
        expected["risk_bias"] = expected.get("risk_bias", 0.0) + 0.1
    return expected


def _approx(a: float, b: float) -> bool:
    return abs(float(a) - float(b)) < 1e-9


def _synthetic_model(
    rules: Any = None,
    base: dict[str, float] | None = None,
    persona_id: str = "synthetic",
    cognition_weights: dict[str, Any] | None = None,
) -> PersonaModel:
    if cognition_weights is not None:
        weights_block = cognition_weights
        flat_base = base if base is not None else cognition_weights.get("base")
    else:
        weights_block = {}
        flat_base = base
        if base is not None:
            weights_block["base"] = base
        if rules is not None:
            weights_block["dynamic_rules"] = rules
    cognition: dict[str, Any] = {}
    if weights_block:
        cognition["weights"] = weights_block
    return PersonaModel(
        persona_id=persona_id,
        version="1.0.0",
        cognition=cognition,
        config={},
        weights=dict(flat_base) if flat_base else None,
    )


def main() -> int:
    import chorais.execution.x9_enforcement_runtime as _x9

    x9_dir = tempfile.mkdtemp(prefix="m5s4d2-x9-")
    original_x9_path = _x9._X9_SESSION_LOG_PATH
    _x9._X9_SESSION_LOG_PATH = Path(x9_dir) / "x9-m5s4d2.md"

    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    verdict = "FAIL"
    try:
        with open(__file__, "r", encoding="utf-8") as src, open(
            EVIDENCE, "w", encoding="utf-8"
        ) as fh:
            fh.write("=== M.5.4.D-2 dynamic rules evidence — console transcript ===\n")
            fh.write(f"started: {started}\n\n")
            _emit("M.5.4.D-2 DYNAMIC RULES OWNERSHIP RESOLUTION — evidence capture", fh)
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
                "Engine-level rule evaluation evidence is computed in-process "
                "(RG-6: no provider dependency; RG-7: no tier coupling).",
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
                "matrix.json": RESULTS / "matrix.json",
                "matrix-a2.json": RESULTS / "matrix-a2.json",
                "matrix-d1.json": RESULTS / "matrix-d1.json",
                "comparison-d1-vs-a2.json": RESULTS / "comparison-d1-vs-a2.json",
                "determinism-evidence-d1.json": RESULTS / "determinism-evidence-d1.json",
            }
            digests_before: dict[str, str | None] = {}
            for label, path in immutable_paths.items():
                digests_before[label] = _tree_digest(path) if path.exists() else None
                _emit(f"digest(before) {label}: {digests_before[label]}", fh)
            _emit("", fh)

            # RG-5: grammar carries no dynamic-rule production (no grammar change).
            grammar_text = (REPO / "chord" / "grammar" / "Chord.g4").read_text(encoding="utf-8")
            grammar_digest = _sha256(grammar_text)
            grammar_clean = "dynamic_rules" not in grammar_text
            _emit(f"grammar digest: {grammar_digest}", fh)
            _emit(f"grammar carries no dynamic_rules production: {grammar_clean}", fh)
            _emit("", fh)

            if MATERIALISATIONS_D2.exists():
                shutil.rmtree(MATERIALISATIONS_D2)
            MATERIALISATIONS_D2.mkdir(parents=True)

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

                    pair_dir = MATERIALISATIONS_D2 / f"prompts.{qn}" / persona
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

                    # D-2 gating: no declared rule fires under the delegated
                    # corpus context, so the realised state must NOT carry a
                    # dynamic_rule_trace surface for any corpus pair.
                    realised = (parsed or {}).get("realised") or {}
                    rule_trace_absent = "dynamic_rule_trace" not in realised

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
                            )
                            if not ok
                        ]
                        failures.append(
                            f"Q{qn}/{persona}: review_ready=False "
                            f"({', '.join(reasons)}){(' ' + parse_error) if parse_error else ''}"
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
                            "effective_weights_present": "effective_weights" in realised,
                            # D-2 fields.
                            "dynamic_rule_trace_materialised": not rule_trace_absent,
                            "effective_weights_keys": sorted(
                                (realised.get("effective_weights") or {})
                            ),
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
                    f"/{len(PERSONAS)} persona prompts captured (D-2)",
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
            # Comparison: D-2 vs accepted D-1 corpus (per pair)
            # -------------------------------------------------------------
            _emit("", fh)
            _emit("=== D-2 vs D-1 COMPARISON (rule-aware composition, no corpus drift) ===", fh)
            comparison: list[dict[str, Any]] = []
            for qn in Q_NUMS:
                for persona in PERSONAS:
                    d1_path = D1_MATERIALISATIONS / f"prompts.{qn}" / persona / "prompt.txt"
                    d1_text = d1_path.read_text(encoding="utf-8")
                    d1_parse = _parse_prompt(d1_text)
                    d2_parse = parsed_first[(qn, persona)]
                    d2_prompt = first_prompt[(qn, persona)]

                    byte_identical = d1_text == d2_prompt
                    cognition_equal = _canon(d1_parse["persona"]["cognition"]) == _canon(
                        d2_parse["persona"]["cognition"]
                    )
                    d1_realised = d1_parse["realised"] or {}
                    d2_realised = d2_parse["realised"] or {}
                    weights_equal = _canon(d1_realised.get("effective_weights")) == _canon(
                        d2_realised.get("effective_weights")
                    )
                    d1_trace_absent = "dynamic_rule_trace" not in d1_realised
                    d2_trace_absent = "dynamic_rule_trace" not in d2_realised

                    rule_isolated = bool(
                        byte_identical and cognition_equal and weights_equal and d2_trace_absent
                    )
                    if not rule_isolated:
                        failures.append(
                            f"Q{qn}/{persona}: D-2 vs D-1 rule isolation failed "
                            f"(byte_identical={byte_identical}, "
                            f"cognition_equal={cognition_equal}, "
                            f"weights_equal={weights_equal}, "
                            f"d2_trace_absent={d2_trace_absent})"
                        )

                    comparison.append(
                        {
                            "question_no": qn,
                            "persona": persona,
                            "prompts_byte_identical_vs_d1": byte_identical,
                            "cognition_byte_identical": cognition_equal,
                            "effective_weights_identical": weights_equal,
                            "d1_rule_trace_absent": d1_trace_absent,
                            "d2_rule_trace_absent": d2_trace_absent,
                            "rule_isolated": rule_isolated,
                            "d1_prompt_chars": len(d1_text),
                            "d2_prompt_chars": len(d2_prompt),
                            "prompt_char_delta": len(d2_prompt) - len(d1_text),
                            "user_section_identical": (
                                d1_parse["user_section"] == d2_parse["user_section"]
                            ),
                        }
                    )
                _emit(
                    f"[ok] Q{qn}: "
                    f"{sum(1 for c in comparison if c['question_no'] == qn)} "
                    "D-2 vs D-1 comparisons",
                    fh,
                )
            byte_parity = sum(1 for c in comparison if c["prompts_byte_identical_vs_d1"])
            rule_isolated_count = sum(1 for c in comparison if c["rule_isolated"])
            _emit(
                f"D-2 vs D-1: {byte_parity}/{len(comparison)} prompts byte-identical; "
                f"{rule_isolated_count}/{len(comparison)} rule-isolated",
                fh,
            )
            _emit(
                "Expected: under the delegated corpus context (user_intent = "
                "verbatim query text, risk_level = 'low', cluster_type = None) "
                "no declared rule branch matches, so no rule fires and the "
                "materialised prompts remain byte-identical to D-1 "
                "(RG-3 corpus-level rule isolation).",
                fh,
            )

            # -------------------------------------------------------------
            # Engine-level rule evaluation matrix (in-process, no provider)
            # -------------------------------------------------------------
            _emit("", fh)
            _emit("=== ENGINE-LEVEL RULE EVALUATION MATRIX (5 scenarios x 16 personas) ===", fh)
            runtime = CognitionEngineRuntime()
            resolved = {
                persona: resolve_reference(
                    kind="persona", reference=f"{persona}@1.0.0", repo_root=REPO, runtime_hub=None
                )
                for persona in PERSONAS
            }
            firing_matrix: list[dict[str, Any]] = []
            for scenario_name, (ui, rl, ct) in SCENARIOS.items():
                context = _engine_context(ui, rl, ct)
                for persona in PERSONAS:
                    model = resolved[persona]
                    base = dict(model.weights or {})
                    expected = _expected_base_bias(base, ui, rl, ct)
                    effective, trace = runtime.weights.compose_persona_weights_with_trace(
                        model, context
                    )
                    # Arithmetic cross-check: every effective key must equal
                    # the pre-rule expectation plus the trace-recorded deltas.
                    delta_by_key: dict[str, float] = {}
                    for entry in trace["executed"]:
                        for key, delta in entry["modifications"].items():
                            delta_by_key[key] = delta_by_key.get(key, 0.0) + float(delta)
                    arithmetic_ok = True
                    for key, value in effective.items():
                        want = expected.get(key, 0.0) + delta_by_key.get(key, 0.0)
                        if not _approx(value, want):
                            arithmetic_ok = False
                    for key in delta_by_key:
                        if key not in effective:
                            arithmetic_ok = False

                    entry = {
                        "scenario": scenario_name,
                        "context": {"user_intent": ui, "risk_level": rl, "cluster_type": ct},
                        "persona": persona,
                        "declares_rules": "dynamic_rules" in (model.cognition.get("weights") or {}),
                        "empty_rule_groups": persona in EMPTY_RULE_PERSONAS,
                        "executed": trace["executed"],
                        "skipped": trace["skipped"],
                        "effective_weights": effective,
                        "expected_pre_rule_weights": expected,
                        "arithmetic_consistent": arithmetic_ok,
                    }
                    firing_matrix.append(entry)

                    if scenario_name == "S1-delegated-style":
                        # RG-3 isolation: no rule fires; weights == pre-D-2 baseline.
                        if trace["executed"] or not arithmetic_ok or effective != expected:
                            failures.append(
                                f"S1/{persona}: rule isolation failed "
                                f"(executed={trace['executed']}, "
                                f"arithmetic_ok={arithmetic_ok}, "
                                f"weights_equal_expected={effective == expected})"
                            )
                    elif persona in EMPTY_RULE_PERSONAS:
                        if trace["executed"]:
                            failures.append(
                                f"{scenario_name}/{persona}: empty-rule persona fired"
                            )
                    if not arithmetic_ok:
                        failures.append(f"{scenario_name}/{persona}: arithmetic inconsistency")

                fired_count = sum(
                    1 for e in firing_matrix if e["scenario"] == scenario_name and e["executed"]
                )
                _emit(f"[ok] {scenario_name}: {fired_count}/{len(PERSONAS)} personas fired rules")

            firing_personas = sorted(
                {
                    e["persona"]
                    for e in firing_matrix
                    if e["scenario"] != "S1-delegated-style" and e["executed"]
                }
            )
            non_empty = [p for p in PERSONAS if p not in EMPTY_RULE_PERSONAS]
            _emit(
                f"personas firing under categorical scenarios: "
                f"{len(firing_personas)}/{len(non_empty)} non-empty-rule personas "
                f"({', '.join(firing_personas)})",
                fh,
            )
            if sorted(firing_personas) != sorted(non_empty):
                failures.append(
                    "firing matrix incomplete: every non-empty-rule persona "
                    "must fire under at least one categorical scenario"
                )
            s1_isolated = sum(
                1
                for e in firing_matrix
                if e["scenario"] == "S1-delegated-style"
                and not e["executed"]
                and e["effective_weights"] == e["expected_pre_rule_weights"]
            )
            _emit(f"S1 delegated-style isolation: {s1_isolated}/{len(PERSONAS)} personas isolated")

            # -------------------------------------------------------------
            # Fail-closed demonstrations (synthetic models, in-process)
            # -------------------------------------------------------------
            _emit("", fh)
            _emit("=== FAIL-CLOSED DEMONSTRATIONS ===", fh)
            fail_closed: list[dict[str, Any]] = []
            base = {"a": 1.0}
            engine = runtime.weights
            ctx = _engine_context("strict", "high", "analyst")
            expected_plain = _expected_base_bias(base, "strict", "high", "analyst")

            def _record(
                case: str,
                model: PersonaModel,
                note: str,
                *,
                context: ExecutionContext | None = None,
                expected_weights: dict[str, float] | None = None,
                expect_execution: bool = False,
            ) -> dict[str, Any]:
                use_ctx = context if context is not None else ctx
                expected = expected_weights if expected_weights is not None else expected_plain
                effective, trace = engine.compose_persona_weights_with_trace(model, use_ctx)
                weights_ok = effective == expected
                execution_ok = (bool(trace["executed"]) if expect_execution else not trace["executed"])
                ok = weights_ok and execution_ok
                record = {
                    "case": case,
                    "note": note,
                    "executed": trace["executed"],
                    "skipped": trace["skipped"],
                    "effective_weights": effective,
                    "weights_match_expectation": weights_ok,
                    "ok": ok,
                }
                fail_closed.append(record)
                if not ok:
                    failures.append(f"fail-closed case failed: {case}")
                _emit(
                    f"[{'ok' if ok else 'FAIL'}] {case}: skipped={trace['skipped']} "
                    f"weights_match={weights_ok}",
                    fh,
                )
                return record

            _record(
                "dynamic-rules-not-mapping",
                _synthetic_model(cognition_weights={"base": base, "dynamic_rules": ["x"]}),
                "rules present but not a mapping -> nothing executes",
            )
            _record(
                "context-key-not-engine-known",
                _synthetic_model(
                    rules={"intent_category": {"strict": {"a": 0.2}}}, base=base
                ),
                "rule depends on context the engine does not possess",
            )
            _record(
                "malformed-rule-group",
                _synthetic_model(
                    cognition_weights={"base": base, "dynamic_rules": {"user_intent": ["strict"]}}
                ),
                "declared group not a mapping",
            )
            _record(
                "malformed-rule-branch",
                _synthetic_model(
                    cognition_weights={"base": base, "dynamic_rules": {"user_intent": {"strict": 0.2}}}
                ),
                "matched branch not a mapping",
            )
            _record(
                "non-numeric-delta",
                _synthetic_model(
                    rules={"user_intent": {"strict": {"a": "high", "b": 0.2, "c": True}}},
                    base=base,
                ),
                "non-numeric/bool deltas skipped per-unit; valid sibling 'b' applies",
                expected_weights={**expected_plain, "b": 0.2},
                expect_execution=True,
            )
            sibling = next(f for f in fail_closed if f["case"] == "non-numeric-delta")
            if sibling["effective_weights"].get("b") != 0.2:
                failures.append("fail-closed: valid sibling unit did not apply")
            _record(
                "context-value-absent-cluster-none",
                _synthetic_model(rules={"cluster_type": {"analyst": {"a": 0.3}}}, base=base),
                "cluster_type=None -> declared cluster group cannot match",
                context=_engine_context("strict", "high", None),
                expected_weights=_expected_base_bias(base, "strict", "high", None),
            )
            _emit("", fh)

            mods, nonstring_trace = evaluate_dynamic_rules(
                {"user_intent": {"strict": {"a": 0.2}}}, SimpleNamespace(user_intent=123)
            )
            nonstring_ok = (
                mods == {}
                and nonstring_trace["skipped"]
                == [{"context_key": "user_intent", "reason": "context-value-not-string"}]
            )
            fail_closed.append(
                {
                    "case": "context-value-not-string",
                    "note": "non-string context value fails closed (duck-typed input)",
                    "executed": nonstring_trace["executed"],
                    "skipped": nonstring_trace["skipped"],
                    "ok": nonstring_ok,
                }
            )
            if not nonstring_ok:
                failures.append("fail-closed case failed: context-value-not-string")
            _emit(f"[{'ok' if nonstring_ok else 'FAIL'}] context-value-not-string", fh)

            # execution failure preserves composed weights
            trace_app: dict[str, Any] = {"declared": True, "executed": [], "skipped": []}
            composed = {"a": 1.0, "b": 0.5}
            app_result = apply_rule_modifications(composed, {"c": object()}, trace_app)
            app_ok = app_result == composed and any(
                s["reason"] == "rule-application-error" for s in trace_app["skipped"]
            )
            fail_closed.append(
                {
                    "case": "rule-application-error",
                    "note": "unexpected application failure preserves composed weights",
                    "executed": [],
                    "skipped": trace_app["skipped"],
                    "weights_match_expectation": app_result == composed,
                    "ok": app_ok,
                }
            )
            if not app_ok:
                failures.append("fail-closed case failed: rule-application-error")
            _emit(f"[{'ok' if app_ok else 'FAIL'}] rule-application-error", fh)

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
            _emit("command: python3 -m pytest <23-file accepted suite> -q", fh)
            regression = subprocess.run(
                regression_cmd,
                cwd=REPO,
                capture_output=True,
                text=True,
                timeout=1200,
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
            rule_trace_materialised = sum(
                1 for m in matrix if m["dynamic_rule_trace_materialised"]
            )
            (RESULTS / "matrix-d2.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "summary": {
                            "pairs": len(matrix),
                            "generated": sum(1 for m in matrix if m["prompt_generated"]),
                            "deterministic": sum(1 for m in matrix if m["deterministic"]),
                            "review_ready": sum(1 for m in matrix if m["review_ready"]),
                            "dynamic_rule_trace_materialised": rule_trace_materialised,
                            "effective_weights_present": sum(
                                1 for m in matrix if m["effective_weights_present"]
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
            (RESULTS / "determinism-evidence-d2.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "methodology": (
                            "same-context double capture PLUS cross-execution-context "
                            "verification (alternate execution/request/trace ids); "
                            "prompt generation is identity-independent; engine-level "
                            "rule evaluation additionally verified deterministic by "
                            "repeated composition in the D-2 test module"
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
                        },
                        "same_context": determinism,
                        "cross_context": cross_context,
                    },
                    indent=2,
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            (RESULTS / "comparison-d2-vs-d1.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "summary": {
                            "pairs": len(comparison),
                            "prompts_byte_identical_vs_d1": byte_parity,
                            "rule_isolated": rule_isolated_count,
                            "prompt_char_delta_corpus": sum(
                                c["prompt_char_delta"] for c in comparison
                            ),
                            "interpretation": (
                                "Under the delegated corpus context no declared "
                                "dynamic rule fires (user_intent carries the "
                                "verbatim query text; risk_level defaults to "
                                "'low'; cluster_type is None), so effective "
                                "weights and prompts remain byte-identical to "
                                "the accepted D-1 baseline. Rule execution is "
                                "demonstrated by the engine-level firing "
                                "matrix over categorical contexts."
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
            (RESULTS / "dynamic-rule-firing-matrix-d2.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "methodology": (
                            "Engine-level composition (in-process, no provider) "
                            "over five fixed scenarios; fired-rule traces and "
                            "effective weights cross-checked arithmetically "
                            "against the pre-rule baseline plus trace deltas"
                        ),
                        "scenarios": {
                            name: {"user_intent": ui, "risk_level": rl, "cluster_type": ct}
                            for name, (ui, rl, ct) in SCENARIOS.items()
                        },
                        "summary": {
                            "entries": len(firing_matrix),
                            "s1_isolated_personas": s1_isolated,
                            "personas_firing_under_categorical_scenarios": firing_personas,
                            "arithmetic_inconsistencies": sum(
                                1 for e in firing_matrix if not e["arithmetic_consistent"]
                            ),
                        },
                        "entries": firing_matrix,
                    },
                    indent=2,
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            (RESULTS / "fail-closed-evidence-d2.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "posture": (
                            "FAIL CLOSED: malformed rules do not execute; unknown "
                            "context keys do not execute; invalid inputs do not "
                            "execute; execution failure preserves existing "
                            "composed weights. Every non-execution is recorded "
                            "with a machine-readable reason (RG-4)."
                        ),
                        "summary": {
                            "cases": len(fail_closed),
                            "ok": sum(1 for f in fail_closed if f["ok"]),
                        },
                        "cases": fail_closed,
                    },
                    indent=2,
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            _emit("matrix-d2.json written (Q1-Q10)", fh)
            _emit("determinism-evidence-d2.json written", fh)
            _emit("comparison-d2-vs-d1.json written", fh)
            _emit("dynamic-rule-firing-matrix-d2.json written", fh)
            _emit("fail-closed-evidence-d2.json written", fh)

            _write_comparison_md(
                started,
                comparison,
                {
                    "byte_parity": byte_parity,
                    "rule_isolated_count": rule_isolated_count,
                    "s1_isolated": s1_isolated,
                    "firing_personas": firing_personas,
                    "cross_identical": cross_identical,
                    "cross_pairs": len(cross_context),
                    "immutability_ok": immutability_ok,
                    "regression_ok": regression_ok,
                    "regression_marker": passed_marker,
                    "rule_trace_materialised": rule_trace_materialised,
                },
                fh,
            )

            _emit("", fh)
            _emit("=== VERDICT ===", fh)
            total = len(PERSONAS) * len(Q_NUMS)
            generated = sum(1 for m in matrix if m["prompt_generated"])
            det = sum(1 for m in matrix if m["deterministic"])
            ready = sum(1 for m in matrix if m["review_ready"])
            _emit(
                f"pairs: {total}  generated: {generated}  deterministic: {det}  "
                f"review_ready: {ready}  rule-trace materialised: "
                f"{rule_trace_materialised} (expected 0)  "
                f"D-1 byte parity: {byte_parity}/{len(comparison)}  "
                f"rule-isolated: {rule_isolated_count}/{len(comparison)}  "
                f"S1 isolated: {s1_isolated}/{len(PERSONAS)}  "
                f"firing personas: {len(firing_personas)}/{len(non_empty)}  "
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
                and rule_trace_materialised == 0
                and byte_parity == rule_isolated_count == len(comparison) == 160
                and s1_isolated == len(PERSONAS)
                and len(firing_personas) == len(non_empty)
                and cross_identical == len(cross_context)
                and regression_ok
                and immutability_ok
                and grammar_clean
                and not failures
                else "FAIL"
            )
            _emit(f"M.5.4.D-2 DYNAMIC RULES VERDICT: {verdict}", fh)
            _emit(
                "No provider execution occurred (AC-D2-7, RG-6); engine-level "
                "rule evaluation only. Paused for tech-lead review before any "
                "D-3 consideration.",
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
    out = RESULTS / "comparison-d2-vs-d1.md"
    lines: list[str] = []
    lines.append("# M.5.4.D-2 vs M.5.4.D-1 — Prompt Corpus Comparison")
    lines.append("")
    lines.append(f"Generated: {started}")
    lines.append("")
    lines.append("## Verdict summary")
    lines.append("")
    lines.append(f"- Pairs compared: **{len(comparison)}** (16 personas x 10 questions)")
    lines.append(
        f"- Prompts byte-identical vs accepted D-1 corpus: "
        f"**{agg['byte_parity']}/{len(comparison)}**"
    )
    lines.append(f"- Rule-isolated pairs (weights + spec + no trace surface): **{agg['rule_isolated_count']}/{len(comparison)}**")
    lines.append(
        f"- S1 delegated-style engine isolation: **{agg['s1_isolated']}/16 personas**"
    )
    lines.append(
        f"- Personas firing under categorical scenarios: "
        f"**{len(agg['firing_personas'])}/12** non-empty-rule personas"
    )
    lines.append(
        f"- Corpus prompt char delta vs D-1: **{sum(c['prompt_char_delta'] for c in comparison)}**"
    )
    lines.append(f"- Corpus pairs with materialised rule trace: **{agg['rule_trace_materialised']}** (expected 0)")
    lines.append(f"- Cross-context determinism: **{agg['cross_identical']}/{agg['cross_pairs']}**")
    lines.append(f"- RG-2 regression suite: **{'OK' if agg['regression_ok'] else 'FAILED'}** ({agg['regression_marker']})")
    lines.append(f"- Accepted-artefact immutability: **{'verified' if agg['immutability_ok'] else 'VIOLATED'}**")
    lines.append("")
    lines.append("## Why the D-2 corpus is byte-identical to D-1")
    lines.append("")
    lines.append(
        "D-2 makes declared `cognition.weights.dynamic_rules` engine-executed "
        "(G-1 Option A, Engine-Composed). Under the delegated execution "
        "context translation (`_delegation_execution_context`), `user_intent` "
        "carries the verbatim query text, `risk_level` defaults to `\"low\"` "
        "(no governance risk carriage in the harness contract) and "
        "`cluster_type` is `None`. Declared branches are categorical "
        "(`strict`/`creative`/`exploratory`/`strategic`/`high`/cluster names), "
        "so no declared rule matches and none fires. Rule evaluation is "
        "performed and recorded (skips recorded engine-side), and the "
        "materialisation of the rule trace is gated on fired rules — so the "
        "realised prompt surfaces (including `effective_weights`) remain "
        "byte-identical to the accepted D-1 baseline (RG-3, corpus level)."
    )
    lines.append("")
    lines.append(
        "Whether the delegated context *should* derive categorical intent or "
        "risk values is a trigger-activation question (D-3 / priority P2) and "
        "is explicitly out of D-2 scope."
    )
    lines.append("")
    lines.append("## Where rule execution IS demonstrated")
    lines.append("")
    lines.append(
        "Engine-level, in-process, no provider: see "
        "`dynamic-rule-firing-matrix-d2.json` — five fixed scenarios x 16 "
        "personas with fired-rule traces and arithmetic cross-checks "
        "(effective weights == pre-rule baseline + trace-recorded deltas). "
        "Personas firing under at least one categorical scenario: "
        + ", ".join(agg["firing_personas"])
        + "."
    )
    lines.append("")
    lines.append("## Per-pair results")
    lines.append("")
    lines.append("| Q | Persona | Byte-identical | Rule-isolated | Char delta |")
    lines.append("| --- | --- | --- | --- | --- |")
    for c in comparison:
        lines.append(
            f"| {c['question_no']} | {c['persona']} | "
            f"{'yes' if c['prompts_byte_identical_vs_d1'] else 'NO'} | "
            f"{'yes' if c['rule_isolated'] else 'NO'} | {c['prompt_char_delta']} |"
        )
    lines.append("")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    _emit(f"comparison-d2-vs-d1.md written", fh)


if __name__ == "__main__":
    raise SystemExit(main())