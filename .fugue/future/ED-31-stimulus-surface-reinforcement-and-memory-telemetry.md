# ED-31 — Stimulus Surface, Reinforcement And Memory Telemetry

## Registered Future Concern (Exploration Document)

---

# Document Metadata

| Field | Value |
|---------|---------|
| Concern ID | ED-31 |
| Concern Name | Stimulus Surface, Reinforcement And Memory Telemetry |
| Status | FUTURE CONCERN — Unresolved, Not Scheduled |
| Programme Classification | ECOS-F Part Two |
| Origin | Authority Directive — Register ED-31 (ECOS-F Architecture Authority, 2026-11-16), issued following PSU-008 Understanding Lifecycle, Maturity, Divergence And Cognitive Dissonance evidence analysis |
| Registered By | ECOS-F Architecture Authority — directed registration, 2026-11-16 |
| Content Provenance | Exploration document authored under Authority direction. Sections 1–5 record the Authority-directed observation structure; the evidence review and ownership analysis are executor corpus analysis produced under the directive's research requirement, consuming only existing artefacts |
| Source Analyses | PSU-007 Follow-On Analysis (Understanding Lifecycle, Traversal Behaviour And Migration Semantics); PSU-008 Evidence Analysis (Understanding Lifecycle, Maturity, Divergence And Cognitive Dissonance) — recorded in session, PSU-008 analysis supplied to the Authority 2026-11-16 |
| Placement Note | Held alongside the ED register (`future-concern-register.md`) as a programme-level concern document, following the ED-29/ED-30 placement precedent. It is not an ED evidence-disposition record in the source-finding lineage sense and does not fully adopt that register's record contract |
| Cross-References | F9-FC5 (Discovery Telemetry), F5-FC1 (Biological Memory Analogues / Memory Reinforcement), F5-OQ5 (Engram Materialisation Policies), F6-FC7 (Understanding Materialisation, Caching And Replay), F12-FC1 (Autonomous Lifecycle Management), F8-FC6 (Collection Analytics), DA-FC1 (Discovery Analytics). See §9 for the full cross-reference register |
| Record Date | 2026-11-16 |

# Recording Note

No programme or tranche is opened by this record. This is a recorded
exploration concern only: not a programme, not a tranche, not scheduled
work, not an ADR, not an architecture decision, not a governance act,
not a technology selection and not a platform commitment. Per the
Authority directive, ED-31 records and investigates an observed
architectural gap; it does not answer the question it records.

---

# 1. Problem Statement

The ECOS-F corpus treats:

```text
Knowledge

Registry

Governance
```

as persisted substrate concerns, each with ratified
or documented ownership:

```text
Lattice owns Knowledge.

RegistryHub owns Registry surfaces.

Governance owns acceptance and authority.
```

However, PSU-008 identified a recurring pattern of platform
characteristics that appear to evolve through interaction rather
than through direct mutation of underlying Knowledge artefacts:

```text
Confidence

Trust

Priority

Decay

Corroboration

Challenge

Review

Maturity
```

These characteristics appear to be influenced by interaction signals
such as:

```text
View

Retrieval

Traversal

Reference

Challenge

Corroboration

Reuse

Recommendation

Review
```

The ECOS-F corpus currently contains no obvious conceptual home for
these signals as a coherent concern. Signals exist in the corpus only
as scattered, grade-local inputs — placement evidence, lifecycle decay
indicators, relationship evidence, ranking surfaces — with no unified
concept, no emission model, no persistence posture and no defined
boundary against Knowledge, Registry and Governance substrate.

---

# 2. Observation

It is observed that what have provisionally been called stimuli may
represent:

```text
Behavioural Signals

Usage Signals

Challenge Signals

Reinforcement Signals

Memory Telemetry
```

rather than Knowledge artefacts.

Existing corpus evidence supports this observation at several grades:

- The Distributed Fabric model states that *"Evidence provides
  operational telemetry for policy evaluation"* and defines a Usage
  Policy category consuming observed usage (F:10).
- The Operational model's decay indicators include `Last Used`,
  `Last Referenced` and `Last Traversed` — interaction recollection
  already named as a lifecycle input (F:12.2).
- Synaptic relationship confidence evolves through evidence
  accumulation (F:3 §6), and Engram-level relationships model
  agreement, contradiction, reinforcement and cognitive dissonance
  (F:1.9, F:1.10).
- Engrams may optionally operate as materialised understanding caches,
  with `Popularity` named as a materialisation consideration (F:4.9,
  F5-OQ5).

