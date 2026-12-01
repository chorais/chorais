# ECOS-F:11:2 — D-6: M-11 Milestone Definition

> Work unit: ECOS-F:11:2 — Repository Capability Specification, executed
> under **AUTHORITY-ECOS-F-11-2-COMMISSION-01** (EFFECTUAL UPON ISSUE).
> Deliverable: D-6 M-11 Milestone Definition.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11 —
> Advanced Repository Capabilities · Executed 2026-12-01.
> Status: specification-only. PROVISIONAL pending Authority review at
> AUTHORITY-ECOS-F-11-2-REVIEW-01.

## 1. Scope and Mandate

This deliverable discharges **MO-11-1, MO-11-2 and MO-11-3** of
AUTHORITY-ECOS-F-11-2-COMMISSION-01: it defines the candidate acceptance
model for **M-11 "The Repository Is Manageable"**, the evidence
obligations across verification, certification and validation, and the
formal restart-chain obligation.

**Ratified by Authority (AD-11-9/AD-11-10, already effective):**

- M-11 is the governing milestone identifier for ECOS-F:11.
- The milestone title is **"The Repository Is Manageable"**.

**Not yet ratified (candidate-grade in this deliverable):**

- The milestone definition wording below.
- Every acceptance condition M11-1..M11-12.
- The RC-11 restart-chain formalisation as a milestone condition.

Per AD-11-11, the detailed acceptance model was explicitly deferred to
this work unit; per F11-R-7, premature milestone ratification is a
governing risk. Nothing in this deliverable constitutes milestone
achievement or acceptance-model ratification. Ratification is an
Authority act reserved to AUTHORITY-ECOS-F-11-2-REVIEW-01.

M-9 is **not** consumed here; M-9 belongs to the ECOS-F:13 completion
milestone and is not an F:11 alternative milestone.

## 2. Candidate Milestone Definition

**M-11 — The Repository Is Manageable**

> The certified Store seam, upon the certified registry architecture,
> admits advanced repository capability — supersession updates, terminal
> retirement, general enumeration, pagination and derived-index
> maintenance, under Registry Mode and the Repository Operations
> Authority posture (operative baseline OP-1..OP-5) — such that:
>
> the repository is manageable without rewriting its history
> (CR-5: chains extend, never rewrite); without changing its contracts
> except by versioned register pathway (CR-8); without redefining the
> certified seam (consumed, not redefined); without registry-driven
> empowerment; without identity, concurrency, snapshot, replication,
> sharding, federation or distributed semantics; and with every refused
> behaviour failing closed and every outcome deterministic and
> provider-equivalent.
>
> The SD-1 restart chain has re-run and discharged on every
> store-semantics change the capability introduced — mandatory
> re-execution, never assumed.

This wording is **PROVISIONAL / candidate-grade**. It mirrors the M-8
ratification pattern (F:10 D-3): a candidate presented to the Authority
for ratification, amendment or rejection.

## 3. Acceptance Conditions (M11-*) — candidate

Twelve conditions, mirroring the M8-1..M8-12 structural pattern. Each
condition is candidate-grade pending ratification.

| # | Condition | Content | Grade gate |
|---|---|---|---|
| M11-1 | Operative baseline realised | OP-1, OP-2, OP-3 (general enumeration), OP-4, OP-5, Registry Mode and the Repository Operations Authority posture are realised on the certified Store seam per D-1..D-3 | Implementation grade |
| M11-2 | Supersession model demonstrated | Update semantics (UPS-1..UPS-10) hold: single-current, total-order supersession, history retrievability, current-view resolution | Implementation + verification |
| M11-3 | Retirement model demonstrated | Delete semantics (DEL-1..DEL-10) hold: tombstone admission, terminal state, lineage completeness, no physical purge | Implementation + verification |
| M11-4 | General enumeration demonstrated | GE-1..GE-14 hold: class-agnostic listing, canonical order, read-only doctrine, retirement disclosure | Implementation + verification |
| M11-5 | Pagination demonstrated | PAG-1..PAG-10 hold: canonical-order cursors, determinism, bounds | Implementation + verification |
| M11-6 | Registry-mode conformance | RM-1..RM-12 hold: revision/class gating against CCR Revision 14 lineage, refusal atomicity, no registry-authority expansion | Implementation + verification |
| M11-7 | Three-provider equivalence | For identical populations and inputs, every specified operation yields identical outcomes across P-1/P-2/P-3 (INV-11-7; equivalence standard) | Verification grade |
| M11-8 | Dark corpus complete | Every refused behaviour (AR-8..AR-14) and every invariant violation (INV-11-1..INV-11-10) demonstrated fail-closed with correct ET typing (M8-12 precedent pattern, F:11 grade) | Verification grade |
| M11-9 | Verification gate passed | The D-5 §5 verification gate is fully discharged: all VT-11-1..VT-11-12 determinations issued, fixture corpus extended (VO-11-1), regression corpus clean (VO-11-5), repository truth demonstrated (VO-11-8) | Verification grade |
| M11-10 | Independent validation | The certified estate survives independent adversarial validation of all challenged claims — **Implemented ≠ Validated**; validation is the sole mechanism that converts implementation into validated capability (M8-10 precedent pattern) | Validation grade |
| M11-11 | Restart-chain discharged | RC-11-1..RC-11-3 discharged: the SD-1 restart chain has re-run and passed on every store-semantics change introduced by the realised capability — mandatory re-execution, never assumed | Verification grade (each change) |
| M11-12 | Boundary preservation | No cornerstone violation (PB-2..PB-5), no exclusion-boundary violation (D-4 §3), no CR-5/CR-8 violation, no registry-authority expansion, no new certification family (CP4-C1..C8 extension only) | All grades |

