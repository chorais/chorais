# ECOS-F Tranche A Charter

Status: PROPOSED — DRAFT
Authority: NOT APPROVED (a charter never authorises its own use; opening
authority is exercised separately per ACA-07 D-10 with the tranche-open
act)
Prepared under: Tranche A Opening Preparation (2026-11-18)
Authority basis:

```text
ACA-07   Part 2 Architecture Closure & Reconciliation (D-9/D-10 opening authority)
ACA-09   Doctrine & Artefact Authority (READY WITH CONDITIONS; RC-2)
ACA-10   Resolution Failure Doctrine (RC-1 discharged)
ACA-11   Feasibility, External Concepts & Future Capability Review
RRA-01   Register Reconciliation & Ownership Recording (readiness baseline)
ACA-12   Final Tranche A Readiness Review (READY WITH CONDITIONS)
```

System under implementation: **Lattice** — an independent system with its
own technology considerations and choices, separate from Chorais and
Chord; governance and execution linked to the ECOS work stream as an
output of ECOS-F.

---

# 1. Mandate

Prove the foundational record path of Lattice: from repository bootstrap
through canonical contract generation to a validated, persisted,
integration-tested **Assertion persistence path** — the first conformant
implementation of the ratified architecture on the ratified technology
selection.

# 2. Strategic Objective

Transition ECOS-F from Architecture Completion to Implementation
Delivery by executing Tranche A as a record-foundation tranche:
everything needed to persist an Assertion canonically, and nothing that
presumes the layers built on top of it.

# 3. Capability Objective

At tranche close, the following shall exist and pass:

```text
A Lattice repository structured per WP-01.
A Go module per WP-03.
Canonical contract artefacts generated from ADR-0140 per WP-04.
A filesystem persistence provider per WP-05.
An end-to-end Assertion persistence path per WP-06:
  create → persist → read back → re-read after process restart.
Contract validation per WP-07 (schema conformance + doctrine invariants).
Integration test execution per WP-08 (real store, no mocked persistence).
```

# 4. Scope

## In Scope

- Repository structure and Go module bootstrap (WP-01, WP-03).
- Contract strategy and ADR-0140 contract generation (WP-02, WP-04).
- Filesystem persistence provider (WP-05).
- Assertion persistence path (WP-06).
- Contract validation and integration tests (WP-07, WP-08).
- Tranche A governance records (charter, WP records, session log,
  test results) in the ECOS-F history root.

## Out of Scope (Explicit Exclusions)

The following are excluded **until the foundational assertion
persistence path has been proven**:

```text
Discovery
Understanding
Governance Runtime
Collections
Relationships
Federation
Mesh
Placement
Recovery
Background Processing
```

Additionally out of scope:

- Any Chorais or Chord integration surface (Lattice is independent;
  integration via agreed fabric contracts is later-tranche work per
  ADR-0142).
- Storage engines beyond the filesystem provider (later tranche, behind
  the provider contract).
- Containerisation/orchestration (permitted later without architecture
  impact; not built here).
- Any network service surface beyond local record operations.

# 5. ACA-12 Conditions Incorporated (CC-1…CC-5)

Per ACA-12, the following conditions are carried into this charter as
tracked items — none is architectural; all MUST NOT silently lapse:

```text
CC-1  The ACA-07 build-time Conditions 1..7 are adopted into this
      charter at tranche-open and are binding on all work packages.

CC-2  ADR-0140 Follow-On F-4 — Canonical Contract Register field-level
      production (including F-F class contracts) — is a tracked
      Tranche A work item; WP-04 execution feeds it. The register
      (`.fugue/work/adr-extraction/canonical-contract-register.md`)
      is extended as classes are contracted, remaining a derived,
      non-authoritative artefact under ADR-0140.

CC-3  G-3 crosswalk acceptance is a tracked Tranche A work item;
      executed against the WP-04 contract outputs.

CC-4  The D2-5 instrument-form and singular/plural class-naming flags
      (ADR-0140 annotation) are resolved through WP-04/F-4 production
      or routed to a future authority review — never silently lapsed.

CC-5  ACA-07 §7 alignment items — perspective-model §2 C-R7 and the
      OC-5 Engram Refresh/Evolution vocabulary flag — are carried as
      charter alignment work and recorded when touched.
```

# 6. Governance Rulings Proposed at Activation

To be confirmed verbatim at the tranche-open act (R-IDs per repository
convention); proposed content:

