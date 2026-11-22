# Tranche DECOR (staging) — ECOS-F:3

Status: ACTIVE (staged)
Authoritative copy promoted to:
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-3-Register-Completion-Knowledge-Model-Derivation/DECOR.md`
Staged: 2026-11-19 at tranche opening

DECOR anchor: DECOR-ECOS.9 (ECOS-F:3 Activation) — activated 2026-11-19
under the ECOS-F:3 Tranche Opening Determination (verbatim record at
`ECOS-F-3-tranche-opening-determination.md`; charter-of-record at
`ECOS-F-3-charter.md`, TIER-3 provenance)
Structure: five sections per fugue-governance/decor-model.md §3

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| — | None recorded at activation | No ruling set was granted with the ECOS-F:3 opening determination or charter; no R-IDs invented. Rulings enter only via separate recorded authority acts |

## Design

Mandate (Opening Determination, verbatim basis): convert the staged
register surface CCR-STAGE-1..42 from class-level placeholders into
field-level derivations suitable for future implementation and
certification. Strategic objective: transform Knowledge-Class
Definitions into Field-Level Knowledge Models for the ECOS
knowledge-layer architecture.

Primary outcomes (Opening Determination): O-1 discharge IC-1 through
explicit derivation activity; O-2 create complete field-level
specifications for the knowledge-layer class families; O-3 prepare the
knowledge-layer record model for future persistence implementation;
O-4 reduce architectural uncertainty ahead of capability expansion work.

Success criteria (Opening Determination): SC-1 IC-1 is discharged;
SC-2 every staged register class possesses a field-level derivation;
SC-3 no knowledge-layer class remains a placeholder; SC-4 dependency
chains for future capability work are explicit; SC-5 future collection
and relationship work can proceed from completed specifications rather
than staged concepts.

Classification (Charter): Contract-Capable · Model-Defining ·
Non-Implementation.

Exit expectation (Charter Exit Condition, verbatim basis): the tranche
exits when IC-1 Closed, CCR-STAGE-1..42 Derived, Knowledge Model
Complete — and successor capability work can proceed from a completed
register rather than staged architectural intent.

Programme outcomes supported: the ECOS-F knowledge-layer chain recorded
in the ECOS-F Post-Closure Strategic Assessment — field-level register
completion (IC-1) is the dependency root for every later capability
stratum (capability extension, envelope/lifecycle, collections/
relationships, discovery/understanding). Successor capability work
proceeds from completed specifications, not staged concepts.

Initial work programme (defined by the Opening Determination, NOT yet
commissioned): ECOS-F:3:1 — Register Audit & Derivation Baseline
(establish the authoritative inventory of remaining staged classes and
the derivation sequence required to complete them). Commissioning
requires a separate authority act.

### Non-Goals

- No implementation of Update, Delete, Query, Indexing, Pagination,
  Transactions or Concurrency (Opening Determination §Excluded)
- No implementation of Collection Persistence, Relationship
  Persistence, Discovery, Understanding, Governance Runtime, Mesh or
  Federation (Opening Determination §Excluded)
- No delivery of Collections, Relationships, Discovery, Understanding
  or Corpus Construction — only the model foundations (Charter §Explicit
  Non-Goals)
- Knowledge Corpus construction remains outside ECOS-F scope and
  requires separate programme authority (Opening Determination §Boundary
  Statement)

## Extensions

Work streams authorised for this tranche (source: Authorised — granted
by the Opening Determination §Scope):

| Stream | Content | Source |
|---|---|---|
| Register Derivation | CCR-STAGE-1..42 field-level completion | Authorised (Opening Determination §Included) |
| Knowledge-Layer Families | staged families within FA, FB, FC, FD, FE, FF as recorded by the strategic assessment | Authorised (Opening Determination §Included) |
| Contract Derivation | identity, fields, relationships, constraints, lifecycle expectations for staged classes | Authorised (Opening Determination §Included) |
| Dependency Mapping | explicit dependencies between Collections / Relationships / Discovery / Understanding and the underlying register | Authorised (Opening Determination §Included) |

### Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| ECOS-F:2:6 open items register / prior-tranche.md (ECOS-F:2) §Deferred Items | IC-1 CCR-STAGE-1..42 field-level derivations | This tranche — the mandate itself (Opening Determination Outcomes/SC-1..SC-3) | Adopted — discharge target |
| prior-tranche.md (ECOS-F:2) §Deferred Items; ECOS-F:2:6 D-2 | IC-2 CC-4 naming / instrument-form flags | This tranche for review and routing | Adopted for review and routing (no naming observations surfaced during ECOS-F:2; review during derivation) |
| prior-tranche.md (ECOS-F:2) §Deferred Items; ECOS-F:2:6 D-2 | IC-3 CC-5 alignment items C-R7 + OC-5 | This tranche for review and routing | Adopted for review and routing |
| prior-tranche.md (ECOS-F:2) §Deferred Items; ECOS-F:2:6 D-2 | IC-4 AQ-2 envelope evolution | This tranche for review and routing (contract-amendment path only; envelope amendment is not this tranche's mandate) | Adopted for review and routing |
| prior-tranche.md (ECOS-F:2) §Deferred Items; ECOS-F:2:6 D-4 (IC-5 BINDING) | IC-5 Results Capture Discipline | This tranche — standing discipline | Adopted — BINDING for all ECOS-F:3 work units |
| ECOS-F:2:5 D-2 (CA-1 CLOSED) | CA-1 Restart / Re-Read Validation | Closed — Demonstrated · Measured · Certified | Not inherited (consumed by ECOS-F:2:5) |

### Inherited Programme Obligations

- IC-1..IC-5 accepted for review and routing (Opening Determination
  §Inherited Obligations, verbatim); dispositions as per the Routed
  DECOR Items table above
- ECOS-F inheritance chain traceable: ECOS-F:1 TA-09 D-2 → ECOS-F:2
  charter §9 → ECOS-F:2:6 inheritance disposition register → this
  tranche

## Constraints

- All inherited programme pauses carried forward unlifted (session-log
  §5 A1): ADR-RX-01; post-closure cluster authority ungranted; xm8
  freeze discipline (digest
  `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`);
  HITL-3 parse/IR regression sentinel; O-R10 consensus-before-
  arbitration; certified-surface authority requirement (does not bind
  independent Lattice record work); deterministic-path byte-identity
  expectation; federated six-peer-root shape (ECOS platform side);
  protected-area rules (`docs/adr/`, `docs/design/`, `docs/architecture/`
  approval-gated)
- SD-1 PostgreSQL standing regression directive carried forward
  (prior-tranche.md §Standing Pauses; source ECOS-F:2:3 D-11) — applies
  whenever PostgreSQL-backed evidence is required
- E2-R3 (Contract Freeze) was ECOS-F:2-tranche-scoped and expired at
  closure; register modification is authorised ECOS-F:3 activity but
  must proceed through recorded work units with regeneration and
  certification evidence (IC-5), never silently
- Classification boundary (Charter): Non-Implementation — derivation
  and specification only; no capability implementation
- Boundary statement (Opening Determination): Knowledge Platform work
  only; no Knowledge Corpus construction (separate programme authority)
- Serial commissioning discipline: ECOS-F:3:1 is defined but NOT
  commissioned; execution requires separate authority per work unit
- No modification of any other tranche's records; promoted opening
  records become protected on ratification

## Opportunities

- IC-4 AQ-2 envelope-evolution review during derivation: field-level
  derivations may record envelope-compatibility observations for the
  future contract-amendment cycle (source: strategic assessment Topic
  B pairing) — non-mandatory; records observations, performs no
  amendment
- Candidate pairings for successor capability work: register completion
  prepares candidates A (Register Expansion — discharged here) and the
  register side of C (Persistence Capability Extension) and D
  (Discovery / Relationships / Collections) from the ECOS-F:2:6
  successor preparation review (source: strategic assessment §Sequencing
  Recommendations) — non-mandatory; succession remains authority-directed
- Derivation sequence optimisation: ECOS-F:3:1's audit may identify
  batching efficiencies across family groups (FA/FB/FC/FD/FE/FF)
  (source: Opening Determination §Initial Work Programme) — non-mandatory

## Risks

- Derivation-quality risk: field-level derivations must be
  contract-capable (Classifications: Contract-Capable) — weak
  derivations recreate the placeholder problem at field level
  (mitigation: derivation review against the certification framework;
  IC-5 evidence per work unit)
- Scale risk: 42 staged classes across six families is the largest
  single register-derivation surface attempted in ECOS-F (mitigation:
  ECOS-F:3:1 establishes the authoritative inventory and derivation
  sequence before derivation begins)
- Regeneration coupling risk: register changes regenerate generated
  types/validators/fixtures — derivation activity must account for
  regeneration and certification evidence in its verification posture
  (mitigation: work-unit-level regeneration gates, as practised in
  ECOS-F:2)
- Cross-family dependency risk: collection/relationship/discovery/
  understanding classes may require cross-family constraint derivation
  that surfaces sequencing dependencies (mitigation: Dependency Mapping
  is an authorised in-scope stream; dependencies recorded explicitly —
  SC-4)
- Inheritance-routing risk: IC-2/IC-3 review items (naming, C-R7/OC-5
  alignment) may surface during derivation and require routing decisions
  (mitigation: items are adopted for review and routing in this tranche;
  decisions recorded, nothing silently lapses)

---

## DECOR Reconciliation — 2026-11-19 (at the ECOS-F:3:1 acceptance write point)

Staged mirror of the authoritative reconciliation recorded at the top of
this copy's history source:
`Tranche-3-Register-Completion-Knowledge-Model-Derivation/DECOR.md`
§DECOR Reconciliation — 2026-11-19 (full per-element tables with evidence
citations live there). Per fugue-governance/decor-model.md §8; anchor
remains ACTIVE (mid-tranche; `Reconciled` lifecycle state not entered).

```text
Reconciliation performed    2026-11-19 (ECOS-F:3:1 acceptance write point)
Elements evaluated          Rulings 1 · Design 14 · Extensions 4 ·
                            Routed Items 6 · Constraints 7 ·
                            Opportunities 3 · Risks 5 (40 rows)