None of these positions defines what a stimulus is, whether stimuli
are persisted, who emits or consumes them, or whether they constitute
one concept or several. That definitional gap is the subject of this
concern.

---

# 3. Stimulus Surface

ECOS-F may require a:

```text
Stimulus Surface
```

through which interaction signals may be emitted.

Candidate signal examples observed during PSU-008 and this corpus
analysis:

```text
Viewed

Retrieved

Referenced

Traversed

Supported

Corroborated

Challenged

Reviewed

Recommended

Ignored
```

This list is observational, not doctrinal. It records the signal
vocabulary already implicit in scattered corpus positions; it defines
no surface, no contract and no semantics.

---

# 4. Important Constraint

```text
A Stimulus Surface does not imply:

    Stimulus Store

    Stimulus Persistence Category

    Stimulus Subsystem

    Stimulus Architecture
```

These remain unresolved.

In particular, this concern does not assert that stimuli are
persisted, that they decay, that they form a new record class, or
that any new subsystem is required. Ratified boundary discipline
already constrains any future answer:

- Every observation resolves to a ratified record surface, and an
  observation with no ratified source surface is not recorded
  (ADR-0131 source-anchoring; ADR-0138 health-indicator discipline).
- Ranking consumes the nine ratified read-only input surfaces and no
  tenth surface exists (ADR-0128).
- Derived material is never knowledge, authority, ranking surface or
  lifecycle state (ADR-0120 Determination 7; ADR-0139).

Any future stimulus model must compose with these boundaries or be
rejected by them.

---

# 5. Potential Areas Of Influence

Stimuli may influence — without any implementation direction implied:

```text
Confidence

Trust

Priority

Decay

Maturity

Review

Materialisation

Rehydration
```

Existing corpus evidence for each influence, at current evidence
grade:

| Influence | Existing evidence | Grade |
|---|---|---|
| Confidence | Confidence Adjustment Candidates as an Understanding output (F:6 §10); relationship confidence evolving through evidence accumulation (F:3 §6); `corroborates` relationship vocabulary (F:1.9, F:1.10) | Relationship/Understanding grade — partial |
| Trust | Trust metadata in the Engram Data Model (F:4.13); Governance determines what may be trusted (F:7 §7); capability trust evaluation is GOV-owned (GC-01) | Governance grade — adjacent |
| Priority | Decay influences Priority, Retrieval Speed, Materialisation State, Caching Behaviour and Discovery Ranking (F:5.10) | Lifecycle grade — partial |
| Decay | `Last Used`, `Last Referenced`, `Last Traversed` are named decay indicators (F:12.2); `Frequently Used` is a candidate decay state (F:5.10) | Lifecycle grade — direct |
| Maturity | No maturity concept exists in the corpus (PSU-008 Area A); F5-FC1 owns Memory Consolidation and Memory Reinforcement exploration | Unowned — open |
| Review | Review triggered by decay indicators including Review Age (F:12.2); AI-assisted archival recommendation where explicitly authorised (F:12.13) | Lifecycle grade — partial |
| Materialisation | `Popularity` is a named consideration in Engram materialisation policy (F5-OQ5); Engrams as materialised understanding caches (F:4.9) | Understanding grade — partial |
| Rehydration | Rehydrate is a lifecycle step (F:12.2); dormant Engrams remain reconstructable (F:5.10); Self-Rehydration is owned by F12-FC1 | Lifecycle grade — partial |

---

# 6. Corpus Evidence Review

Full-corpus analysis of existing concepts overlapping with Stimulus,
Usage Signals, Telemetry, Reinforcement, Corroboration, Challenge,
Observation and Feedback Loops.

## 6.1 Artefact Classification

