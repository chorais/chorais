# DP-D5 — Operational Recovery Preservation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does the user-facing documentation corpus preserve the accepted Operational Recovery model — replay, recovery, rehydration, reconstruction, restoration, corruption handling, the Preservation Catalogue, Iceberg recovery behaviour and historical access restrictions — with Reference, Replay, Reconstruct and Restore carrying distinct documented contracts, corruption producing explicit failure, replay guarantees matching accepted evidence, Iceberg and Lattice responsibilities distinct, and WS-S security dependencies disclosed (DP5-AC1..AC5)?

## 2. Method

Source map verified against the repository: `lattice/internal/iceberg/rehydrate.go` (RH-1..5), `catalogue.go` (custody tracking, catalogue rebuild), `trigger.go` (T1..6), `hooks.go` (DenyAllHistoricalAccess / NoEncryptionHook / NoRetentionDowngrade / MemoryAuditSink fail-closed placeholders), `iceberg_test.go` (IRT-6..14, 16, 19, 21..32 including corruption → UNRECOVERABLE and retired-never-restored), IR-D4/IR-D7 dispositions, and the LRV recovery evidence already present in `recovery.html` (refusal/keep-failure/bounded-retry). Review target: `website/lattice/custom/*.html`.

## 3. Findings

### 3.1 Recovery operations had distinct contracts in runtime but not in prose

**Finding.** `recovery.html` told the recorded LRV refusal-and-retry story accurately and completely — and stopped there. The operational runtime's recovery layer (the four distinct operations, the Preservation Catalogue, rehydration outcomes, corruption handling) had zero user-facing coverage. A user reading the site would conclude that recovery means generation retry, full stop.

**Evidence.** Corpus grep: no `iceberg` / `rehydrat*` / Preservation Catalogue / 4R mentions except one rehydration sentence (corrected under DP-3).

**Determination.** Major additive supplement executed (DP-D8 change C-07): `recovery.html` now opens by naming its two halves and carries a dedicated "The operational half: preservation and rehydration" section — the 4R contracts as a distinction table, the preservation-follows-consequence stance, the Preservation Catalogue and its rebuildability, the rehydration outcome model (rehydrated / partial / denied / unrecoverable / invalid), corruption → explicit UNRECOVERABLE with no reconstruction permitted, retirement-closes-never-deletes, and the fail-closed WS-S seam disclosure. DP5-AC1 satisfied.

**Implication.** The LRV content is untouched; the supplement is purely additive, in the page's existing structure and voice.

### 3.2 Corruption produces explicit failure

**Finding.** The accepted posture — a corrupted preserved artefact is reported as UNRECOVERABLE explicitly, with no reconstruction permitted — was absent from the corpus entirely.

**Evidence.** `iceberg_test.go` IRT-13 (corruption detection, UNRECOVERABLE explicitly reported); IR-D7.

**Determination.** Now stated in `recovery.html` ("the runtime never guesses a plausible replacement for something it can no longer verify"). DP5-AC2 satisfied.

**Implication.** This is the anti-fabrication guarantee in user terms; it complements the replay-drift refusal added under DP-1.

### 3.3 Replay guarantees match accepted evidence

**Finding.** The replay story was strong pre-commission (determinism-and-replay.html) and was strengthened under DP-1 with the typed replay-drift refusal and zero-variance framing. The Iceberg replay obligations (RP-1..RP-4, variance NONE) are consistent with what the pages now claim.

**Evidence.** `internal/lens/execute.go` replay-drift refusal; IRT-8/IRT-11/IRT-19 evidence; UT-01 disposition (tension replay variance NONE).

**Determination.** DP5-AC3 satisfied. No page overclaims replay beyond accepted evidence.

**Implication.** None outstanding.

### 3.4 Iceberg and Lattice responsibilities distinct

**Finding.** The supplement names Iceberg as the runtime's preservation stewardship while keeping the fabric's own behaviour (write-once record, tombstones, chains) separate from the preservation layer's duties (catalogue, triggers, rehydration). It does not present Iceberg as a separate product or service; it is the preservation stewardship layer of the runtime.

**Evidence.** IPD-PD-1 (Iceberg Preservation Stewardship DEFINED); IR disposition (Iceberg recognised as the preservation stewardship layer of the ECOS runtime).

**Determination.** DP5-AC4 satisfied.

**Implication.** The naming matches the accepted disposition; no new service surface is claimed.

### 3.5 WS-S security dependencies disclosed

**Finding.** Historical access control, encryption, key stewardship and protected retention are WS-S scope, currently served by fail-closed placeholders that grant nothing. The corpus disclosed none of this.

**Evidence.** `internal/iceberg/hooks.go` (DenyAllHistoricalAccess, NoEncryptionHook, NoRetentionDowngrade, MemoryAuditSink); ISR-1..ISR-5 routed to WS-S; IPD-D10.

**Determination.** Disclosed in `recovery.html` ("explicit, fail-closed seams: nothing is granted, nothing is decrypted, nothing is trusted… the hardening belongs to a later security workstream"). DP5-AC5 satisfied.

**Implication.** The disclosure states absence honestly rather than implying security capability that does not exist (WSG-N7 negative check holds).

## 4. Mandatory distinction table (as executed in recovery.html)

| Operation | Documented meaning | Governed? |
|---|---|---|
| Reference | Inspect preserved material without changing anything | No state change |
| Replay | Verify a recorded execution by re-deriving it; divergence refused | Verification only |
| Reconstruct | Derive what a historical state was, from records that exist | Governed disclosure |
| Restore | Return preserved material to operational use | Governed; retired chains never restored |

## 5. Acceptance criteria assessment

| Criterion | Verdict | Note |
|---|---|---|
| DP5-AC1 — recovery operations have distinct documented contracts | PASS | §3.1, table §4 |
| DP5-AC2 — corruption produces explicit failure | PASS | §3.2 |
| DP5-AC3 — replay guarantees match accepted evidence | PASS | §3.3 |
| DP5-AC4 — Iceberg and Lattice responsibilities remain distinct | PASS | §3.4 |
| DP5-AC5 — WS-S security dependencies disclosed | PASS | §3.5 |

## 6. Routed items

| Item | Class | Route |
|---|---|---|
| `what-lattice-cannot-do.html` recovery-scope sentence (narrows recovery to the LRV refusal/retry story in a way that now reads inconsistently with the accepted preservation-recovery model) | CONFLICTING, hand-authored | **STOP — Authority direction required.** The page is an accepted "limits" statement; correcting it would restate an accepted boundary. Flagged in DP-D9 (DP-UC-03) and DP-D10. |
| Iceberg user-facing documentation depth (dedicated preservation page) | INCOMPLETE | FUTURE-DOC: one supplemented section is the honest floor; a dedicated page is future enrichment |
| Historical-access restrictions as a standing disclosure surface | MISSING | FUTURE-DOC (pre-WS-S the restriction is "nothing granted"; post-WS-S it becomes a real surface) |

## 7. Determination

**DP-5 Operational Recovery Documentation Preservation: EXECUTED.** Operational recovery is now user-visible with its four distinct contracts, its outcome model, its corruption posture and its security boundaries — all anchored to realised Iceberg evidence. The LRV story on the same page is preserved intact. One STOP item (the limits-page recovery-scope sentence) is flagged for Authority rather than silently corrected.
