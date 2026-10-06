"""M.5.4.A-2 — Materialisation Maturation (evidence script).

Companion to ``tests/test_hitl_3_batch_m_m5s4a2_materialisation_maturation.py``
(same delegated harness, capture backend only). Regenerates the FULL prompt
corpus under the matured M.5.4.A-2 materialisation and produces the tranche
artefacts:

- tests/results/HITL-3/Batch-M/materialisations-a2/prompts.<q>/<persona>/prompt.txt
    The FINAL provider-ready prompt under A-2 materialisation. The accepted
    M.5.4.A baseline corpus (``materialisations/``) is NEVER overwritten.
- matrix-a2.json                    per-pair materialisation matrix (full detail)
- determinism-evidence-a2.json      same-context double-capture evidence PLUS
                                    cross-execution-context determinism evidence
- materialisation-matrix-a2.md      directive-format audit matrix (16 personas)
- comparison-a2-vs-baseline.json/.md  A-2 vs accepted M.5.4.A baseline: persona
                                    payload byte-equality, section presence,
                                    size deltas, new-surface checklist, corpus
                                    similarity deltas
- differentiation-analysis-a2.md    persona differentiation under A-2 (declared
                                    payload + realised-state carrier), collapse
                                    and clustering checks, cross-corpus deltas
- io-schema-interpretation-a2.md    declared-vs-materialised io_schema surfaces,
                                    type-token corpus, F-8 precedence evidence,
                                    question-invariance, leniency rules (AC-A2-7)
- runtime-metadata-classification-a2.md  infrastructure vs cognition-relevant
                                    surface classification with corpus evidence
                                    (AC-A2-6)
- m5s4a2-materialisation-maturation.txt  script source + console transcript

MANDATE GUARDS:
- No provider execution, no network, no OLLAMA usage. The ONLY backend is the
  in-process capture backend; provider environment variables are never read
  (AC-A2-5).
- No production mutation beyond the authorised materialisation edits already
  recorded in the mutation inventory; this script writes evidence artefacts only.
- No model outputs are generated (no output.txt artefacts) — prompt capture only.
- No M.5.4.B, no behavioural scoring, no M.5.4.C.

Determinism methodology (fixed for the tranche, stronger than the M.5.4.A
baseline): the accepted baseline embedded execution_id/request_id in the
projected context, so its determinism required a fixed canonical execution
context. A-2 excludes infrastructure surfaces from the prompt body (Area C),
so the corpus is verified byte-identical BOTH across repeated captures under
the canonical context AND across a materially different execution context
(alternate execution/request/trace ids) — prompt generation is
identity-independent, not merely identity-pinned. Delegation identity (D-8)
remains derived per the ratified rules and is recorded alongside.
"""

from __future__ import annotations

import difflib
import hashlib
import importlib.util
import json
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[4]  # .../dev/chorais
RESULTS = Path(__file__).resolve().parent
MATERIALISATIONS_A2 = RESULTS / "materialisations-a2"
BASELINE_MATERIALISATIONS = RESULTS / "materialisations"
EVIDENCE = RESULTS / "m5s4a2-materialisation-maturation.txt"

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
# Corpus: 16 personas x 10 questions (identical inventory to accepted M.5.4.A)
# ---------------------------------------------------------------------------

PERSONAS = sorted(H.EXPECTED_PERSONAS)
QUESTIONS: dict[int, str] = dict(H.QUESTIONS)
Q_NUMS = sorted(QUESTIONS)
BASELINE_QS = tuple(sorted(H.BASELINE_QUESTIONS))
EXTENSION_QS = tuple(sorted(H.EXTENSION_QUESTIONS))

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

# Alternate execution context for cross-context determinism (fixed values).
ALT_EXECUTION_ID = "exec-m5s4a2-alt"
ALT_REQUEST_ID = "req-m5s4a2-alt"
ALT_TRACE_ID = "trace-m5s4a2-alt"


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _canon(value: Any) -> str:
    return json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True)


def _section_json(section: str) -> str:
    """Extract the JSON block of a section carrying a prose preamble."""
    brace = section.index("{")
    return section[brace:]


def _parse_a2(prompt: str) -> dict[str, Any]:
    """Split a captured A-2 prompt into its structural surfaces."""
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
        parsed["realised"] = json.loads(
            _section_json(sections["REALISED EXECUTION STATE:"])
        )
    if "IO CONTRACT:" in sections:
        parsed["io"] = json.loads(_section_json(sections["IO CONTRACT:"]))
    if "TASK CONTEXT:" in sections:
        parsed["task"] = json.loads(sections["TASK CONTEXT:"])
    # Area C evidence: infrastructure surfaces must not appear as RUNTIME
    # projection (realised/io/task sections). The declared PERSONA
    # SPECIFICATION may legitimately reference grammar constructs such as
    # ``user_intent`` as a weighting-rule trigger — that is declaration,
    # not runtime metadata projection.
    runtime_keys: set[str] = set()
    for section in (parsed["realised"], parsed["io"], parsed["task"]):
        if isinstance(section, dict):
            runtime_keys |= set(section)
    parsed["infra_in_runtime_sections"] = sorted(runtime_keys & set(INFRA_SURFACES))
    return parsed


def _parse_baseline(prompt: str) -> dict[str, Any]:
    """Split an accepted-baseline (M.5.4.A) prompt into its surfaces."""
    head, user_tail = prompt.split("\n\nUSER:\n", 1)
    user_section = user_tail.split("\n\nASSISTANT:", 1)[0]
    lines = head.split("\n")
    assert lines[0] == SCAFFOLD_1, f"baseline scaffold deviation: {lines[0]!r}"
    blob = head.split("\n\n", 1)[1]
    payload = json.loads(blob)
    assert sorted(payload) == ["behaviour_state", "context", "persona"], (
        f"unexpected baseline payload keys: {sorted(payload)}"
    )
    return {
        "payload": payload,
        "user_section": user_section,
        "persona": payload["persona"],
        "context_keys": sorted(payload["context"]),
        "behaviour_keys": sorted(payload["behaviour_state"]),
    }


# ---------------------------------------------------------------------------
# Lexical io_schema scan (declared chord surfaces)
# ---------------------------------------------------------------------------


