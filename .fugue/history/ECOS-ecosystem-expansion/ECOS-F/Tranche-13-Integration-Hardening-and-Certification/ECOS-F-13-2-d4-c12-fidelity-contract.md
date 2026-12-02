# ECOS-F-13-2-d4 — C-12 Fidelity Contract

Work Unit: ECOS-F:13:2 — Conformance Remediation and Hardening
Work Package D (GAP-5 / HR-5)

Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-13-2-REVIEW-01

---

## 1. Authority Basis

- AUTHORITY-ECOS-F-13-2-COMMISSION-01 §8 (Work Package D)
- ADR-0150 LD-3.3 (C-12 non-foundational posture; ECOS-F-12-8-d5-c12-determination.md CX-1)
- AUTHORITY-ECOS-F-12-8-REVIEW-01 AD-12-8-R2 (C-12 RECLASSIFIED)
- AUTHORITY-ECOS-F-13-1-REVIEW-01 RR-13-3 (C-12 Fidelity Contract)

## 2. Obligation

C-12 was reclassified at the architectural layer (AD-12-8-R2) as not a true
contradiction but a design obligation spanning Stimulus Delivery and
Evidence-Derived Maturity. ECOS-F:13:1 (RR-13-3) recorded that the
implementation-grade fidelity contract binding those two obligations
remained unspecified. This work package produces that contract — explicit,
testable, reviewable, certifiable.

## 3. Contract Document

The contract is written and promoted at:

```
lattice/docs/fidelity/c12-fidelity-contract.md
```

Clauses FID-1 .. FID-6:

| Clause | Obligation | Enforcement locus |
|---|---|---|
| FID-1 | Evidence-path resolution floor: every evidence-path reference of a walked claim record resolves to an existing record | `internal/fidelity` check `FID-1:<class>` — typed orphan findings, fail-closed |
| FID-2 | Designation references are NOT existence-checked; counted informationally only | Report counter `designation_references_informational` |
| FID-3 | Provenance presence where the ratified contract declares it (derived from the generated layer, never imposed) | Check `FID-3`; binding derived reflectively from `latticecontracts` types |
| FID-4 | No trust carriage in claim provenance: closed V-4/INV-8-8 marker vocabulary, mirrored — not exported — from the understanding gate | Check `FID-4` |
| FID-5 | Append-only evidence relationships — carried, not re-implemented | Admission identity-collision discipline; proven by DCV-3 (d2) |
| FID-6 | Closed walk scope: six claim classes, machine-verified against register and generated contracts | Check `FID-6` — drift is a failing check, never an assumption |

## 4. Realisation

| Artefact | Path |
|---|---|
| Fidelity validator (library) | `lattice/internal/fidelity/fidelity.go` |
| Fidelity CLI | `lattice/cmd/fidelitycheck/main.go` (exit 0 pass / 1 findings / 2 execution error; `-report` machine-readable output) |
| Integration corpus | `lattice/tests/fidelity_validation_test.go` (FV-1 .. FV-5) |
| Unit corpus (dark paths) | `lattice/internal/fidelity/fidelity_test.go` |

### 4.1 Closed walk scope (FID-6)

| Class | Evidence-path fields (FID-1) | Designation fields (FID-2) |
|---|---|---|
| FF-MATURITY-CANDIDATE | Supporting Evidence | Subject |
| FF-MATURITY-EVIDENCE | Supporting Evolution Evidence | Subject |
| FF-DISSONANCE-CANDIDATE | Supporting Evidence | Subject |
| FF-DISSONANCE-EVIDENCE | Supporting Evolution Evidence; Supporting Engrams | Subject |
| ECOS-UNDERSTANDING | Evidence; Source Knowledge | — |
| ECOS-REEVAL | Pinned Inputs | Trigger Origin |

The scope is closed: no new record class, no typed-target edge, no register
amendment — the walk rides Register Revision 14 as a checks-only consumer.

### 4.2 FID-2 design decision (recorded for review)

The generated positive fixtures reference phantom designation targets
(`ff-maturity-evidence-000`, `fa-engram-000`, `fa-assertion-000`,
`ecos-understanding-000`). A blanket "all references resolve" rule would
fail the real corpus. The contract therefore scopes existence-checking to
**evidence-path fields only** (FID-1) and counts designation-shaped
references informationally (FID-2): designation resolution consults
authority at read time, and existence-asserting it in the validator would
elevate addressing into authority (ADR-0146 authority axis).

