# ECOS-F

## Part 2 Platform Decision Ratification Record

### ACA-05 — Pre-Tranche-A Platform Decision Ratification

Status: Authoritative decision record produced under **ACA-05**. The Authority has ratified the four pre-Tranche-A platform decisions and granted reconciliation authority against `part2-platform-decision-position-assessment.md` (this programme history), with remaining open issues to be recorded.

Nature: Records authority determinations only. Selects no technology, vendor, framework or library. Creates no ADR, opens no tranche, commences no implementation, reopens no Part 1 doctrine, closes no register item other than the four decision gates named by the Act.

Provenance convention:

```text
[RATIFIED]   wording from the Authority's Act, recorded
             as authoritative
[ADOPTED]    content from the position assessment,
             adopted under the Act's reconciliation
             grant and recorded as authoritative
[NOTE]       non-authoritative contextual annotation
```

---

# Decision P-01 — Record Authoritative

## Ratified Position

```text
[RATIFIED] P-01.1  Lattice is Record Authoritative,
                   not Graph Authoritative.

[RATIFIED] P-01.2  Derived structures are
                   non-authoritative.

[RATIFIED] P-01.3  Graphs, indexes, caches and
                   materialised views are restoreable.

[RATIFIED] P-01.4  Derived structures are prohibited
                   from authority or visibility
                   evaluation paths.
```

## Reconciled Position (adopted under the Act's reconciliation grant)

```text
[ADOPTED]  P-01.5  All knowledge constructs within Lattice
                   are represented as records: Assertions,
                   Relationships, Collections, Engrams,
                   Perspectives, Understanding and
                   Governance Artefacts — including
                   relationships themselves.

[ADOPTED]  P-01.6  A relationship is not infrastructure.
                   A relationship is knowledge.
                   Relationships are records.
                   Graphs are derived views.

[ADOPTED]  P-01.7  Authoritative persistence stores
                   records. Graphs, indexes, caches,
                   traversal structures and materialised
                   views are derived artefacts.

[ADOPTED]  P-01.8  Deletion invariant: deletion of any
                   graph, index or materialised view must
                   not result in loss of authoritative
                   knowledge. Authoritative state must be
                   reconstructible exclusively from
                   persisted records.

[ADOPTED]  P-01.9  Derived-never-governs: no derived
                   structure may serve as the evaluation
                   path for visibility or authority
                   decisions, and no derived structure may
                   be a source of governance or authority
                   meaning (C-7 alignment: evaluation-
                   at-access with no caching past the
                   event; LC-3 analogue: derived never
                   governs).

[ADOPTED]  P-01.10 Storage criteria: any selected storage
                   technology must support contract-grade
                   persistence, reference integrity,
                   ordered recovery, replay-first
                   restoration, versioned records and
                   distributed scale — without requiring
                   graph storage as the source of truth.
```

## Recorded Notes

```text
[NOTE]  N-01  "Distributed scale" (P-01.10) is read as
              scale-capability, not distributed operation:
              Tranche A is single-estate; distributed
              machinery is Tranche B+ (readiness assessment
              §1.1).

[NOTE]  N-02  Storage criteria are criteria, not a
              selection. No storage engine, product,
              vendor or framework is selected by this
              record.
```

## Remaining Open Issues

```text
OPEN-1  F12-OQ2 (relationship aggregates as First-Class
        Artefacts vs Materialised Views vs Operational
        Optimisations) remains OPEN. P-01 does not
        disposition it. The ratified position is
        consistent with the Materialised View /
        Operational Optimisation readings; the item's
        disposition remains with the Authority. Recorded
        here to prevent silent drift.
```

---

# Decision P-05 — Governance Representation

## Ratified Position

```text
[RATIFIED] P-05.1  Governance activity scales.
                   Governance recording does not.
                   Governance records are durable.
                   Events derive from records.
                   Computed state is not governance.
```

## Reconciled Position (adopted under the Act's reconciliation grant)

