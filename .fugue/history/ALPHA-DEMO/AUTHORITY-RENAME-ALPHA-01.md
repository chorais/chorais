# Authority Record — Tranche Record Rename: Tranche-1 → ALPHA-01

**Programme:** ALPHA-DEMO
**Affects:** ALPHA-DEMO:1 (active tranche)
**Record class:** Authority record (verbatim) + execution evidence
**Recorded:** 2026-11-22

---

## Authority Request (verbatim)

> Authority requests that Tranche-1 be formally renamed to ALPHA-01 as per other fugue naming conventions. record the renaming request, Execute and provide confirmation

## Interpretation (recorded for disambiguation)

- The tranche's **record identifier** (programme-record directory and results directory) changes from `Tranche-1` to `ALPHA-01`, matching the repository's tranche-record naming conventions (cf. `ECOS-F/Tranche-7-Knowledge-Execution-Determinations/`, `HITL-3/Batch-K/`).
- The tranche's **programme-relative designation** `ALPHA-DEMO:1` remains valid in mandate/scope tables (charter, programme map, Successor Recommendation quoted the designation); `ALPHA-01` is its canonical record name going forward.
- The renaming is a record-management act under an open tranche; no authoritative content is altered except self-referential location strings, and no quoted authority text (e.g. the verbatim ALPHA-D1 directive, which names "ALPHA-DEMO:1") is modified.

## Execution Evidence (2026-11-22)

Directories renamed (one-way move, content untouched):

- `.fugue/history/ALPHA-DEMO/Tranche-1/` → `.fugue/history/ALPHA-DEMO/ALPHA-01/` (session-log.md, DECOR.md, TRANCHE_OPEN_SUMMARY.md)
- `tests/results/ALPHA-DEMO/Tranche-1/` → `tests/results/ALPHA-DEMO/ALPHA-01/`

References updated (self-referential location strings only):

- `.fugue/history/ALPHA-DEMO/ALPHA-01/session-log.md` — Location, Results fields (§1); §7 actions line
- `.fugue/history/ALPHA-DEMO/ALPHA-01/DECOR.md` — staging-mirror line
- `.fugue/state/ALPHA-DEMO/active-tranche.md` — authoritative-record pointer, Location, Results fields
- `.fugue/state/ALPHA-DEMO/tranche-decor.md` — staging header promotion pointer
- `.fugue/state/ALPHA-DEMO/tranche-map.md` — ALPHA-DEMO:1 row records path
- `.fugue/state/ALPHA-DEMO/tranche-open-report.md` — §8 promoted-records and results paths

Quoted authority text in `DIRECTIVE-ALPHA-D1.md`, `programme-charter.md`, `session-log.md` §5/§6, and `programme-map.md` mandates is untouched (verbatim discipline).

*End of record.*
