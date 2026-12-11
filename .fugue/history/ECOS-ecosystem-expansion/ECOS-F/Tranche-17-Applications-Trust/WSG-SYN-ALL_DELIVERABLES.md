# WSG-SYN1 — Synthesis Definition Report

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01)
Classification: Stewardship Service Design Review — Synthesis Definition

## 1. Purpose

This report delivers the Synthesis Definition required by §13 of the commission. It defines what Synthesis is, what Synthesis is not, what Synthesis owns and does not own, and answers the core question:

> What produces understanding, and why does that responsibility belong to Synthesis rather than elsewhere?

Every substantive claim is cited to the accepted source corpus (§3 of the commission). No runtime, command or API work is proposed. This is design-only.

## 2. Executive Definition

**Synthesis is the Understanding Stewardship service of the Knowledge Fabric.**

Accepted doctrine of record (ADR-0115, Determination 4 — Stewardship Decomposition, Synthesis row, verbatim):

> "Synthesis | Understanding Stewardship | Understanding, Perspective Evaluation, Lens Evaluation, Reasoning, Engram Generation, Engram Refresh, Understanding Provenance | Synthesis transforms knowledge into understanding. Synthesis does not create authoritative facts."

The same row appears in the service nomenclature corpus (service-nomenclature-and-stewardship-model, §6 Synthesis), which ADR-0115 Determination 4 ratifies by citation.

**One-sentence definition of record:** Synthesis is the stewardship boundary that transforms knowledge into understanding — consuming knowledge (Lattice), meaning between knowledge (Synaptic), candidate substrate (Pathfinder) and governable definitions (RegistryHub) — under declared Perspective, Lens, Reasoning Goal and Understanding Strategy conditioning — producing Understanding Events, Understanding Results, Understanding Candidates and Understanding Signals (ACA-09 D-2 output model), and proposing — never deciding — what may become accepted knowledge.

## 3. What Synthesis Is

The following are grounded in accepted doctrine:

**S-1. Synthesis is a stewardship service, not an implementation prescription.** Service names establish responsibility boundaries but do not prescribe deployment, implementation or scaling models (service-nomenclature-and-stewardship-model, Finding N:3; ratified by ADR-0115 Determination 6). Synthesis may be realised inside the operational runtime (as it is today), as an isolated service, or as a fabric node capability (distributed-fabric-model §5; ADR-0142 Determination 2), without the boundary changing.

**S-2. Synthesis is the owner of the understanding process.** ADR-0124, Determination 1 (Governance Identity), four-zone split, verbatim: "Lattice owns Knowledge / Synaptic owns Meaning / Understanding owns Understanding / RegistryHub owns Definitions / Governance owns Trust." WSF-D1 §3 records that NOM-responsibility-ownership and DFM-capability-advertisement are "two views of one decomposition, and does not treat the difference as contradiction."

**S-3. Synthesis executes a governable reasoning process.** Understanding is "a governable reasoning process" that "consumes Knowledge, Meaning and Context and applies one or more Perspectives, Lenses and Reasoning Goals to derive Understanding" (understanding-model §3 F:6.1; ADR-0123 Context). Perspectives and Lenses are governed Registry Artefacts stewarded by RegistryHub, not Knowledge Fabric artefacts (ADR-0115 Determination 3; ADR-0121).

**S-4. Synthesis consumes discovery; it does not perform discovery.** ADR-0123, Determination 10 (Successor Consumption Map), CAND-0130 Discovery, verbatim: "understanding consumes discovery outputs rather than performing discovery." The Pathfinder→Synthesis boundary is the Understanding Input contract (ADR-0123 Determination 10 evidence basis). Operational corroboration of record: the Pathfinder Realisation differential instrument feeds its discovery-enabled arm's candidates into the understanding chain (`cmd/lattice/pathfinder.go`, `internal/pathfinder/arms.go`; WSG-PFR3).

**S-5. Synthesis consumes relationship substrate; it does not steward it.** Synaptic is "A Relationship Stewardship Engine / and / an Understanding Correlation Engine" (synaptic-model §3). Understanding-derived relationships may originate from understanding events, but Synaptic stewards them (synaptic-model §4, Understanding-Derived Relationships). Relationship-aware discovery demonstrably shapes understanding (Pathfinder Realisation: Relationship Influence = DEMONSTRATED, AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01 §5) — which makes the Synaptic→Synthesis seam load-bearing, but keeps ownership with Synaptic.

**S-6. Synthesis proposes; it never decides.** ADR-0124, Determination 3, verbatim: "Understanding, Lattice and Synaptic may propose. / Governance decides." The understanding proposal discipline: "Understanding may propose. / Owning systems decide." (understanding-model §16, Candidate Promotion). The runtime pins this structurally — the governance handoff constant "Understanding Proposes — Governance Decides" (RS-14/RS-15, `internal/generation/engram.go`, `internal/generation/handoff.go`) and "Runtime ≠ Governance" (GI-5).

**S-7. Synthesis produces the ACA-09 output model, not Engrams directly.** The controlling output doctrine is ACA-09 D-2 on ADR-0123 (Supersedence Annotation: Event-To-Engram Output Model), verbatim: "An Understanding Event does not guarantee production of an Engram. An Understanding Event produces: Understanding Results / Understanding Candidates / Understanding Signals" with flow "Understanding Event ↓ Results / Candidates / Signals ↓ Engram Construction ↓ Zero To Many Engrams." Engram Construction is a separate, subsequent stage consuming Understanding Results (ACA-07 C-R7, knowledge-foundations Addendum C: "Understanding produces Understanding Results, Understanding Candidates and Understanding Signals. Engram construction is a separate, subsequent stage. An Understanding Result is not an Engram.")

**S-8. Synthesis is the most deeply realised stewardship responsibility in the operational runtime.** WSF-D1 §7 (Implementation Status) records "Lattice (Knowledge Stewardship, Synaptic, Pathfinder, Synthesis capabilities) — REALISED (clean-room, single runtime)" while Iceberg, RegistryHub and Governance remained accepted conceptual boundaries at WS-F time. The full formation chain is realised and wired as RS-2..RS-15 (Tranche-15 DG-10 stages) in `cmd/lattice/understand.go::runUnderstandingCore`, mirrored byte-identically in the SDK surface (`sdk/understand.go`) and the Pathfinder differential arm.

## 4. What Synthesis Is Not

**N-1. Synthesis does not create authoritative facts.** The doctrinal negative of record (NOM §6; ADR-0115 Determination 4). WSF-D1 §4.4 makes this the architectural guarantee: "This separation is the architectural guarantee that understanding never masquerades as knowledge."

**N-2. Synthesis does not hold decision authority.** WSF-D2 §2 (Stewardship Matrix, Synthesis row): Does NOT own "Authoritative facts; knowledge content; decision authority." Governance is the guarantor of the "Understanding ≠ authority" boundary (WSF-D1 §6 Governance Ownership Matrix: "Understanding ≠ authority boundary | Governance Framework (guarantor) | Synthesis").

**N-3. Synthesis is not Knowledge.** Understanding "is not knowledge and not an artefact" — it is a process (ADR-0115 Determination 2; knowledge-ontology §6). Its outputs derive from assertions but do not replace them (knowledge-foundations F:2.13; ADR-0122: an Engram is "never an independent source of truth").

**N-4. Synthesis is not Discovery.** Discovery Stewardship belongs to Pathfinder (NOM §5; ADR-0123 Determination 10). Synthesis consumes discovery outputs (S-4). The operational distinction is of record: RegistryHub = Meaning Stewardship, Pathfinder = Discovery Stewardship (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01 §8); Synthesis completes the chain as Understanding Stewardship.

**N-5. Synthesis is not Registry.** Perspectives, Lenses, Goals, Strategies, Capabilities, Registrations and Definitions are RegistryHub-owned (NOM §8; ADR-0115 Determination 3). Synthesis consumes these definitions; it does not define or evolve them.

**N-6. Synthesis is not Preservation.** Iceberg preserves knowledge through time and does not own knowledge semantics (NOM §7). Engram snapshots and preservation are Iceberg/Lattice interactions (WSF-D3 §3); Synthesis generates and refreshes understanding, it does not retain it through time.

**N-7. Synthesis is not Governance.** "Understanding Events / execution is not governance (ADR-0123). / Events are executed under governance authorisation — they are not accepted as artefacts" (ADR-0124 Determination 3). Governance evaluates understanding; it does not produce it (commission §5).

**N-8. Synthesis is not the word "synthesis" as it appears in the runtime.** The runtime term "interpretive synthesis" (RS-6, `internal/lens/synthesis.go`) names the closing condition of an executed lens chain — a stage inside the formation chain, not the service. The declared stewardship lens `lens-synthesis` (LRV vocabulary table, `cmd/lrv/main.go:1653`; LENS-VALIDATION-02 corpus) is Registry-style declared vocabulary. Neither is the Synthesis service. This collision is recorded to prevent boundary confusion (TD-WSG-SYN-4).

## 5. What Synthesis Owns / Does Not Own

Owned (NOM §6; ADR-0115 Determination 4 — the canonical list):

| # | Owned Capability | Doctrinal Grounding |
|---|---|---|
| O-1 | Understanding (formation, execution, explanation) | NOM §6; ADR-0115 Det 4; ADR-0123 |
| O-2 | Perspective Evaluation | NOM §6; ADR-0115 Det 4; DG-10 RS-3/RS-4 |
| O-3 | Lens Evaluation | NOM §6; ADR-0115 Det 4; DG-10 RS-5/RS-6; RL-1/RL-2 |
| O-4 | Reasoning (goals, strategies, provider execution) | NOM §6; DG-10 RS-7..RS-10 |
| O-5 | Engram Generation | NOM §6; ADR-0115 Det 4 — see Gap G-1 (§7) for the post-ACA-09 reading |
| O-6 | Engram Refresh | NOM §6; ADR-0115 Det 4; WSF-D1 §5 |
| O-7 | Understanding Provenance | NOM §6; ADR-0115 Det 4; ADR-0123 provenance retention; PR-1..PR-6 |

Not owned (with owner of record):

| # | Not Owned | Owner of Record | Source |
|---|---|---|---|
| X-1 | Authoritative facts / knowledge content | Lattice | WSF-D2 §2; NOM §3 |
| X-2 | Decision authority | Governance Framework | WSF-D2 §2; ADR-0124 Det 3 |
| X-3 | Meaning between knowledge (relationships) | Synaptic | NOM §4; synaptic-model §3 |
| X-4 | Discovery, traversal, candidate identification | Pathfinder | NOM §5; ADR-0123 Det 10 |
| X-5 | Perspective/Lens/Goal/Strategy definitions | RegistryHub | NOM §8; ADR-0115 Det 3 |
| X-6 | Snapshots, archives, retention, rehydration | Iceberg | NOM §7 |
| X-7 | Trust, RBAC, classification, governance decisions | Governance Framework | NOM §9; ADR-0124 Det 1 |

## 6. Synthesis Responsibility Matrix (Commission §7)

Required columns: Capability | Owner | Non-Owner | Explanation.

| Capability | Owner | Non-Owner | Explanation |
|---|---|---|---|
| Understanding formation (RS-2..RS-15 execution) | Synthesis | Lattice, Governance | Understanding is a governable reasoning process owned by the Synthesis boundary (ADR-0124 Det 1: "Understanding owns Understanding"); Lattice persists, Governance authorises. |
| Perspective evaluation / conditioning | Synthesis | RegistryHub | Synthesis executes declared Perspectives; RegistryHub stewards their definitions (ADR-0115 Det 3). PC-02 conditioning is declared-only. |
| Lens evaluation, composition, ordering, conditioning | Synthesis | RegistryHub | Synthesis executes declared lens chains (six closed flow types, declared never inferred); lens definitions remain Registry Artefacts. |
| Reasoning goal & strategy resolution | Synthesis | RegistryHub | Goals and strategies are resolved from declarations; the vocabulary of record is registry-driven. |
| Provider execution (understanding generation) | Synthesis | Governance | Provider identity is provenance, never authority (DG-08); deterministic/echo providers only under the Real-LLM hold. |
| Understanding Event production | Synthesis | Governance | FA-UNDERSTANDING-EVENT realisation; events are execution artefacts, "not accepted as artefacts" (ADR-0124 Det 3). |
| Understanding Results / Candidates / Signals production | Synthesis | Governance | ACA-09 D-2 output model — the controlling doctrine. |
| Derived Assertion Proposal / Candidate construction | Synthesis | Lattice, Governance | RS-11/RS-13: "Proposal ≠ Candidate ≠ Assertion, no promotion path"; promotion is owned by Lattice admission + Governance. |
| Engram Candidate construction | Synthesis | Lattice | RS-14 aggregates the candidate estate with Perspective/Lens/Signal/Confidence lineage; persistence is Lattice. |
| Governance handoff (packaging only) | Synthesis | Governance | RS-15 packages verbatim; "only governance may decide" (GI-5). |
| Engram persistence | Lattice | Synthesis | Tier-2 materialised understanding is persisted by Lattice (+ Iceberg for snapshots) — WSF-D1 §5, operational-model Tier 2. |
| Engram lifecycle, maturity, dissonance, rehydration state | Lattice/IA-08 regime (Engram Lifecycle & Maturity) | Synthesis (except Refresh) | ACA-07 C-R4 assigns lifecycle/maturity to IA-08; Synthesis owns Engram Refresh only (NOM §6). See Gap G-1. |
| Understanding-derived relationship origination | Synaptic | Synthesis | Understanding events may originate relationships; Synaptic stewards them (synaptic-model §4). |
| Understanding replay | Synthesis (production) + Journal/Evidence (certification) | — | RP-1..RP-6 deterministic replay; RS-2..RS-15 map to journal stages J-1..J-15; "trust is placed in evidence, not in execution." |
| Understanding locality / mesh placement | Distributed Fabric (deferred) | Synthesis | F10-OQ6 and F10-FC9 are deferred concerns (ADR-0142 Det 9); not a Synthesis ownership claim. |

## 7. Design Gaps Recorded (Non-Blocking, Flagged For Authority)

**G-1. "Engram Generation" ownership post-ACA-09.** NOM §6 / ADR-0115 Det 4 list "Engram Generation" as Synthesis-owned, but ACA-09 D-2 makes Engram Construction a separate subsequent stage consuming Understanding Results, and ACA-07 C-R4 assigns Engram lifecycle to IA-08. No accepted record re-assigns "Engram Generation" ownership after ACA-09. **Design reading of record (proposed, requires Authority ratification):** Synthesis owns *Engram Candidate construction and the invocation/handoff that drives Engram Construction* (RS-14 + RS-15), while Engram Construction-as-stage, Engram persistence and Engram lifecycle remain with Lattice / the IA-08 regime respectively. This reading is consistent with the realised runtime (RS-14 is inside the generation chain; the Engram boundary is `internal/understanding/boundary.go` — "no Understanding Event = no Engram", DP-UE-F) and with every negative in NOM §6.

**G-2. The nine-stage chain is a design composite, not a verbatim corpus chain.** No accepted document states "Assertion → Relationship → Perspective → Lens → Confidence → Understanding → Proposal → Candidate → Governance" as one chain. Each stage is individually grounded (see WSG-SYN3 §4), and Confidence is split by doctrine: assertion-side confidence classes are knowledge-side Lattice discipline (ADR-0117, per ADR-0124 Determination 3 grounding), relationship-side confidence is Synaptic state (NOM §4; synaptic-model §8). WSG-SYN3 therefore presents the chain as a reconciled composite with per-stage citations, not as a quoted chain.

**G-3. Terminology collision.** "Synthesis" names four distinct accepted concepts: the service (NOM §6), the stewardship domain (Understanding Stewardship), the understanding *output noun* (understanding-model §3 F:6.1: Understanding creates "Interpretation / Significance / Explanation / Prioritisation / Synthesis"), and the runtime RS-6 stage name. Every citation in this package carries its context. The terminology mapping "Understanding Service / Understanding Engine ⇒ Synthesis" (NOM §11; ADR-0115 Det 6) remains the canonical resolution.

## 8. Core Question — Answer Of Record

**What produces understanding?** A governable reasoning process — declared Perspective, Lens chain, Reasoning Goal and Understanding Strategy conditioning applied over declared knowledge, relationship and evidence substrate — executed deterministically, recorded as an Understanding Event carrying Results/Candidates/Signals (ACA-09 D-2), producing proposals that only Governance may accept.

**Why does that responsibility belong to Synthesis rather than elsewhere?** Because the accepted decomposition assigns exactly one owner per conceptual concern (NOM §1: "ECOS-F separates responsibilities through stewardship boundaries / A stewardship boundary represents ownership of a conceptual concern rather than an implementation technology"), and ADR-0115 Determination 4 assigns Understanding Stewardship to Synthesis. The rejection rationale is on record (ADR-0115 Alternatives Rejected, Option 2): "Perspective, Lens and Understanding are meaningful only in relation to Synthesis (which performs understanding) and RegistryHub (which stewards their definitions), and Engram is meaningful only in relation to Lattice (which persists) and Synthesis (which generates)." Every alternative owner fails a doctrinal negative: Lattice would let understanding masquerade as knowledge (WSF-D1 §4.4); Pathfinder would collapse discovery into interpretation (ADR-0123 Det 10 forbids it); RegistryHub would let the definition-steward execute what it defines; Governance would fuse evaluation with production ("Governance determines what may occur. / Services determine how it occurs." — NOM §9).

## 9. Source Register

- `service-nomenclature-and-stewardship-model.md` (shared-understanding, F-label N) — §1, §2, §3, §4, §5, §6, §7, §8, §9, §10, §11, Findings N:1/N:2/N:3
- `understanding-model.md` (F:6) — §2, §3 F:6.1, §10, §16
- `knowledge-foundations.md` (F:2) — F:2.7, F:2.13, Addendum C (C-R4, C-R7)
- `knowledge-ontology.md` (F:1) — §2, §6, Addendum C (C-R1, C-R4, C-R5)
- `synaptic-model.md` (F:3) — §3, §4, §8, Current Synaptic Model Summary
- `operational-model.md` (F:12) — Tier 2 Materialised Understanding, Service Metrics, Understanding Metrics
- `distributed-fabric-model.md` (F:10) — §4, §5, §12, §13, F10-OQ6, F10-FC9
- `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` — Determinations 1–6, Alternatives Rejected
- `docs/adr/ADR-0123-understanding-model.md` — Context, Determinations, Determination 10, ACA-09 D-2 Supersedence Annotation
- `docs/adr/ADR-0124-governance-stewardship-model.md` — Determinations 1–4
- `docs/adr/ADR-0142-distributed-fabric-foundations.md` — Determination 2 (five Minimum Capability Definitions), Determination 9, Determination 10
- WSF accepted findings — `WSF-D1-service-inventory.md` §3/§4.4/§5/§6/§7; `WSF-D2-stewardship-matrix.md` §2/§3; `WSF-D3-distributed-fabric-model.md` §3/§4.1; `WSF-D5-operational-governance-model.md` §5; `WSF-D7-reference-service-fabric-assessment.md` §6
- WS-G acts of record — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01 (§5 Relationship Influence DEMONSTRATED, §8 service distinctions); WSG-PFR3 (differential evidence)
- Lattice runtime evidence — file paths cited inline (§2–§6, WSG-SYN4)
# WSG-SYN2 — Stewardship Boundary Analysis

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01)
Classification: Stewardship Service Design Review — Boundary Analysis

