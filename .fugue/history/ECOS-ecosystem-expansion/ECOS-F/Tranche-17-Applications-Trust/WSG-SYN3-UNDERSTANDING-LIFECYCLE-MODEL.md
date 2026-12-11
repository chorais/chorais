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