| # | Source | Ownership | Current Status | Relevant Findings / Content | Relevant ADRs | Relevant OQs / FCs | Overlap |
|---|---|---|---|---|---|---|---|
| 1 | `distributed-fabric-model.md` — Usage Policy, Evidence Sources, Evidence-Informed Decisions (F:10) | Placement (ratified via ADR-0144 input doctrine) | Established shared understanding | *"Evidence provides operational telemetry for policy evaluation"*; Usage Policy candidate inputs: Traversals, Engram Usage, Collection Usage, Relationship Traversal Rates; Cache Promotion: observed usage may influence future topology decisions; F:10.17 — hydration driven by observed usage patterns | ADR-0144 (placement inputs, D-2) | F10-FC2/FC3/FC4 preserved | **Direct Overlap** — usage signals already exist as placement policy evidence |
| 2 | `operational-model.md` §3 — Knowledge Lifecycle, Decay Indicators (F:12) | Operational / Lifecycle | Established shared understanding | Decay indicators include Last Used, Last Referenced, Last Traversed, Confidence Decline, Relationship Decline, Supersession, Contradiction Pressure, Review Age; review by Human/AI/Governance per policy | ADR-0136 (lifecycle, tiering), ADR-0138 (health from ratified surfaces) | F12-FC1, F12-FC4 | **Direct Overlap** — interaction signals as lifecycle review inputs |
| 3 | `discovery-model.md` — Future Concerns Register (F:9) | Discovery | Registered future concern | **F9-FC5 — Discovery Telemetry**: Activation Analysis, Traversal Analytics, Knowledge Heatmaps | ADR-0126 (discovery model), ADR-0129 (distributed discovery) | F9-FC5; F9-FC3 (federated discovery) | **Direct Overlap** — telemetry named as an owned future concern at discovery grade |
| 4 | `synaptic-model.md` — Relationship Confidence and Evidence (F:3) | Synaptic | Established shared understanding | Confidence evolving 0.4 → 0.7 → 0.95 through evidence accumulation; Relationship Contradiction owned by Synaptic; F:3.7 uncertainty ≠ contradiction | ADR-0118, ADR-0119, ADR-0120, ADR-0139 (relationship family) | — | **Partial Overlap** — corroboration/challenge as relationship evidence, not as a signal concept |
| 5 | `knowledge-ontology.md` — F:1.9 Engrams, Divergence And Cognitive Dissonance; F:1.10 | Conceptual baseline | Established shared understanding | Engrams may Support/Reinforce/Compete/Diverge/Contradict; Engram-level relationships model agreement, contradiction, reinforcement and cognitive dissonance | ADR-0122 (Engram Model) | — | **Partial Overlap** — reinforcement/challenge exist as relationship postures |
| 6 | `engram-model.md` — F:5.9 Challenge And Review; F:5.10 Decay And Dormancy | Understanding / Lifecycle | Candidate findings | Challenge outcomes Challenged/Superseded/Removed; decay states Frequently Used → Archived; decay influences Discovery Ranking | ADR-0122, ADR-0136, ADR-0137 | F5-FC1 (Memory Reinforcement), F5-OQ5 | **Partial Overlap** |
| 7 | `perspective-model.md` — F:4.9 Engram Materialisation And Cache Semantics; F:4.13 Engram Data Model | Understanding | Candidate findings | Engrams as materialised understanding caches; Popularity as materialisation consideration; Engram Data Model carries Provenance, Attribution, Trust metadata | ADR-0121, ADR-0122 | F5-OQ5, F6-FC7 | **Partial Overlap** — usage-adjacent signals influencing materialisation |
| 8 | `understanding-model.md` — §10 Outputs; §13 Replay (F:6) | Understanding | Established shared understanding | Confidence Adjustment Candidates as an Understanding output; replay outcomes Same/New/Replacement/Branched/Updated Engram | ADR-0122 | F6-FC4, F6-FC7, F6-OQ4 | **Adjacent Concept** — confidence adjustment is an Understanding output, not a stimulus concept |
| 9 | `collection-model.md` — Future Concerns Register (F:8) | Collection | Registered future concerns | F8-FC6: Growth Analytics, Usage Analytics, Understanding Analytics; F8-FC2 (Usage, Perspective) | ADR-0125 | F8-FC2, F8-FC6 | **Partial Overlap** — collection-grade usage analytics |
| 10 | ADR-0131 — Discovery Analytics Model | Analytics | Ratified | Source-anchoring rule: every observation resolves to a ratified record surface; an observation with no ratified source surface is not recorded; aggregates are not observation source surfaces | ADR-0131 itself | DA-FC1 (stands) | **Direct Overlap** (as boundary) — the ratified discipline any stimulus-recording model must satisfy |
| 11 | ADR-0138 — Operational Governance And Knowledge Health | Operational governance | Ratified | Health indicators derive exclusively from ratified record surfaces; an indicator with no ratified source surface is not computed | ADR-0138 itself | — | **Direct Overlap** (as boundary) |
| 12 | ADR-0128 — Discovery Ranking Strategy Model | Ranking | Ratified | Nine read-only ranking input surfaces; no-tenth-surface rule; aggregate presence/staleness never a ranking input | ADR-0128 itself | — | **Direct Overlap** (as boundary) — stimulus signals must not silently become a tenth ranking surface |
| 13 | ADR-0144 — Placement Policy Framework | Placement | Ratified | Placement inputs (D-2); usage as a placement policy construct; traversal budgets as placement-policy constructs (F9-FC10 resolved); degrade-or-suspend | ADR-0144 itself | F9-FC10 resolved | **Direct Overlap** — the ratified consumer of usage-grade signals |
| 14 | `engram-model.md` F5-FC1 — Biological Memory Analogues | Understanding | Registered future concern | Memory Consolidation, Silent Memories, Recall Pathways, Memory Reconstruction, **Memory Reinforcement**, Memory Decay | — | F5-FC1 | **Direct Overlap** — reinforcement named as an owned exploration area |
| 15 | Governance model §7 — Admissibility And Acceptance (F:7) | Governance | Established shared understanding | What may be promoted, trusted, made visible is Governance-determined | ADR-0115, ADR-0141 | — | **Adjacent Concept** — governance consumes evaluations, not signals |

