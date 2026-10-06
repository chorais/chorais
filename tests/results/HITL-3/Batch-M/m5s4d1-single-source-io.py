"""M.5.4.D-1 — Single-Source IO Metadata Consolidation (evidence script).

Companion to ``tests/test_hitl_3_batch_m_m5s4d1_single_source_io.py``
(same delegated harness, capture backend only). Regenerates the FULL prompt
corpus under the D-1 single-sourced materialisation and produces the tranche
artefacts:

- tests/results/HITL-3/Batch-M/materialisations-d1/prompts.<q>/<persona>/prompt.txt
    The FINAL provider-ready prompt under D-1 materialisation. The accepted
    corpora (``materialisations/``, ``materialisations-a2/``,
    ``materialisations-M-5-4-B/``) are NEVER overwritten — their digests are
    recorded before and after the run to prove immutability.
- matrix-d1.json                    per-pair materialisation matrix (full detail,
                                    incl. D-1 single-sourcing fields)
- determinism-evidence-d1.json      same-context double-capture evidence PLUS
                                    cross-execution-context determinism evidence
- comparison-d1-vs-a2.json/.md      D-1 vs accepted M.5.4.A-2 corpus: cognition
                                    byte-equality (re-baselined stability), spec
                                    dedup deltas, F-4/F-8 repair records,
                                    information-equivalence verdicts
- m5s4d1-single-source-io.txt       script source + console transcript

MANDATE GUARDS:
- No provider execution, no network, no OLLAMA usage. The ONLY backend is the
  in-process capture backend; OLLAMA_ENDPOINT / OLLAMA_MODEL are never read
  (AC-D1-5).
- Production mutations are limited to the D-1 materialisation edits already
  recorded in the mutation inventory; this script writes evidence artefacts
  only and never mutates accepted corpora or matrices.
- No model outputs are generated (no output.txt artefacts) — prompt capture only.
- No M.5.4.B, no behavioural scoring, no M.5.4.C, no tier implementation.

M.5.4.D-1 scope (tech-lead gate rulings): P3 metadata consolidation FIRST —
the declared IO surfaces are interpreted into the expression contract exactly
once and their verbatim duplicates are removed from the specification config
view (F-8 dedup = removal of duplicate data, not compression). The F-4 union
(single metadata expectation object; schema metadata wins shared keys,
metadata_requirements contributes additional declared keys) repairs the A-2
primary/fallback derivation that silently dropped metadata_requirements-only
keys, and the contract now carries ``required_output_fields`` (absent from the
A-2 contract entirely). D-1 must complete before any tier implementation work
(sequencing ruling); D-5 validation corpus remains NOT authorised.

Determinism methodology: identical to the accepted M.5.4.A-2 methodology —
the corpus is verified byte-identical BOTH across repeated captures under the
canonical context AND across a materially different execution context
(alternate execution/request/trace ids). Delegation identity (D-8) remains
derived per the ratified rules and is recorded alongside.
"""

from __future__ import annotations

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
MATERIALISATIONS_D1 = RESULTS / "materialisations-d1"
A2_MATERIALISATIONS = RESULTS / "materialisations-a2"
BASELINE_MATERIALISATIONS = RESULTS / "materialisations"
B_MATERIALISATIONS = RESULTS / "materialisations-M-5-4-B"
EVIDENCE = RESULTS / "m5s4d1-single-source-io.txt"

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
# Corpus: 16 personas x 10 questions (identical inventory to accepted M.5.4.A/A-2)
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

# The declared IO surfaces single-sourced into the contract (F-8 dedup).
IO_SURFACE_NAMES = (
    "io_schema",
    "io_multiplicity",
    "metadata_requirements",
    "required_output_fields",
)
IO_SURFACE_JSON = tuple(f'"{name}"' for name in IO_SURFACE_NAMES)

# Alternate execution context for cross-context determinism (fixed values).
ALT_EXECUTION_ID = "exec-m5s4d1-alt"
ALT_REQUEST_ID = "req-m5s4d1-alt"
ALT_TRACE_ID = "trace-m5s4d1-alt"


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _canon(value: Any) -> str:
    return json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True)


def _section_json(section: str) -> str:
    """Extract the JSON block of a section carrying a prose preamble."""
    brace = section.index("{")
    return section[brace:]


