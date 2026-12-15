# P-D1 — Standing Pause Inventory (SP-01, SP-02)

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01
**Authority:** figurativelycthulhu · **Executor:** Zed (delegated sub-agent)
**Date:** 2026-12-15 · **Implementation authority:** NONE

> **Method (SP-02).** Every pause below is inventoried from its authoritative record. The "Original Authority wording" column quotes the imposing record verbatim (no paraphrase, no normalisation). Primary inventory source: the D5 thirteen-pause applicability ledger at `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/preimplementation/DECISION-PACKAGE.md` §5 (D5, rows 1–13), which itself inspected each pause from its authoritative record ("every pause inspected from its authoritative record, not from summaries"), with corroboration from `ECOS-F-5-opening-readiness-review-d4-standing-pause-assessment.md` (Pause Assessment Table L38–52), `programme-decor.md` P-CON-01, and every ECOS-F closure record F:4→F:17 ("thirteen standing pauses UNLIFTED"). **No lifting record exists for any of the thirteen.**

**Current programme posture of record (tranche record, `.fugue/state/CHORAIS-MVP-ER/active-tranche.md`):**
- L37: "All thirteen standing pauses RETAIN; no general pause lift."
- L363 (WS3-D final acceptance posture): "all thirteen standing pauses in force pending separate determination".
- Commission §7: "ALL THIRTEEN PAUSES REMAIN IN FORCE PENDING SEPARATE AUTHORITY DETERMINATION. The Executor SHALL not infer release from the accepted WS3-D implementation."

---

## Inventory — Thirteen Standing Pauses

### Pause #1 — ADR-RX-01 implementation pause

| Field | Entry |
|---|---|
| Authoritative identifier | ADR-RX-01 implementation pause |
| Original imposing instrument | `.fugue/history/HITL-3/Batch-M/session-log.md` §39 (L8564–8566); ECOS debt-register §C1 |
| Original Authority wording (verbatim, D5 ledger) | "no Batch N, no ADR-RX-01 implementation, no cluster cognition work, no handoff-contract implementation" |
| Restricted capability/surface | ADR-RX-01 implementation; cluster cognition work; handoff-contract implementation; Batch N successor activity |
| Original reason | Post-Batch-M authority halt on cluster-cognition-family implementation pending separately recorded authority |
| Status of record | IN FORCE, never lifted |
| Current review point of record | WS-1 charter recorded the exclusion explicitly (D5 condition column); lift decision preserved for WS-5/WS-6 commissioning |

### Pause #2 — Post-closure cluster execution/activation/unfencing authority ungranted

| Field | Entry |
|---|---|
| Authoritative identifier | Post-closure cluster execution/activation/unfencing authority ungranted |
| Original imposing instrument | `.fugue/history/HITL-3/Batch-P/SUCCESSOR_INPUTS.md` §5 item 2, §2 row 8; completion-authority-record §9(d); ECOS debt-register §C2 |
| Original Authority wording (verbatim, D5 ledger) | "Cluster execution, activation, unfencing — each requires separate recorded authority" |
| Restricted capability/surface | Cluster execution; cluster activation; cluster unfencing |
| Original reason | Cluster capabilities require their own recorded authority act; never granted post-closure |
| Status of record | IN FORCE; P-S1/P-S2 expired 2026-10-13 with Batch P closure — expiry of the provisional instruments did not confer the ungranted authority |
| Current review point of record | Future lift decision preserved for WS-5/WS-6; never lifted by MVP-destination acceptance |

### Pause #3 — XM8 freeze discipline

| Field | Entry |
|---|---|
| Authoritative identifier | XM8 freeze discipline |
| Original imposing instrument | Origin `HITL-3/Batch-P/SUCCESSOR_INPUTS.md` §7 item 7; current re-freeze of record at D5-preparation time: `AUTHORITY-AD-XM8-REFREEZE-CLOSE-01` / FCQR INDEX DA-FC-17 (CLOSED 2026-11-25, digest `c9561e06…`) |
| Original Authority wording (verbatim, D5 ledger) | "Changes to hash-pinned files break pins loudly; require authority-owned re-freeze; new-module pins need their own ruling (RQ-D-3)" |
| Restricted capability/surface | All XM8 hash-pinned files; manifest `tests/fixtures/mvp/lockdown_manifest.json` (this commission: read-only, untouched) |
| Original reason | Hash-pinned-file integrity requires authority-owned re-freeze; silent correction prohibited |
| Status of record | IN FORCE — re-frozen 2026-11-25, not lifted. Since then, successive authority-authorised re-freezes have occurred within the tranche: WS-1 closure (manifest `6e132f69…`), WS-4 closure (`924b3c3f…`), RC-WS4-6 five-surface re-freeze (`c29c6aeb…`); consolidated re-freeze DEFERRED until WS-3 completion (`AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01`); consolidated re-freeze preparation separately commissioned via `AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01` — **executing that request does not lift this pause**. Tranche record L361: "no manifest modification authorised by this disposition" |

