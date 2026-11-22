# ECOS-F:2 Charter — Persistence Portability & Provider Validation

Status: AUTHORITATIVE — CHARTER-OF-RECORD
Produced under: ECOS-F:2:0 Planning & Charter Assembly Commission (2026-11-19)
Authority basis:

```text
TA-11    ECOS-F:2 opening (objective D-2, scope D-5, inheritance D-3/D-4,
         methodology D-6, planning boundary D-7)
TA-08    M-01 acceptance (IF-1..IF-8 established)
TA-09    ECOS-F:1 closure with conditions (inheritance register IC-1..IC-5)
TA-10    Tranche lifecycle closure (ECOS-F:1 → PRIOR)
FM-M2    Tranche Identity & Work Unit Naming Clarification
         (canonical identifiers ECOS-F:2:N / ECOS-F:2:M-N)
ECOS-F:2:0  Planning & Charter Assembly Commission (this charter's
         production authority; planning only — implementation remains
         uncommissioned)
```

Tranche: ECOS-F:2 — Persistence Portability & Provider Validation (OPENED
2026-11-19, DECOR-ECOS.8). The tranche itself was opened by TA-11; this
charter governs its delivery. Implementation commissioning of the work
units defined here remains a separate authority act.

System under implementation: **Lattice** (independent repository;
governance records in the ECOS-F history root).

---

# 1. Mandate (P-1)

Prove that Lattice possesses a persistence architecture, not merely a
filesystem implementation: the Filesystem, SQLite and PostgreSQL providers
shall all satisfy the contract chain —

```text
Canonical Contract Register
↓
Generated Types
↓
Generated Validators
↓
Generated Fixtures
↓
Certification Framework
```

— without provider-specific interpretation (TA-11 D-2). The tranche
validates the provider abstraction (IA-01 §14.1 `store.Store` capability
model) that ECOS-F:1 established as an architectural claim (TA-11 F-3).

# 2. Strategic Objective

Convert the persistence abstraction from claim to demonstrated capability
by executing ECOS-F:2 as a provider-validation tranche: everything needed
to prove provider equivalence against the frozen ECOS-F:1 contract
foundation, and nothing that reopens contract authority or presumes
higher-order knowledge capabilities.

# 3. Capability Objective

At tranche close, the following shall exist and pass:

```text
A provider-neutral conformance harness derived from the generated
  fixture corpus, executable against any store.Store implementation.
A SQLite provider implementing store.Store via the generated contract
  layer, passing the conformance harness in full.
A PostgreSQL provider implementing store.Store via the generated
  contract layer, passing the conformance harness in full.
Cross-provider certification: corpus-wide verdict agreement across
  Filesystem, SQLite and PostgreSQL (ET-1/ET-2 classification and
  rule identity identical provider-to-provider).
CA-1 restart/re-read validation evidenced per provider.
Inheritance IC-1..IC-5 dispositioned or explicitly routed with
  recorded destinations.
```

# 4. Scope

## In Scope

```text
Provider conformance harness and written equivalence standard
SQLite persistence provider (store.Store implementation)
PostgreSQL persistence provider (store.Store implementation)
Cross-provider certification and equivalence reporting
CA-1 restart / re-read validation
Inheritance disposition (IC-1..IC-5) and results-capture discipline
Tranche governance records (charter, work-unit records, session log,
  results artefacts) in the ECOS-F history root
```

## Out of Scope (Explicit Exclusions — carried via TA-11 D-5)

```text
Discovery
Understanding
Collections
Relationships
Governance Runtime
Mesh
Federation
```

Additionally out of scope:

```text
Register expansion beyond the ECOS-F:1 implemented contract families
  (see §7 — Deferred)
Contract amendments of any kind, including envelope evolution
  (AQ-2 path only — see §8 E2-R3)
Ratification of provider deployments, containerisation or network
  service surfaces
Any Chorais or Chord integration surface
```