```text
TA-R1  Technology selection binds: Go (PD-01), filesystem persistence
       provider (PD-02), single static binary runtime (PD-03),
       contract-first testing (PD-04), trunk-based serial workflow
       (PD-05) — per the Technology Selection Analysis Report
       (2026-11-18).
TA-R2  Lattice implementation shares no build, module or deployment
       surface with Chorais or Chord; governance records live in the
       ECOS-F history root; the Lattice repository carries no Fugue
       machinery.
TA-R3  The explicit exclusions (§4) are standing pauses for this
       tranche: no excluded surface may be built, scaffolded or
       stubbed beyond what contract generation mechanically requires.
TA-R4  Serial work-package discipline: WP-01…WP-08 execute in order;
       a WP closes only with its record and passing tests.
```

# 7. Work Packages

| WP | Title | Summary | Depends on |
|---|---|---|---|
| WP-01 | Repository Structure | Establish the Lattice repository skeleton | — |
| WP-02 | Contract Strategy | Define contract representation, generation approach, error taxonomy | WP-01 |
| WP-03 | Go Module Bootstrap | `go.mod`, module path (TSD-1), baseline build + test harness | WP-01 |
| WP-04 | ADR-0140 Contract Generation | Canonical object schema → Go contract types; F-4/F-F feed; CC-2/CC-3/CC-4 surfaces | WP-02, WP-03 |
| WP-05 | Filesystem Persistence Provider | Provider interface + filesystem implementation; PSU-002 concurrency/versioning posture; durability semantics (TSD-3) | WP-04 |
| WP-06 | Assertion Persistence Path | End-to-end assertion create → persist → read back → restart re-read | WP-05 |
| WP-07 | Contract Validation | Schema conformance + doctrine invariants as executable tests | WP-04, WP-06 |
| WP-08 | Integration Test Execution | Full lifecycle suite on a real store; results recorded | WP-06, WP-07 |

# 8. Success Criteria

```text
SC-1  All eight work packages closed with records and passing tests.
SC-2  An Assertion created through the WP-06 path conforms to the
      ADR-0140 canonical schema, validates under WP-07, persists
      through the WP-05 provider, and survives process restart.
SC-3  CC-1…CC-5 are all addressed: Conditions 1..7 adopted; F-4/F-F
      progressed; G-3 executed or explicitly routed; D2-5 resolved or
      routed; alignment items recorded.
SC-4  No excluded surface exists in the repository beyond mechanical
      contract-generation artefacts.
SC-5  The tranche record set (session log, WP records, test results)
      is complete in the ECOS-F history root.
```

# 9. Risks

```text
R-1  Contract-generation determinism — mitigated by the PD-05
     regeneration gate (regenerate → diff → empty).
R-2  Filesystem durability semantics — mitigated by explicit, testable
     durability guarantees in WP-05 (TSD-3).
R-3  Scope pressure toward excluded surfaces — mitigated by TA-R3 and
     the standing pauses in §4.
R-4  Identity posture minimalism — flagged as platform-doctrine
     observation (FC-15); no network surface exists in-scope to expose.
```

# 10. Record Locations

```text
Charter:            ECOS-F/ECOS-F-TRANCHE-A-charter.md (this file)
Technology report:  ECOS-F/technology-selection-analysis-report.md
Preparation record: ECOS-F/ECOS-F-TRANCHE-A-opening-preparation-record.md
Session log / DECOR / tranche records: created at tranche-open
Repository:         ~/dev/lattice (independent; no .fugue machinery)
```

## Tranche-Open Ratification Annotation (2026-11-18)

```text
Status:   APPROVED (was PROPOSED — DRAFT)
By:       ECOS-F TA-01 D-4 — "The proposed Tranche A Charter is approved."
          (with mandatory conditions CC-1…CC-5; verbatim act at
          ECOS-F/ECOS-F-TA-01-tranche-a-opening-authority-act.md)
Effect:   This charter is the charter-of-record for ECOS-F Tranche A,
          opened 2026-11-18 (DECOR-ECOS.7). The §6 proposed rulings
          TA-R1…TA-R4 are confirmed binding at activation. §5 CC-1…CC-5
          are binding tracked conditions per TA-01 D-4. §4 exclusions are
          standing pauses per TA-R3, binding until the assertion
          persistence path is proven.
Records:  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-A/
```

The body above is preserved unaltered; this annotation is addendum-only.

## End Of Proposed Charter
