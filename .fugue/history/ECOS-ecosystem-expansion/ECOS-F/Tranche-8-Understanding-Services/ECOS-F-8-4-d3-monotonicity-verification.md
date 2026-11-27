# ECOS-F:8:4 — D-3 Monotonicity Verification

> Work unit: **ECOS-F:8:4** — Provenance Carriage.
> Commission: **AUTHORITY-ECOS-F-8-4-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-4-commission-authority-act.md`). Date: 2026-11-27.
>
> **CONSUMPTION / SPECIFICATION RECORD.** This deliverable verifies
> **CR-5 compliance** (commission §2/D-3): append-only lineage — extend
> only, never rewrite — in every lifecycle scenario of the Understanding
> Artefact. Verification is by scenario analysis against the certified
> carriage law and the :8:1 invariant catalogue; it implements no code,
> creates no trust records, amends no doctrine.

---

## 1. Verified property

**CR-5** (D-CON-1): the provenance chain of an admitted identity is
append-only for the life of that identity — no element is rewritten,
reordered or deleted after admission (INV-8-7; ADR-0157 D-6 "preserved
and extended, never replaced"). Verification is machine-checkable by the
certified mechanism class **C** (chain check; :8:1 D-6 check-mechanism
classes): any observed chain rewrite is a typed invariant failure (CR-5
violation), never a corrected state (:8:1 D-3 §3).

## 2. Scenario verification matrix

Each scenario states the monotonic outcome and its verification. In
every scenario, `chain(t)` denotes the record's provenance chain state
at time t; the property verified is `chain(t) ⊇ chain(t₀)` with element
immutability for all t after admission, i.e. append-only.

| # | Scenario | Expected monotonic behaviour | Verification & trace |
|---|---|---|---|
| S-1 | **Initial admission** | Record admitted with its complete six-element floor; that chain is the baseline; it can only grow | Floor validated at Validate (V-2); INV-8-7 baseline; ADR-0157 D-5 |
| S-2 | **Enrichment (MAY-travel)** | Advisory enrichment is appended; floor elements are never replaced, reordered or deleted; enrichment is consumed read-only | ADR-0157 D-5 MAY-travel; INV-8-7/8-10; :8:1 D-3 §2 |
| S-3 | **Identity-constituting event (new version)** | New version = new identity (L-3) with its own chain; predecessor chain is never rewritten, merged or deleted; linkage by R-C2 lineage references (`supersedes`/`derived_from`) | INV-8-4/8-6; ADR-0151 D-3/D-4; :8:1 D-3 §3 |
| S-4 | **Predecessor after succession** | The predecessor identity persists with its chain exactly as it was at its last admission; the succession event appears in the *successor's* chain, never as an edit to the predecessor's | INV-8-6; ADR-0151 D-3 (old persists, never rewritten) |
| S-5 | **Replay** | Replay re-derives; it produces evidence of determinism and never amends the original record's chain; replay evidence records, if persisted, enter through admission themselves | R-1..R-6; INV-8-22; :8:0 D-7 §4; :8:1 D-3 §3 |
| S-6 | **Admission denial** | A denied candidate persists nothing — there is no chain to rewrite; re-submission constructs a fresh candidate | INV-8-13; ECOS-CON-ADM-01; :8:1 D-4 §5 |
| S-7 | **Retirement / availability transition** | Never alters identity or provenance — the chain is untouched by lifecycle availability state | INV-8-5; ADR-0151 D-6 |
| S-8 | **Use-time consumption** | Every consumer reads the chain read-only; no consumer mutates, rewrites or re-classifies it | INV-8-10; ADR-0157 D-5/D-6 |
| S-9 | **Rewrite attempt (adversarial)** | Detected as a typed invariant failure (CR-5 violation) — fail closed; the record is not silently "repaired"; the violation is surfaced, not absorbed | INV-8-7 mechanism class C; :8:1 D-6 I-B |
| S-10 | **Must-not-travel content appended** | A chain extension carrying trust verdict/grant/interpretation/acceptance is rejected — typed invariant failure; the record is inadmissible (V-4) | INV-8-8; ADR-0157 D-5; :8:1 D-4 §3 V-4 |
| S-11 | **Restart / provider change** | Chain state is provider-independent and restart-stable: persisted records stay conformant; no re-derivation mutates stored chains | INV-8-24; CP4-C6; `register.yaml` supported_revisions posture (Revisions 1–13 remain supported; persisted records stay conformant — L68–69, L151) |
| S-12 | **Register revision context** | The record's provenance block realises the Revision 14-declared `provenance_chain` machinery; compatibility is declarative — no chain element is re-encoded across revisions | `register.yaml` `revision: 14` (L29); `provenance_chain` L222–307; AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 F-4 (no provenance incompatibility) |

## 3. Rewrite detection

Detection is the failure semantics (ADR-0151 D-4 posture, consumed by
analogy at the class's own chain): a chain state that fails to
superset-and-preserve the admitted baseline is a **typed CR-5 violation**
(INV-8-7, mechanism class C). There is no repair path, no partial-lineage
exception, and no ambiguity default open — the violation fails closed.

## 4. Revision 14 compatibility (C-3)

- The Canonical Contract Register is at **Revision 14**
  (`register.yaml` L29: `revision: 14`; `supported_revisions` L151
  includes 14; Revision 14 changelog comment L43–69 declares the
  Registry Seam activation with "no field or class contract change, no
  source record amended").
- The `provenance_chain` machinery (PR-1..PR-6 answering surfaces,
  `must-answer` carriage model, FF-9 posture) was **introduced at
  Revision 13** (changelog comment L70–91) and is carried unchanged at
  Revision 14 — the class's carriage model consumes exactly this
  declaration (`register.yaml` `provenance_chain` L222–307).
- The Registry Seam is pinned to Revision 14 at construction and refuses
  any other revision (`seam.go` L51–60: `const RegisterRevision = 14`;
  construction refusal L187–192) — every resolution the class's records
  participate in occurs against the pinned revision.
- AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 F-4: "no provenance
  incompatibility" between Revision 12 and Revision 14; Revision 14 is
  the governing register baseline for successor ECOS work (D-4; AN-2).
  RC-1 is CLOSED (`../../AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01.md` §4).

## 5. Certification contact (C-5)

| Claim | Contact |
|---|---|
| **M6-4** | §1 property + §2 scenario matrix are the monotonicity verification substance of M6-4 (evidence package: D-6 of this work unit) |
| **M6-8** | S-8/S-10 — read-only consumption and must-not-travel screening keep trust out of chains |
| **CP4-C3** | Trust consumption floor consumed unchanged; monotonicity never gates or grades trust |
| **CP4-C6** | S-11 — provider- and restart-stable chain conformance |

*End of D-3.*
