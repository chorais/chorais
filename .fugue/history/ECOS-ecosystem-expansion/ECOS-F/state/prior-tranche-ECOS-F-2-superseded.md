# Prior Tranche — ECOS-F:2 (Persistence Portability & Provider Validation)

> Authoritative inter-tranche reference, created at lifecycle
> transition (ACTIVE → PRIOR) execution 2026-11-19 under closure
> authority `ECOS-F-2-tranche-closure-determination.md` (D-2), following
> acceptance of `ECOS-F-2-M-01-persistence-portability-milestone-`
> `acceptance.md` (M-01 ACHIEVED) and the ECOS-F:2 reconciliation
> review. This file and `.fugue/state/ecos/tranche-map.md` are the only
> programme-continuity state in `.fugue/state/ecos/`; all ECOS-F:2
> tranche-local working-state artefacts were retired after their verbatim
> preservation at
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/tranche-2/`.
>
> Supersession note (2026-11-19): this file previously recorded ECOS-F:1
> (ECOS-F Tranche A, Foundation Delivery — CLOSED WITH CONDITIONS ·
> SUCCESSFUL 2026-11-19). The superseded ECOS-F:1 inter-tranche reference
> is preserved losslessly at
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/prior-tranche-ECOS-F-1-superseded.md`;
> ECOS-F:1's durable closure records remain at
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-A/` and
> `ECOS-F/state/`. This replacement follows the Batch-O/Batch-P →
> ECOS-A → … → ECOS-E → ECOS-F:1 closure precedent (each closure
> replaces the prior-tranche reference).

## Tranche Identifier

ECOS-F:2 — Persistence Portability & Provider Validation (megatranche/
branch: ECOS; programme: ECOS-ecosystem-expansion; DECOR anchor
DECOR-ECOS.8 — ECOS-F:2 Activation; opened 2026-11-19 under TA-11
Successor Tranche Opening Authority Determination). Work units and
milestone use canonical FM-M2 identifiers (ECOS-F:2:N work units /
ECOS-F:2:M-N milestones), per the FM-M2 Tranche Identity & Work Unit
Naming Clarification 2026-11-19.

## Tranche Name

ECOS-F:2 — Persistence Portability & Provider Validation: prove that
Lattice has a persistence architecture, not merely a filesystem
implementation — Filesystem, SQLite and PostgreSQL must all satisfy the
same contract chain (Register → generated types/validators/fixtures →
certification) without provider-specific interpretation (TA-11 D-2).
Charter-of-record:
`Tranche-2-Persistence-Portability-Provider-Validation/ECOS-F-2-charter.md`
assembled under ECOS-F:2:0 (work units ECOS-F:2:1..2:6; milestone
ECOS-F:2:M-01; success criteria SC-1..SC-9; rulings E2-R1..E2-R4).
Lattice is an independent system (own repository `~/dev/lattice`, module
`github.com/chorais/lattice`); governance records live in the ECOS-F
history root.

## Closure Date

2026-11-19

## Closure Authority

`Tranche-2-Persistence-Portability-Provider-Validation/ECOS-F-2-tranche-`
`closure-determination.md` — recorded verbatim 2026-11-19: ECOS-F:2
**CLOSED — SUCCESSFUL** (D-1); D-3 records Status CLOSED / Outcome
SUCCESSFUL / M-01 ACHIEVED; D-2 directs lifecycle transition ACTIVE →
PRIOR upon execution of closure lifecycle activities. Grounded in
`Tranche-2-Persistence-Portability-Provider-Validation/ECOS-F-2-M-01-`
`persistence-portability-milestone-acceptance.md` (recorded verbatim
2026-11-19): ECOS-F:2:M-01 **ACHIEVED** (D-1/D-2 — Persistence
Portability ACHIEVED, Provider Validation ACHIEVED, Cross-Provider
Equivalence CERTIFIED, Restart Behaviour CERTIFIED; no milestone element
remains inferred), following the reconciliation review
(`ECOS-F-2-reconciliation-review-commission.md` +
`ECOS-F-2-reconciliation-report.md`: 8/8 items RECORDED · 0 UNRECORDED ·
0 UNDECLARED; RQ-1..RQ-5 answered; SC-1..SC-9 9/9 SATISFIED; M-01
acceptance + closure recommended). Lifecycle transition executed
2026-11-19 per closure D-2, following the ECOS-F:1 TA-10 precedent.

## Closure Record Location

`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-2-Persistence-`
`Portability-Provider-Validation/` — `ECOS-F-2-charter.md`, `DECOR.md`,
`session-log.md`, commissions ECOS-F:2:0..2:6, six execution records,
six disposition records, reconciliation commission + report, M-01
acceptance record, closure determination record, closure-readiness /
closure-recommendation / reconciliation-package / inheritance /
open-items / successor-prep / record-integrity deliverables, and
preserved working state at `../state/tranche-2/`
(active-tranche.md, tranche-decor.md, tranche-open-report.md). Results:
`.../Tranche-2-Persistence-Portability-Provider-Validation/results/` —
22 artefacts (21 machine-measured conformance/equivalence/restart/
certification/record-integrity YAML + 1 manifest) under the IC-5
discipline from first execution. Provider docs and handoff packages
live in the lattice repo (`docs/providers/`).

## Successor-Input Location

Inheritance position (ECOS-F:2:6 D-1/D-2 — every inherited obligation
possesses Status/Destination/Rationale; nothing silently lapses):

```text
IC-1  CCR-STAGE-1..42   DEFERRED — routed onward (charter §9);
                        field-level register derivations remain the
                        contract-capable bottleneck
IC-2  CC-4 naming flags CARRY — routed onward to future authority review
IC-3  CC-5 (C-R7, OC-5) CARRY — routed onward, tracked into successor
                        charter
IC-4  AQ-2 envelope     CARRY — future contract work via the
      evolution         contract-amendment path only
IC-5  Results Capture   BINDING — verified compliant across ECOS-F:2;
      Discipline        remains mandatory for all successor work units
CA-1  Restart / Re-Read CLOSED — Demonstrated · Measured · Certified
      Validation        by ECOS-F:2:5 (D-2); no longer inherited
```

Successor-facing statement: the Open Items Register (ECOS-F:2:6
deliverable D-2, tranche directory). Capability candidates A..D
(recorded, no selection, no opening): A Register Expansion (discharges
IC-1; recommended first), B Record Envelope & Lifecycle (partial IC-4,
OP-13/OP-14; pairable with A), C Persistence Capability Extension
(OP-1..OP-7 subset; harness reusable; new fixtures = contract-capable
activity), D Discovery / Relationships / Collections (OP-15/OP-16;
highest scope risk, sequenced last). Post-closure strategic assessment
(closure D-6): `ECOS-F/ECOS-F-post-closure-strategic-assessment.md`
(topics A..D; Knowledge Platform vs Knowledge Corpus distinguished;
recommendations only). **No successor tranche is opened — ECOS-F:3+ is
NOT OPENED, not inferred, not chartered; separate authority required.**
ECOS-G, ECOS-H and ECOS-I remain NOT OPENED.

## Standing Pauses

Tranche-specific pauses: none to retire — ECOS-F:2 created no
tranche-specific pauses. The ECOS-F:1 TA-R3 exclusion pauses remain
TRIGGER COMPLETE and RETIRED (TA-10 D-4; TA-11 D-8) — retirement is not
authorisation of work.

Inherited programme pauses carried forward unlifted (pauses expire only
by their own recorded authority acts): ADR-RX-01 IN FORCE; post-closure
cluster execution/activation/unfencing authority ungranted; xm8 freeze
discipline (frozen digest
`72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`);
HITL-3 five-fixture reference corpus as parse/IR regression sentinel;
O-R10 consensus-before-arbitration; certified-surface authority
requirement for ECOS provider-path/transport work (AD-ECOS-D-5-CS-01 —
does not bind independent Lattice record work); deterministic-path
byte-identity expectation; federated six-peer-root shape and frozen API
surface (ECOS platform side); protected-area rules (`docs/adr/`,
`docs/design/`, `docs/architecture/` approval-gated).

Standing directives carried forward:

```text
SD-1 (ECOS-F:2:3 disposition D-11, 2026-11-19) PostgreSQL standing
  regression and certification directive: whenever implementation,
  maintenance, enhancement, defect correction, certification activity
  or regression assessment requires PostgreSQL-backed verification, the
  PostgreSQL server shall be started and made available for test
  execution. Continuous running NOT required; the provider shall remain
  Testable, Reproducible, Re-Certifiable throughout its lifecycle. The
  server is execution infrastructure, not authoritative programme state
  (D-10).
