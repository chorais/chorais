# M.5.4.C — Output Contract Assessment (Workstream C6)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.C (analysis only) |
| Evidence | `m5s4c-evidence.json` (`c6_response_format`); accepted `conformance-m54b.json` |
| Status | Recommendations only. No parsers or validators implemented. |

## 1. Measured Response Shapes (160 accepted responses)

Primary shape (precedence pure > fenced > embedded > labelled > prose):

| Primary shape | Count | Share |
|---|---:|---:|
| Embedded JSON object (parses between first `{` and last `}`) | 60 | 37.5% |
| Markdown/separator-labelled (`**field**:` or `field:`) | 45 | 28.1% |
| Prose/other | 51 | 31.9% |
| Pure JSON (whole response parses) | 3 | 1.9% |
| Fenced JSON block | 1 | 0.6% |

Multi-label (overlapping, more honest about content): **markdown labels appear
somewhere in 98/160 (61.3%)**; embedded JSON in 61/160 (38.1%); pure JSON
3/160; fenced 1/160.

By `done_reason`:

| done_reason | pure | fenced | embedded | labelled | prose |
|---|---:|---:|---:|---:|---:|
| `stop` (100) | 3 | 1 | 39 | 27 | 30 |
| `length` (60) | 0 | 0 | 21 | 18 | 21 |

Every parseable-whole-response case occurred in non-truncated outputs;
truncation degrades structural formats first.

## 2. Extraction-Channel Reality (accepted conformance corpus)

Across 530 field observations: `separator` 457 (86.2%, all present), `json`
13 (2.5%, all present), `mention` 16 (3.0%, all partial), none 44 (8.3%, all
absent). The separator/label channel is the **dominant de facto extraction
surface** — not JSON. This is consistent with the IO CONTRACT preamble's
advisory shaping (labels + prose), not with a strict JSON protocol.

## 3. Suitability Assessment (evidence-based)

| Format | Suitability verdict | Evidence |
|---|---|---|
| **JSON (strict)** | Poor at the current 512-token output budget. Whole-response JSON parseable in only 1.9%; truncation destroys structure (0 pure/fenced JSON cases among 60 truncated). JSON also costs tokens (braces, quoting, field names), worsening the F-B-8 truncation effect. | c6 by_done_reason; F-B-8 |
| **JSON (embedded)** | Workable secondary channel: 37.5% primary / 38.1% anywhere. Fragile under truncation but recoverable when present. | c6 |
| **Markdown/separator labels** | **Best current fit**: present somewhere in 61.3% of responses; the conformance corpus extracts 86.2% of present fields through this channel. Degrades gracefully under truncation (labelled fields already emitted remain extractable). | c6; conformance `via` |
| **YAML** | **Evidence insufficient.** The corpus contains no measured YAML-shaped responses and no YAML extraction was attempted; no suitability claim is made. | — (recorded as a gap) |

## 4. Extraction Strategy (recommendation only)

Preferred order for any future deterministic consumer:

1. **Separator/label extraction first** (dominant channel, truncation-tolerant).
2. **Embedded JSON second** (parse first `{`…last `}`; validate shape loudly,
   consistent with existing runtime contract validation).
3. **Fenced JSON third** (rare today).
4. **Mention/partial last** — annotate as partial; never silently promote.

## 5. Repair Strategy (recommendation only, bounded by standing rulings)

- Ruling C-2 and R-2 remain binding: outputs are probabilistic; conformance is
  **observational and annotated**, never deterministically enforced.
- The M.5.4.B rulings ("do not reject outputs, do not re-prompt, do not
  repair") remain the operational stance for corpus work.
- If a future tranche wants structured-output guarantees, the evidence-backed
  options to *evaluate* (not implement here) are: (a) higher output budget
  (attacks F-B-8 directly — 32/44 absents were truncation casualties);
  (b) provider-native structured-output modes, if the provider runtime
  exposes them through the existing host authority; (c) leaner materialisation
  tiers leaving more output budget (`m5s4c-tier-design.md`). Option (a) has
  the strongest direct evidence; (b) requires DP-5/DP-7 conformance review;
  (c) is inference, not demonstrated.

## 6. What Is Not Recommended (and why)

- **Do not adopt strict JSON-only output contracts on this evidence.** At the
  measured budget it would raise truncation-driven non-conformance.
- **Do not introduce YAML expectations.** No corpus evidence exists; it would
  be an unevidenced contract change (and DP-7 constrains grammar/contract
  evolution).
- **Do not implement repair/re-asking loops.** They change behaviour, which is
  outside materialisation scope and conflicts with C-2.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration