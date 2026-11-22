# Prior Tranche — ECOS-F:1 (ECOS-F Tranche A)

> Authoritative inter-tranche reference, created at TA-10 lifecycle
> execution (ACTIVE → PRIOR) 2026-11-19 under closure authority
> TA-10-tranche-lifecycle-closure-determination.md, following TA-09
> (closure determination) and TA-09A (WP-08 disposition clarification).
> This file and `.fugue/state/ecos/tranche-map.md` are the only
> programme-continuity state in `.fugue/state/ecos/`; all ECOS-F:1
> tranche-local working-state artefacts were retired after their verbatim
> preservation at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/`.
>
> Supersession note (2026-11-19): this file previously recorded ECOS-E
> (Provider Expansion: Cognition & Memory — CLOSED 2026-11-06). The
> superseded ECOS-E inter-tranche reference is preserved losslessly at
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/state/prior-tranche-ECOS-E-superseded.md`;
> ECOS-E's durable closure records remain at
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/`. This replacement
> follows the Batch-O/Batch-P → ECOS-A → … → ECOS-CORE → ECOS-E closure
> precedent (each closure replaces the prior-tranche reference).

## Tranche Identifier

ECOS-F:1 — ECOS-F Tranche A, Foundation Delivery (megatranche/branch: ECOS;
programme: ECOS-ecosystem-expansion; DECOR anchor DECOR-ECOS.7 — ECOS-F
Tranche A Activation). Executed under Tranche A WP/TA/M identifiers (valid
historical identifiers per the 2026-11-19 methodology clarification); all
post-closure successor work uses canonical FM-M2 identifiers (ECOS-F-2:N).

## Tranche Name

ECOS-F Tranche A — Implementation Delivery (Lattice Record Foundation): the
first production-quality single-node implementation of Lattice — contract →
generated type → filesystem provider → persist → retrieve → validate →
integration success — as the first conformant implementation of the ratified
ECOS-F Part 2 architecture. Charter-of-record:
`ECOS-F/ECOS-F-TRANCHE-A-charter.md` APPROVED by TA-01 D-4 (CC-1…CC-5
binding; rulings TA-R1…TA-R4 binding). Lattice is an independent system
(own repository `~/dev/lattice`, module `github.com/chorais/lattice`); it
shares no build/module/deployment surface with Chorais or Chord (TA-R2);
governance records live in the ECOS-F history root.

## Closure Date

2026-11-19

## Closure Authority

`Tranche-A/TA-09-tranche-closure-authority-determination.md` — recorded
verbatim 2026-11-19: ECOS-F:1 **CLOSED WITH CONDITIONS**; CC-3 SATISFIED
(crosswalk accepted; CCR-STAGE-1..42 remain tracked); inheritance register
IC-1…IC-5 established; M-01 ACHIEVED; no successor opened. Supplemented by
`Tranche-A/TA-09A-wp08-disposition-clarification-determination.md`
(recorded verbatim 2026-11-19): WP-08 **SATISFIED BY SUCCESSOR ACTIVITY**
(M-01, accepted TA-08); CLOSED for charter/ratification/closure/inheritance
review purposes — all planned ECOS-F:1 work units possess explicit
disposition (TA-09A D-4). Lifecycle executed by
`Tranche-A/TA-10-tranche-lifecycle-closure-determination.md` (recorded
verbatim 2026-11-19): ACTIVE → PRIOR **EXECUTED**; Status CLOSED;
Disposition CLOSED WITH CONDITIONS; Outcome SUCCESSFUL; Milestone ACHIEVED.
Lifecycle sequence executed: reconciliation 2026-11-19
(`reconciliation-report.md`; disposition 14 RECORDED · 2 PARTIAL-RECORDED ·
0 UNRECORDED · 2 DEFERRED · 1 INFERRED; confidence +10 MEDIUM) → closure
determination (TA-09 + TA-09A) → lifecycle transition (TA-10). Note: no
separate ratification record exists for ECOS-F:1; TA-09's closure-with-
conditions determination carries the ratification posture explicitly
(M-01 ACCEPTED/ACHIEVED; no work package reopened; no drift).

## Closure Record Location

`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-A/` —
`ECOS-F-TRANCHE-A-charter.md` (programme level), `TRANCHE_OPEN_SUMMARY.md`,
`DECOR.md`, `session-log.md`, WP-01…WP-07 execution records and directives,
`TA-01/04/05/06/07/08/09/09A/10` determination records, `TSD-1`,
`M-01-first-implementation-milestone-demonstration-act.md` + record,
`reconciliation-report.md` (+ TA-09A addendum),
`BATCH_ECOS-F-A_CAPABILITY_ASSESSMENT.md`, preserved working state at
`../state/`. Results: `.../Tranche-A/results/` — **EMPTY**; verification
evidence exists as inline PASS lines in the WP/M-01 records plus the
2026-11-19 corroboration run recorded in the reconciliation report
(build/vet/test PASS, certification PASS 11/11 fixtures, regeneration
empty); the results-artefact gap is inherited as IC-5.

## Successor-Input Location

Inheritance register: TA-09 D-2, confirmed active by TA-10 D-3 — **IC-1**
CCR-STAGE-1..42 (CC-2 residual staged register derivations); **IC-2** CC-4
naming/instrument-form review items; **IC-3** CC-5 alignment items C-R7 +
OC-5; **IC-4** AQ-2 envelope evolution (future contract work —
contract-amendment path only); **IC-5** operational results-capture
discipline. Routing detail: `Tranche-A/reconciliation-report.md` Routing
Table (all destinations recorded; 0 UNKNOWN). Capability evaluation areas:
`Tranche-A/BATCH_ECOS-F-A_CAPABILITY_ASSESSMENT.md` (recommendation grade —
CA-1 restart re-read durability HIGH, CA-2 filesystem durability semantics,
CA-3 concurrency posture, CA-4 ULID issuance boundary). No successor charter
draft exists. **ECOS-F:2 is NOT OPENED** — TA-10 D-5: no successor tranche
is opened or inferred from closure of ECOS-F:1; separate authority required.
ECOS-G/H/I remain NOT OPENED.

## Standing Pauses

Tranche-specific pauses: the ten TA-R3 exclusion pauses (Discovery,
Understanding, Governance Runtime, Collections, Relationships, Federation,
Mesh, Placement, Recovery/Lifecycle Automation, Background Re-Evaluation)
are **TRIGGER COMPLETE and RETIRED from active tranche control** per TA-10
D-4 — their binding condition ("until the foundational assertion persistence
path has been proven") was satisfied by M-01/TA-08. Retirement of a pause is
not authorisation of work; future activity remains subject to
successor-tranche authority.

Inherited programme pauses carried forward unlifted (pauses expire only by
their own recorded authority acts): ADR-RX-01 IN FORCE; post-closure cluster
execution/activation/unfencing authority ungranted; xm8 freeze discipline
(frozen digest
`72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`);
HITL-3 five-fixture reference corpus as parse/IR regression sentinel;
O-R10 consensus-before-arbitration; certified-surface authority requirement
for ECOS provider-path/transport work (AD-ECOS-D-5-CS-01 — does not bind
independent Lattice record work); deterministic-path byte-identity
expectation; federated six-peer-root shape and frozen API surface (ECOS
platform side); protected-area rules (`docs/adr/`, `docs/design/`,
`docs/architecture/` approval-gated).

## Deferred Items (Inheritance Register — active obligations)

All explicitly routed, none silently lapsed (TA-09 D-2/D-3; TA-10 D-3):

1. **IC-1** — CCR-STAGE-1..42: field-level contract derivations for the 42
   register classes staged at WP-04 (Foundation Grade, TA-04 D-3). CC-2
   remains OPEN at programme level until discharged. Tracking register:
   Lattice `contracts/register.yaml` class-level-staged entries +
   `docs/contracts/generated/crosswalk.md`.
2. **IC-2** — CC-4: D2-5 instrument-form and singular/plural naming
   follow-ups (WP-04-AC16) — routed to future authority review.
3. **IC-3** — CC-5: ACA-07 §7 alignment items C-R7 and OC-5 — never touched
   during ECOS-F:1; tracked into successor charter.
4. **IC-4** — AQ-2: IA-01 Record Envelope extension (with RecordVersion /
   optimistic concurrency deferred alongside) — future contract work via
   the contract-amendment path only (TA-06 AQ-2 Review).
5. **IC-5** — Operational results-capture discipline: dedicated results
   artefacts at execution time (charter SC-5 gap).

Capability note: SC-2 restart re-read ("re-read after process restart") was
demonstrated only by mechanism inference, not by test — carried as CA-1 in
the capability assessment recommendation for successor integration-test
work.

## Capability Summary

From TA-08 D-3 (authority-accepted, verbatim): **IF-1** Canonical Contract
Register, **IF-2** Generated Contract Types, **IF-3** Generated Validators,
**IF-4** Generated Fixtures, **IF-5** Filesystem Persistence Provider,
**IF-6** Assertion Identity Management, **IF-7** Assertion Supersession
Model, **IF-8** Contract Certification Framework — all ESTABLISHED. M-01
demonstrated the full TA-01 D-8 milestone chain end-to-end (eight
demonstrations PASS; AC1…AC20 PASS; MSC-1…MSC-5) using the existing
implementation with zero code changes; TA-07 certification: 7 surfaces PASS,
11/11 fixtures certified, no contract drift. Verification posture
(corroboration 2026-11-19): build PASS, vet PASS, `go test ./... -count=1`
all packages ok, regeneration gate empty, certification PASS. Capability
assessment remains at recommendation grade (no capability determination was
generated by reconciliation); restart durability, filesystem durability
semantics, concurrency posture and ULID issuance boundary are queued for
successor evaluation. Contract corpus: register revision 1, 43 classes
(FA-ASSERTION promoted field-level; 42 staged as CCR-STAGE-1..42;
FABRIC-FF-A/B/C recorded under a separate FABRIC family).

## Final Disposition

**CLOSED — SUCCESSFUL** (CLOSED WITH CONDITIONS per TA-09 D-1; conditions =
the IC-1…IC-5 inheritance register, confirmed ACTIVE by TA-10 D-3).
DECOR-ECOS.7 closed with the tranche. Lattice transitioned from
Architecture Proof to Operational Foundation without detected contract
drift (TA-10 Programme Record). The ECOS-F programme is in inter-tranche
state: **AWAITING AUTHORITY DIRECTION**; no active tranche; next topology
position ECOS-F:2 (NOT OPENED, not inferred, not chartered) — opening
requires its own authority event under canonical FM-M2 identifiers.
