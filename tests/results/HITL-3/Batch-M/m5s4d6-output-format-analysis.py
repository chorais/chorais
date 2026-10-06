#!/usr/bin/env python3
"""M.5.4.D-6 supplementary output-format and truncation analysis (read-only).

Post-analyse observational pass over the completed D-6 corpus ledger
(336 ok pairs) and the accepted M.5.4.B ledger (160 ok pairs).

    No provider execution.
    No test-suite execution.
    No corpus regeneration.
    No mutation of accepted artefacts.

Motivation (DP-D6-c + tech-lead request): quantify (a) obvious truncation
in responses and (b) deviation from structured machine-readable output
(JSON) towards markdown/prose report-style output.

Container classes:
    json               leading JSON value parses (json.raw_decode); strict
                       when the whole body is consumed, trailing when prose
                       follows the leading object
    json-truncated     body starts with '{', unparseable, done_reason=length
    json-malformed     body starts with '{', unparseable, done_reason!=length
    markdown-labelled  >= 2 '**key**:' labels or markdown headings
    markdown-light     exactly one label/heading
    prose              neither

The balance-aware repair probe on json-truncated bodies is observational
only: it is not a runtime parser or validator and implements no extraction
strategy.
"""

import json
import re
import statistics
import collections
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
CORPUS_DIR = BASE / "materialisations-d6"
D6_LEDGER = CORPUS_DIR / "corpus-m54d6.jsonl"
B_LEDGER = BASE / "materialisations-M-5-4-B" / "corpus-m54b.jsonl"
CONFORMANCE = CORPUS_DIR / "conformance-m54d6.json"
OUT_JSON = CORPUS_DIR / "output-format-m54d6.json"
OUT_MD = CORPUS_DIR / "output-format-m54d6.md"
TRANSCRIPT = BASE / "m5s4d6-output-format-analysis.txt"

LABEL_RE = re.compile(r"\*\*([A-Za-z0-9_ .\-/]+)\*\*\s*:")
HEAD_RE = re.compile(r"^#{1,6}\s+([A-Za-z0-9_ .\-/]+)\s*$", re.M)
FENCE_RE = re.compile(r"^```(?:json)?[ \t]*\n(.*)", re.S)

_lines: list[str] = []


def emit(line: str = "") -> None:
    print(line)
    _lines.append(line)


def strip_fences(text: str) -> str:
    s = text.lstrip()
    if s.startswith("```"):
        m = FENCE_RE.match(s)
        if m:
            inner = m.group(1)
            close = inner.find("```")
            if close != -1:
                inner = inner[:close]
            return inner
    return text


def parse_leading_json(body: str):
    """Return (ok, doc, trailing) using prefix parse; never raises."""
    try:
        doc, end = json.JSONDecoder().raw_decode(body)
        return True, doc, body[end:].strip()
    except Exception:
        return False, None, None


def repair_probe(body: str) -> bool:
    """Balance-aware closer append; observational heuristic only."""
    stack: list[str] = []
    in_str = False
    esc = False
    for ch in body:
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        elif ch == '"':
            in_str = True
        elif ch in "{[":
            stack.append(ch)
        elif ch in "}]":
            if stack:
                stack.pop()
    t2 = body + ('"' if in_str else "")
    closers = "".join("}" if c == "{" else "]" for c in reversed(stack))
    for tail in (closers, "\n" + closers):
        try:
            json.loads(t2 + tail)
            return True
        except Exception:
            continue
    return False


def classify(text: str, done_reason: str) -> dict:
    fenced = text.lstrip().startswith("```")
    body = strip_fences(text).lstrip()
    starts_json = body.startswith("{") or body.startswith("[")
    ok, doc, trailing = parse_leading_json(body)
    labels = {m.group(1).strip().lower() for m in LABEL_RE.finditer(body)}
    heads = {m.group(1).strip().lower() for m in HEAD_RE.finditer(body)}
    n_md = len(labels) + len(heads)
    if ok:
        cls = "json"
    elif starts_json and done_reason == "length":
        cls = "json-truncated"
    elif starts_json:
        cls = "json-malformed"
    elif n_md >= 2:
        cls = "markdown-labelled"
    elif n_md == 1:
        cls = "markdown-light"
    else:
        cls = "prose"
    keys = sorted(doc.keys()) if (ok and isinstance(doc, dict)) else []
    return {
        "container": cls,
        "fenced": fenced,
        "starts_json": starts_json,
        "json_prefix_parse_ok": ok,
        "json_strict_parse_ok": bool(ok and not trailing),
        "json_trailing_prose": bool(ok and trailing),
        "json_repair_probe_ok": bool(starts_json and not ok and repair_probe(body)),
        "json_keys": keys,
        "md_labels": sorted(labels | heads),
        "md_label_count": n_md,
    }


