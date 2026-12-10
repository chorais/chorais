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

---

# SA-D2 — Dormant Capability Register (SR-3)

**Programme:** ECOS-F:16 (Tranche-16) · **Workstream:** T16-W2 (LRV2)
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-02 §4 (SR-3: Implemented · Rarely Executed)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10 · lattice HEAD `559619a` · G-11/G-12 preserved

---

## 1. Register

Ten capabilities classify **SR-3 Dormant**: implemented in the platform of record (or retained as first-class harness surfaces), rarely executed, with no disqualifying evidence-of-absence across ALL corpora — earlier tranches exercised several of them, which is precisely why none is classified SR-4.

| # | Capability | Implementation of record | Last exercised | Operational-corpus footprint | Dormancy character |
|---|---|---|---|---|---|
| D1 | **Absence Preservation** | `internal/absence` (harness-isolated: `cmd/absencecheck`) | Tranche-15 LLM-DARK-D2 (absence-preservation, 6,963 corpus hits) | **0 `fa-absence*` records anywhere in OUV-1..6 estates** (verified); the 90 "absence" OUV hits are prompt-capture text only | Implemented and dark-validated; never carried into operational estate records |
| D2 | **Certify / Conformance** | `internal/certify` (zero external importers) | Earlier-tranche conformance exercises | 0 OUV hits (QF "certify" occurrences are a "discovery outcome" table caption — verified) | Package exists but is not wired into any operational path |
| D3 | **Lifecycle Services** | `internal/lifecycle` (`cmd/lifecycle`); `internal/reeval` partially active | cmd/lifecycle: not in operational corpora; reeval: OUV-6 (active) | Lifecycle command surface dormant; reeval exception recorded (SA-D1 S5) | Command surface dormant while its trigger half is operationally alive |
| D4 | **Topology** | `internal/topology` (imported by cmd/lattice + addressing) | Tranche-15 documentation (20 doc hits) | **0 operational evidence** in any OUV estate | Import-path active but behaviour never observed operationally |
| D5 | **Stimulus Behaviour Nominations** | `internal/stimulus` (via understandingevent → formation chain) | WS-B-4 ia06 conformance | Thin: 1–6 per OUV run | Conformance-proven, operationally shallow |
| D6 | **Operator Surfaces** | `internal/operator` (cmd/lattice only) | 16 OUV files | Thin footprint | Present but minimal operational depth |
| D7 | **Behaviourgen** | `internal/behaviourgen` (zero importers) | Tranche-14 tooling logs | None | Generator tooling, not runtime behaviour |
| D8 | **`platform` package** | `internal/platform` (zero importers) | Not traced in operational corpora | None | Zero-importer package |
| D9 | **`record` package** | `internal/record` (zero importers) | Not traced in operational corpora | None | Zero-importer package |
| D10 | **`contract` package** | `internal/contract` (zero importers) | Not traced in operational corpora | None | Zero-importer package |

## 2. Why None of These Is SR-4 (Inert)

SR-4 requires "implemented · no observable effect" — a claim of inertness. The audit standard applied here is the inverse of the SR-1 standard: without an evidence sweep across **all** corpora (Tranche-12/13/14 estates are NOT under `tests/results/ECOS/ECOS-F/` — only Tranche-14/15/16 are), absence of operational evidence cannot be converted into a claim of no effect. D1, D2, D3, D4, D7, D8, D9, D10 were all exercised or at least present in earlier tranches; therefore they are Dormant, not Inert. **No capability is classified SR-4 in this audit** (see SA-D3 §3 for the full reasoning).

## 3. Key Asymmetry Worth Recording (D1)

The collections/absence asymmetry is the sharpest dormancy finding: both are behaviour-class record families with implemented semantics, but OUV-1 Phase B carries `FA-COLLECTION/fa-collection-001.yaml` (verified: Membership Rules Manual, Lifecycle Draft, ADR-0125 refusal semantics exercised via the unknown-field arm) while **no operational corpus contains a single `fa-absence` record**. Absence preservation remains a Tranche-15 dark-corpus capability. This is a Lens-pattern candidate: structure present, operational influence unexercised.