### Pause #4 — HITL-3 five-fixture reference-corpus sentinel

| Field | Entry |
|---|---|
| Authoritative identifier | HITL-3 five-fixture reference-corpus sentinel |
| Original imposing instrument | `HITL-3/Batch-P/SUCCESSOR_INPUTS.md` §7 item 8 (P-R9); fixtures `tests/fixtures/hitl_3/reference_corpus/` |
| Original Authority wording (verbatim, D5 ledger) | "Grammar/parser work breaking the five fixtures is a loud intended signal requiring authority disposition, never patched around" |
| Restricted capability/surface | The five HITL-3 reference-corpus sentinel fixtures; grammar/parser work that breaks them |
| Original reason | Fixture breakage is a designed loud signal requiring authority disposition, never a silent patch-around |
| Status of record | IN FORCE. No sentinel break recorded across WS-1, WS-4, WS-3 or the language/aggregate work of the tranche |

### Pause #5 — O-R10 consensus-before-arbitration

| Field | Entry |
|---|---|
| Authoritative identifier | O-R10 consensus-before-arbitration |
| Original imposing instrument | `.fugue/history/HITL-3/Batch-O/DECOR.md` L21, L27 |
| Original Authority wording (verbatim, D5 ledger) | "Arbitration implementation/activation before consensus requires its own authority" |
| Restricted capability/surface | Arbitration implementation and activation |
| Original reason | Ordering gate between consensus and arbitration; satisfaction of the ordering gate is not an activation authority |
| Status of record | BINDING/IN FORCE — ordering gate satisfied 2026-10-09; activation prohibition persists. Explicitly preserved by G-14 A′+D ratification (Decision-Package D3 §3.4: "Satisfaction of the O-R10 ordering gate (2026-10-09) is not an activation authority; any arbitration work requires its own explicit recorded authority") |
| Current review point of record | Reviewed whenever cluster/consensus work is commissioned (WS-6) |

### Pause #6 — Certified-surface authority requirement (AD-ECOS-D-5-CS-01 pattern)

| Field | Entry |
|---|---|
| Authoritative identifier | Certified-surface authority requirement (AD-ECOS-D-5-CS-01 pattern) |
| Original imposing instrument | `.fugue/history/governance/AD-ECOS-D-5-CS-01_ECOS-D_5_CERTIFIED_SURFACE_AUTHORITY_DISPOSITION.md`; ECOS-C DECOR L71 |
| Original Authority wording (verbatim, D5 ledger) | "Provider-path/transport implementation work proceeds only through a certified-surface authority event" |
| Restricted capability/surface | Provider-path/transport implementation work |
| Original reason | Provider-path/transport work historically gated through certified-surface authority events (AD-ECOS-D-5-CS-01 was a bounded exercise for one work unit, not a lift) |
| Status of record | IN FORCE. WS-1's CS-B certified-surface ratification (`AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-RATIFICATION-01`, programme history, 2026-12-12) executed a **bounded** determination for the System Probe execution surface (CS-P1..CS-P5) — the instrument states explicitly: "NO IMPLEMENTATION AUTHORISED. NO PAUSE LIFTED." That was a bounded exercise, NOT a lift of this pause. Tranche record L19: execution itself still requires the R-17-4 commission |

### Pause #7 — Deterministic-path byte-identity expectation

