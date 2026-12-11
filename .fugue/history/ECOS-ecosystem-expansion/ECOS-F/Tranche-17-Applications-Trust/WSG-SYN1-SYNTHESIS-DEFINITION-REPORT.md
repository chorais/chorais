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