Dispositions (§8)           RECORDED 16 · PARTIAL 6 · DEFERRED 6 ·
                            REJECTED 0 · SUPERSEDED 0
Statuses (§9)               Constraints CONFIRMED 7 (all carried);
                            Risks ACCEPTED-carried 5
Unresolved / silent lapses  NONE
Contradictions              NONE
DECOR anchor                ACTIVE
IC-1                        BASELINED, NOT discharged (acceptance D-4)
IC-2                        DEFERRED — OBS-2 input recorded, review pending
IC-3                        DEFERRED — not yet triggerable (OBS-4)
IC-4                        DEFERRED — no envelope observations surfaced
IC-5                        RECORDED — COMPLIANT for ECOS-F:3:1, BINDING
CA-1                        RECORDED — CLOSED by ECOS-F:2:5, not inherited
Constraints                 all 7 CONFIRMED / carried forward unlifted
Opportunities               1 realised (derivation-sequence batching →
                            proposed catalogue ECOS-F:3:2..3:7), 2 carried
Risks                       all 5 ACCEPTED — carried forward (scale +
                            cross-family partially mitigated by baseline)
Rulings                     none recorded; none invented
ECOS-F:3:2                  RECOGNISED, NOT commissioned (acceptance D-8)
Confidence posture          ECOS-F:3 remains 50 MEDIUM pending recorded
                            derivation evidence