```text
[ADOPTED]  P-05.2  Governance ACTIVITY scales with estate
                   policy — F:12.9 governance-optimised
                   lattice profiles (Lightweight Knowledge,
                   Deep Audit, Research) vary how much
                   governance occurs. A personal Lattice
                   has little governance and therefore
                   little governance history.

[ADOPTED]  P-05.3  Governance RECORDING never scales down:
                   whatever governance activity occurs is
                   recorded as contract-grade records and
                   never pruned (ADR-0141 LC-3/LC-6;
                   PA-02 C-6; F:12.11 integrity floor).
                   No Lattice may choose "no retained
                   governance history."

[ADOPTED]  P-05.4  Retention policy controls ARCHIVAL
                   MECHANICS only: tier placement,
                   archival, snapshotting, external
                   archival custody (ADR-0137 preservation
                   doctrine; archive, rehydration and
                   disposal acts are governance-
                   authorised, exceptional and
                   dark-recorded — not retention-policy
                   options).

[ADOPTED]  P-05.5  Recorded tiers:
                   - Artefact History = evaluation-at-
                     access computed state (no records;
                     C-7) PLUS discrete lifecycle acts,
                     which are recorded per ADR-0136 D3/D4
                     as governance records of the acts.
                   - Governance Artefacts = ADR-0141 act
                     classes (challenge, review, override,
                     exception, retirement request, access
                     grant, access revocation), created
                     only where governance concepts exist.
                   - Governance Events = signals derived
                     FROM recorded acts (ADR-0137 D11
                     propagation); never authoritative;
                     never replayed as state (LC-3:
                     current governance state is what
                     current records record).

[ADOPTED]  P-05.6  Invariant: every governance-relevant
                   ACT is recorded. Every recorded act is
                   signallable. Computed state changes
                   emit no records and no events.
```

## Recorded Notes

```text
[NOTE]  N-03  The original proposal's policy-controlled
              retention position ("a Lattice may choose no
              retained governance history") is NOT
              recorded. Its conflict with LC-3/LC-6, C-6
              and F:12.11 is recorded in the position
              assessment; the reconciled form above is
              the authoritative position.

[NOTE]  N-04  Governance events are NOT stimuli; ED-31's
              ownership (stimulus, reinforcement, memory
              telemetry) is untouched by this record.

[NOTE]  N-05  Governance profile variety (including
              governance profile templates) remains a
              governance policy matter; F12-OQ4 continues
              to feed Tranche A policy content when
              recorded.
```

## Remaining Open Issues

```text
OPEN-2  None arising from this decision. The reconciled
        form resolves the three conflicts identified in
        the position assessment (X-1 retention, X-2
        lifecycle-act classification, X-3 event
        authority) by construction.
```

---

# Decision P-15 — Serialisation Tooling

## Ratified Position

```text
[RATIFIED] P-15.1  Fixtures are generated.
                   Never hand authored.
```

## Reconciled Position (adopted under the Act's reconciliation grant)

```text
[ADOPTED]  P-15.2  Serialisation tooling exists to enforce:
                   contract conformance, canonical
                   representation, fixture generation and
                   cross-implementation compatibility —
                   rather than to select a particular
                   implementation library.

[ADOPTED]  P-15.3  Requirements: strong schema validation;
                   contract enforcement; fixture
                   generation; golden test generation;
                   conformance verification.

[ADOPTED]  P-15.4  Fixture principle: fixtures are
                   external artefacts; fixtures are not
                   embedded in test code. Examples of
                   fixture families: assertion-v1,
                   relationship-v1, engram-v1,
                   governance-act-v1 (illustrative, not
                   exhaustive).

[ADOPTED]  P-15.5  Generation-only: the fixture corpus is
                   GENERATED from ratified contract records
                   (ADR-0140 D-2/D-3/D-10; RP-01 register
                   discipline; R-N4 mitigation). Hand-
                   authored fixtures would constitute a
                   second authority — prohibited.

[ADOPTED]  P-15.6  Cross-language requirement: a fixture
                   must be consumable by the Python
                   implementation, the C# implementation,
                   the Rust implementation and future
                   implementations without modification.

[ADOPTED]  P-15.7  Conformance invariant: if two
                   independent implementations pass
                   against the same fixture corpus, they
                   are contract compliant.

[ADOPTED]  P-15.8  Failure posture: internal implementation
                   records may be strongly typed; schema
                   violations must fail loudly; "cannot
                   load" is never silently adapted for
                   contract-grade records.
```

## Remaining Open Issues

```text
OPEN-3  None arising from this decision. No serialisation
        library, framework or product is selected
        (P-15.2/P-15.3 define obligations, not
        implementations).
```

---

# Decision P-08 — Interim Identity Posture

## Ratified Position

Recorded exactly as proposed
(part2-platform-decision-position-assessment.md, P-08 section),
per the Act.

