# DPI-WP-1 — Closure Brief

**Programme:** DEMO-ALIGNMENT
**Work Package:** DPI-WP-1 — Demonstration Provenance Integrity (Governance & Provenance Surface)
**Prepared For:** Authority Review (Completion Bundle)
**Date:** 2026-11-24
**Status:** COMPLETE — PRESENTED FOR CLOSURE

---

## 1. What Was Commissioned

DPI-WP-1-COMMISSION-01 directed the construction of a truthful, governed,
**read-only** institutional surface exposing evidence that already exists:

- **DPI-A** — governance record visibility over `.fugue/`
- **DPI-B** — provenance visibility over `outputs/traces/`
- **DPI-C** — navigable Claim → Evidence → Artefact → Authority linkage
- **DPI-D** — `/personas` narrative wording alignment (carried from AL:2)

## 2. What Was Delivered

- A new read-only visibility module (`sutarti/web/governance.py`) with
  allow-listed traversal (fixed roots; structural rejects; resolution
  containment; `work/` and `future/` unreachable), mounted on the
  operator origin as six GET-only routes — all classified READ in the
  published authorisation map.
- Six recorded evidence chains served as data; every authority leg is
  resolved live against the corpus and reported `unresolved` rather than
  asserted when absent.
- The `/personas` tagline aligned to evidence; capability was not
  inflated to match the prior wording.
- Full inventory → design → mapping → implementation evidence chain,
  session log (§1–§6), and a 30-test verification suite asserting every
  acceptance criterion by name.

## 3. Acceptance Posture

```text
DPI-AC-1 .. DPI-AC-9  .... ALL PASS
DPI-WP-1 ................. COMPLETE
EXCEPTION TRIGGERS ....... NONE FIRED
```

Verification: 30/30 DPI suite passes; 35/35 inherited authorisation and
truthfulness invariants pass (WS-3 no-unclassified-route and
declared-requirements invariants remain green with the six new routes
classified).

## 4. Governance Posture

- Historical records untouched (T-3/AC-6): the only additions under
  `.fugue/` are this work package's own append-only records.
- The surface displays evidence only; it issues no authority action and
  self-describes as `visibility_only` in every response (AC-8).
- Unknown/Unavailable are first-class states throughout (T-1/T-2): 404s
  are structured and truthful; absent hashes render `Unavailable`;
  recorded nulls render verbatim.

## 5. Known Limitations (truthfully recorded, non-blocking)

1. **Hash recomputation is out of scope.** The surface displays recorded
   `chain.*.verified` values verbatim; it does not recompute trace
   hashes. Recomputation would constitute new capability scope requiring
   authority review (commission §9).
2. **`.fugue/work/` is not exposed.** Working artefacts (adr-candidates,
   tranche-candidates) are excluded from the allow-list per W1; revisit
   under DEMO-AL:4 intake if a demonstration need arises.
3. **Linkage is citation-based.** Runtime/test-evidence legs cite
   repository paths; no trace record carries an explicit
   governance-record reference field, so trace↔governance linkage beyond
   what is recorded renders as `Unknown`.
4. **Frontend exposure is API-level.** The surface is JSON over the
   operator origin; a presence UI page was not built (not commissioned).
   Demonstration journeys may surface it in DEMO-AL:2/4 follow-ups.
5. **`chord-test-all` timeout note.** The inherited invariant file
   exceeds the runner's 30s per-file timeout; its evidence is recorded
   via pytest direct invocation (35/35 pass). Runner timeout
   configuration is outside this work package's scope.

## 6. Disposition Sought

DPI-WP-1 is presented as COMPLETE under FM-M7 delegated acceptance.
The completion bundle (`DPI-WP-1-EVIDENCE.md`, `DPI-WP-1-ACCEPTANCE.md`,
this brief, the W1–W5 deliverables, and the session log) is submitted as
closure evidence.

Strategic outcome (commission §10): the programme's first institutional
trust surface exists — the distance between *demonstration* and
*evidence* is now a directly inspectable path, providing the foundation
for DEMO-AL:4, DEMO-AL:3 and DEMO-AL:5.

## 7. Forward Programme Position

```text
DEMO-AL:1  CLOSED
DEMO-AL:2  CLOSED
DPI-WP-1   COMPLETE (this package; awaiting authority receipt)
DEMO-AL:4  DEFERRED RECOVERY INTAKE (Telemetry, Mesh, Performance, Chaos, Stress)
DEMO-AL:3  NOT OPENED
DEMO-AL:5  NOT OPENED
CAND-0146  PROMOTION DEFERRED
```

Next authority events per the standing sequence: receipt of this
completion bundle, then DEMO-AL:4 opening and/or DEMO-AL:3 readiness
planning.

---

**END OF CLOSURE BRIEF**