## 4. Disposition Request

Each register row carries an **exercise-or-document** recommendation (SA-D5 R1..R6): either a targeted operational arm is added to a future OUV-class corpus, or the capability is explicitly documented as harness/tooling-scoped in the implementation register so future audits do not re-derive this classification. The choice between the two is an Authority disposition, not an executor act.

---

# SA-D3 — Structurally-Only Capability Register (SR-2)

**Programme:** ECOS-F:16 (Tranche-16) · **Workstream:** T16-W2 (LRV2)
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-02 §4 (SR-2: Implemented · Executed · Influence uncertain) and §4 (SR-4/SR-5 handling)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10 · lattice HEAD `559619a` · G-11/G-12 preserved

---

## 1. Register — SR-2 (Implemented · Executed · Influence uncertain)

Two mandatory areas execute in the operational corpus but lack the **influence differential** that SR-1 requires (Structure → Influence → Evidence, all three links demonstrated):

| # | Capability | Structure (verified) | Execution (verified) | Missing link | Nearest-pattern analogy |
|---|---|---|---|---|---|
| SO-1 | **Discovery / Pathfinder runtime** | `internal/discovery` (3 importers: cmd/lattice, addressing, restart) | OUV-1 Phase B `FD-DISCOVERY-RESULT-RECORDS` (`disc-restart-002.yaml`, `disc-repro-002.yaml` — verified in fs-estate-baseline); OUV-5 pf-1..4 pathfinder evidence (OA-D1) | No differential demonstrates that **formation** changes because discovery surfaced records — discovery is proven to *execute*, not proven to *influence understanding* | Lens pre-RL-1: structure present, influence undemonstrated |
| SO-2 | **Relationship Behaviour** | `internal/behaviour/relationship.go` (relationshipCreate/Transition/AcceptanceMove/Challenge) | `FA-RELATIONSHIP` estate records in OUV-1 Phase B (`fa-relationship-001.yaml`, `fa-relationship-det-001.yaml`, `fa-relationship-layered-001.yaml` — verified); CAN-10 (disagreement); LLM-DARK-D3 (conflict handling) | No operational differential demonstrates that relationship semantics **change formation or proposal outcomes** — relationships are recorded and carried, influence-on-formation unproven | Lens pre-RL-1 (same shape) |

Neither row is SR-1: the commission's §6 standard forbids "Fully Exercised" without a demonstrated influence link. Neither row is SR-3: both demonstrably execute in operational estates. **SR-2 is exactly right for both.**

## 2. Relationship to CE-D1 / LV-D5

- CE-D1 classified all 11 execution-plane concerns; Discovery sat inside a "Fully Exercised" band at the **execution** layer. This audit's stricter Structure→Influence→Evidence standard re-cuts Discovery and Relationship to SR-2. This is not a contradiction of CE-D1 — it is the lens lesson applied at record level: *executes* is weaker than *influences*.
- LV-D5 gap G-1 (synaptic/discovery lenses had no conflict arms) is related: the LV-02 corpus exercised relationship/discovery *vocabulary* live (CAN-L corpus), which strengthens the vocabulary link but does not by itself supply the formation-influence differential for the runtime capabilities.

## 3. SR-4 (Inert) Handling — None Claimed

**No capability is classified SR-4 in this audit.** Reasoning, per commission §6 discipline: classifying a capability Inert asserts "implemented · no observable effect", which is an evidence-of-absence claim over the entire programme record. The audit's evidence sweep covers Tranche-14/15/16 corpora (`tests/results/ECOS/ECOS-F/` holds only Tranche-14/15/16), the import graph, and the canonical/CEM estates — sufficient to justify SR-3 (Dormant) for the zero-importer packages (`platform`, `record`, `contract`, `behaviourgen`, `certify`) because earlier tranches exercised or retained them, but **not** sufficient to justify asserting global inertness for anything. The honest classification boundary is recorded rather than overstated.

