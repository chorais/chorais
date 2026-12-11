# D04-D2 — Artefact Projection Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 · Deliverable of §15 (D04-D2)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01)
> Field classes: **Required** (formation cannot be admitted without it) · **Useful** (default-on where cheap, droppable) · **Optional** (declared/depth-scoped only) · **Forbidden** (never projected). Projection forms: **Raw** (verbatim record content) · **Summarised** (typed projection, not full record) · **Metadata** (identity/digest/state only) · **Not Included**. Sources: ratified contracts (`internal/contract/gen/latticecontracts_gen.go`, cited `gen:…`), doctrine per file §, code audit per path:line.

## 1. Class-level matrix (act §6 — Include / Exclude / Why)

| Artefact | Dereference posture | Include | Exclude | Why |
|---|---|---|---|---|
| KF-1 Assertions | DP-1 (new) | Statement, epistemic posture, revision pin, visibility, lineage/contradiction presence | Referenced records (evidence chain beyond one hop), full provenance chain | The statement IS the knowledge; doctrine already designates Selected Knowledge as provider input (IA-05 §7–8). Fixture B proves content-blindness without it |
| KF-2 Relationships | DP-1, corpus-scoped only (new) | Type, Direction, AcceptanceState, Confidence, Strength for intra-corpus relationships | Anything whose participants exit the declared corpus; relationship evidence/provenance | RELATIONSHIP INFLUENCE = DEMONSTRATED makes awareness evidence-backed; no-widening keeps discovery in Pathfinder (PCG-9) |
| KF-3 Collections | DP-3 | Nothing in formation | All collection content | Collections are pure reference structures (collection-model §2–4); membership-scoped discovery is Pathfinder's; Synthesis receives the declared corpus, not a collection expansion |
| KF-4 Engrams | DP-1 when accepted-and-declared; Candidates DP-3 | Understanding content of an accepted Engram declared as input | Engram Candidates (never); acceptance/approval metadata as authority | Understanding content is knowledge for later formation (knowledge-ontology F:1.5/F:1.11); candidates are governance inputs, not provider inputs (ratified ownership model) |
| KF-5 Perspectives | DP-1 + DP-2 (existing) | Purpose/Configuration explanation (verbatim), selection effects | Full Configuration internals as text | Working precedent: perspective drives selection (effect) and its declared explanation enters conditioning verbatim (`provider.go:98-100`) |
| KF-6 Lenses | DP-1 (existing — the precedent) | Vocabulary terms, conditioning projection (Purpose/Scope/GovernanceRules emphases) | Nothing further | The single working dereference-and-project precedent (`lens/conditioning.go:61-81`); GAP1 W4 |
| KF-7 Reasoning Goals | DP-1, declared-input (existing) | Aim verbatim | — | Goal is a condition, never a record (`goal.go:11-12`); the declared question is the reasoning intent |
| KF-8 Understanding Strategies | DP-1, code-pinned (existing) | Strategy vocabularies (closed sets) | — | Strategy = How; code-pinned declaration is the determinism guarantee (`understand.go:269-279`) |
| KF-9 Confidence Context | DP-2 | Declared canonical basis per item (with the item) | Confidence-family vocabulary as prompt text beyond the declared basis | Families are code-pinned closed vocabulary (`confidence.go:44+`); the per-item held strength is what the provider reasons over (PCG-2) |
| KF-10 Provenance Context | DP-3, one-hop refs only | ProvenanceType per record; one-hop Evidence refs | Full chain values, chain resolution beyond depth 1 | Provenance answers governance/lineage questions, not understanding questions (NB-1/NB-2); chain values are noise in the reasoning context |
| KF-11 Governance Context | DP-3 | Visibility classification riding with each record (PCG-7) | Authority, trust postures, review/approval, challenge history | The provider receives no authority; governance evaluates the candidate after formation (governance-model §2, §7) |

## 2. Field-level classification (act §6 Required/Useful/Optional/Forbidden)

### KF-1 Assertion fields (contract `gen:165-181`)