## 1. Purpose

Delivers the mandatory boundary analysis of commission §5 for all six neighbouring stewardship domains, answers each mandated question with cited doctrine, and produces the Stewardship Boundary Matrix required by §8. Boundary doctrine of record: "A stewardship boundary represents ownership of a conceptual concern rather than an implementation technology" (service-nomenclature-and-stewardship-model §1).

## 2. RegistryHub — Why RegistryHub Is Not Responsible For Understanding

**Responsibility of record:** Registry Stewardship, Registry Meaning, Registry Resolution. RegistryHub owns "Perspectives / Lenses / Goals / Strategies / Capabilities / Registrations / Definitions" (NOM §8) and "provides canonical definitions consumed by Knowledge Fabric services."

**Answer:** RegistryHub is the *definition* steward; Synthesis is the *execution* steward. "Perspectives and Lenses are governed Registry Artefacts stewarded by RegistryHub, not Knowledge Fabric artefacts" (ADR-0115 Determination 3). If RegistryHub executed understanding, the steward of definitions would also be the consumer of its own definitions — collapsing the declaration/execution seam that makes conditioning governable, replayable and auditable. The operational realisation preserves this seam exactly: `lattice understand` loads declared FA-PERSPECTIVE/FA-LENS records (`internal/perspective`, `internal/lens`) and resolves declared vocabulary and conditioning (`lens.ResolveVocabulary`, `lens.ResolveConditioning`) — "the runtime reads, never invents."

**Post-RegistryHub-Phase-1 note:** the RegistryHub service realisation (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01) accepted read-plane capabilities (discovery, inspection, query, family discovery, resolution, validation) — all read-only registry operations. Understanding formation is a governed write-adjacent process producing candidates; it is outside the accepted RegistryHub responsibility set.

## 3. Pathfinder — Why Pathfinder Is Not Responsible For Understanding Formation

**Responsibility of record:** Discovery, Traversal, Navigation; "Pathfinder finds knowledge. / Pathfinder does not create knowledge." (NOM §5).

**Answer:** ADR-0123 Determination 10 fixes the successor posture verbatim: "understanding consumes discovery outputs rather than performing discovery." The Understanding Input contract is the Pathfinder→Synthesis boundary (ADR-0123 Det 10 evidence basis). Three grounds:

1. **Doctrinal:** discovery and interpretation are distinct stewardship concerns (NOM §5 vs §6); collapsing them would remove the seam that lets the programme measure whether discovery influences understanding at all.
2. **Operational:** the Pathfinder Realisation established the influence instrument of record (WSG-PFR3): Relationship Influence = DEMONSTRATED, Discovery Influence = NOT ESTABLISHED (honest classification, instrument retained, CF-PFR-2). That measurement is only possible because discovery and understanding are separate arms.
3. **Structural:** the differential instrument feeds its discovery-enabled arm's candidates into the understanding chain as declared evidence (`internal/pathfinder/arms.go` → `runUnderstandingCore`) — candidate substrate crosses the seam; the discovery session does not.

## 4. Synaptic — How Synaptic Contributes To Synthesis Without Becoming Synthesis

**Responsibility of record:** Relationship Stewardship; "Synaptic owns meaning between knowledge. / Synaptic does not own knowledge." (NOM §4).

**Answer:** Synaptic contributes to Synthesis in three declared ways, none of which transfer ownership:

1. **Substrate:** relationship structures (supports/contradicts/corroborates/derives/challenges) are consumed as meaning-between-knowledge context during formation. The Relationship Influence finding (DEMONSTRATED, SERVICE-REALISATION-02-DISPOSITION-01 §5) proves this contribution materially changes understanding quality — the seam is load-bearing, not decorative.
2. **Correlation:** Synaptic is "A Relationship Stewardship Engine / and / an Understanding Correlation Engine" (synaptic-model §3) — it correlates understanding outputs back into the relationship fabric, including Understanding-Derived Relationships, which it then *stewards* (synaptic-model §4): "Understanding events may originate relationships; Synaptic stewards them."
3. **Confidence evolution:** "Synaptic evolves confidence. / Lattice stores resulting knowledge." (synaptic-model §8). Relationship-side confidence is Synaptic state; it conditions formation but is never authored by formation.

The boundary rule: Synthesis *consumes* meaning and *originates* relationship candidates; Synaptic *owns* relationship lifecycle, classification, strength, decay and confidence. If Synaptic became Synthesis, meaning between knowledge would author its own interpretation — erasing the distinction ADR-0124 Determination 1 ratifies ("Synaptic owns Meaning / Understanding owns Understanding").

## 5. Lattice — How Knowledge Becomes Understanding

**Responsibility of record:** Knowledge Stewardship; "Lattice owns knowledge. / Lattice does not own meaning between knowledge." (NOM §3).

**Answer:** Knowledge becomes understanding through the Synthesis formation chain, not through Lattice. Lattice's role in the chain is precisely bounded:

1. **Source:** assertions and records (declared as typed `gen.RecordReference` evidence, `cmd/lattice/understand.go:158-161`) are the input substrate. Assertions represent Knowledge; Relationships represent Meaning (understanding-model §2).
2. **Persistence sink:** Understanding Results may lead — through Proposal (RS-11) → Candidate (RS-13) → Governance — to *derived assertions*, which only Lattice's certified admission pipeline can persist ("Lattice stores resulting knowledge," synaptic-model §8). Proposal ≠ Candidate ≠ Assertion, no promotion path (RS-11).
3. **Tier-2 sink:** materialised understanding (Engrams, Understanding Provenance, Understanding Snapshots) persists as Lattice Tier-2 artefacts (operational-model, Tier 2; WSF-D1 §5 assigns "Engram persistence (Tier 2)" to Lattice + Iceberg).

The architectural guarantee: "Synthesis transforms knowledge into understanding. Synthesis does not create authoritative facts" (NOM §6) — "This separation is the architectural guarantee that understanding never masquerades as knowledge" (WSF-D1 §4.4).

## 6. Governance Framework — Why Governance Evaluates Understanding Without Producing It

**Responsibility of record:** Governance Stewardship — Trust, RBAC, Classification, Retention/Exchange/Federation Policies, Governance Decisions (NOM §9). "Governance determines what may occur. / Services determine how it occurs."

**Answer:** Four grounds:

1. **Identity split:** "Lattice owns Knowledge / Synaptic owns Meaning / Understanding owns Understanding / RegistryHub owns Definitions / Governance owns Trust" (ADR-0124 Determination 1). Producing and judging cannot share an owner without destroying reviewability.
2. **Acceptance model:** "Candidate → Admissibility (engines determine structural validity) → Governance Review (Review Authority) → Accepted (Acceptance Authority)" and "Understanding, Lattice and Synaptic may propose. / Governance decides." (ADR-0124 Determination 3).
3. **Execution ≠ governance:** "Understanding Events / execution is not governance (ADR-0123). / Events are executed under governance authorisation — they are not accepted as artefacts" (ADR-0124 Det 3). The runtime encodes this as the RS-15 handoff ("Understanding Proposes — Governance Decides"; "the runtime may package, and only governance may decide," GI-5) and as data-only governance routing with zero grant paths (`internal/reeval/governance.go`).
4. **Guarantor posture:** the "Understanding ≠ authority" boundary is Governance-owned as guarantor (WSF-D1 §6). Governance conflict resolution "never mutates Knowledge or Meaning" (ADR-0124 Determination 4).

## 7. Iceberg — Why Preservation Retains Understanding Rather Than Creating It

**Responsibility of record:** Preservation Stewardship — Snapshots, Archives, Backups, Recovery, Rehydration, Retention, Dark Tier, Preservation Catalogues; "Iceberg preserves knowledge through time. / Iceberg does not own knowledge semantics." (NOM §7).

**Answer:** Preservation is a temporal concern; understanding is a formation concern. If Iceberg created understanding, restored archives would re-derive semantics rather than retain them — violating "Iceberg does not own knowledge semantics." The accepted interaction is snapshot-shaped: Iceberg takes "engram snapshots" from the Synthesis estate (WSF-D3 §3 interaction matrix); Engram Rehydration appears in the runtime only as a declared lens-chain *flow type* (one of the closed six-type set, `internal/understandingevent` FlowTypes; `internal/lens/flows.go`) — i.e. rehydration is an input condition to formation, never an act of preservation creating understanding. WSF-D1 §5 assigns Engram persistence (Tier 2) to Lattice + Iceberg and Engram refresh to Synthesis: the temporal retention vs live refresh split is already doctrine. Iceberg remains, per WSF-D1 §7, an accepted conceptual boundary (not yet an independent service) — this does not alter the ownership analysis.

## 8. Stewardship Boundary Matrix (Commission §8)

Required columns: Stewardship Service | Inputs | Outputs | Boundaries.

