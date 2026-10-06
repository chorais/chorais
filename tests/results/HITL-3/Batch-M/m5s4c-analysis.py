"""M.5.4.C — Materialisation Optimisation and Ownership Analysis (evidence script).

Analysis-only tranche. Consumes the ACCEPTED immutable corpora:

- tests/results/HITL-3/Batch-M/materialisations-a2/        (accepted A-2 prompts)
- tests/results/HITL-3/Batch-M/materialisations-M-5-4-B/   (accepted B provider corpus)
- tests/results/HITL-3/Batch-M/matrix-a2.json              (accepted A-2 matrix)

and produces ONE evidence file:

- tests/results/HITL-3/Batch-M/m5s4c-evidence.json
- tests/results/HITL-3/Batch-M/m5s4c-analysis.txt          (source + console transcript)

Evidence workstreams served:
- C1 Semantic surface classification  -> c1_surface_inventory (family presence,
  family chars, leaf key-path catalogue, leaf value diversity)
- C3 Token cost analysis              -> c3_token_cost (section shares,
  provider-calibrated chars/token, per-family token estimates)
- C4 Behavioural value analysis       -> c4_behavioural_value (family lexical
  representation rates across the 160 accepted responses, conformance `via`
  aggregation, truncation cross-tab, per-question Spearman correlation between
  spec fingerprint Jaccard and response token Jaccard, realised-state aggregates)
- C6 Output contract analysis         -> c6_response_format (format distribution
  of the 160 raw responses, cross-tab vs done_reason)

MANDATE GUARDS:
- No code mutation, no prompt mutation, no grammar change, no persona change.
- No provider execution, no network, no OLLAMA usage — this script NEVER reads
  provider environment variables and NEVER captures prompts; it only reads the
  accepted artefacts.
- Where evidence is insufficient the evidence records the limitation explicitly
  (see "caveats"); no inference beyond the recorded measurements.

Methodology notes:
- Family chars use canonical ``json.dumps(subtree, sort_keys=True)`` lengths
  (documented approximation; raw prompt section shares are measured separately
  from prompt bytes in c3 section_shares).
- Token calibration is provider-measured: ``prompt_eval_count`` from the B
  corpus jsonl divided by accepted A-2 prompt chars. Estimates are corpus-level
  (single global ratio); per-section/per-family ratios are NOT measurable from
  provider data and are recorded as estimates only.
- Spec fingerprints are leaf ``path=value`` token sets from the PERSONA
  SPECIFICATION section. Question-invariance of the spec section is verified
  per persona before fingerprints are used.
- Spearman is implemented manually (average ranks for ties); no scipy.
- Response Jaccard uses lowercased word tokens (len>=4) minus a stoplist.
"""

from __future__ import annotations

import hashlib
import json
import math
import re
import statistics
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[4]  # .../dev/chorais
RESULTS = Path(__file__).resolve().parent
MATERIALISATIONS_A2 = RESULTS / "materialisations-a2"
CORPUS_B = RESULTS / "materialisations-M-5-4-B"
MATRIX_A2 = RESULTS / "matrix-a2.json"
EVIDENCE_JSON = RESULTS / "m5s4c-evidence.json"
TRANSCRIPT = RESULTS / "m5s4c-analysis.txt"

QUESTIONS = list(range(1, 11))

SECTION_HEADERS = (
    "PERSONA SPECIFICATION:",
    "REALISED EXECUTION STATE:",
    "IO CONTRACT:",
    "TASK CONTEXT:",
)

# Generic grammar-scaffold tokens excluded from marker extraction so family
# markers reflect domain content rather than the uniform Chord grammar shape.
SCAFFOLD_TOKENS = frozenset(
    {
        "description", "actions", "triggers", "type", "threshold", "self",
        "actor", "action", "on_trigger", "output_requirements", "allowed",
        "default", "modes", "fields", "retention", "scope", "state", "emits",
        "listens_to", "before_reasoning", "after_reasoning", "base",
        "dynamic_rules", "cluster_type", "risk_level", "user_intent",
        "constraints", "operation_constraints", "true", "false", "none",
        "null", "single", "required", "optional", "include", "include_",
        "inputs", "outputs", "metadata", "payload_kind", "multiplicity",
        "expectation", "expectations", "version", "persona_id",
        # scalar/structural noise observed in first-pass evidence
        "that", "primary", "secondary", "low", "medium", "high", "when",
        "mode",
    }
)