| Field | Class | Form | Why |
|---|---|---|---|
| Statement | Required | Raw | PCG-1 — the knowledge itself; irreducible core of the gap |
| FactStatus | Required | Raw | PCG-2 — epistemic posture changes how a claim should be weighed |
| CanonicalConfidence | Required | Raw | PCG-2 — held strength; low-confidence claims must weigh differently |
| RevisionPin + ContentDigest | Required | Metadata | PCG-6 — unstamped content refused, never defaulted; the replay anchor |
| VisibilityClassification | Required | Metadata | PCG-7 — disclosure posture rides with the record |
| DerivedFrom, Supersedes | Required | Metadata (refs) | PCG-3 — supersession must be markable; targets not dereferenced |
| Contradictions | Required | Metadata (refs) | PCG-4 — conflict awareness is the DEMONSTRATED differential; targets not dereferenced |
| Evidence | Useful | Metadata (one-hop refs) | PCG-5 — one hop default; deeper chains Optional (depth-scoped by future act) |
| Provenance | Useful (type) / Forbidden (values) | Metadata | Type informs admissibility; full chain values are reasoning noise (NB-2) |
| PerspectiveConfidenceProfiles | Optional | Summarised | Not exercised in session evidence; only with a declared multi-profile posture |
| Authority, Behaviour, PerspectiveInterpretations, Metadata | Forbidden | — | Governance surfaces and interpretive meta noise; the provider receives no authority |

### KF-2 Relationship fields (contract `gen:186-203`)

| Field | Class | Form | Why |
|---|---|---|---|
| Type, Direction (From → To) | Required | Summarised | PCG-8 — the typed triple is the relationship's meaning |
| AcceptanceState | Required | Metadata | An unaccepted relationship must not read as knowledge |
| Confidence, Strength | Required | Raw | Weighs participation (PCG-8; synaptic-model §7: confidence is state) |
| RevisionPin + ContentDigest | Required | Metadata | Admission precondition |
| Participants | Required | Metadata (refs) | Direction is expressed over declared corpus ids |
| Evidence, Provenance, PerspectiveContext, Lifecycle, Classification, DerivedFrom, Contradictions | Forbidden | — | Reasoning noise (NB-4); participation is the carried signal |
| Aggregate relationships | Not Included | — | No formation consumption of aggregates at this posture |

### KF-3..KF-11 field dispositions

- **Collections** (`gen:220-234`): every field Not Included in formation. Name/Purpose/Scope would enter only via a future declared-scope surface — Optional, requiring its own definition act (Pathfinder's `collections` command already stewards collection traversal).
- **Engrams** (`gen:270-298`): when accepted-and-declared — Understanding content Raw (Required); SourceKnowledge, Provenance class, Attribution, LensChain identity, Digest, RevisionPin Metadata (Required); EngramConfidence/Validity Useful; ApprovalState/PreservationMode/Materialisation Metadata (never authority). Engram **Candidates**: all fields Forbidden as provider input (D04-D1 §5).
- **Perspectives** (`gen:239-249`): Purpose/Configuration-explanation Raw (Required, existing); GovernanceRules/Scope Metadata (effect-bearing); full Configuration text Not Included.
- **Lenses** (`gen:254-265`): Vocabulary terms Raw (Required when declared); conditioning emphases Summarised (Required, existing); everything else unchanged.
- **Reasoning goal** (`goal.go:47-70`): Aim Raw (Required); Resolution/lineage/attribution Metadata (existing).
- **Strategies** (`strategy.go:87-108`): vocabularies Raw-as-declared (Required); digests Metadata.
- **Confidence**: declared basis per item Raw (Required); family vocabulary Metadata.
- **Provenance** (`chain.go:29-64`): PR-1..PR-6 chain values Forbidden in prompt; element *answers* remain governance/lineage surfaces.
- **Governance** (`gen:2032-2099`, `trust.go`): visibility classification riding per record Required; everything else Forbidden or Not Included.

## 3. The Minimum Useful Context (act §16/§17)

The composition of record for any formation:

```text
Minimum Useful Context =
  declared corpus as AssertionBlocks (statement + posture + pin + lineage/contradiction presence)
+ corpus-scoped RelationshipBlocks (typed triples)
+ declared conditioning (perspective explanation, lens vocabulary/conditioning — existing channels)
+ instruction envelope (Aim, strategy vocabularies, output contract, lineage pins, attribution — PCG-13)
```

Nothing below this composes a content-ful understanding (Fixture B proves it); nothing above it is Required for the U1-class question (D04-D3 quantifies the noise boundary). The echo provider remains the structural reference surface; the content-resolving provider consumes exactly this context (no fork of the chain — WS-D-UR-01 C5).

## 4. Explainability check (AC-D04-6)

Every Include/Exclude cell above carries its Why; the independent-reviewer test is: *for any field, the row answers "why included or excluded"* — grounded in either doctrine citation, ratified determination (RELATIONSHIP INFLUENCE = DEMONSTRATED), or the GAP1 evidence (W1–W5). No cell rests on unexplained preference.