| Stewardship Service | Inputs | Outputs | Boundaries |
|---|---|---|---|
| **Lattice** (Knowledge Stewardship) | Assertions, collections, lifecycle events, admitted candidates, provenance | Knowledge records (Tier 1), Tier-2 materialised understanding storage, persisted derived assertions post-governance | Does not own meaning between knowledge; cannot originate understanding; certified admission pipeline is the only persistence door. |
| **Synaptic** (Relationship Stewardship) | Understanding-derived relationship candidates, relationship events, confidence updates | Relationship structures (supports/contradicts/corroborates/derives/challenges), relationship confidence, relationship lifecycle state | Does not own knowledge; stewards meaning between knowledge; evolves confidence, stores nothing itself ("Lattice stores resulting knowledge"). |
| **Pathfinder** (Discovery Stewardship) | Goals, scopes, collections, filters, traversal constraints | Discovery sessions, candidate sets, traversal paths, explanations (versioned), failure/no-result classifications | Does not create knowledge; does not perform understanding; consumes discovery outputs into Synthesis only as declared candidate substrate (ADR-0123 Det 10). |
| **Synthesis** (Understanding Stewardship) | Knowledge substrate (Lattice), relationship context (Synaptic), candidate substrate (Pathfinder), definitions (RegistryHub: Perspectives, Lenses, Goals, Strategies), governance authorisation, AI-provider access (DFM §5) | Understanding Events (FA-UNDERSTANDING-EVENT), Understanding Results / Candidates / Signals (ACA-09 D-2), Derived Assertion Proposals/Candidates (RS-11/RS-13), Engram Candidates (RS-14), Governance Handoffs (RS-15), Understanding Provenance, reasoning traces and explanations | Does not create authoritative facts; holds no decision authority; does not perform discovery; does not steward definitions; does not persist (Lattice) or preserve (Iceberg); Real-LLM hold: deterministic/echo providers only. |
| **RegistryHub** (Registry Stewardship) | Registry revisions, definitions, families | Registry discovery/inspection/query/resolution/validation outcomes, canonical definitions consumed by all services | Read-plane per Phase-1; provides definitions, never executes them; authority does not flow backward through dissemination. |
| **Governance Framework** (Governance Stewardship) | Candidates (assertion/relationship/metadata/classification), handoffs, escalations, visibility requests | Governance decisions, accepted artefacts, trust postures, classifications | Determines what may occur, never how; never mutates Knowledge or Meaning; guarantor of "Understanding ≠ authority"; zero-grant routing only. |
| **Iceberg** (Preservation Stewardship) | Snapshot/archive requests over the persisted estate | Snapshots, archives, backups, recovery points, rehydrated states, preservation catalogues | Does not own knowledge semantics; retains, never creates or re-derives; accepted conceptual boundary per WSF-D1 §7. |

## 9. Cross-Boundary Lineage Invariants (Understanding In Motion)

When understanding (or its outputs) crosses a stewardship boundary, the accepted WS-F lineage invariants apply (WSF-D3 §4.1, verbatim set): identity invariance; provenance extension; local governance re-admission; **no remote runtime dependencies** ("understanding is built on Known-As-At-Creation knowledge"); contradiction preservation; replay compatibility. Reading rule of record (WSF-D3 §3): "every cell interaction is permitted only inside the governance alignment of the participating boundaries… The matrix is an interaction *map*, not a permission grant."

## 10. Threshold Contribution

- TD-WSG-SYN-1 (100% of stewardship services analysed): all six neighbouring services plus Synthesis analysed in §2–§8 — satisfied.
- TD-WSG-SYN-2 (100% of boundaries documented): every service carries an explicit Boundaries entry in §8 and a dedicated analysis in §2–§7 — satisfied.
- TD-WSG-SYN-4 (0 ownership ambiguities): two terminology collisions (RS-6 "interpretive synthesis"; the "synthesis" output noun) and one ownership gap (Engram Generation post-ACA-09) are explicitly resolved or flagged with a proposed reading in WSG-SYN1 §7 — recorded, not ambiguous.

## 11. Source Register

As WSG-SYN1 §9, plus: WSF-D3 §3/§4.1; NOM §3/§4/§5/§7/§8/§9; `internal/lens/flows.go`, `internal/reeval/governance.go`, `internal/understanding/boundary.go`, `cmd/lattice/understand.go`, `internal/pathfinder/arms.go` (runtime corroboration).
# WSG-SYN3 — Understanding Lifecycle Model

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01)
Classification: Stewardship Service Design Review — Understanding Lifecycle

## 1. Purpose

Delivers the Understanding Lifecycle Model required by commission §9: the minimum chain Knowledge → Discovery → Relationship Context → Perspective → Lens → Understanding → Governance → Preservation, with stewardship ownership at each stage, grounded stage-by-stage against the accepted understanding model. This report also traces the nine-stage formation trace required by commission §6 and marks where Synthesis begins and ends.

**Composite-chain note (Gap G-2, WSG-SYN1 §7):** no accepted document states the full chain as one verbatim sequence; each stage below is individually cited to accepted doctrine and, where realised, to the runtime of record.

## 2. Lifecycle Model Of Record

| # | Lifecycle Stage | Stewardship Owner | Doctrine Grounding | Runtime Realisation |
|---|---|---|---|---|
| L-1 | **Knowledge** (assertions, records, collections) | Lattice | NOM §3; understanding-model §2 ("Assertions represent: Knowledge"); ADR-0115 Det 2 | `internal/assertion`, certified admission pipeline (`internal/store/admission`) |
| L-2 | **Discovery** (candidate formation) | Pathfinder | NOM §5; ADR-0123 Det 10 ("understanding consumes discovery outputs rather than performing discovery") | `internal/pathfinder` (G-1..G-9 of record, WSG-PFR1..PFR4) |
| L-3 | **Relationship Context** (meaning between knowledge) | Synaptic | NOM §4; understanding-model §2 ("Relationships represent: Meaning"); synaptic-model §3/§8 | Relationship substrate consumed as declared context; relationship confidence is Synaptic state |
| L-4 | **Perspective** (why understanding occurs) | Synthesis executes; RegistryHub defines | understanding-model §2 ("Perspectives represent: Why Understanding Occurs"); ADR-0115 Det 3; ADR-0121 | `internal/perspective` (RS-3 execution, RS-4 working set; PC-02 conditioning profiles, `confidence.go`) |
| L-5 | **Lens** (how understanding is shaped) | Synthesis executes; RegistryHub defines | understanding-model §2 ("Lenses represent: How Understanding Is Shaped"); RL-1/RL-2; DG-10 RS-5/RS-6 | `internal/lens` (chain execution, six closed flow types, IES, interpretive synthesis, vocabulary + conditioning resolution) |
| L-6 | **Understanding** (reasoning applied to knowledge) | Synthesis | understanding-model §3 F:6.1; ADR-0115 Det 2; ADR-0123 | RS-7..RS-12: goal/strategy resolution, provider execution, Understanding Result, FA-UNDERSTANDING-EVENT (`internal/generation`, `internal/understandingevent`) |
| L-7 | **Confidence** | Split by doctrine: assertion-side = Lattice discipline; relationship-side = Synaptic state; understanding-side = Synthesis (Understanding Confidence carriage, DP-UE-D) | ADR-0117 (per ADR-0124 grounding); NOM §4; synaptic-model §8; ACA-09 D-2 | `internal/confidence` (fifty-family taxonomy of record); `ConfidenceCarriage` on Understanding Events (`internal/understandingevent/confidence.go`) |
| L-8 | **Proposal** (derived assertion proposal) | Synthesis produces; never promotes | RS-11 ("Proposal ≠ Candidate ≠ Assertion, no promotion path"); ADR-0124 Det 3 | `internal/generation/proposal.go` (`DerivedAssertionProposal`) |
| L-9 | **Candidate** (derived assertion candidate) | Synthesis constructs; Lattice admits; Governance decides | RS-13 (WS-B-5-D3 shape); ADR-0124 Det 3 acceptance model | `internal/generation/candidate.go` (`DerivedAssertionCandidate` + Evidence/Lineage) |
| L-10 | **Governance** (review, acceptance) | Governance Framework | ADR-0124 Det 3 ("Understanding, Lattice and Synaptic may propose. / Governance decides."); NOM §9 | `internal/determination` (B-11: FF-EVOLUTION-CANDIDATE → FB-GOVERNANCE-RECORDS); `internal/reeval/governance.go` (data-only routing, zero grants) |
| L-11 | **Preservation** (snapshots, archives, retention) | Iceberg (retention) over Lattice-persisted artefacts | NOM §7; operational-model Tier 2; WSF-D1 §5 | Engram snapshots in estate persistence; rehydration only as declared lens flow type (`internal/lens/flows.go`) |

## 3. Where Synthesis Begins And Where Synthesis Ends

**Synthesis begins** at the moment declared conditioning meets declared substrate: Perspective execution (RS-3) over the formed working set (RS-4) is the first act that is neither knowledge storage (L-1), nor discovery (L-2), nor relationship stewardship (L-3). Everything upstream is consumption. This placement follows the ontology of record: Perspectives and Lenses "are meaningful only in relation to Synthesis (which performs understanding)" (ADR-0115 Alternatives Rejected, Option 2).

**Synthesis ends** at the governance handoff (RS-15): the packaging of Engram Candidates with lineage/digest pins under "Understanding Proposes — Governance Decides" (GI-5). Everything downstream — admissibility, review, acceptance, persistence of derived assertions, snapshot and retention — belongs to Governance, Lattice and Iceberg. Synthesis additionally retains a live-refresh role after acceptance (Engram Refresh, NOM §6) without re-acquiring decision authority: refresh produces new Understanding Events under the same ACA-09 output model, never mutates accepted artefacts.

**Where Synthesis does NOT reach:** it never crosses the certified admission pipeline as author (only Governance-accepted candidates may be admitted by Lattice); it never holds Acceptance/Review/Approval authority (ADR-0124 Det 2); it never performs discovery (ADR-0123 Det 10).

