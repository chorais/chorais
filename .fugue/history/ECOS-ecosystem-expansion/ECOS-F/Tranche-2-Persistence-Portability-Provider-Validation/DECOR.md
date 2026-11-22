# Tranche DECOR — ECOS-F:2

```text
Programme:    ECOS — ECOS-ecosystem-expansion
Tranche:      ECOS-F:2 — Persistence Portability & Provider Validation
DECOR anchor: DECOR-ECOS.8 (activated 2026-11-19)
Authority:    TA-11 (successor opening; follows TA-09/TA-09A/TA-10)
Location:     .fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-2-Persistence-Portability-Provider-Validation/
Predecessor:  ECOS-F:1 — CLOSED WITH CONDITIONS 2026-11-19 (SUCCESSFUL)
```

## Mandate

Prove persistence portability. Determine whether Filesystem, SQLite and
PostgreSQL all satisfy the contract chain —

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

— without provider-specific interpretation (TA-11 D-2). The strongest
remaining implementation risk is persistence architecture validity, not
contract correctness (TA-11 F-6).

## Binding Determinations

- TA-11 D-2 objective + success definition (above).
- TA-11 D-5 scope: included — SQLite provider, PostgreSQL provider,
  cross-provider certification, provider equivalence, operational evidence
  (results capture, verification discipline, certification output).
- TA-11 D-6 methodology: canonical identifiers; global WP-style numbering
  prohibited. TA-11 D-6 quoted the `ECOS-F-2:N` hyphen form; the FM-M2
  Tranche Identity & Work Unit Naming Clarification (2026-11-19) is
  corrective and establishes the colon three-level form as canonical:
  work units `ECOS-F:2:N`, milestones `ECOS-F:2:M-N`. The hyphen form is
  transitional shorthand; historical records are not rewritten.
- TA-11 D-7 boundary: work units are defined only by the separate
  ECOS-F-2 planning activity; this DECOR authorises no execution.
- TA-11 D-8: TA-R3 pauses remain retired; excluded domains out of scope
  via D-5.

## Inherited Obligations (non-lapsing)

```text
IC-1  CCR-STAGE-1..42 (CC-2 residual)
IC-2  CC-4 naming / instrument-form review items
IC-3  CC-5 alignment items C-R7 + OC-5
IC-4  AQ-2 envelope evolution — contract-amendment path only
IC-5  Operational results-capture discipline
CA-1  Restart / Re-Read Validation
```

Routing detail: `Tranche-A/reconciliation-report.md` Routing Table.

## Exclusions (standing scope boundaries)

Discovery, Understanding, Collections, Relationships, Governance Runtime,
Mesh, Federation — out of scope unless separately authorised (TA-11 D-5).

## Exit Expectations (SUPERSEDED by charter — 2026-11-19)

Success definition (TA-11 D-2): all three providers satisfy the contract
chain without provider-specific interpretation, demonstrated through
cross-provider certification.

Interim exit posture below was authored pending charter. It is
**SUPERSEDED** by the ECOS-F:2 charter-of-record success criteria
SC-1..SC-9 (`ECOS-F-2-charter.md` §11, produced under ECOS-F:2:0
2026-11-19). Retained for historical continuity of the opening posture:

1. ECOS-F-2 work units defined and executed under canonical identifiers,
   each closed with records, passing tests, and dedicated results
   artefacts (IC-5 discipline applied at execution time).
2. Cross-provider certification established: provider verdicts agree with
   validator verdicts corpus-wide for every implemented provider.
3. CA-1 restart/re-read validation executed and evidenced.
4. IC-1…IC-5 either discharged or explicitly routed with recorded
   destinations — never silently lapsed.
5. Tranche record set complete in `Tranche-2-Persistence-Portability-Provider-Validation/` (session log, work-unit
   records, TA determinations, TEST RESULTS as artefacts).

## Reconciliation → Closure Lifecycle

Per DECOR precedent: reconciliation → ratification/closure determination →
lifecycle transition. Reconciliation never closes; closure remains a
separate authority decision.

## DECOR Mutation — 2026-11-19 — Five-Lens Conformance (FM-M6-T1)