```

---

## DECOR Reconciliation — 2026-11-19 (refresh 33, at the ECOS-F:3:2 execution write point)

Staged mirror of the authoritative reconciliation recorded at the top of
this copy's history source:
`Tranche-3-Register-Completion-Knowledge-Model-Derivation/DECOR.md`
§DECOR Reconciliation — 2026-11-19 (refresh 33, at the ECOS-F:3:2
execution write point) (full per-element tables with evidence citations
live there). Per fugue-governance/decor-model.md §8; anchor remains
ACTIVE (mid-tranche; `Reconciled` lifecycle state not entered).

```text
Reconciliation performed    2026-11-19 (refresh 33; ECOS-F:3:2 execution
                            write point; user-directed)
Elements evaluated          Rulings 1 · Design 14 · Extensions 4 ·
                            Routed Items 6 · Constraints 7 ·
                            Opportunities 3 · Risks 5 (40 rows)
Dispositions (§8)           RECORDED 13 · PARTIAL 11 · DEFERRED 2 ·
                            DEFERRED→OBSERVATION 1 (IC-4) ·
                            PARTIALLY EXERCISED 1 · REJECTED 0 ·
                            SUPERSEDED 0
Statuses (§9)               Constraints CONFIRMED 7 (all carried);
                            Risks ACCEPTED-carried 5 (3 exercised)