## 6.2 Required Analysis Questions — Evidence-Based Assessment

| Question | Assessment | Basis |
|---|---|---|
| What constitutes a Stimulus? | **Unanswered** — no definition exists anywhere in the corpus | The term appears nowhere as a concept; nearest neighbours are F:10 "evidence" and F9-FC5 telemetry |
| Who emits Stimuli? | **Unanswered** — implied emitters only (consumption surfaces: query, retrieval, traversal) | F:10 Usage Policy candidate inputs imply consumption events; no emission model |
| Who consumes Stimuli? | **Partially answered, per grade, with no unified consumer** — placement policy (F:10, ADR-0144), lifecycle review (F:12.2), ranking (ADR-0128), observation/health (ADR-0131/0138), relationship evidence (F:3) | Six separate grade-local consumers exist |
| Are Stimuli persisted? | **Unanswered** — constrained but not resolved | ADR-0131/0138: observations resolve to ratified record surfaces; F:12.2 "Last Used" implies recollection; no persistence posture exists |
| Do Stimuli decay? | **Unanswered** | No stimulus concept; F:12.2 Review Age hints at indicator ageing |
| Can Stimuli influence Confidence? | **Partially answered** — yes at relationship grade (F:3 §6, F:1.9/F:1.10); Understanding-grade Confidence Adjustment Candidates exist (F:6 §10) | Mechanism grade-local |
| Can Stimuli influence Trust? | **Partially answered** — Trust is Governance-determined (F:7 §7, GC-01); trust metadata exists (F:4.13); no signal-driven trust model | Trust must remain evaluative, not stimulus-driven, unless authority acts otherwise |
| Can Stimuli influence Maturity? | **Unanswered** — no maturity concept exists (PSU-008 Area A) | F5-FC1 owns reinforcement exploration |
| Can Stimuli influence Decay? | **Answered at lifecycle grade** — Last Used / Last Referenced / Last Traversed are decay indicators (F:12.2); Frequently Used is a decay state (F:5.10) | Direct |
| Can Stimuli influence Materialisation? | **Partially answered** — Popularity is a named F5-OQ5 consideration; Engrams are materialised understanding caches (F:4.9) | Policy selection open (F5-OQ5, F6-FC7) |
| Do Stimuli participate in Governance? | **Partially answered** — review may be Human/AI/Governance per policy (F:12.2); AI-assisted archival where explicitly authorised (F:12.13); governance-bound transitions (ADR-0136 D-11) | Signals may inform review; they do not confer authority |
| Do Stimuli operate across a mesh? | **Partially answered** — usage evidence is mesh-scale in F:10; cross-node traversal budgeting ratified (ADR-0144 D-8); federated discovery preserved (F9-FC3) | Mesh-scale stimulus semantics undefined |

---

# 7. Existing Ownership Analysis

Signals already have grade-local homes. No unified home exists.

| Grade | Existing home | Status |
|---|---|---|
| Placement | ADR-0144 placement inputs; F:10 usage policy and operational telemetry | Ratified |
| Lifecycle | F:12.2 decay indicators and review process; ADR-0136 | Established SU + ratified lifecycle corpus |
| Discovery / Analytics | F9-FC5 Discovery Telemetry; ADR-0131 source-anchoring; ADR-0138 health discipline | FC registered + ratified boundaries |
| Ranking | ADR-0128 nine-surface rule | Ratified boundary |
| Relationship | F:3 evidence-accumulated confidence; F:1.9/F:1.10 reinforcement and contradiction postures | Established SU + ratified relationship family |
| Understanding | F:6 Confidence Adjustment Candidates; F:4.9/F:4.13 cache and metadata model; F5-OQ5 popularity consideration | Established SU + candidate findings + open OQs |
| Governance | F:7 §7 acceptance and trust; ADR-0115; GC-01 (capability trust evaluation) | Established SU + registered GOV concern |