## 4. SR-5 (Not Evaluated) Register

| # | Capability | Basis for SR-5 |
|---|---|---|
| NE-1 | **Ontology** | No runtime surface exists in the platform of record — zero code hits anywhere (verified). Prose-only in evidence documents. Commission §5 lists it as a mandatory area; the honest finding is that there is nothing implemented to evaluate. WS-G documentation naming note raised (SA-D5 R7). |
| NE-2 | **Trust Fabric** | Not implemented. WS-S scope per OUV-4 ADDENDUM-02 §11 boundary of record. The AuthorityTrust mandatory area is therefore split (SA-D1 M17a/M17b): Authority (implemented, WS-B-3 chain) is SR-1; Trust fabric is SR-5. |

## 5. Coverage Statement

All SR-2 candidates are registered with the exact missing link named (AC-SA-4, AC-SA-5). Differentials for SO-1 and SO-2 are recommended (SA-D5 R2, R3); whether to commission them, fold them into a future corpus, or accept the influence-uncertain classification is the Authority's disposition.

---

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

---

# SA-D5 — Coverage Expansion Recommendations

**Programme:** ECOS-F:16 (Tranche-16) · **Workstream:** T16-W2 (LRV2)
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-02 §7 (SA-D5)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10 · lattice HEAD `559619a` · G-11/G-12 preserved

---

## 1. Rules Observed

- Every recommendation is **traceable to evidence** (AC-SA-6): each cites the SA-D1 row and the verified artefacts that motivated it.
- Recommendations are ordered by evidence value. Nothing here is executed in this audit — G-11 forbids implementation during evidence execution; commissioning any of these is an Authority act.

## 2. Recommendations