| Field | Entry |
|---|---|
| Authoritative identifier | Deterministic-path byte-identity expectation |
| Original imposing instrument | `ECOS-C/DECOR.md` L71, L114; origin ECOS-A DECOR A-R2 (L16) |
| Original Authority wording (verbatim, D5 ledger) | "Deterministic-path executions reproduce byte-identical outputs" |
| Restricted capability/surface | Deterministic-path execution outputs |
| Original reason | Replay/determinism integrity of deterministic execution paths |
| Status of record | IN FORCE — honoured as discipline, not lifted. Satisfied-as-discipline across the tranche: byte-identity maintained across all implementations; WS-4 double-execution regression corrected to exactly-once execution (tranche L100: "One-authored-body → at-most-one-execution is the replay/determinism-critical invariant"); replay stability evidenced at P4-10 (join-evidence replay stability) and P4-12 (repeated-execution stability); enforced by determinism gates; verified in the WS-1 conformance estate |

### Pause #8 — Federated six-peer-root shape and frozen API surface

| Field | Entry |
|---|---|
| Authoritative identifier | Federated six-peer-root shape and frozen API surface |
| Original imposing instrument | `ECOS-A/DECOR.md` L99; carried ECOS-A..D closure records |
| Original Authority wording (verbatim, D5 ledger) | "Federated topology and API surface pinned; changes require authority" |
| Restricted capability/surface | Federated topology; frozen federated API surface |
| Original reason | Federated shape pinned against unauthorised change |
| Status of record | IN FORCE. Untouched by WS-1, WS-4 or WS-3 — no federated surface scoped by any tranche workstream |

### Pause #9 — Protected-area rules (`docs/adr/`, `docs/design/`, `docs/architecture/`)

| Field | Entry |
|---|---|
| Authoritative identifier | Protected-area rules (`docs/adr/`, `docs/design/`, `docs/architecture/`) |
| Original imposing instrument | `.fugue/fugue-config.yaml` (`protected:`); governance core §9/§10 |
| Original Authority wording (verbatim, D5 ledger) | "Writes approval-gated; `archive/` always protected" |
| Restricted capability/surface | Protected-area writes (ADR/design/architecture documentation) |
| Original reason | Approval-gated documentation writes; protected-archive integrity |
| Status of record | IN FORCE. Only authority-approved ADR writes have occurred (e.g. the ADR-0162 promotion via ADDENDUM ADR-0162-GOVERNANCE-01, tranche L342–348; ADR-0151 erratum identified but not executed without approval per D5 condition column). SP-02 note of record: the ADR-0151 narrative-vs-code divergence correction requires an Authority-approved erratum note per protected-area rules — not yet executed |

### Pause #10 — SD-1 PostgreSQL standing regression directive (ECOS-F:2:3 D-11)

| Field | Entry |
|---|---|
| Authoritative identifier | SD-1 PostgreSQL standing regression directive (ECOS-F:2:3 D-11) |
| Original imposing instrument | `ECOS-F-2-3-postgresql-persistence-provider-disposition.md` "D-11 Standing Regression Directive" (L457ff) |
| Original Authority wording (verbatim, D5 ledger) | "PostgreSQL started and available whenever PostgreSQL-backed verification occurs; re-adopted as P-CON-05 (restart chain mandatory on store-semantics change)" |
| Restricted capability/surface | PostgreSQL-backed verification conditions; store-semantics changes |
| Original reason | A directive, obeyed not lifted — regression coverage whenever PostgreSQL-backed surfaces are in scope |
| Status of record | IN FORCE. No store-semantics change performed by WS-1, WS-4 or WS-3; directive re-adopted as P-CON-05 in programme-decor.md |

### Pause #11 — TA-01 D-7 sharding/relationships pause

| Field | Entry |
|---|---|
| Authoritative identifier | TA-01 D-7 sharding/relationships pause |
| Original imposing instrument | `ECOS-F-TA-01-tranche-a-opening-authority-act.md` "D-7 Explicit Exclusions" (L452–478) |
| Original Authority wording (verbatim, D5 ledger) | "Discovery/Understanding/Collections/Relationships/Governance Runtime/Federation/etc. excluded unless separately authorised" |
| Restricted capability/surface | Discovery/Understanding/Collections/Relationships/Governance Runtime/Federation repository surfaces |
| Original reason | Explicit exclusion until separately authorised; conditional on charter scoping those surfaces |
| Status of record | IN FORCE — conditional. No tranche workstream (WS-1, WS-4, WS-3) has scoped any repository surface within the D-7 exclusion set |

### Pause #12 — ADR-0137 snapshot/preservation pause