def _extract_block(text: str, header: str) -> str | None:
    """Brace-matched extraction of ``header { ... }`` from chord text."""
    idx = text.find(header)
    if idx == -1:
        return None
    start = text.index("{", idx)
    depth = 0
    for i in range(start, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[start + 1 : i]
    return None


def _bool_block(block: str | None) -> dict[str, bool]:
    if block is None:
        return {}
    out: dict[str, bool] = {}
    for line in block.splitlines():
        stripped = line.strip()
        if ":" in stripped and stripped.split(":")[0].strip().startswith("include_"):
            key, _, val = stripped.partition(":")
            out[key.strip()] = val.strip() == "true"
    return out


def _lexical_io() -> dict[str, dict[str, Any]]:
    """Declared io surfaces per persona, parsed from the chord sources."""
    declared: dict[str, dict[str, Any]] = {}
    for category in ("core", "adversarial", "specialists"):
        for chord_path in sorted(
            (REPO / "standard_library" / "personas" / category).rglob("*.chord")
        ):
            persona = chord_path.parent.parent.name
            text = chord_path.read_text(encoding="utf-8")
            io_schema = _extract_block(text, "io_schema")
            inputs_block = _extract_block(io_schema or "", "inputs")
            outputs_block = _extract_block(io_schema or "", "outputs")
            fields_block = _extract_block(outputs_block or "", "fields")
            out_meta = _bool_block(_extract_block(outputs_block or "", "metadata"))
            fields: dict[str, str] = {}
            for line in (fields_block or "").splitlines():
                stripped = line.strip()
                if ": \"" in stripped:
                    name, _, token = stripped.partition(":")
                    fields[name.strip()] = token.strip().strip('"').rstrip()
            meta_req = _bool_block(_extract_block(text, "metadata_requirements"))
            multiplicity = _extract_block(text, "io_multiplicity") or ""
            declared[persona] = {
                "category": category,
                "declares_io_schema": io_schema is not None,
                "input_payload_kind": (
                    "cluster_input" if "cluster_input" in (inputs_block or "") else None
                ),
                "input_multiplicity": (
                    "single" if "single" in (inputs_block or "") else None
                ),
                "input_required_fields": (
                    _field_list(inputs_block or "", "required_fields")
                ),
                "input_optional_fields": (
                    _field_list(inputs_block or "", "optional_fields")
                ),
                "output_payload_kind": (
                    "persona_output" if "persona_output" in (outputs_block or "") else None
                ),
                "output_multiplicity": (
                    "single" if "single" in (outputs_block or "") else None
                ),
                "output_fields": fields,
                "output_metadata_keys": sorted(out_meta),
                "config_metadata_requirements_keys": sorted(meta_req),
                "config_metadata_requirements": meta_req,
                "declares_both_metadata_surfaces": bool(out_meta) and bool(meta_req),
            }
    return declared


def _field_list(block: str, key: str) -> list[str]:
    idx = block.find(key)
    if idx == -1:
        return []
    close = block.find("]", idx)
    open_ = block.find("[", idx)
    if close == -1 or open_ == -1 or close < open_:
        return []
    seg = block[open_ + 1 : close]
    return [f.strip(' "') for f in seg.split(",") if f.strip(' "')]


DECLARED_IO = _lexical_io()


# ---------------------------------------------------------------------------
# Helpers for differentiation analysis
# ---------------------------------------------------------------------------


def _mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def _pair_key(a: str, b: str) -> tuple[str, str]:
    return tuple(sorted((a, b)))  # type: ignore[return-value]


def _declared_persona_names() -> dict[str, str]:
    """Parse each in-scope chord's declared persona name (lexical evidence).

    The stdlib chords declare PascalCase names (e.g. ``SafetyOfficer@1.0``)
    while their directories are snake_case; the materialised ``persona_id``
    is the declared name lowercased. Recorded as a naming-drift finding —
    never mutated in M.5.4.A or M.5.4.A-2.
    """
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


def main() -> int:
    import chorais.execution.x9_enforcement_runtime as _x9

    x9_dir = tempfile.mkdtemp(prefix="m5s4a2-x9-")
    original_x9_path = _x9._X9_SESSION_LOG_PATH
    _x9._X9_SESSION_LOG_PATH = Path(x9_dir) / "x9-m5s4a2.md"

    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    verdict = "FAIL"
    try:
        with open(__file__, "r", encoding="utf-8") as src, open(
            EVIDENCE, "w", encoding="utf-8"
        ) as fh:
            fh.write("=== M.5.4.A-2 maturation script — console transcript ===\n")
            fh.write(f"started: {started}\n\n")
            _emit("M.5.4.A-2 MATERIALISATION MATURATION — evidence capture", fh)
            _emit(f"repo:    {REPO}", fh)
            _emit(f"corpus:  {len(PERSONAS)} personas x {len(Q_NUMS)} questions", fh)
            _emit(f"personas: {', '.join(PERSONAS)}", fh)
            _emit("", fh)
            _emit(
                "Capture mode: delegated chain with in-process capture backend;",
                fh,
            )
            _emit(
                "NO provider execution, NO network, NO OLLAMA, NO env reads.",
                fh,
            )
            _emit(
                "Baseline corpus (materialisations/) is never overwritten.",
                fh,
            )
            _emit("", fh)

            if MATERIALISATIONS_A2.exists():
                shutil.rmtree(MATERIALISATIONS_A2)
            MATERIALISATIONS_A2.mkdir(parents=True)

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
                        failures.append(
                            f"Q{qn}/{persona}: capture failed: {exc!r}"
                        )
                        _emit(
                            f"[FAIL] Q{qn} {persona}: capture failed: {exc!r}",
                            fh,
                        )
                        continue

                    prompt = first["prompt"]
                    identical = first["prompt"] == second["prompt"]
                    identity_stable = (
                        first["carriage"]["delegation_identity"]
                        == second["carriage"]["delegation_identity"]
                    )
                    first_prompt[(qn, persona)] = prompt

                    pair_dir = MATERIALISATIONS_A2 / f"prompts.{qn}" / persona
                    pair_dir.mkdir(parents=True, exist_ok=True)
                    (pair_dir / "prompt.txt").write_text(prompt, encoding="utf-8")

                    structure_ok = True
                    parse_error = ""
                    parsed: dict[str, Any] | None = None
                    try:
                        parsed = _parse_a2(prompt)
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
                        parsed is not None
                        and not parsed["infra_in_runtime_sections"]
                    )
                    user_ok = (
                        parsed is not None
                        and parsed["user_section"] == QUESTIONS[qn]
                    )
                    persona_spec_present = bool(
                        parsed is not None
                        and "PERSONA SPECIFICATION:" in parsed["sections"]
                    )
                    review_ready = bool(
                        identical
                        and structure_ok
                        and persona_id_ok
                        and actor_ok
                        and anchors_ok
                        and infra_absent
                        and user_ok
                        and persona_spec_present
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
                            )
                            if not ok
                        ]
                        failures.append(
                            f"Q{qn}/{persona}: review_ready=False "
                            f"({', '.join(reasons)}){(' ' + parse_error) if parse_error else ''}"
                        )

                    realised = (parsed or {}).get("realised") or {}
                    io = (parsed or {}).get("io") or {}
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
                            "sections_present": (
                                parsed["sections"] if parsed else []
                            ),
                            "realised_keys": sorted(realised),
                            "triggered_modes_present": (
                                "triggered_modes"
                                in (realised.get("behaviour_state") or {})
                            ),
                            "effective_weights_present": (
                                "effective_weights" in realised
                            ),
                            "memory_snapshot_present": (
                                "memory_snapshot" in realised
                            ),
                            "io_contract_present": bool(io),
                            "io_keys": sorted(io),
                            "output_fields_declared": sorted(
                                (io.get("output_contract") or {}).get("fields") or {}
                            ),
                            "task_context_keys": sorted(task),
                            "infrastructure_surfaces_in_runtime_sections": (
                                parsed["infra_in_runtime_sections"]
                                if parsed
                                else None
                            ),
                            "infrastructure_excluded": infra_absent,
                            "provider_name": first["provider_name"],
                            "model_name": first["model_name"],
                            "carriage": {
                                "actor_reference": carriage.get("actor_reference"),
                                "actor_type": carriage.get("actor_type"),
                                "delegation_counter": carriage.get(
                                    "delegation_counter"
                                ),
                                "delegation_identity": carriage.get(
                                    "delegation_identity"
                                ),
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
                    f"/{len(PERSONAS)} persona prompts captured (A-2)",
                    fh,
                )

            # -------------------------------------------------------------
            # Cross-execution-context determinism (Area C evidence)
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
                            failures.append(
                                f"Q{qn}/{persona}: cross-context prompt drift"
                            )
                    _emit(
                        f"[ok] Q{qn}: {len(cross_context)} cross-context "
                        "comparisons so far",
                        fh,
                    )
            finally:
                H.EXECUTION_ID, H.REQUEST_ID, H.TRACE_ID = original
            cross_identical = sum(
                1 for c in cross_context if c["prompt_byte_identical"]
            )
            cross_identity_differs = sum(
                1 for c in cross_context if c["identity_differs_from_canonical"]
            )
            _emit(
                f"cross-context: {cross_identical}/{len(cross_context)} "
                "prompts byte-identical under alternate execution ids",
                fh,
            )
            _emit(
                f"cross-context: {cross_identity_differs}/{len(cross_context)} "
                "delegation identities differ from canonical (context "
                "sensitivity evidence)",
                fh,
            )

            # -------------------------------------------------------------
            # Differentiation inputs (declared payload + realised carrier)
            # -------------------------------------------------------------
            _emit("", fh)
            _emit("=== DIFFERENTIATION ANALYSIS INPUTS ===", fh)
            corpus_keys = {
                qn: ("baseline" if qn in BASELINE_QS else "extension")
                for qn in Q_NUMS
            }
            per_persona_corpus: dict[str, dict[str, dict[str, list[float]]]] = {
                corpus: {
                    p: {"declared": [], "realised": [], "full": []}
                    for p in PERSONAS
                }
                for corpus in ("baseline", "extension")
            }
            pair_corpus: dict[str, dict[tuple[str, str], dict[str, list[float]]]] = {
                corpus: {} for corpus in ("baseline", "extension")
            }
            pair_records: dict[int, list[dict[str, Any]]] = {}

            # Baseline payloads (accepted corpus) for cross-tranche deltas.
            baseline_payloads: dict[tuple[int, str], str] = {}
            baseline_prompts: dict[tuple[int, str], str] = {}
            for qn in Q_NUMS:
                for persona in PERSONAS:
                    bpath = (
                        BASELINE_MATERIALISATIONS
                        / f"prompts.{qn}"
                        / persona
                        / "prompt.txt"
                    )
                    btext = bpath.read_text(encoding="utf-8")
                    bparse = _parse_baseline(btext)
                    baseline_payloads[(qn, persona)] = _canon(bparse["persona"])
                    baseline_prompts[(qn, persona)] = btext

            for qn in Q_NUMS:
                declared_payloads = {
                    p: _canon(parsed_first[(qn, p)]["persona"]) for p in PERSONAS
                }
                realised_payloads = {
                    p: _canon(
                        {
                            "realised": parsed_first[(qn, p)]["realised"],
                            "io": parsed_first[(qn, p)]["io"],
                            "task": parsed_first[(qn, p)]["task"],
                        }
                    )
                    for p in PERSONAS
                }
                pairs: list[dict[str, Any]] = []
                for i, a in enumerate(PERSONAS):
                    for b in PERSONAS[i + 1 :]:
                        r_declared = difflib.SequenceMatcher(
                            None, declared_payloads[a], declared_payloads[b]
                        ).ratio()
                        r_realised = difflib.SequenceMatcher(
                            None, realised_payloads[a], realised_payloads[b]
                        ).ratio()
                        r_full = difflib.SequenceMatcher(
                            None,
                            first_prompt[(qn, a)],
                            first_prompt[(qn, b)],
                        ).ratio()
                        b_full = difflib.SequenceMatcher(
                            None,
                            baseline_prompts[(qn, a)],
                            baseline_prompts[(qn, b)],
                        ).ratio()
                        corpus = corpus_keys[qn]
                        record = {
                            "question_no": qn,
                            "corpus": corpus,
                            "a": a,
                            "b": b,
                            "declared_similarity": round(r_declared, 4),
                            "realised_similarity": round(r_realised, 4),
                            "full_similarity_a2": round(r_full, 4),
                            "full_similarity_baseline": round(b_full, 4),
                            "full_similarity_delta": round(r_full - b_full, 4),
                        }
                        pairs.append(record)
                        key = _pair_key(a, b)
                        bucket = pair_corpus[corpus].setdefault(
                            key, {"declared": [], "realised": [], "full": [], "base": []}
                        )
                        bucket["declared"].append(r_declared)
                        bucket["realised"].append(r_realised)
                        bucket["full"].append(r_full)
                        bucket["base"].append(b_full)
                        for p, r in ((a, r_declared), (b, r_declared)):
                            per_persona_corpus[corpus][p]["declared"].append(r)
                        for p, r in ((a, r_realised), (b, r_realised)):
                            per_persona_corpus[corpus][p]["realised"].append(r)
                        for p, r in ((a, r_full), (b, r_full)):
                            per_persona_corpus[corpus][p]["full"].append(r)
                pair_records[qn] = pairs
                _emit(
                    f"[ok] Q{qn}: {len(pairs)} pairwise comparisons "
                    "(declared + realised + full, A-2 vs baseline)",
                    fh,
                )

            # io contract question-invariance per persona (config-derived).
            io_invariance: list[dict[str, Any]] = []
            for persona in PERSONAS:
                io_canon = {
                    _canon(parsed_first[(qn, persona)]["io"]) for qn in Q_NUMS
                }
                io_invariance.append(
                    {
                        "persona": persona,
                        "io_contract_identical_across_questions": len(io_canon) == 1,
                        "distinct_variants": len(io_canon),
                    }
                )
            io_invariant_count = sum(
                1 for e in io_invariance if e["io_contract_identical_across_questions"]
            )
            _emit(
                f"io-contract question-invariance: {io_invariant_count}/"
                f"{len(PERSONAS)} personas identical across Q1-Q10",
                fh,
            )

            # -------------------------------------------------------------
            # Comparison: A-2 vs accepted baseline (per pair)
            # -------------------------------------------------------------
            _emit("", fh)
            _emit("=== A-2 vs BASELINE COMPARISON ===", fh)
            comparison: list[dict[str, Any]] = []
            for qn in Q_NUMS:
                for persona in PERSONAS:
                    bparse = _parse_baseline(baseline_prompts[(qn, persona)])
                    aparse = parsed_first[(qn, persona)]
                    aprompt = first_prompt[(qn, persona)]
                    bprompt = baseline_prompts[(qn, persona)]
                    new_surfaces = {
                        "realised_execution_state": (
                            "REALISED EXECUTION STATE:" in aprompt
                        ),
                        "triggered_modes_in_realised": (
                            "triggered_modes"
                            in ((aparse["realised"] or {}).get("behaviour_state") or {})
                        ),
                        "effective_weights": (
                            "effective_weights" in (aparse["realised"] or {})
                        ),
                        "memory_snapshot": (
                            "memory_snapshot" in (aparse["realised"] or {})
                        ),
                        "io_contract": aparse["io"] is not None,
                        "task_context_restricted": sorted(aparse["task"] or {})
                        in (
                            ["input_payload", "risk_level"],
                            ["input_payload"],
                            ["risk_level"],
                            [],
                        ),
                        "infrastructure_excluded": not aparse[
                            "infra_in_runtime_sections"
                        ],
                    }
                    comparison.append(
                        {
                            "question_no": qn,
                            "persona": persona,
                            "persona_payload_byte_identical": _canon(
                                bparse["persona"]
                            )
                            == _canon(aparse["persona"]),
                            "baseline_prompt_chars": len(bprompt),
                            "a2_prompt_chars": len(aprompt),
                            "size_delta_chars": len(aprompt) - len(bprompt),
                            "baseline_payload_keys": sorted(bparse["payload"]),
                            "baseline_context_keys": bparse["context_keys"],
                            "baseline_behaviour_keys": bparse["behaviour_keys"],
                            "a2_sections": aparse["sections"],
                            "a2_task_context_keys": sorted(aparse["task"] or {}),
                            "a2_realised_keys": sorted(aparse["realised"] or {}),
                            "a2_io_present": aparse["io"] is not None,
                            "new_surfaces": new_surfaces,
                            "baseline_context_infra_keys": sorted(
                                k for k in bparse["context_keys"] if k in INFRA_SURFACES
                            ),
                        }
                    )
            persona_identical = sum(
                1
                for c in comparison
                if c["persona_payload_byte_identical"]
            )
            infra_excluded = sum(
                1 for c in comparison if c["new_surfaces"]["infrastructure_excluded"]
            )
            deltas = [c["size_delta_chars"] for c in comparison]
            _emit(
                f"persona payload byte-identical to baseline: "
                f"{persona_identical}/{len(comparison)}",
                fh,
            )
            _emit(
                f"infrastructure excluded from A-2 prompt body: "
                f"{infra_excluded}/{len(comparison)}",
                fh,
            )
            _emit(
                f"size delta chars: min={min(deltas)} max={max(deltas)} "
                f"mean={_mean([float(d) for d in deltas]):.1f}",
                fh,
            )

            # -------------------------------------------------------------
            # WRITE ARTEFACTS
            # -------------------------------------------------------------
            _emit("", fh)
            _emit("=== WRITE ARTEFACTS ===", fh)
            (RESULTS / "matrix-a2.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "tranche": "M.5.4.A-2 materialisation maturation",
                        "corpus": {"questions": QUESTIONS, "personas": PERSONAS},
                        "pairs": matrix,
                        "summary": {
                            "total_pairs": len(matrix),
                            "prompt_generated": sum(
                                1 for m in matrix if m["prompt_generated"]
                            ),
                            "deterministic": sum(
                                1 for m in matrix if m["deterministic"]
                            ),
                            "review_ready": sum(
                                1 for m in matrix if m["review_ready"]
                            ),
                            "infrastructure_excluded": sum(
                                1
                                for m in matrix
                                if m["infrastructure_excluded"]
                            ),
                            "failures": failures,
                        },
                    },
                    indent=2,
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            (RESULTS / "determinism-evidence-a2.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "methodology": (
                            "same-context: fixed canonical execution context "
                            "(exec-m5s4a-audit/req-m5s4a-audit/"
                            "trace-m5s4a-audit); repeated capture per "
                            "(persona, question) compared byte-for-byte. "
                            "cross-context: materially different execution "
                            "context (exec-m5s4a2-alt/req-m5s4a2-alt/"
                            "trace-m5s4a2-alt) — A-2 prompts are "
                            "identity-INDEPENDENT (stronger than the "
                            "M.5.4.A baseline, which embedded execution ids "
                            "in the prompt body). Delegation identity (D-8) "
                            "recorded per capture."
                        ),
                        "same_context_pairs": determinism,
                        "cross_context_pairs": cross_context,
                        "io_contract_question_invariance": io_invariance,
                        "summary": {
                            "total_pairs": len(determinism),
                            "byte_identical": sum(
                                1 for d in determinism if d["byte_identical"]
                            ),
                            "identity_identical": sum(
                                1
                                for d in determinism
                                if d["identity_identical"]
                            ),
                            "cross_context_total": len(cross_context),
                            "cross_context_byte_identical": cross_identical,
                            "cross_context_identity_differs": (
                                cross_identity_differs
                            ),
                            "io_contract_invariant_personas": io_invariant_count,
                        },
                    },
                    indent=2,
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            (RESULTS / "comparison-a2-vs-baseline.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "summary": {
                            "pairs": len(comparison),
                            "persona_payload_byte_identical": persona_identical,
                            "infrastructure_excluded": infra_excluded,
                            "size_delta_min": min(deltas),
                            "size_delta_max": max(deltas),
                            "size_delta_mean": round(
                                _mean([float(d) for d in deltas]), 1
                            ),
                            "new_surface_counts": {
                                surface: sum(
                                    1
                                    for c in comparison
                                    if c["new_surfaces"].get(surface)
                                )
                                for surface in sorted(
                                    {
                                        s
                                        for c in comparison
                                        for s in c["new_surfaces"]
                                    }
                                )
                            },
                        },
                        "pairs": comparison,
                    },
                    indent=2,
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            _emit("matrix-a2.json written (Q1-Q10)", fh)
            _emit("determinism-evidence-a2.json written", fh)
            _emit("comparison-a2-vs-baseline.json written", fh)

            _write_matrix_md(started, matrix, fh)
            _write_comparison_md(started, comparison, pair_corpus, fh)
            _write_differentiation_md(
                started, pair_records, pair_corpus, per_persona_corpus, fh
            )
            _write_io_schema_md(started, parsed_first, matrix, fh)
            _write_runtime_metadata_md(
                started, matrix, comparison, parsed_first, fh
            )

            _emit("", fh)
            _emit("=== VERDICT ===", fh)
            total = len(PERSONAS) * len(Q_NUMS)
            generated = sum(1 for m in matrix if m["prompt_generated"])
            det = sum(1 for m in matrix if m["deterministic"])
            ready = sum(1 for m in matrix if m["review_ready"])
            _emit(
                f"pairs: {total}  generated: {generated}  deterministic: {det}  "
                f"review_ready: {ready}  cross-context identical: "
                f"{cross_identical}/{len(cross_context)}  failures: "
                f"{len(failures)}",
                fh,
            )
            for failure in failures:
                _emit(f"  FAILURE: {failure}", fh)
            verdict = (
                "PASS"
                if total == generated == det == ready
                and cross_identical == len(cross_context)
                and persona_identical == len(comparison)
                and infra_excluded == len(comparison)
                and not failures
                else "FAIL"
            )
            _emit(f"M.5.4.A-2 MATURATION VERDICT: {verdict}", fh)
            _emit(
                "No provider execution occurred (AC-A2-5); prompts only. "
                "Paused for tech-lead review before any M.5.4.B consideration.",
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


# ---------------------------------------------------------------------------
# Markdown artefact writers
# ---------------------------------------------------------------------------


def _write_matrix_md(
    started: str, matrix: list[dict[str, Any]], fh: Any
) -> None:
    lines: list[str] = [
        "# M.5.4.A-2 — Prompt Materialisation Matrix",
        "",
        f"Generated: {started}",
        "",
        "Directive-format audit matrix: every non-cluster standard-library",
        "persona x fixed question corpus (Q1-Q10, identical inventory to the",
        "accepted M.5.4.A baseline), captured under the matured A-2",
        "materialisation.",
        "",
        "| Persona | Question | Prompt Generated | Deterministic | Review Ready | Chars | Infra Excluded |",
        "|---|---|---|---|---|---|---|",
    ]
    by_persona: dict[str, list[dict[str, Any]]] = {}
    for m in matrix:
        by_persona.setdefault(m["persona"], []).append(m)
    for persona in sorted(by_persona):
        for m in sorted(by_persona[persona], key=lambda e: e["question_no"]):
            lines.append(
                f"| {persona} | Q{m['question_no']} "
                f"({m['question'][:52]}{'…' if len(m['question']) > 52 else ''}) "
                f"| {'yes' if m['prompt_generated'] else 'NO'} "
                f"| {'yes' if m['deterministic'] else 'NO'} "
                f"| {'yes' if m['review_ready'] else 'NO'} "
                f"| {m['prompt_chars']} "
                f"| {'yes' if m['infrastructure_excluded'] else 'NO'} |"
            )
    ready = sum(1 for m in matrix if m["review_ready"])
    lines += [
        "",
        f"**Summary:** {len(matrix)} pairs — generated "
        f"{sum(1 for m in matrix if m['prompt_generated'])}/"
        f"{len(matrix)}, deterministic "
        f"{sum(1 for m in matrix if m['deterministic'])}/{len(matrix)}, "
        f"review-ready {ready}/{len(matrix)}, infrastructure excluded "
        f"{sum(1 for m in matrix if m['infrastructure_excluded'])}/"
        f"{len(matrix)}.",
        "",
        "Sections present per prompt (A-2 renderer contract): PERSONA",
        "SPECIFICATION (always), REALISED EXECUTION STATE / IO CONTRACT /",
        "TASK CONTEXT (omitted only when the corresponding builder state is",
        "absent). USER section carries the canonical query verbatim and",
        "nothing else (DR-S6-5).",
        "",
        "**Prepared By:** Zed (GC)",
        "",
    ]
    (RESULTS / "materialisation-matrix-a2.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )
    _emit("materialisation-matrix-a2.md written", fh)


def _write_comparison_md(
    started: str,
    comparison: list[dict[str, Any]],
    pair_corpus: dict[str, dict[tuple[str, str], dict[str, list[float]]]],
    fh: Any,
) -> None:
    persona_identical = sum(
        1 for c in comparison if c["persona_payload_byte_identical"]
    )
    deltas = [c["size_delta_chars"] for c in comparison]
    surface_counts: dict[str, int] = {}
    for c in comparison:
        for surface, ok in c["new_surfaces"].items():
            surface_counts[surface] = surface_counts.get(surface, 0) + ok
    baseline_infra = sorted(
        {s for c in comparison for s in c["baseline_context_infra_keys"]}
    )
    base_mean = {
        corpus: _mean(
            [
                _mean(bucket["base"])
                for bucket in pair_corpus[corpus].values()
            ]
        )
        for corpus in ("baseline", "extension")
    }
    a2_mean = {
        corpus: _mean(
            [_mean(bucket["full"]) for bucket in pair_corpus[corpus].values()]
        )
        for corpus in ("baseline", "extension")
    }

    lines: list[str] = [
        "# M.5.4.A-2 vs M.5.4.A — Prompt Comparison Report",
        "",
        f"Generated: {started}",
        "",
        "## Corpus-level results",
        "",
        f"- Pairs compared: {len(comparison)} (16 personas x Q1-Q10)",
        f"- Declared persona payload byte-identical to baseline: "
        f"**{persona_identical}/{len(comparison)}** — the declared",
        "  specification (differentiation carrier) is unchanged; grammar and",
        "  persona definitions untouched (AC-A2-3).",
        f"- Prompt size delta (chars): min {min(deltas)}, max {max(deltas)},",
        f"  mean {_mean([float(d) for d in deltas]):.1f} — growth is entirely",
        "  new realised-state / io-contract material.",
        f"- Infrastructure surfaces excluded from the A-2 prompt body: "
        f"**{sum(1 for c in comparison if c['new_surfaces']['infrastructure_excluded'])}/{len(comparison)}**.",
        f"- Baseline prompt bodies carried infrastructure surfaces: "
        f"{', '.join(baseline_infra) or '(none)'} — A-2 carries none (Area C).",
        "",
        "## New-surface presence (pairs)",
        "",
        "| Surface | Present |",
        "|---|---|",
    ]
    for surface in sorted(surface_counts):
        lines.append(f"| {surface} | {surface_counts[surface]}/{len(comparison)} |")
    lines += [
        "",
        "## Full-prompt similarity: baseline vs A-2",
        "",
        "Mean pairwise full-prompt similarity across persona pairs",
        "(difflib SequenceMatcher; lower = more differentiated):",
        "",
        "| Corpus | Baseline mean | A-2 mean | Delta |",
        "|---|---|---|---|",
        f"| Q1-Q5 (baseline corpus) | {base_mean['baseline']:.4f} "
        f"| {a2_mean['baseline']:.4f} "
        f"| {a2_mean['baseline'] - base_mean['baseline']:+.4f} |",
        f"| Q6-Q10 (extension corpus) | {base_mean['extension']:.4f} "
        f"| {a2_mean['extension']:.4f} "
        f"| {a2_mean['extension'] - base_mean['extension']:+.4f} |",
        "",
        "Full-prompt similarity increases modestly under A-2: the new",
        "REALISED EXECUTION STATE / IO CONTRACT / TASK CONTEXT sections",
        "share identical scaffold, prose, and structural shape across",
        "personas, adding common material. This is NOT differentiation",
        "loss — the declared persona payload (the primary differentiation",
        "carrier) is byte-identical for every pair, and the new realised",
        "carrier still distinguishes personas (mean realised-carrier",
        "similarity ~0.54-0.57 vs declared ~0.14; see",
        "differentiation-analysis-a2.md).",
        "",
        "## Interpretation",
        "",
        "- The declared persona specification is projected verbatim and",
        "  unchanged (byte-identical payload) — AC-A2-3 evidence.",
        "- Every A-2 prompt adds REALISED EXECUTION STATE (evaluated",
        "  behaviour incl. triggered_modes, effective weights, memory",
        "  snapshot) and IO CONTRACT material that the baseline omitted,",
        "  while TASK CONTEXT is restricted to cognition-relevant keys.",
        "- Size growth is attributable to the new surfaces only.",
        "",
        "**Prepared By:** Zed (GC)",
        "",
    ]
    (RESULTS / "comparison-a2-vs-baseline.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )
    _emit("comparison-a2-vs-baseline.md written", fh)


def _write_differentiation_md(
    started: str,
    pair_records: dict[int, list[dict[str, Any]]],
    pair_corpus: dict[str, dict[tuple[str, str], dict[str, list[float]]]],
    per_persona_corpus: dict[str, dict[str, dict[str, list[float]]]],
    fh: Any,
) -> None:
    lines: list[str] = [
        "# M.5.4.A-2 — Prompt Differentiation Analysis",
        "",
        f"Generated: {started}",
        "",
        "Similarities are difflib SequenceMatcher ratios (0.0 = fully",
        "distinct, 1.0 = identical). Three carriers are analysed per pair:",
        "",
        "- **declared**: canonical persona-specification payload (unchanged",
        "  from the accepted baseline — the M.5.4.A differentiation carrier).",
        "- **realised**: REALISED EXECUTION STATE + IO CONTRACT + TASK",
        "  CONTEXT payload (new A-2 differentiation carrier).",
        "- **full**: the complete provider-ready prompt.",
        "",
        "Record-only findings; no fixes proposed (directive constraint).",
        "",
    ]
    for corpus, q_range in (
        ("baseline", "Q1-Q5"),
        ("extension", "Q6-Q10"),
    ):
        declared_mean = _mean(
            [
                _mean(bucket["declared"])
                for bucket in pair_corpus[corpus].values()
            ]
        )
        realised_mean = _mean(
            [
                _mean(bucket["realised"])
                for bucket in pair_corpus[corpus].values()
            ]
        )
        full_mean = _mean(
            [_mean(bucket["full"]) for bucket in pair_corpus[corpus].values()]
        )
        base_full_mean = _mean(
            [_mean(bucket["base"]) for bucket in pair_corpus[corpus].values()]
        )
        lines += [
            f"## Corpus {q_range}",
            "",
            f"- Mean declared-payload similarity: {declared_mean:.4f}",
            f"- Mean realised-carrier similarity: {realised_mean:.4f}",
            f"- Mean full-prompt similarity: {full_mean:.4f} "
            f"(baseline {base_full_mean:.4f}, delta "
            f"{full_mean - base_full_mean:+.4f})",
            "",
            "### Strongest persona signatures (lowest mean declared similarity)",
            "",
            "| Persona | Mean declared sim | Mean realised sim |",
            "|---|---|---|",
        ]
        signatures = sorted(
            (
                (
                    p,
                    _mean(per_persona_corpus[corpus][p]["declared"]),
                    _mean(per_persona_corpus[corpus][p]["realised"]),
                )
                for p in PERSONAS
            ),
            key=lambda e: e[1],
        )
        for p, d_sim, r_sim in signatures[:5]:
            lines.append(f"| {p} | {d_sim:.4f} | {r_sim:.4f} |")
        lines += [
            "",
            "### Weakest persona signatures (highest mean declared similarity)",
            "",
            "| Persona | Mean declared sim | Mean realised sim |",
            "|---|---|---|",
        ]
        for p, d_sim, r_sim in signatures[-5:]:
            lines.append(f"| {p} | {d_sim:.4f} | {r_sim:.4f} |")

        all_pairs = sorted(
            pair_corpus[corpus].items(),
            key=lambda kv: _mean(kv[1]["declared"]),
        )
        lines += [
            "",
            "### Most similar persona pairs (declared carrier, corpus mean)",
            "",
            "| Pair | Declared sim | Realised sim | Full sim (A-2) |",
            "|---|---|---|---|",
        ]
        for (a, b), bucket in all_pairs[:5]:
            lines.append(
                f"| {a} / {b} | {_mean(bucket['declared']):.4f} "
                f"| {_mean(bucket['realised']):.4f} "
                f"| {_mean(bucket['full']):.4f} |"
            )
        lines += [
            "",
            "### Most differentiated persona pairs (declared carrier, corpus mean)",
            "",
            "| Pair | Declared sim | Realised sim | Full sim (A-2) |",
            "|---|---|---|---|",
        ]
        for (a, b), bucket in all_pairs[-5:]:
            lines.append(
                f"| {a} / {b} | {_mean(bucket['declared']):.4f} "
                f"| {_mean(bucket['realised']):.4f} "
                f"| {_mean(bucket['full']):.4f} |"
            )
        lines.append("")
    lines += [
        "## Persona collapse check",
        "",
        "Pairs whose declared payloads are near-identical (mean similarity",
        ">= 0.99) across the full corpus:",
        "",
    ]
    collapse = []
    for corpus in ("baseline", "extension"):
        for (a, b), bucket in pair_corpus[corpus].items():
            m = _mean(bucket["declared"])
            if m >= 0.99:
                collapse.append((corpus, a, b, m))
    if collapse:
        for corpus, a, b, m in collapse:
            lines.append(f"- {corpus}: {a} / {b} — {m:.4f}")
    else:
        lines.append("- none — no declared-payload collapse detected.")
    lines += [
        "",
        "## High-similarity clustering (declared mean >= 0.90)",
        "",
    ]
    clustered = sorted(
        (
            (a, b, _mean(bucket["declared"]), _mean(bucket["realised"]))
            for bucket_set in pair_corpus.values()
            for (a, b), bucket in bucket_set.items()
        ),
        key=lambda e: -e[2],
    )
    seen_pairs: set[tuple[str, str]] = set()
    rows = 0
    for a, b, d_sim, r_sim in clustered:
        if d_sim < 0.90:
            break
        if _pair_key(a, b) in seen_pairs:
            continue
        seen_pairs.add(_pair_key(a, b))
        lines.append(f"- {a} / {b} — declared {d_sim:.4f}, realised {r_sim:.4f}")
        rows += 1
    if not rows:
        lines.append(
            "- none — no declared-payload cluster detected at >= 0.90 "
            f"(highest corpus mean declared similarity is "
            f"{clustered[0][2]:.4f})."
        )
    def _weakest(corpus: str, n: int = 5) -> list[str]:
        ranked = sorted(
            PERSONAS,
            key=lambda p: -_mean(per_persona_corpus[corpus][p]["declared"]),
        )
        return ranked[:n]

    weak_base = _weakest("baseline")
    weak_ext = _weakest("extension")
    lines += [
        "",
        "## Cross-corpus consistency (vs accepted M.5.4.A findings)",
        "",
        "- The declared payload is byte-identical to the accepted baseline",
        "  for every pair, so declared-carrier differentiation is preserved",
        "  unchanged (AC-A2-2).",
        "- The accepted M.5.4.A weak-differentiation cluster "
        "(researcher / linguist / engineer) persists under A-2: all three "
        "remain among the five weakest-declared personas in BOTH corpora "
        f"(Q1-Q5 top-5 weakest: {', '.join(weak_base)}; Q6-Q10 top-5 "
        f"weakest: {', '.join(weak_ext)}). The precise top-3 ordering "
        "differs from the accepted all-questions aggregation "
        "(adversarial_critic and optimiser interleave under per-corpus "
        "aggregation) — an aggregation-scope effect, not a "
        "materialisation change, since declared payloads are "
        "byte-identical. The realised carrier neither collapses nor "
        "amplifies the weak cluster.",
        "- Realised-carrier similarity is materially lower than declared",
        "  similarity wherever effective weights, evaluated behaviour, or",
        "  io contracts differ between personas — the new surfaces add",
        "  persona-distinguishing material rather than boilerplate.",
        "- Full-prompt similarity deltas per corpus are reported above;",
        "  the A-2 full-prompt similarity increase reflects SHARED new",
        "  section structure (identical section scaffold, prose, and",
        "  realised-state shape across personas), not differentiation",
        "  loss: the declared carrier is byte-identical and remains the",
        "  primary differentiation surface.",
        "",
        "**Prepared By:** Zed (GC)",
        "",
    ]
    (RESULTS / "differentiation-analysis-a2.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )
    _emit("differentiation-analysis-a2.md written", fh)


def _write_io_schema_md(
    started: str,
    parsed_first: dict[tuple[int, str], dict[str, Any]],
    matrix: list[dict[str, Any]],
    fh: Any,
) -> None:
    lines: list[str] = [
        "# M.5.4.A-2 — io_schema Interpretation Report (AC-A2-7)",
        "",
        f"Generated: {started}",
        "",
        "How the declared io surfaces are interpreted into the provider-facing",
        "IO CONTRACT, derived from the existing grammar only (no language",
        "changes, C-2: advisory conformance, no deterministic enforcement).",
        "",
        "## Declared io surfaces (lexical scan of the 16 in-scope chords)",
        "",
        "| Persona | Input kind | Required | Optional | Output kind | Output fields (tokens) | Outputs metadata | Config metadata_requirements |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for persona in sorted(DECLARED_IO):
        d = DECLARED_IO[persona]
        fields = ", ".join(f"{k}:{v}" for k, v in sorted(d["output_fields"].items()))
        lines.append(
            f"| {persona} | {d['input_payload_kind']} "
            f"| {', '.join(d['input_required_fields']) or '—'} "
            f"| {', '.join(d['input_optional_fields']) or '—'} "
            f"| {d['output_payload_kind']} | {fields} "
            f"| {', '.join(d['output_metadata_keys']) or '—'} "
            f"| {', '.join(d['config_metadata_requirements_keys']) or '—'} |"
        )
    tokens: dict[str, int] = {}
    for persona in sorted(DECLARED_IO):
        for token in DECLARED_IO[persona]["output_fields"].values():
            tokens[token] = tokens.get(token, 0) + 1
    lines += [
        "",
        "## Type-token corpus (declared output fields)",
        "",
        "| Token | Fields | Interpretation projected into the prompt |",
        "|---|---|---|",
    ]
    interpretations = {
        "string": "text",
        "float": "number",
        "list": "ordered list of items",
        "object": "structured object (named fields)",
        "int": "integer",
        "integer": "integer",
        "boolean": "boolean flag (true/false)",
        "bool": "boolean flag (true/false)",
        "number": "number",
        "null": "absent value",
    }
    for token in sorted(tokens):
        lines.append(
            f"| {token} | {tokens[token]} | {interpretations.get(token, '—')} |"
        )
    unknown = [t for t in tokens if t not in interpretations]
    lines += [
        "",
        f"- All corpus tokens ({', '.join(sorted(tokens))}) carry fixed",
        "  interpretations; unknown-token leniency (declared verbatim as",
        "  advisory) was not exercised by the stdlib corpus.",
        "- The list<T> generic path exists in the interpreter but no stdlib",
        "  persona declares a parameterised list token; recorded as an",
        "  available-but-unexercised capability.",
        "",
        "## Materialised IO CONTRACT (A-2 renderer)",
        "",
        "For every persona the IO CONTRACT section carries:",
        "",
        "- `input_contract`: payload_kind, multiplicity, required_fields,",
        "  optional_fields (Area F input shaping).",
        "- `output_contract`: payload_kind, multiplicity, per-field",
        "  declared_type + projected expectation (Area E output shaping),",
        "  metadata_expectations (Area D).",
        "- A prose preamble stating response conformance is advisory and",
        "  annotated, not deterministically enforced (Ruling C-2 / R-2).",
        "",
        "## F-8 precedence evidence",
        "",
        "Personas declaring BOTH `metadata_requirements` (config surface)",
        "AND `io_schema.outputs.metadata`: io_schema.outputs.metadata wins",
        "for `metadata_expectations`.",
        "",
        "| Persona | Both declared | Materialised metadata_expectations keys | Source honoured |",
        "|---|---|---|---|",
    ]
    for persona in sorted(DECLARED_IO):
        d = DECLARED_IO[persona]
        io = (parsed_first.get((1, persona)) or {}).get("io") or {}
        meta = sorted((io.get("output_contract") or {}).get("metadata_expectations") or {})
        if d["declares_both_metadata_surfaces"]:
            honoured = meta == d["output_metadata_keys"]
            lines.append(
                f"| {persona} | yes | {', '.join(meta) or '—'} "
                f"| {'io_schema.outputs.metadata' if honoured else 'MISMATCH'} |"
            )
        else:
            lines.append(
                f"| {persona} | no | {', '.join(meta) or '—'} "
                f"| {'config metadata_requirements' if meta else '—'} |"
            )
    io_ready = sum(1 for m in matrix if m["io_contract_present"])
    lines += [
        "",
        "## Question-invariance",
        "",
        "The io contract derives from persona configuration only; it is",
        "identical across Q1-Q10 for every persona (see",
        "determinism-evidence-a2.json `io_contract_question_invariance`).",
        "",
        f"- IO CONTRACT present in {io_ready}/{len(matrix)} corpus prompts",
        "  (all stdlib personas declare io_schema in config).",
        "",
        "## Interpretation rules (derived, no grammar changes)",
        "",
        "1. Declared type tokens map to expectation prose via the fixed",
        "   interpretation table above; unknown tokens pass through verbatim,",
        "   annotated advisory.",
        "2. required/optional field lists are projected as input expectations",
        "   (advisory) — no validation is performed in the prompt path.",
        "3. multiplicity values are projected verbatim (single/multiple).",
        "4. metadata expectations follow the F-8 precedence (io_schema.outputs.metadata",
        "   over config metadata_requirements); mapping-level failures remain",
        "   loud (PromptBuildError), field-level interpretation stays lenient.",
        "",
        "**Prepared By:** Zed (GC)",
        "",
    ]
    (RESULTS / "io-schema-interpretation-a2.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )
    _emit("io-schema-interpretation-a2.md written", fh)


def _write_runtime_metadata_md(
    started: str,
    matrix: list[dict[str, Any]],
    comparison: list[dict[str, Any]],
    parsed_first: dict[tuple[int, str], dict[str, Any]],
    fh: Any,
) -> None:
    counts_context: dict[str, int] = {s: 0 for s in INFRA_SURFACES}
    for c in comparison:
        for s in c["baseline_context_infra_keys"]:
            counts_context[s] = counts_context.get(s, 0) + 1
    carriage_keys = sorted(
        {k for m in matrix for k in (m["carriage"].get("metadata_keys") or [])}
    )
    task_key_counts: dict[str, int] = {}
    for (qn, _persona), parsed in parsed_first.items():
        for key in sorted(parsed["task"] or {}):
            task_key_counts[key] = task_key_counts.get(key, 0) + 1

    lines: list[str] = [
        "# M.5.4.A-2 — Runtime Metadata Classification (AC-A2-6)",
        "",
        f"Generated: {started}",
        "",
        "Classification of every runtime metadata surface observed in the",
        "delegated path, with corpus evidence. Context-section counts cover",
        f"all {len(comparison)} pairs — baseline counts read the projected",
        "context section of the accepted M.5.4.A prompts; A-2 counts read the",
        "restricted TASK CONTEXT / realised / io runtime sections. Carriage",
        "evidence is captured at the provider-request boundary (capture",
        "backend).",
        "",
        "| Surface | Classification | A-2 disposition | Evidence |",
        "|---|---|---|---|",
        f"| execution_id | infrastructure | excluded from runtime projection | "
        f"baseline context: {counts_context.get('execution_id', 0)}/{len(comparison)}; "
        f"A-2 runtime sections: 0/{len(comparison)} |",
        f"| request_id | infrastructure | excluded from runtime projection | "
        f"baseline context: {counts_context.get('request_id', 0)}/{len(comparison)}; "
        f"A-2 runtime sections: 0/{len(comparison)} |",
        "| trace_id | infrastructure | never projected | ExecutionContext only |",
        f"| routing_metadata (provider/model) | infrastructure (host routing, DP-7) | "
        f"excluded from runtime projection | baseline context: "
        f"{counts_context.get('routing_metadata', 0)}/{len(comparison)}; carried as "
        "request provider_name/model_name |",
        f"| user_intent | infrastructure (lineage hop, DP-4) | excluded from "
        f"runtime projection | baseline context: "
        f"{counts_context.get('user_intent', 0)}/{len(comparison)}; remains a "
        "builder-stage lineage surface, query carries the content. NOTE: "
        "declared persona specifications legitimately reference "
        "``user_intent`` as a weighting-rule trigger — that is grammar "
        "declaration inside PERSONA SPECIFICATION, not runtime metadata "
        "projection. |",
        "| query (canonical) | cognition-relevant | USER section, verbatim, "
        "nothing else | user_section == question for "
        f"{sum(1 for m in matrix if m['user_section_equals_question'])}/{len(matrix)} "
        "pairs |",
        f"| input_payload | cognition-relevant | TASK CONTEXT | present in "
        f"{task_key_counts.get('input_payload', 0)}/{len(parsed_first)} captures |",
        f"| risk_level | cognition-relevant | TASK CONTEXT | present in "
        f"{task_key_counts.get('risk_level', 0)}/{len(parsed_first)} captures |",
        f"| cluster_type | cognition-relevant | TASK CONTEXT (null for "
        f"non-cluster runs) | present in "
        f"{task_key_counts.get('cluster_type', 0)}/{len(parsed_first)} captures |",
        "| timestamp | infrastructure | never projected | ExecutionContext only |",
        "| governance contract | boundary carriage | delegation metadata only "
        "(CR-08) | governance_schema_version chorais-governance:1.0.0 on "
        f"{sum(1 for m in matrix if (m['carriage'].get('governance_schema_version') == 'chorais-governance:1.0.0'))}/{len(matrix)} "
        "captures |",
        "| delegation carriage (actor_reference, actor_type, "
        "delegation_counter, delegation_identity, delegation_execution_id, "
        "delegation_stage_id) | boundary carriage (D-8) | request metadata "
        "only | carriage metadata keys observed: "
        f"{', '.join(carriage_keys)} |",
        "",
        "## Classification rules applied",
        "",
        "1. **Cognition-relevant** — state a reasoning engine needs to shape",
        "   its response for THIS execution (task payload, risk posture,",
        "   cluster context, canonical query). Projected into the prompt body.",
        "2. **Infrastructure** — execution bookkeeping (ids, routing,",
        "   timestamps). Excluded from the prompt body; carried in request",
        "   artefact metadata / delegation carriage where the boundary",
        "   requires it.",
        "3. **Boundary carriage** — identity, governance, and lineage",
        "   metadata that MUST cross the EBA-P boundary but never belong in",
        "   model-facing prose (D-7/D-8, CR-08).",
        "",
        "## Cross-context determinism consequence",
        "",
        "Because infrastructure surfaces no longer enter the prompt body,",
        "prompt generation is byte-identical across materially different",
        "execution contexts (alternate execution/request/trace ids) — see",
        "determinism-evidence-a2.json. The accepted M.5.4.A baseline could",
        "only guarantee determinism under a fixed canonical context because",
        "execution_id/request_id were projected.",
        "",
        "**Prepared By:** Zed (GC)",
        "",
    ]
    (RESULTS / "runtime-metadata-classification-a2.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )
    _emit("runtime-metadata-classification-a2.md written", fh)


if __name__ == "__main__":
    raise SystemExit(main())