# Extra generic words dropped ONLY in the concept tier (subtoken split),
# where family/grammar frame words would otherwise dominate.
CONCEPT_STOP = frozenset(
    {
        "level", "field", "rule", "rules", "right", "rights", "boundary",
        "boundaries", "operation", "operations", "capability",
        "capabilities", "preference", "preferences", "tendency",
        "tendencies", "key", "keys", "weight", "weights", "cache", "notes",
        "note", "map", "behaviour", "behavior", "cognition", "persona",
        "output", "outputs", "input", "inputs", "meta", "data", "model",
        "name", "names", "value", "values", "multiple", "included",
        "constraint", "trigger", "triggered", "emitted", "listens",
        "listen", "before", "after", "reasoning", "through", "logical",
    }
)

# Stoplist for response-token Jaccard (small, standard, lowercase).
RESPONSE_STOPWORDS = frozenset(
    """a about above after again against all am an and any are aren as at be
because been before being below between both but by can cannot could couldn
did didn do does doesn doing don down during each few for from further had
hasn have haven having he her here hers herself him himself his how i if in
into is isn it its itself just let me more most mustn my myself no nor not
now of off on once only or other ought our ours ourselves out over own same
shan she should shouldn so some such than that the their theirs them
themselves then there these they this those through to too under until up
very was wasn we were weren what when where which while who whom why will
with won would wouldn you your yours yourself yourselves shall may might
must also however therefore thus hence upon within without across per via
one two three first second""".split()
)

TOKEN_RE = re.compile(r"[a-z_][a-z_0-9]{3,}")
MARKER_RE_CACHE: dict[str, re.Pattern[str]] = {}


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _canon(value: Any) -> str:
    return json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True)


def _emit(line: str = "", fh: Any = None) -> None:
    print(line)
    if fh is not None:
        fh.write(line + "\n")


def _balanced_json(text: str) -> dict[str, Any]:
    """Parse the first balanced JSON object appearing in ``text``."""
    start = text.index("{")
    depth = 0
    in_str = False
    esc = False
    for i in range(start, len(text)):
        ch = text[i]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return json.loads(text[start : i + 1])
    raise ValueError("unbalanced JSON object")


def _split_prompt(prompt: str) -> dict[str, str]:
    """Split an accepted A-2 prompt into scaffold + named sections + user."""
    assert prompt.startswith("SYSTEM:\n"), f"scaffold deviation: {prompt[:60]!r}"
    head, user_tail = prompt.split("\n\nUSER:\n", 1)
    user_section = user_tail.split("\n\nASSISTANT:", 1)[0]
    idx = [(head.index(h), h) for h in SECTION_HEADERS if h in head]
    idx.sort()
    out: dict[str, str] = {"USER": user_section}
    out["SCAFFOLD"] = head[: idx[0][0]]
    for i, (start, h) in enumerate(idx):
        end = idx[i + 1][0] if i + 1 < len(idx) else len(head)
        out[h] = head[start + len(h) : end]
    return out


# ---------------------------------------------------------------------------
# Leaf walk / fingerprints
# ---------------------------------------------------------------------------

def _leaves(node: Any, prefix: str) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    if isinstance(node, dict):
        for k, v in node.items():
            out.extend(_leaves(v, f"{prefix}.{k}" if prefix else str(k)))
    elif isinstance(node, list):
        if not node:
            out.append((prefix, "[]"))
        for v in node:
            out.extend(_leaves(v, prefix))
    else:
        out.append((prefix, json.dumps(node, sort_keys=True)))
    return out


def _spec_fingerprint(spec: dict[str, Any]) -> frozenset[str]:
    """Leaf path=value tokens (relative under persona.), question-invariant."""
    persona = spec["persona"]
    tokens: set[str] = set()
    for area, subtree in persona.items():
        for path, val in _leaves(subtree, area):
            tokens.add(f"{path}={val}")
    return frozenset(tokens)


def _tokenise_strings(texts: list[str], split: bool) -> set[str]:
    """Marker tokens from raw strings; optionally split snake_case parts."""
    out: set[str] = set()
    for t in texts:
        low = t.lower()
        for tok in TOKEN_RE.findall(low):
            if tok not in SCAFFOLD_TOKENS:
                out.add(tok)
        if split:
            for part in re.split(r"[_\-\s]+", low):
                if (
                    len(part) >= 4
                    and part not in SCAFFOLD_TOKENS
                    and part not in CONCEPT_STOP
                ):
                    out.add(part)
    return out