```text
[RATIFIED] P-08.1  Tranche A shall adopt Minimal Identity
                   rather than Full Identity Architecture.

[RATIFIED] P-08.2  Principles: identity is required for
                   attribution, governance, ownership and
                   recording — but not yet for federation,
                   distributed trust, cross-mesh identity,
                   identity issuance authority or
                   cryptographic trust chains.

[RATIFIED] P-08.3  Interim posture: identity references may
                   be locally issued, locally managed and
                   authority controlled within the scope of
                   an estate.

[RATIFIED] P-08.4  Deferred concerns — identity federation,
                   global identity issuance, distributed
                   trust, cross-mesh identity resolution —
                   continue to belong to F10-OQ1 and ED-30
                   where appropriate.

[RATIFIED] P-08.5  Invariant: Tranche A requires stable
                   attribution references. It does not
                   require global identity semantics.
```

## Recorded Notes

```text
[NOTE]  N-06  This position exercises the interim
              provisioning posture explicitly permitted by
              ADR-0142 (L1237–1239, per ECOS-F-08 Area 8).
              It creates no issuance authority and
              pre-empts neither F10-OQ1's venue decision
              nor ED-30's ownership (ACA-02.16; ACA-03.9).

[NOTE]  N-07  "Authority controlled" (P-08.3) is read as
              estate-authority-controlled within the
              estate scope — no global authority is
              created by this record.
```

## Remaining Open Issues

```text
OPEN-4  F10-OQ1 (identity issuance venue) remains OPEN
        and unchanged as the TRANCHE B gate. This
        decision completes gate G-04 for Tranche A only;
        it does not resolve the venue question.
```

---

# Gate Effects

Per the Act ("Close G-01 / G-02 / G-03 / G-04 per the
commissioning review"):

```text
G-01  P-01 Storage Engine Decision      CLOSED
      Evidence: P-01.1..P-01.10 recorded as
      authoritative decision. Storage criteria
      recorded; engine selection remains an
      implementation-phase activity performed against
      the recorded criteria.

G-02  P-05 Governance Form Decision     CLOSED
      Evidence: P-05.1 ratified; reconciled elaboration
      P-05.2..P-05.6 recorded as authoritative.

G-03  P-15 Serialisation Tooling        CLOSED
      Evidence: P-15.1 ratified; P-15.2..P-15.8 recorded
      as authoritative. Tooling obligations defined;
      library selection remains implementation-phase.

G-04  Minimal P-08 Identity Posture     CLOSED
      Evidence: P-08.1..P-08.5 recorded exactly as
      proposed. The recorded interim posture satisfies
      the Tranche A requirement; F10-OQ1 remains the
      Tranche B gate (OPEN-4).
```

```text
G-09  Independent challenge review      REMAINS
      (Copilot review of ECOS-F-08)     RECOMMENDED,
                                        NOT GATING
G-10  Ownership recording               REMAINS
      (F12-OQ1, F12-OQ4, F6-OQ1,        RECOMMENDED,
      CAND-0144-NQ1, F7-OQ1             NOT GATING
      destination)
```

---

# Expected State Confirmation

```text
ECOS-F Part 2 (Lattice Implementation):

  COMMISSION READY (ACA-04, score 27/28, Option C)
  Pre-Tranche-A Gates G-01..G-04: CLOSED
  G-09, G-10: recommended, non-gating
  Tranche gates unchanged: F10-OQ1 (Tranche B),
    F11-OQ2 (Tranche D), F10-FC8 venue (pre-build)
  Exploration streams: ED-29/ED-30/ED-31 active,
    non-blocking, outside Tranche A (unchanged)

The Authority may now proceed to commissioning and
Tranche A opening consideration.
```

---

# Non-Authority Statement

```text
This record executes ACA-05's ratification and
reconciliation grant and nothing more.

It selects no technology, vendor, framework or library
(all criteria and obligations in P-01/P-15 are
selection-neutral); creates no ADR; opens no tranche;
commences no implementation; reopens no Part 1 doctrine
(all positions align with ratified ADR-0141 LC-1..LC-6,
F:12.11, ADR-0136/0137/0139/0140/0142 doctrine as
verified in the position assessment); closes no register
item (F12-OQ2 and F10-OQ1 explicitly remain open);
modifies no exploration document; and directs no
programme-registry or tranche-state transition.
```