```

## Deferred Items (Inheritance Register — explicit destinations)

All explicitly routed per the ECOS-F:2:6 inheritance disposition
register (ACCEPTED, D-2), none silently lapsed:

1. **IC-1** — CCR-STAGE-1..42: DEFERRED, routed onward (charter §9);
   CC-2 remains OPEN at programme level until discharged. Tracking
   register: Lattice `contracts/register.yaml` class-level-staged
   entries + `docs/contracts/generated/crosswalk.md`.
2. **IC-2** — CC-4 naming/instrument-form flags: CARRY, routed onward to
   future authority review.
3. **IC-3** — CC-5 alignment items C-R7 + OC-5: CARRY, tracked into
   successor charter.
4. **IC-4** — AQ-2 envelope evolution (with RecordVersion / optimistic
   concurrency OP-7 deferred alongside): CARRY, future contract work
   via the contract-amendment path only.
5. **IC-5** — Results Capture Discipline: BINDING, verified compliant
   across ECOS-F:2:1..2:6; remains mandatory for all remaining work
   units.
6. **CA-1** — Restart / Re-Read Validation: CLOSED by ECOS-F:2:5 (D-2)
   — Demonstrated, Measured, Certified; no longer an inheritance.

## Capability Summary

Implemented and certified surface — the entire implemented provider and
interface surface, accepted as authoritative (ECOS-F:2:4 D-5/D-6):

```text
IA-1  Persist                          IA-6  Provider Certification
IA-2  Retrieve                         IA-7  ET-1 Classification
IA-3  Exists                           IA-8  ET-2 Classification
IA-4  Conformance Execution            IA-9  Rule Identity Verification
IA-5  Provider Equivalence             IA-10 Restart/Revalidation
      Verification                            Readiness
```

Certified provider set (all through the provider-neutral conformance
harness, one certification surface): **Filesystem**, **SQLite**,
**PostgreSQL**. Certified corpus: 11 generated fixtures, complete
corpus execution across all providers. Equivalence: 3/3 provider pairs
(Filesystem ↔ SQLite, Filesystem ↔ PostgreSQL, SQLite ↔ PostgreSQL),
zero divergences, corpus-wide agreement in verdict, error
classification and rule identity (E2-R1), preserved across complete
process shutdown and restart (ECOS-F:2:5 — byte-identity, SHA-256,
contract validity; cross-provider restart equivalence 3/3 pairs AGREE).
Contract corpus: register revision 1, 43 classes (FA-ASSERTION
field-level; 42 staged as CCR-STAGE-1..42; FABRIC-FF-A/B/C recorded
under a separate FABRIC family). Outstanding capability remains
explicitly bounded as OP-1..OP-16 (absent, deferred or routed) and
shall not be represented as implemented capability. Verification
posture (fresh machine-measured run 2026-11-19, recorded at
reconciliation): regeneration gate PASS (empty diff), Register
revision 1 unchanged, linkage/index 11/11, taxonomy/path/drift PASS,
fixtures 11/11, CERTIFICATION PASS, build/vet PASS, `go test ./...`
exit 0 (9 packages ok; postgres suite skips cleanly per SD-1 — server
stopped).

## Final Disposition

**CLOSED — SUCCESSFUL** (closure determination D-1/D-3; M-01 ACHIEVED).
DECOR-ECOS.8 closed with the tranche. Lattice persistence transitioned
from Architectural Claim to **Certified Multi-Provider Capability**
(closure D-4: CERTIFIED · CHARACTERISED · BOUNDED · RESTART-VALIDATED
for the implemented provider surface). The ECOS-F programme is in
inter-tranche state: **AWAITING AUTHORITY DIRECTION**; no active
tranche; the post-closure strategic assessment (closure D-6) is
recorded at `ECOS-F/ECOS-F-post-closure-strategic-assessment.md` —
recommendations only, opens nothing; next topology position ECOS-F:3+
(NOT OPENED, not inferred, not chartered) — opening requires its own
authority event under canonical FM-M2 identifiers.