**M-11 is ACHIEVED only when every ratified condition is satisfied at
its governing grade** — including M11-10, which cannot be satisfied by
implementation or verification activity alone. This preserves the
F:10-established doctrine that milestone achievement follows validation,
never precedes it (F10-R-7 lineage; ISR SRF pattern).

## 4. Restart-Chain Formalisation (MO-11-3)

The restart-chain obligation, recorded at P-01 D-6 ("restart chain re-run
per SD-1 on every store-semantics change") and POST-7-RESTART
RESTART-BASELINE-01 (SD-1 restart chain, 11 phases), is formalised as a
milestone-bound obligation:

| Req | Formalisation |
|---|---|
| RC-11-1 | **Trigger**: the SD-1 restart chain (11 phases) must re-execute on **every store-semantics change** introduced by F:11 realisation — the update, delete, enumeration-extension, pagination and index surfaces each constitute store-semantics changes. Re-execution is mandatory; it is never assumed, never inherited, never substituted by regression evidence alone. |
| RC-11-2 | **Discharge record**: each re-execution produces a recorded discharge (chain phases executed, outcome, commit and gate context) as part of EV-11-I. An undocumented re-execution does not discharge the obligation. |
| RC-11-3 | **Milestone binding**: RC-11-1..RC-11-2 are bound as acceptance condition **M11-11**. M-11 cannot be achieved while any store-semantics change lacks a recorded restart-chain discharge. |

The restart chain is an obligation of **execution and record**, not a
new chain definition: the chain itself (11 phases) remains the recorded
programme baseline and is consumed, not redefined — the same posture the
Store seam holds under CC-11-1.

## 5. Evidence Obligations (MO-11-2)

Evidence required for eventual M-11 achievement, mapped to the F:11
evidence-class architecture (D-5 §2) and the CP4 floor:

| Grade | Evidence estate | CP4 linkage |
|---|---|---|
| Verification | EV-11-B (golden: UPS/DEL/GE/PAG/RM/IDX across three providers) · EV-11-X (dark: AR refusals + invariant violations, M8-12 pattern) · EV-11-I (integration chains incl. RC-11 discharge) · EV-11-O (operational records, non-assessment separation, repository-truth lineage) | CP4-C6 (provider and restart certification — extended, not replaced); CP4-C8 (repository truth inspection — extended) |
| Certification | The verification estate assembled and examined per the F:10 certification pattern; CP4-C1..CP4-C8 revalidated at certification grade on the extended estate; no new certification family | CP4 floor continuity (CB-5) |
| Validation | Independent adversarial challenge of the certified claims (M11-10); certification conclusions consumed as propositions, not evidence | Implemented ≠ Validated |

The F:10 lifecycle pattern — definition → boundary → specification →
realisation → verification → certification → validation → closure — is
the governing pattern for M-11 disposition; ISR precedent is consumed as
pattern precedent only (BC-11-1), not as substitute evidence.

## 6. Milestone Disposition Model

| Status | Reached when |
|---|---|
| **UNACHIEVED** (current, by definition) | Now — the acceptance model is not yet ratified and no implementation exists |
| **ACHIEVED** | The Authority determines M-11 ACHIEVED only after (a) the acceptance model is ratified, (b) all ratified conditions are satisfied at governing grade, and (c) M11-10 independent validation completes successfully — mirroring the AUTHORITY-ECOS-F-10-V-01-REVIEW-01 pattern |

No intermediate status (e.g. "conditionally achieved") is recognised.
This prevents the F11-R-7 failure mode: partial satisfaction of
acceptance conditions can never be read as milestone achievement.

## 7. Traceability

| Element | Source |
|---|---|
| Milestone identifier + title (ratified) | AUTHORITY-ECOS-F-11-REVIEW-01 AD-11-9/AD-11-10 |
| Acceptance-model deferral to this work unit | AD-11-11 |
| M-11 lineage | P-01 D-6 (OP-1..OP-5 certified; restart chain re-run per SD-1); P-03 L480-486 (extended repository surfaces map to M-11) |
| SD-1 restart chain (11 phases) | POST-7-RESTART RESTART-BASELINE-01 |
| Acceptance-model structure | M8-1..M8-12 pattern (F:10); M8-10/M8-12 disposition patterns |
| Evidence architecture | D-5 §2 (EV-11-B/X/I/O); CP4-C1..C8 (CB-5) |
| Anti-prematurity | F11-R-7 (D-4 §7); §6 disposition model |

---
*End of D-6. PROVISIONAL pending AUTHORITY-ECOS-F-11-2-REVIEW-01.*
