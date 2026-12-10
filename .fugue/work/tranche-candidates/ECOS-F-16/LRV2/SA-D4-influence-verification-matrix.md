# SA-D4 — Influence Verification Matrix

**Programme:** ECOS-F:16 (Tranche-16) · **Workstream:** T16-W2 (LRV2)
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-02 §6 (a capability may not be SR-1 unless Structure → Influence → Evidence can ALL be demonstrated) and §7 SA-D4
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10 · lattice HEAD `559619a` · G-11/G-12 preserved

---

## 1. Method

For every capability row in SA-D1 the three links are assessed independently:

- **Structure**: implementation exists in the platform of record (code path + import graph).
- **Influence**: the capability demonstrably changes behaviour/formation/decision outcomes (differential, gate, refusal, transition — not mere execution).
- **Evidence**: accepted or CANDIDATE corpus records + disposition-grade artefacts demonstrate the influence chain.

Status is **INTACT** (all three links shown) or **BROKEN-AT:** ⟨link⟩, with the missing content named. Code paths and runtime behaviour per commission §10 (not source inspection alone).

## 2. SR-1 Rows — All Three Links INTACT

| Capability | Structure | Influence | Evidence | Status |
|---|---|---|---|---|
| Perspective | `internal/perspective` + `internal/generation` conditioning | Conditioning alters understanding/proposal/candidate formation (differential-proven) | PC-02; S5-R1; CAN-1..9; OUV-1..6 | INTACT (boundaries of record: multi-perspective NOT exercised — OA-D7 #3; P-4 harness coupling disclosed) |
| Lens | `internal/lens` + generation lens conditioning | Lens → conditioning → understanding → proposal → candidate → governance intake | RL-1..RL-3; LV-02 (684/684); LV-02-DISPOSITION-01 §2/§5 | INTACT |
| Confidence Families | understanding confidence recording | Admission/conservation shapes knowledge-status outcomes | FV-D5; WS-B-5-M-B5-3; QF-D1..D6; OUV admission records | INTACT (canonical-example gap CE GAP-1 noted, doc-layer) |
| Interpretation Vocabulary | `internal/semantic` + generation vocabulary | Vocabulary gates interpretation formation and refusals | ET-1/PV/GOV/REC/PF classes; live OUV refusals | INTACT |
| Knowledge Status | record/status paths | Status gates governance and evolution transitions | CAN-2 (EX-P5); OUV-1 estates | INTACT |
| Stewardship | `internal/behaviour` (estate/ladder) | Stewardship assignment/acceptance gates lifecycle | OUV-4 M1..M10; OUV-5/6; 0 orphan transitions | INTACT (naming gap CE GAP-5, doc-layer) |
| Exchange | `internal/exchange` + authoritytrust | Cross-service extend-never-replace intake | OUV-4 M1..M10 (Model-1 boundary) | INTACT (canonical-example gap CE GAP-2 noted, doc-layer) |
| Governance | `internal/governance` intake/decision | Gates candidate→accepted; 0 bypasses across 18 runs | GOV-1..7 ×18, OUV-1..6 | INTACT |
| Recovery | postgres/filesystem backends, restart chain | Restores estate to validated state under failure | OUV-5 R1..R5; FD-DISCOVERY-RESULT records | INTACT |
| Replay | replay doctrine surfaces | Reproduces understanding under recorded inputs | RTM-2; LV-02 replay arms; RL-2/RL-3 replay | INTACT |
| Collections | `internal/behaviour/collection.go` (ADR-0125) | Membership refusal gates intake (unknown-field arm) | `FA-COLLECTION/fa-collection-001.yaml` verified; WS-B-4 | INTACT |
| Engram Behaviour | `internal/behaviour/machine.go` | Engram state machine governs behaviour transitions | WS-B-5 M-B5/M6/M7; 126 OUV files; OUV-6 admissions | INTACT |
| Registry Behaviour | `internal/registry` gates | Enumeration/scheme gating controls admissible forms | E-ENUM-MEMBERSHIP / wrong-scheme refusals, OUV-3/6 | INTACT (RegistryHub surface = WS-G boundary, not a runtime gap) |
| Authority | `internal/authoritytrust` + `internal/identity` | Attribution gates governance acts | WS-B-3 chain; OUV attribution records | INTACT |
| Evolution | `internal/evolution` + triggers | Requests/adopts knowledge change under governance | OUV-2 EV-1..5; IA-01; FD-RE-EVALUATION records (OUV-6, verified) | INTACT (deep-evolution boundary ECOS-F:9) |
| Identity Attribution | `internal/identity` | Binds acts/records to identity | WS-B-2; OUV attribution | INTACT (trust boundary noted) |
| Provenance | behaviour + exchange extend-never-replace | Preserves lineage through intake | WS-B-5-M5; OUV-4 | INTACT |
| Fidelity | `internal/fidelity` | Gates prevent silent Elided/Substituted drift | OUV-3/4/6 fidelity records | INTACT |
| Semantic Surfaces | `internal/semantic` (8 importers) | Feeds behaviour outcomes; QF cycle | QF-D1..D6; import graph | INTACT |
| Re-evaluation Triggers | `internal/reeval` | Re-opens accepted knowledge under evidence | FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS (OUV-6, verified) | INTACT |
| Descriptor Addressing | `internal/descriptor` (harness-scoped — disclosed P-4) | Resolves record references across chains | RL-1 placement review; accepted chains | INTACT (seam gap OA-G2 AM-4 of record) |

## 3. SR-2 Rows — BROKEN-AT: Influence

| Capability | Structure | Influence | Evidence | Status |
|---|---|---|---|---|
| Discovery / Pathfinder runtime | `internal/discovery` (3 importers) | Execution proven (records surfaced); formation-influence differential absent | FD-DISCOVERY-RESULT-RECORDS (OUV-1, verified); OUV-5 pf-1..4 | **BROKEN-AT: Influence** — no differential showing formation changes because discovery surfaced records |
| Relationship Behaviour | `internal/behaviour/relationship.go` | Records carried and transitioned; influence-on-formation differential absent | FA-RELATIONSHIP estate records (OUV-1, verified); CAN-10; LLM-DARK-D3 | **BROKEN-AT: Influence** — no differential showing relationship semantics change formation/proposal outcomes |

## 4. SR-3 Rows — BROKEN-AT: Evidence (execution-level), Influence indeterminate

Absence Preservation, Certify/Conformance, Lifecycle Services (cmd half), Topology, Stimulus Nominations, Operator Surfaces, Behaviourgen, `platform`, `record`, `contract` — each has Structure INTACT (or tooling-scoped) but no operational-corpus execution record, so the Influence link cannot be assessed from the present record. Status: **BROKEN-AT: Evidence** (dormant; see SA-D2). None is claimed Inert (SA-D3 §3).

## 5. SR-5 Rows — Structure ABSENT

Ontology (no runtime surface in platform of record) and Trust Fabric (not implemented; WS-S scope): **BROKEN-AT: Structure** by design/boundary, hence Not Evaluated rather than Failed.

## 6. Verification Statement

- SR-1: **21/21** rows show all three links INTACT with estate/disposition citations (AC-SA-3 satisfied — none assumed exercised without evidence).
- The two SR-2 rows are the only capability rows where the lens pattern (structure-without-proven-influence) recurs in operational scope; they are named, not buried (AC-SA-4).
- All SR-3/SR-5 rows are registered with explicit broken-link names (AC-SA-5).
