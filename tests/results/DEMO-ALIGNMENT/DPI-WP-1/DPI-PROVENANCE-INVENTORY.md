# DPI-WP-1 / W2 — Provenance Inventory

**Work Package:** DPI-WP-1 (Demonstration Provenance Integrity)
**Stream:** DPI-W2 — Trace Inventory
**Authority Basis:** DPI-WP-1-COMMISSION-01
**Classification:** Inventory Evidence (read-only survey; no artefacts modified)
**Date:** 2026-11-24

---

## 1. Purpose

Catalogue the candidate provenance sources the DPI-B Provenance Surface may
expose. Survey only (T-4); no synthesis, no fabrication, no writes.

---

## 2. Source Estate (``outputs/traces/``)

### 2.1 Corpus Summary (verified 2026-11-24)

| Property | Value |
|---|---|
| Location | `outputs/traces/` |
| File count | 129 JSON artefacts (0 parse failures) |
| Total size | ~4.8 MB |
| Artefact kind | `cognition_run_trace` (uniform — 129/129) |
| Artefact version | 1 |
| Actor types | `persona` (127), `cluster` (2) |
| Naming | UUID-named execution traces (116) + `exec-N.json` (0–8) + `exec-s{N}-golden/unit-N.json` golden records (13) |

All 129 artefacts share one top-level key shape (10 keys):

```text
actor_reference, actor_type, artefact_kind, artefact_version,
chain, created_at, engine_trace, execution_id, response_envelope,
trace_hashes
```

### 2.2 Record Schema (observed, not invented)

```text
execution_id        : str   — e.g. UUID or "exec-s7-golden-1"
artefact_kind       : "cognition_run_trace"
artefact_version    : 1
actor_type          : "persona" | "cluster"
actor_reference     : str   — e.g. "DelegatedAnalyst@1.0.0"
created_at          : ISO-8601 timestamp (UTC)
response_envelope   : {
    envelope_type, envelope_kind, envelope_version, id,
    natos_version, trace_hash, created_at, ...
}
engine_trace        : {
    canonical_hash  : sha256 hex,
    events          : [ { determinism_hash, ... } ]   (may be empty)
}
trace_hashes        : { engine_trace_hash, envelope_trace_hash }
chain               : {
    engine_chain  : { mechanism, present, verified },
    envelope_chain: { mechanism, present, verified }
}
```

### 2.3 Integrity Chain Observations (truthful, per-record)

- `chain.envelope_chain.verified` is `true` where the envelope hash is
  present; `chain.engine_chain.present` may be `false` with
  `verified: null` (e.g. empty event streams) — the corpus itself records
  absent chains rather than asserting success. The surface must render
  these values verbatim (T-1/T-2): `verified: null` is **Unknown**, not
  failure and not success.
- `engine_trace.events` may be empty — a record with no events is a real
  recorded state and must not be rendered as implied activity.
- `trace_hashes.engine_trace_hash` may be an empty string — render as
  **Unavailable**, never synthesise a placeholder hash.

---

## 3. DPI-B Eligibility

| Source | Eligible | Controls |
|---|---|---|
| `outputs/traces/*.json` | YES | Fixed root `outputs/traces/`; `.json` suffix only; `Path.resolve()` containment; GET-only. |
| `outputs/` (other) | NONE PRESENT | Only `traces/` exists today. Allow-list must not imply other `outputs/` subpaths are served. |

Non-scope reminders (per commission §4): no synthesis of provenance
fields; missing values surface as `Unknown` (indeterminate) or
`Unavailable` (absent), exactly as recorded.

---

## 4. Evidence-Chain Linkage Points (for W4)

Observed linkage material available without invention:

1. **Trace → runtime mechanism**: `chain.*.mechanism` names the code path
   that produced the hash (e.g. `cognition/trace/engine.py
   DeterministicTraceEngine.finalize`).
2. **Trace → execution identity**: `execution_id` + `response_envelope.id`
   + `trace_hashes`.
3. **Golden records**: `exec-s{N}-golden-*.json` are the pinned evaluation
   artefacts cited by test evidence (WS-3 / P6 burn-in runs).
4. **Trace → test evidence**: `tests/results/DEMO-ALIGNMENT/**` records
   reference executed evaluations; the traces corpus is the runtime side
   of those references.
5. **Governance linkage**: authority determinations under
   `.fugue/history/DEMO-ALIGNMENT/` are the Claim/Authority side of the
   Claim → Evidence → Artefact → Authority chain (mapped in W4).

No trace carries an explicit governance-record reference field; where a
chain requires such linkage and none exists, the surface renders
**Unknown** — the W4 map only asserts linkages that exist in recorded
artefacts (T-4).

---

## 5. Open Items For W3

- Route surface for traces: list (paginated/index) + single-record detail;
  both GET-only, `Permission.READ`.
- Hash-verification display must present the recorded `verified`/`present`
  values verbatim; the surface does NOT recompute hashes in v1 (recompute
  would be new capability scope — exception trigger §9 of the commission).

---

**END OF W2 INVENTORY**