# 5. Existing Foundations Consumed (IF-1..IF-8, unchanged)

```text
IF-1  Canonical Contract Register          (contracts/register.yaml)
IF-2  Generated Contract Types             (internal/contract/gen)
IF-3  Generated Validators                 (internal/contract/gen)
IF-4  Generated Fixtures                   (tests/fixtures)
IF-5  Filesystem Persistence Provider      (internal/store/fs)
IF-6  Assertion Identity Management        (internal/identity)
IF-7  Assertion Supersession Model
IF-8  Contract Certification Framework     (internal/certify)
```

The providers shall consume these artefacts without modification
(WP-05-AC2/AC19 posture carried forward). WP-04 generated artefacts
remain unchanged throughout the tranche.

# 6. Work Unit Catalogue (P-4, O-2)

Identifiers are canonical FM-M2 colon forms. Serial execution per E2-R2.

| ID | Title | Summary | Depends on |
|---|---|---|---|
| ECOS-F:2:1 | Provider Conformance Harness & Equivalence Specification | Define the written equivalence standard (§8 E2-R1) and build the provider-neutral conformance harness driving the full generated fixture corpus against any store.Store implementation; provider-parameterise the certification framework (internal/certify); no new providers | — |
| ECOS-F:2:2 | SQLite Persistence Provider | Implement store.Store over SQLite consuming the generated contract layer unchanged; full harness pass; dedicated results artefact | ECOS-F:2:1 |
| ECOS-F:2:3 | PostgreSQL Persistence Provider | Implement store.Store over PostgreSQL consuming the generated contract layer unchanged; full harness pass; dedicated results artefact | ECOS-F:2:2 |
| ECOS-F:2:4 | Cross-Provider Certification & Equivalence Report | Execute the harness across Filesystem, SQLite and PostgreSQL; verify corpus-wide verdict agreement; produce the cross-provider certification report (dedicated results artefact) | ECOS-F:2:3 |
| ECOS-F:2:5 | CA-1 Restart / Re-Read Validation | Prove persisted records re-read and revalidate after process restart on each provider; dedicated results artefact; closes CA-1 | ECOS-F:2:4 |
| ECOS-F:2:6 | Inheritance Disposition & Records Closure-Readiness | Execute §9 dispositions for IC-1..IC-5; verify IC-5 results-capture discipline across all work units; assemble the tranche record set for reconciliation | ECOS-F:2:5 |

Justification of sequence (O-2 alternative-sequence note): the harness
precedes all providers because equivalence must be defined before it is
demonstrated; SQLite precedes PostgreSQL because an embedded
single-writer backend is the lower-risk first port of the abstraction;
certification and restart validation follow all providers because both
require the full provider set; inheritance disposition closes the
sequence so no routed item lapses before the milestone.

# 7. Register Expansion Determination (P-6)

```text
Disposition: DEFERRED
```

Rationale (evidence-derived):

```text
1. TA-11 D-2 defines success as all three providers satisfying the
   existing contract chain without provider-specific interpretation.
   No provider-validation objective requires an unimplemented
   contract family.
2. TA-11 F-6 identifies persistence architecture validity — not
   contract correctness — as the headline risk. Provider equivalence
   evidence requires a frozen contract set; expanding the register
   mid-tranche would confound equivalence evidence with contract
   churn.
3. WP-05 AC2/AC19 (carried forward): providers consume generated
   artefacts without modification and introduce no provider-specific
   contract variant. A register expansion during provider validation
   would reopen contract authority (AQ-2/WP-04 constraint pattern)
   without authorisation.
```

Consequence: IC-1 (CCR-STAGE-1..42) remains OPEN and TRACKED with
recorded destination — a future contract-capable activity (see §9).
Register expansion may be reassessed at ECOS-F:2 reconciliation.

# 8. Certification Strategy & Proposed Rulings (P-7)