def load_d6() -> list[dict]:
    latest: dict[tuple[str, str], dict] = {}
    for line in D6_LEDGER.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        rec = json.loads(line)
        if rec.get("status") == "ok":
            latest[(rec["persona"], rec["scenario"])] = rec
    return [latest[k] for k in sorted(latest)]


def load_b() -> list[dict]:
    rows = []
    for line in B_LEDGER.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        rec = json.loads(line)
        if rec.get("status") == "ok":
            rows.append(rec)
    return rows


def enrich(recs: list[dict], source: str) -> list[dict]:
    out = []
    for r in recs:
        raw = r.get("raw_summary") or {}
        done = raw.get("done_reason")
        info = classify(r["output"], done)
        scenario = r.get("scenario") or (f"Q{r.get('question_no')}" if source == "b" else "?")
        info.update({
            "source": source,
            "persona": r["persona"],
            "scenario": scenario,
            "block": r.get("block"),
            "done_reason": done,
            "output_chars": r.get("output_chars"),
            "eval_count": raw.get("eval_count"),
        })
        out.append(info)
    return out


def pct(n: int, d: int) -> str:
    return f"{n}/{d} = {n / d:.4f}" if d else "n/a"


def main() -> int:
    emit("M.5.4.D-6 output-format and truncation analysis (read-only)")
    emit(f"generated: {datetime.now(timezone.utc).isoformat()}")
    emit("")

    d6_rows = enrich(load_d6(), "d6")
    b_rows = enrich(load_b(), "b")
    emit(f"d6 ok pairs analysed: {len(d6_rows)}")
    emit(f"m5.4.b ok pairs analysed (baseline): {len(b_rows)}")
    emit("")

    # ---- truncation accounting (DP-D6-c) ---------------------------------
    trunc = [r for r in d6_rows if r["done_reason"] == "length"]
    comp = [r for r in d6_rows if r["done_reason"] != "length"]
    emit("== truncation ==")
    emit(f"truncated: {pct(len(trunc), len(d6_rows))}  (M.5.4.B baseline 60/160 = 0.3750)")
    ec_t = [r["eval_count"] for r in trunc if r["eval_count"] is not None]
    ec_c = [r["eval_count"] for r in comp if r["eval_count"] is not None]
    emit(f"eval_count truncated: min {min(ec_t)} median {statistics.median(ec_t)} max {max(ec_t)}"
         f"  |  complete: min {min(ec_c)} median {statistics.median(ec_c)} max {max(ec_c)}")
    oc_t = [r["output_chars"] for r in trunc]
    oc_c = [r["output_chars"] for r in comp]
    emit(f"output_chars truncated: min {min(oc_t)} median {statistics.median(oc_t)} max {max(oc_t)}"
         f"  |  complete: min {min(oc_c)} median {statistics.median(oc_c)} max {max(oc_c)}")
    emit("")

    per_block = collections.Counter((r["block"], r["done_reason"] == "length") for r in d6_rows)
    for blk in (1, 2):
        n = per_block[(blk, True)] + per_block[(blk, False)]
        emit(f"block {blk} truncation: {pct(per_block[(blk, True)], n)}")

    per_scen: dict[str, list] = collections.defaultdict(list)
    for r in d6_rows:
        per_scen[r["scenario"]].append(r)
    emit("")
    emit("== per-scenario truncation (desc) ==")
    scen_sorted = sorted(per_scen.items(), key=lambda kv: -sum(1 for x in kv[1] if x["done_reason"] == "length"))
    for sc, xs in scen_sorted:
        t = sum(1 for x in xs if x["done_reason"] == "length")
        emit(f"  {sc:28s} {t:2d}/{len(xs):2d} = {t / len(xs):.3f}")

    per_pers: dict[str, list] = collections.defaultdict(list)
    for r in d6_rows:
        per_pers[r["persona"]].append(r)
    emit("")
    emit("== per-persona truncation (desc) ==")
    pers_sorted = sorted(per_pers.items(), key=lambda kv: -sum(1 for x in kv[1] if x["done_reason"] == "length"))
    for pe, xs in pers_sorted:
        t = sum(1 for x in xs if x["done_reason"] == "length")
        emit(f"  {pe:20s} {t:2d}/{len(xs):2d} = {t / len(xs):.3f}")
    emit("")

    # ---- container format classification ---------------------------------
    emit("== container format (D-6) ==")
    fmt = collections.Counter(r["container"] for r in d6_rows)
    for k in sorted(fmt):
        emit(f"  {k:18s} {fmt[k]:4d}  ({fmt[k] / len(d6_rows):.4f})")
    emit("")
    emit("== container format (M.5.4.B baseline) ==")
    fmt_b = collections.Counter(r["container"] for r in b_rows)
    for k in sorted(fmt_b):
        emit(f"  {k:18s} {fmt_b[k]:4d}  ({fmt_b[k] / len(b_rows):.4f})")
    emit("")
    emit("== container x done_reason (D-6) ==")
    cross = collections.Counter((r["container"], r["done_reason"]) for r in d6_rows)
    for k in sorted(cross):
        emit(f"  {k[0]:18s} {k[1]:6s} {cross[k]:4d}")
    emit("")
    strict = sum(1 for r in d6_rows if r["json_strict_parse_ok"])
    prefix = sum(1 for r in d6_rows if r["json_prefix_parse_ok"])
    trail = sum(1 for r in d6_rows if r["json_trailing_prose"])
    strict_c = sum(1 for r in comp if r["json_strict_parse_ok"])
    prefix_c = sum(1 for r in comp if r["json_prefix_parse_ok"])
    prefix_t = sum(1 for r in trunc if r["json_prefix_parse_ok"])
    repair = sum(1 for r in d6_rows if r["json_repair_probe_ok"])
    jt = [r for r in d6_rows if r["container"] == "json-truncated"]
    emit("== machine readability (D-6) ==")
    emit(f"  strict whole-body JSON:        {pct(strict, len(d6_rows))}")
    emit(f"  prefix-parseable leading JSON: {pct(prefix, len(d6_rows))} (trailing prose: {trail})")
    emit(f"  prefix-parseable, complete:    {pct(prefix_c, len(comp))}")
    emit(f"  prefix-parseable, truncated:   {pct(prefix_t, len(trunc))}")
    emit(f"  json-truncated (mid-object):   {len(jt)}  repair-probe recoverable: {repair}")
    emit("")

    # ---- concentration detail for high-truncation scenarios --------------
    emit("== high-truncation scenarios: container mix ==")
    for sc, xs in scen_sorted[:5]:
        f = collections.Counter(x["container"] for x in xs)
        emit(f"  {sc}: " + ", ".join(f"{k}={v}" for k, v in sorted(f.items())))
    emit("")

    # ---- conformance field-expression mode (accepted artefact join) ------
    conf = json.loads(CONFORMANCE.read_text(encoding="utf-8"))
    container_by_pair = {(r["persona"], r["scenario"]): r["container"] for r in d6_rows}
    mode_cross: collections.Counter = collections.Counter()
    via_cross: collections.Counter = collections.Counter()
    for row in conf["rows"]:
        key = (row["persona"], row["scenario"])
        mode_cross[(row["classification"], container_by_pair.get(key, "?"))] += 1
        via_cross[(row["classification"], row.get("via") or "?")] += 1
    emit("== conformance classification x container ==")
    for k in sorted(mode_cross):
        emit(f"  {k[0]:8s} via {k[1]:18s} {mode_cross[k]:5d}")
    emit("")
    emit("== conformance classification x detection mode ('via') ==")
    for k in sorted(via_cross):
        emit(f"  {k[0]:8s} {k[1]:12s} {via_cross[k]:5d}")
    emit("")

    # ---- sample truncated tails (obvious mid-output cuts) ----------------
    emit("== sample truncated output tails (last 90 chars) ==")
    ledger_latest = load_d6()
    shown = 0
    for rec in ledger_latest:
        if (rec.get("raw_summary") or {}).get("done_reason") == "length" and shown < 3:
            text = rec["output"]
            emit(f"  {rec['persona']}@{rec['scenario']} ...{text[-90:]!r}")
            shown += 1
    emit("")

    # ---- artefacts --------------------------------------------------------
    stat = {
        "generated": datetime.now(timezone.utc).isoformat(),
        "methodology": "read-only observational pass; DP-D6-c truncation accounting; "
                       "container classification per module docstring; repair probe heuristic only",
        "d6_pairs": len(d6_rows),
        "b_pairs": len(b_rows),
        "truncation": {
            "truncated": len(trunc),
            "complete": len(comp),
            "rate": len(trunc) / len(d6_rows),
            "baseline_b_rate": 60 / 160,
            "eval_count_truncated": {"min": min(ec_t), "median": statistics.median(ec_t), "max": max(ec_t)},
            "eval_count_complete": {"min": min(ec_c), "median": statistics.median(ec_c), "max": max(ec_c)},
            "output_chars_truncated": {"min": min(oc_t), "median": statistics.median(oc_t), "max": max(oc_t)},
            "output_chars_complete": {"min": min(oc_c), "median": statistics.median(oc_c), "max": max(oc_c)},
            "per_block": {str(b): {"truncated": per_block[(b, True)],
                                   "total": per_block[(b, True)] + per_block[(b, False)]} for b in (1, 2)},
            "per_scenario": {sc: {"truncated": sum(1 for x in xs if x["done_reason"] == "length"),
                                  "total": len(xs)} for sc, xs in sorted(per_scen.items())},
            "per_persona": {pe: {"truncated": sum(1 for x in xs if x["done_reason"] == "length"),
                                 "total": len(xs)} for pe, xs in sorted(per_pers.items())},
        },
        "container_d6": dict(sorted(fmt.items())),
        "container_b": dict(sorted(fmt_b.items())),
        "container_x_done_reason": {f"{k[0]}|{k[1]}": v for k, v in sorted(cross.items())},
        "machine_readability": {
            "strict_whole_body": strict,
            "prefix_parseable": prefix,
            "prefix_with_trailing_prose": trail,
            "prefix_parseable_complete": prefix_c,
            "prefix_parseable_truncated": prefix_t,
            "json_truncated": len(jt),
            "json_truncated_repair_probe_ok": repair,
        },
        "high_truncation_container_mix": {
            sc: dict(sorted(collections.Counter(x["container"] for x in xs).items()))
            for sc, xs in scen_sorted[:5]
        },
        "classification_x_container": {f"{k[0]}|{k[1]}": v for k, v in sorted(mode_cross.items())},
        "classification_x_via": {f"{k[0]}|{k[1]}": v for k, v in sorted(via_cross.items())},
    }
    OUT_JSON.write_text(json.dumps(stat, indent=2, sort_keys=False) + "\n", encoding="utf-8")

    md = [
        "# M.5.4.D-6 Output-Format and Truncation Observation (supplementary, read-only)",
        "",
        f"generated: {stat['generated']}",
        "",
        "Read-only analysis over the completed D-6 ledger (336 ok pairs) and the",
        "accepted M.5.4.B ledger (160 ok pairs). No provider execution. No suite",
        "execution. No accepted artefact modified.",
        "",
        "## 1. Truncation (DP-D6-c)",
        "",
        f"- truncated: {len(trunc)}/{len(d6_rows)} = {len(trunc) / len(d6_rows):.4f} (baseline B: 60/160 = 0.3750)",
        f"- eval_count at truncation: median {statistics.median(ec_t)} (max_tokens=512 budget exhaustion)",
        f"- complete eval_count median {statistics.median(ec_c)} — truncation is generation-budget exhaustion,",
        "  not context-window pressure (prompt_eval ~2k tokens vs 262k context).",
        f"- block 1: {per_block[(1, True)]}/160 = {per_block[(1, True)] / 160:.4f}; "
        f"block 2: {per_block[(2, True)]}/176 = {per_block[(2, True)] / 176:.4f}",
        "",
        "### Concentration (top scenarios)",
        "",
        "| scenario | truncated | total |",
        "|---|---|---|",
    ]
    for sc, xs in scen_sorted[:8]:
        t = sum(1 for x in xs if x["done_reason"] == "length")
        md.append(f"| {sc} | {t} | {len(xs)} |")
    md += ["", "### Concentration (per persona, desc)", "",
           "| persona | truncated | total |", "|---|---|---|"]
    for pe, xs in pers_sorted[:8]:
        t = sum(1 for x in xs if x["done_reason"] == "length")
        md.append(f"| {pe} | {t} | {len(xs)} |")
    md += [
        "",
        "## 2. Container format",
        "",
        "| container | D-6 | B baseline |",
        "|---|---|---|",
    ]
    for k in sorted(set(fmt) | set(fmt_b)):
        md.append(f"| {k} | {fmt.get(k, 0)} ({fmt.get(k, 0) / len(d6_rows):.1%}) | "
                  f"{fmt_b.get(k, 0)} ({fmt_b.get(k, 0) / len(b_rows):.1%}) |")
    md += [
        "",
        "## 3. Machine readability",
        "",
        f"- strict whole-body JSON: {strict}/{len(d6_rows)}",
        f"- prefix-parseable leading JSON object: {prefix}/{len(d6_rows)} (trailing prose after object: {trail})",
        f"- prefix-parseable among complete responses: {prefix_c}/{len(comp)}; among truncated: {prefix_t}/{len(trunc)}",
        f"- json-truncated mid-object: {len(jt)}; repair-probe recoverable: {repair}",
        "",
        "## 4. Conformance classification x container (accepted conformance artefact join)",
        "",
        "| classification | container | observations |",
        "|---|---|---|",
    ]
    for k in sorted(mode_cross):
        md.append(f"| {k[0]} | {k[1]} | {mode_cross[k]} |")
    md += [
        "",
        "## 5. Interpretation (evidence-only)",
        "",
        "1. Truncation is a fixed provider-generation-budget signature (max_tokens=512),",
        "   stable across corpus generations (D-6 36.3% vs B 37.5%). It concentrates by",
        "   scenario verbosity (Q10 16/16, Q3 13/16, Q6 12/16, SC-B 12/16, SC-J 11/16) and",
        "   persona verbosity (strategist, red_team_operator), and selects for verbose",
        "   responders rather than failing randomly.",
        "2. Truncation destroys machine readability for JSON-container responses",
        "   (mid-object cuts) while markdown-labelled responses degrade into shorter",
        "   but still field-labelled text. Repairability of truncated JSON bodies is",
        "   bounded (probe above); this is observational only.",
        "3. The dominant deviation from strict machine-readable output is container",
        "   choice, not field absence: responses express declared fields as markdown-",
        "   labelled report sections far more often than as JSON keys. The materialised",
        "   IO-contract guidance is field-oriented and advisory ('conformance is",
        "   annotated, not deterministically enforced') and does not mandate a JSON",
        "   container, so this behaviour is contract-consistent.",
        "4. Per DP-D6-c, no trigger conclusion relies on truncated responses without",
        "   classification; firing pairs truncated: 3/12 (see truncation-m54d6.md).",
        "5. Evidence only. No parser, validator, extraction strategy, prompt change or",
        "   runtime change is implemented or authorised by this analysis.",
        "",
        "## 6. Sample truncated tails",
        "",
    ]
    for rec in ledger_latest:
        if (rec.get("raw_summary") or {}).get("done_reason") == "length" and shown < 3:
            md.append(f"- `{rec['persona']}@{rec['scenario']}` ends: "
                      f"`...{rec['output'][-80:]}`")
            shown += 1
    md.append("")
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")

    emit(f"artefacts written: {OUT_JSON.name}, {OUT_MD.name}")
    emit("REPORT: WRITTEN (observational, verdict-free)")
    TRANSCRIPT.write_text(
        "\n".join(_lines) + "\n\n=== SCRIPT SOURCE ===\n"
        + Path(__file__).read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())