## 4. Nine-Stage Formation Trace (Commission §6)

Commission-required trace: Assertion → Relationship → Perspective → Lens → Confidence → Understanding → Proposal → Candidate → Governance. Traced against accepted doctrine and the canonical wired path (`cmd/lattice/understand.go::runUnderstandingCore`, L211-359; mirrored byte-identically in `sdk/understand.go` and the Pathfinder differential arm):

| Stage | Doctrine Trace | Runtime Trace |
|---|---|---|
| 1. Assertion | Assertions represent Knowledge (understanding-model §2); knowledge substrate declared, never assumed | Declared evidence corpus as typed `gen.RecordReference` with `TargetClass: "FA-ASSERTION"` (`understand.go:158-161`) |
| 2. Relationship | Relationships represent Meaning (understanding-model §2); consumed as context, stewarded by Synaptic | Relationship substrate enters as declared context/confidence basis; relationship-aware arms demonstrably change understanding (Relationship Influence DEMONSTRATED) |
| 3. Perspective | Perspectives represent Why Understanding Occurs; Registry Artefacts, declared only (ADR-0115 Det 3) | `perspective.Load` + `perspective.Invoke` → Execution condition; RS-4 `FormInitialWorkingSet` + weighted `EvaluateWorkingSet` (`understand.go:237-251`) |
| 4. Lens | Lenses represent How Understanding Is Shaped; closed six-type flow set, declared never inferred | `lens.Execute` (IES + chain execution, conflict machinery) → `lens.Synthesise` (RS-6 interpretive synthesis: "what the chain decided, who decided it, under which conflicts, with which confidence interpretation") |
| 5. Confidence | Split taxonomy (see L-7); nothing defaulted, widened or repaired | Canonical confidence cycled from declared basis; Perspective Confidence Profiles (`internal/confidence`, `internal/perspective/confidence.go`); Understanding Confidence carriage on the Event (DP-UE-D) |
| 6. Understanding | "Reasoning Applied To Knowledge" (understanding-model §2); governable reasoning process (F:6.1) | RS-7 goal resolution → RS-8 strategy resolution (ur-1 schema pin, declared vocabularies) → RS-9/RS-10 provider execution → Understanding Result (validated `result.go`) → RS-12 FA-UNDERSTANDING-EVENT completion boundary |
| 7. Proposal | "Understanding may propose. / Owning systems decide." (understanding-model §16) | RS-11 `DerivedAssertionProposal` — no promotion path |
| 8. Candidate | Acceptance model entry: "Candidate → Admissibility → Governance Review → Accepted" (ADR-0124 Det 3) | RS-13 `DerivedAssertionCandidate` + CandidateEvidence/CandidateLineage; RS-14 `EngramCandidate` (aggregates event-carried Perspective/Lens/Signal/Confidence lineage) |
| 9. Governance | "Governance decides." (ADR-0124 Det 3); execution is not governance | RS-15 `GovernanceHandoff` (verbatim packaging, digest pins); governance executed beyond the chain via `internal/determination` / `internal/reeval/governance.go` |

**Output-model control:** stages 6–9 are governed by ACA-09 D-2 (Supersedence Annotation): the Understanding Event produces Results / Candidates / Signals; Engram Construction is a separate subsequent stage yielding zero-to-many Engrams. Body-text statements that "the output of Understanding is an Engram" (knowledge-ontology §6) are superseded in this scope and are cited here only to record the supersession.

## 5. Understanding Event Identity Across The Lifecycle

The FA-UNDERSTANDING-EVENT realisation (`internal/understandingevent`) carries the lifecycle's continuity obligations: 19-field baseline (DP-UE-A); mandatory attribution ("no anonymous execution," DP-ID-E); closed lifecycle Created → Executing → Completed → Failed → Superseded → Archived → Retired with completed immutability (INV-5); declared six-type flow vocabulary; signal carriage projected losslessly into stimulus envelopes; deterministic replay inputs (ReplayInputs/ReplayContext/ReplayProvenance); first-class discoverability (DP-UE-B); and the Engram boundary — "no Understanding Event = no Engram" (DP-UE-F, `internal/understanding/boundary.go`). These properties are what make L-6..L-11 replayable and auditable end-to-end.

## 6. Lifecycle Evidence Obligations

Per stage, the accepted evidence obligations are: deterministic replay (RP-1..RP-6 on the understanding artefact; RS-2..RS-15 mapped to journal stages J-1..J-15, "trust is placed in evidence, not in execution"); provenance carriage PR-1..PR-6; governance attribution on every candidate path; and the WSF-D3 §4.1 lineage invariants whenever outputs cross a boundary. Versioning identities of record for the upstream stage (L-2): Discovery Version, Runtime Version, Registry Revision, Traversal/Relationship-Interpretation/Collection/Scope/Explanation versions (WSG-PFR1; PF VR-1..VR-4).

## 7. Deferred Lifecycle Concerns (Recorded, Not Designed)

- **Understanding locality** (knowledge movement vs service movement vs engram generation trade-offs): F10-OQ6, routed to DF-C placement policy (ADR-0142 Det 9).
- **Distributed understanding meshes:** F10-FC9, deferred (ADR-0142 Det 9).
- **Real-LLM provider realisation:** held; deterministic/echo providers only in the operational runtime (DG-08 provider identity-as-provenance).
- **Engram Generation ownership reading:** Gap G-1 (WSG-SYN1 §7) — proposed design reading requires Authority ratification before IMPLEMENTATION-03.

## 8. Threshold Contribution

- TD-WSG-SYN-3 (0 unattributed understanding responsibilities): every lifecycle stage L-1..L-11 carries an explicit owner of record — satisfied. The confidence stage is attributed as a doctrine-split with named owners rather than left unattributed.
- AC-WSG-SYN-8 (understanding lifecycle model complete): the minimum chain of §2 covers Knowledge through Preservation with ownership, doctrine and runtime columns complete.

## 9. Source Register

As WSG-SYN1 §9, plus: understanding-model §2/§3/§10/§16; ADR-0123 (DD, Determinations, ACA-09 D-2); ADR-0124 (Det 1–3); operational-model Tier 2; synaptic-model §3/§4/§8; WSG-PFR1..PFR4 (versioning, influence instrument); runtime paths cited in §2 and §4.
# WSG-SYN4 — Synthesis Capability Inventory

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01)
Classification: Stewardship Service Design Review — Capability Inventory

## 1. Purpose

Inventories the Synthesis-relevant capabilities that already exist in the operational runtime and in accepted doctrine, and classifies each against the Synthesis ownership model (WSG-SYN1 §5). This is classification only: no capability is proposed for implementation, no surface is authorised. Findings of record: there is **no runtime service or package named Synthesis**; the Synthesis responsibility is realised as a chain of stages and packages inside the single operational runtime, consistent with Finding N:3 (service names do not prescribe deployment).

## 2. Realised Capability Inventory

Classification legend: **REALISED** (operational, accepted evidence), **REALISED-ADJACENT** (operational but owned by another stewardship boundary; listed for boundary completeness), **DOCTRINAL** (accepted concept, not independently realised as a service).

