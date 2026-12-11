# AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 — Evidence Dereference Model & Understanding Formation Content Architecture — ALL DELIVERABLES

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01)
> Act of record: commission filed verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04.md`; disposition of record `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01.md` (PASS — DESIGN-04 COMPLETE · ACCEPTED; dereference model DP-1/2/3 ratified; Minimum Useful Context ratified; Two-Tier Replay ratified; TD-SYN-7 split ratified as 7A/7B; CF-SYN-1 RESOLVED AT DESIGN LEVEL — Implementation Required). Design-only commission (act §2): nothing implemented, nothing run, no estate touched. Aggregate of D04-D1..D6 below, concatenated byte-faithfully.

---

# D04-D1 — Understanding Content Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 · Deliverable of §15 (D04-D1)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine or code, cited), **Inference** (reasoned from facts), **Assumption** (unverified). Design-only commission: nothing is implemented, nothing is run, no estate is touched (act §2).

## 1. Purpose and binding inputs

This deliverable defines the **Understanding Content Model of record**: what content enters understanding formation, in what form, under what conditions, and what must never enter. Binding inputs consumed: WSG-SYN-GAP1 (CF-SYN-1 source, Disposition-01 §9), SYN-EC1..EC4, the ratified Synthesis ownership model, SP-1..SP-6, and the doctrinal corpus of act §4. The `PCG-1..13` requirement set of WSG-SYN-GAP1 §3 is adjudicated here; identifiers PCG-n are retained for traceability.

## 2. The decisive doctrinal finding (Fact)

The doctrine **already specifies content projection**. IA-05 §7–8 defines the **Provider Input Package** as containing: Reasoning Goal, Understanding Strategy, Perspective, Lens Chain Identity, **Selected Knowledge**, Understanding Context, and System Prompt — and §8.4 states the provider "receives only the selected subset" of knowledge. understanding-model §13 lists **Knowledge State** as a replay input. The ratified formation chain therefore intends dereferenced knowledge content to reach the provider.

The Evidence-Dereference Gap (CF-SYN-1) is thus **not a doctrine gap — it is an implementation-posture gap**: the runtime request of record (`ProviderRequest{Goal, Strategy, WorkingSet, Conditioning}`, `internal/generation/provider.go:53-62`) carries corpus members as `RecordReference` identifiers only, with no store access anywhere in formation (`workingset.go:217-221, 300-330`; GAP1 W1–W5). Design-04's work is to specify the projection contract that closes that posture toward the already-ratified doctrine — not to invent new doctrine.

**Disclosed doctrine negatives** (Inference from the source review): the terms *dereference*, *projection*, *conditioning*, and *noise budget* do not appear in the doctrinal corpus; the doctrinal vocabulary is Provider Input Package / Selected Knowledge / Working Set / reattribution. This model therefore formally ratifies **Dereference** and **Projection** as composite terms of art — constructed from the ratified Provider Input Package doctrine, in the same manner the Composite Understanding Lifecycle was ratified (DESIGN-03-DISPOSITION-01 §7) — and does not present them as quoted doctrine.

## 3. The Dereference Model of record

Three dereference postures exist; every artefact class is assigned exactly one, and no implicit dereference remains (AC-D04-7):

| Posture | Definition | Classes of record |
|---|---|---|
| **DP-1 Dereference-and-Project** | The record is resolved from the estate at formation time and its content (or a defined projection of it) enters the provider request, pinned by content digest | Assertions, Relationships (corpus-scoped), Lenses (existing), Perspectives (existing), Accepted Engrams (when declared as inputs) |
| **DP-2 Dereference-by-Effect** | The record is resolved and influences formation, but enters the request only as digest/effect, never as prompt text | Perspective selection effects (existing); confidence basis evaluation |
| **DP-3 Identity-Only** | The record never enters the request; only its identifier/disposition does | Collections (in formation), governance context, provenance chain values beyond one-hop, Engram Candidates |

Current code posture vs model of record (Fact): Perspective and Lens already DP-1 (the working precedents — `internal/perspective/runtime.go` load; `internal/lens/conditioning.go:61-81`); Assertions, Relationships, Engrams, Collections are currently DP-3 or absent and move to their verdicts above; governance context and deep provenance remain DP-3 **by design, not by omission**.

## 4. Content Sufficiency Model — the DereferencedEvidenceBlock

The minimum schema projected per corpus assertion (grounded field-by-field in the ratified contract `gen:165-181`; every field carries its revision/knowledge-state pin per PCG-6):

```text
AssertionBlock {
  Id                          // identifier (identity, not content)
  RevisionPin                 // register revision + record revision/knowledge state (PCG-6) — REQUIRED
  ContentDigest               // SHA-256 of the dereferenced record as read (REQUIRED)
  Statement                   // the SVO knowledge text (PCG-1) — REQUIRED
  FactStatus                  // epistemic posture (PCG-2) — REQUIRED
  CanonicalConfidence         // held strength (PCG-2) — REQUIRED
  ProvenanceType              // Declared/Inferred/Correlated/Experiential/External (PCG-5) — REQUIRED, metadata only
  VisibilityClassification    // disclosure posture rides with the record (PCG-7) — REQUIRED
  DerivedFrom[] / Supersedes[]// presence + target refs, NOT dereferenced (PCG-3) — REQUIRED as refs
  Contradictions[]            // presence + target refs, NOT dereferenced (PCG-4) — REQUIRED as refs
  Evidence[]                  // one-hop RecordReferences (PCG-5) — USEFUL; deeper = Optional, depth-scoped
}
```

The minimum schema projected per corpus-scoped relationship (PCG-8; contract `gen:186-203`):

```text
RelationshipBlock {
  Id, Type, Direction (From → To), AcceptanceState, Confidence, Strength   // REQUIRED
  ContentDigest, RevisionPin                                              // REQUIRED
}
// Participants outside the declared corpus → the relationship is NOT projected (PCG-9, no widening)
```

Accepted-Engram block (only when an accepted Engram is a declared formation input):

```text
EngramBlock {
  Id, Understanding content (the understanding statement of record)  // REQUIRED — this IS knowledge for later formation
  SourceKnowledge[] refs, Provenance class, Attribution, Digest, RevisionPin  // REQUIRED
  // Accepted-state authority metadata (approval, acceptance state) is carried as identity/metadata, never as authority delegated to the provider
}
```

**Sufficiency rule**: every provided item is stamped (RevisionPin + ContentDigest) or it is **refused, not defaulted** (PCG-6). Unstamped content cannot be replayed and therefore cannot be admitted (replay doctrine, D04-D4).

## 5. Engram determination (act §9 — the three-way question)

The Authority requires an explicit choice. Determination of record:

**Accepted Engram → Context-Only-as-Declared-Input; Engram Candidate → Never Directly Consumed.**

- An **accepted Engram**, when declared as a formation input, participates as knowledge (doctrine: engrams are "composite and first-class participants in later understanding" — knowledge-ontology F:1.5, F:1.11; IA-05 §6.3 admits engrams to the working set; PSU-008 admits engrams as understanding inputs). Its *understanding content* is projected (DP-1) because that content is precisely "what was understood" — it is knowledge for the new formation. Its acceptance/authority metadata is metadata, not delegated authority.
- An **Engram Candidate** is never directly consumed by the provider. The candidate is the *output* of formation and the *input to governance* — the ratified ownership model (Synthesis constructs; Governance evaluates admissibility; DESIGN-03-DISPOSITION-01 §5) makes the candidate's consumption a governance act, not a formation act. A provider consuming its own in-flight candidate would collapse formation and governance into one concern and break the boundary the programme just ratified.

The distinction is explicit and enforceable: `EngramCandidate` remains a formation-output type with no read path into any `ProviderRequest` construction site (all three construction sites audited: `cmd/lattice/understand.go:357-358`, `internal/synthesis/synthesis.go:276`, `cmd/lrv/main.go:1177`).

## 6. Conditions of projection (act §7 assertions; §8 relationships)

| Field class | Condition of provision |
|---|---|
| Statement, FactStatus, CanonicalConfidence | Always, for every declared corpus member |
| RevisionPin, ContentDigest, VisibilityClassification | Always — admission precondition |
| DerivedFrom / Supersedes / Contradictions | Always as **refs + presence**; the referenced records are **not** dereferenced (no widening). A superseding record is marked, not discounted silently |
| Evidence chain | One hop by default (direct evidence references, not dereferenced); deeper chains **Optional**, only when a future act scopes dereference depth |
| Provenance | Type-level always; full chain values never in the prompt (noise budget NB-2) |
| Relationships | Projected only when **both participants are declared corpus members**; Type, Direction, AcceptanceState, Confidence, Strength always; relationship Evidence/Provenance/PerspectiveContext **Not Included** |
| Participation meaningfulness | Yes — grounded: RELATIONSHIP INFLUENCE = DEMONSTRATED (AUTHORITY-…-02-DISPOSITION-01 §5). Corpus-scoped relationship awareness is evidence-backed, not speculative |

## 7. What must never enter formation (boundary of record)

1. **Non-declared estate content** — no widening beyond declared references plus corpus-internal relationships (PCG-9). Discovery is Pathfinder's stewardship (service-nomenclature model; RegistryHub = Meaning, Pathfinder = Discovery).
2. **Governance decision surfaces** — ReviewedBy/ApprovedBy never carried or fabricated; the provider receives no authority (TD-SYN-4; governance-model §2: governance manages authority/trust "rather than the content of the artefacts").
3. **Governance-refusal semantics** — a visibility-restricted record is refused or disclosed per its classification, never silently included (PCG-7).
4. **Unstamped content** — refused, never defaulted (§4 sufficiency rule).
5. **Engram Candidates** (§5) and **in-flight governance context** (the use-time trust verdict is discarded, never persisted — `internal/understanding/trust.go:27-72` — and never projected).

## 8. Fail-closed dereference validation (closes GAP1 W3)

Dereference is an explicit, validated step. Typed refusals of record (new contract classes for IMPLEMENTATION-04 to realise, assessed against the established classification discipline):

| Condition | Behaviour |
|---|---|
| Phantom reference (no such record) | Typed refusal — **fail closed** (closes W3: ENG-N2 becomes exercisable) |
| Estate record revision ≠ RevisionPin | Typed refusal (stale-pin) — replay/formation may never read content that does not match its pin |
| Content digest ≠ ContentDigest pin | Typed refusal (content drift) — the RAT-RS14-F5 posture extended to corpus content |
| Visibility-restricted record | Typed refusal or disclosed restriction per classification |
| Superseded record declared as current | Provided with explicit supersession marker (never silently treated as current) |

## 9. Compatibility (AC-D04-8)

The model preserves: the ratified ownership model (candidate ≠ accepted; governance handoff unchanged); SP-1..SP-6 (stewardship derivation, read-plane posture, fail-closed); the no-widening boundary; provider provenance (extended with a **Dereference Manifest** — the set of projected content digests — so lineage records *which content the formation actually read*); `lrv` untouched (read-only reference; the structural chain does not fork — WS-D-UR-01 C5); the SDK boundary. Replay implications are specified in D04-D4; per-field classification in D04-D2.

## 10. Disclosed absences

- The DereferencedEvidenceBlock schema is a design contract; the wire encoding is an Implementation-04 concern.
- Perspective Confidence Profiles on corpus assertions were not exercised in the session evidence; their projection is classified **Optional** (D04-D2) by contract reading, not execution (same disclosure as GAP1 §6).
- The engram-as-declared-input surface does not exist in the CLI of record; its commissioning (flags, contract) is an Authority decision point recorded in D04-D6.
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
# D04-D3 — Noise Budget Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 · Deliverable of §15 (D04-D3)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01)
> Design-only. Answers act §11 (NB-1..NB-5) and §16's constraint: neither "all content" nor "minimal metadata" is assumed — the **Minimum Useful Context** is identified (D04-D2 §3) and this deliverable draws the noise boundary around it.

## 1. The noise principle of record

Every projected byte must earn its place by changing what a competent reasoner would conclude, or by protecting a governance/replay guarantee. Content that changes neither is **noise** — and noise is not free: it dilutes attention over the knowledge that matters, invites the provider to reason about metadata instead of knowledge, and widens the content surface that replay must pin. The dereference posture (D04-D1 §3) is therefore deliberately asymmetric: knowledge content is projected Raw; everything governance-shaped is projected as metadata, refs, or not at all.

## 2. NB-1 — When does provenance help?

Provenance in the reasoning context helps when the **admissibility of a claim is part of the question**:

- Low-confidence or unevidenced claims, where held strength changes the conclusion (PCG-2 — "how strongly is this held?").
- Disputed or contradictory regions, where knowing a claim is Declared vs Inferred vs External changes how contradiction should be treated (PCG-4 + PCG-5).
- Understanding destined for governance handoff, where candidate explanations that cite posture are more auditable.
- Supersession, where "this supersedes X" changes which statement is current (PCG-3).

In all four cases the *type and posture* of provenance is what helps — never the full chain.

## 3. NB-2 — When does provenance become noise?

Provenance becomes noise when it answers questions the formation was not asked:

- **Full chain values** (PR-1..PR-6 resolution answers — `chain.go:29-64`): these are governance and lineage surfaces; a reasoner asked "what is known about Bob and Alice?" does nothing with them.
- **Deep evidence chains** beyond one hop: the direct evidence reference is signal; the transitive closure is investigation — Pathfinder's or an operator's job, not the provider's.
- **Authority/trust apparatus** (approval states, trust postures, review roles): projected authority is worse than noise — it invites the provider to believe it is governed when it is not (Forbidden in D04-D2).
- **Per-item repetition of identical posture**: a corpus of uniformly `Evidenced/0.9` records does not need the posture restated per record in prose — the structured block carries it once, cheaply.

**Budget rule of record**: provenance is projected as *typed metadata riding with the record* (type, posture, refs, pin), never as narrative or chain text. Metadata cost per record is bounded and constant; chain cost grows with the estate and is excluded by default.

## 4. NB-3 — When does relationship context help?

Corpus-scoped relationship context helps when relationship participation **changes the conclusion**:

- Support aggregation — two assertions joined by `Supports` warrant a stronger combined claim than either alone (PCG-8; the U1 estate's `Supports(bob → alice)` is exactly this shape).
- Conflict detection — a `Contradicts` edge must be surfaced for conflict-aware formation (PC-02 posture: no silent reconciliation; the PCG-4 channel makes that posture *effective* rather than vacuous).
- Corroboration and derivation structure — `Corroborates`/`Derives` edges change which claims are independent evidence and which are downstream of others.

This is evidence-backed, not speculative: RELATIONSHIP INFLUENCE = DEMONSTRATED (AUTHORITY-…-02-DISPOSITION-01 §5) proved relationship awareness changes candidate sets and understanding quality.

## 5. NB-4 — When does relationship context become noise?

- **Cross-corpus relationships** (participants outside the declared corpus): forbidden outright (PCG-9) — pulling them in is discovery, and unbounded traversal is Pathfinder's stewardship, not Synthesis's.
- **High-degree hubs**: a relationship connected to many corpus members is projected once per corpus-internal edge, but a hub with dozens of external spokes contributes nothing after its internal edges are counted.
- **Relationship paperwork**: Evidence, Provenance, PerspectiveContext, Lifecycle, Classification on relationships (Forbidden in D04-D2) — the participation triple is the signal; the paperwork is governance surface.
- **Unaccepted relationships as knowledge**: carried with their AcceptanceState so they can be discounted, never silently promoted.

**Budget rule of record**: relationships enter as typed triples only, intra-corpus only, bounded by the declared corpus size — the relationship surface is O(corpus edges), never O(estate).

## 6. NB-5 — The minimum sufficient understanding context

Determination of record (composing D04-D2 §3):

1. **Every declared corpus member as an AssertionBlock** — statement, epistemic posture, revision pin, visibility, lineage/contradiction presence. Below this, formation is content-blind (Fixture B, GAP1 W1 — the proof that identity-only context cannot understand).
2. **Corpus-scoped RelationshipBlocks** — the typed triples that join the corpus.
3. **Declared conditioning** — perspective explanation, lens vocabulary/conditioning projection (existing channels; GAP1 Tier C).
4. **The instruction envelope** — Aim, strategy vocabularies, output contract, lineage pins, attribution, fail-closed instructions (PCG-13 — exists, unchanged).

Items 1–2 are the **new minimum**; items 3–4 already exist. The Minimum Useful Context is therefore a *strict superset of today's request by exactly two blocks*, and a *strict subset of "all content"* — satisfying act §16 from both sides.

**Sizing sanity check** (Inference): for the U1-class corpus (2 assertions, 1 relationship), the added surface is two short structured blocks — tens of tokens. Noise risk at this scale is negligible; the noise rules above bind as estates grow (deep chains, hubs, cross-corpus edges), which is precisely why the exclusions are default-on rather than tunable per run.

## 7. Anti-budget postures explicitly rejected

- "Project everything" — rejected: governance surfaces, chain values, and cross-corpus edges would enter the reasoning context, degrading attention and weakening the Pathfinder/Synthesis boundary (act §16).
- "Minimal metadata is sufficient" — rejected by evidence: it is the current posture, and Fixture B proves it produces understanding that cannot see its own knowledge (CF-SYN-1).
- "Configurable noise dial per run" — rejected: the boundary must be deterministic and replayable, not per-run taste. Depth-scoped *additions* (e.g., deeper evidence chains) may exist only as commission-scoped extensions, never as run-time dials.
# D04-D4 — Replay Model Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 · Deliverable of §15 (D04-D4)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01)
> Design-only. Answers act §12: Re-Derived vs Witnessed Request Replay, the transition implications, and **what becomes the replay object** once content enters formation.

## 1. The replay problem content creates (Fact + Inference)

Today, replay is **re-derived**: `Replay` re-executes every formation stage deterministically and pins digests against the formation's captured inputs; zero divergence is the only passing posture (TD-SYN-7; `internal/synthesis/replay.go:57-147`; RAT-RS14-F5 typed drift refusal). This works because the request is a pure function of declared inputs — identifiers, code-pinned vocabularies, declared text — and the only provider is deterministic (`generation-echo v1`).

Dereferenced content changes the substrate in exactly two ways:

1. **The request grows a content component** — the DereferencedEvidenceBlocks (D04-D1 §4). This component is still a pure function of (declared inputs × estate revision read), so *request identity remains deterministic*. Content digests join the identity function.
2. **The response may cease to be deterministic** — a live reasoning provider is not a pure function. Byte-identical re-derivation of the *result* is no longer guaranteeable across providers, models, or time (doctrine already concedes this: "Regenerated engrams are not guaranteed identical — Understanding Drift" — operational-model Tier 2; provider metadata informative, not authoritative — IA-05 §16.3).

The gap statement anticipated this: "replay can no longer re-derive a live-LLM result byte-identically. The request and its content pins become the replay object; the response becomes attributable evidence" (WSG-SYN-GAP1 §4).

## 2. Determination of record — the Two-Tier Replay Model

**Tier R1 — Deterministic-Surface Re-Derived Replay (retained, unchanged).** For deterministic providers (echo, and any provider declared deterministic), replay remains QFG-2 per-stage re-derivation with byte-identity; TD-SYN-7 continues to apply verbatim. The only change: the identity function extends from *declared inputs* to *declared inputs + dereferenced content digests* — so re-derivation also re-dereferences and re-pins content, and content drift trips the typed refusal (RAT-RS14-F5 posture extended to corpus content, D04-D1 §8).

**Tier R2 — Witnessed-Request Replay (new, for non-deterministic providers).** For a provider that is not deterministic:

- The **replay object is the witnessed request**: the complete `ProviderRequest` including the DereferencedEvidenceBlocks, each item stamped with RevisionPin + ContentDigest, plus the Dereference Manifest digest (the ordered set of projected content digests).
- The **provider response is witnessed evidence, not a re-derived artefact**: it is recorded, attributed (provider, model, version — IA-05 §16.1 fields), digest-pinned, and carried into the Engram Candidate's provenance as *what this formation actually received back*.
- Replay of a Tier-R2 formation re-derives everything up to and including the request (deterministic — same estate revision pins required), then **compares the witnessed request against the re-derived request**: identity of request = replay success. The stored response is re-presented as evidence; it is never re-synthesised.

**What becomes the replay object**: the request-with-content-pins (both tiers) and, for R2, the witnessed response alongside it. Formation determinism is guaranteed at the request boundary, not the response boundary — the same instrument pattern CF-PFR-2 ratified for the influence differential: the instrument (here, request identity) is realised, replayable and repeatable even where the measured outcome is provider-dependent.

## 3. Transition implications (act §12)

| Implication | Determination |
|---|---|
| TD-SYN-7 (zero replay divergences) | **Splits**: TD-7a — zero *request-identity* divergence (applies to both tiers, absolute); TD-7b — zero *result* divergence (R1 only). R2 formations are never failed for response divergence; divergence of responses is expected behaviour of non-deterministic providers and is *witnessed*, not hidden |
| Replay of record per surface | Echo/structural reference surface: R1 (byte-identity preserved — FX-A unchanged). Content-resolving provider with deterministic declaration: R1 with extended identity. Live provider: R2 |
| Estate interaction | Re-derivation re-dereferences the estate and requires revision/content pin match — a mutated estate *fails replay with a typed refusal* rather than silently re-deriving over changed knowledge. This is fail-closed drift detection (D04-D1 §8), closing the W3 class for replay too |
| Doctrine compatibility | understanding-model §13 already lists Knowledge State and Provider/Model Version as replay inputs; PSU-008 separates Replay (event reconstruction) from Reconstitution (artefact evolution) — R2 witnesses events; reconstitution doctrine is untouched. No doctrine contradiction; the model operationalises the existing replay-input list |
| Provenance | Provider provenance gains the Dereference Manifest and (R2) the response digest — lineage records what was read and what was returned |
| Candidate model | No new EngramCandidate fields beyond provenance extension — SYN-EC4's "existing model sufficient" determination stands; the witness is provenance carriage, not schema growth |
| `lrv` / SDK / runtime packages | Untouched. The structural chain does not fork (WS-D-UR-01 C5); the echo surface remains the R1 reference forever |
| Governance | Unchanged: the candidate — witnessed or re-derived — enters governance handoff identically; a witnessed response is evidence *for* admissibility evaluation, never an admissibility decision |

## 4. Fail-closed replay semantics (completing the model)

| Condition | Behaviour |
|---|---|
| Re-derived request ≠ witnessed request (any field, incl. content digests) | Typed refusal — replay drift (RAT-RS14-F5 class) |
| Estate content no longer matches RevisionPin/ContentDigest | Typed refusal — stale/drifted content; never re-derive over changed knowledge silently |
| Witnessed response missing its attribution/digest | Typed refusal — unwitnessed evidence cannot enter candidates |
| Provider deterministic but response diverges | Typed refusal — a declared-deterministic provider that diverges is a defect, caught by R1 |

## 5. What this does NOT change

The Engram Candidate remains a replayable, reconstructable, auditable, governance-reviewable object (SYN-EC4, Disposition-01 §7). Replay-before-report (SYN-X7) remains the output posture — for R2, the witnessed request/response pair is what the replay report attests. Fixture expectations are reinterpreted in D04-D5 under this model; fixtures themselves are preserved (Disposition-01 §11) and no replacement is permitted.
# D04-D5 — Fixture Reinterpretation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 · Deliverable of §15 (D04-D5)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01)
> Preservation rule honoured: the fixtures of record (Disposition-01 §11 — Canonical Before State) are **reinterpreted, never regenerated, never replaced**. Evidence citations are to the preserved session records (`/tmp/syn-evidence/`, `/tmp/authority-q/`) and the accepted deliverables (SYN-I4, SYN-EC2, SYN-EC3). Nothing was re-run in this design commission (act §2).

## 1. FX-A — Equivalent Replay (ENG-EQ-1)

**Of record (Fact):** pristine-estate re-execution with identical declared inputs reproduces the formation byte-identically (`40-replay-identity.txt`; `TestFixtureA`/runs 01→20). Equivalence holds with the permitted-difference set empty by construction (no timestamp/salt in the model).

**Under the proposed model:** equivalence **remains required and remains achievable** on the deterministic surface. The equivalence identity extends: Candidate A ≈ Candidate B now additionally requires identical DereferencedEvidenceBlocks — which, over a pristine estate, are identical by construction. The stated rule of record: *FX-A must remain equivalent — it does.* On a live provider the equivalence claim is scoped to the request identity (Tier R2, D04-D4 §2), not the response.

## 2. FX-B — Blue → Red source mutation (ENG-EQ-2; the Canonical Before State)

**Of record (Fact):** one-line estate diff, identical identifiers — runs 01 vs 10 byte-identical; no understanding divergence (`41-fixture-b-echo-posture.txt`; SYN-EC3 Fixture B row). Preserved unchanged per Disposition-01 §8/§11 as the Canonical Before State.

**Under the proposed model — the Authority's required explanation:** **divergence is expected, and its absence today is precisely the gap.** The content-resolving provider reads the Red statement (RevisionPin + ContentDigest pinned); the assertion block projected to the provider differs in `Statement` and `ContentDigest`; a competent reasoner over "Bob's favourite colour is Red" vs "…Blue" (corpus context unchanged) produces a materially different understanding; U1 ≠ U2 with the divergence attributable to `asrt-bob-001`'s pinned content mutation — which is exactly the AC-SYN-17/18/19/32 demonstration the disposition routed here (Disposition-01 §4 exception, §10).

The comparison contract of record (Disposition-01 §11) is preserved: Before (dereference absent → no divergence, evidenced) vs After (dereference present → expected divergence, to be evidenced at Implementation-04) — same scenario, same fixtures, no re-creation.

## 3. FX-C — Relationship mutation

**Of record (Fact + honest scope note):** the divergence demonstrated at record is the **declared-membership channel** — understanding diverges when the relationship enters or leaves the declared corpus/evidence set, because declared corpus membership is a formation input (SYN-I4 §5, "Fixtures C and D — divergence demonstrated where formation inputs exist"). The **relationship-content mutation** variant (same Id, `Type`/`AcceptanceState`/`Strength` changed — e.g. `Supports` → `Contradicts`) was **not exercised** at the session surface (code audit: `fa-relationship-901` created once, never mutated; no relationship-mutation fixture in `scripts-syn/`, tests, or `/tmp/syn-evidence/`). This is disclosed as an evidence absence, not silently folded into the membership result.

**Under the proposed model:** the membership channel's demonstrated influence is preserved and unchanged (declared inputs still drive formation). The content variant becomes **exercisable for the first time**: with RelationshipBlocks projected (PCG-8), a `Supports` → `Contradicts` mutation at the same Id changes the projected typed triple, and conflict-aware formation must respond differently (PC-02 posture: contradiction surfaced, never silently reconciled). Expected outcome: divergence with the mutation attributable to the pinned relationship digest. Implementation-04 shall demonstrate this against the preserved estate pair — new evidence for genuinely new behaviour, consistent with the journal-evidence-reuse doctrine (Disposition-01 §12).

## 4. FX-D — Conditioning mutation

**Of record (Fact):** lens record content mutation at constant Id produces divergent result/conditioning digests, event identity and candidate (`/tmp/authority-q/run-A/B.txt`: `f2d4058a…267066` vs `610051de…c13eb`); perspective record content mutation likewise (`run-pA/pB.txt`). Conditioning is the one channel where record *content* already demonstrably reaches formation (the lens precedent, GAP1 W4).

**Under the proposed model:** unchanged in kind, extended in company. FX-D remains a valid divergence proof; the proposed model adds the corpus-content channels alongside it so that *source knowledge* joins *conditioning* as content-sensitive formation input. The asymmetry the programme documented — content-sensitive to formation-constitutive records, content-insensitive to corpus references — is resolved in the direction the doctrine already intended (IA-05 §7–8 Selected Knowledge).

## 5. Fixtures of record after reinterpretation

| Fixture | Of record | Under the model | Requirement (act §13) |
|---|---|---|---|
| FX-A | byte-identical re-execution | equivalence preserved; identity function extends to content digests | Must remain equivalent — **satisfied** |
| FX-B | no divergence (Canonical Before State) | divergence expected and attributable | Must explain why divergence is or is not expected — **explained: expected After, absent Before, same scenario** |
| FX-C | membership-channel divergence demonstrated; content-channel not exercised | content-channel divergence expected and attributable | Must explain influence — **explained, with the evidence absence disclosed** |
| FX-D | conditioning divergence demonstrated | unchanged; joined by corpus channels | Must explain influence — **satisfied (existing)** |

## 6. Disclosed absences

- No fixture was re-run and no new evidence was generated in this design commission; all After-state expectations are design predictions to be evidenced at Implementation-04 (act §18 gates them).
- The FX-C content-variant expectation rests on the ratified RELATIONSHIP INFLUENCE = DEMONSTRATED determination and the PC-02 posture; the demonstration itself is Implementation-04 evidence.
# D04-D6 — Design Determination

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 · Deliverable of §15 (D04-D6)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01)
> Design-only commission: nothing implemented, nothing run, no estate touched, no commit (G-11/G-12).

## 1. Determination

The design review determines that the Evidence-Dereference Gap (CF-SYN-1) is closeable **without new doctrine, without forking the formation chain, and without weakening any ratified boundary** — because the doctrine already ratifies what the implementation omitted: the provider was always meant to receive Selected Knowledge (IA-05 §7–8; understanding-model §13 lists Knowledge State among replay inputs). Design-04 supplies the missing **projection contract**: what is dereferenced, what is projected, in what form, under what conditions, and with what replay guarantees.

## 2. The ratified-answer-of-record (act §18 — What/Why/Form/Replay)

| Question | Answer of record |
|---|---|
| **What enters understanding formation?** | The Minimum Useful Context (D04-D2 §3, D04-D3 §6): declared corpus as content-pinned AssertionBlocks (statement, posture, revision pin, visibility, lineage/contradiction presence); corpus-scoped RelationshipBlocks (typed triples); declared conditioning (existing channels); the instruction envelope (existing). Accepted Engrams enter only as declared inputs, content and metadata (D04-D1 §5). |
| **Why?** | Doctrine (Provider Input Package / Selected Knowledge — IA-05 §7–8), evidence (Fixture B: identity-only formation is content-blind — CF-SYN-1), and ratified determination (RELATIONSHIP INFLUENCE = DEMONSTRATED makes corpus-scoped relationship awareness evidence-backed). |
| **In what form?** | Knowledge content Raw; typed structures Summarised; identity/lineage/governance-adjacent state Metadata; governance surfaces, chain values, cross-corpus relationships and Engram Candidates Not Included (D04-D2 field tables). Every projected item stamped (RevisionPin + ContentDigest) or refused. |
| **With what replay guarantees?** | The Two-Tier Replay Model (D04-D4): R1 re-derived byte-identity on deterministic surfaces (unchanged, identity extended to content digests); R2 witnessed-request replay for non-deterministic providers — the request-with-content-pins is the replay object, the response is witnessed evidence. Fail-closed on phantom refs, stale pins, content drift, unwitnessed responses. |

## 3. Acceptance criteria assessment (act §14)

| AC | Assessment |
|---|---|
| AC-D04-1 Every artefact class reviewed | **Satisfied** — KF-1..KF-11 each carry a class-level row and field-level disposition (D04-D2 §§1–2); KF-9/10/11 handled as distributed contexts with the doctrine-status negative disclosed |
| AC-D04-2 Content projection model defined | **Satisfied** — Dereference Model (D04-D1 §3), DereferencedEvidenceBlock schemas (D04-D1 §4), projection forms and field classes (D04-D2) |
| AC-D04-3 Replay implications defined | **Satisfied** — Two-Tier Model, replay object, transition table, fail-closed semantics (D04-D4) |
| AC-D04-4 Noise-budget posture defined | **Satisfied** — NB-1..NB-5 answered; noise rules default-on, no per-run dials (D04-D3) |
| AC-D04-5 Fixture outcomes re-evaluated | **Satisfied** — FX-A..D reinterpreted with the Canonical Before State preserved and the FX-C evidence absence disclosed (D04-D5) |
| AC-D04-6 Independent reviewer can explain inclusion/exclusion | **Satisfied** — every Include/Exclude/Forbidden cell carries its Why, grounded in doctrine, ratified determination, or GAP1 evidence (D04-D2 §4) |
| AC-D04-7 No implicit dereference remains | **Satisfied by design** — three enumerated postures (DP-1/DP-2/DP-3), every class assigned exactly one; the current implicit identifier-only posture is superseded by explicit verdicts; enforcement semantics specified (D04-D1 §8) |
| AC-D04-8 Compatible with governance, provenance, replay doctrine | **Satisfied** — ownership model, SP-1..SP-6, no-widening, provider-provenance extension (Dereference Manifest), TD-SYN-7 split, `lrv`/SDK/chain non-fork all preserved (D04-D1 §9, D04-D4 §3) |

## 4. PCG adjudication (WSG-SYN-GAP1 §3 — the executor-proposed set)

PCG-1..13 are **adopted as the requirement baseline of record**, with two qualifications: PCG-5's evidence chain is one-hop-Required/deeper-Optional (as proposed); PCG-9 is adopted verbatim as a hard boundary. No PCG is rejected. The "must NOT be provided" list (GAP1 §3 end) is adopted into the boundary of record (D04-D1 §7).

## 5. Authority decision points recorded for disposition

These are flagged for Authority determination at disposition; none blocks the design:

1. **Engram-as-declared-input surface** — whether IMPLEMENTATION-04 may commission CLI surface for declaring accepted Engrams as formation inputs, or whether that waits for a later act (design is ready either way; the current `understand`/`synthesis run` flag set is unchanged by this design).
2. **Dereference depth** — one-hop evidence by default confirmed; deeper chains remain Option-only until a future act scopes them (recommended to remain unscoped now).
3. **TD-SYN-7 split ratification** — the TD-7a/7b formulation in D04-D4 §3 requires Authority ratification as a threshold amendment of record.
4. **Provider determinism declaration** — providers must declare deterministic or non-deterministic posture to select R1/R2; the declaration mechanism is Implementation-04's to realise.

## 6. Implementation preconditions for IMPLEMENTATION-04 (act §18 gate)

If this design is ratified, Implementation-04's commission should require, at minimum:

- The content-resolving provider with DP-1 dereference, the DereferencedEvidenceBlock carriages, and the fail-closed validation table (D04-D1 §8) — phantom/stale-pin/drift/visibility/supersession typed refusals.
- The Two-Tier replay model with the request-with-content-pins as replay object and witnessed-response evidence carriage (D04-D4).
- Acceptance evidence on the preserved fixtures: FX-B After-state divergence (U1 ≠ U2 with attributable source mutation), FX-C content-channel divergence, FX-A equivalence preservation — no fixture regeneration (Disposition-01 §11).
- The echo surface retained verbatim as the R1 structural reference; no fork of `internal/synthesis`, `understand`, `lrv`, or the SDK.
- Makefile/scripts evidence-battery extension following the `scripts-syn` pattern.

## 7. Posture

**EXECUTED — COMPLETE RECOMMENDED.** All six deliverables filed (D04-D1..D6); the aggregate `WSG-D04-ALL_DELIVERABLES.md` is the byte-faithful concatenation. No implementation was performed (act §2); IMPLEMENTATION-04 is not commissioned until this design is complete, accepted and ratified.