**The observed gap:** no artefact owns stimulus as a concept — its
definition, emission surface, persistence posture, decay behaviour,
cross-grade composition or mesh scope. Existing homes each consume a
subset of signals locally. Whether that scattered posture is correct
(a stimulus is nothing more than grade-local inputs) or incomplete
(a unified Stimulus Surface is required) is precisely the question
ED-31 records.

**Anti-pattern boundary recorded in advance:** a future Stimulus
Surface must not become a Registry authority, a Knowledge artefact
class, a Governance authority, a ranking surface (ADR-0128), or an
observation construct outside source-anchoring (ADR-0131/0138), and
must not reassign lifecycle, placement or governance ownership.

---

# 8. Recommended Follow-On Investigation Areas

Advisory only; no scheduling and no ownership assignment is performed
by this record.

1. **Stimulus definition and concept count** — determine whether
   stimulus is one concept or several (telemetry event, lifecycle
   input, relationship evidence, understanding input), and what
   constitutes a stimulus at each grade.
2. **Consolidation with F9-FC5** — Discovery Telemetry is the
   registered future concern nearest to signal persistence and
   analytics; stimulus work should compose with it rather than
   duplicate it.
3. **Consolidation with F:12.2** — decay indicators already name the
   three core usage signals (Last Used / Last Referenced / Last
   Traversed); determine whether stimulus doctrine generalises these
   or leaves them lifecycle-local.
4. **Relationship to F5-OQ5 / F6-FC7** — materialisation and caching
   policy is the highest-value consumer of usage signals; determine
   whether stimulus doctrine is a prerequisite of, or subordinate to,
   those open questions.
5. **Boundary against ADR-0128** — verify any stimulus-to-ranking
   pathway composes with the no-tenth-surface rule rather than
   eroding it.
6. **Boundary against ADR-0131 / ADR-0138** — verify stimulus
   persistence composes with source-anchoring; an unanchored
   stimulus record class would require new contract-grade authority.
7. **Mesh scope** — determine whether stimulus semantics are
   node-local, mesh-wide or federated, composing with F9-FC3 and the
   distributed-fabric membership corpus.
8. **Maturity prerequisite** — PSU-008 recorded that no maturity
   concept exists; if maturity is later introduced, stimulus doctrine
   is a likely input. Sequence accordingly.

---

# 9. Cross-Reference Register

```text
F9-FC5   Discovery Telemetry — discovery-model.md

F5-FC1   Biological Memory Analogues — engram-model.md

F5-FC2   Distributed Engram Synchronisation — engram-model.md

F5-OQ5   Engram Materialisation Policies — engram-model.md

F6-FC7   Understanding Materialisation, Caching
         And Replay — understanding-model.md

F12-FC1  Autonomous Lifecycle Management — operational-model.md

F8-FC2   Collection future concern (Usage, Perspective) — collection-model.md

F8-FC6   Collection Analytics — collection-model.md

DA-FC1   Discovery Analytics — ADR-0131 corpus

GC-01    Capability Trust Evaluation — GOV concern records

F10-FC2, F10-FC3, F10-FC4 — preserved, unchanged ownership
```

This concern supplements those concerns and does not replace or
supersede them. No concern ownership changes by virtue of this
registration.

---

# 10. Final Review Question — Recorded, Not Answered

The Authority directive records the question ED-31 exists to
investigate:

```text
Does Stimulus appear to be:

    Telemetry

    Lifecycle Input

    Understanding Input

    Governance Input

    A New Concept

or

some combination thereof?
```

The evidence review (§6.2) shows corpus support for every candidate
classification at some grade, which is itself the strongest indication
that the answer is a combination — but ED-31 records this question
rather than answering it. Resolution requires future investigation
under the normal programme process.

---

# Constraint

This concern shall not be interpreted as:

```text
Architecture

ADR

Authority

Implementation Selection

Technology Selection

Store Category

Persistence Model
```

until formally scheduled and investigated
through normal programme processes.