| # | Capability | Classification | Realisation Of Record |
|---|---|---|---|
| C-1 | Perspective execution (RS-3) | REALISED | `internal/perspective` (`runtime.go`, `invoke.go`); loads/executes declared FA-PERSPECTIVE records; PC-2 boundary — directive surfaces refused typed |
| C-2 | Initial working-set formation (RS-4) | REALISED | `internal/perspective/workingset.go`; "Perspective influences selection; Perspective does not create truth" |
| C-3 | Perspective conditioning (PC-02: confidence profiles, weighted evaluation, selection weighting, confidence replay) | REALISED | `internal/perspective/confidence.go`; single-member sets degrade disclosed to the PC-02 single path (`understand.go:126-136`) |
| C-4 | Lens chain execution (RS-5) | REALISED | `internal/lens` (`execute.go`, `stages.go`, `conflict.go`, `flows.go`); closed six-type flow set (Direct/Serial/Parallel/Federated/Engram Rehydration/Hybrid), declared never inferred; governance-scope confidence constraints after every stage (RT-7) |
| C-5 | Interpretive Eligibility Set + interpretive synthesis (RS-6) | REALISED | `internal/lens/ies.go`, `internal/lens/synthesis.go` — closes the executed chain into "what the chain decided, who decided it, under which conflicts, with which confidence interpretation" |
| C-6 | Lens conditioning resolution (RL-2) | REALISED | `internal/lens/conditioning.go` — canonical projection of FA-LENS fields; "the runtime can explain what the lens changed and why" |
| C-7 | Lens vocabulary carriage | REALISED | `internal/lens/vocabulary.go`, `carriage.go`; closed parsing; "the runtime reads, never invents" |
| C-8 | Reasoning goal resolution (RS-7) | REALISED | `internal/generation/goal.go` — resolves the synthesis's interpretive-aim pin into a pinned generation goal |
| C-9 | Understanding strategy resolution (RS-8) | REALISED | `internal/generation/strategy.go` — pins ur-1 schema + strategy-declared vocabularies (Finding/Proposal/Status-Recommendation classes, relationship types) |
| C-10 | Provider execution (RS-9/RS-10) | REALISED (deterministic only) | `internal/generation/provider.go`, `echo.go`; provider identity is provenance, never authority (DG-08); Real-LLM hold in force |
| C-11 | Understanding Result validation | REALISED | `internal/generation/result.go` — ProviderOutput, findings, ProposedAssertions, ReasoningTrace, Explanation |
| C-12 | Understanding Event production (RS-12) | REALISED | `internal/understandingevent` — FA-UNDERSTANDING-EVENT: 19-field baseline, attribution (DP-ID-E), closed lifecycle + completed immutability, signal carriage (DP-UE-C), Understanding Confidence (DP-UE-D), replay/stimulus projection, Engram boundary (DP-UE-F) |
| C-13 | Derived Assertion Proposal generation (RS-11) | REALISED | `internal/generation/proposal.go`; "Proposal ≠ Candidate ≠ Assertion, no promotion path" |
| C-14 | Derived Assertion Candidate construction (RS-13) | REALISED | `internal/generation/candidate.go`; ratified WS-B-5-D3 shape with evidence + lineage |
| C-15 | Engram Candidate construction (RS-14) | REALISED | `internal/generation/engram.go` (+ Perspective Lineage); one per generation chain |
| C-16 | Governance handoff (RS-15) | REALISED | `internal/generation/handoff.go`; constant "Understanding Proposes — Governance Decides"; runtime packages, governance decides (GI-5) |
| C-17 | Understanding Artefact record class (ECOS-UNDERSTANDING) | REALISED | `internal/understanding` — identity admission (V-1..V-9, F-1..F-12), provenance (PR-1..PR-6), use-time trust consumption (FF-10), deterministic replay (RP-1..RP-6), Engram boundary (B-1..B-5), provider framework |
| C-18 | Multi-perspective evaluation (MPV-RL-1) | REALISED | `internal/generation` — PerspectiveCarriage, ConflictStrategy vocabulary (priority/weighted/ordered/visibility/hybrid), MPV-RL-1A/1B posture; per-member explanations declared, absence disclosed never fabricated (MPV-RL-1C); acceptance tests `multiperspective_test.go`, `lens_conditioning_test.go`, `lens_vocab_test.go` |
| C-19 | Understanding execution surface (CLI) | REALISED | `lattice understand` (`cmd/lattice/understand.go`) — RL1-O1 operational command surface; emits goal/strategy/working-set/result/document/lens-conditioning/perspective-set digests, summary, reasoning trace, explanation, findings, proposals |
| C-20 | Understanding execution surface (SDK) | REALISED | `sdk/understand.go` — byte-identical guard order with the CLI; divergence would be an RG-1/RG-2 rollback gate (SDK-REALISATION ADDENDUM-01) |
| C-21 | Understanding explanation surfaces | REALISED | Reasoning trace + explanation on `understand`; `lattice explain/trace/verify/inspect` for address-level resolution; "refusals are explained, not hidden" |
| C-22 | Journal evidence mapping of the formation chain | REALISED | `internal/journal` — RS-2..RS-15 → J-1..J-15 closed mapping, fail-closed builder; "trust is placed in evidence, not in execution" |
| C-23 | Confidence-family taxonomy of record | REALISED | `internal/confidence` — exactly fifty ratified families (AUTHORITY-ECOS-F-15-LRV-GOVERNANCE-DISPOSITION-01); closed-surface perspective confidence profile model |
| C-24 | Re-evaluation engine (ECOS-REEVAL) | REALISED-ADJACENT | `internal/reeval` — E1/E2/E3 rules, RO-1..RO-5 closed outcomes, governance routing generation without execution; re-evaluation is event-driven (ADR-0123 Det 10, CAND-0137) |
| C-25 | Assessment surfaces (evolution/maturity/dissonance) | REALISED-ADJACENT | `internal/assessment` — "handlers observe, analyse, recognise, suggest; they never mutate, approve or apply" |
| C-26 | Proposal/determination executors (B-11) | REALISED-ADJACENT | `internal/determination` — propose persists exactly one FF-EVOLUTION-CANDIDATE; determine persists exactly one FB-GOVERNANCE-RECORDS |
| C-27 | Foundation executor (re-evaluation foundation) | REALISED-ADJACENT | `internal/evolution` (`NewFoundationExecutor`), wired in `cmd/lattice/main.go:167-173` |
| C-28 | Engram Construction (post-ACA-09 stage) | DOCTRINAL (as a *stage*); REALISED only in candidate form | ACA-09 D-2: separate subsequent stage consuming Understanding Results, zero-to-many Engrams; runtime realises Engram *Candidates* (C-15) and the Engram boundary; full construction stage ownership is Gap G-1 |
| C-29 | Engram Refresh | DOCTRINAL | NOM §6 / ADR-0115 Det 4 (Synthesis-owned); realised today only insofar as new Understanding Events can be executed against existing estates; no dedicated refresh surface of record |
| C-30 | Understanding Provenance | REALISED | PR-1..PR-6 on the artefact; provenance carriage on Events; six-element canonical chain resolution upstream (`internal/provenance`) |
| C-31 | Understanding node capability (fabric advertisement) | DOCTRINAL | DFM §5 / ADR-0142 Det 2: one of five Minimum Capability Definitions (requires AI-provider access); closed set; F9-FC9 — a node may not advertise a fraction of one |
| C-32 | Understanding locality / mesh placement | DOCTRINAL (deferred) | F10-OQ6 / F10-FC9 (ADR-0142 Det 9) |
| C-33 | Synthesis as an independent deployed service | NOT REALISED (by design posture) | Finding N:3 forbids reading the service name as a deployment prescription; WSF-D1 §7 records Synthesis capabilities as REALISED inside the single clean-room runtime |

## 3. Inventory Observations

**O-1. The formation chain is complete and triple-wired.** RS-3..RS-15 are realised and reached identically from three surfaces (CLI, SDK, Pathfinder differential arm) — the same guards in the same order; any divergence is a rollback gate (RG-1/RG-2, SDK-REALISATION ADDENDUM-01).

**O-2. The "synthesis" token is not the service.** 248 case-insensitive occurrences of `synthes` in Go resolve to: the RS-6 interpretive-synthesis stage (`internal/lens/synthesis.go`), the anti-fabrication posture ("nothing is synthesised"), the declared stewardship lens `lens-synthesis` (LRV vocabulary; LENS-VALIDATION-02 corpus `EX-LV02-S-SYNT.yaml`, evidence id `SYNTHESIS-PERSPECTIVE-UNDERSTANDING-01`), and SDK internal naming. None names the service.

**O-3. Stewardship is already rehearsed as declared lens vocabulary, not as a runtime component.** The LV02 descriptor corpus frames stewardship as single-lens arms (`lens-governance`, `lens-iceberg`, `lens-synthesis`, `lens-preservation`, …) over the shared stewardship corpus — a rehearsal of the RegistryHub-definitions-consumed-by-Synthesis pattern.

**O-4. "Iceberg" has no runtime footprint.** 139 hits, all in test descriptors, captured evidence journals, and the LRV reference harness (`lens-iceberg` vocabulary). Preservation Stewardship is doctrine-only — consistent with WSF-D1 §7 and with WSG-SYN2 §7.

**O-5. No `internal/governance` package exists.** Governance surfaces live in `internal/reeval/governance.go`, `internal/determination` and the `FB-GOVERNANCE-RECORDS` contract class — the structural encoding of "Governance decides" outside the formation chain.

**O-6. Protected mechanisms abut Synthesis by design.** `internal/journal` (evidence), `internal/stimulus` (envelope engine), `internal/authoritytrust`, `internal/provenance`, `internal/store/admission`, `internal/certify`, `internal/fidelity`, `internal/restart` are the protected seams the formation chain consumes or feeds without exposing (SDK-REALISATION-01 §6 exclusions remain in force for any future Synthesis SDK surface).

## 4. Threshold Contribution

- TD-WSG-SYN-1/TD-WSG-SYN-2: the inventory covers every formation capability and its adjacency — no unclassified capability remains.
- AC-WSG-SYN-9/AC-WSG-SYN-10 ground: an independent reviewer can explain why Synthesis exists (WSG-SYN1 §8) and why no other service is Synthesis (WSG-SYN2 §2–§7), using this inventory as the operational evidence layer.

## 5. Source Register

Runtime paths cited in §2–§3; doctrine sources as WSG-SYN1 §9; SDK-REALISATION-01 + ADDENDUM-01 (boundary exclusions, rollback gates); WSG-PFR1..PFR4 (differential arm wiring).
# WSG-SYN5 — Future Surface Candidates

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01)
Classification: Stewardship Service Design Review — Surface Classification (Design-Only)

## 1. Purpose

Delivers the surface-candidate classification required by commission §10. The commission names example candidates — understand, synthesise, compare, compose, condition, explain — and states the rule of record: "The purpose is classification, not delivery." No surface is authorised, implemented or scheduled by this report.

Classification instruments of record:

- **SP-6 Hybrid Surface Maturity** (WS-G programme guidance, AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01 §9): CLI → SDK → Service API as capability maturity increases.
- **SDK Decision Matrix** (AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01, ADDENDUM-01 §3): OUTCOME-A CLI Only / OUTCOME-B Public SDK Candidate / OUTCOME-C Service API Candidate / OUTCOME-D Internal Only.
- **SDK Foundation gates SDK-C1..C6** (AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01) and its accepted boundary model (DISPOSITION-01 §3): the SDK boundary of record already includes Understanding Execution and Executor Pattern.
- **Finding N:3** (NOM; ADR-0115 Det 6): service names do not prescribe deployment — a future Synthesis *service* surface is a maturity question, not a definition question.

## 2. Candidate Classification

