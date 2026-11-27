# ECOS-F:8:0 — D-6 Engram Boundary Review

> Work unit: **ECOS-F:8:0** · Commission: **AUTHORITY-ECOS-F-8-0-COMMISSION-01**
> · Date: 2026-11-27. Commission question **Q8** answered: formal Engram
> Boundary interpretation, artefact interaction model, lifecycle and
> certification implications — with explicit ACA-09 traceability.
>
> **ANALYSIS RECORD — FORMAL RECOMMENDATION ONLY.** Nothing is implemented;
> no Engram machinery, production artefact or lifecycle behaviour is
> created. Recommendations are recommendations; authority remains external.

---

## 1. Formal Engram Boundary interpretation

**Recommended boundary statement:**

> An Understanding Artefact is the durable descriptive record of an
> Understanding Event's output layer. It is **not** an Engram, never an
> Engram Candidate, and never performs Engram Construction. Understanding
> work terminates at the Understanding Artefact; Engram Construction is a
> separate, distinct, governance-gated stage that may *consume* the
> artefact as an input and produces Engram Candidates only through its own
> machinery.

**ACA-09 traceability (all binding):**

| Boundary element | ACA-09 anchor (locator: `ECOS-F/ECOS-F-ACA-09-...-determination.md`) |
|---|---|
| Understanding does not directly produce Engrams | D-1 L112–114 |
| Authoritative output layer = Understanding Results / Candidates / Signals | D-1 L116–158 (Clarification L150–158) |
| Sequence: Understanding Event → Results/Candidates/Signals → Engram Construction → Engram Candidate → Governance → Engram | D-1 L118–144 |
| An Understanding Event does not guarantee production of an Engram; zero to many Engrams through subsequent Engram Construction | D-2 L219–234, L240–260 |
| Engram construction is distinct from Understanding synthesis | IA-05 §13.4 (`implementation-architecture/IA-05-understanding-and-evaluation-contract.md` L737–739; restated L966) |
| An Understanding Result is not an Engram (Transient · Execution Scoped · Synthesis Output) | IA-05 §14.1–14.2 L743–759 |
| ADR-0123 retains authority for Determinism/Provenance/Attribution/Event Identity/Event Lineage/Conflict Behaviour | D-2 Consequence L264–290 |
| Historical reference-not-copy principle (Engram not an independent source of truth) | engram-model.md L189–233 — consumed unchanged (D-2 #18) |

## 2. Artefact interaction model

```text
Understanding Event (execution artefact — UM L1020; NOT the class)
        │ deterministic production (M6-2)
        ▼
Understanding Results / Candidates / Signals   ← ACA-09 D-1 output layer
        │
        ▼
UNDERSTANDING ARTEFACT  ← the one F:8 class (DI-C): durable descriptive
        │                 record of the output layer; admitted (D-5 §1);
        │                 seam-resolved (M6-7); provenance-carried (M6-4)
        │
        ▼ (OPTIONAL — separate stage; the artefact is an input candidate,
        │  never the constructor)
Engram Construction  ← IA-05 §13: consumes Understanding Results,
        │              Understanding Event, Source Knowledge, Perspective
        │              and Lens Information (IA-05 L711–719); distinct
        │              from Understanding synthesis (L737–739)
        ▼
Engram Candidate
        ▼
Governance   ← "Engines Propose / Governance Decides"
        ▼
Engram   ← zero to many per Event (ACA-09 D-2)
```

Boundary rules derived (recommendation):

- **B-1 The artefact never constructs.** No F:8 work unit may implement,
  invoke or extend Engram Construction (EX-1..EX-6 posture; commission
  §6).
- **B-2 The artefact is consumption-eligible, not construction-
  authoritative.** Engram Construction may consume Understanding Results
  and the artefact as inputs (IA-05 §13.2); the artefact confers no
  authority on the construction outcome and is not a governance input to
  Engram governance.
- **B-3 No authority exercise.** The artefact exercises no artefact
  authority reserved by ACA-09 D-3..D-5 (Evolution/Maturity/Dissonance
  classes; IA-08 ownership, ACA-09 L366–373, L393–400) — mirroring the
  proposed :8:6 evidence anchor (work-package definition table row
  :8:6).
- **B-4 Reference-only linkage.** Artefact ↔ Engram-side linkage is by
  typed reference (IR-3 pattern; ACA-09 D-6 L404–444), never by
  embedded copy and never by discovery expression (ADR-0152 D-I).
- **B-5 Ambiguity routes.** Any proposal that blurs the boundary — e.g.
  an artefact field that pre-stages Engram Candidates — is a
  constitutional concern routed under D-CON-1 CR-3.

## 3. Lifecycle implications

- The artefact's lifecycle (D-1 §5) terminates at durable descriptive
  record + use; it carries **no maturity, evolution, dissonance, dormancy
  or decay machinery of its own** — those remain IA-08-owned classes
  (ACA-09 D-4/D-5) and Engram-side doctrine (engram-model.md F:5.10,
  consumed as background only).
- Engram-side dormancy-without-identity-loss (engram-model.md
  L1218–1220, L1526) is compatible and untouched by F:8.
- The artefact's optional hand-off into Engram Construction is a
  **consumption event**, not a lifecycle transition of the artefact.

## 4. Certification implications

- **M6-10 (Engram Boundaries demonstrated and certified)** — the D-6
  boundary rules B-1..B-5 are the demonstration subject; recommended as
  closure criteria per charter evaluation CA-4 (replay + engram
  boundaries belong in closure criteria) and IS-7 (Engram Boundaries
  recorded and demonstrated).
- **M6-3 (no understanding path grants authority)** — B-3 is the
  demonstration subject at the boundary.
- **B-12 invariant precedent:** the ECOS-F:5 Layer-2 Invariant Engine's
  Engram construction boundary invariant (non-mutation of canonical
  knowledge; IA-05-AC8/AC9 lineage) is the closest certified precedent
  for a machine-checkable boundary invariant; recommended as the pattern
  for :8:6 demonstrations (pattern consumption, not machinery reuse
  claims beyond what is certified).
- Certification posture remains CP4-C1..CP4-C8 floor + Understanding
  Capability Extension (DI-A); no new certification family.

## 5. Recommendation

1. **Adopt the ACA-09 chain unchanged** as the governing boundary model
   (D-6 §1 table) — the historical model required **no adaptation** on
   this boundary (D-2 #1–#3, #18 UNCHANGED).
2. **Define the Understanding Artefact class as construction-free**
   (B-1..B-5) in the D-8 specification.
3. **Reserve all Engram-side realisation to its owning streams**
   (Engram Construction realisation work is not F:8 scope; RE-EVALUATE
   and runtime/lifecycle are reserved to ECOS-F:9 per R-4/EX-1/EX-2).
4. **Route ambiguities under CR-3** without local interpretation.

*End of D-6.*