def _tokens_of_subtree(node: Any, split: bool = False) -> set[str]:
    """Marker tokens from every key and string leaf of a subtree."""
    texts: list[str] = []

    def walk(v: Any) -> None:
        if isinstance(v, dict):
            for k, sub in v.items():
                texts.append(k)
                walk(sub)
        elif isinstance(v, list):
            for sub in v:
                walk(sub)
        elif isinstance(v, str):
            texts.append(v)

    walk(node)
    return _tokenise_strings(texts, split)


def _marker_pattern(marker: str) -> re.Pattern[str]:
    pat = MARKER_RE_CACHE.get(marker)
    if pat is None:
        pat = re.compile(
            r"(?<![a-z0-9_])" + re.escape(marker) + r"(?![a-z0-9_])"
        )
        MARKER_RE_CACHE[marker] = pat
    return pat


def _hits(markers: set[str], text: str) -> set[str]:
    low = text.lower()
    return {m for m in markers if _marker_pattern(m).search(low)}


# ---------------------------------------------------------------------------
# Spearman (manual, average ranks)
# ---------------------------------------------------------------------------

def _ranks(xs: list[float]) -> list[float]:
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    ranks = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j + 2) / 2.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def spearman(a: list[float], b: list[float]) -> float | None:
    if len(a) != len(b) or len(a) < 2:
        return None
    ra, rb = _ranks(a), _ranks(b)
    n = len(a)
    ma, mb = sum(ra) / n, sum(rb) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    da = math.sqrt(sum((x - ma) ** 2 for x in ra))
    db = math.sqrt(sum((y - mb) ** 2 for y in rb))
    if da == 0.0 or db == 0.0:
        return None
    return num / (da * db)


# ---------------------------------------------------------------------------
# Response format classification (C6)
# ---------------------------------------------------------------------------

FENCED_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL)
LABEL_RE = re.compile(r"(\*\*[a-z_0-9]+\*\*:|^[a-z_0-9]{3,}:\s)", re.MULTILINE)


def _format_classification(text: str) -> dict[str, bool]:
    stripped = text.strip()
    pure = False
    try:
        json.loads(stripped)
        pure = isinstance(json.loads(stripped), dict)
    except Exception:
        pure = False
    fenced = False
    for m in FENCED_RE.finditer(text):
        try:
            if isinstance(json.loads(m.group(1)), dict):
                fenced = True
                break
        except Exception:
            continue
    embedded = False
    if not pure and "{" in text and "}" in text:
        candidate = text[text.index("{") : text.rindex("}") + 1]
        try:
            embedded = isinstance(json.loads(candidate), dict)
        except Exception:
            embedded = False
    labelled = bool(LABEL_RE.search(text))
    if pure:
        primary = "pure_json"
    elif fenced:
        primary = "fenced_json"
    elif embedded:
        primary = "embedded_json"
    elif labelled:
        primary = "markdown_labelled"
    else:
        primary = "prose_other"
    return {
        "pure_json": pure,
        "fenced_json": fenced,
        "embedded_json": embedded,
        "markdown_labelled": labelled,
        "primary": primary,
    }


# ---------------------------------------------------------------------------
# Main analysis
# ---------------------------------------------------------------------------

