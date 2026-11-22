# ECOS-F:6:C-01 Charter Evaluation — D-3
# CP-3 Assessment (CE-3) — Condition C-1 (Certification Half)

## Status

Inter-tranche evaluation deliverable, produced under the ECOS-F:6:C-01
Charter Evaluation commission. Read-only evaluation; produces the CP-3
boundary definition implemented in the enclosed charter redraft. No
charter approved, no tranche opened. Evidence-backed only.

---

## Condition C-1 (Certification Half)

The readiness review (D-8, condition C-1) required CP-3 to be defined
with **certification scope, authority and completion criteria**. This
deliverable supplies that definition, on the CP-2 precedent
(`ECOS-F-5-charter-revision-package/D4-milestone-certification-definition.md`).

## Name and Basis

**CP-3 — Discovery & Query Certification.** The ratified record (P-01
D-6 T3) supplies the name and seed: "discovery/query conformance
suite". The ratified record does not define the boundary; this
evaluation defines it, and the redraft binds it. The boundary shall
not be implied.

## Boundary Components (CP3-C1..CP3-C8)

| ID | Component | Acceptance Evidence |
|---|---|---|
| C-1 | Discovery & query realisation completeness — B-8 and B-9 implemented and evidenced; reconciliation to charter scope, the IA-04 query contract and the positioned B-9/OP-3 boundary; no partially realised surface | Per-surface realisation inventory; no behaviour accepted by assumption |
| C-2 | Semantic correctness — discovery and query outcomes agree with the ratified models; invalid queries rejected per IA-04 §18; failure semantics fail-closed per owning doctrine | Discovery/query evaluation evidence; negative and dark-path suites PASS |
| C-3 | Behaviour corpus expansion — corpus extended with discovery/query fixtures (positive, negative, boundary, dark-path); index integrity; zero orphans; Rule → Code → Test → Fixture → Outcome traceability complete | Fixture inventory reconciliation; index verification; traceability matrix |
| C-4 | Layer-boundary integrity — no governance or semantic authority created in the schema layer; layer-1 outputs unchanged; ADR-0140 D-5 boundary maintained as amended by G-7; Engines Propose, Governance Decides intact | Layer-1 byte-stability evidence; boundary verification against the G-7 amendment act |
| C-5 | Structural floor revalidation — the CP-1 battery re-executed and held PASS; the CP-2 behaviour corpus posture preserved (0 orphans, determinism, prior families unregressed) | Fresh CP-1 battery PASS; corpus regression evidence |
| C-6 | Persistence, provider and restart stability over discovery/query surfaces — provider equivalence maintained; SD-1 restart chain re-executed wherever store read semantics changed (mandatory, never assumed); R-1 PostgreSQL-availability precondition carried | Pairwise/three-way provider equivalence; SD-1 restart per provider; R-1 precondition status recorded |
| C-7 | Runtime-governance evidence — the consuming surface respects every recorded governance boundary: no grant paths; Trust Never Cached; Visibility Evaluated At Access; visibility-gated discovery honoured; B-12 non-mutation preserved | Per-surface governance-boundary evidence; non-mutation invariant evidence |
| C-8 | Closing repository truth — complete, non-sampled inspection; every certification claim supported by executable evidence; documentation never counted as implementation; shadow-implementation search clean | Closing truth inspection report (ECOS-F:5:5 + V-01 pattern) |

## Certification Expectations

```text
E-1  CP-3 is executed once, at the tranche's certification work unit,
     over the complete discovery/query population — no sampling.
E-2  Every component must PASS; no component may be abbreviated.
E-3  CP-1 remains the standing certification floor and CP-2 the
     behavioural floor: any CP-3 execution that regresses a CP-1 or
     CP-2 element fails CP-3. No exception exists.
E-4  Certification operates under discovery-only authority
     (ECOS-F:5:5 precedent): the certifying work unit possesses no
     implementation, remediation or self-acceptance authority.
E-5  CP-3 evidence feeds the ECOS-F:6 closure determination,
     following the CP-2 → 5:5 → V-01 pattern (certification, closing
     inspection, adversarial validation at the Authority's
     discretion).
E-6  Fresh execution: no previous verification result may be reused
     without re-verification (ECOS-F:5:5 VB posture).
```

## Authority Boundary — Certified-Surface Requirement

The ratified gating table (P-01 D-6) records:

```text
Certified-surface authority requirement (AD-ECOS-D-5-CS-01)
  blocks: any new certified surface
  owning authority: AD-ECOS-D-5
```

CP-3 establishes a **new certified surface** (the discovery/query
conformance suite). The redraft therefore records that CP-3's
operation engages AD-ECOS-D-5-CS-01: the certified-surface authority
obligation is discharged by the owning authority, not by this
evaluation, the executor, or the charter itself. This is recorded as
an approval/certification-stage obligation and is not silently
dropped.

## Completeness Against the Commission's CE-3 Checklist

| Required element | Where defined |
|---|---|
| Certification scope | CP3-C1..C-8 table above; redraft "Acceptance Boundary — CP-3" |
| Evidence requirements | Acceptance-evidence column; certification expectations E-1..E-6 |
| Acceptance requirements | Every component PASS; floors held; fresh execution |
| Authority boundaries | E-4 discovery-only authority; AD-ECOS-D-5-CS-01 engagement recorded |
| Completion criteria | CP-3 completion statement carried in the redraft completion criteria |

## CE-3 Output

```text
CP-3: DEFINED — scope, evidence, acceptance, authority boundaries
      and completion criteria all specified.
Resolution vehicle: redraft "Acceptance Boundary — CP-3" section,
adopting the CP-2 eight-component precedent form.
```

Condition C-1 (certification half): **RESOLVED BY REDRAFT** — the
conditions-matrix status is updated in D-7 with this evidence.

## End Of D-3