## Certification Strategy

```text
Harness:    a single provider-neutral conformance harness derived from
            the generated fixture corpus (IF-4), executable against any
            store.Store implementation. The harness is contract-driven:
            fixtures and expected verdicts come from the generated
            artefacts, never from provider code.
Per-provider
            certification: every provider runs the full corpus; results
            recorded as dedicated artefacts (IC-5).
Cross-provider
            certification: verdict comparison across providers — admit/
            reject outcome, error class (ET-1/ET-2) and rule identity
            must agree corpus-wide, and must agree with the generated
            validators' verdicts.
Regression: the ECOS-F:1 certification framework (IF-8 — regeneration,
            taxonomy, drift, index checks) remains passing throughout.
```

## Proposed Rulings (to be confirmed at implementation commissioning)

```text
E2-R1  Equivalence standard: for every fixture in the generated corpus,
       every implemented provider shall produce the same verdict
       (admit/reject), the same error class (ET-1 or ET-2) and the same
       rule identity as the generated validators and as every other
       provider. Any divergence is a conformance breach, not a
       provider characteristic.
E2-R2  Serial work-unit discipline: ECOS-F:2:1..2:6 execute in order; a
       work unit closes only with its record, passing tests and a
       dedicated results artefact (IC-5 discipline).
E2-R3  Contract freeze: no contract is created, modified or amended
       within ECOS-F:2. Envelope evolution (AQ-2) proceeds only via the
       contract-amendment path outside this tranche. The regeneration
       gate remains passing throughout.
E2-R4  Scope boundary: the TA-11 D-5 exclusions (§4) are standing scope
       boundaries for this tranche; no excluded surface may be built,
       scaffolded or stubbed.
```

## Dated Addendum — 2026-11-19 — Ruling Confirmation

The ECOS-F:2:1 commission (received 2026-11-19; verbatim record
`ECOS-F-2-1-provider-conformance-harness-equivalence-specification-commission.md`)
confirmed rulings E2-R1..E2-R4 as **CONFIRMED** tranche rulings — the
commission restates all four under "Confirmed Tranche Rulings". The
proposed-rulings text above is preserved verbatim as proposed; E2-R1..E2-R4
now carry confirmed status from the date of that commission onward.
Execution of ECOS-F:2:1 under the confirmed rulings is recorded in
`ECOS-F-2-1-execution-record.md` (20/20 AC MET). §8 body above is unchanged.

# 9. Inheritance Disposition Register (P-5, O-4)

| Item | Disposition | Destination / Treatment |
|---|---|---|
| IC-1 — CCR-STAGE-1..42 | OPEN — DEFERRED | Register expansion deferred per §7; tracked in `contracts/register.yaml` + `docs/contracts/generated/crosswalk.md`; destination: future contract-capable activity; reviewed for continued routing at ECOS-F:2 reconciliation; shall not silently lapse |
| IC-2 — CC-4 naming / instrument-form flags | OPEN — CARRY | No contract-side resolution authority exists in this tranche (E2-R3); ECOS-F:2:1 may surface naming observations for the record; unresolved items routed onward at reconciliation |
| IC-3 — CC-5 alignment items (C-R7, OC-5) | OPEN — CARRY | No natural discharge point in provider validation; routed onward at reconciliation with recorded destination |
| IC-4 — AQ-2 envelope evolution | OPEN — CARRY | Contract-amendment path only; no amendment authority within ECOS-F:2 (E2-R3); recorded at reconciliation as future contract work |
| IC-5 — Results-capture discipline | ACTIVE — BINDING | Applies to every work unit in §6: dedicated results artefacts in `results/` from first execution |
| CA-1 — Restart / Re-Read Validation | OPEN — CONSUMED | Converted into ECOS-F:2:5; dispositioned at that work unit's close with dedicated results artefact |

# 10. Milestone Catalogue (P-3, O-3)