Per `fugue-governance/decor-model.md` §7 (active-DECOR mutation), the
following append-only amendment brings this DECOR into five-section
conformance with decor-model §3. Existing sections above are NOT
rewritten; their five-lens mapping is recorded here.

```text
What changed:  explicit Risks and Opportunities sections added; lens
               mapping of the pre-existing sections recorded
Why:           this DECOR was generated under fugue-tranche-open pre-v1.9,
               whose template omitted the Risks and Opportunities lenses
               required by decor-model §3/§9 ("no category may be
               omitted"); the FM-M6 DECOR Model Conformance methodology
               tranche (FM-M6-T1) remediated the generating skill (v1.9)
               and authorised this §7 mutation for the one active legacy
               DECOR
Authority:     FM-M6-T1 Authority Record, Option 2 (user grant, verbatim,
               2026-11-19): .fugue/history/governance/FM-M6/FM-M6-T1/
               FM-M6-T1-AUTHORITY-RECORD.md — rulings M6-R1..M6-R4 of
               .fugue/history/governance/FM-M6/FM-M6-T1/DECOR.md
Evidence:      decor-model.md §1/§2/§3/§7/§9; fugue-tranche-open SKILL.md
               v1.9 changelog; this DECOR's own opening lineage
Boundary:      governance-shape change only — no ECOS-F:2 work unit is
               commissioned by this mutation; E2-R1..E2-R4 remain
               PROPOSED pending implementation commissioning; the
               contract authority chain (ADR-0140 → Register → Generated
               Artefacts) and the charter-of-record are unchanged
```

### Lens Mapping (recorded, not rewritten)

| decor-model §3 lens | Pre-existing section(s) of this DECOR |
|---|---|
| Design | Mandate; Binding Determinations; Exit Expectations |
| Extensions | Inherited Obligations (non-lapsing) — IC-1..IC-5, CA-1, each source-recorded |
| Constraints | Exclusions (standing scope boundaries); TA-11 D-8 pause posture |
| Opportunities | none previously recorded — added below |
| Risks | none previously recorded — added below |

### Risks

Sourced from the ECOS-F:2 charter-of-record §12 risk register
(`ECOS-F-2-charter.md` §12, produced under ECOS-F:2:0 2026-11-19):

```text
R-1  Provider parity gaps — SQLite/PostgreSQL behavioural differences
     (type affinity, transaction semantics, durability) may surface as
     verdict divergence. Mitigated by E2-R1 making divergence a
     detectable conformance breach and by the harness being the sole
     arbitration surface. (charter §12 R-1)
R-2  Contract-layer coupling — a provider may be tempted to reinterpret
     contract semantics. Mitigated by E2-R3 (contract freeze) and the
     generated contract layer remaining the sole validation authority
     (ADR-0140 D-5 layer allocation). (charter §12 R-2)
R-3  Harness fidelity — a harness weaker than the certification
     framework would certify less than ECOS-F:1 proved. Mitigated by
     deriving the harness from the same generated fixture corpus and
     keeping the ECOS-F:1 certification checks running throughout.
     (charter §12 R-3)
R-4  Scope pressure toward excluded surfaces (discovery, relationships,
     collections) — mitigated by E2-R4 standing boundaries.
     (charter §12 R-4)
R-5  Durability semantics divergence across providers — mitigated by
     CA-1 restart/re-read validation (ECOS-F:2:5) executed per provider.
     (charter §12 R-5)
```

### Opportunities

Recognised but non-mandatory work (decor-model §3: never closure
obligations):

```text
OP-1  Register expansion reassessment — the charter P-6 ruling records
      register expansion as DEFERRED relative to provider validation;
      whether ECOS-F:3+ should pull CCR-STAGE derivations forward is a
      recognised candidate investigation for a future authority review.
      Source: ECOS-F-2-charter.md §9 (P-6).
OP-2  Additional persistence providers beyond Filesystem/SQLite/
      PostgreSQL (e.g. networked or embedded engines) — recognised as a
      potential future capability direction. Source: TA-08 D-6 ("Other
      Authority-Directed Work" / provider work recorded as potential
      future activity). Not scheduled; requires separate authority.
```

## End Of Tranche DECOR — ECOS-F:2
