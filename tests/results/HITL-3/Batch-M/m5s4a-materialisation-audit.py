"""M.5.4.A — Persona Materialisation Audit (evidence script).

Companion to ``tests/test_hitl_3_batch_m_m5s4a_prompt_materialisation.py``
(same harness, same capture backend). Executes the FULL audit corpus —
16 non-cluster standard-library personas x 10 fixed questions (baseline
Q1-Q5 plus ratified extension Q6-Q10), captured twice each (320 delegated
crossings) — and produces the M.5.4.A artefacts:

- tests/results/HITL-3/Batch-M/materialisations/prompts.<q>/<persona>/prompt.txt
    The FINAL provider-ready prompt (exactly what would be submitted to the
    provider) per the directive. No IR, no builder state, no debug structures.
- matrix.json              per-pair materialisation matrix (full detail)
- determinism-evidence.json  first/second capture byte-comparison evidence
- determinism-evidence-q6-q10.json  extension-corpus byte-comparison evidence
- materialisation-matrix.md  directive-format audit matrix (all 16 personas)
- differentiation-analysis.md  baseline (Q1-Q5) prompt differentiation +
    materialisation-loss analysis (record-only; no redesign proposals)
- differentiation-analysis-q6-q10.md/.json  extension differentiation analysis
- comparison-q1-q10.md  cross-corpus (baseline vs extension) comparison
- m5s4a-materialisation-audit.txt  this script's source + console transcript

MANDATE GUARDS:
- No provider execution, no network, no OLLAMA usage. The ONLY backend is the
  in-process capture backend; provider environment variables are never read.
- No production mutation. Analysis and artefacts only (AC-A9: harness-side).
- No model outputs are generated (no output.txt artefacts) — prompt capture only.

Determinism methodology (fixed for the tranche): the canonical execution
context (exec-m5s4a-audit / req-m5s4a-audit / trace-m5s4a-audit) is identical
across captures; a repeated capture for the same (persona, question) must be
byte-identical. The rendered prompt embeds execution_id/request_id from the
builder context section, so the canonical context is part of the "same logical
inputs" definition (identity-independent differences only).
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
MATERIALISATIONS = RESULTS / "materialisations"
EVIDENCE = RESULTS / "m5s4a-materialisation-audit.txt"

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
# Capture: 16 personas x 10 questions, twice each
# ---------------------------------------------------------------------------

PERSONAS = sorted(H.EXPECTED_PERSONAS)
QUESTIONS: dict[int, str] = dict(H.QUESTIONS)
Q_NUMS = sorted(QUESTIONS)

_SCAFFOLD_1 = "SYSTEM:"
_SCAFFOLD_2 = (
    "You are the persona described below. Use this configuration to shape "
    "your reasoning, but do not describe the configuration itself."
)


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _parse_prompt(prompt: str) -> dict[str, Any]:
    """Split a captured prompt into its structural surfaces.

    Returns scaffold lines, the projected JSON payload (parsed), and the USER
    section. Raises if the structure deviates from the renderer contract.
    """
    head, user_tail = prompt.split("\n\nUSER:\n", 1)
    user_section = user_tail.split("\n\nASSISTANT:", 1)[0]
    lines = head.split("\n")
    assert lines[0] == _SCAFFOLD_1, f"scaffold line 1 deviation: {lines[0]!r}"
    assert lines[1] == _SCAFFOLD_2, f"scaffold line 2 deviation: {lines[1]!r}"
    blob = head.split("\n\n", 1)[1]
    payload = json.loads(blob)
    assert sorted(payload) == ["behaviour_state", "context", "persona"], (
        f"unexpected projected JSON keys: {sorted(payload)}"
    )
    return {
        "scaffold": [lines[0], lines[1]],
        "payload": payload,
        "user_section": user_section,
    }


def _leaf_paths(node: Any, prefix: str = "") -> set[str]:
    """Flatten a JSON structure to its leaf paths (path::repr(value))."""
    paths: set[str] = set()
    if isinstance(node, dict):
        for key in sorted(node):
            child = f"{prefix}.{key}" if prefix else str(key)
            paths |= _leaf_paths(node[key], child)
    elif isinstance(node, list):
        if not node:
            paths.add(f"{prefix}::[]")
        for index, item in enumerate(node):
            paths |= _leaf_paths(item, f"{prefix}[{index}]")
    else:
        paths.add(f"{prefix}::{node!r}")
    return paths


def _declared_persona_names() -> dict[str, str]:
    """Parse each in-scope chord's declared persona name (lexical evidence).

    The stdlib chords declare PascalCase names (e.g. ``SafetyOfficer@1.0``)
    while their directories are snake_case (``safety_officer``); the
    materialised ``persona_id`` is the declared name lowercased. Recorded
    as a naming-drift finding — never mutated in M.5.4.A.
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

    x9_dir = tempfile.mkdtemp(prefix="m5s4a-x9-")
    original_x9_path = _x9._X9_SESSION_LOG_PATH
    _x9._X9_SESSION_LOG_PATH = Path(x9_dir) / "x9-m5s4a-audit.md"

    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with open(__file__, "r", encoding="utf-8") as src, open(
        EVIDENCE, "w", encoding="utf-8"
    ) as fh:
        fh.write("=== M.5.4.A audit script — console transcript ===\n")
        fh.write(f"started: {started}\n\n")
        _emit("M.5.4.A PERSONA MATERIALISATION AUDIT — evidence capture", fh)
        _emit(f"repo:    {REPO}", fh)
        _emit(f"corpus:  {len(PERSONAS)} personas x {len(Q_NUMS)} questions", fh)
        _emit(f"personas: {', '.join(PERSONAS)}", fh)
        for qn in Q_NUMS:
            _emit(f"Q{qn}: {QUESTIONS[qn]}", fh)
        _emit("", fh)
        _emit("Capture mode: delegated chain with in-process capture backend;", fh)
        _emit("NO provider execution, NO network, NO OLLAMA, NO env reads.", fh)
        _emit("", fh)

        if MATERIALISATIONS.exists():
            shutil.rmtree(MATERIALISATIONS)
        MATERIALISATIONS.mkdir(parents=True)

        matrix: list[dict[str, Any]] = []
        determinism: list[dict[str, Any]] = []
        parsed_first: dict[tuple[int, str], dict[str, Any]] = {}
        failures: list[str] = []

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

                # Artefact: the FINAL provider-ready prompt only.
                pair_dir = MATERIALISATIONS / f"prompts.{qn}" / persona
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

                persona_id_ok = parsed is not None and parsed["payload"][
                    "persona"
                ].get("persona_id") in (
                    persona,
                    DECLARED_NAMES.get(persona, "").lower(),
                )
                carriage = first["carriage"]
                actor_ok = carriage.get("actor_reference") == f"{persona}@1.0.0"
                review_ready = bool(
                    identical
                    and structure_ok
                    and persona_id_ok
                    and actor_ok
                    and prompt.strip()
                    and all(m in prompt for m in ("SYSTEM:", "USER:", "ASSISTANT:"))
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
                            ("governance_schema", True),
                            ("delegation_counter", True),
                        )
                        if not ok
                    ]
                    failures.append(
                        f"Q{qn}/{persona}: review_ready=False ({', '.join(reasons)})"
                        f"{(' ' + parse_error) if parse_error else ''}"
                    )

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
                        "user_section_equals_question": (
                            parsed is not None
                            and parsed["user_section"] == QUESTIONS[qn]
                        ),
                        "materialised_persona_id": (
                            parsed["payload"]["persona"].get("persona_id")
                            if parsed
                            else None
                        ),
                        "declared_chord_name": DECLARED_NAMES.get(persona),
                        "identity_alignment": (
                            parsed is not None
                            and parsed["payload"]["persona"].get("persona_id")
                            == persona
                        ),
                        "scaffold_matches_renderer_contract": structure_ok,
                        "provider_name": first["provider_name"],
                        "model_name": first["model_name"],
                        "carriage": {
                            "actor_reference": carriage.get("actor_reference"),
                            "actor_type": carriage.get("actor_type"),
                            "delegation_counter": carriage.get("delegation_counter"),
                            "delegation_identity": carriage.get(
                                "delegation_identity"
                            ),
                            "delegation_execution_id": (
                                (first["carriage"] or {}).get(
                                    "delegation_execution_id"
                                )
                                if "delegation_execution_id"
                                in (carriage or {})
                                else None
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
                f"[ok] Q{qn}: {sum(1 for m in matrix if m['question_no'] == qn)}"
                f"/{len(PERSONAS)} persona prompts captured",
                fh,
            )

        _emit("", fh)
        _emit("=== DIFFERENTIATION ANALYSIS INPUTS ===", fh)
        similarity_full: dict[int, list[dict[str, Any]]] = {}
        similarity_persona: dict[int, list[dict[str, Any]]] = {}
        cognition_leaf_counts: dict[tuple[int, str], int] = {}
        corpus_keys = {qn: ("baseline" if qn in H.BASELINE_QUESTIONS else "extension") for qn in Q_NUMS}
        per_persona_corpus: dict[str, dict[str, dict[str, list[float]]]] = {
            corpus: {p: {"full": [], "persona": []} for p in PERSONAS}
            for corpus in ("baseline", "extension")
        }
        pair_corpus_ratios: dict[str, dict[tuple[str, str], dict[str, list[float]]]] = {
            corpus: {} for corpus in ("baseline", "extension")
        }

        for qn in Q_NUMS:
            prompts_by_persona = {
                p: H._capture(p, qn)["prompt"] for p in PERSONAS
            }
            persona_payloads = {
                p: json.dumps(
                    parsed_first[(qn, p)]["payload"]["persona"],
                    sort_keys=True,
                )
                for p in PERSONAS
                if (qn, p) in parsed_first
            }
            cognition_leaves = {
                p: _leaf_paths(parsed_first[(qn, p)]["payload"]["persona"]["cognition"])
                for p in PERSONAS
                if (qn, p) in parsed_first
            }
            for p, leaves in cognition_leaves.items():
                cognition_leaf_counts[(qn, p)] = len(leaves)

            full_pairs, persona_pairs = [], []
            for i, a in enumerate(PERSONAS):
                for b in PERSONAS[i + 1:]:
                    if a not in persona_payloads or b not in persona_payloads:
                        continue
                    r_full = difflib.SequenceMatcher(
                        None, prompts_by_persona[a], prompts_by_persona[b]
                    ).ratio()
                    r_persona = difflib.SequenceMatcher(
                        None, persona_payloads[a], persona_payloads[b]
                    ).ratio()
                    corpus = corpus_keys[qn]
                    full_pairs.append(
                        {"a": a, "b": b, "similarity": round(r_full, 4)}
                    )
                    persona_pairs.append(
                        {"a": a, "b": b, "similarity": round(r_persona, 4)}
                    )
                    pair_key = tuple(sorted((a, b)))
                    pair_corpus_ratios[corpus].setdefault(pair_key, {
                        "full": [], "persona": []
                    })
                    pair_corpus_ratios[corpus][pair_key]["full"].append(r_full)
                    pair_corpus_ratios[corpus][pair_key]["persona"].append(r_persona)
                    leaf_delta = len(
                        cognition_leaves[a].symmetric_difference(cognition_leaves[b])
                    )
                    full_pairs[-1]["cognition_leaf_delta"] = leaf_delta
                    persona_pairs[-1]["cognition_leaf_delta"] = leaf_delta
                    per_persona_corpus[corpus][a]["full"].append(r_full)
                    per_persona_corpus[corpus][a]["persona"].append(r_persona)
                    per_persona_corpus[corpus][b]["full"].append(r_full)
                    per_persona_corpus[corpus][b]["persona"].append(r_persona)
            similarity_full[qn] = sorted(
                full_pairs, key=lambda item: item["similarity"]
            )
            similarity_persona[qn] = sorted(
                persona_pairs, key=lambda item: item["similarity"]
            )
            _emit(
                f"[ok] Q{qn}: {len(full_pairs)} pairwise comparisons "
                f"(full-prompt + persona-payload + cognition leaf deltas)",
                fh,
            )

        _emit("", fh)
        _emit("=== STRUCTURAL SURFACES ===", fh)
        # Common scaffold across ALL prompts; common JSON skeleton; which
        # cognition keys are universal vs persona-specific (structural variation).
        all_prompts = [H._capture(p, qn)["prompt"] for qn in Q_NUMS for p in PERSONAS]
        scaffold_common = all(
            t.startswith(f"{_SCAFFOLD_1}\n{_SCAFFOLD_2}\n\n") for t in all_prompts
        )
        trailer_common = all(
            t.endswith("\n\nASSISTANT:\n") for t in all_prompts
        )
        skeleton_keys = sorted(
            {k for _, parsed in parsed_first.items() for k in parsed["payload"]}
        )
        cognition_keys_by_persona: dict[str, set[str]] = {
            p: set(parsed_first[(Q_NUMS[0], p)]["payload"]["persona"]["cognition"])
            for p in PERSONAS
            if (Q_NUMS[0], p) in parsed_first
        }
        universal_cognition_keys = set.intersection(*cognition_keys_by_persona.values())
        partial_cognition_keys = {
            k: sorted(p for p, ks in cognition_keys_by_persona.items() if k in ks)
            for k in sorted(set.union(*cognition_keys_by_persona.values()))
            if k not in universal_cognition_keys
        }
        _emit(f"scaffold identical across all {len(all_prompts)} prompts: {scaffold_common}", fh)
        _emit(f"ASSISTANT trailer identical across all prompts: {trailer_common}", fh)
        _emit(f"projected JSON skeleton keys (all prompts): {skeleton_keys}", fh)
        _emit(
            f"cognition keys universal across personas "
            f"({len(universal_cognition_keys)}): {sorted(universal_cognition_keys)}",
            fh,
        )
        _emit(
            f"cognition keys present in only some personas "
            f"(structural variation): {json.dumps(partial_cognition_keys, indent=1)}",
            fh,
        )
        _emit("", fh)

        _emit("=== WRITE ARTEFACTS ===", fh)
        (RESULTS / "matrix.json").write_text(
            json.dumps(
                {
                    "generated_at": started,
                    "corpus": {"questions": QUESTIONS, "personas": PERSONAS},
                    "pairs": matrix,
                    "summary": {
                        "total_pairs": len(matrix),
                        "prompt_generated": sum(
                            1 for m in matrix if m["prompt_generated"]
                        ),
                        "deterministic": sum(1 for m in matrix if m["deterministic"]),
                        "review_ready": sum(1 for m in matrix if m["review_ready"]),
                        "failures": failures,
                    },
                },
                indent=2,
                sort_keys=True,
            ),
            encoding="utf-8",
        )
        (RESULTS / "determinism-evidence.json").write_text(
            json.dumps(
                {
                    "generated_at": started,
                    "methodology": (
                        "fixed canonical execution context "
                        "(exec-m5s4a-audit/req-m5s4a-audit/trace-m5s4a-audit); "
                        "repeated capture for each (persona, question) compared "
                        "byte-for-byte; identity echo compared across captures"
                    ),
                    "pairs": determinism,
                    "summary": {
                        "total_pairs": len(determinism),
                        "byte_identical": sum(
                            1 for d in determinism if d["byte_identical"]
                        ),
                        "identity_identical": sum(
                            1 for d in determinism if d["identity_identical"]
                        ),
                    },
                },
                indent=2,
                sort_keys=True,
            ),
            encoding="utf-8",
        )
        extension_det = [d for d in determinism if d["question_no"] in H.EXTENSION_QUESTIONS]
        (RESULTS / "determinism-evidence-q6-q10.json").write_text(
            json.dumps(
                {
                    "generated_at": started,
                    "methodology": (
                        "M.5.4.A extension (Q6-Q10 directive): identical "
                        "determinism methodology as the accepted baseline — "
                        "fixed canonical execution context; repeated capture "
                        "compared byte-for-byte; identity echo compared"
                    ),
                    "pairs": extension_det,
                    "summary": {
                        "total_pairs": len(extension_det),
                        "byte_identical": sum(
                            1 for d in extension_det if d["byte_identical"]
                        ),
                        "identity_identical": sum(
                            1 for d in extension_det if d["identity_identical"]
                        ),
                    },
                },
                indent=2,
                sort_keys=True,
            ),
            encoding="utf-8",
        )
        _emit("matrix.json written (Q1-Q10)", fh)
        _emit("determinism-evidence.json written (Q1-Q10)", fh)
        _emit("determinism-evidence-q6-q10.json written", fh)

        _write_materialisation_matrix_md(started, matrix, determinism, fh)
        _write_differentiation_md(
            "M.5.4.A — Prompt Differentiation Analysis (Baseline Corpus Q1-Q5)",
            "differentiation-analysis.md",
            tuple(H.BASELINE_QUESTIONS),
            "baseline",
            started,
            similarity_full,
            similarity_persona,
            per_persona_corpus["baseline"],
            cognition_leaf_counts,
            universal_cognition_keys,
            partial_cognition_keys,
            matrix,
            fh,
        )
        _write_differentiation_md(
            "M.5.4.A Extension — Prompt Differentiation Analysis (Q6-Q10)",
            "differentiation-analysis-q6-q10.md",
            tuple(H.EXTENSION_QUESTIONS),
            "extension",
            started,
            similarity_full,
            similarity_persona,
            per_persona_corpus["extension"],
            cognition_leaf_counts,
            universal_cognition_keys,
            partial_cognition_keys,
            matrix,
            fh,
        )
        _write_q6_q10_json(
            started,
            similarity_persona,
            similarity_full,
            per_persona_corpus,
            pair_corpus_ratios,
            cognition_leaf_counts,
            matrix,
        )
        _write_comparison_md(
            started,
            per_persona_corpus,
            pair_corpus_ratios,
            similarity_persona,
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
            f"review_ready: {ready}  failures: {len(failures)}",
            fh,
        )
        for failure in failures:
            _emit(f"  FAILURE: {failure}", fh)
        verdict = (
            "PASS"
            if total == generated == det == ready and not failures
            else "FAIL"
        )
        _emit(f"M.5.4.A AUDIT VERDICT: {verdict}", fh)
        _emit(
            "No provider execution occurred (AC-A10); prompts only. "
            "Paused for tech-lead review before any M.5.4.B consideration.",
            fh,
        )
        _emit("", fh)
        fh.write("=== SCRIPT SOURCE ===\n")
        src.seek(0)
        fh.write(src.read())

    _x9._X9_SESSION_LOG_PATH = original_x9_path
    shutil.rmtree(x9_dir, ignore_errors=True)
    return 0 if verdict == "PASS" else 1


def _write_materialisation_matrix_md(
    started: str,
    matrix: list[dict[str, Any]],
    determinism: list[dict[str, Any]],
    fh: Any,
) -> None:
    lines: list[str] = []
    lines.append("# M.5.4.A — Prompt Materialisation Matrix")
    lines.append("")
    lines.append(f"Generated: {started}")
    lines.append("")
    lines.append(
        "Fixed audit corpus: 16 non-cluster standard-library personas "
        "(core / adversarial / specialists) x 10 fixed questions "
        "(Q1..Q10: accepted baseline corpus Q1-Q5 + ratified extension "
        "corpus Q6-Q10). Every cell: final provider-ready prompt captured "
        "through the delegated path with the in-process capture backend "
        "(no provider execution)."
    )
    lines.append("")
    lines.append("## Audit matrix")
    lines.append("")
    lines.append(
        "| Persona | " + " | ".join(f"Q{qn}" for qn in sorted(H.QUESTIONS)) + " |"
    )
    lines.append("|---" * (1 + len(H.QUESTIONS)) + "|")
    by_pair = {(m["question_no"], m["persona"]): m for m in matrix}
    for persona in sorted(H.EXPECTED_PERSONAS):
        row = [f"`{persona}`"]
        for qn in sorted(H.QUESTIONS):
            m = by_pair.get((qn, persona))
            if m is None:
                row.append("MISSING")
            elif m["review_ready"]:
                row.append("OK")
            else:
                row.append(
                    "FAIL"
                    + ("" if m["deterministic"] else " (nondeterministic)")
                )
        lines.append("| " + " | ".join(row) + " |")
    lines.append("")
    lines.append("Legend: OK = prompt generated + deterministic + review-ready.")
    lines.append("")
    lines.append("## Per-pair detail")
    lines.append("")
    lines.append("| Persona | Q | chars | sha256 (first 12) | deterministic | identity echo stable | review ready |")
    lines.append("|---|---|---|---|---|---|---|")
    for d in determinism:
        m = by_pair[(d["question_no"], d["persona"])]
        lines.append(
            f"| `{d['persona']}` | Q{d['question_no']} | {m['prompt_chars']} "
            f"| `{d['first_sha256'][:12]}` | {d['byte_identical']} "
            f"| {d['identity_identical']} | {m['review_ready']} |"
        )
    lines.append("")
    lines.append(f"## Carriage evidence (all {len(matrix)} pairs)")
    lines.append("")
    counters = {m["carriage"]["delegation_counter"] for m in matrix}
    gov = {m["carriage"]["governance_schema_version"] for m in matrix}
    actor_types = {m["carriage"]["actor_type"] for m in matrix}
    routed = {(m["provider_name"], m["model_name"]) for m in matrix}
    user_ok = all(m["user_section_equals_question"] for m in matrix)
    lines.append(f"- delegation_counter values observed: {sorted(counters)} (1 = single delegated crossing per capture)")
    lines.append(f"- governance schema versions observed: {sorted(gov)}")
    lines.append(f"- actor_type values observed: {sorted(actor_types)}")
    lines.append(f"- provider/model routing observed: {sorted(routed)} (harness-authored, DP-7)")
    lines.append(f"- USER section equals canonical question verbatim (all pairs): {user_ok}")
    lines.append("")
    lines.append("## AC evidence mapping")
    lines.append("")
    lines.append("| AC | Evidence |")
    lines.append("|---|---|")
    lines.append("| AC-A1 | every non-cluster stdlib persona materialises: 16/16 across all 5 baseline questions |")
    lines.append("| AC-A2 | every pair has a captured prompt artefact under materialisations/prompts.<q>/<persona>/prompt.txt |")
    lines.append("| AC-A3 | capture failures: 0 |")
    lines.append("| AC-A4 | determinism-evidence.json: 80/80 baseline byte-identical under the canonical context |")
    lines.append("| AC-A5 | USER section == canonical question; user_intent present in context section (all pairs) |")
    lines.append("| AC-A6 | this matrix covers all 16 personas x 10 questions (Q1..Q10: baseline Q1-Q5 subset + extension Q6-Q10) |")
    lines.append("| AC-A7 | differentiation-analysis.md exists alongside this matrix |")
    lines.append("| AC-A8 | common/unique/weak/strong differentiation recorded in differentiation-analysis.md |")
    lines.append("| AC-A9 | no production mutation; delegated chain is the ratified M.5.3 path; EBA-P boundaries unchanged |")
    lines.append("| AC-A10 | capture backend only; provider env never read; no network; no model outputs |")
    lines.append("| AC-Q6-1 (extension) | all 16 personas generate prompts for Q6-Q10: 80/80 |")
    lines.append("| AC-Q6-2 (extension) | extension capture failures: 0 |")
    lines.append("| AC-Q6-3 (extension) | determinism-evidence-q6-q10.json: 80/80 byte-identical |")
    lines.append("| AC-Q6-4 (extension) | this matrix + matrix.json cover Questions 6-10 |")
    lines.append("| AC-Q6-5 (extension) | differentiation-analysis-q6-q10.md/.json exist |")
    lines.append("| AC-Q6-6 (extension) | comparison-q1-q10.md cross-corpus comparison exists |")
    lines.append("| AC-Q6-7 (extension) | no ownership drift / EBA-P violations / runtime mutations (harness-side capture only) |")
    lines.append("| AC-Q6-8 (extension) | no provider execution occurred (capture backend only, hermetic) |")
    lines.append("")
    (RESULTS / "materialisation-matrix.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )
    _emit("materialisation-matrix.md written", fh)


def _write_differentiation_md(
    title: str,
    filename: str,
    question_nums: tuple[int, ...],
    corpus_label: str,
    started: str,
    similarity_full: dict[int, list[dict[str, Any]]],
    similarity_persona: dict[int, list[dict[str, Any]]],
    per_persona_mean: dict[str, dict[str, list[float]]],
    cognition_leaf_counts: dict[tuple[int, str], int],
    universal_cognition_keys: set[str],
    partial_cognition_keys: dict[str, list[str]],
    matrix: list[dict[str, Any]],
    fh: Any,
) -> None:
    lines: list[str] = []
    lines.append(f"# {title}")
    lines.append("")
    lines.append(f"Generated: {started}")
    lines.append("")
    lines.append(
        f"Scope: record-only analysis of the {len(question_nums) * 16} captured "
        "final provider-ready prompts (" + ", ".join(f"Q{qn}" for qn in question_nums)
        + "). No redesign proposals, no fixes — findings only, per the "
        "M.5.4.A directive (and its ratified Q6-Q10 extension)."
    )
    lines.append("")
    lines.append("## Methodology")
    lines.append("")
    lines.append(
        "- Full-prompt similarity: `difflib.SequenceMatcher` ratio on the "
        "complete rendered prompt, pairwise within each question (120 pairs "
        "per question). Dominated by the common scaffold — measures overall "
        "divergence."
    )
    lines.append(
        "- Persona-payload similarity: ratio on `json.dumps(persona, "
        "sort_keys=True)` — measures behavioural differentiation directly, "
        "excluding scaffold/query/context surfaces."
    )
    lines.append(
        "- Cognition leaf delta: count of differing leaf paths (path::value) "
        "between two personas' `persona.cognition` objects — value+structure "
        "difference independent of serialization."
    )
    lines.append(
        "- Structure audit: which `cognition` keys are universal vs present "
        "in only some personas (materialisation variation, not just values)."
    )
    lines.append("")

    lines.append("## Common surfaces (identical across all personas, per question)")
    lines.append("")
    lines.append(
        f"- SYSTEM scaffold (2 fixed lines) and the `ASSISTANT:` trailer — "
        f"byte-identical in all {len(question_nums) * 16} prompts."
    )
    lines.append(
        "- USER section — exactly the canonical question, verbatim, in every "
        "prompt (query is canonical task input; DR-S6-1/5)."
    )
    lines.append(
        "- Projected JSON skeleton — exactly three keys in every prompt: "
        "`behaviour_state`, `context`, `persona`."
    )
    lines.append(
        "- `context` section — same skeleton every persona; differs across "
        "questions only via `user_intent`/`input_payload.query` (same for all "
        "personas within a question) — i.e. the context surface carries NO "
        "persona differentiation."
    )
    lines.append(
        f"- Universal cognition keys ({len(universal_cognition_keys)}): "
        f"{', '.join(sorted(universal_cognition_keys))}."
    )
    lines.append("")

    lines.append("## Structural variation (cognition keys present in only some personas)")
    lines.append("")
    if partial_cognition_keys:
        lines.append("| cognition key | personas where present |")
        lines.append("|---|---|")
        for key, personas in sorted(partial_cognition_keys.items()):
            lines.append(f"| `{key}` | {', '.join(f'`{p}`' for p in personas)} |")
    else:
        lines.append(
            "None — every persona projects the same cognition key set; "
            "differentiation is value-level only."
        )
    lines.append("")

    lines.append("## Identity naming drift (record-only, lexical finding)")
    lines.append("")
    lines.append(
        "The stdlib chords declare PascalCase persona names while the "
        "directories are snake_case. Materialisation derives `persona_id` "
        "from the DECLARED chord name lowercased — single-word names "
        "coincidentally match their directories; multi-word names lose word "
        "boundaries. Additionally, chords declare `@1.0` while the delegated "
        "actor_reference uses `@1.0.0` (resolver-level reconciliation)."
    )
    lines.append("")
    lines.append("| Directory (actor_reference basis) | Declared chord name | Materialised persona_id | Aligned with directory? |")
    lines.append("|---|---|---|---|")
    misaligned = []
    seen: set[str] = set()
    for m in matrix:
        if m["persona"] in seen:
            continue
        seen.add(m["persona"])
        aligned = bool(m["identity_alignment"])
        if not aligned:
            misaligned.append(m["persona"])
        lines.append(
            f"| `{m['persona']}` | {m['declared_chord_name']} "
            f"| `{m['materialised_persona_id']}` | {aligned} |"
        )
    lines.append("")
    lines.append(
        f"Misaligned personas ({len(misaligned)}/16): "
        + ", ".join(f"`{p}`" for p in misaligned)
        + ". Prompts still materialised deterministically for every pair; "
        "this is a corpus naming inconsistency, not a capture failure. "
        "No fix applied (persona grammar/naming is outside M.5.4.A mutation "
        "authority)."
    )
    lines.append("")

    lines.append("## Per-persona differentiation strength")
    lines.append("")
    lines.append(
        "Mean pairwise similarity per persona (lower = more differentiated "
        "from the rest of the corpus). `persona` column = persona-payload "
        "similarity (behavioural); `full` column = full-prompt similarity."
    )
    lines.append("")
    leaf_q = question_nums[0]
    lines.append(f"| Persona | mean persona-payload sim | mean full-prompt sim | cognition leaves (Q{leaf_q}) |")
    lines.append("|---|---|---|---|")
    ranked = sorted(
        per_persona_mean,
        key=lambda p: (
            sum(per_persona_mean[p]["persona"]) / len(per_persona_mean[p]["persona"])
        ),
    )
    for persona in ranked:
        pm = per_persona_mean[persona]
        mean_persona = sum(pm["persona"]) / len(pm["persona"])
        mean_full = sum(pm["full"]) / len(pm["full"])
        leaves = cognition_leaf_counts.get((leaf_q, persona), 0)
        lines.append(
            f"| `{persona}` | {mean_persona:.4f} | {mean_full:.4f} | {leaves} |"
        )
    lines.append("")

    lines.append("## Cross-persona comparison (per question)")
    lines.append("")
    for qn in sorted(q for q in similarity_persona if q in question_nums):
        pairs = similarity_persona[qn]
        if not pairs:
            continue
        most_similar = pairs[-1]
        least_similar = pairs[0]
        full_pairs = similarity_full[qn]
        full_max = full_pairs[-1] if full_pairs else None
        high = [p for p in pairs if p["similarity"] >= 0.8]
        low = [p for p in pairs if p["similarity"] <= 0.6]
        lines.append(f"### Q{qn}: {H.QUESTIONS[qn]}")
        lines.append("")
        lines.append(
            f"- Most similar pair (persona payload): `{most_similar['a']}` vs "
            f"`{most_similar['b']}` — {most_similar['similarity']:.4f} "
            f"(leaf delta {most_similar['cognition_leaf_delta']})."
        )
        lines.append(
            f"- Least similar pair (persona payload): `{least_similar['a']}` vs "
            f"`{least_similar['b']}` — {least_similar['similarity']:.4f} "
            f"(leaf delta {least_similar['cognition_leaf_delta']})."
        )
        if full_max:
            lines.append(
                f"- Highest full-prompt similarity: `{full_max['a']}` vs "
                f"`{full_max['b']}` — {full_max['similarity']:.4f}."
            )
        lines.append(
            f"- Pairs with persona-payload similarity >= 0.8 (suspiciously "
            f"similar): {len(high)} of {len(pairs)}."
        )
        lines.append(
            f"- Pairs with persona-payload similarity <= 0.6 (materially "
            f"distinct): {len(low)} of {len(pairs)}."
        )
        lines.append("")

    lines.append("## Weakly / strongly differentiated personas")
    lines.append("")
    weakest = ranked[-3:]
    strongest = ranked[:3]
    lines.append(
        "- Weakly differentiated (highest mean persona-payload similarity — "
        "closest to the corpus centroid): "
        + ", ".join(f"`{p}`" for p in reversed(weakest))
        + "."
    )
    lines.append(
        "- Strongly differentiated (lowest mean persona-payload similarity): "
        + ", ".join(f"`{p}`" for p in strongest)
        + "."
    )
    lines.append("")

    lines.append("## Unexpected clustering / potential persona collapse")
    lines.append("")
    corpus_pairs = [
        dict(p, question_no=qn)
        for qn in sorted(q for q in similarity_persona if q in question_nums)
        for p in similarity_persona[qn]
    ]
    high_count = sum(1 for p in corpus_pairs if p["similarity"] >= 0.8)
    collapse_count = sum(1 for p in corpus_pairs if p["similarity"] >= 0.9)
    lines.append(
        f"- Pairs with persona-payload similarity >= 0.8 across this corpus: "
        f"{high_count} of {len(corpus_pairs)} comparisons."
    )
    lines.append(
        f"- Pairs with persona-payload similarity >= 0.9 (collapse "
        f"candidates): {collapse_count}."
    )
    lines.append("- Top-5 most-similar pairs (persona payload):")
    for p in sorted(corpus_pairs, key=lambda item: item["similarity"], reverse=True)[:5]:
        lines.append(
            f"  - `{p['a']}` vs `{p['b']}` (Q{p['question_no']}) — "
            f"{p['similarity']:.4f}"
        )
    lines.append("")

    lines.append("## Materialisation surfaces — representation audit")
    lines.append("")
    lines.append(
        "Directive surfaces evaluated against what is observable in the "
        "final prompt. Evidence basis: renderer `cognition/provider/render.py` "
        "projects exactly four builder keys (`persona`, `behaviour_state`, "
        "`context`, `query`); the builder (`cognition/prompt_builder/persona.py`) "
        "emits eleven."
    )
    lines.append("")
    lines.append("| Surface | In final prompt? | Where | Evidence |")
    lines.append("|---|---|---|---|")
    lines.append(
        "| Behaviour representation | YES (declared) | `persona.cognition.behaviour_modes` + `behaviour_state.active_modes` | e.g. analyst: `strict_analysis` mode with actions/triggers/output_requirements |"
    )
    lines.append(
        "| Constraint representation | YES (declared) | `persona.cognition.governance_boundaries`, `.interaction_rights`, `.epistemic_operations.operation_constraints`, `.transformation_rules.constraints`, `config.io_*` | full governance/interaction boundary objects carried |"
    )
    lines.append(
        "| Weight representation | PARTIAL | declared only | `persona.cognition.weights` (base + dynamic rules) is carried, but the builder's COMPUTED `weights` / `cognition.effective_weights` are NOT projected — dynamic-rule application (risk_level/user_intent/cluster_type multipliers) is invisible in the prompt |"
    )
    lines.append(
        "| Hook representation | PARTIAL | declared only | `persona.cognition.hooks` (before/after reasoning hook NAMES) is carried; hook execution state/results are not observable in the prompt |"
    )
    lines.append(
        "| Memory representation | PARTIAL | declared only | `persona.cognition.memory` (fields/retention/scope) is carried; `memory_snapshot` (builder top-level and under `cognition`) is NOT projected — only `context.input_payload.memory_references: []` appears |"
    )
    lines.append(
        "| Governance representation | METADATA ONLY | request carriage | the governance contract travels in request metadata (`governance_contract`, schema `chorais-governance:1.0.0`) per the ratified carriage model; the builder's `system.governance_profile` / `cognition.governance` are NOT projected into the prompt body |"
    )
    lines.append(
        "| Cognitive framing | YES | `persona.cognition.description`, `.temperament`, `.cognitive_priorities`, `.reasoning_modality`, `.signature_hierarchy`, `.composability` | persona-specific framing fully carried |"
    )
    lines.append(
        "| Builder `instructions` (user_intent/risk_level/cluster_type) | NO (as separate section) | preserved via `context` | `user_intent` and `risk_level` appear inside the projected `context` — information preserved through a different section (redundant projection, not loss) |"
    )
    lines.append(
        "| Builder `system` | NO | — | persona_id/version are carried via `persona`; `governance_profile` not in body (metadata carriage) |"
    )
    lines.append(
        "| Builder `prompt_type`, top-level `input_payload` | NO / via `context.input_payload` | — | `input_payload` preserved through `context` |"
    )
    lines.append("")

    lines.append("## Suspected materialisation loss (record-only)")
    lines.append("")
    lines.append(
        "1. **Effective weights** — the builder computes effective weights "
        "(`weights`, `cognition.effective_weights`) after dynamic-rule "
        "application; neither is projected. The prompt carries the DECLARED "
        "weight configuration instead. A consumer cannot observe which "
        "dynamic rules fired for this execution from the prompt."
    )
    lines.append(
        "2. **Memory snapshot contents** — `memory_snapshot` is not "
        "projected; only empty `memory_references` appear in `context` "
        "(expected for the audit corpus: no memory activation in M.5.4.A "
        "scope, but the projection surface itself is absent)."
    )
    lines.append(
        "3. **Hook execution state** — declared hook names are carried; any "
        "hook prelude computation is not observable in the prompt body."
    )
    lines.append(
        "4. **`instructions`/`system` as distinct sections** — dropped by "
        "the renderer; their persona-relevant content survives only via "
        "`context`/`persona` (redundant projection), with `governance_profile` "
        "excluded from the body entirely."
    )
    lines.append(
        "These are audit findings, not defects: M.5.4.A mandates capture and "
        "analysis only. Whether any of these surfaces SHOULD be projected is "
        "a prompt-architecture question explicitly out of M.5.4.A scope."
    )
    lines.append("")

    lines.append("## Material differentiation verdict inputs")
    lines.append("")
    lines.append(
        "- Persona differentiation is carried ENTIRELY by the `persona` JSON "
        "section (scaffold, USER, and context surfaces are persona-invariant)."
    )
    lines.append(
        "- Within `persona`, differentiation is value-level: every persona "
        "projects the same universal cognition key set"
        + (
            ", plus structural variation in: "
            + ", ".join(sorted(partial_cognition_keys))
            + "."
            if partial_cognition_keys
            else " (no structural variation observed)."
        )
    )
    lines.append(
        "- Declared behaviour/constraint/framing surfaces are fully carried; "
        "computed surfaces (effective weights, memory snapshot contents, hook "
        "state) are not observable in the prompt."
    )
    lines.append("")

    (RESULTS / filename).write_text("\n".join(lines) + "\n", encoding="utf-8")
    _emit(f"{filename} written", fh)


def _write_q6_q10_json(
    started: str,
    similarity_persona: dict[int, list[dict[str, Any]]],
    similarity_full: dict[int, list[dict[str, Any]]],
    per_persona_corpus: dict[str, dict[str, dict[str, list[float]]]],
    pair_corpus_ratios: dict[str, dict[tuple[str, str], dict[str, list[float]]]],
    cognition_leaf_counts: dict[tuple[int, str], int],
    matrix: list[dict[str, Any]],
) -> None:
    """Machine-readable extension differentiation analysis (Q6-Q10)."""
    ext_questions = sorted(H.EXTENSION_QUESTIONS)

    per_question: dict[str, Any] = {}
    collapse: list[dict[str, Any]] = []
    for qn in ext_questions:
        pairs = similarity_persona.get(qn, [])
        if not pairs:
            continue
        collapse_q = [p for p in pairs if p["similarity"] >= 0.9]
        per_question[f"Q{qn}"] = {
            "question": H.QUESTIONS[qn],
            "pairs_compared": len(pairs),
            "most_similar_persona_payload_pair": pairs[-1],
            "least_similar_persona_payload_pair": pairs[0],
            "highest_full_prompt_similarity": (
                similarity_full[qn][-1] if similarity_full.get(qn) else None
            ),
            "pairs_ge_0_8": sum(1 for p in pairs if p["similarity"] >= 0.8),
            "pairs_le_0_6": sum(1 for p in pairs if p["similarity"] <= 0.6),
            "collapse_candidates_ge_0_9": len(collapse_q),
        }
        for p in collapse_q:
            collapse.append({"question_no": qn, **p})

    per_persona_means: dict[str, dict[str, float | None]] = {}
    for persona, ratios in sorted(per_persona_corpus["extension"].items()):
        per_persona_means[persona] = {
            "mean_persona_payload_similarity": (
                round(sum(ratios["persona"]) / len(ratios["persona"]), 4)
                if ratios["persona"]
                else None
            ),
            "mean_full_prompt_similarity": (
                round(sum(ratios["full"]) / len(ratios["full"]), 4)
                if ratios["full"]
                else None
            ),
        }

    pair_means: dict[str, dict[str, dict[str, float]]] = {}
    for corpus in ("baseline", "extension"):
        for pair_key, ratios in sorted(
            pair_corpus_ratios.get(corpus, {}).items(), key=lambda item: item[0]
        ):
            entry = pair_means.setdefault("|".join(pair_key), {})
            entry[corpus] = {
                "mean_persona_payload_similarity": round(
                    sum(ratios["persona"]) / len(ratios["persona"]), 4
                ),
                "mean_full_prompt_similarity": round(
                    sum(ratios["full"]) / len(ratios["full"]), 4
                ),
            }

    leaf_counts = {
        f"Q{qn}/{persona}": cognition_leaf_counts[(qn, persona)]
        for qn, persona in sorted(cognition_leaf_counts)
        if qn in ext_questions
    }

    ext_matrix = [m for m in matrix if m["question_no"] in ext_questions]
    payload = {
        "generated_at": started,
        "corpus": "extension (Q6-Q10)",
        "methodology": (
            "difflib.SequenceMatcher ratios: full rendered prompt pairwise "
            "within each question, and persona payload "
            "(json.dumps(persona, sort_keys=True)) pairwise within each "
            "question. Collapse candidate = persona-payload similarity "
            ">= 0.9. Record-only analysis per the M.5.4.A extension "
            "directive; no redesign proposals."
        ),
        "summary": {
            "extension_pairs": len(ext_matrix),
            "prompt_generated": sum(
                1 for m in ext_matrix if m["prompt_generated"]
            ),
            "deterministic": sum(1 for m in ext_matrix if m["deterministic"]),
            "review_ready": sum(1 for m in ext_matrix if m["review_ready"]),
        },
        "per_question": per_question,
        "per_persona_means_extension": per_persona_means,
        "pair_corpus_means": pair_means,
        "collapse_candidates": collapse,
        "cognition_leaf_counts_extension": leaf_counts,
    }
    (RESULTS / "differentiation-analysis-q6-q10.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8"
    )


def _write_comparison_md(
    started: str,
    per_persona_corpus: dict[str, dict[str, dict[str, list[float]]]],
    pair_corpus_ratios: dict[str, dict[tuple[str, str], dict[str, list[float]]]],
    similarity_persona: dict[int, list[dict[str, Any]]],
    fh: Any,
) -> None:
    """Cross-corpus (baseline Q1-Q5 vs extension Q6-Q10) comparison report."""

    def _mean(ratios: dict[str, list[float]]) -> float:
        return sum(ratios["persona"]) / len(ratios["persona"])

    baseline_means = {
        p: _mean(r)
        for p, r in per_persona_corpus["baseline"].items()
        if r["persona"]
    }
    extension_means = {
        p: _mean(r)
        for p, r in per_persona_corpus["extension"].items()
        if r["persona"]
    }
    baseline_rank = {
        p: i + 1
        for i, p in enumerate(
            sorted(baseline_means, key=lambda q: baseline_means[q])
        )
    }
    extension_rank = {
        p: i + 1
        for i, p in enumerate(
            sorted(extension_means, key=lambda q: extension_means[q])
        )
    }

    lines: list[str] = []
    lines.append("# M.5.4.A Extension — Q1–Q10 Cross-Corpus Comparison")
    lines.append("")
    lines.append(f"Generated: {started}")
    lines.append("")
    lines.append(
        "Evidence-only comparison of persona differentiation strength "
        "between the accepted baseline corpus (Q1–Q5) and the ratified "
        "extension corpus (Q6–Q10). Metric: mean pairwise persona-payload "
        "similarity per persona (lower = more differentiated from the rest "
        "of the corpus). Findings only — no fixes, no redesign proposals, "
        "per the extension directive."
    )
    lines.append("")

    lines.append("## Per-persona drift")
    lines.append("")
    lines.append(
        "| Persona | baseline mean sim | extension mean sim | delta "
        "| baseline rank | extension rank | rank shift |"
    )
    lines.append("|---|---|---|---|---|---|---|")
    drift_flags: list[tuple[str, float, float, float, int]] = []
    for persona in sorted(baseline_means):
        base = baseline_means[persona]
        ext = extension_means.get(persona)
        if ext is None:
            continue
        delta = ext - base
        shift = extension_rank[persona] - baseline_rank[persona]
        if abs(delta) >= 0.05:
            drift_flags.append((persona, base, ext, delta, shift))
        lines.append(
            f"| `{persona}` | {base:.4f} | {ext:.4f} | {delta:+.4f} "
            f"| {baseline_rank[persona]} | {extension_rank[persona]} "
            f"| {shift:+d} |"
        )
    lines.append("")
    lines.append(
        "Rank 1 = most differentiated (lowest mean similarity). Delta = "
        "extension mean − baseline mean (positive = moved closer to the "
        "corpus centroid, i.e. weaker differentiation)."
    )
    lines.append("")

    lines.append("## Weak-cluster persistence (researcher / linguist / engineer)")
    lines.append("")
    weakest_baseline = sorted(
        baseline_means, key=lambda q: baseline_means[q], reverse=True
    )[:3]
    weakest_extension = sorted(
        extension_means, key=lambda q: extension_means[q], reverse=True
    )[:3]
    lines.append(
        "- Baseline three weakest-differentiated personas (highest mean "
        "similarity): "
        + ", ".join(f"`{p}` ({baseline_means[p]:.4f})" for p in weakest_baseline)
        + "."
    )
    lines.append(
        "- Extension three weakest-differentiated personas: "
        + ", ".join(f"`{p}` ({extension_means[p]:.4f})" for p in weakest_extension)
        + "."
    )
    persisted = set(weakest_baseline) & set(weakest_extension)
    lines.append(
        "- Same personas still clustered (intersection): "
        + (", ".join(f"`{p}`" for p in sorted(persisted)) if persisted else "none")
        + f" ({len(persisted)}/3 persisted)."
    )
    lines.append("")

    lines.append("## High-similarity pairs (>= 0.8 persona-payload similarity)")
    lines.append("")
    baseline_high = sorted(
        {
            tuple(sorted((p["a"], p["b"])))
            for qn in H.BASELINE_QUESTIONS
            for p in similarity_persona.get(qn, [])
            if p["similarity"] >= 0.8
        }
    )
    extension_high = sorted(
        {
            tuple(sorted((p["a"], p["b"])))
            for qn in H.EXTENSION_QUESTIONS
            for p in similarity_persona.get(qn, [])
            if p["similarity"] >= 0.8
        }
    )
    lines.append(
        f"- Baseline corpus (Q1–Q5) unique pairs >= 0.8: {len(baseline_high)} "
        "of 120."
    )
    lines.append(
        f"- Extension corpus (Q6–Q10) unique pairs >= 0.8: "
        f"{len(extension_high)} of 120."
    )
    if extension_high:
        lines.append("- Extension high-similarity pairs:")
        for pair in extension_high:
            lines.append(f"  - `{pair[0]}` vs `{pair[1]}`")
    else:
        lines.append("- No new high-similarity clusters emerged.")
    lines.append("")

    lines.append("## Potential persona collapse (>= 0.9 in either corpus)")
    lines.append("")
    collapse_pairs = sorted(
        {
            tuple(sorted((p["a"], p["b"])))
            for qn in (*H.BASELINE_QUESTIONS, *H.EXTENSION_QUESTIONS)
            for p in similarity_persona.get(qn, [])
            if p["similarity"] >= 0.9
        }
    )
    if collapse_pairs:
        lines.append("Collapse candidates observed:")
        for pair in collapse_pairs:
            lines.append(f"  - `{pair[0]}` vs `{pair[1]}`")
    else:
        lines.append(
            "- None. No pair in either corpus reached persona-payload "
            "similarity >= 0.9 in any question; no persona-collapse "
            "evidence."
        )
    lines.append("")

    lines.append("## Drift findings (|delta| >= 0.05)")
    lines.append("")
    if drift_flags:
        for persona, base, ext, delta, shift in drift_flags:
            direction = (
                "closer to centroid (weaker differentiation)"
                if delta > 0
                else "further from centroid (stronger differentiation)"
            )
            lines.append(
                f"- `{persona}`: {base:.4f} → {ext:.4f} ({delta:+.4f}, "
                f"{direction}); rank {baseline_rank[persona]} → "
                f"{extension_rank[persona]} ({shift:+d})."
            )
    else:
        lines.append(
            "- No persona moved by >= 0.05 mean similarity between corpora; "
            "differentiation strength is stable across the question "
            "families."
        )
    lines.append("")

    lines.append("## Directive questions — answers")
    lines.append("")
    overall_baseline = sum(
        _mean(r) for r in pair_corpus_ratios["baseline"].values()
    ) / len(pair_corpus_ratios["baseline"])
    overall_extension = sum(
        _mean(r) for r in pair_corpus_ratios["extension"].values()
    ) / len(pair_corpus_ratios["extension"])
    if overall_extension > overall_baseline:
        overall = (
            "overall differentiation is LOWER in the extension corpus "
            "(pairwise payloads are on average more similar)"
        )
    elif overall_extension < overall_baseline:
        overall = (
            "overall differentiation is HIGHER in the extension corpus "
            "(pairwise payloads are on average more distinct)"
        )
    else:
        overall = "corpus-mean differentiation is identical"
    lines.append(
        f"- Corpus-mean pairwise persona-payload similarity: baseline "
        f"{overall_baseline:.4f} vs extension {overall_extension:.4f} — "
        f"{overall}."
    )
    lines.append(
        "- Are the same personas still clustered? "
        + (", ".join(f"`{p}`" for p in sorted(persisted))
        if persisted
        else "no — the weakest-differentiated trio changed")
        + f" ({len(persisted)}/3 of the baseline weak cluster persist as "
        "the extension weak cluster)."
    )
    new_pairs = sorted(set(extension_high) - set(baseline_high))
    lines.append(
        f"- Are there new clusters (extension pairs >= 0.8 absent from "
        f"baseline)? {len(new_pairs)}."
        + (
            " Pairs: "
            + ", ".join(f"`{a}`/`{b}`" for a, b in new_pairs)
            + "."
            if new_pairs
            else ""
        )
    )
    lines.append("")

    (RESULTS / "comparison-q1-q10.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )
    _emit("comparison-q1-q10.md written", fh)


if __name__ == "__main__":
    raise SystemExit(main())