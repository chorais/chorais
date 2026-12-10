# SA-D1 — Capability Substance Matrix

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-02 (Silent, Dormant & Structurally-Only Capability Review — filed verbatim 2026-12-10)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Audit of record:** lattice HEAD `559619a` (Go code identical to `c071e980` for classification purposes: the intervening delta is docs-only — `docs-v1/content-graph.json` → `.gz` and `docs/contracts/implementation-register.md`). Uncommitted working-tree modifications in lattice are disclosed as not-of-record; no G-11 code changes made or relied upon for classification.
**Governance:** G-11 (no implementation changes during evidence execution) and G-12 (no commits/merges/tags as evidence) preserved. This audit is read-only on lattice.

---

## 1. Purpose & Authority Basis

The commission (§1–§2) records the lens finding — **Lens Structure ≠ Lens Influence until proven** — as a programme lesson and directs a capability-substance audit across the Lattice execution plane before any final LRV2 determination and before WS-G activation. The core question, for every major capability:

> Does it exist? Does it execute? Does it influence behaviour? Can that influence be demonstrated?

§4 fixes exactly five classes (exactly one per capability):

| Class | Meaning |
|---|---|
| **SR-1** Fully Exercised | Implemented · Executed · Influential · Proven |
| **SR-2** Structurally Exercised | Implemented · Executed · Influence uncertain |
| **SR-3** Dormant | Implemented · Rarely executed |
| **SR-4** Inert | Implemented · No observable effect |
| **SR-5** Not Evaluated | Outside present scope |

§6 evidence standard: a capability may **not** be classified SR-1 unless **Structure → Influence → Evidence** can ALL be demonstrated.

## 2. Method

1. **Import-graph scan** (Python) over all Go packages in `lattice/` (`internal/`, `cmd/`): importers per package, isolating packages with zero external importers and harness-isolated packages.
2. **Estate-level verification**: grep hits are NOT substance — every "executed" claim below was verified at record level against the OUV estates (`lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2/OUV-*/`), e.g. `fa-collection-001.yaml` (FA-COLLECTION, OUV-1 Phase B fs-estate-baseline), `FA-RELATIONSHIP/*` estate records, `FD-DISCOVERY-RESULT-RECORDS/disc-restart-002.yaml`, `FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS` enumeration (OUV-6 stage-1) — and the confirmed **absence** of `fa-absence*` records anywhere in the operational corpus.
3. **Corpus crosswalk**: RTM-1..6 + CEM-D1..D3 (Tranche-15/LRV), Tranche-15 evidence chain (FV-D1..D10, WS-B-2..B-5, WS-C-2 + D1..D8, WS-D-IV-D1..D6, LLM-V1..V7, LLM-DARK-D1..D5, QF-D1..D6, LLM-A D1..D5), canonical corpus CAN-1..12 (RTM-3) and CAN-L1..L5 (LV-02 disposition §6), CE-D1..D5, LV-D1..D6, OA-D1..D7 + OA-R1.
4. **Blind-spot discipline**: stewardship-model service names (`iceberg`, `synaptic`, `pathfinder`, `synthesis`, `registry`) and `ontology` were checked for runtime code — `iceberg`/`synaptic`/`pathfinder`/`ontology` have **zero** runtime code outside `cmd/lrv/main.go` lens vocabulary; they are lens families / service-families in the stewardship model, not distinct runtime services. They are classified accordingly, not inferred to exist.

## 3. Mandatory Areas — Capability Substance Matrix

Commission §5 mandatory areas (18), with AuthorityTrust split into its two evidenced halves (Authority = WS-B-3 chain; Trust fabric = not implemented, WS-S scope). Columns: Exists (code path) · Executes (corpus) · Influence mechanism · Evidence · Class.

