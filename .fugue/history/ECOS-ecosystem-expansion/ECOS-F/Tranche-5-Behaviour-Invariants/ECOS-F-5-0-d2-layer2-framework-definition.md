# ECOS-F:5:0 — D-2 Layer-2 Framework Definition

## Status

Submitted for Authority Acceptance Review (Commission S-2; AC-5..AC-8).

Definition only. No implementation is authorised or performed by this
work unit; nothing in this document creates executable surface.

## 1. Authority Posture

The framework is defined under:

- **ADR-0140 D-5** — the four-layer authority separation
  (L1 Schema Validation · L2 Semantic Validation · L3 Governance
  Validation · L4 Runtime Validation), ratified verbatim in the
  charter Layer Architecture section; *Schema ≠ Governance*.
- **G-7 Layer-2 Validation Posture Amendment act**
  (`ECOS-F/ECOS-F-5-G7-layer-2-validation-posture-amendment-authority-act.md`)
  — establishes Layer-2 Semantic Evaluation as a distinct execution
  surface authorised to evaluate meaning but not to alter structural
  truth or grant governance outcomes. The charter's layer table is
  henceforth interpreted under that amendment (amendments A-1..A-5).

## 2. Execution Responsibilities of Layer-2

The layer-2 engine and behaviour surfaces (per the G-7 amendment A-2)
are authorised to:

1. **evaluate** semantic invariants over the recorded corpus
   (INV-B-1; 259 registered invariants at Register Revision 11);
2. **evaluate** behavioural outcomes for the family behaviours
   (INV-B-2..B-5) and trust/visibility surfaces (INV-B-6/B-7,
   INV-X-12);
3. **evaluate** lifecycle transitions, relationship semantics,
   collection semantics, trust posture and visibility posture;
4. **propose** — emit evaluation outcomes as recommendations,
   signals and proposed transitions.

Layer-2 is NOT authorised to (G-7 A-2; charter E-4/E-5):

1. grant governance decisions, approve records, change status,
   confer trust or visibility;
2. alter register truth (Register Revision 11), layer-1 outputs, or
   generated contracts;
3. mutate canonical knowledge (INV-B-12; IA-05-AC8/AC9);
4. perform discovery (B-8/B-9 → ECOS-F:6), orchestration (B-10 →
   ECOS-F:8, gated G-4), evolution-pipeline/mesh re-evaluation
   (B-11 → ECOS-F:7, gated G-6) or identity issuance (B-13 →
   ECOS-F:12, gated G-8).

**Binding doctrine: Engines Propose, Governance Decides.**

## 3. Authority Boundaries (per layer)

```text
L1 Schema Validation (lattice internal/contract + gen surface)
   Evaluates: structure only — requiredness, types, cardinality,
   optionality, closed-enum membership, reference typing,
   structural invariants. Outcome: contract-conformant / defective.
   Framework rule: L2 consumes only contract-conformant records;
   L1 never evaluates meaning; L1 failure never triggers L2
   evaluation, repair, re-derivation or re-evaluation of meaning.

L2 Semantic Evaluation (this tranche's surface; to be implemented
   at ECOS-F:5:1..5:3)
   Evaluates: meaning per ratified semantic ADRs over the recorded
   corpus and realised records. Outcome: evaluation outcomes
   (proposals). Failure semantics: fail-closed per owning doctrine.

L3 Governance Validation (ADR-0124 Governance Stewardship Model)
   Owns: authority, approval, decision, arbitration, trust grants,
   visibility grants, status grants. Framework rule: L2 outcomes
   are inputs to L3; L2 never writes L3 state; the ladder
   (INV-B-2) evaluates semantics only — decisions remain L3.

L4 Runtime Validation (implementation layer)
   Grants no architectural authority. Framework rule: provider and
   runtime mechanics (internal/store/{fs,sqlite,postgres}) remain
   beneath the layer contract; behaviour surfaces ride on certified
   persistence without altering it (see §5).
```