Unresolved / silent lapses  NONE
Contradictions              NONE
DECOR anchor                ACTIVE (mid-tranche; Reconciled state not
                            entered — 35 staged classes remain;
                            ECOS-F:3:2 disposition outstanding)
IC-1                        PARTIAL DISCHARGE — 8/43 derived-or-better;
                            staged 42→35
ECOS-F:3:2                  EXECUTED — submitted for disposition;
                            no self-acceptance
Register                    revision 2 (supported [1, 2]); F-A cohort
                            derived: 93 fields, 32 invariants
Verification                regen gate / build / vet / tests /
                            certification ALL PASS
```

---

## DECOR Reconciliation — 2026-11-19 (refresh 37, at the ECOS-F:3:4 execution write point)

Staged mirror of the authoritative reconciliation recorded at the top of
this copy's history source:
`Tranche-3-Register-Completion-Knowledge-Model-Derivation/DECOR.md`
§DECOR Reconciliation — 2026-11-19 (refresh 37, at the ECOS-F:3:4
execution write point) (full per-element tables with evidence citations
live there). Per fugue-governance/decor-model.md §8; anchor remains
ACTIVE (mid-tranche; `Reconciled` lifecycle state not entered).

```text
Reconciliation performed    2026-11-19 (refresh 37; ECOS-F:3:4 execution
                            write point; user-directed)
Elements evaluated          Rulings 1 · Design 14 · Extensions 4 ·
                            Routed Items 6 · Constraints 7 ·
                            Opportunities 3 · Risks 5 (40 rows)
Dispositions (§8)           RECORDED 13 · PARTIAL 11 · DEFERRED 2 ·
                            DEFERRED→OBSERVATION 1 (IC-4 second input) ·
                            PARTIALLY EXERCISED 1 · REJECTED 0 ·
                            SUPERSEDED 0
Statuses (§9)               Constraints CONFIRMED 7 (all carried);
                            Risks ACCEPTED-carried 5 (4 exercised)
Unresolved / silent lapses  NONE
Contradictions              NONE
DECOR anchor                ACTIVE (mid-tranche; Reconciled state not
                            entered — 16 staged classes remain;
                            ECOS-F:3:4 disposition outstanding)
IC-1                        SUBSTANTIAL PARTIAL DISCHARGE — 27/43
                            derived-or-better (1 implemented + 25 derived
                            + 1 determined); staged 26→16; all four
                            critical-path classes discharged
ECOS-F:3:4                  EXECUTED — submitted for disposition;
                            no self-acceptance
Register                    revision 4 (supported [1, 2, 3, 4]);
                            F-B + FABRIC cohorts derived + S40 determined:
                            74 fields, 59 invariants, 13 verbatim closed
                            enums, 4 derived enums disclosed
Verification                regen gate / build / vet / tests /
                            certification ALL PASS
```
```