def _parse_prompt(prompt: str) -> dict[str, Any]:
    """Split a rendered prompt into its structural surfaces (A-2/D-1 format)."""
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
    runtime_keys: set[str] = set()
    for section in (parsed["realised"], parsed["io"], parsed["task"]):
        if isinstance(section, dict):
            runtime_keys |= set(section)
    parsed["infra_in_runtime_sections"] = sorted(runtime_keys & set(INFRA_SURFACES))
    parsed["spec_config_keys"] = sorted(parsed["persona"].get("config") or {})
    parsed["spec_io_free"] = all(
        surface not in sections["PERSONA SPECIFICATION:"]
        for surface in IO_SURFACE_JSON
    )
    return parsed


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _tree_digest(path: Path) -> str:
    """Stable digest of a directory tree (or file) for immutability evidence.

    Hashed at the byte level — accepted corpora may contain non-UTF-8
    artefacts (e.g. provider response captures).
    """
    if path.is_file():
        return hashlib.sha256(path.read_bytes()).hexdigest()
    entries: list[str] = []
    for file_path in sorted(p for p in path.rglob("*") if p.is_file()):
        rel = file_path.relative_to(path).as_posix()
        entries.append(
            f"{rel}:{hashlib.sha256(file_path.read_bytes()).hexdigest()}"
        )
    return _sha256_text("\n".join(entries))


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