| Candidate | Current State | Proposed Classification | Surface Maturity (SP-6) | Justification |
|---|---|---|---|---|
| **understand** | REALISED — CLI (`lattice understand`, RL1-O1) and SDK (`sdk/understand.go`, byte-identical guards) | OUTCOME-B already realised; **retain as the canonical Synthesis surface** | CLI + SDK (complete); Service API = future, deferred per SDK-SEAM-01 OUTCOME-C posture | Already inside the accepted SDK boundary of record ("Understanding Execution", SDK-REALISATION DISPOSITION-01 §6). No change proposed. |
| **synthesise** | NOT REALISED as a named surface; the *capability* is the RS-3..RS-15 chain itself | OUTCOME-D **Internal Only — do not create** | n/a | "Synthesise" would duplicate `understand`: formation is already fully exposed by the understand surface. Creating a second entry point to the same chain would risk an RG-5 contract-stability / RG-1 divergence posture and violates the anti-pattern the SDK seam review was commissioned to prevent ("Everything becomes public."). The RS-6 stage name "interpretive synthesis" is internal vocabulary and must not become a public command. |
| **compare** | NOT REALISED. Conceptual grounding exists: multi-perspective conflict strategies (MPV-RL-1, `internal/generation`), lens conflict machinery (`internal/lens/conflict.go`), assessment dissonance surfaces | OUTCOME-B **Candidate — future**, gated on defined comparison semantics | CLI → SDK when maturity supports | Comparing understandings (across perspectives, lenses, estates or revisions) is a plausible Understanding Stewardship capability, but no accepted doctrine defines what a comparison *result* is (no contract class, no output model). Classification only; would require its own definition + acceptance act before realisation. |
| **compose** | NOT REALISED as a command. Lens composition/ordering is REALISED as declared chain execution (six closed flow types, `internal/lens`) | OUTCOME-D for composition-as-execution; OUTCOME-B **Candidate — future** only for composition-*authoring* surfaces, gated on RegistryHub write posture | n/a / CLI → SDK (deferred) | Composing lens chains at runtime is what `lens.Execute` already does from declared records; a "compose" command would either duplicate it or author new FA-LENS definitions — and authoring definitions is RegistryHub-stewarded (ADR-0115 Det 3), outside the Synthesis boundary. Any authoring surface belongs to the Registry write plane, explicitly excluded from Phase-1 RegistryHub scope. |
| **condition** | NOT REALISED as a command. Conditioning is REALISED as declared-input resolution (PC-02 profiles, RL-2 lens conditioning, MPV bundles) | OUTCOME-D **Internal Only — do not create** | n/a | Conditioning is a *property of execution*, resolved inside the formation chain from declared records ("nothing is defaulted, widened or repaired"). A standalone conditioning surface would expose conditioning internals as a contract — precisely what SDK-C5 (Conditioning Gate) forbids: conditioning must be *preserved*, not *exposed*. |
| **explain** | PARTLY REALISED — reasoning trace + explanation on `understand`; `pathfinder explain` (session-level, versioned) ; `lattice explain` (address resolution) | OUTCOME-B **Candidate — extension**, extending the realised explanation family to understanding-session level | CLI + SDK (extension path) | The accepted explanation posture is "every discovery decision explainable" (Pathfinder AC-PFR-5/AC-WSG-PF11..16). A Synthesis-side session-level explanation (why was this understanding formed, which perspectives/lenses contributed, what was conditioned) is a natural extension consistent with C-21 and DP-UE attribution/lineage. Definition act required before realisation; classification only here. |

## 3. Additional Candidates Observed During Inventory (Classification Only)

| Candidate | Classification | Justification |
|---|---|---|
| **refresh** (Engram Refresh) | OUTCOME-B Candidate — future, DOCTRINAL gap first | NOM §6 / ADR-0115 Det 4 assign Engram Refresh to Synthesis, but no dedicated surface or contract exists (WSG-SYN4 C-29). Requires definition of what refresh produces under ACA-09 D-2 (new Understanding Events consuming prior estates) before any surface. |
| **reevaluate** (understanding re-evaluation) | OUTCOME-C Service API Candidate — future; REALISED-ADJACENT engine exists | `internal/reeval` (ECOS-REEVAL, RO-1..RO-5) is operational and event-driven (ADR-0123 Det 10, CAND-0137 Mesh Re-Evaluation); its routing is data-only with zero grants. A surface would be multi-consumer and operational — OUTCOME-C posture, deferred. |
| **understanding query/inspect** | OUTCOME-B already covered | FA-UNDERSTANDING-EVENTs are first-class discoverable records (DP-UE-B); the accepted SDK boundary of record already includes Knowledge Query/Inspection, which reaches them. No new surface required. |
| **differential** (understanding influence arms) | OUTCOME-D Internal Only (evidence instrument) | The Pathfinder differential instrument (CF-PFR-2 of record) is a measurement instrument, not a developer surface; Discovery Influence remains NOT ESTABLISHED and the instrument is retained for future estates. Exposing it publicly would invite misreading of an unestablished classification. |

## 4. Boundary Rules Binding All Candidates

1. **No candidate may expose protected mechanisms.** SDK-REALISATION-01 §6 exclusions (`internal/journal`, `internal/stimulus`, `internal/repository`, `internal/authoritytrust`, `internal/provenance`, `internal/store/admission`, `internal/harness`, `internal/certify`, `internal/fidelity`, `internal/restart`) apply to every future Synthesis surface; the SDK-C1..C6 gates apply verbatim.
2. **No candidate may cross the "Understanding Proposes — Governance Decides" seam.** Any write-adjacent candidate (compare producing candidates, refresh producing events) remains admission-wrapped and governance-handed-off (RS-15 posture).
3. **No candidate may author Registry definitions.** Perspective/Lens/Goal/Strategy authoring is RegistryHub-stewarded (ADR-0115 Det 3); Synthesis surfaces consume definitions only.
4. **Vocabulary stays registry-driven.** SDK-C3 (Vocabulary Gate): externally visible vocabulary must be registry-driven, generated, verifiable — never hand-maintained.
5. **lrv remains untouched.** The reference runtime is excluded from all extraction analysis (SDK-SEAM-01 ADDENDUM-01 §6; SDK-REALISATION-01 §11).
6. **Any future realisation inherits the Makefile rule of record:** new commands created as part of SDK work are added to the Makefile (standing Authority instruction on SDK-REALISATION-01).

## 5. Threshold Contribution

- TD-SDK-3/TD-SDK-7 posture (0 unjustified candidates): every candidate above carries a justification or an explicit do-not-create determination with reasoning — satisfied in spirit and cited form.
- TD-WSG-SYN-4 (0 ownership ambiguities): candidates that would straddle boundaries (compose → RegistryHub authoring; condition → conditioning internals) are resolved to do-not-create with boundary grounds.

## 6. Source Register

Commission §10; AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01 §9 (SP-1..SP-6); AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 + ADDENDUM-01 (decision matrix, gates); AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01 (+ ADDENDUM-01, DISPOSITION-01); NOM Finding N:3; ADR-0115 Det 3/6; ADR-0123 Det 10; ADR-0124 Det 3; ACA-09 D-2; WSG-SYN4 (C-21, C-29, O-2, O-6); WSG-PFR3/CF-PFR-2 (differential instrument posture).
# WSG-SYN6 — Design Determination Report

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01)
Classification: Stewardship Service Design Review — Determination

## 1. Purpose

Consolidates the design determination for the Synthesis stewardship service on the evidence of WSG-SYN1..SYN5, assesses the commission's acceptance criteria (§11) and thresholds (§12), dispositions the accepted service-pattern invariants at design stage, records the design gaps, and states the exit-criteria posture required by §14.

## 2. Determination Of Record

**Synthesis is defined, bounded and grounded — with no stewardship ambiguity remaining and no implementation authorised.**

1. **Synthesis exists.** It is the Understanding Stewardship service of the Knowledge Fabric, defined by ADR-0115 Determination 4 / NOM §6, answering the core question: *a governable reasoning process — declared conditioning applied over declared substrate — produces understanding; Synthesis owns that production because the accepted decomposition assigns exactly one owner per conceptual concern and every alternative owner fails a doctrinal negative* (WSG-SYN1 §8).
2. **Synthesis is bounded.** Six neighbouring stewardship domains carry explicit, question-by-question boundary analyses with cited doctrine and runtime corroboration (WSG-SYN2 §2–§7), consolidated in the Stewardship Boundary Matrix (WSG-SYN2 §8) and cross-boundary lineage invariants (§9).
3. **The understanding lifecycle is modelled.** Eleven lifecycle stages from Knowledge to Preservation, each with stewardship owner, doctrine grounding and runtime realisation (WSG-SYN3 §2); Synthesis begins at Perspective execution over the working set and ends at the Governance handoff (WSG-SYN3 §3); the nine-stage commission trace is delivered as a reconciled composite with per-stage citations (WSG-SYN3 §4).
4. **The capability estate is inventoried.** 33 capabilities classified REALISED / REALISED-ADJACENT / DOCTRINAL / NOT REALISED, with the finding that Synthesis is the most deeply realised stewardship responsibility in the runtime while no package bears its name (WSG-SYN4).
5. **Surfaces are classified, not delivered.** Six commission-named candidates plus four observed candidates classified against SP-6 maturity and the SDK decision matrix, with two explicit do-not-create determinations (`synthesise`, `condition`) that protect the boundary the SDK seam review exists to preserve (WSG-SYN5).
6. **The output model of record is ACA-09 D-2.** Understanding Events produce Results / Candidates / Signals; Engram Construction is a separate subsequent stage yielding zero-to-many Engrams. Every Synthesis output statement in this package cites the ACA-09 position, not superseded body text.

## 3. Acceptance Criteria Assessment (Commission §11)

