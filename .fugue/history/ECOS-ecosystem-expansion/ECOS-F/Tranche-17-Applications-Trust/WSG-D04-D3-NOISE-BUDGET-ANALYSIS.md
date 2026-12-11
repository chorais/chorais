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