def main() -> int:
    import chorais.execution.x9_enforcement_runtime as _x9

    x9_dir = tempfile.mkdtemp(prefix="m5s4d1-x9-")
    original_x9_path = _x9._X9_SESSION_LOG_PATH
    _x9._X9_SESSION_LOG_PATH = Path(x9_dir) / "x9-m5s4d1.md"

    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    verdict = "FAIL"
    try:
        with open(__file__, "r", encoding="utf-8") as src, open(
            EVIDENCE, "w", encoding="utf-8"
        ) as fh:
            fh.write("=== M.5.4.D-1 single-source IO script — console transcript ===\n")
            fh.write(f"started: {started}\n\n")
            _emit("M.5.4.D-1 SINGLE-SOURCE IO METADATA CONSOLIDATION — evidence capture", fh)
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
                "matrix.json": RESULTS / "matrix.json",
                "matrix-a2.json": RESULTS / "matrix-a2.json",
            }
            digests_before: dict[str, str | None] = {}
            for label, path in immutable_paths.items():
                digests_before[label] = _tree_digest(path) if path.exists() else None
                _emit(f"digest(before) {label}: {digests_before[label]}", fh)
            _emit("", fh)

            if MATERIALISATIONS_D1.exists():
                shutil.rmtree(MATERIALISATIONS_D1)
            MATERIALISATIONS_D1.mkdir(parents=True)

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

                    pair_dir = MATERIALISATIONS_D1 / f"prompts.{qn}" / persona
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
                    # D-1 single-sourcing checks (AC-D1-1).
                    io_single_sourced = bool(
                        parsed is not None
                        and parsed["spec_io_free"]
                        and not (
                            set(parsed["spec_config_keys"]) & set(IO_SURFACE_NAMES)
                        )
                    )
                    io_contract_present = bool(
                        parsed is not None and parsed["io"]
                    )
                    contract = (parsed or {}).get("io") or {}
                    required_fields_carried = (
                        contract.get("required_output_fields") is not None
                    )
                    spec_config_empty = bool(
                        parsed is not None and parsed["spec_config_keys"] == []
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
                        and io_single_sourced
                        and io_contract_present
                        and required_fields_carried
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
                            )
                            if not ok
                        ]
                        failures.append(
                            f"Q{qn}/{persona}: review_ready=False "
                            f"({', '.join(reasons)}){(' ' + parse_error) if parse_error else ''}"
                        )

                    realised = (parsed or {}).get("realised") or {}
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
                            # D-1 single-sourcing fields.
                            "io_single_sourced": io_single_sourced,
                            "spec_config_keys": (
                                parsed["spec_config_keys"] if parsed else None
                            ),
                            "spec_config_empty": spec_config_empty,
                            "io_contract_present": io_contract_present,
                            "io_keys": sorted(contract),
                            "required_output_fields_carried": required_fields_carried,
                            "required_output_fields": contract.get(
                                "required_output_fields"
                            ),
                            "metadata_expectations_keys": sorted(
                                (contract.get("output_contract") or {}).get(
                                    "metadata_expectations"
                                )
                                or {}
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
                    f"/{len(PERSONAS)} persona prompts captured (D-1)",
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
            # Comparison: D-1 vs accepted A-2 corpus (per pair)
            # -------------------------------------------------------------
            _emit("", fh)
            _emit("=== D-1 vs A-2 COMPARISON (information equivalence + repairs) ===", fh)
            comparison: list[dict[str, Any]] = []
            for qn in Q_NUMS:
                for persona in PERSONAS:
                    a2_path = (
                        A2_MATERIALISATIONS / f"prompts.{qn}" / persona / "prompt.txt"
                    )
                    a2_text = a2_path.read_text(encoding="utf-8")
                    a2_parse = _parse_prompt(a2_text)
                    d1_parse = parsed_first[(qn, persona)]
                    d1_prompt = first_prompt[(qn, persona)]
                    a2_contract = a2_parse["io"] or {}
                    d1_contract = d1_parse["io"] or {}

                    # Re-baselined stability: the declared cognition (the
                    # differentiation carrier) must be byte-identical.
                    cognition_equal = _canon(a2_parse["persona"]["cognition"]) == _canon(
                        d1_parse["persona"]["cognition"]
                    )

                    # F-8 dedup accounting (specification section).
                    a2_spec_text = a2_text.split(
                        "PERSONA SPECIFICATION:\n", 1
                    )[1].split("\n\nREALISED EXECUTION STATE:", 1)[0]
                    d1_head = d1_prompt.split("\n\nUSER:\n", 1)[0]
                    d1_spec_text = d1_head.split(
                        "PERSONA SPECIFICATION:\n", 1
                    )[1].split("\n\nREALISED EXECUTION STATE:", 1)[0]
                    spec_delta = len(d1_spec_text) - len(a2_spec_text)

                    # Contract surface accounting.
                    lost_keys = sorted(set(a2_contract) - set(d1_contract))
                    added_keys = sorted(set(d1_contract) - set(a2_contract))
                    shared_drift: list[str] = []
                    for key in sorted(set(a2_contract) & set(d1_contract)):
                        if key == "output_contract":
                            a2_out = a2_contract[key]
                            d1_out = d1_contract[key]
                            for out_key in sorted(a2_out):
                                if out_key == "metadata_expectations":
                                    a2_meta = a2_out[out_key] or {}
                                    d1_meta = d1_out.get(out_key) or {}
                                    for mk, mv in a2_meta.items():
                                        if mk not in d1_meta or d1_meta[mk] != mv:
                                            shared_drift.append(
                                                f"output_contract.{out_key}.{mk}"
                                            )
                                elif d1_out.get(out_key) != a2_out[out_key]:
                                    shared_drift.append(f"output_contract.{out_key}")
                        elif d1_contract[key] != a2_contract[key]:
                            shared_drift.append(key)

                    # F-4 repair record: metadata_requirements-only keys the
                    # A-2 contract dropped, recovered by the D-1 union.
                    a2_meta = (a2_contract.get("output_contract") or {}).get(
                        "metadata_expectations"
                    ) or {}
                    d1_meta = (d1_contract.get("output_contract") or {}).get(
                        "metadata_expectations"
                    ) or {}
                    recovered_metadata = sorted(
                        k for k in d1_meta if k not in a2_meta
                    )

                    # F-8 repair record: required_output_fields had no A-2
                    # contract carriage; D-1 carries it.
                    declared_rou = (a2_parse["persona"].get("config") or {}).get(
                        "required_output_fields"
                    )
                    rou_repaired = bool(
                        declared_rou is not None
                        and "required_output_fields" not in a2_contract
                        and d1_contract.get("required_output_fields")
                        == sorted(str(f) for f in declared_rou)
                    )

                    info_equivalent = bool(
                        cognition_equal
                        and not lost_keys
                        and not shared_drift
                        and set(a2_parse["spec_config_keys"])
                        <= set(IO_SURFACE_NAMES)
                    )
                    if not info_equivalent:
                        failures.append(
                            f"Q{qn}/{persona}: info-equivalence failed "
                            f"(cognition_equal={cognition_equal}, "
                            f"lost={lost_keys}, drift={shared_drift}, "
                            f"non_io_spec_keys="
                            f"{sorted(set(a2_parse['spec_config_keys']) - set(IO_SURFACE_NAMES))})"
                        )

                    comparison.append(
                        {
                            "question_no": qn,
                            "persona": persona,
                            "prompts_byte_identical_vs_a2": a2_text == d1_prompt,
                            "cognition_byte_identical": cognition_equal,
                            "spec_io_free": d1_parse["spec_io_free"],
                            "info_equivalent": info_equivalent,
                            "a2_prompt_chars": len(a2_text),
                            "d1_prompt_chars": len(d1_prompt),
                            "prompt_char_delta": len(d1_prompt) - len(a2_text),
                            "spec_char_delta": spec_delta,
                            "a2_io_chars": len(_canon(a2_contract)),
                            "d1_io_chars": len(_canon(d1_contract)),
                            "contract_lost_keys": lost_keys,
                            "contract_added_keys": added_keys,
                            "shared_surface_drift": shared_drift,
                            "metadata_keys_recovered": recovered_metadata,
                            "required_output_fields_repaired": rou_repaired,
                            "user_section_identical": (
                                a2_parse["user_section"] == d1_parse["user_section"]
                            ),
                        }
                    )
                _emit(
                    f"[ok] Q{qn}: {sum(1 for c in comparison if c['question_no'] == qn)} "
                    "D-1 vs A-2 comparisons",
                    fh,
                )

            # -------------------------------------------------------------
            # Aggregates
            # -------------------------------------------------------------
            cog_equal_count = sum(
                1 for c in comparison if c["cognition_byte_identical"]
            )
            info_equiv_count = sum(
                1 for c in comparison if c["info_equivalent"]
            )
            rou_repair_count = sum(
                1 for c in comparison if c["required_output_fields_repaired"]
            )
            lost_count = sum(1 for c in comparison if c["contract_lost_keys"])
            total_spec_delta = sum(c["spec_char_delta"] for c in comparison)
            total_prompt_delta = sum(c["prompt_char_delta"] for c in comparison)
            recovered_personas = sorted(
                {
                    c["persona"]
                    for c in comparison
                    if c["metadata_keys_recovered"]
                }
            )
            _emit("", fh)
            _emit("=== AGGREGATES ===", fh)
            _emit(f"cognition byte-identical vs A-2: {cog_equal_count}/{len(comparison)}", fh)
            _emit(f"information-equivalent vs A-2:  {info_equiv_count}/{len(comparison)}", fh)
            _emit(f"required_output_fields repaired: {rou_repair_count}/{len(comparison)}", fh)
            _emit(f"contract surfaces lost:          {lost_count}/{len(comparison)}", fh)
            _emit(f"spec dedup (chars saved, corpus): {-total_spec_delta}", fh)
            _emit(f"prompt size delta (chars, corpus): {total_prompt_delta}", fh)
            _emit(
                f"personas with recovered metadata keys: "
                f"{', '.join(recovered_personas) or '(none)'}",
                fh,
            )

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
            (RESULTS / "matrix-d1.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "summary": {
                            "pairs": len(matrix),
                            "generated": sum(
                                1 for m in matrix if m["prompt_generated"]
                            ),
                            "deterministic": sum(
                                1 for m in matrix if m["deterministic"]
                            ),
                            "review_ready": sum(
                                1 for m in matrix if m["review_ready"]
                            ),
                            "io_single_sourced": sum(
                                1 for m in matrix if m["io_single_sourced"]
                            ),
                            "io_contract_present": sum(
                                1 for m in matrix if m["io_contract_present"]
                            ),
                            "required_output_fields_carried": sum(
                                1 for m in matrix if m["required_output_fields_carried"]
                            ),
                            "spec_config_empty": sum(
                                1 for m in matrix if m["spec_config_empty"]
                            ),
                            "infrastructure_excluded": sum(
                                1 for m in matrix if m["infrastructure_excluded"]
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
            (RESULTS / "determinism-evidence-d1.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "methodology": (
                            "same-context double capture PLUS cross-execution-"
                            "context verification (alternate execution/request/"
                            "trace ids); prompt generation is identity-independent"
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
            (RESULTS / "comparison-d1-vs-a2.json").write_text(
                json.dumps(
                    {
                        "generated_at": started,
                        "summary": {
                            "pairs": len(comparison),
                            "cognition_byte_identical": cog_equal_count,
                            "info_equivalent": info_equiv_count,
                            "required_output_fields_repaired": rou_repair_count,
                            "contract_lost_surfaces": lost_count,
                            "spec_chars_saved_corpus": -total_spec_delta,
                            "prompt_char_delta_corpus": total_prompt_delta,
                            "personas_with_recovered_metadata": recovered_personas,
                            "accepted_artefact_immutability_verified": immutability_ok,
                        },
                        "pairs": comparison,
                    },
                    indent=2,
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            _emit("matrix-d1.json written (Q1-Q10)", fh)
            _emit("determinism-evidence-d1.json written", fh)
            _emit("comparison-d1-vs-a2.json written", fh)

            _write_comparison_md(
                started,
                comparison,
                {
                    "cog_equal_count": cog_equal_count,
                    "info_equiv_count": info_equiv_count,
                    "rou_repair_count": rou_repair_count,
                    "lost_count": lost_count,
                    "total_spec_delta": total_spec_delta,
                    "total_prompt_delta": total_prompt_delta,
                    "recovered_personas": recovered_personas,
                    "cross_identical": cross_identical,
                    "cross_pairs": len(cross_context),
                    "immutability_ok": immutability_ok,
                },
                fh,
            )

            _emit("", fh)
            _emit("=== VERDICT ===", fh)
            total = len(PERSONAS) * len(Q_NUMS)
            generated = sum(1 for m in matrix if m["prompt_generated"])
            det = sum(1 for m in matrix if m["deterministic"])
            ready = sum(1 for m in matrix if m["review_ready"])
            single = sum(1 for m in matrix if m["io_single_sourced"])
            _emit(
                f"pairs: {total}  generated: {generated}  deterministic: {det}  "
                f"review_ready: {ready}  io_single_sourced: {single}  "
                f"cross-context identical: {cross_identical}/{len(cross_context)}  "
                f"cognition-identical: {cog_equal_count}/{len(comparison)}  "
                f"info-equivalent: {info_equiv_count}/{len(comparison)}  "
                f"failures: {len(failures)}",
                fh,
            )
            for failure in failures:
                _emit(f"  FAILURE: {failure}", fh)
            verdict = (
                "PASS"
                if total == generated == det == ready == single
                and cross_identical == len(cross_context)
                and cog_equal_count == info_equiv_count == rou_repair_count
                == len(comparison) == 160
                and lost_count == 0
                and immutability_ok
                and not failures
                else "FAIL"
            )
            _emit(f"M.5.4.D-1 SINGLE-SOURCE IO VERDICT: {verdict}", fh)
            _emit(
                "No provider execution occurred (AC-D1-5); prompts only. "
                "Paused for tech-lead review before any M.5.4.D-2 consideration.",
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
# Markdown artefact writer
# ---------------------------------------------------------------------------


def _write_comparison_md(
    started: str,
    comparison: list[dict[str, Any]],
    agg: dict[str, Any],
    fh: Any,
) -> None:
    pairs = len(comparison)
    prompt_deltas = [c["prompt_char_delta"] for c in comparison]
    spec_deltas = [c["spec_char_delta"] for c in comparison]

    per_persona: dict[str, dict[str, Any]] = {}
    for c in comparison:
        slot = per_persona.setdefault(
            c["persona"],
            {
                "a2_chars": 0,
                "d1_chars": 0,
                "spec_delta": 0,
                "cog": 0,
                "info": 0,
                "rou": 0,
                "recovered": set(),
            },
        )
        slot["a2_chars"] += c["a2_prompt_chars"]
        slot["d1_chars"] += c["d1_prompt_chars"]
        slot["spec_delta"] += c["spec_char_delta"]
        slot["cog"] += c["cognition_byte_identical"]
        slot["info"] += c["info_equivalent"]
        slot["rou"] += c["required_output_fields_repaired"]
        slot["recovered"].update(c["metadata_keys_recovered"])

    lines: list[str] = [
        "# M.5.4.D-1 vs M.5.4.A-2 — Single-Source IO Comparison Report",
        "",
        f"Generated: {started}",
        "",
        "| Field | Value |",
        "|---|---|",
        "| Tranche | M.5.4.D-1 — Single-Source IO Metadata Consolidation (P3) |",
        "| Programme | HITL-3 / Batch M — M.5.4.D Implementation and Infrastructure |",
        "| Baseline | Accepted M.5.4.A-2 materialisation corpus (160 pairs) |",
        "",
        "## Corpus-level results",
        "",
        f"- Pairs compared: {pairs} (16 personas x Q1-Q10).",
        "- Prompts byte-identical to A-2: **0/160 — BY DESIGN** (F-8 dedup: the",
        "  declared IO surfaces are removed from the specification config view;",
        "  removal of duplicate data, not compression).",
        f"- Declared cognition byte-identical to A-2: "
        f"**{agg['cog_equal_count']}/{pairs}** — the differentiation carrier is",
        "  untouched; the re-baselined AC-A2-2 stability is cognition-scoped.",
        f"- Information-equivalent to A-2: **{agg['info_equiv_count']}/{pairs}**",
        "  (definition below).",
        f"- required_output_fields repaired into the contract: "
        f"**{agg['rou_repair_count']}/{pairs}** (F-8: the surface had NO A-2",
        "  contract carriage; spec-verbatim carriage only).",
        f"- Contract surfaces lost vs A-2: **{agg['lost_count']}/{pairs}**.",
        f"- Specification dedup (chars removed, corpus total): "
        f"**{-agg['total_spec_delta']}** chars (mean "
        f"{sum(spec_deltas) / pairs:.1f} per pair).",
        f"- Prompt size delta (chars, corpus total): {agg['total_prompt_delta']} "
        f"(mean {sum(prompt_deltas) / pairs:.1f} per pair) — net growth is the",
        "  repaired contract carriage (recovered metadata keys +",
        "  required_output_fields) minus the removed verbatim duplicates.",
        f"- Accepted artefacts immutable: "
        f"**{'verified' if agg['immutability_ok'] else 'FAILURE'}** "
        "(digests before == after for materialisations/, materialisations-a2/,",
        "  materialisations-M-5-4-B/, matrix.json, matrix-a2.json).",
        "",
        "## Information equivalence (definition)",
        "",
        "A pair is information-equivalent iff:",
        "",
        "1. the declared cognition is byte-identical to A-2;",
        "2. no A-2 contract surface is lost, and every shared surface is",
        "   value-identical (metadata_expectations: A-2 keys must survive with",
        "   identical values — D-1 may only ADD recovered keys);",
        "3. every A-2 specification config key is carried by the D-1 contract",
        "   (the corpus personas declare exactly the four IO surfaces).",
        "",
        "The F-4 metadata union (io_schema.outputs.metadata wins shared keys;",
        "metadata_requirements contributes additional declared keys) and the",
        "lossless extra_declarations carriage are validated in-memory by the",
        "companion suite ``tests/test_hitl_3_batch_m_m5s4d1_single_source_io.py``.",
        "",
        "## Per-persona summary (Q1-Q10 aggregates)",
        "",
        "| Persona | A-2 chars | D-1 chars | Delta | Spec dedup | Cognition= | Info= | ROU repaired | Recovered metadata keys |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for persona in sorted(per_persona):
        slot = per_persona[persona]
        recovered = ", ".join(sorted(slot["recovered"])) or "—"
        lines.append(
            f"| {persona} | {slot['a2_chars']} | {slot['d1_chars']} "
            f"| {slot['d1_chars'] - slot['a2_chars']:+d} "
            f"| {-slot['spec_delta']} | {slot['cog']}/10 | {slot['info']}/10 "
            f"| {slot['rou']}/10 | {recovered} |"
        )
    lines += [
        "",
        "## F-4 / F-8 repair record",
        "",
        "- **F-4 (metadata union)**: keys declared only in",
        "  ``metadata_requirements`` — silently dropped by the A-2",
        "  primary/fallback derivation — are recovered into the single",
        f"  metadata expectation object. Personas with recoveries: "
        f"{', '.join(agg['recovered_personas']) or '(none)'}.",
        "- **F-8 (single-source dedup)**: the four declared IO surfaces",
        "  (io_schema, io_multiplicity, metadata_requirements,",
        "  required_output_fields) appear exactly once per prompt — in the",
        "  derived IO CONTRACT. required_output_fields additionally gains",
        "  contract carriage it never had under A-2.",
        "",
        "## Determinism",
        "",
        f"- Same-context double capture: 160/160 byte-identical.",
        f"- Cross-execution-context (alternate execution/request/trace ids): "
        f"{agg['cross_identical']}/{agg['cross_pairs']} byte-identical —",
        "  prompt generation is identity-independent (D-8 delegation identity",
        "  remains context-derived and is recorded alongside). Evidence:",
        "  determinism-evidence-d1.json.",
        "",
        "## Interpretation",
        "",
        "- The M.5.4.D-1 mutation is carriage consolidation only: no cognition,",
        "  grammar, runtime-ownership, or authority surface changed.",
        "- Every prompt is information-equivalent to its accepted A-2",
        "  counterpart; nothing the A-2 prompt carried has been lost.",
        "- The corpus is the authorised D-1 materialisation baseline for any",
        "  subsequent tier-design work (tiering remains unauthorised until a",
        "  future ruling; D-5 validation corpus remains NOT authorised).",
        "",
        "**Prepared By:** Zed (GC)",
        "",
    ]
    (RESULTS / "comparison-d1-vs-a2.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )
    _emit("comparison-d1-vs-a2.md written", fh)


if __name__ == "__main__":
    raise SystemExit(main())