| # | Recommendation | Traceability | Priority rationale |
|---|---|---|---|
| R1 | **Absence-preservation operational arm**: add a targeted absence arm to a future OUV-class corpus (one `fa-absence` record family through intake, refusal, and replay) or explicitly reclassify absence as harness-scoped in the implementation register | SA-D2 D1; SA-D1 S7; verified 0 `fa-absence` records vs LLM-DARK-D2 dark validation | Sharpest dormancy finding; collections/absence asymmetry is the clearest live instance of the lens pattern |
| R2 | **Discovery formation-influence differential**: same-corpus runs with discovery output present vs absent, holding evidence/perspective/questions constant, demonstrating whether formation changes | SA-D3 SO-1; SA-D4 broken-at Influence; FD-DISCOVERY-RESULT records (OUV-1) | Closes the last Structure→Influence gap in a runtime-active mandatory area |
| R3 | **Relationship formation-influence differential**: operational runs exercising relationship challenge/transition with formation outcomes recorded, vs. baseline without relationship semantics active | SA-D3 SO-2; FA-RELATIONSHIP estate records; CAN-10; LLM-DARK-D3 | Second and last SR-2 row; relationship semantics are central to WS-G service surfaces |
| R4 | **EX-CONF and EX-EXCH canonical examples** (already planned in CE-D2 GAP-1/GAP-2): dedicated canonical examples for Confidence Families and Exchange | CE-D1 partial bands; CE-D2 GAP-1..8; SA-D1 M3/M7 notes | Converts the two remaining doc-layer gaps of the coverage-enrichment programme of record |
| R5 | **Exercise-or-document disposition for zero-importer packages** (`platform`, `record`, `contract`, `behaviourgen`, `certify`): either a minimal exercise arm or an explicit implementation-register entry declaring tooling/reserved status | SA-D2 D2/D7/D8/D9/D10; import graph | Prevents every future substance audit from re-deriving the same classification |
| R6 | **Topology and lifecycle command-surface decision**: either commission a minimal operational arm or record both as non-operational support surfaces | SA-D2 D3/D4; import graph; 0 OUV evidence | Same rationale as R5, for import-active-but-evidence-silent packages |
| R7 | **WS-G documentation naming note**: `ontology` (and the stewardship service-families `iceberg`/`synaptic`/`pathfinder`/`synthesis`) must be documented as service-families/lens-families of the stewardship model — NOT as distinct runtime services — wherever WS-G surfaces name them | SA-D1 M13; verified zero runtime code outside `cmd/lrv/main.go` lens vocabulary; stewardship model of record | Prevents future users/agents from inferring runtime services that do not exist |
| R8 | **Trust fabric stays WS-S**: record Trust fabric as SR-5 by scope boundary (OUV-4 ADDENDUM-02 §11), to be revisited only when WS-S activates | SA-D3 NE-2; SA-D1 M17b | Scope boundary of record; prevents premature evaluation claims |
| R9 | **Perspective boundaries stay on the register**: multi-perspective conditioning remains NOT exercised (OA-D7 #3) and the P-4 descriptor harness coupling remains disclosed (OA-G2 AM-4); both should persist into WS-G planning rather than be silently dropped | SA-D1 M1/S6 notes; OA-D7; RL-1 disposition | Claims-boundary preservation |
| R10 | **Persist this audit's SR-classification into the next coverage cycle**: rerun the substance audit (or fold SR columns into CE-D1) when the LRV2 assessment disposes and again before WS-G activation, so the dormant/structurally-only registers stay live | SA-D1 §6; commission §9/§10 intent | The audit is a snapshot of HEAD `559619a`; it must not ossify |

## 3. Explicitly NOT Recommended Here

- No code changes (G-11).
- No new lens work — LV-02 concluded FULLY EXERCISED; OA-V7 asymmetries remain documented of record.
- No reclassification pressure on SR-1 rows: their evidence stands; nothing in this audit weakens any accepted determination.

---

# SA-D6 — Final Capability Substance Report

**Programme:** ECOS-F:16 (Tranche-16) · **Workstream:** T16-W2 (LRV2)
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-02 (§7 SA-D6; §2 core question; §9 Authority observation; §10 Authority intent)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10 · lattice HEAD `559619a` · G-11/G-12 preserved

---

## 1. Answer to the Commission's Core Question (§2)

> Does it exist? Does it execute? Does it influence behaviour? Can that influence be demonstrated?

For every reviewed capability, answered at record level with verified citations (SA-D1..D4):

- **21 capability rows are SR-1 Fully Exercised** — all four questions answered yes, with Structure→Influence→Evidence each demonstrated (SA-D4 §2).
- **2 capability rows are SR-2 Structurally Exercised** — Discovery/Pathfinder runtime and Relationship Behaviour: they exist, they execute operationally (verified estate records), but the influence-on-formation differential is not demonstrated. These are the **only** live instances of the lens pattern found.
- **10 capability rows are SR-3 Dormant** — implemented, rarely executed, none provable Inert (SA-D2; SA-D3 §3).
- **0 capability rows are SR-4 Inert** — no evidence-of-absence claim made; reasoning recorded (SA-D3 §3).
- **2 areas are SR-5 Not Evaluated** — Ontology (no runtime surface exists in the platform of record) and Trust Fabric (WS-S scope boundary).
- 9 corpus rows reviewed: all substantive of record (SA-D1 §5).

**Every capability classified into exactly one class; no capability assumed exercised without evidence; every gap destinationed or explicitly boundary-recorded.** (AC-SA-1..AC-SA-6; uncategorised-item rule satisfied — 0 uncategorised.)

## 2. Answer to the Authority Observation (§9): How Many More Lens-Pattern Examples Exist?

**One confirmed class, two instances — and nothing silent beyond them.**

The lens finding (Structure ≠ Influence until proven) recurs in exactly two operational-scope capabilities:

1. **Discovery / Pathfinder runtime** (SA-D3 SO-1) — executes (FD-DISCOVERY-RESULT records verified), influence on formation undemonstrated.
2. **Relationship Behaviour** (SA-D3 SO-2) — executes (FA-RELATIONSHIP estate records verified), influence on formation undemonstrated.

The nearest-pattern *dormant* case is **absence preservation** (implemented, dark-validated in Tranche-15 LLM-DARK-D2, zero operational estate records — the collections/absence asymmetry). The remaining dormant rows are tooling/surface dormancy of a different character, not hidden-lens-pattern risk.

Importantly, the audit found **no capability that executes and influences but cannot demonstrate that influence** — i.e., no SR-2 row is unexplainable; both are differentially-testable with modest effort (SA-D5 R2/R3). And no SR-1 classification rests on assumed influence: each is backed by a differential, gate, refusal, or transition chain with estate citations.

## 3. Programme Consequences

- **For the LRV2 assessment (AUTHORITY-ECOS-F-16-LRV2-ASSESSMENT-01, ACTIVE after hold lift):** the audit strengthens the OA-D1..D7 package — no accepted foundation in it is undermined by this audit. The two SR-2 rows and the absence asymmetry should be carried into the operational risk & gap register (OA-D4) as destinationed items rather than blockers, at Authority discretion.
- **For WS-G:** SA-D5 R4/R7 are directly load-bearing: EX-CONF/EX-EXCH canonical examples and the service-family naming note are prerequisites for honest WS-G documentation surfaces. SA-D5 R9 keeps the perspective boundaries visible in WS-G planning.
- **For WS-S:** Trust fabric remains the SR-5 scope boundary of record; nothing in this audit changes WS-S readiness inputs.
- **For future corpora:** R1–R6 give a concrete, evidence-traceable exercise-or-document menu; R10 makes the substance audit a recurring instrument rather than a one-off.

## 4. Claims Boundary (Discipline Preserved)

- This report is **CANDIDATE**. The capability-substance determination, acceptance or disposition of SA-D1..D6, the final LRV2 determination, and WS-G activation are **Authority acts**. The executor does not self-ACCEPT.
- G-11/G-12 preserved: no lattice code changes made or relied upon; no commits/merges/tags; audit of record is lattice HEAD `559619a` with the docs-only delta from `c071e980` disclosed.
- Nothing herein reopens or weakens accepted determinations of record: Lens Behaviour FULLY EXERCISED (LV-02-DISPOSITION-01), UC-1..5 PROVEN, CAN-L1..L5 canonical, RL-1..RL-3 accepted, WS-F/LRV foundations intact.
- Multi-perspective conditioning remains NOT exercised (OA-D7 #3); the P-4 descriptor harness coupling remains disclosed (OA-G2 AM-4); RegistryHub surface and trust fabric remain WS-G/WS-S boundaries respectively.

## 5. Verification Statement

- AC-SA-1: all major runtime capabilities reviewed — 18 mandatory areas (19 rows) + 16 surfaced candidates + 9 corpus rows. ✔
- AC-SA-2: every capability classified into exactly one SR class. ✔
- AC-SA-3: no capability assumed exercised without evidence (SR-1 rows each carry all three links; SA-D4). ✔
- AC-SA-4: every structurally-only capability identified (2, named with the exact missing link). ✔
- AC-SA-5: every dormant capability identified (10, with exercise-or-document destination). ✔
- AC-SA-6: every expansion recommendation traceable to evidence (SA-D5, all 10 cited). ✔

The programme's desired outcome — confidence that **every capability we claim actually matters** — is now evidenced: everything claimed matters and can show it, two executed capabilities have named influence gaps awaiting disposition, and the dormant estate is enumerated rather than hidden.