| Field | Entry |
|---|---|
| Authoritative identifier | ADR-0137 snapshot/preservation pause |
| Original imposing instrument | `docs/adr/ADR-0137-preservation-snapshot-backup-and-recovery.md` + ECOS-F tranche-register deferral rulings |
| Original Authority wording (verbatim, D5 ledger) | "Runtime implementation of preservation/snapshot/recovery surfaces" (prohibited/deferred absent separate authorisation) |
| Restricted capability/surface | Runtime implementation of preservation/snapshot/recovery surfaces |
| Original reason | Preservation/snapshot/recovery runtime work deferred pending separate authorisation |
| Status of record | IN FORCE — conditional. **ADR-0162 compatibility note (2026-12-15):** CAND-0162 was ratified and promoted as ADR-0162 (execution suspension, checkpointing, rehydration, recovery) — architecture only, ACCEPTED / ARCHITECTURALLY RATIFIED — IMPLEMENTATION PENDING (tranche L342–351). **No recovery implementation performed** (L350: "no recovery implementation performed or authorised"); RC-WS3D-1 (R-24) deferred to the uncommissioned Runtime Resilience successor tranche (D-7). The pause remains intact |

### Pause #13 — IA-01 optimistic-concurrency deferral

| Field | Entry |
|---|---|
| Authoritative identifier | IA-01 optimistic-concurrency deferral |
| Original imposing instrument | ECOS-F Tranche-3 closure-record L241/L279; OP-7 (tranche-map L7572) |
| Original Authority wording (verbatim, D5 ledger) | "Optimistic-concurrency repository surfaces deferred" |
| Restricted capability/surface | Optimistic-concurrency repository surfaces |
| Original reason | Deferred conditional on separate authorisation |
| Status of record | IN FORCE — conditional. No optimistic-concurrency repository work performed by any tranche workstream |

---

## SP-01 satisfaction

All thirteen pauses are inventoried above with exact authoritative identifier, original imposing instrument, restricted capability/surface and original reason — **SP-01 satisfied**. SP-02 is satisfied by verbatim quotation of the imposing/d5-ledger wording for every pause; no paraphrase, no normalisation.

## Discrepancies between the D5 ledger and the current tranche state (recorded for the Authority)

1. **Pause #3 digest of record is stale.** The D5 ledger cites the 2026-11-25 re-freeze digest `c9561e06…` as current; the tranche has since re-frozen repeatedly (`6e132f69…` at WS-1 closure → `924b3c3f…` at WS-4 closure → `c29c6aeb…` at RC-WS4-6 five-surface re-freeze), with the consolidated re-freeze deferred and outstanding, tracked by the interim drift ledger `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` (18 attributed drift rows, zero unexplained per WS3-D acceptance). Consistent with the pause's discipline; the ledger's "current digest" field is historically accurate but not current.
2. **Pause #6 ledger wording is pre-ratification.** The D5 row anticipated a "narrow authority event proposed for the probe surface (condition C-2)" — this has since been executed via CS-B ratification (`AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-RATIFICATION-01`); the ledger wording describes the state before that bounded exercise. The pause itself was not lifted by it.
3. **Pause #7 evidence has deepened.** The D5 note "Enforced by determinism gates; verified in WS-1 conformance estate" is now additionally evidenced by WS-4 replay-stability conformance (P4-10/P4-12) and the corrected exactly-once execution invariant.
4. **Commission-internal provenance note (recorded verbatim, not normalised):** the WS-1 certified-surface ratification names the Authority as "Calum Shaw-Mackay" with a provenance note reconciling that name to the signature "figurativelycthulhu". Both are preserved as recorded; no normalisation is performed by this commission.

## SP-06 note — R-17-6 preservation (distinct from register row R-17)

R-17-6 is the Tranche-16/17 sixteen-concern governance ruling (CF-LRV2-1..3, CF-WSG-1..5, CF-WSS-1..2, DP-1..6) — "no item may silently disappear". It is preserved at tranche record L38 ("Sixteen R-17-6 concerns carried by reference (D7 ledger in the promoted Preimplementation Decision Package); no concern transferred, reopened, reassigned or silently closed") and L56 ("R-17-6 sixteen-concern ledger remains binding by reference"). The full ledger is at DECISION-PACKAGE §7 (D7). **This is NOT register row R-17** in `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (L302), which is the unrelated MVP concern "Level-S participant work". The distinction is preserved throughout this commission's deliverables; no R-17-6 concern is transferred, reopened, reassigned or silently closed by this review.