def analyse(fh: Any) -> dict[str, Any]:
    # ---- load accepted inputs (read-only) -------------------------------
    rows: list[dict[str, Any]] = []
    with open(CORPUS_B / "corpus-m54b.jsonl", encoding="utf-8") as jf:
        for line in jf:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    conformance = json.loads((CORPUS_B / "conformance-m54b.json").read_text())
    differentiation = json.loads(
        (CORPUS_B / "differentiation-m54b.json").read_text()
    )
    realised_state = json.loads(
        (CORPUS_B / "realised-state-m54b.json").read_text()
    )
    matrix_a2 = json.loads(MATRIX_A2.read_text())

    personas = sorted(matrix_a2["corpus"]["personas"])
    assert len(personas) == 16, f"expected 16 personas, got {len(personas)}"

    by_pair_b = {(r["persona"], r["question_no"]): r for r in rows}
    by_pair_rs = {(r["persona"], r["question_no"]): r for r in realised_state}
    declared_by_pair = {
        (p["persona"], p["question_no"]): p.get("output_fields_declared", [])
        for p in matrix_a2["pairs"]
    }

    _emit("== M.5.4.C evidence run ==", fh)
    _emit(f"personas: {len(personas)}  questions: {len(QUESTIONS)}", fh)
    _emit(f"b-corpus rows: {len(rows)}", fh)
    _emit(f"conformance observations: {len(conformance)}", fh)
    _emit(f"realised-state rows: {len(realised_state)}", fh)

    # ---- read prompts, verify integrity, parse sections -----------------
    pairs: list[dict[str, Any]] = []
    spec_sha_by_persona: dict[str, set[str]] = defaultdict(set)
    user_equals_question = 0
    io_fields_match_matrix = 0
    for q in QUESTIONS:
        for persona in personas:
            path = MATERIALISATIONS_A2 / f"prompts.{q}" / persona / "prompt.txt"
            text = path.read_text()
            sections = _split_prompt(text)
            spec = _balanced_json(sections["PERSONA SPECIFICATION:"])
            realised = _balanced_json(sections["REALISED EXECUTION STATE:"])
            io = _balanced_json(sections["IO CONTRACT:"])
            task = _balanced_json(sections["TASK CONTEXT:"])
            b = by_pair_b[(persona, q)]
            q_text = b["question"]
            if sections["USER"].strip() == q_text.strip():
                user_equals_question += 1
            spec_sha_by_persona[persona].add(_sha256(_canon(spec)))
            declared = declared_by_pair[(persona, q)]
            declared_io = sorted(
                (io.get("output_contract", {}).get("fields", {}) or {}).keys()
            )
            if sorted(declared) == sorted(declared_io):
                io_fields_match_matrix += 1
            pairs.append(
                {
                    "persona": persona,
                    "question_no": q,
                    "prompt_chars": len(text),
                    "sections": sections,
                    "spec": spec,
                    "realised": realised,
                    "io": io,
                    "task": task,
                    "b": b,
                }
            )
    assert len(pairs) == 160, f"expected 160 pairs, got {len(pairs)}"
    spec_invariant = {p: len(v) == 1 for p, v in spec_sha_by_persona.items()}
    _emit(f"user section equals question: {user_equals_question}/160", fh)
    _emit(
        "spec question-invariant per persona: "
        f"{sum(spec_invariant.values())}/16",
        fh,
    )
    _emit(
        f"io output fields equal matrix-a2 declared: {io_fields_match_matrix}/160",
        fh,
    )

    # ---- family definitions --------------------------------------------
    cog_keys = sorted(pairs[0]["spec"]["persona"]["cognition"].keys())
    cfg_keys = sorted(pairs[0]["spec"]["persona"]["config"].keys())
    families: list[str] = [f"cognition.{k}" for k in cog_keys]
    families += [f"config.{k}" for k in cfg_keys]
    families += [
        "realised.behaviour_state",
        "realised.effective_weights",
        "realised.memory_snapshot",
        "io_contract.input_fields",
        "io_contract.output_fields",
        "io_contract.metadata_expectations",
    ]

    def family_subtree(pair: dict[str, Any], family: str) -> Any:
        if family.startswith("cognition."):
            return pair["spec"]["persona"]["cognition"].get(
                family.split(".", 1)[1]
            )
        if family.startswith("config."):
            return pair["spec"]["persona"]["config"].get(family.split(".", 1)[1])
        if family.startswith("realised."):
            return pair["realised"].get(family.split(".", 1)[1])
        if family == "io_contract.input_fields":
            ic = pair["io"].get("input_contract", {}) or {}
            req = ic.get("required_fields") or []
            opt = ic.get("optional_fields") or []
            return {"required": req, "optional": opt}
        if family == "io_contract.output_fields":
            oc = pair["io"].get("output_contract", {}) or {}
            return oc.get("fields") or {}
        if family == "io_contract.metadata_expectations":
            oc = pair["io"].get("output_contract", {}) or {}
            return oc.get("metadata_expectations") or {}
        raise AssertionError(f"unknown family {family}")

    def empty_subtree(v: Any) -> bool:
        return v is None or v == {} or v == [] or v == ""

    # ---- C1: surface inventory -----------------------------------------
    c1_families: dict[str, Any] = {}
    leaf_counter: Counter[str] = Counter()
    leaf_values: dict[str, set[str]] = defaultdict(set)
    for family in families:
        per_persona_chars: dict[str, int] = {}
        pairs_present = 0
        personas_present = 0
        for persona in personas:
            # per-persona mean over all 10 pairs; spec families are
            # question-invariant so this equals the single-spec value
            pair_chars = [
                len(_canon(family_subtree(p, family)))
                if not empty_subtree(family_subtree(p, family))
                else 0
                for p in pairs
                if p["persona"] == persona
            ]
            present = any(c > 0 for c in pair_chars)
            if present:
                personas_present += 1
            per_persona_chars[persona] = (
                round(statistics.mean(pair_chars), 1) if present else 0
            )
            pairs_present += sum(1 for c in pair_chars if c > 0)
        chars = [c for c in per_persona_chars.values() if c > 0]
        c1_families[family] = {
            "personas_present": personas_present,
            "pairs_present": pairs_present,
            "mean_chars_when_present": round(statistics.mean(chars), 1)
            if chars
            else 0.0,
            "min_chars": min(chars) if chars else 0,
            "max_chars": max(chars) if chars else 0,
            "per_persona_chars": per_persona_chars,
        }
    # leaf catalogue from persona specs (q1 sample, question-invariant)
    for persona in personas:
        sample = next(p for p in pairs if p["persona"] == persona)
        for path, val in _leaves(sample["spec"]["persona"], ""):
            key = path.split(".", 1)[0] if "." in path else path
            leaf_counter[f"{key}|{path}"] += 1
            leaf_values[f"{key}|{path}"].add(val)
    leaf_paths: dict[str, Any] = {}
    for full_path in sorted(leaf_counter):
        area, path = full_path.split("|", 1)
        leaf_paths.setdefault(area, {})[path] = {
            "personas": leaf_counter[full_path],
            "distinct_values": len(leaf_values[full_path]),
        }
    c1 = {
        "families": c1_families,
        "leaf_paths": leaf_paths,
        "leaf_path_totals": {
            "total_paths": sum(leaf_counter.values()),
            "distinct_paths": len(leaf_counter),
        },
        "spec_question_invariance": {
            "personas_invariant": sum(spec_invariant.values()),
            "personas_total": len(personas),
        },
    }
    _emit(
        f"C1: {len(families)} families, "
        f"{c1['leaf_path_totals']['distinct_paths']} distinct leaf paths",
        fh,
    )

    # ---- C3: token cost -------------------------------------------------
    evals = [p["b"]["raw_summary"]["prompt_eval_count"] for p in pairs]
    pchars = [p["prompt_chars"] for p in pairs]
    total_eval = sum(evals)
    total_chars = sum(pchars)
    tokens_per_char = total_eval / total_chars
    chars_per_token = total_chars / total_eval
    per_persona_calib = {}
    for persona in personas:
        ep = [
            p["b"]["raw_summary"]["prompt_eval_count"]
            for p in pairs
            if p["persona"] == persona
        ]
        cp = [p["prompt_chars"] for p in pairs if p["persona"] == persona]
        per_persona_calib[persona] = {
            "mean_prompt_chars": round(statistics.mean(cp), 1),
            "mean_prompt_eval_count": round(statistics.mean(ep), 1),
            "chars_per_token": round(statistics.mean(cp) / statistics.mean(ep), 2),
        }
    section_shares: dict[str, Any] = {}
    section_names = ["SCAFFOLD"] + list(SECTION_HEADERS) + ["USER"]
    for name in section_names:
        lens = [len(p["sections"][name]) for p in pairs]
        mean_len = statistics.mean(lens)
        section_shares[name] = {
            "mean_chars": round(mean_len, 1),
            "share_pct": round(100.0 * mean_len / statistics.mean(pchars), 2),
        }
    family_tokens: dict[str, Any] = {}
    for family in families:
        mchars = c1_families[family]["mean_chars_when_present"]
        share = 100.0 * mchars / statistics.mean(pchars)
        family_tokens[family] = {
            "mean_chars": mchars,
            "share_pct_of_prompt": round(share, 2),
            "est_tokens": round(mchars * tokens_per_char, 1),
        }
    top_consumers = sorted(
        family_tokens.items(), key=lambda kv: -kv[1]["mean_chars"]
    )[:8]
    c3 = {
        "calibration": {
            "total_prompt_chars": total_chars,
            "total_prompt_eval_tokens": total_eval,
            "tokens_per_char": round(tokens_per_char, 5),
            "chars_per_token": round(chars_per_token, 3),
            "mean_prompt_chars": round(statistics.mean(pchars), 1),
            "mean_prompt_eval_count": round(statistics.mean(evals), 1),
            "per_persona": per_persona_calib,
        },
        "section_shares": section_shares,
        "family_tokens_est": family_tokens,
        "top_consumers": [
            {"family": k, **v} for k, v in top_consumers
        ],
        "note": (
            "Token estimates use a single corpus-level provider-measured "
            "chars/token ratio; per-section/per-family ratios are not "
            "measurable from provider data. Estimates only."
        ),
    }
    _emit(
        f"C3: calibration {chars_per_token:.2f} chars/token; "
        f"spec share {section_shares['PERSONA SPECIFICATION:']['share_pct']}%",
        fh,
    )

    # ---- C4: behavioural value ------------------------------------------
    # Spec families are question-invariant (verified 16/16), so their markers
    # are persona-level. Realised families are per-pair: their prompt state
    # varies with the question (effective weights, triggered modes).
    markers_by_persona: dict[str, dict[str, set[str]]] = {}
    concept_by_persona: dict[str, dict[str, set[str]]] = {}
    for persona in personas:
        fam_markers: dict[str, set[str]] = {}
        fam_concept: dict[str, set[str]] = {}
        sample = next(p for p in pairs if p["persona"] == persona)
        for family in families:
            if family.startswith("realised."):
                continue  # per-pair below
            sub = family_subtree(sample, family)
            if family in (
                "config.metadata_requirements",
                "io_contract.metadata_expectations",
            ):
                sub = {
                    (k.replace("include_", "") if k.startswith("include_") else k): v
                    for k, v in sub.items()
                }
            fam_markers[family] = _tokens_of_subtree(sub)
            fam_concept[family] = _tokens_of_subtree(sub, split=True)
        markers_by_persona[persona] = fam_markers
        concept_by_persona[persona] = fam_concept

    def pair_markers(pair: dict[str, Any], family: str, split: bool) -> set[str]:
        if family == "realised.behaviour_state":
            bs = pair["realised"].get("behaviour_state", {}) or {}
            names = list(bs.get("active_modes") or []) + list(
                bs.get("triggered_modes") or []
            )
            return _tokenise_strings(names, split)
        if family == "realised.effective_weights":
            return _tokenise_strings(
                list((pair["realised"].get("effective_weights") or {}).keys()),
                split,
            )
        if family == "realised.memory_snapshot":
            state = (pair["realised"].get("memory_snapshot") or {}).get(
                "state"
            ) or {}
            return _tokenise_strings(list(state.keys()), split)
        persona = pair["persona"]
        src = concept_by_persona if split else markers_by_persona
        return src[persona][family]

    family_lexical: dict[str, Any] = {}
    per_persona_rates: dict[str, dict[str, float]] = {
        f: {} for f in families
    }
    for family in families:
        pair_hits = 0
        distinct_total: Counter[str] = Counter()
        concept_hits = 0
        concept_distinct: Counter[str] = Counter()
        for persona in personas:
            phits = 0
            for q in QUESTIONS:
                pair = next(
                    p for p in pairs if p["persona"] == persona and p["question_no"] == q
                )
                text = by_pair_b[(persona, q)]["output"]
                fam_markers = pair_markers(pair, family, split=False)
                if fam_markers:
                    h = _hits(fam_markers, text)
                    if h:
                        pair_hits += 1
                        phits += 1
                        distinct_total.update(h)
                c_markers = pair_markers(pair, family, split=True)
                if c_markers:
                    hc = _hits(c_markers, text)
                    if hc:
                        concept_hits += 1
                        concept_distinct.update(hc)
            per_persona_rates[family][persona] = round(phits / 10.0, 2)
        eligible = sum(
            1
            for pair in pairs
            if pair_markers(pair, family, split=False)
        )
        concept_eligible = sum(
            1
            for pair in pairs
            if pair_markers(pair, family, split=True)
        )
        family_lexical[family] = {
            "eligible_pairs": eligible,
            "pairs_with_hit": pair_hits,
            "representation_rate": round(pair_hits / eligible, 3)
            if eligible
            else None,
            "mean_distinct_markers_per_hit_pair": round(
                statistics.mean(list(distinct_total.values())), 2
            )
            if distinct_total
            else 0.0,
            "top_markers": [
                m for m, _ in distinct_total.most_common(8)
            ],
            "concept_tier": {
                "eligible_pairs": concept_eligible,
                "pairs_with_hit": concept_hits,
                "representation_rate": round(concept_hits / concept_eligible, 3)
                if concept_eligible
                else None,
                "top_markers": [
                    m for m, _ in concept_distinct.most_common(8)
                ],
            },
        }
    _emit("C4: family lexical representation computed (identifier + concept tiers)", fh)

    # conformance via aggregation + truncation cross-tab
    done_by_pair = {
        (p["persona"], p["question_no"]): p["b"]["raw_summary"]["done_reason"]
        for p in pairs
    }
    via_counts: Counter[str] = Counter()
    class_by_via: dict[str, Counter[str]] = defaultdict(Counter)
    trunc_ct: dict[str, Counter[str]] = defaultdict(Counter)
    for obs in conformance:
        via_counts[obs["via"]] += 1
        class_by_via[obs["via"]][obs["classification"]] += 1
        reason = done_by_pair[(obs["persona"], obs["question_no"])]
        trunc_ct[reason][obs["classification"]] += 1
    c4_conf = {
        "observations": len(conformance),
        "via_counts": dict(via_counts),
        "classification_by_via": {
            v: dict(c) for v, c in class_by_via.items()
        },
        "classification_by_done_reason": {
            r: dict(c) for r, c in trunc_ct.items()
        },
    }

    # Realised-state aggregates. NOTE: realised-state-m54b.json rows are
    # RESPONSE-derived lexical hits from the accepted B tranche (mode/weight
    # tokens found in outputs, plus word mentions) — NOT prompt state. Prompt
    # state comes from the prompt's REALISED EXECUTION STATE section.
    rs_agg: dict[str, Any] = {}
    for persona in personas:
        rowsp = [by_pair_rs[(persona, q)] for q in QUESTIONS]
        prompt_rows = [
            next(
                p
                for p in pairs
                if p["persona"] == persona and p["question_no"] == q
            )
            for q in QUESTIONS
        ]
        rs_agg[persona] = {
            "prompt_active_modes_mean": round(
                statistics.mean(
                    len(
                        (p["realised"].get("behaviour_state") or {}).get(
                            "active_modes"
                        )
                        or []
                    )
                    for p in prompt_rows
                ),
                2,
            ),
            "prompt_triggered_modes_mean": round(
                statistics.mean(
                    len(
                        (p["realised"].get("behaviour_state") or {}).get(
                            "triggered_modes"
                        )
                        or []
                    )
                    for p in prompt_rows
                ),
                2,
            ),
            "response_mode_token_hits_mean": round(
                statistics.mean(len(r.get("active_modes", [])) for r in rowsp),
                2,
            ),
            "response_weight_key_hits_mean": round(
                statistics.mean(
                    len(r.get("effective_weight_keys", [])) for r in rowsp
                ),
                2,
            ),
            "response_mentions_weights_rate": round(
                statistics.mean(
                    1.0 if r.get("mentions_weights") else 0.0 for r in rowsp
                ),
                2,
            ),
            "response_mentions_memory_rate": round(
                statistics.mean(
                    1.0 if r.get("mentions_memory") else 0.0 for r in rowsp
                ),
                2,
            ),
        }

    # Spearman per question: spec fingerprint Jaccard vs response token Jaccard
    fingerprints = {
        persona: _spec_fingerprint(
            next(p for p in pairs if p["persona"] == persona)["spec"]
        )
        for persona in personas
    }
    resp_tokens: dict[tuple[str, int], frozenset[str]] = {}
    for persona in personas:
        for q in QUESTIONS:
            toks = set(TOKEN_RE.findall(by_pair_b[(persona, q)]["output"].lower()))
            resp_tokens[(persona, q)] = frozenset(
                t for t in toks if t not in RESPONSE_STOPWORDS
            )
    spearman_per_question: dict[str, Any] = {}
    all_spec_j: list[float] = []
    all_resp_j: list[float] = []
    for q in QUESTIONS:
        pj: list[float] = []
        rj: list[float] = []
        pair_records = []
        for i in range(len(personas)):
            for j2 in range(i + 1, len(personas)):
                a, b2 = personas[i], personas[j2]
                fa, fb = fingerprints[a], fingerprints[b2]
                sj = len(fa & fb) / len(fa | fb)
                ta, tb = resp_tokens[(a, q)], resp_tokens[(b2, q)]
                rjj = len(ta & tb) / len(ta | tb)
                pj.append(sj)
                rj.append(rjj)
                pair_records.append(
                    {
                        "pair": f"{a} ~ {b2}",
                        "spec_jaccard": round(sj, 4),
                        "response_jaccard": round(rjj, 4),
                    }
                )
        rho = spearman(pj, rj)
        spearman_per_question[str(q)] = {
            "rho": round(rho, 4) if rho is not None else None,
            "pairs": len(pj),
            "mean_spec_jaccard": round(statistics.mean(pj), 4),
            "mean_response_jaccard": round(statistics.mean(rj), 4),
            "max_spec_jaccard_pair": max(
                pair_records, key=lambda r: r["spec_jaccard"]
            ),
            "max_response_jaccard_pair": max(
                pair_records, key=lambda r: r["response_jaccard"]
            ),
        }
        all_spec_j.extend(pj)
        all_resp_j.extend(rj)
    rho_all = spearman(all_spec_j, all_resp_j)
    c4_spear = {
        "per_question": spearman_per_question,
        "overall_rho": round(rho_all, 4) if rho_all is not None else None,
        "overall_pairs": len(all_spec_j),
        "note": (
            "Spec Jaccard over leaf path=value fingerprints (question-invariant "
            "so identical across questions); response Jaccard over stopword-"
            "filtered token sets. Positive rho = spec similarity predicts "
            "response similarity."
        ),
    }
    _emit(
        f"C4: overall Spearman rho={c4_spear['overall_rho']} "
        f"over {c4_spear['overall_pairs']} pairs",
        fh,
    )

    c4 = {
        "family_lexical": family_lexical,
        "per_persona_representation": per_persona_rates,
        "conformance": c4_conf,
        "realised_state_aggregates": rs_agg,
        "spearman": c4_spear,
        "caveat": (
            "Lexical absence is NOT proof of no influence: LLM-owned surfaces "
            "can shape behaviour without being referenced in the output text. "
            "Differentiation evidence (accepted F-B-3) shows the spec as a "
            "whole does produce distinct behaviour."
        ),
    }

    # ---- C6: response format --------------------------------------------
    fmt_counts: Counter[str] = Counter()
    multi_label: Counter[str] = Counter()
    by_reason: dict[str, Counter[str]] = defaultdict(Counter)
    for persona in personas:
        for q in QUESTIONS:
            b = by_pair_b[(persona, q)]
            cls = _format_classification(b["output"])
            fmt_counts[cls["primary"]] += 1
            for flag in ("pure_json", "fenced_json", "embedded_json",
                         "markdown_labelled"):
                if cls[flag]:
                    multi_label[flag] += 1
            reason = b["raw_summary"]["done_reason"]
            by_reason[reason][cls["primary"]] += 1
    c6 = {
        "primary_shape_distribution": dict(fmt_counts),
        "multi_label_counts": dict(multi_label),
        "by_done_reason": {r: dict(c) for r, c in by_reason.items()},
        "note": (
            "Multi-label counts overlap by design (a response may contain a "
            "fenced JSON block AND markdown labels). `primary` assigns exactly "
            "one shape with precedence pure>fenced>embedded>labelled>prose."
        ),
    }
    _emit(f"C6: primary shapes {dict(fmt_counts)}", fh)

    # ---- assemble evidence ------------------------------------------------
    evidence = {
        "tranche": "M.5.4.C materialisation optimisation and ownership analysis",
        "generated_at": datetime.now(timezone.utc)
        .isoformat(timespec="seconds"),
        "read_only_inputs": {
            "materialisations_a2": str(MATERIALISATIONS_A2),
            "corpus_b": str(CORPUS_B),
            "matrix_a2": str(MATRIX_A2),
            "b_rows": len(rows),
            "conformance_observations": len(conformance),
            "realised_state_rows": len(realised_state),
        },
        "corpus_integrity": {
            "pairs_expected": 160,
            "pairs_read": len(pairs),
            "user_equals_question": user_equals_question,
            "io_fields_match_matrix_a2": io_fields_match_matrix,
            "spec_question_invariance": c1["spec_question_invariance"],
        },
        "c1_surface_inventory": c1,
        "c3_token_cost": c3,
        "c4_behavioural_value": c4,
        "c6_response_format": c6,
        "differentiation_inputs_accepted": {
            "pair_means_top": dict(
                list(differentiation["pair_means"].items())[:10]
            ),
            "note": "accepted M.5.4.B evidence; reused, not recomputed",
        },
    }
    EVIDENCE_JSON.write_text(json.dumps(evidence, indent=2) + "\n")
    _emit(f"wrote {EVIDENCE_JSON.name}", fh)
    return evidence


def main() -> None:
    source = Path(__file__).read_text()
    with open(TRANSCRIPT, "w", encoding="utf-8") as fh:
        fh.write("# M.5.4.C analysis transcript\n\n")
        fh.write("## Script source\n\n```python\n")
        fh.write(source)
        fh.write("\n```\n\n## Console transcript\n\n```\n")
        try:
            analyse(fh)
        finally:
            fh.write("\n```\n")


if __name__ == "__main__":
    main()