| Milestone | Title | Chain Demonstrated | Depends on |
|---|---|---|---|
| ECOS-F:2:M-01 | Persistence Portability Milestone | Conformance Harness → SQLite Provider → PostgreSQL Provider → Cross-Provider Certification → Restart/Re-Read Validation → Inheritance Disposition → Integration Success | ECOS-F:2:1..2:6 |

M-01 is demonstrated through a demonstration act (Tranche A M-01
precedent) producing a demonstration report and evidence package. The
milestone is accepted only by a separate authority disposition.

# 11. Success Criteria (P-2)

```text
SC-1  All work units ECOS-F:2:1..2:6 closed with records, passing
      tests and dedicated results artefacts (IC-5 discipline applied
      at execution time).
SC-2  SQLite and PostgreSQL providers consume the Canonical Contract
      Register-derived generated artefacts without modification; no
      provider-specific contract variant exists.
SC-3  The full generated positive fixture corpus validates, persists,
      retrieves and revalidates on every implemented provider; every
      negative fixture is rejected for its expected rule on every
      implemented provider.
SC-4  Cross-provider verdict agreement holds corpus-wide (E2-R1):
      provider outcomes agree with validator outcomes and with each
      other in outcome, error class and rule identity.
SC-5  CA-1 restart/re-read validation is executed and evidenced for
      each implemented provider.
SC-6  The regeneration gate remains passing throughout; no contract
      drift is identified.
SC-7  IC-1..IC-5 and CA-1 are discharged or explicitly routed with
      recorded destinations per §9 — nothing silently lapses.
SC-8  Build, vet and test verification pass; the certification
      framework passes across providers.
SC-9  The tranche record set (session log, work-unit records, results
      artefacts, milestone demonstration record) is complete in the
      ECOS-F history root.
```

SC-1..SC-9 supersede the DECOR interim exit posture (DECOR §Exit
Expectations is marked superseded by this charter).

# 12. Risks

```text
R-1  Provider parity gaps — SQLite/PostgreSQL behavioural differences
     (type affinity, transaction semantics, durability) may surface as
     verdict divergence. Mitigated by E2-R1 making divergence a
     detectable conformance breach and by the harness being the sole
     arbitration surface.
R-2  Contract-layer coupling — a provider may be tempted to reinterpret
     contract semantics. Mitigated by E2-R3 (contract freeze) and the
     generated contract layer remaining the sole validation authority
     (ADR-0140 D-5 layer allocation).
R-3  Harness fidelity — a harness weaker than the certification
     framework would certify less than ECOS-F:1 proved. Mitigated by
     deriving the harness from the same generated fixture corpus and
     keeping the ECOS-F:1 certification checks running throughout.
R-4  Scope pressure toward excluded surfaces (discovery, relationships,
     collections) — mitigated by E2-R4 standing boundaries.
R-5  Durability semantics divergence across providers — mitigated by
     CA-1 restart/re-read validation (ECOS-F:2:5) executed per
     provider.
```

# 13. Record Locations

```text
Charter:            ECOS-F/Tranche-2-Persistence-Portability-Provider-Validation/
                    ECOS-F-2-charter.md (this file)
Commission:         ECOS-F/Tranche-2-Persistence-Portability-Provider-Validation/
                    ECOS-F-2-0-planning-and-charter-assembly-commission.md
Opening record:     ECOS-F/Tranche-2-Persistence-Portability-Provider-Validation/
                    TA-11-successor-tranche-opening-authority-determination.md
DECOR / open summary / session log:
                    same directory
Results artefacts:  .../Tranche-2-Persistence-Portability-Provider-Validation/results/
Working state:      .fugue/state/ecos/ (active-tranche.md, tranche-decor.md,
                    tranche-open-report.md, tranche-map.md)
Repository:         ~/dev/lattice (independent; no .fugue machinery)
```

## End Of ECOS-F:2 Charter