## 4. Evaluation Boundaries

```text
EB-1  Corpus-fidelity boundary — the engine evaluates the recorded
      invariant corpus exactly as registered (INV-N rules, owning-
      determination citations). No invariant is reinterpreted,
      reclassified or added at layer 2; new semantics enter only
      via owning-record amendment → register amendment →
      regeneration (register header discipline).
EB-2  Structural-posture boundary — behaviour design operates
      against the recorded reference postures: 4 graph components
      (OBS-V-01-A); 9 untyped reference fields (OBS-V-01-B);
      effective RecordReference multiplicity (OBS-V-01-C); the
      ghost-identifier admission boundary (OBS-V-01-D; reconciled
      in D-3 §5). No structural correction is performed.
EB-3  Doctrine boundaries — ADR-0134 D3–D4 (trust fail-closed at
      use, event-bound, never cached); ADR-0133 (visibility
      evaluated at access, no path caching); ADR-0117 (engines
      propose, governance decides); ADR-0125 (collections are
      reference sets, not partitions); IA-05-AC8/AC9 (non-mutation).
      These are binding, not advisory.
EB-4  Scope boundary — cross-component semantic flows may traverse
      untyped reference surfaces (RA-1 constraint); layer-2
      evaluation operates per component with recorded untyped
      cross-component surfaces; governance implications recorded,
      never silently assumed away.
```

## 5. Interaction with Persistence Layers

```text
PI-1  The engine evaluates over records retrieved through the
      certified provider surfaces (lattice internal/store: fs,
      sqlite, postgres). Evaluation adds no provider semantics and
      no storage schema.
PI-2  Evaluation outcomes are transient proposals unless a ratified
      doctrine provides a persistence surface for them; trust
      values are never cached (EB-3); visibility is evaluated at
      access (EB-3); no evaluation-result store is introduced by
      this framework.
PI-3  Provider equivalence over behaviour surfaces is a CP-2
      obligation (C-6): evaluation outcomes must be provider-
      invariant where ratified; SD-1 restart validation re-executes
      per provider on any store-semantics change (P-CON-05).
PI-4  B-12 non-mutation: behaviour surfaces never write canonical
      knowledge; the certified providers' existing write paths are
      the only mutation paths, and they remain untouched by
      behaviour work.
```

## 6. ADR-0140 / G-7 Compatibility Demonstration

| Framework rule | ADR-0140 D-5 requirement | G-7 amendment | Compatible |
|---|---|---|---|
| L2 evaluates meaning only over contract-conformant records | Schema validation never evaluates meaning | A-2 evaluation authority; A-1 layer revision | YES |
| L2 never grants governance outcomes | contract-conformant ≠ governed/trusted/visible/accepted/authoritative | A-2 second list (prohibitions); C-6 | YES |
| L1 unchanged, byte-stable | layer-1 owns structural truth | A-1 L1 row (unchanged); G7-F-1 | YES |
| L3 owns all decisions | governance layer separate | A-1 L3 row; Engines Propose binding | YES |
| L4 grants no architectural authority | runtime is implementation | A-1 L4 row | YES |
| Ghost identifiers admissible at L1, evaluable at L2 | — | A-3 adopts the OBS-V-01-D posture as the starting point | YES |
| OBS-4:3-C / OBS-4:4-C / TemporalInstant evaluated at L2 | — | A-4 routed enforcement authority | YES |

Compatibility: **DEMONSTRATED** (AC-8). No framework rule conflicts
with the D-5 boundary or the amendment; the G-7 act's amendment A-1
four-layer revision (L1 structural · L2 semantic · L3 governance ·
L4 runtime execution) is the framework's direct basis.

## 7. Disposition

**Layer-2 Framework — DEFINED.** Implementation of this framework is
the commissioned subject of ECOS-F:5:1 (INV-B-1), 5:2 (family
behaviours) and 5:3 (trust/visibility/X-12), each under separate
commissions.