### 4.3 FID-3 layering (honest posture)

Within the closed scope, Provenance is declared by exactly
ECOS-UNDERSTANDING and ECOS-REEVAL (verified reflectively in
`TestScopeCheckBindsGeneratedContracts`). The FF claim classes declare no
Provenance field in the ratified register; the contract imposes none.

The provenance-absence dark path is unreachable through a conforming store:
the generated contract layer enforces Provenance at admission (exactly-one
StructuredRecord), and a record that bypasses admission fails retrieval
revalidation first, surfacing as check `FID-WALK` (walk integrity), never
as a silently skipped record. The dark paths are therefore exercised at the
unit level against synthetic decoded objects
(`internal/fidelity/fidelity_test.go`) — that reachability split is itself
the FID-3 layering evidence.

## 5. Verification Evidence

### 5.1 Golden chain (FV-1, through real admission)

Nine fixtures persisted through the real admission pipeline form a fully
resolvable evidence chain covering all six walked classes:

```
assertion (asrt-positive-001)
  └── ECOS-UNDERSTANDING (Evidence, Source Knowledge → asrt-positive-001)
        └── ECOS-REEVAL (Trigger Origin, Pinned Inputs → ecos-understanding-001)
ff-evolution-evidence (ff-evolution-evidence-001)
  └── FF-MATURITY-EVIDENCE (→ ff-evolution-evidence-001)
        └── FF-MATURITY-CANDIDATE (→ ff-maturity-evidence-001)
  └── FF-DISSONANCE-EVIDENCE (→ ff-evolution-evidence-001; Supporting Engrams → fa-engram-001)
        └── FF-DISSONANCE-CANDIDATE (→ ff-dissonance-evidence-001)
```

Exact check surface (10 checks): FID-6, FID-WALK, FID-3, FID-4 and six
`FID-1:<class>` checks — all PASS.

Counters: 6 records walked across 6 classes; 8 evidence-path references
checked; 5 designation references counted (4 Subjects + 1 Trigger Origin);
8 trust carriage surfaces scanned (Provenance + Metadata on the two
provenance-declaring classes; Metadata only on the four FF classes).

### 5.2 Dark paths

| Test | Dark scenario | Verdict |
|---|---|---|
| FV-2 | Orphan evidence reference (unedited maturity candidate → `ff-maturity-evidence-000`) | Typed orphan finding naming the target; FID-6/FID-WALK unaffected |
| FV-3 | Admission-bypassing injections (Provenance-stripped document; type-mismatched document filed under the wrong class) | `FID-WALK` fail-closed naming both records; decoded-object planes (FID-3/FID-4) unaffected for the admissible estate |
| Unit | Provenance absent / nil / non-structured | FID-3 findings |
| Unit | Trust-marker keys (top-level and nested) on either carriage surface | FID-4 findings, surface-qualified dot-paths |
| Unit | Walk-table drift (undeclared field) | FID-6 fail-closed naming the field |

### 5.3 CLI execution record

```
$ go run ./cmd/fidelitycheck -store <golden>
ESTATE: 6 classes walked, 6 records walked, 8 references checked
FIDELITY: PASS   (exit 0)
```

The finding path returns `FIDELITY: FAIL` (exit 1). All planted dark
stores were created and destroyed in temporary directories; no dark corpus
touches the repository estate.

## 6. Authority-Axis Statement

- **Where authority does not live:** in the fidelity walk. Resolution is a
  presence observation; the validator grants nothing, admits nothing,
  repairs nothing and evaluates no trust semantics (the FID-4 scan is
  vocabulary-based, V-4 posture).
- **Where authority does live:** in the Authority Domains that own the
  records, in governance which owns the trust vocabulary the scan refuses
  to carry, and in the Authority review act accepting this contract.
- **What authority is exercised:** none. The walk is read-only over the
  store contract surface (Enumerate / Retrieve / Exists).
- **What authority is prohibited:** repair or silent absorption of orphan
  or trust-carriage findings; existence-assertion of designation
  references; imposition of fields the register does not carry; extension
  of the walk scope without a new contract revision.

## 7. Disposition

GAP-5 closed; HR-5 completed. The C-12 implementation-grade fidelity
contract exists, is explicit, testable, reviewable and certifiable, and its
verification corpus is green.