| # | Capability | Exists | Executes | Influence mechanism | Evidence | Class |
|---|---|---|---|---|---|---|
| M1 | Perspective | `internal/perspective`, `internal/generation` (conditioning) | PC-02; CAN-1..9 (EX-SUN, EX-P5, EX-P1..P4, EX-L1..L6); OUV-1..6 | Perspective conditioning alters understanding/proposal/candidate formation | PC-02 differential; S5-R1; OUV estates; LV-02 boundary review | **SR-1** (boundaries: multi-perspective NOT exercised — OA-D7 #3; P-4 harness coupling disclosed, RL-1 disposition §2) |
| M2 | Lens | `internal/lens`, `internal/generation` (lens conditioning) | RL-1..RL-3; LV-02 corpus (46 arms, 684/684); CAN-L1..L5 live | Lens vocabulary → conditioning → understanding/proposal/candidate/governance intake | RL2-D4/D5; LV-02-DISPOSITION-01 §2 (FULLY EXERCISED); UC-1..5 PROVEN | **SR-1** (asymmetries noted in OA-V7 remain documented) |
| M3 | Confidence Families | `internal/understanding` (confidence recording), generation | FV-D5; WS-B-5-M-B5-3; QF-D1..D6 numeric/semantic surfaces; OUV admission records | Confidence family admission/conservation shapes knowledge-status outcomes | FV-D5 chain; QF reports; OUV-1/6 admission evidence | **SR-1** (no dedicated canonical example — CE GAP-1 EX-CONF) |
| M4 | Interpretation Vocabulary | `internal/semantic`, generation vocabulary surfaces | ET-1/PV/GOV/REC/PF classes; live refusals in OUV runs | Vocabulary gates interpretation formation and refusal semantics | Tranche-15 semantic chain; OUV-3/6 refusal evidence | **SR-1** |
| M5 | Knowledge Status | `internal/record`, understanding/status paths | CAN-2 (EX-P5); OUV-1 status transitions | Status (Draft/Known/Belief… ) gates governance and evolution | CAN-2; OUV-1 estates | **SR-1** |
| M6 | Stewardship | `internal/behaviour` (stewardship, estate.go, ladder.go) | OUV-4/5/6 stewardship transitions; 0 orphan transitions | Stewardship assignment/acceptance gates record lifecycle | OUV-4 M1..M10; OUV-5/6 estate records; OA-D1 | **SR-1** (service-family naming gap — CE GAP-5, doc-only) |
| M7 | Exchange | `internal/exchange`, `internal/authoritytrust` integration | OUV-4 M1..M10 (Model-1 boundary) | Cross-service extend-never-replace intake shapes shared estate | OUV-4 estates + reports | **SR-1** (no dedicated canonical example — CE GAP-2 EX-EXCH) |
| M8 | Governance | `internal/governance`, intake/decision paths | GOV-1..7 ×18 runs across OUV-1..6; 0 bypasses | Governance intake/decision gates candidate→accepted transitions | OUV governance records; OA-D1 | **SR-1** |
| M9 | Recovery | store backends (postgres/filesystem), restart chain | OUV-5 R1..R5 restart/recovery chain | Recovery restores estate to validated state; disc/enum verification | OUV-5 run-01 estates; FD-DISCOVERY-RESULT records (OUV-1 Phase B) | **SR-1** |
| M10 | Replay | replay doctrine across generation/conditioning | All corpora replay-verified (RTM-2; LV-02 replay arms) | Replay reproduces understanding under recorded inputs | RTM-2; LV-02 684/684; RL-2/RL-3 replay evidence | **SR-1** |
| M11 | Discovery | `internal/discovery` (3 importers: cmd/lattice, addressing, restart) | OUV-1 Phase B `FD-DISCOVERY-RESULT-RECORDS` (disc-restart-002, disc-repro-002); OUV-5 pf-1..4 (per OA-D1) | Discovery surfaces records; formation-influence differential NOT demonstrated | Verified estate records above | **SR-2** (executed, influence-uncertain — see SA-D3) |
| M12 | Collections | `internal/behaviour/collection.go` (FA-COLLECTION curation; membership-never-a-class-member; ADR-0125) | OUV-1 Phase B `FA-COLLECTION/fa-collection-001.yaml` (Membership Rules: Manual, Lifecycle: Draft); WS-B-4 | Collection membership refusal semantics gate intake (unknown-field refusal arm) | Verified fa-collection-001 record; ADR-0125; WS-B-4 ia06 | **SR-1** |
| M13 | Ontology | **No runtime surface exists in platform of record** (zero code hits anywhere) | Not executed | — | Prose-only mentions in evidence docs | **SR-5** (WS-G documentation naming note — SA-D5 R7) |
| M14 | Engram Behaviour | `internal/behaviour` (machine.go); engram contract | WS-B-5 M-B5/M6/M7 contract chain; 126 OUV estate files; OUV-6 admissions | Engram state machine governs behaviour transitions | WS-B-5 chain; OUV-6 admission records | **SR-1** |
| M15 | Relationship Behaviour | `internal/behaviour/relationship.go` (create/transition/acceptance-move/challenge) | `FA-RELATIONSHIP` estate records (OUV-1 Phase B); CAN-10 (disagreement); LLM-DARK-D3 (conflict handling) | Relationship semantics exist in estate; influence-on-formation differential NOT demonstrated | Verified records above | **SR-2** (see SA-D3) |
| M16 | Registry Behaviour | `internal/registry` (cmd/lattice + addressing + exchange + topology) | Registry gates → `E-ENUM-MEMBERSHIP` / wrong-scheme refusals (OUV-3, OUV-6) | Registry enumeration/gating controls admissible record forms | OUV-3/6 refusal evidence | **SR-1** (RegistryHub *surface* absent — WS-G boundary, not a runtime gap) |
| M17a | Authority | `internal/authoritytrust`, `internal/identity` | WS-B-3 authority/roles/permissions chain; OUV attribution records | Authority attribution gates governance acts | WS-B-3; OUV attribution | **SR-1** |
| M17b | Trust Fabric | **Not implemented** (no trust runtime; OUV-4 ADDENDUM-02 §11 boundary) | Not executed | — | WS-S scope | **SR-5** |
| M18 | Evolution | `internal/evolution`, lifecycle triggers | OUV-2 EV-1..5; IA-01; FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS (OUV-6 stage-1/2, verified) | Evolution requests/adopts knowledge change under governance | OUV-2 estates; OUV-6 re-evaluation records | **SR-1** (boundary: deep evolution doctrine = ECOS-F:9) |

## 4. Surfaced Candidates (commission §5 "and any additional candidate")

| # | Capability | Exists | Executes | Influence | Evidence | Class |
|---|---|---|---|---|---|---|
| S1 | Identity Attribution | `internal/identity` (assertion/operator/understandingevent) | WS-B-2 identity/attribution chain; OUV records carry attribution | Attribution binds acts to identity | WS-B-2; OUV estates | **SR-1** (trust boundary noted) |
| S2 | Provenance | `internal/behaviour` + exchange extend-never-replace | WS-B-5-M5; OUV-4 provenance semantics | Extend-never-replace preserves lineage | WS-B-5-M5; OUV-4 | **SR-1** |
| S3 | Fidelity | `internal/fidelity` (cmd/fidelitycheck + cmd/lattice) | OUV-3/4/6 Elided/Substituted fidelity gates | Fidelity gates prevent silent elision/substitution | OUV fidelity records | **SR-1** |
| S4 | Semantic Surfaces | `internal/semantic` (8 importers) | QF numeric/semantic cycle; behaviour outcomes runtime-active | Semantic interpretation feeds behaviour outcomes | QF-D1..D6; import graph | **SR-1** |
| S5 | Re-evaluation Triggers | `internal/reeval`, `internal/lifecycle` | FD-RE-EVALUATION records (OUV-6, verified) | Triggers re-open accepted knowledge under evidence | OUV-6 stage-1 enumeration + stage-2 fixtures | **SR-1** (reeval package otherwise harness-lifecycle-scoped) |
| S6 | Descriptor Addressing | `internal/descriptor` — **harness-isolated (cmd/lrv only)** | Descriptor addressing used across accepted chains | Addressing resolves record references | RL-1 placement review; disclosed P-4 coupling | **SR-1** (seam gap: OA-G2 AM-4 — runtime placement disclosure of record) |
| S7 | Absence Preservation | `internal/absence` — harness-isolated (cmd/absencecheck) | Tranche-15 LLM-DARK-D2 absence-preservation; **0 `fa-absence` records in any operational corpus** (verified) | Absence semantics implemented; operational-corpus influence unexercised | LLM-DARK-D2; verified corpus absence | **SR-3** (see SA-D2) |
| S8 | Certify / Conformance | `internal/certify` — zero external importers | Earlier-tranche exercises; 0 OUV hits (QF "certify" text is table caption — verified) | Conformance certification not wired into operational path | Import graph; corpus search | **SR-3** |
| S9 | Lifecycle Services | `internal/lifecycle` (cmd/lifecycle); `reeval` partially active | cmd/lifecycle dormant in operational corpora; reeval active via OUV-6 | Lifecycle command surface rarely executed | Import graph; OUV-6 | **SR-3** |
| S10 | Topology | `internal/topology` (cmd/lattice + addressing) | Import-path active; **0 operational evidence** (20 Tranche-15 doc hits only) | Influence unobserved operationally | Import graph; corpus search | **SR-3** |
| S11 | Stimulus Behaviour Nominations | `internal/stimulus` (via understandingevent → formation chain) | WS-B-4 ia06 conformance; thin operational footprint (1–6 per OUV run) | Nominations reach formation chain; depth unexercised | WS-B-4; OUV counts | **SR-3** |
| S12 | Operator Surfaces | `internal/operator` (cmd/lattice only) | 16 OUV files, thin | Operator surface footprint minimal | Import graph; OUV | **SR-3** |
| S13 | Behaviourgen | `internal/behaviourgen` — zero importers | Tranche-14 tooling logs only | Generator tooling, not runtime | Import graph; Tranche-14 logs | **SR-3** |
| S14 | `platform` package | `internal/platform` — zero importers | Not executed in operational corpora | — | Import graph | **SR-3** (exercise-or-document — SA-D5 R5) |
| S15 | `record` package | `internal/record` — zero importers | Not executed in operational corpora | — | Import graph | **SR-3** (same) |
| S16 | `contract` package | `internal/contract` — zero importers | Not executed in operational corpora | — | Import graph | **SR-3** (same) |

## 5. Corpus Rows (commission §3 review scope)

| Artefact | Substance | Class |
|---|---|---|
| Shared Understanding Corpus | RTM-3 CAN-1..12 + CAN-L1..L5; active explanatory estate | **SR-1** |
| Platform Decisions | platform-decisions records of record; referenced by ADR-0125 etc. | **SR-1** |
| Implementation Architecture | Runtime packages above; dormant exceptions listed in §4 | **SR-1** (with SR-3 exceptions disclosed) |
| Runtime Contracts | WS-B-5 engram contract chain; implementation-register contract (docs) | **SR-1** |
| RTM | RTM-1..6 + RTM-LRV2-1..8 materialised and disposition-accepted | **SR-1** |
| CEM | CEM-D1..D3 accepted; CE-D1..D5 CANDIDATE | **SR-1** |
| WS-F | Foundations accepted (Tranche-15) | **SR-1** |
| LRV | LRV corpus + dispositions accepted | **SR-1** |
| LRV2 | OUV-1..6 + RL-1..3 + LV-02 evidence CANDIDATE; assessment package held→active awaiting disposition | **SR-1** (evidence status CANDIDATE noted) |

## 6. Coverage Statement (AC-SA-1, AC-SA-2)

All 18 mandatory areas reviewed and classified (19 rows after the AuthorityTrust split); 16 surfaced candidates reviewed and classified; 9 corpus rows reviewed. **Every capability classified into exactly one class; none assumed exercised without evidence** (AC-SA-3). Totals: **SR-1 = 21 capability rows** (+9 corpus rows), **SR-2 = 2**, **SR-3 = 10**, **SR-4 = 0**, **SR-5 = 2**. Registers and influence verification follow in SA-D2, SA-D3, SA-D4; the final report is SA-D6.