| AC | Statement | Determination | Evidence |
|---|---|---|---|
| AC-WSG-SYN-1 | Synthesis explicitly defined | SATISFIED | WSG-SYN1 §2–§4 (executive definition, is/is-not), grounded ADR-0115 Det 4 / NOM §6 |
| AC-WSG-SYN-2 | Synthesis explicitly bounded | SATISFIED | WSG-SYN1 §5 (owns/not-owns), WSG-SYN2 §8 (boundary matrix), WSG-SYN3 §3 (begins/ends) |
| AC-WSG-SYN-3 | RegistryHub boundary clear | SATISFIED | WSG-SYN2 §2 — definition steward vs execution steward; ADR-0115 Det 3 |
| AC-WSG-SYN-4 | Pathfinder boundary clear | SATISFIED | WSG-SYN2 §3 — consumes discovery, never performs it; ADR-0123 Det 10; influence-instrument ground |
| AC-WSG-SYN-5 | Synaptic boundary clear | SATISFIED | WSG-SYN2 §4 — three declared contribution modes; synaptic-model §3/§4/§8; Relationship Influence DEMONSTRATED makes the seam load-bearing |
| AC-WSG-SYN-6 | Governance boundary clear | SATISFIED | WSG-SYN2 §6 — four grounds; ADR-0124 Det 1/2/3/4; "Understanding Proposes — Governance Decides" |
| AC-WSG-SYN-7 | Iceberg boundary clear | SATISFIED | WSG-SYN2 §7 — temporal vs formation concern; WSF-D1 §5/§7; flow-type-only rehydration |
| AC-WSG-SYN-8 | Understanding lifecycle model complete | SATISFIED | WSG-SYN3 §2 (L-1..L-11 with ownership) + §4 (nine-stage trace) |
| AC-WSG-SYN-9 | Independent reviewer can explain why Synthesis exists | SATISFIED | WSG-SYN1 §8 (core-question answer with rejection rationale) + WSG-SYN4 (operational evidence layer) |
| AC-WSG-SYN-10 | Independent reviewer can explain why other services are not Synthesis | SATISFIED | WSG-SYN2 §2–§7 (each service answers its mandated question with doctrine + runtime corroboration) |

## 4. Threshold Assessment (Commission §12)

| TD | Statement | Determination | Evidence |
|---|---|---|---|
| TD-WSG-SYN-1 | 100% of stewardship services analysed | SATISFIED (7/7: Synthesis + RegistryHub, Pathfinder, Synaptic, Lattice, Governance, Iceberg) | WSG-SYN2 §2–§8 |
| TD-WSG-SYN-2 | 100% of boundaries documented | SATISFIED | WSG-SYN2 §8 (every service: inputs/outputs/boundaries) + WSG-SYN3 §2 (per-stage ownership) |
| TD-WSG-SYN-3 | 0 unattributed understanding responsibilities | SATISFIED | WSG-SYN1 §5 (O-1..O-7 owned, X-1..X-7 with named owners); WSG-SYN3 §2 (every stage owned; confidence split attributed) |
| TD-WSG-SYN-4 | 0 service ownership ambiguities | SATISFIED — with explicit design-gap records | WSG-SYN1 §7 (G-1 Engram Generation reading proposed for ratification; G-2 composite-chain note; G-3 terminology collisions resolved by context-carried citation); WSG-SYN4 O-2; WSG-SYN5 §5 |

**Note on TD-WSG-SYN-4:** the threshold is met because every potential ambiguity is either resolved by cited reconciliation (WSF-D1 §3 two-views reconciliation; NOM §11 terminology mapping) or converted into an explicit, flagged design position requiring Authority ratification (G-1) — none remains *unrecorded or unowned*. This is the same honesty posture the Authority accepted for Discovery Influence (SERVICE-REALISATION-02-DISPOSITION-01 §4).

## 5. Service Pattern Disposition (SP-1..SP-6, Design Stage)

Source of the invariants: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01 §9 (elevated to programme guidance for Pathfinder, Synthesis, Governance and Iceberg service-realisation phases). Dispositioned here at design stage per that guidance; Pathfinder already transferred them with zero deviations (SERVICE-REALISATION-02-DISPOSITION-01 §3).

| Invariant | Disposition | Evidence & Design Reading |
|---|---|---|
| SP-1 Stewardship Derivation | ACCEPTED — zero deviation | Synthesis derives directly from an accepted stewardship responsibility (ADR-0115 Det 4), not from technical decomposition; the ADR's rejection rationale is the derivation proof (WSG-SYN1 §8) |
| SP-2 Stateless Read Plane | ACCEPTED — scoped | Synthesis has no read plane at all: it is a formation (compute) plane whose outputs are governed candidates. The invariant ("reading scales independently whenever possible") is vacuously satisfied — Synthesis performs no reads-as-a-service; its substrate reads are internal chain consumption. Read-plane duties for understanding artefacts remain with query/inspection capabilities of record (SDK boundary) |
| SP-3 Governed Write Plane | ACCEPTED — zero deviation | Synthesis never writes directly: proposals (RS-11), candidates (RS-13), Engram Candidates (RS-14) and handoffs (RS-15) all terminate at governance or at the certified admission pipeline owned by Lattice; "the runtime may package, and only governance may decide" (GI-5). ADR-0124 Det 3 is the invariant's realisation |
| SP-4 Revision-Disclosed Dissemination | ACCEPTED — zero deviation | Understanding Events carry version/replay/provenance identities (ReplayInputs/ReplayContext, provenance PR-1..PR-6); upstream discovery inputs carry the VR-1..VR-4 version identities of record (WSG-PFR1); WSF-D3 §4.1 lineage invariants (identity invariance, provenance extension, Known-As-At-Creation) govern outputs in motion |
| SP-5 Fail-Closed Posture | ACCEPTED — zero deviation | Declared-only execution ("nothing is defaulted, widened or repaired"); typed refusals at PC-2 boundaries; "no Understanding Event = no Engram" (DP-UE-F); completed-event immutability (INV-5); zero-grant governance routing (`internal/reeval/governance.go`); MPV-RL-1C — absent declared explanations are disclosed, never fabricated |
| SP-6 Hybrid Surface Maturity | ACCEPTED — with recorded maturity posture | Synthesis surfaces today: CLI + SDK (both accepted, byte-identical guards). Service API = OUTCOME-C future posture per SDK-SEAM-01 (multi-consumer, network-oriented candidates: re-evaluation, exchange-at-scale for understanding outputs). No maturity jump is proposed by this design review |

## 6. Design Gaps And Positions Requiring Authority Ratification

**G-1. "Engram Generation" ownership post-ACA-09 (the only material gap).** NOM §6 / ADR-0115 Det 4 assign "Engram Generation" to Synthesis; ACA-09 D-2 makes Engram Construction a separate subsequent stage; ACA-07 C-R4 assigns Engram lifecycle to the IA-08 regime. **Proposed design reading:** Synthesis owns Engram *Candidate* construction (RS-14) and the handoff that drives Engram Construction (RS-15); Engram Construction-as-stage, persistence and lifecycle remain Lattice / IA-08. Consistent with the realised runtime and every doctrinal negative. Requires Authority ratification in the disposition of this commission, ideally before AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 is commissioned.

**G-2. Composite-chain disclosure.** The nine-stage trace is a design composite of individually-cited stages, not a verbatim corpus chain; Confidence is doctrine-split across Lattice/Synaptic/Synthesis. Recorded in WSG-SYN3 §1/§4 so the composite is never mistaken for quoted doctrine.

**G-3. Terminology collisions.** The service name "Synthesis," the understanding output noun "Synthesis" (F:6.1), the RS-6 runtime stage "interpretive synthesis," and the declared lens `lens-synthesis` coexist. All citations in this package carry context; WSG-SYN5 resolves the collision operationally by refusing a `synthesise` public surface.

## 7. Exit Criteria Assessment (Commission §14)

| Exit Criterion | Posture |
|---|---|
| Synthesis Definition Complete | MET (WSG-SYN1) |
| Boundary Analysis Complete | MET (WSG-SYN2) |
| Lifecycle Model Complete | MET (WSG-SYN3) |
| Ownership Model Complete | MET (WSG-SYN1 §5/§6; WSG-SYN3 §2; G-1 flagged with proposed reading, not ambiguous) |
| No stewardship ambiguity remains | MET (all potential ambiguities resolved by citation or flagged with explicit design positions) |

**Recommendation of record: COMPLETE · ACCEPTED** posture, conditional only on the Authority's ratification or amendment of design reading G-1.

## 8. Foundation Statement For Implementation-03

This design determination is intended as the authoritative foundation for AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03. Any implementation commission should inherit:

1. The Synthesis ownership model of record (WSG-SYN1 §5) and boundary matrix (WSG-SYN2 §8) as fixed constraints.
2. The ACA-09 D-2 output model as the controlling output doctrine.
3. Ratification (or amendment) of G-1 as a precondition for any Engram-related realisation.
4. SP-1..SP-6 as accepted with the recorded design readings (§5), subject to re-disposition at realisation.
5. The SDK-C1..C6 gates, the SDK-REALISATION §6 exclusion list, and the Makefile rule of record for any new command surfaces.
6. The canonical examples EX-CONF / EX-EXCH / EX-LENS-101 as validation assets (per SDK-REALISATION-01 §10), extended by the understanding chain as realised in `runUnderstandingCore`.
7. CF-PFR-2 (Discovery Influence instrument, retained) as reusable evidence machinery wherever implementation work touches discovery→understanding seams.

## 9. Source Register

WSG-SYN1..SYN5 (this package); the commission act; corpus sources as WSG-SYN1 §9; WS-G acts of record as cited in §5 and §8; runtime evidence as cited in WSG-SYN4.
