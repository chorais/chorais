# ECOS-C Session Log — Registry Unification & Semantic Resolution

**Session ID:** ECOS-C-OPEN-01
**Date of opening:** 2026-10-20
**Mode:** ECOS Evidence-First Governance, Registry Classification, Semantic Resolution Assessment
**Status:** OPENED 2026-10-20 — ACTIVE

---

## 1. Tranche Identity & DECOR Anchor

| Field | Value |
|---|---|
| Tranche | ECOS-C |
| Formal name | Registry Unification & Semantic Resolution |
| Classification | Consolidation tranche — classification-first, evidence-first posture (charter evaluation ruling APPROVED WITH AMENDMENTS C-R1…C-R6, 2026-10-20; authority Q4 unify-first-extend-second posture) |
| Programme | ECOS-ecosystem-expansion (OPEN, opened 2026-10-15) |
| Megatranche/Branch | ECOS |
| Tech lead | figurativelycthulhu |
| Executor | Current Fugue Executor |
| Mode | ECOS Evidence-First Governance, Registry Classification, Semantic Resolution Assessment |
| Location | `.fugue/history/ECOS-ecosystem-expansion/ECOS-C/` |
| Results | `tests/results/ECOS/ECOS-C/` |
| Purpose | Classification-first investigation of the registry estate — determine what authoritative resolution surfaces exist (registry families, registries, resolution paths, canonical entry surfaces), classify each by ownership/authority/execution/resolution separately, define semantic (capability-aware) resolution, determine RegistryHub's definitive-entrypoint status on evidence, anchor the O8 discovery model, and disposition the adopted C-2 provenance remainder — before any consolidation commissioning |
| DECOR anchor | DECOR-ECOS.3 (ECOS-C Tranche Activation) |
| Charter provenance | TIER-1 — `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` (generated at ECOS-B closure 2026-10-19), consumed under the recorded charter-evaluation ruling APPROVED WITH AMENDMENTS (Ask 1, C-R1…C-R6), 2026-10-20; the charter document on disk remains marked DRAFT / NOT APPROVED and is unamended — the ruling is the separate recorded authority act and supersedes the charter's framing where the amendments so provide (C-R1/C-R2) |
| Charter status | APPROVED WITH AMENDMENTS (ruling 2026-10-20); document on disk: DRAFT / NOT APPROVED (unamended) |
| Lineage | ECOS-A → ECOS-B → ECOS-C → ECOS-D/E/F/G/H → ECOS-I (`programme-map.md` §3; recorded frame §4) |
| Predecessor tranche | ECOS-B — Lowering Pipeline Unification (DECOR-ECOS.2) — RATIFIED 2026-10-19 (Tier-6: `ECOS-B/ratification-record.md`, six positions ACCEPTED) and CLOSED 2026-10-19 (`ECOS-B/closure-record.md` §15; verbatim closure grant: `ECOS-B/closure-authority-record.md`; chronology: `ECOS-B/session-log.md` §9–§10) |
| Successor batches | ECOS-D Plugin Formalisation & Architecture — 1st Pass (not opened; deps ECOS-A/B/C) · ECOS-E/F/G/H Provider Expansion (not opened; deps ECOS-D) · ECOS-I Plugin Formalisation — 2nd Pass (not opened; deps ECOS-E/F/G/H) |

## 2. Governance Rulings (recorded at activation, binding)

Ruling IDs confirmed by authority at charter evaluation and the Phase-3 opening interview (2026-10-20): Ask 1 → C-R1…C-R6 (APPROVED WITH AMENDMENTS); Ask 2 → C-R7 (ADOPT WITH RE-SCOPED SUCCESSOR STATUS); Ask 3 → C-R8 (DEFERRED); ruling-ID confirmation + A1/A3 → C-R9. These are the binding activation rulings for ECOS-C.

| # | Ruling | Content |
|---|---|---|
| C-R1 | Classification-first mandate | Registry investigation shall remain classification-first. No consolidation assumption is authorised. No registry unification assumption is authorised. No semantic-resolution implementation assumption is authorised. |
| C-R2 | Primary opening question | The primary opening question is: "What authoritative resolution surfaces exist?" — before "How should they be unified?" |
| C-R3 | Single Resolution lens | The Single Resolution observation shall be treated as interpretive context only. It provides a lens for investigation. It does not constitute an architectural mandate. |
| C-R4 | Classification before implementation | Registry families, registries, resolution paths and canonical entry surfaces shall be classified before any implementation stream is considered. |
| C-R5 | Duplication lessons (ECOS-A/ECOS-B) | Any apparent duplication discovered during ECOS-C shall be tested against the ECOS-A and ECOS-B lessons: Apparent duplication ≠ authority conflict; Multiple paths ≠ multiple pipelines; Multiple compositions ≠ multiple resolutions. |
| C-R6 | Separate classifications | Ownership, authority, execution and resolution shall remain separate classifications throughout the opening investigation. |
| C-R7 | C-2 adoption with re-scoped successor status | The K.5-Q3 envelope-exit provenance remainder is adopted as a successor input. It enters ECOS-C as an eligible follow-on item. It is not commissioned. It may be adopted, deferred, re-scoped, or rejected during ECOS-C. C-2 is the sole implementation-capable item evidenced by ECOS-B — this status grants no implementation authority, creates no work unit, and creates no obligation to implement (authorisation-in-waiting, not present commissioning). |
| C-R8 | FM review deferral | The combined FM-M1/FM-M2/FM-M3 review is deferred to post-ECOS-C review. FM-M1, FM-M2 and FM-M3 all remain in trial status. No ratification occurs now. No withdrawal occurs now. No version alignment occurs now. The register §B17/B18 review mechanism remains unchanged. |
| C-R9 | P-S re-adoption | P-S4–P-S8 are RE-ADOPTED for ECOS-C. The ECOS-B re-adoption expired with ECOS-B closure and is renewed independently for ECOS-C. |

## 3. Entry Preconditions Disposition

Charter §9 preconditions (TIER-1 `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md`) plus the standing P-S re-adoption matter. No non-MET state was converted to MET; each resolution below carries its verbatim A3 authority decision (§5).

| # | Precondition | State | Evidence / Resolution |
|---|---|---|---|
| 1 | ECOS programme OPEN | MET | `programme-charter.md` §13 (opened 2026-10-15) |
| 2 | Dependency Batch N closed | MET | HITL-3 Batch N CLOSED (inherited ECOS-A dependency; ECOS-A opened on it; tranche-map lineage) |
| 3 | Dependency ECOS-A closed | MET | `ECOS-A/closure-record.md` §1 (CLOSED 2026-10-19); `ECOS-A/ratification-record.md` (Tier-6); tranche map `[✓] ECOS-A` |
| 4 | Dependency ECOS-B closed | MET | `ECOS-B/closure-record.md` §15 (CLOSED 2026-10-19); `ECOS-B/ratification-record.md` (Tier-6, six positions ACCEPTED); tranche map `[✓] ECOS-B` |
| 5 | ECOS-C charter evaluation performed by authority | PENDING-DECISION → resolved | A3 verbatim: "Precondition #5 Resolved by this charter ruling" — APPROVED WITH AMENDMENTS (C-R1…C-R6), 2026-10-20 |
| 6 | ECOS-C opening authority granted verbatim | PENDING-DECISION → resolved | A3 verbatim: "Precondition #6 Resolved by A2 opening authority" — A2 verbatim grant (§5 below) |
| 7 | Combined FM-M1/FM-M2/FM-M3 review conducted (register §B17/B18) | PENDING-DECISION → resolved by authority deferral | A3 verbatim: "Precondition #7 Deferred by authority decision above" — C-R8: review deferred to post-ECOS-C closure; all three amendments remain trial status. **Recorded as resolved-by-authority-deferral — never converted to MET.** The review timing recorded in the inter-tranche state ("precedes or accompanies ECOS-C opening per authority scheduling") is superseded by this recorded authority scheduling decision; the §B17/B18 mechanism itself is unchanged. |
| 8 | Debt-register consumption at charter evaluation | PENDING-DECISION → resolved | A3 verbatim: "Precondition #8 Resolved through debt-register consumption recorded within DECOR activation artefacts" — consumption recorded in `DECOR.md` (Programme Alignment → Relevant Programme Constraints; Routed DECOR Items) |
| 9 | P-S4–P-S8 re-adoption for ECOS-C (standing matter) | PENDING-DECISION → resolved | C-R9 + A3 verbatim: "P-S4 – P-S8 RE-ADOPTED FOR ECOS-C … The ECOS-B re-adoption expired with tranche closure and is now renewed independently for ECOS-C." (§5 below) |

## 4. Initial Scope & Non-Goals

**Mandate (verbatim authority basis):**

> "Authority authorises: fugue-tranche-open, ECOS-C, Registry Unification & Semantic Resolution, under the APPROVED WITH AMENDMENTS charter (C-R1…C-R6), and an evidence-first posture." — A2 opening authorisation, 2026-10-20.

> "The charter is approved as the basis for ECOS-C opening, subject to the following binding rulings [C-R1…C-R6]." — Ask 1 charter ruling, 2026-10-20.

> "The primary opening question is: What authoritative resolution surfaces exist? — before How should they be unified?" — C-R2.

**Scope (charter §6 as amended — classification-first; full text in `DECOR.md` §Mandate and Scope):**

1. Registry-family census and classification (evidence-first) — the ECOS-B-ratified census-and-BQ pattern applied to the registry estate before any consolidation commissioning.
2. Single-resolution-model consolidation — only where evidence shows consolidation is required (C-R1: no assumption authorised).
3. Semantic (capability-aware) resolution definition (O3 clause).
4. RegistryHub definitive-entrypoint determination — evidence decides; not assumed (Authority Context 3).
5. Canonical registry layer scoping — blueprints, providers, capabilities, extensions (O3 clause).
6. O8 discovery-model anchoring (authority Q3).
7. C-2 disposition (C-R7 — eligible follow-on item; not commissioned; recorded decision, never a default).

**Non-goals (charter §7, binding; full text in `DECOR.md`):** P-5 upgrade chain and P-8 minor-chord expander (DX Programme) · P-6 versioning stubs (ECOS-E; observe the boundary, do not absorb) · `chord/lowering/inheritance_sanity.py` retirement (standing successor input; no retirement/archive/code-modification authority exists; RET-1 preservation doctrine if ever elected) · XM8 reconciliation and programme-close work (programme-close owned; no tranche-level refreeze) · distributed substrate / mesh / Sutarti / provider-path formalisation · `_diag_golden.py` (programme-level discretion) · ECOS-D routed items (§A1 CLI Mode B; S7 stale pin) · HITL-4 concerns · plugin architecture formalisation (ECOS-D territory, O4) · standing pauses (nothing lifted as a side-effect of any work) · no hidden compatibility architecture (AO-5: assimilation, not adaptation; no compatibility shims; no secondary authoritative resolution paths).

**Protected-area expectations (authority Q9 clarification, verbatim substance):** Yes — ECOS-C is expected to generate, amend, consolidate, retire, or otherwise evolve protected-area artefacts where evidence supports such evolution (ADRs, architecture documents, design documents, registry-family design records, semantic-resolution artefacts, MemAriad diagrams, registry interaction maps, resolution-flow documentation). Protected-area writes remain **evidence-driven and approval-gated**; **ECOS-C opening authorises none of those writes**. Investigation precedes design; design precedes authority decision; authority decision precedes protected-area modification. Documentation organisation follows architectural categories where appropriate (`docs/design/registry/`, `docs/design/resolution/`, `docs/design/semantic-authority/`, `docs/design/provider-model/`). ADRs remain evidence-informed records of decisions already reached, not mechanisms for creating evidence.

## 5. Opening Record

**A1 — standing-pause lifts (verbatim):**

> "No standing pauses are lifted by ECOS-C opening.
>
> ADR-RX-01 remains in force.
>
> Cluster execution/activation/unfencing authority remains ungranted.
>
> P-R2 remains expired unexercised.
>
> O-R10 remains binding.
>
> XM8 discipline unchanged (programme-close owned).
>
> DP-7 boundary unchanged.
>
> HITL-3 five-fixture corpus unchanged.
>
> P-S4–P-S8 re-adopted for ECOS-C."

**A2 — opening authorisation (verbatim):**

> "Authority authorises: fugue-tranche-open, ECOS-C, Registry Unification & Semantic Resolution, under the APPROVED WITH AMENDMENTS charter (C-R1…C-R6), and an evidence-first posture."

**A3 — per-precondition decisions (verbatim):**

> #5: "Precondition #5 Resolved by this charter ruling."

> #6: "Precondition #6 Resolved by A2 opening authority."

> #7: "Precondition #7 Deferred by authority decision above."

> #8: "Precondition #8 Resolved through debt-register consumption recorded within DECOR activation artefacts."

> P-S4–P-S8: "RE-ADOPTED FOR ECOS-C. The ECOS-B re-adoption expired with tranche closure and is now renewed independently for ECOS-C." (C-R9)

**DECOR anchor:** DECOR-ECOS.3 (ECOS-C Tranche Activation) — `DECOR.md` in this directory.

**Standing pauses carried forward (nothing lifted, per A1):** "No ADR-RX-01 implementation" (IN FORCE — `HITL-3/Batch-M/session-log.md` §39) · post-closure cluster execution/activation/unfencing require separate recorded authority (P-S1/P-S2 expired with Batch P) · P-R2 expired unexercised · O-R10 consensus-before-arbitration binding · XM8 freeze discipline (frozen digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`; re-freeze programme-close owned — no tranche-level refreeze) · DP-7 boundary unchanged · HITL-3 five-fixture corpus unchanged · federated six-peer shape and frozen API surface · certified-surface authority requirement · deterministic-path byte-identity · protected-area rules (opening authorises no docs/ or ADR writes) · **P-S4–P-S8 RE-ADOPTED for ECOS-C (C-R9)**.

**Transition confidence:** 75 (MEDIUM) — signal-derived: Tier-1 charter consumed (APPROVED WITH AMENDMENTS) +15; explicit predecessor closure + ratification evidence +15; verbatim authority grants complete (A1, A2, A3 ×5) +10; all entry preconditions MET or resolved by verbatim A3 grants/decisions (precondition #7 resolved by recorded authority deferral, C-R8 — an authority decision, not an unresolved state) +15; consistent lineage (charter ↔ ECOS-B rulings ↔ tranche map) +10; startup state agrees with repository signals +10. Negative signals: none detected. Lawfulness independent of score (Governance Core decoupling rule).

**Charter evaluation record (Ask 1–4 disposition, verbatim intent):** Ask 1 APPROVED WITH AMENDMENTS (C-R1…C-R6 binding) · Ask 2 ADOPT WITH RE-SCOPED SUCCESSOR STATUS (C-R7) · Ask 3 DEFERRED TO POST-ECOS-C REVIEW (C-R8) · Ask 4 CONFIRMED (DECOR-ECOS.3; records/session-log/results locations; personnel; mode "ECOS Evidence-First Governance, Registry Classification, Semantic Resolution Assessment") · P-S4–P-S8 RE-ADOPTED (C-R9).

**FM trial records (C-R8 — all three amendments remain trial status):**

- **FM-M1 (Executive Summary Layer):** `TRANCHE_OPEN_SUMMARY.md` created in this directory at opening (informational, non-authoritative — the authoritative records remain this session log, DECOR, ADRs, and authority records). The ECOS-B B-R6 observation (add a plain-language "What This Means In Practice" section) remains recorded in `.fugue/history/governance/FM-M1_M2_TRIAL_EVIDENCE.md` Entry 1 and is **not applied** as a template change pending the post-ECOS-C review.
- **FM-M2 (Canonical Work Item Identifiers):** all newly commissioned ECOS-C work uses canonical `ECOS-C:<id>[:<variant>]` identifiers with friendly names; legacy-style aliases may be used parenthetically if helpful.
- **FM-M3 (Authority Context Capture) — first live trial EXECUTED at this opening (Phase 3A, 2026-10-20):** non-empty authority context captured; recorded below under Authority Context. Recording posture per the FM-M3 rules: context creates no scope, no work units, no authority, no evidence amendment, no DECOR amendment, no charter obligation — unless later converted through normal governance processes. This capture is trial evidence for the post-ECOS-C combined FM review (C-R8).

### Authority Context (FM-M3 — first live trial, captured 2026-10-20)

Recorded under **Authority Context only** — informational, non-authoritative. Captured verbatim-in-substance from the authority response; creates no scope, no authority, no work units, and no mandate unless later adopted through normal governance.

**Context 1 — Single Resolution Is More Important Than Single Registry.** The tranche title contains "Registry Unification", but ECOS-C must not assume multiple registries = fragmentation, in the same way ECOS-B learned multiple paths ≠ multiple pipelines. The strategic concern is not how many registries exist but how many authoritative resolution models exist. Multiple registries, multiple resolution paths, and multiple ownership domains may legitimately exist. What would concern authority is evidence of competing authoritative resolution. ECOS-C should therefore investigate resolution authority before investigating consolidation.

**Context 2 — Composition Matters More Than Structure.** A potential anti-pattern is evaluating architecture solely through static topology. The future ECOS estate is expected to contain multiple provider domains, engine families, composition layers, and consumer systems (potential examples: Chorais, Sutarti, provider ecosystems, future engine superclass families, memory/persistence systems, knowledge systems, flow systems). The question is not how many components exist but how those components resolve into authoritative behaviour. ECOS-C should evaluate compositions, resolution chains, and authority boundaries rather than registry counts.

**Context 3 — RegistryHub Is Important Because It Resolves.** Assumptions not to be made: that RegistryHub is important because it is large, central, or owns everything. The interesting question is whether RegistryHub represents authoritative resolution. If the evidence supports that conclusion, RegistryHub's significance emerges naturally; if it does not, that fact is equally valuable. ECOS-C should not start from the assumption that RegistryHub is the answer — it should determine whether it is.

**Context 4 — Provider Expansion Is Already Influencing Interpretation.** ECOS-E (Provider Expansion: Cognition & Memory), ECOS-F (Knowledge & Content) and ECOS-G (Data & Flow) exist downstream. ECOS-C should be cautious about treating future provider domains as evidence of present fragmentation. Some separation may simply be intended ownership, intended evolution, or intended expansion rather than evidence of duplication.

**Context 5 — ADRs Must Follow Evidence.** Investigation → Evidence → Interpretation → Authority decision → ADR must remain the ordering. A registry ADR should be the consequence of classification findings; it should never become the objective of classification.

**Context 6 — The Anti-Pattern To Watch For.** The one anti-pattern for ECOS-C: assuming that semantic overlap implies required consolidation. The existence of two registries, two lookup mechanisms, two ownership domains, or two entry paths does not automatically indicate a problem. ECOS-C should distinguish duplication, specialisation, composition, and resolution as separate concepts. The ECOS-A and ECOS-B lessons remain active throughout the tranche.

**Context 7 — Registries Exist To Enable Resolution, Not Storage.** The core purpose of registries is not storage or inventory alone. Registries exist to support lookup, resolution, capability discovery, capability execution, runtime activation, and lifecycle management across local, distributed and networked environments. ECOS-C should be cautious about evaluating registries solely through structural characteristics (registry count, ownership, location, implementation) — these may only be symptoms of deeper resolution requirements. Instead, investigate the capabilities registries provide to the wider ecosystem: lookup and resolution; capability discovery; runtime execution routing; lazy loading; instantiation; caching; eviction; namespace protection; ownership separation; trust-boundary enforcement; replay support; restart support; hash-based identity; capability provenance.

**Separation Is A Feature, Not Automatically A Problem.** Registry separation may exist to support independent development cycles, plugin ecosystems, provider ecosystems, workspace customisation, security boundaries, and operational isolation, and should not automatically be interpreted as fragmentation. A likely example: Workspace → Plugins → Standard Library → Core Platform, where precedence rules and trust boundaries are deliberate architectural behaviour rather than duplication.

**Trust And Resolution Matter More Than Registry Count.** The important architectural question may not be how many registries exist but how authoritative resolution occurs across multiple trust domains. User workspace, plugin registry, provider registry, standard library, and core platform may all legitimately coexist if resolution precedence is deterministic and authoritative.

**Namespace And Identity Considerations.** ECOS-C should consider whether registries participate in namespace ownership, namespace isolation, capability identity, hashing, versioning, replay, deterministic restart, and resolution provenance, because those concerns may explain architectural choices that otherwise look like duplication.

**Relationship To Single Resolution.** This context strengthens, rather than replaces, the Single Resolution observation. The strategic goal is not One Registry but Authoritative Resolution across lookup, discovery, execution, loading, caching, trust, namespace and lifecycle concerns. Multiple registries may therefore be completely valid if they participate in one coherent resolution model.

**Authority's closing observation (verbatim substance):** ECOS-C is where the programme moves from "What registries exist?" to "What responsibilities does a registry architecture actually own?" — a distinction likely to drive both ECOS-C and the shape of ECOS-D/E/F/G. What is being investigated is less a registry inventory and more a trust-precedence-resolution model.

**Proposed ECOS-C Authority Context (authority-proposed framing, recorded as context):**

- *Registry lifecycle responsibilities* — a registry should not be viewed primarily as storage; it exists to provide authoritative runtime resolution services throughout the capability lifecycle. Potential lifecycle responsibilities: Registration; Discovery; Lookup; Resolution; Instantiation; Activation; Execution Routing; Caching; Eviction; Persistence; Recovery; Replay; Version Selection; Namespace Enforcement; Trust-Boundary Enforcement; Ownership Separation; Provenance Recording. The purpose of ECOS-C is therefore not simply to determine how many registries exist but: which lifecycle responsibilities exist; which registry surfaces own them; how authoritative resolution flows between them; where the trust and precedence boundaries sit.
- *Registry trust and precedence model* — a likely resolution model: Workspace Layer → Plugin Layer → Provider Layer → Standard Library Layer → Core Platform Layer, where each layer may add, extend, override, shadow, or constrain capabilities provided by lower layers. Workspace, plugin, provider, standard library, and core runtime may all legitimately contain entries for the same conceptual capability. The critical architectural property is deterministic precedence — not registry count.
- *Lifecycle ownership model* — different registry surfaces may exist because they own different stages of capability lifecycle: Workspace owns user-specific registrations; Plugins own extension registrations; Providers own service registrations; Standard Library owns product-supported registrations; Core Runtime owns runtime-authoritative registrations. This separation may be intentional architecture rather than fragmentation.
- *Resolution lifecycle* — the actual runtime lifecycle ECOS-C may eventually discover: Capability Registration → Capability Discovery → Capability Lookup → Trust Evaluation → Namespace Resolution → Version Resolution → Instantiation → Execution Routing → Caching → Persistence → Restart / Replay. Many distinct registries can participate in that lifecycle while still producing one authoritative resolution model — aligning directly with the Single Resolution observation.
- *Implications for future tranches (interpretive, non-mandating)* — ECOS-D likely concerns plugin architecture, provider contracts, registration surfaces, registration authority rather than simple plugin mechanics; ECOS-E naturally aligns with persistence, memory, recovery, replay, version selection, long-lived identity (where the P-6/Abyss material now appears to belong); ECOS-F likely concerns knowledge discovery, content registration, knowledge resolution, knowledge namespaces; ECOS-G likely concerns flow registration, data movement, routing, execution-path resolution.

**Potential ADR-seeding observation (explicitly recorded as Authority Context):**

> "Registry architecture should be investigated through lifecycle responsibilities, trust boundaries, precedence rules, namespace ownership, and authoritative resolution behaviour. Multiple registries may exist. Multiple ownership domains may exist. Multiple development cycles may exist. The strategic concern is whether all resolution ultimately follows one coherent and authoritative resolution model. ECOS-C should therefore classify resolution responsibilities before considering registry consolidation."

**Authority Context Summary (verbatim):** "ECOS-C should optimise for Single Resolution, not Single Registry." The objective is not to discover the minimum number of registries. The objective is to understand whether authoritative semantic resolution occurs through a coherent, evidence-backed resolution model, regardless of how many supporting structures participate in that process.

## 6. Work Unit Log

### ECOS-C:1 — Registry-Family Census & Authority Classification

```text
Commissioned:   2026-10-20 — authority instruction: "Commence ECOS-C:1"
Canonical ID:   ECOS-C:1 (FM-M2)
Friendly name:  Registry-Family Census & Authority Classification
Record:         ECOS-C-1-REGISTRY-FAMILY-CENSUS.md (this directory)
Status:         COMPLETE
Mode:           ECOS Evidence-First Governance, Registry Classification,
                Semantic Resolution Assessment
Executor:       Current Fugue Executor
```

**Scope executed (read-only census; C-R1 classification-first):** registry-family inventory and classification per charter §10 R-1, answering C-R2 ("What authoritative resolution surfaces exist?") with C-R4/C-R6 discipline (ownership / authority / execution / resolution as separate columns). No consolidation, unification, or semantic-resolution implementation assumption recorded or recommended.

**Execution summary:**

1. Class inventory paginated across `chorais/chorais/**/*.py` (5 pages) + targeted per-category greps; core reads: `execution/hub.py` L190–330, `execution/discovery.py` (builder/discover/distributed-fence/overlay machinery), `registry_precedence_overlay_contract.py`, `precedence_engine.py`, `base_registry.py`, legacy `execution/registry.py` head, `chord/stdlib/loader.py` class inventory.
2. Census families recorded (work-unit record §F1–F11): hub composition layer; 11-registry category family (9 BaseCategoryRegistry + Governor/Ingress protocol-conforming); precedence authority (`RegistryPrecedenceLayer` six-layer canonical hierarchy, `PrecedenceArbitrationEngine` X.8.6.5); X.6/X.7 canonical contract layer; workspace/manifest ingestion machinery; chord-domain stdlib resolution authority (`StdlibRegistry` + deterministic load-order/namespace-protection family); legacy deprecated-by-contract engine path (live wiring + official shim); CLI surfaces (6 production hub wirings located); extra-taxonomy registries (governance/ops/natos/distributed-schema domains); distributed/federation surfaces (fenced + contract-only, non-goal territory); documentary contracts (`docs/registry-contract.md` §1–5, `docs/design/registry/registry-protected-core-vs-overrideable-surfaces.md`).
3. Status classification: EXECUTED (hub family, category registries, precedence engine, ingestion, chord stdlib authority, legacy path, CLI, extra-taxonomy), FENCED (distributed scena-manifest ingestion — intentional, suite-tested `runtime.discovery.unsupported_mode`), CONTRACT-ONLY (X.6 Protocol family, distributed conflict/sync/consistency machinery). **No registry-family surface found dormant-by-neglect; nothing retired.**
4. C-R2 answer recorded with KNOWN/INFERRED/UNKNOWN labels; three UNKNOWNs logged (U-C1-1 legacy-vs-hub usage share; U-C1-2 plugin-category entry-point instances; U-C1-3 X.6 Protocol concrete implementations). Hub-as-authoritative-composition recorded as INFERRED with basis; definitive designation left to exit expectation (c).
5. Routed-away estates flagged, not absorbed: P-5/P-8 → DX; P-6 + natos/distributed `VersionRegistry` surfaces → ECOS-E boundary; Sutarti projection → non-goal; XM8 unchanged. C-2 remainder untouched (C-R7).
6. C-R5 tests applied to duplication findings: dual `RegistryCategory` site (boundary adapter = self-contained shadow-mode, deliberate cycle-breaking, L1–5); hub plural categories vs singular entry taxonomy (deliberate); precedence contract vs chord load-order machinery (complementary layers, not competing authorities).

**Constraints honored:** no code/test/docs/ADR writes; no work commissioned beyond ECOS-C:1; suite untouched (static survey); FM-M2 canonical identifier used; C-R8 trial posture for FM amendments; no version-header alignment.

**Evidence:** `ECOS-C-1-REGISTRY-FAMILY-CENSUS.md` §4–§9 (all claims carry `<path> <locator>`); consistency verification table §9 all PASS.

*(The adopted C-2 successor input (C-R7) remains an eligible follow-on item, not commissioned. No further work unit is requested by the census; next commissioning decision rests with authority.)*

---

### ECOS-C:1:A — Resolution Authority & Termination Analysis

```text
Commissioned:   2026-10-20 — authority instruction (post-ECOS-C:1 evidence):
                "In the light of the ECOS-C:1 evidence commision the following
                ECOS-C:1:A extra work unit" (RA-1…RA-7 + three constraints)
Canonical ID:   ECOS-C:1:A (FM-M2, variant of ECOS-C:1)
Friendly name:  Resolution Authority & Termination Analysis
Record:         ECOS-C-1-A-RESOLUTION-AUTHORITY-TERMINATION-ANALYSIS.md (this directory)
Status:         COMPLETE
Mode:           ECOS Evidence-First Governance, Registry Classification,
                Semantic Resolution Assessment
Executor:       Current Fugue Executor
```

**Scope executed (read-only analysis; C-R1 classification-first):** answers authority questions RA-1…RA-7 on resolution begin / terminate / decide / precedence / trust / RegistryHub-mediation / competition, from ECOS-C:1 census evidence plus targeted locator-level reads. Authority constraints honored verbatim: **no consolidation recommendation; no implementation recommendation; no RegistryHub designation** — RA-6 answered as factual mediation coverage only; exit expectations (b)/(c) engaged as evidence questions, determinations left to authority at tranche level.

**Execution summary:**

1. **RA-1 (begin) — KNOWN:** runtime capability resolution begins at hub accessors funnelling into `get_entry` (`execution/hub.py` L377–417: canonicalize → `get_registry` → `registry.get_entry` → `_assert_entry_valid` → X.8.2 evaluators → X.9 hooks); documentary begin is the §4.1 six-form reference grammar bound to CLI `--persona`/`--cluster` (`docs/registry-contract.md` §6.1 L219–227). Evidenced non-hub begins: legacy engine factory (`execution/factory.py` L21–43), CLI stdlib-primary load (`cli/registry_loader.py` L161–178), `_CliScenaRegistry` → `EffectiveIRBuilder` (`cli/runtime_cli.py` L230–234), chord stdlib load (`chord/stdlib/loader.py` L1764).
2. **RA-2 (terminate) — KNOWN:** two-level success termination — `RegistryEntry` (metadata, post-evaluators/hooks) and adapter instance via `_unwrap_adapter` (`hub.py` L1767–1847); typed failure terminations (`ProviderNotFoundError` family, `EvaluatorPipelineBlockedError` L337–358, `PermissionError` family from X.9 hooks L419–463/L450–560, `PrecedenceError` on ambiguity `canonical_registry_contract.py` L643–653). No silent fallback termination located in the hub chain.
3. **RA-3 (decides) — KNOWN:** layered decision chain — category-registry existence → X.8.2 evaluator signals (severity INFO/WARN/ERROR/BLOCK, domains X7G/X7S/X7P/X7F/X7CP/X7R, `evaluators/contract.py` L22–52) → `PrecedenceArbitrationEngine` (X.8.6.5; `_CATEGORY_RANK` governance>security>precedence>federation>performance>diagnostic>compatibility) arbitrating **inside the get_entry pipeline** (`runtime_evaluator_invocation.py` L1397–1401 → L1894–1910, block-on-conflict at all five invocation sites) → X.9 hook gates → accessor unwrap. No single-point decision authority evidenced. Intra-pipeline evaluator ordering beyond arbitration-last recorded as unknown U-C1A-1.
4. **RA-4 (precedence) — KNOWN:** `_enforce_entry_precedence` (`hub.py` L516–526) blocks non-authoritative precedence_policy; five arbitration block-on-conflict sites; deterministic six-layer `RegistryPrecedenceLayer` contract (`registry_precedence_overlay_contract.py` L17–25, L46–63) with static-over-discovered builder rule (`discovery.py` L854–856, L2113); documentary §4.2 forbids caller tie-breaking — 4-layer coarse statement vs 6-layer contract enum recorded as same-direction granularity difference (C-R5 discipline, not a conflict); chord load-order/shadowing separate (`chord/stdlib/loader.py` L379–451).
5. **RA-5 (trust) — KNOWN:** two enforcement theatres — loader/discovery boundary (`discovery_security_gate.py`: no-throw metadata attach, hooks prepared for X.8, L7–11/L538–542; defaults shim→GUEST L808–818, stdlib→TRUSTED L831–841, plugin→AUTHORIZED shadow-accepted L855–865) and runtime retrieval (`_enforce_entry_federation` `hub.py` L556–560; X.8.3 stage in 8-stage `RegistryVerificationStage`, `registry_security_gate_contract.py` L44–54); chord namespace reservation separate (`chord/stdlib/loader.py` L391–420).
6. **RA-6 (hub mediation) — KNOWN, factual answer no:** RegistryHub mediates the evidenced runtime capability-resolution composition (hydration/persona/scena/replay/envelope accessors), but four evidenced surfaces resolve outside hub accessors — legacy engine backend path (deprecated-by-contract, official shim `execution/compat/provider_registry_shim.py` L113+/L145–149), chord stdlib domain (`StdlibRegistry`/`StandardLibrary`, `namespace.Name@version`), CLI `RegistryLoader.load()` primary stdlib path (hub supplementary/fallback, L161–189), and `_CliScenaRegistry` → `EffectiveIRBuilder` (consumer confirmed `cli/runtime_cli.py` L230–234). Governance-profile resolver (`runtime/governance_profile_resolver.py` L161) classified domain-peripheral, excluded from coverage count. **No designation made; exit expectation (c) rests with authority.**
7. **RA-7 (competition) — KNOWN, negative evidence (bounded):** no competing authoritative resolution path evidenced. All apparent multiples tested under C-R5 and resolved as governed: legacy deprecation-with-shim (AO-5 assimilation), chord-stdlib↔hub documented handoff, single authoritative derivation chain chord→runtime (`runtime/scena_persona_builder.py` L92–106, S7 posture). Confidence bounded by U-C1A-2 (documented hub→stdlib actor fallback evidenced at docstring level only — `cli/cognition_integration.py` L108–120; negative grep `stdlib scope|fallback.*stdlib` across `chorais/chorais/runtime/*.py`: no matches) and carried census unknown U-C1-1.
8. **Handoff boundaries recorded (§5 of record):** HB-1 chord-stdlib↔hub actor fallback (docstring-level, U-C1A-2); HB-2 legacy-shim↔hub coercion (`coerce_runtime_registry_hub` L365–369, block on conflict); HB-3 CLI loader↔hub supplementary composition (L161–189).
9. **Unknowns:** U-C1A-1 (intra-pipeline evaluator ordering beyond arbitration-last); U-C1A-2 (runtime enforcement site of documented stdlib fallback); U-C1-1 carried from census.

**Constraints honored:** authority directive constraints verbatim (no consolidation recommendation; no implementation recommendation; no RegistryHub designation); C-R1…C-R9 as for ECOS-C:1; read-only (no code/test/docs/ADR writes); suite untouched (static survey); FM-M2 canonical identifier `ECOS-C:1:A` used; C-R8 trial posture; no version-header alignment; routed-away estates flagged, never absorbed (OBS-6).

**Evidence:** `ECOS-C-1-A-RESOLUTION-AUTHORITY-TERMINATION-ANALYSIS.md` §4–§8 (all claims carry `<path> <locator>`); consistency verification table §8 all PASS.

*(RA-6 is answered as mediation coverage only; exit expectation (c) designation, exit expectation (b) tranche-level determination, and any consequent commissioning decision rest with authority.)*

---

### ECOS-C:1:B — Resolution Convergence & RegistryHub Participation Assessment

```text
Commissioned:   2026-10-20 — authority directive draft (verbatim in this §):
                "ECOS-C:1:B — Resolution Convergence & RegistryHub Participation
                Assessment" (core question + RC-1…RC-7 + non-goals §4 +
                deliverables D1–D5 + success condition §6)
Canonical ID:   ECOS-C:1:B (FM-M2, variant of ECOS-C:1)
Friendly name:  Resolution Convergence & RegistryHub Participation Assessment
Predecessors:   ECOS-C:1 (census) · ECOS-C:1:A (resolution authority & termination)
Record:         ECOS-C-1-B-RESOLUTION-CONVERGENCE-REGISTRYHUB-PARTICIPATION-ASSESSMENT.md (this directory)
Status:         COMPLETE
Mode:           ECOS Evidence-First Governance, Registry Classification,
                Semantic Resolution Assessment
Executor:       Current Fugue Executor
```

**Scope executed (read-only classification; C-R1 classification-first):** investigates how and where evidenced resolution paths converge, whether a single authoritative resolution model exists, and what role RegistryHub evidences — core question: "Can multiple registry-entry and capability-resolution paths participate in one authoritative resolution model, and if so, where does authoritative resolution become binding?" Directive non-goals honored verbatim: no consolidation recommendation; no RegistryHub adoption/replacement recommendation; no ADR created/amended; no implementation/refactoring commissioned; C-2 untouched; no new registry or plugin architecture defined; ECOS-D/ECOS-E concerns not absorbed.

**Execution summary:**

1. **RC-1 (entry census, existence only) — KNOWN:** twelve entry surfaces enumerated (E1–E12): hub typed accessors + generic `get_entry` (11 internal funnel sites, `execution/hub.py` L1781–L2434); 8 category-registry `get`/`get_entry` overrides (exact+semver-variant, `KeyError`; `registry/base_registry.py` L192–246); CLI `RegistryLoader.load()` stdlib-primary + hub-supplementary extraction (L161–195); chord stdlib `Name@version` resolution; legacy engine path (sole production `get_backend` consumer `execution/node_executor.py` L88; `ExecutionEngineFactory` located at `execution/factory.py` L15+); scena-facing paths (`_resolve_scena` full-pipeline first, direct category access subordinate metadata-only L419–433; envelope `_safe_get_entry`); hydration; replay; CLI effective-IR; build-time ingestion; governance-profile resolver (domain-peripheral). Grep census closed: 27 `get_entry` sites all accounted (3 pages); 4 `get_backend` sites all accounted.
2. **RC-2 (convergence) — KNOWN, outcome class Combination:** evidenced convergence layers — (C1) hub `get_entry` pipeline for all hub-side paths; (C2) **governed coercion terminating in `RuntimeRegistryHub` construction** for legacy surfaces (`coerce_runtime_registry_hub`: X.7.4 security gate → precedence arbitration with `security_trust_level="guest"` and `RuntimeError` unless DOMINANT → governance projection `legacy_compatibility_posture`; `execution/compat/provider_registry_shim.py` L330–457); (C3) CLI extraction composition consuming both stdlib and hub; (C4) chord stdlib evidences **handoff, not structural convergence** (docstring-level, U-C1A-2 carried). Every evidenced meeting point is gated (pipeline / coercion governance / registration guards); the one ungated composition act is CLI extraction, whose entries bind later at registration/lookup. D1 convergence map recorded (§4.2 of record).
3. **RC-3 (responsibility distribution) — KNOWN, one UNKNOWN:** twelve lifecycle responsibilities (discovery, lookup, trust, precedence, namespace, version selection, instantiation, execution routing, caching, replay, recovery, provenance) classified with owner/authority/execution/resolution held distinct (C-R6). No single surface owns all twelve. Recovery is thinnest-evidenced: `RegistryProvenance.restart_chain` (`execution/canonical_registry_contract.py` L156), `RestartEventChain` replay contracts (`cli/runtime_cli.py` L748), assimilated recovery-action vocabulary with one authority (`runtime/admissibility.py` L672–673, ECOS-A WU-3D D3) — depth beyond these UNKNOWN (U-C1B-1). Version selection evidenced at semver variant cross-registration + X.6.2 compatibility contract; provenance at X.6.1 + registration identity hash. ScenaRegistry lifecycle machinery (`promote_scena`/`_transition`/`persist_to_store`) recorded as existence evidence with persistence flagged to the ECOS-E boundary, not absorbed.
4. **RC-4 (model assessment) — KNOWN, descriptive:** **partially shared model** — hub-mediated runtime capability resolution is one shared model (one pipeline, one arbitration engine, one hook set, one unwrap); chord stdlib participates via governed handoff (structurally separate); legacy estate participates via governed coercion into hub form. Competing models not evidenced — reinforced by coercion entering at GUEST trust with block-on-conflict arbitration. D4 recorded.
5. **RC-5 (RegistryHub classification) — KNOWN, classification only:** on evidence, **composite responsibility** — category-registry composition + resolution-enforcement pipeline host + X.9 choke point + termination/unwrap + convergence target. Explicitly NOT classified as registry-of-registries (no meta-registration semantics located) or discovery surface (discovery is build-time loader machinery). No designation, no promotion, no architectural recommendation. D3 recorded.
6. **RC-6 (binding point) — KNOWN, classification no selection:** binding is a **layered combination** — registration-time guards + identity hash (`registry/base_registry.py` L134–158, L189–190); evaluator/arbitration gates; **X.9 enforcement-hook set as the last retrieval-time rejection-capable gate** in the hub pipeline (`execution/hub.py` L419–463); arbitration as the binding gate at the coercion boundary (`RuntimeError` unless DOMINANT, shim L406–411). CLI extraction is composition, not binding.
7. **RC-7 (Single Resolution assessment, C-R3 lens, descriptive not normative):** evidenced structure = multiple entrypoints → shared canonical contracts (X.6.1/X.6.2/identity hash) → shared trust model (two theatres; chord separate-with-handoff) → shared precedence model (six-layer contract + one engine; chord domain-local) → shared pipeline (legacy coerced into hub form) → deterministic typed outcome. Alternative structures (competing models) not evidenced. Exit (b)/(c) tranche-level determinations remain authority's. D5 ADR-seeding observations recorded as observations only (trust boundaries, precedence, namespace ownership, lifecycle responsibilities, convergence behaviour — no recommendations).
8. **Locator audit:** path-verification find corrected four imprecise locators in the 1:A record + mirrored census/session-log citations (`runtime/node_executor.py` → `execution/node_executor.py`; `execution/execution_engine_factory.py` → `execution/factory.py`; `runtime/runtime_replay.py` → `execution/runtime_replay.py`; `compat/provider_registry_shim.py` → `execution/compat/provider_registry_shim.py`). Findings unchanged — locator precision only; residual grep clean.
9. **Unknowns:** U-C1B-1 (recovery-lifecycle depth beyond provenance/replay contracts + assimilated vocabulary); U-C1A-1, U-C1A-2, U-C1-1 carried.

**Constraints honored:** directive non-goals verbatim (see scope line); C-R1…C-R9; read-only (no code/test/docs/ADR writes); suite untouched (static survey); FM-M2 canonical identifier `ECOS-C:1:B` used; C-R8 trial posture; no version-header alignment; routed-away estates flagged, never absorbed (P-5/P-8 → DX; P-6 + persistence → ECOS-E; Sutarti/distributed/mesh/chaos non-goals; XM8 unchanged).

**Evidence:** `ECOS-C-1-B-RESOLUTION-CONVERGENCE-REGISTRYHUB-PARTICIPATION-ASSESSMENT.md` §4–§8 (all claims carry `<path> <locator>`); success-condition check §6 (four directive questions answered, zero recommendations); consistency verification §8 all PASS.

*(RC-5 classification and RC-6 binding-point classification are evidence determinations only; exit expectations (b)/(c), any RegistryHub designation, and any consequent commissioning decision rest with authority.)*

---

### ECOS-C:2 — Semantic Resolution Model Assessment

```text
Commissioned:   2026-10-20 — authority directive (verbatim in this §):
                "ECOS-C:2 — Semantic Resolution Model Assessment" (core
                question + SR-1…SR-8 + non-goals §4 + deliverables D1–D6 +
                success condition §6 + strategic position §7 "meaning must
                precede designation")
Canonical ID:   ECOS-C:2 (FM-M2)
Friendly name:  Semantic Resolution Model Assessment
Predecessors:   ECOS-C:1 (census) · ECOS-C:1:A (resolution authority & termination) ·
                ECOS-C:1:B (resolution convergence & RegistryHub participation)
Record:         ECOS-C-2-SEMANTIC-RESOLUTION-MODEL-ASSESSMENT.md (this directory)
Status:         COMPLETE
Mode:           ECOS Evidence-First Governance, Registry Classification,
                Semantic Resolution Assessment
Executor:       Current Fugue Executor
```

**Scope executed (read-only classification; C-R1 classification-first):** determines what information participates in capability-aware resolution and how that information influences authoritative resolution outcomes — core question: "What information participates in capability-aware resolution and how does that information influence authoritative resolution outcomes?" Directive non-goals honored verbatim: no new semantic-resolution system designed; no consolidation recommendation; no RegistryHub adoption/replacement recommendation; no plugin/provider architecture designed; no ADR created/amended; no implementation commissioned; C-2 provenance work untouched (C-R7); no new registry contracts; no protected-area modifications.

**Execution summary:**

1. **SR-1 (lookup vs semantic resolution) — KNOWN, outcome class Hybrid:** the substrate is identity-then-validate (exact + semver-variant lookup, `KeyError` on miss, no gates at category level — `registry/base_registry.py` L192–246); semantic appropriateness is layered above lookup (X.8.2 evaluators + X.9 hooks in the `get_entry` pipeline) plus domain-distributed selection machinery (persona binding selection, provider named-phase chain, admissibility fallback). Capability-*ranking at lookup time* not located at any lookup surface (U-C2-1).
2. **SR-2 (resolution inputs census, D1) — KNOWN:** fifteen input families (I1–I15) with producer/owner/consumer/significance held distinct (C-R6): capability metadata models (10 classes); seven canonical metadata domains enforced at registration across 10 registries; `compatibility_contract` / `replay_sealing_contract`; trust level; precedence inputs; governance posture + allow-lists; `required_tool_capabilities` (IR compatibility); provider envelope allowed-sets; nine `RuntimeContext.selected_*` surfaces; registry provider policy (forced/allowed/aliases); annotation + scena defaults; seven persona/IR/distributed capability sources; routing-graph semantic fields; namespace + version identity.
3. **SR-3 (capability-aware behaviour, observed only) — KNOWN:** 35 `capabilities` implementation sites (grep closed, 2 pages) with `capabilities(name)` a first-class `RuntimeRegistry` protocol verb; persona deterministic capability resolution with explicit `"selection_profile": "deterministic.lexical"` (`persona/capability_resolution.py` L450–453) and per-invocation binding precedence (explicit > kind.target > first resolved); provider selection chain with named phases registry > annotation > scena > lexicographic (`runtime/orchestration_surface.py` L8817–8830); admissibility deterministic first-allowed fallback + nine capability checks + `ProviderSelectionRecord` audit. Dual-shape capability declaration observed (`providers/adapter.py` L52 → `ProviderBackendCapabilities` vs `runtime/runtime_classes.py` L645 → `list[str]`) — recorded, not evaluated. Persona/admissibility/provider-selection domain evidence only — not generalized to the hub.
4. **SR-4 (semantic decision authorities, D2) — KNOWN:** all five roles evidenced with distinct populations — Producer (registration paths, backend declarations, policy configs, authoring sources, envelope builder); Carrier (`RegistryEntry.metadata_extensions` + hub transport, `EvaluatorMetadata`, routing graph + bindings, `RuntimeContext`, IR surfaces); Interpreter (six canonical evaluators in fixed order `governance → security → precedence → federation → compatibility → replay_sealing` — `execution/evaluators/pipeline.py` L54–61; persona engine; admissibility engine; orchestration chain); Arbitrator (PrecedenceEvaluator single-winner; block-on-conflict arbitration; first-allowed fallback; selection-phase chain; persona edge-precedence walk); Enforcer (registration guards + invariants + mandatory domains; evaluator BLOCK; X.9 hooks as last rejection-capable gate; coercion `RuntimeError`; governance allow-lists; persona semantic enforcement). Surfaces hold multiple roles; no surface holds all five exclusively.
5. **SR-5 (trust/precedence/semantics) — KNOWN:** trust, precedence, governance, and security are enforcement layers consuming semantic inputs; version compatibility and namespace are semantic inputs with enforcement backings (invariant-checked namespace set; `PrecedenceRule` layers; X.6.2 levels). None is a semantic *source* of capability-appropriateness.
6. **SR-6 (lifecycle mapping, D3) — KNOWN:** 17-stage Authority Context lifecycle classified — influenced by registration, version selection, namespace enforcement, trust enforcement, provenance recording; supported by lookup, caching, ownership separation; preceded by discovery; followed by instantiation, execution routing, replay. Activation and eviction not located registry-side (U-C2-2); persistence at the ECOS-E boundary (P-6, not absorbed); recovery depth carried (U-C1B-1).
7. **SR-7 (information flow, D4) — KNOWN:** five producer families → enrichment (canonical domains, trust attach, aliases, lineage digest) → interpretation (evaluators + three domain selection machineries) → enforcement (guards, BLOCK, arbitration, hooks) → typed termination + audit records. No ungated semantic path located between enrichment and enforcement for hub-mediated resolution; CLI extraction composition binds later at registration/lookup (1:B C3).
8. **SR-8 (O3 posture, D6) — classification only, Partly Evidenced:** capability-aware behaviour evidenced in persona (deterministic.lexical), provider-selection (named phases), admissibility (fallback + nine checks), and evaluator compatibility gating; NOT evidenced: capability-ranked lookup at lookup time and a single hub-wide semantic-selection mechanism. Exit-(d) artefact layer: `tests/results/ECOS/ECOS-C/` exists and is empty at survey (read-only unit, suite untouched) — exit-(d) satisfaction is authority's tranche-level determination.
9. **Unknowns:** U-C2-1 (capability-ranked lookup — none located), U-C2-2 (activation/eviction lifecycle depth), U-C2-3 (`required_tool_capabilities` consumer set — single consumer located), U-C2-4 (exit-(d) artefact population); carried U-C1B-1, U-C1A-2, U-C1-1. **U-C1A-1 CLOSED** — `execution/evaluators/pipeline.py` L54–61 answers it (`CANONICAL_EVALUATOR_ORDER`); closure recorded in the ECOS-C:2 record §7.

**Constraints honored:** directive non-goals verbatim (see scope line); C-R1…C-R9; read-only (no code/test/docs/ADR writes); suite untouched (static survey — nothing executed); FM-M2 canonical identifier `ECOS-C:2` used; C-R8 trial posture; no version-header alignment; routed-away estates flagged, never absorbed (P-5/P-8 → DX; P-6 + persistence → ECOS-E; Sutarti/distributed/mesh/chaos non-goals; XM8 unchanged).

**Evidence:** `ECOS-C-2-SEMANTIC-RESOLUTION-MODEL-ASSESSMENT.md` §4–§8 (all claims carry `<path> <locator>`); deliverables index §5 (D1–D6); success-condition check §6 (six directive questions answered, zero recommendations); consistency verification §8 all PASS.

*(SR-8 posture classification is an evidence determination only; exit expectation (d), any O3/RegistryHub designation, and any consequent commissioning decision rest with authority — meaning must precede designation.)*

---

### ECOS-C:3 — Trait Resolution & Identity Freeze Assessment

```text
Commissioned:   2026-10-20 — authority directive (verbatim in this §):
                "ECOS-C:3 — Trait Resolution & Identity Freeze Assessment"
                (core question + TR-1…TR-10 + non-goals §5 + deliverables
                D1–D7 + success condition §7 + strategic position §8)
Canonical ID:   ECOS-C:3 (FM-M2)
Friendly name:  Trait Resolution & Identity Freeze Assessment
Predecessors:   ECOS-C:1 (census) · ECOS-C:1:A (resolution authority & termination) ·
                ECOS-C:1:B (resolution convergence & RegistryHub participation) ·
                ECOS-C:2 (semantic resolution model)
Record:         ECOS-C-3-TRAIT-RESOLUTION-IDENTITY-FREEZE-ASSESSMENT.md (this directory)
Status:         COMPLETE
Mode:           ECOS Evidence-First Governance, Registry Classification,
                Semantic Resolution Assessment
Executor:       Current Fugue Executor
```

**Scope executed (read-only classification; C-R1 classification-first):** determines whether resources can be selected by traits and capabilities rather than explicit identity while preserving determinism, replay, auditability, and governance — core question: "Can semantic trait-based resolution and deterministic identity-based execution coexist within a single authoritative resolution model?" Directive §5 non-goals honored verbatim: no trait-resolution engine designed; no query language created; no RegistryHub/CLI enhancements designed; no dependency language created; no plugin contracts designed; no governance syntax designed; no ADR created/amended; no implementation commissioned; C-2 provenance work untouched (C-R7); no architecture recommendations; RegistryHub neither declared authoritative nor non-authoritative.

**Execution summary:**

1. **TR-1/TR-2 (candidate + identity-only surface censuses, D1) — KNOWN:** trait-participation candidates evidenced across the eleven category registries (providers, memory, clusters, personas-hybrid, safety, pipes, pipe_chains, governors, ingress, workspace, plugin-provided); knowledge-source surfaces absent (ECOS-F boundary, U-C3-1). Identity-oriented surfaces evidenced: scenas by run_id (ADR-0058), chord stdlib by `namespace.Name@version`, scena stage graph by identity-keyed `depends_on` with `SCENA_STAGE_REFERENCE_UNKNOWN` validation (`runtime/scena_executor.py` L562–566), hub accessors by name, chains by name. Personas classify hybrid (identity root + trait-derived capability set).
2. **TR-3 (trait inventory, D1) — KNOWN:** thirteen trait families T1–T13 with source/owner/consumer/usage held distinct (C-R6): capabilities (10 classes/35 sites), trust, version, governance posture, resource limits, floor security classes, compatibility, namespace ownership, lifecycle state, security properties, provenance, federation posture, ordering/precedence. Resource-limit traits exist in `SafetyPostureCanonical` form (`maximum_retry_limit=3`, `maximum_memory_MB=0` unlimited, context visibility, replay restriction, forbidden sets — `runtime/orchestration_surface.py` L14701–14715, constructed from governance metadata L15143–15153); capacity/`pool_size`-form traits absent (grep zero matches, U-C3-4).
3. **TR-4 (trait resolution evidence, D2) — KNOWN:** five evidenced selection families — persona deterministic.lexical binding; provider named-phase chain (registry > annotation > scena > lexicographic with allow/deny narrowing); admissibility first-allowed fallback + nine capability checks; six-evaluator gates; `_pipe_caps` execution-time streaming check — plus operator-level `registry query` trait-shaped filters. Observed behaviour only; bounded by U-C2-1 (no lookup-time capability ranking located).
4. **TR-5 (identity freeze model, D3) — KNOWN, headline:** the freeze chain exists end-to-end — `provider_selection` frozen twelve-field bundle incl. candidates/phase/`tie_break: "lexicographic"` (`runtime/orchestration_surface.py` L8967–8982) inside outer bundle `{deterministic: True, canonical_hash, trace_hash, replay_hash}` (L8984–8999); `ChorusProviderInvocationCanonical` "Deterministic C.17" re-freeze + `invocation_hash` (L2546–2575), consumed by the retry profile (L11460–11462); frozen `RuntimeAuditRecord` with nine-field `ProviderSelectionRecord` and deterministic `execution_id` = uuid5(scena_id|effective_ir_hash), GRE-01 (`runtime/admissibility.py` L224–234, L290–300, L2304–2308); replay rebuilds `RuntimeContext` with **all `selected_*` UNSET** and re-derives selections deterministically, verified via `ReplayEquivalenceReport` + `governance_outcome_from_replay` (threshold 0.85, concurrency drift → reject_or_escalate) (`runtime/replay_harness.py` L518–531, L534–562); persona `lineage_digest` sha256 + explicit `"selection_profile": "deterministic.lexical"` (`persona/capability_resolution.py` L15–16, L80–94, L450–453). Recorded model: freeze selection evidence + execution hashes; re-derive on replay; verify equivalence (X7R theatre).
5. **TR-6 (governance participation, D4) — KNOWN, combination:** governance operates as selection criteria (envelope allowed-sets first-allowed space; registry/annotation allow-deny narrowing; persona edge capability aggregation; `floor_security_classes`) AND validation/enforcement criteria (nine capability checks; six canonical evaluator gates; X.9 hooks; forbidden sets/ceilings/coercion). Requirement, constraint, allow-list, deny-list, trust, and compatibility forms already in use — observed, no governance syntax designed.
6. **TR-7 (RegistryHub participation, D5) — KNOWN, census closed this session:** hub definition census completed — 100 definitions across five grep pages (offsets 0–80, `execution/hub.py`); classification: **trait carrier + trait consumer + trait-dependent enforcer**; trait selector/arbitrator/resolver **not evidenced** — no traits→identity verb in any of the 100 definitions; `RuntimeRegistry` protocol `get`/`list`/`capabilities` identity-keyed (`execution/runtime_registry.py` L9–20); not trait-neutral (enforcement family + `_pipe_caps`). Enumeration exists (`categories()`, `list_registries()`, `list_entries`) but all access verbs are identity-keyed. No designation made.
7. **TR-8 (CLI/operator model, D2) — KNOWN:** `registry query` exists with trait-shaped filters (pattern/--regex, `--namespace`, `--type`, `--version`, `--governance`, `--provenance` — `cli/main.py` L638–675), plus `registry inspect` (L598–608), `check-consistency` (L630–636), `distributed-inspect` (non-goal boundary evidence only), `cognition inspect` ("registry surfaces cognition resolves against" — `cli/cognition_integration.py` L892–896). Asymmetry recorded (observation, not evaluation): operator discovery is trait-shaped; the runtime protocol is identity-keyed with trait validation downstream.
8. **TR-9 (plugin dependency classification, D6) — KNOWN (Python surfaces) / UNKNOWN (chord grammar):** identity forms (`Name@version`, typed accessors, stage `depends_on` stage-IDs), trait forms (`capability_id`, `required_capabilities`, `required_tool_capabilities`, `floor_security_classes`, `ceiling_capabilities_forbidden`), hybrid form (`CapabilityIdentity` = capability_id + capability_version + family_id + namespace + source — `persona/capability_resolution.py` L63–68); no `depends:`-style grammar in Python surfaces (only identity-keyed `depends_on`); chord-file grammar unsurveyed (U-C3-2); `pool_size`-form capacity requirements absent. No dependency language created.
9. **TR-10 (Single Resolution compatibility, D7) — KNOWN, descriptive (C-R3):** evidenced trait selection feeds the shared trust/precedence/pipeline and terminates in the same freeze/audit chain as identity-based execution; **the freeze chain is the existing coexistence mechanism**; no competing authoritative resolution path located (negative finding). Descriptive classification only — no architectural mandate.
10. **Unknowns:** new U-C3-1 (knowledge-source candidates — none located, ECOS-F downstream), U-C3-2 (chord-file dependency grammar unsurveyed), U-C3-3 (`registry query` production usage share), U-C3-4 (capacity/pool traits absent); carried U-C2-1, U-C1B-1, U-C1A-2, U-C1-1, U-C2-2/3/4. **Hub-definition census tail (1:B E1 remainder) CLOSED** — 100 defs reviewed across five pages, no traits→identity verb; closure recorded in the ECOS-C:3 record §7.

**Constraints honored:** directive §5 non-goals verbatim (see scope line); C-R1…C-R9; read-only (no code/test/docs/ADR writes); suite untouched (static survey — nothing executed); FM-M2 canonical identifier `ECOS-C:3` used; C-R8 trial posture; no version-header alignment; RegistryHub neither declared authoritative nor non-authoritative; routed-away estates flagged, never absorbed (knowledge sources → ECOS-F; persistence/lifecycle → ECOS-E per P-6; P-5/P-8 → DX; Sutarti/distributed/mesh non-goals; XM8 unchanged).

**Evidence:** `ECOS-C-3-TRAIT-RESOLUTION-IDENTITY-FREEZE-ASSESSMENT.md` §4–§8 (all claims carry `<path> <locator>`); deliverables index §5 (D1–D7); success-condition check §6 (eight directive questions answered, zero recommendations); consistency verification §8 all PASS.

*(TR-10 Single Resolution assessment is descriptive classification under C-R3; any RegistryHub determination, exit-(d) determination, trait-resolution design or commissioning, and any consequent governance act rest with authority — classification precedes designation.)*

---

### ECOS-C:4 — RegistryHub Role & O3 Responsibility Determination

```text
Commissioned:   2026-10-20 — authority directive (verbatim in this §):
                "ECOS-C:4 — RegistryHub Role & O3 Responsibility Determination"
                (framing "the last major interpretation unit before O3 assessment" +
                core question + RH-1…RH-8 + evidence-matrix requirements +
                deliverables D1–D7 + verification tests VT-1…VT-5 + success
                condition + ECOS-C:5 handoff)
Canonical ID:   ECOS-C:4 (FM-M2)
Friendly name:  RegistryHub Role & O3 Responsibility Determination
Predecessors:   ECOS-C:1 (census) · ECOS-C:1:A (resolution authority & termination) ·
                ECOS-C:1:B (resolution convergence & RegistryHub participation) ·
                ECOS-C:2 (semantic resolution model) ·
                ECOS-C:3 (trait resolution & identity freeze)
Record:         ECOS-C-4-REGISTRYHUB-ROLE-O3-RESPONSIBILITY-DETERMINATION.md (this directory)
Status:         COMPLETE
Mode:           ECOS Evidence-First Governance, Registry Classification,
                Semantic Resolution Assessment (Classification → Interpretation, non-design)
Executor:       Current Fugue Executor
```

**Scope executed (read-only classification→interpretation; C-R1 classification-first):** determines what RegistryHub already is and how its responsibilities map against O3 — core question: "What responsibilities are presently owned, hosted, carried, enforced, or coordinated by RegistryHub, and how do those responsibilities map against O3?" Directive non-goals honored verbatim: no consolidation recommendation; no RegistryHub adoption/replacement/enhancement proposal; no ADR created or amended; no implementation or refactoring commissioned; C-2 provenance work untouched (C-R7); no new registry architecture, plugin architecture, or provider contracts defined (ECOS-D/E boundaries); no trait schema, dependency grammar, or query language defined; O3 decomposed only — no satisfied/partial/unsatisfied determination (VT-5; belongs to ECOS-C:5); no RegistryHub designation or promotion; no sequencing recommendations for ECOS-D…I.

**Execution summary:**

1. **RH-1 (responsibility census, D1) — KNOWN, headline:** 13-row evidence matrix H1–H13 — composition, identity-keyed access, metadata/contract carriage, evaluator-pipeline hosting, X.9 enforcement choke point, precedence participation, pipe execution routing, provenance host, snapshot host, cache/trace coordination, diagnostics, convergence, typed termination; **12 of the directive's 13 candidate classifications evidenced — freeze participation NOT evidenced** (moves to the non-responsibility matrix). Owner/Host/Consumer/Authority held separate in every row (C-R6, VT-3); the single owner/host coincidence (H7 pipe execution) carries its evidence in-row.
2. **RH-2 (non-responsibilities, D2) — KNOWN (absence evidence):** nine families F1–F9 explicitly not evidenced at the hub — no trait selection, no capability ranking, no persona-capability resolution, no provider selection, no dependency arbitration, no requirement matching, no trait-expression evaluation, no selection freeze, no registration hosting (registration-host probe: **zero** `register`/`unregister`/`add_entry`/`ingest` definitions on `execution/hub.py`). Hub role boundary recorded: carry, host evaluation/enforcement, compose, route pipe execution, retain traces/snapshots/provenance, terminate typed — not select, rank, resolve traits, freeze, or host registration.
3. **RH-3 (O3 decomposition, D3) — KNOWN, definitions only:** O3 decomposed into five assessable responsibilities **O3-R1…O3-R5** (registry-family unification; deterministic registry behaviour; semantic capability-aware resolution; RegistryHub definitive-local-entrypoint; canonical registry layer) from charter §3 + completion-model §2; charter §11 criteria (a)–(g) mapped; O8 recorded as a separate linkage note (not folded into O3); every row's assessment status reads "Decomposed — not assessed here" (VT-5).
4. **RH-4 (semantic participation map, D4) — KNOWN:** four semantic domains — **capabilities, traits, constraints, identity** — mapped origin → travel → interpretation → enforcement and held distinct throughout (VT-4): capabilities interpreted by evaluators + domain selection; traits interpreted by trust/precedence/federation/lifecycle evaluators; constraints narrow/gate; identity addresses and freezes.
5. **RH-5 (trait-stage ownership, D5):** trait production, transport, consumption, enforcement, and freezing owned outside the hub — domain engines (persona resolution, provider named-phase chain, admissibility) produce/select; the hub participates only as carrier + enforcement host.
6. **RH-6 (identity-freeze ownership, D5) — KNOWN, headline:** the freeze chain Selection → Freeze → Persistence → Audit → Replay → Recovery is owned entirely outside the hub — orchestration (`_freeze_mapping` L8967–8999; `ChorusProviderInvocationCanonical` L2546–2588), persona (`CapabilityLineage` digest), admissibility engine (frozen `RuntimeAuditRecord`), replay harness (re-derivation with `selected_*` UNSET); the hub's only freeze-chain participation is **in-memory provenance/snapshot hosting within persistence** (H8/H9); durable persistence is registry-level (`scena/registry.py` L376–380 single `persist_to_store` site — ECOS-E/P-6 boundary).
7. **RH-7 (Single Resolution classification, D6) — KNOWN, descriptive (C-R3):** hub classified as **convergence point + composition surface + resolution participant + resolution host + enforcement host + termination surface**; resolution/trust/precedence/identity authority NOT evidenced at the hub (lives in contracts, evaluators, registration guards, freeze domains). No designation, no promotion.
8. **RH-8 (future-tranche dependencies, D7):** ECOS-D/E/F/G/H consumption sets recorded from the tranche map (`.fugue/state/tranche-map.md` L100–123) — classification only, no planning, no sequencing.
9. **Verification tests VT-1…VT-5 — all PASS:** wording audit clean (only "should" occurrences are inside verbatim authority quotes in §3; zero "must"; no design leakage; owner/host/consumer/authority never collapsed; four semantic domains distinct; no O3 posture language anywhere).
10. **Unknowns:** new U-C4-1 (durable persistence of audit records/provenance chains beyond in-memory engine/hub stores — ECOS-E/P-6 boundary), U-C4-2 (population of plugin-injected registries still on the `get_entry` fallback path); carried U-C1-1, U-C1A-2, U-C1B-1, U-C2-1…U-C2-4, U-C3-1, U-C3-2.

**Constraints honored:** directive non-goals verbatim (see scope line); C-R1…C-R9; read-only (no code/test/docs/ADR writes); suite untouched (static survey — nothing executed); FM-M2 canonical identifier `ECOS-C:4` used; C-R8 trial posture; no version-header alignment; RegistryHub neither designated authoritative nor non-authoritative; O3 decomposed only — no posture determination; routed-away estates flagged, never absorbed (plugin architecture → ECOS-D; persistence/memory → ECOS-E per P-6; knowledge sources → ECOS-F; data/flow → ECOS-G; P-5/P-8 → DX; Sutarti/distributed/mesh non-goals; XM8 unchanged).

**Evidence:** `ECOS-C-4-REGISTRYHUB-ROLE-O3-RESPONSIBILITY-DETERMINATION.md` §4–§9 (all claims carry `<path> <locator>`); deliverables index §5 (D1–D7); verification tests §6 (VT-1…VT-5 all PASS); success-condition check §7 (eight directive questions answered, zero recommendations); consistency verification §9 all PASS.

*(RH-7 RegistryHub classification and RH-3 O3 decomposition are evidence-only interpretation: O3 satisfied/partial/unsatisfied determinations belong to ECOS-C:5 per the commissioning directive, any RegistryHub designation or promotion is an authority act, and no recommendation appears in this record — classification precedes designation.)*

---

### ECOS-C:5 — O3 Posture Assessment & Future-Scope Classification

```text
Commissioned:   2026-10-20 — authority directive (verbatim in this §):
                "ECOS-C:5 — O3 Posture Assessment & Future-Scope Classification"
                (purpose "the first formal O3 assessment" + core question
                "Relative to the decomposed O3 model, what is the current
                evidential posture of the estate?" + secondary question +
                O3-R1…O3-R5 + O8-R1 assessment domains + O8 linkage + FS-1…FS-5
                + cognition Special Treatment + deliverables D1–D6 + verification
                tests VT-1…VT-7 + success condition + "This unit determines
                posture. It does not design solutions.")
Canonical ID:   ECOS-C:5 (FM-M2)
Friendly name:  O3 Posture Assessment & Future-Scope Classification
Predecessors:   ECOS-C:1 (census) · ECOS-C:1:A (resolution authority & termination) ·
                ECOS-C:1:B (resolution convergence & RegistryHub participation) ·
                ECOS-C:2 (semantic resolution model) ·
                ECOS-C:3 (trait resolution & identity freeze) ·
                ECOS-C:4 (RegistryHub role & O3 responsibility determination)
Record:         ECOS-C-5-O3-POSTURE-ASSESSMENT-FUTURE-SCOPE-CLASSIFICATION.md (this directory)
Status:         COMPLETE
Mode:           ECOS Evidence-First Governance, Registry Classification,
                Semantic Resolution Assessment (Interpretation & Determination)
Executor:       Current Fugue Executor
```

**Scope executed (read-only interpretation & determination; posture ≠ exit determination):** performs the first formal O3 assessment against the ECOS-C:4 decomposed definitions — core question: "Relative to the decomposed O3 model, what is the current evidential posture of the estate?" — then classifies (never commissions) the future opportunities ECOS-C surfaced. Directive non-goals honored verbatim: no ADR created or amended (VT-2); no registry enhancement proposed (VT-3); no trait schema designed (VT-4); no RegistryHub redesign proposed (VT-5); **no cognition-engine redesign, refactoring proposal, or migration proposal** (VT-6, directive Special Treatment — cognition consumed primarily as evidential and reference layer); no implementation plan created; every future opportunity **classified only** with no recommendation that work be executed (VT-7); O8 assessed **separately from O3**, never folded; **no charter §11 criterion (a)–(g) satisfaction claimed** — criterion determinations remain authority's at tranche level (AC1 pattern).

**Execution summary:**

1. **Posture scale + standing distinction established:** Satisfied / Partially Satisfied / Not Evidenced / Unknown applied to the five ECOS-C:4 decomposed definitions; every determination is an evidential classification feeding authority's criterion determinations — not an exit determination, not an AC1 satisfaction claim, not a closure claim.
2. **O3-R1 registry-family unification — PARTIALLY SATISFIED (KNOWN), headline:** one coherent structure strongly evidenced — one contract layer (F4/I2), one precedence hierarchy contract+code agreeing (F3), one substrate across two domains (F2/F6), one hub composition (F1), no competing authoritative models (RA-7/RC-7) — but family **membership** not total: legacy family live-wired (`execution/factory.py` L37–43), CLI RegistryLoader primary path non-hub (`cli/registry_loader.py` L181–189), four surfaces outside hub accessors (RA-6), usage share unknown (U-C1-1). Residual is convergence-of-membership, not model competition.
3. **O3-R2 deterministic registry behaviour — SATISFIED (KNOWN, evidence-bounded):** all three decomposed-definition components evidenced — typed termination (RA-2; `hub.py` L360–375), identity-then-validate substrate (SR-1; `base_registry.py` L192–246), no silent fallback (every degradation deterministic + recorded: admissibility first-allowed `ProviderSelectionRecord`; plugin fallback carries `BoundaryContext(boundary="runtime_hub_fallback")` `hub.py` L395–417) — plus corroborating machinery spanning precedence contract, X.8.6.5 arbitration, `deterministic.lexical`, lexicographic tie-break, uuid5 execution_id, replay equivalence 0.85, chord load order, CANONICAL_ORDERING. Bounds recorded: activation/eviction unmeasured (U-C2-2), recovery thin (U-C1B-1), usage share unknown (U-C1-1). Criterion (b) "demonstrated" remains authority's determination.
4. **O3-R3 semantic capability-aware resolution — PARTIALLY SATISFIED (KNOWN):** refines predecessor SR-8 ("Partially Evidenced") into formal posture — capability consumption evidenced in persona/provider-selection/admissibility/evaluator domains; capability-ranked lookup at lookup time not located (U-C2-1); no hub-wide selection semantics; exit-(d) artefact layer empty (U-C2-4, state unchanged — read-only session).
5. **O3-R4 RegistryHub definitive-local-entrypoint — PARTIALLY SATISFIED (KNOWN):** de-facto composition evidenced (census §5 INFERRED with stated basis; six CLI wirings; RC-5/RC-7; "single resolver path" anchor language `chorus_executor.py` L14–18); "definitive … entrypoint" framing not fully evidenced (RA-6; RegistryLoader primary non-hub; U-C1-1); census explicitly declined adjudication — criterion (c) is authority-level.
6. **O3-R5 canonical registry layer — PARTIALLY SATISFIED (KNOWN), headline:** providers served (F2), capabilities served as metadata/verbs/contracts (I1/I2), extension mechanism executed (`RegistryProvider` protocol; `registry_providers` entry points; `extra_registries`), contract layer authoritative + mandatory-domain enforced (F4/I2) — but **blueprints have ZERO code referents**: fresh package grep `blueprint` over `chorais/chorais/**/*.py` returns zero matches (this session; corroborated by census F1/F2/F4) → recorded as new unknown **U-C5-1** (authority interpretation: out-of-code concept, synonym, or future artefact class); extension population (U-C1-2) and protocol depth (U-C1-3) unknown.
7. **O8-R1 unified discovery model — PARTIALLY SATISFIED (KNOWN, independent of O3):** discovery surfaces evidenced (registry query/inspect/check-consistency with trait-shaped filters; provider entry-point scans; `capabilities()` verb; workspace overlays; `cognition inspect` L892–898 — real runtime-hub inspection); no unified model across all six O8 domains evidenced; blueprint domain has no referent; extension instances unknown; residual recorded as FS-5 row 19 (Future ECOS Candidate) — classified, not commissioned.
8. **FS-1 cognition boundary (D3) — four distinct classifications held separate:** **Evidence Sources** (primary — persona capability resolution, orchestration chain+freeze, admissibility, replay); **Reference Implementations** (deterministic-selection → identity-freeze → replay-equivalence pattern); **Shared Infrastructure** (cognition CLI consumes the runtime hub `cognition_integration.py` L108–122; traces to `outputs/traces` L89–100); **Future Alignment Targets** (ECOS-E recorded as classification only, nothing absorbed). No redesign, relocation, generalisation, or re-platforming proposal (Special Treatment; VT-6).
9. **FS-2 HITL3-M preservation (D3) — the directive default holds:** every cognition finding classifies as demonstration of capability-modelling patterns; **zero modification candidates**; the two adjacent anomalies (dual-shape capability declaration; dual `RegistryCategory` code sites) are registry-domain facts C-R5-tested, not cognition defects.
10. **FS-3 domain separation (D4) — KNOWN:** capabilities / traits / constraints / identity evidenced as four distinct domains (ECOS-C:4 RH-4/VT-4) and load-bearing in cognition, registry-resolution, governance, and plugin frames; classification only, no architecture proposed.
11. **FS-4 ECOS alignment matrix (D6) — KNOWN:** findings organised by tranche frame — ECOS-D (plugin-injected mechanism, dependency-grammar material, capability advertisement, CLI Mode B), ECOS-E (durable persistence U-C4-1/P-6, activation/eviction U-C2-2, recovery U-C1B-1, capacity traits U-C3-4), ECOS-F (knowledge-source absence U-C3-1; extension mechanism as intake), ECOS-G (pipe routing H7, `_pipe_caps`), plus **ECOS-H added as a tranche-map-evidenced additional row** (`.fugue/state/tranche-map.md` L109–110; directive listed D–G only) — no work migrates, no scope allocated.
12. **FS-5 future-opportunity register (D5) — 20 rows, zero recommendations:** six directive classes — C-2 remainder **Current ECOS** (C-R7 authorisation-in-waiting, DECOR Routed Items row 1); `inheritance_sanity.py` **Future GOV Candidate** (DECOR row 2; RET-1 preserved path `archive/retired/chord/lowering/inheritance_sanity.py` restated); thirteen posture-bounding/alignment unknowns Current ECOS (many aligned ECOS-D/E/F); U-C3-3 **Future RC Candidate**; O8 residual **Future ECOS Candidate**; U-C5-1 **Unknown Future Domain**; P-5/P-8 **Future DX Candidate** (recorded DX routing restated, not re-routed).
13. **Verification tests VT-1…VT-7 — all PASS:** every posture determination evidence-cited (VT-1); no ADR (VT-2); no registry enhancement (VT-3); no trait schema (VT-4); no RegistryHub redesign (VT-5); no cognition redesign/refactor/migration (VT-6); all 20 register rows carry exactly one directive class with zero recommendation predicates (VT-7).
14. **Unknowns:** new **U-C5-1** (blueprint referent — authority interpretation, recorded not resolved); all fifteen carried IDs preserved (U-C1-1/2/3, U-C1A-2, U-C1B-1, U-C2-1/2/3/4, U-C3-1/2/3/4, U-C4-1/2).

**Constraints honored:** directive non-goals verbatim (see scope line — zero designs, ADRs, schemas, RegistryHub enhancements, cognition-engine refactors, or implementation plans); **posture ≠ exit determination** maintained in every §4 answer (charter §11 criteria (a)–(g) and DECOR Exit Expectations remain authority acts); O8 assessed separately, never folded into O3; cognition Special Treatment absolute (FS-1/FS-2 classify and preserve only); C-R1…C-R9 (C-R7: C-2 recorded in DECOR status, not commissioned; C-R8: FM-M2 trial posture, no version-header alignment; C-R9: P-S4–P-S8 re-adopted, none engaged); read-only — no code/test/docs/protected-area writes; suite untouched (nothing executed; `tests/results/ECOS/ECOS-C/` state unchanged); routed-away estates observed as boundary evidence only, never absorbed (plugin → ECOS-D; persistence/memory → ECOS-E per P-6; knowledge → ECOS-F; data/flow → ECOS-G; P-5/P-8 → DX; Sutarti/distributed/mesh non-goals; XM8 unchanged).

**Evidence:** `ECOS-C-5-O3-POSTURE-ASSESSMENT-FUTURE-SCOPE-CLASSIFICATION.md` §4–§9 (every posture determination carries predecessor-record and/or `<path> <locator>` citations); deliverables index §5 (D1–D6); verification tests §6 (VT-1…VT-7 all PASS); success-condition check §7 (seven directive questions answered; explicit zero-design statement); consistency verification §9 all 12 rows PASS.

*(O3 posture determinations are evidential classifications feeding authority's criterion determinations — charter §11 (a)–(g) and DECOR Exit Expectations remain authority acts at tranche level, the blueprint-referent question U-C5-1 rests with authority interpretation, and zero designs, ADRs, schemas, enhancements, refactors, plans, or recommendations appear in this record — posture precedes determination.)*

---

### ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation

```text
Commissioned:   2026-10-20 — authority directive (verbatim in this §):
                "ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR
                Formation" (purpose "transform the accepted evidence base into
                durable architectural artefacts" + required inputs ECOS-C:1–5 +
                AD-ECOS-C-5 + "NO NEW CENSUS WORK. NO REOPENING COMPLETED FINDINGS.
                NO IMPLEMENTATION DISCOVERY." + architectural scope + ADR candidates
                ADR-ECOS-C-01…05 + mutable design documents DESIGN-01…05 + Future
                Alignment Register + special investigation themes + Cognition
                Protection Rule + deliverables D1–D7 + verification tests
                VT-1…VT-7 + success condition + guiding principle "ECOS-C:1 through
                ECOS-C:5 discovered and assessed the estate. ECOS-C:6 documents and
                formalises the architectural foundations revealed by that evidence.
                It is an architecture tranche. It is not an implementation tranche.")
Canonical ID:   ECOS-C:6 (FM-M2)
Friendly name:  Semantic Resolution Foundation Architecture & ADR Formation
Predecessors:   ECOS-C:1 (census) · ECOS-C:1:A (resolution authority & termination) ·
                ECOS-C:1:B (resolution convergence & RegistryHub participation) ·
                ECOS-C:2 (semantic resolution model) ·
                ECOS-C:3 (trait resolution & identity freeze) ·
                ECOS-C:4 (RegistryHub role & O3 responsibility determination) ·
                ECOS-C:5 (O3 posture assessment — ACCEPTED per AD-ECOS-C-5)
Record:         ECOS-C-6-SEMANTIC-RESOLUTION-FOUNDATION-ARCHITECTURE-ADR-FORMATION.md (this directory)
Status:         COMPLETE (artefacts authored; ADR ratification pending authority)
Mode:           Architecture Formation, ADR Production, Design Baseline Creation
Executor:       Current Fugue Executor
```

**Scope executed (protected-area authoring — the first ECOS-C unit permitted to write `docs/adr/` + `docs/design/`):** transforms the AD-accepted ECOS-C:1–5 evidence base into durable architectural artefacts. Directive exclusions honored verbatim: no code implementation; no runtime/refactoring of RegistryHub, cognition, providers, plugins; no behavioural change; no new census work; no reopening of completed findings; no implementation discovery. Cognition Protection Rule absolute in every artefact (HITL3-M = evidence/reference/example source only; zero migration or re-platforming proposals). Rulings C-R1…C-R9; AD-ECOS-C-5 honored throughout (posture restated, never re-assessed; blueprint = Undefined Domain Concept — untouched; criterion determinations untouched).

**Execution summary:**

1. **Numbering allocation:** ADR-0095–0099 verified unused; new-series convention `ADR-NNNN-slug.md` adopted; header format mirrors ADR-0094 (Status/Date/Anchor/Tranche/Related/Consumes + candidate mapping + Filed footer).
2. **ADR-0095 Semantic Resolution Domains** (candidate ADR-ECOS-C-01): four domains formalised — Capability ("What can this thing do?"), Trait ("What properties does this thing possess?"), Constraint ("What requirements are imposed?"), Identity ("What thing was selected?") — with boundary rules (capabilities declare / traits describe / constraints impose / identity addresses-and-freezes), per-role-per-use classification, and the no-collapse rule (any merge/rename/re-scope requires a dedicated ratifying ADR).
3. **ADR-0096 Deterministic Selection & Identity Freeze** (ADR-ECOS-C-02): Selection → Freeze → Audit → Replay → Recovery adopted as the deterministic-selection architecture baseline; stage/owner/artefact table from ECOS-C:4 RH-6; five evidenced freeze requirements (recorded tie-break; canonical identity; `selected_*`-UNSET re-derivation; auditable frozen record; deterministic envelope); RegistryHub owns no stage; durable persistence single site `scena/registry.py` L376–380 (ECOS-E/P-6 boundary, U-C4-1); TR-10 coexistence statement.
4. **ADR-0097 RegistryHub Architectural Role** (ADR-ECOS-C-03): composite resolution substrate classified from the thirteen evidenced responsibilities (H1–H13, key locators in-table) and nine evidenced non-responsibilities (F1–F9); authority distribution preserved (resolution/trust/precedence/identity authority not at the hub — RH-7); **definitive-entrypoint status not settled** (O3-R4 Partially Satisfied; criterion (c) reserved to authority; four outside-accessor surfaces recorded as classified estate facts).
5. **ADR-0098 Semantic Resolution Participation Model** (ADR-ECOS-C-04): 17-stage lifecycle × four-domain participation matrix (classes P/I/E/F/—; activation/eviction rows marked bounded U-C2-2) with per-row evidence; surface role table (Producer/Carrier/Interpreter/Arbitrator/Enforcer); layered binding model — registration guards → evaluator pipeline fixed order → X.9 last rejection-capable gate → typed termination, no single binding authority (RA-1/RC-6); information flow origin → enrichment → interpretation → enforcement → termination (SR-7).
6. **ADR-0099 Common Resolution Vocabulary** (ADR-ECOS-C-05): eleven canonical terms (Discovery, Resolution, Selection, Ranking, Filtering, Freeze, Replay, Capability, Trait, Constraint, Identity) each with evidenced basis and "not" boundary; Ranking recorded as defined-but-unevidenced at lookup time (U-C2-1); binding rules (precedence; extension via own ADRs); **blueprint explicitly excluded** — Undefined Domain Concept per AD-ECOS-C-5, no definition, no synonym mapping.
7. **Mutable design baselines:** DESIGN-01 `registry-semantic-resolution-model.md`, DESIGN-02 `trait-capability-domain-model.md`, DESIGN-03 `identity-freeze-lifecycle.md` (all in the new `docs/design/resolution/` category folder), DESIGN-04 `registryhub-participation-model.md` (existing `docs/design/registry/`), DESIGN-05 `ecos-resolution-alignment-guide.md` (per-tranche consumption ECOS-D/E/F/G/H from RH-8/FS-4 incl. the tranche-map-evidenced ECOS-H row, plus six consumption rules).
8. **Future Alignment Register (D7):** six rows across the five directive classes — `inheritance_sanity.py` retirement (**Future GOV Candidate**); `registry query` usage share U-C3-3 (**Future RC Candidate**); O8 completion residual (**Future ECOS Candidate**); P-5/P-8 (**Future DX Candidate** — recorded routing restated, not re-routed); blueprint referent U-C5-1 and NATOS envelope alignment (**Unassigned** — the latter a directive-theme row, architectural discussion only, no recorded programme classification); Current-ECOS rows left in DECOR/FS-5 with the non-re-routing note; zero commissioning predicates; no cognition re-platform candidates.
9. **Index maintenance:** `docs/adr/README.md` Important Documents extended with ADR-0095–0099 (the 0072–0089 index gap untouched — pre-existing FC-4 debt).
10. **Verification tests VT-1…VT-7 — all PASS:** VT-1 traceability (zero new code probes; every locator inherited from predecessor records or AD-ECOS-C-5 and cited); VT-2/VT-3 wording audits — `should|must` **zero hits** across ADR-0095–0099, all `recommend/consolidate/designate/promote` hits in negation or decision-record context, no implementation/runtime/schema/envelope language; VT-4 domain separation in every artefact; VT-5 cognition protection statements in all eleven artefacts; VT-6 Evidence/Interpretation/Decision sections present in all five ADRs; VT-7 register classes exact with zero commissioning predicates.
11. **Entry posture:** all five ADRs enter as **Proposed — submitted for authority ratification** (ADR-0078 precedent: package produced, ratified separately); design notes await authority acceptance; no self-ratification anywhere.

**Constraints honored:** architecture-not-implementation (directive verbatim); C-R1…C-R9 (C-R1 wording discipline audited; C-R3 Single Resolution as interpretive lens only; C-R7 C-2 remainder untouched in its DECOR status; C-R8 FM-M2 trial posture, no version-header alignment; C-R9 P-S4–P-S8 unengaged); AD-ECOS-C-5 rulings; Cognition Protection Rule (VT-5); no new census, no reopening completed findings; blueprint domain untouched; suite untouched (no code/test writes; nothing executed; `tests/results/ECOS/ECOS-C/` state unchanged).

**Evidence:** `ECOS-C-6-SEMANTIC-RESOLUTION-FOUNDATION-ARCHITECTURE-ADR-FORMATION.md` §4 (deliverables D1–D7 file map + content summaries), §5 (index), §6 (VT-1…VT-7 methods/results), §7 (success-condition check), §9 (consistency verification, 10 rows PASS); artefacts at `docs/adr/ADR-0095-…` … `ADR-0099-…`, `docs/design/resolution/*.md`, `docs/design/registry/registryhub-participation-model.md`, `docs/adr/README.md`.

*(ECOS-C:6 authored architecture; it implemented nothing. The five ADRs enter as Proposed — their ratification, the design baselines' acceptance, and any designation arising from them are authority acts.)*

---

### ECOS-C:6:A — Identity Model Evidence Collection & Architectural Framing

```text
Commissioned:   2026-10-21 — authority directive (verbatim in this §):
                "ECOS-C:6:A — Identity Model Evidence Collection & Architectural
                Framing" (purpose "collect, classify, and frame all evidenced
                identity forms into a coherent architectural understanding";
                primary question "What forms of identity exist in the estate,
                what are they used for, how do they interact, and what
                architectural identity model is evidenced by current behaviour?";
                secondary question "Which identity concepts should become stable
                architectural foundations for future ECOS tranches?";
                "THIS IS NOT A DESIGN EXERCISE. THIS IS NOT AN IMPLEMENTATION
                EXERCISE." + "NO NEW CENSUS WORK. NO IMPLEMENTATION DISCOVERY.
                NO REOPENING COMPLETED FINDINGS." + Identity Domain Rule +
                IM-1…IM-10 + Cognition Protection Clause + special attention
                area "Trait Request ↓ Identity Outcome" + deliverables D1–D7 +
                verification tests VT-1…VT-8 + success condition + guiding
                principle "Identity is no longer treated as a by-product of
                resolution. Identity is treated as a first-class architectural
                domain …")
Canonical ID:   ECOS-C:6:A (substream of ECOS-C:6, FM-M2)
Friendly name:  Identity Model Evidence Collection & Architectural Framing
Predecessors:   ECOS-C:1 (census) · ECOS-C:1:A (resolution authority & termination) ·
                ECOS-C:1:B (resolution convergence & RegistryHub participation) ·
                ECOS-C:2 (semantic resolution model) ·
                ECOS-C:3 (trait resolution & identity freeze) ·
                ECOS-C:4 (RegistryHub role & O3 responsibility determination) ·
                ECOS-C:5 (O3 posture assessment — ACCEPTED per AD-ECOS-C-5) ·
                ECOS-C:6 (foundation architecture — ADR-0095–0099 Proposed) ·
                ADR-0095–0099 (commissioned inputs) + AD-ECOS-C-5
Record:         ECOS-C-6-A-IDENTITY-MODEL-EVIDENCE-COLLECTION-ARCHITECTURAL-FRAMING.md (this directory)
Status:         COMPLETE
Mode:           Evidence Consolidation, Identity Architecture Framing, ADR Support
Executor:       Current Fugue Executor
```

**Scope executed (read-only evidence consolidation & architectural framing; deliverables record-internal; zero code probes, zero protected-area writes):** consolidates every evidenced identity form into one framing record — D1–D7 authored as §-sections of the record (matching the ECOS-C:1–5 pattern), no new ADR filed (mode is ADR Support — framing *for* future ADR refinement), no new census work, no reopening of completed findings.

**Execution summary:**

1. **Consumption:** eight predecessor records + AD-ECOS-C-5 + ADR-0095–0099 (Proposed — consumed as commissioned inputs, never presented as ratified baselines; VT-1 grounding via ECOS-C evidence + AD-ECOS-C-5 + ADR-0058/0059 Accepted); recorded session reads limited to the `invocation_hash` literal-verification grep (confirmed, `ChorusProviderInvocationCanonical.__post_init__`) and the ADR-0059 head read (retention adjacency).
2. **D1 Identity Census (IM-1):** twelve evidenced identity forms F1–F12 — `name@version` entries, `RegistryCategory`, `canonical_hash`/provenance chains, scena `run_id`, `scena_id`+`effective_ir_hash`, `execution_id` (uuid5/GRE-01), frozen selection bundle + nine `selected_*` surfaces, `invocation_hash`/C.17 canonical, `CapabilityIdentity`, `lineage_digest`, provider-selection identity, stage `depends_on` — each with six-way classification (Producer/Owner/Consumer/Authority/Persistence/Scope) held separately per C-R6; all KNOWN with inherited locators.
3. **IM-2 responsibilities:** eleven evidenced identity responsibilities (addressing, resolution substrate, ownership separation, provenance, selection recording, replay, recovery, persistence, governance, federation, discovery).
4. **D3 Responsibility Matrix:** owner/host/consumer/authority separated for each responsibility (C-R6); known negative held — no unified cross-domain correlation surface evidenced.
5. **D2 Lifecycle Model (IM-3):** eight of nine directive stages evidenced with locators (Creation → Transport → Consumption → Freeze → Audit → Persistence → Replay → Recovery); **Retirement recorded NOT EVIDENCED** as an identity-form lifecycle stage — honest absence with ADR-0059 retention adjacency ("without redefining lifecycle semantics") + U-C2-2; no stage invented.
6. **D4 Scope Matrix (IM-4):** twelve forms × eight directive scopes; federation scope owns no form (federation is a consumer — negative held).
7. **D5 Freeze Participation Map (IM-5):** participates-in-freeze / created-by-freeze / survive-replay / survive-recovery all mapped; **identity equality through deterministic re-derivation is the replay criterion** (equivalence threshold 0.85, concurrency drift → `reject_or_escalate`); in-memory hub stores do not survive (U-C4-1); hub snapshots ≠ freeze (ECOS-C:4 F8).
8. **D6 Interaction Model (IM-6):** identity/trait/capability resolution held as three distinct interaction models; ADR-0098 participation rows consumed (Lookup E, Resolution I/F, Execution Routing E); **special attention area recorded as classification only** — the trait-request→identity-outcome chain evidenced end-to-end (`deterministic.lexical` persona binding, named-phase provider chain, admissibility first-allowed → recorded winner + lexicographic tie-break → freeze → frozen identity outcome) with the TR-10 negative finding (no selection path resolves authoritatively outside shared audit/freeze/evaluator surfaces); no engine, no query language.
9. **IM-7 governance interactions:** eight evidenced consumption surfaces (admissibility nine checks, X.9 gate, lifecycle/federation enforcement, discovery trust gate, evaluator BLOCK + `_pipe_caps`, replay equivalence as governance-grade validation, provenance-hash integrity, ADR-0059 retention visibility); authority remains distributed.
10. **IM-8 RegistryHub interactions:** identity access host + carrier + in-memory provenance host; **not** identity authority (RH-7), **not** freeze owner (F8), no traits→identity verb (100-definition census; identity-keyed protocol verbs); ADR-0097 posture consumed as evidence input — no redesign, no designation.
11. **IM-9 stability model:** all six directive classes evidenced (Transient / Persistent / Deterministic / Derived / Canonical / Composite) — every form deterministically derivable or deterministically recorded.
12. **D7 Future Concerns Register (IM-10):** three rows, all **Future ECOS Candidate** (identity-model ADR formalisation; cross-domain correlation surface; identity retirement/eviction lifecycle aligning ECOS-E) — zero commissioning predicates, no duplication of the ECOS-C:6 register or DECOR rows.
13. **Verification tests VT-1…VT-8 — all PASS** (traceability with ADR-status honesty; identity-domain separation; no collapse; no implementation/query-language/runtime-redesign/RegistryHub-redesign/cognition-redesign proposals); wording audits clean outside verbatim quotes and negations.
14. **Unknowns:** zero new; all sixteen carried unchanged (identity-relevant bounds restated: U-C4-1, U-C2-2, U-C1B-1, U-C1-1, U-C2-1).

**Constraints honored:** evidence-to-architecture framing only (no design, no implementation, no query language, no engine); Identity Domain Rule (ADR-0095 separation preserved; overlap recorded per-role, never merged); Cognition Protection Clause (HITL3-M = evidence/example/pattern source; no identity-authority or ownership recording); IM-8 boundary (no RegistryHub redesign); rulings C-R1…C-R9 (C-R7 C-2 untouched; C-R8 FM-M2 trial posture; C-R9 P-S4–P-S8 unengaged); AD-ECOS-C-5 honored (posture restated, blueprint domain untouched, no criterion determination); deliverables record-internal (no protected-area writes — Q9 approval-gated); read-only — suite untouched (`tests/results/ECOS/ECOS-C/` state unchanged).

**Evidence:** `ECOS-C-6-A-IDENTITY-MODEL-EVIDENCE-COLLECTION-ARCHITECTURAL-FRAMING.md` §4 (D1–D7 = IM-1…IM-10, every claim with inherited locators), §5 (index), §6 (VT-1…VT-8 all PASS), §7 (success-condition check, eight directive questions + zero-work confirmation), §9 (consistency verification, 10 rows PASS).

*(ECOS-C:6:A framed the identity domain from recorded evidence; it designed nothing, implemented nothing, and proposed no query language, redesign, or migration — identity remains a distinct semantic domain and any formalisation beyond this framing is an authority act.)*

---

### ECOS-C:6:B — ADR-0100 Architectural Identity Model

```text
Commissioned:   2026-10-21 — authority directive (verbatim-condensed):
                "ADR-0100 — Architectural Identity Model" (work-unit label
                verbatim "WORK UNIT: ECOS-C:B - Countinuance of ECOS-C:6:A" —
                typo'd label recorded honestly; canonical ID ECOS-C:6:B,
                continuance of ECOS-C:6:A; mode "ADR Authoring"; target file
                "docs/adr/ADR-0100-architectural-identity-model.md"; purpose
                "produce ADR-0100 establishing the Architectural Identity Model
                for Chorais"; "This ADR is a ratifiable architecture record."
                + NOT-list + "NO OTHER SOURCES. NO NEW CENSUS WORK. NO CODE
                INVESTIGATION. NO REOPENING OF ECOS-C FINDINGS." + ADR intent
                1–9 + Identity Domain Rule + ten identity categories +
                architectural findings AF-1…AF-6 + RegistryHub boundary +
                Cognition Protection Clause + no-collapse rule + future
                boundaries + required sections 1–12 + mandatory
                Evidence/Interpretation/Decision separation + VT-1…VT-8 +
                success condition "…without reading ECOS-C:1 through
                ECOS-C:6:A history records.")
Canonical ID:   ECOS-C:6:B (continuance of ECOS-C:6:A, FM-M2)
Friendly name:  ADR-0100 — Architectural Identity Model
Predecessors:   ECOS-C:6:A (PRIMARY evidence source) · ECOS-C:3 · ECOS-C:4 ·
                ECOS-C:5 + AD-ECOS-C-5 (supporting) · ECOS-C:1…ECOS-C:6
                (inherited chain) · ADR-0095–0099 (commissioned inputs,
                Proposed) · ADR-0058 · ADR-0059 (Accepted)
Record:         ECOS-C-6-B-ARCHITECTURAL-IDENTITY-MODEL-ADR.md (this directory)
ADR target:     docs/adr/ADR-0100-architectural-identity-model.md
Status:         COMPLETE (ADR authored, Proposed; ratification pending authority act)
Mode:           ADR Authoring
Executor:       Current Fugue Executor
```

**Scope executed (protected-area ADR authoring — the second ECOS-C unit permitted to write `docs/adr/`; consumes ECOS-C:6:A as primary evidence source):** produces ADR-0100 as a ratifiable architecture record from the ECOS-C:6:A framing — not a design document, schema proposal, implementation proposal, runtime roadmap, RegistryHub enhancement, query-language proposal, or trait-resolution engine proposal; README Important Documents index updated; no new census work, no code investigation, no reopening of completed findings.

**Execution summary:**

1. **Consumption & numbering:** directive source list only (ECOS-C:6:A primary; ECOS-C:3/4/5 + AD-ECOS-C-5 + ADR-0095–0099 Proposed + ADR-0058/0059 Accepted supporting); ADR-0100 numbering verified unused pre-authoring (glob `docs/adr/*0100*` → no matches; highest ADR-0099); series header/section conventions mirrored from ADR-0095/0096.
2. **ADR-0100 authored — all twelve directive sections** (Status → References) plus series-convention extras (Interpretation (VT-6), Boundaries and non-goals, Alternatives considered); Evidence/Interpretation/Decision held separate per the mandatory discipline.
3. **Ten identity categories adopted** (Registry, Category, Provenance, Scena, Execution, Selection, Invocation, Capability, Lineage, Dependency) — mapped from the twelve ECOS-C:6:A forms F1–F12 without invention (F5 folds into Scena Identity as its derivation substrate; F7+F11 fold into Selection Identity); Purpose/Scope/Authority/Participation separate per C-R6.
4. **AF-1…AF-6 formalised** — first-class domain; distributed; layered; deterministic (GRE-01, uuid5, sha256, lexicographic tie-break — not wall-clock); freeze creates architectural stability; identity equality is the replay primitive (re-derive → compare → validate equivalence, threshold 0.85, concurrency drift → `reject_or_escalate`) — each anchored to ECOS-C:6:A sections.
5. **Domain rule verbatim in Decision 2** ("Capabilities answer what something can do. Traits answer what properties something possesses. Constraints answer what is required. Identity answers what thing was selected."); **no-collapse rule binding in Decision 3** with the explicit `CapabilityIdentity` prohibition (relationships, not mergers).
6. **RegistryHub Relationship** — ADR-0097 posture restated only: identity access host + carrier + provenance host; not identity authority (RH-7); not freeze owner (F8); no traits→identity verb; "No redesign language and no enhancement language appear in this ADR."
7. **Cognition Boundary** — evidence/example/pattern source; mandatory statement verbatim as blockquote ("The existence of identity forms within cognition does not establish cognition as the owner of the architectural identity domain."); no migration, no ownership transfer.
8. **Identity Participation Model** — resolution (identity-keyed lookup E; resolution I/F; execution routing E; identity-then-validate substrate), freeze (participants vs created-by-freeze; three sites; ownership never the hub), governance (eight evidenced surfaces; authority distributed), replay (AF-6), recovery (durable single site, bounded U-C4-1), retirement (not evidenced — recorded as a future concern).
9. **Future Concerns** — the four directive items recorded as concerns only (cross-domain correlation surfaces; retirement lifecycle absence; identity-model evolution via dedicated ratifying ADR under the no-collapse rule; trait-request → identity-outcome architecture); alternatives considered recorded (single unified identifier, hub-as-authority, deferral — all rejected with evidence reasons).
10. **README index entry added** after ADR-0099 in `docs/adr/README.md` Important Documents.
11. **Verification tests VT-1…VT-8 — all PASS** (traceability with ADR-status honesty; domain separation; no implementation/schema/query-language/RegistryHub-redesign/cognition-redesign proposals; future items as concerns); wording audits clean outside verbatim quotes, negations, and decision-record context.
12. **Unknowns:** zero new; all sixteen carried unchanged (identity-relevant bounds restated in ADR Consequences: U-C4-1, U-C2-2, U-C1B-1, U-C2-1, U-C1-1).

**Constraints honored:** ratifiable-record framing only (the directive NOT-list observed — no design document, schema, implementation, runtime roadmap, RegistryHub enhancement, query language, or trait-resolution engine authored); "NO OTHER SOURCES / NO NEW CENSUS WORK / NO CODE INVESTIGATION / NO REOPENING OF ECOS-C FINDINGS"; Identity Domain Rule (ADR-0095 preserved; identity never collapsed); Cognition Protection Clause verbatim; RegistryHub boundary (restatement only); mandatory Evidence/Interpretation/Decision separation; rulings C-R1…C-R9 (C-R7 C-2 untouched; C-R8 FM-M2 trial posture; C-R9 P-S4–P-S8 unengaged); AD-ECOS-C-5 honored (blueprint domain untouched, no criterion determination, no remediation); **ADR-0100 enters Proposed — no self-ratification** (ratification is an authority act, ADR-0078 precedent); protected-area writes limited to ADR-0100 + README index line (Q9 approval-gated; this unit is the commissioned ADR-production act); suite untouched (`tests/results/ECOS/ECOS-C/` state unchanged).

**Evidence:** `docs/adr/ADR-0100-architectural-identity-model.md` (the deliverable — all locators inherited through ECOS-C:6:A §4) · `ECOS-C-6-B-ARCHITECTURAL-IDENTITY-MODEL-ADR.md` §4 (deliverable map, per-section), §5 (index), §6 (VT-1…VT-8 all PASS), §7 (success-condition check, ten directive questions), §9 (consistency verification, 12 rows PASS).

*(ECOS-C:6:B formalised the evidenced identity model into a ratifiable architecture record; it implemented nothing, designed no schema, and created no query language — ratification of ADR-0100 is an authority act.)*

---

### ECOS-C:6:C — Unified Semantic Resolution Architecture & Foundation Alignment

```text
Commissioned (verbatim-condensed): "The purpose is to consolidate all ratified and proposed
ECOS-C architectural foundations into a coherent architectural model suitable for downstream
consumption." … "NO NEW CENSUS WORK / NO IMPLEMENTATION DISCOVERY / NO REOPENING OF COMPLETED
FINDINGS / NO NEW DOMAIN CREATION."
Core question:   "How do the domains, responsibilities, authorities, participation models,
                 freeze model, vocabulary model and RegistryHub role fit together into a
                 coherent architectural system?"
Secondary:       "What architectural foundations should downstream tranches treat as stable
                 alignment targets?"
Deliverables:    D1 Unified Semantic Resolution Architecture · D2 Resolution Lifecycle
                 Architecture · D3 Architectural Participation Matrix · D4 Architectural
                 Ownership Model · D5 Foundation Alignment Guide · D6 Architectural Tension
                 Register · D7 Future Architectural Themes Register
Verification:    VT-1…VT-10 (no new domains; no implementation/runtime proposals; ADR-0095/
                 0097/0100 boundaries intact; cognition protection; traceability; no
                 Trait→Identity resolver; no NATOS architecture)
Success:         ten consolidation questions answerable without reading ECOS-C:1–6:B.
                 Guiding principle: "ECOS-C:6:A established Identity. ECOS-C:6:B formalised
                 Identity. ECOS-C:6:C explains how all ECOS-C architectural foundations work
                 together as a single architectural system."
Canonical ID:    ECOS-C:6:C (continuance of ECOS-C:6:B, FM-M2)
Predecessors:    ECOS-C:1…ECOS-C:6 · ECOS-C:6:A · ECOS-C:6:B · ADR-0095–0099 (Proposed) ·
                 ADR-0100 (Ratified — AD-ECOS-C-6-B) · AD-ECOS-C-5 · AD-ECOS-C-6-B
Record:          ECOS-C-6-C-UNIFIED-SEMANTIC-RESOLUTION-ARCHITECTURE-FOUNDATION-ALIGNMENT.md (this directory)
Status:          COMPLETE (consolidation record authored; alignment targets recorded)
Mode:            Architecture Consolidation, Foundation Alignment, ADR Integration
Executor:        Current Fugue Executor
```

**Scope executed (record-internal consolidation — NO protected-area writes; third unit of the ECOS-C:6 architecture series):** D1–D7 authored as record §-sections consolidating the six-ADR architectural baseline (ADR-0100 Ratified; ADR-0095–0099 Proposed) and the six ECOS-C:6 design notes into one alignment record; no ADR authored or amended, no design note edited, no census work, no code probes.

**Execution summary:**

1. **Consumption:** directive mandatory inputs in full — eleven ECOS-C records, AD-ECOS-C-5, AD-ECOS-C-6-B, and the six ADRs read in full (ADR-0100 in **Ratified** status with amendments A1–A5 carried as constraints), plus the six ECOS-C:6 design notes read in full (DESIGN-01–04, DESIGN-05 alignment guide, D7 future-alignment register) as the D5/D7 predecessors.
2. **D1 Unified Semantic Resolution Architecture** — single narrative: four domains in one hybrid resolution model (identity-then-validate); twelve entry surfaces converging via C1–C4; shared contracts; fixed-order evaluation; layered-combination binding; typed termination or deterministic freeze into canonical identity; Single Resolution lens (C-R3): many entry surfaces, one enforcement scaffold, one deterministic freeze discipline; no competing model (RA-7).
3. **D2 Resolution Lifecycle Architecture** — seven-moment frame Discovery→Resolution→Selection→Freeze→Audit→Replay→Recovery mapped onto the SR-6 seventeen-stage lifecycle; per-moment owner/host/authority from ADR-0096 §Decision 2 + ADR-0098 §Decision 1 + ADR-0100 participation model; Activation/Eviction bounded (U-C2-2); Persistence single durable site (U-C4-1); Retirement not evidenced.
4. **D3 Architectural Participation Matrix** — Capability/Trait/Constraint/Identity × seven directive participant families with P/C/I/A/E/F classes; hub column restates ADR-0097 H1–H13/F1–F9 without extension; cognition column evidence/pattern/example only (Cognition Protection Rule footnote).
5. **D4 Architectural Ownership Model** — eleven surfaces × six classifications (Authority/Ownership/Hosting/Participation/Consumption/Enforcement) held separately per C-R6; Identity Authority ≠ Identity Access explicit (AD-ECOS-C-6-B A3); hub authority-negative rows carried.
6. **D5 Foundation Alignment Guide** — per-ADR alignment targets restating each ADR's own binding rules (no re-interpretation); per-tranche map ECOS-D/E/F/G/H; design notes cross-referenced as the mutable baselines the ADR layer governs; changes are authority acts.
7. **D6 Architectural Tension Register** — exactly the directive's five rows, classification only (Trait Request→Identity Outcome; Identity Correlation Surfaces; Identity Retirement; Blueprint Domain Ambiguity; NATOS Alignment); no solutions.
8. **D7 Future Architectural Themes Register** — eleven consolidation-level themes classified (Future ECOS ×7 / Future GOV / Future RC / Unassigned ×2) by reference to the ECOS-C:5 FS-5 register, ECOS-C:6 register, ECOS-C:6:A D7 and ADR-0100 Future Concerns without duplication or amendment; zero commissioning predicates; no Current-ECOS row re-routed.
9. **VT-1…VT-10 all PASS** (wording audits clean outside verbatim quotes, negations, commissioned-mode, and decision-record context).
10. **Unknowns:** zero new; all sixteen carried unchanged (bounds constraining D1–D7 restated: U-C2-1, U-C2-2, U-C4-1, U-C1B-1, U-C1-1, U-C1A-2, U-C4-2, U-C3-4, U-C5-1).

**Constraints honored:** directive NOT-list verbatim (no new concepts, no new domains, no implementation design); four NO-lines; Cognition Protection Rule verbatim; RegistryHub Protection Rule verbatim ("ADR-0097 remains authoritative… The purpose is architectural placement. Not role expansion."); rulings C-R1…C-R9 (C-R7 C-2 untouched; C-R8 FM-M2 trial posture; C-R9 P-S4–P-S8 unengaged); AD-ECOS-C-5 honored (blueprint untouched as Undefined Domain Concept, no criterion determination, no remediation); AD-ECOS-C-6-B honored (ADR-0100 amendments carried, not re-interpreted; NATOs boundary — no envelope model ratified, no alignment decision); deliverables record-internal — no protected-area writes (Q9 approval-gated); read-only, suite untouched (`tests/results/ECOS/ECOS-C/` state unchanged).

**Evidence:** `ECOS-C-6-C-UNIFIED-SEMANTIC-RESOLUTION-ARCHITECTURE-FOUNDATION-ALIGNMENT.md` §4 (D1–D7 with anchors), §5 (index), §6 (VT-1…VT-10 all PASS), §7 (success-condition check, ten directive questions), §9 (consistency verification, 11 rows PASS).

*(ECOS-C:6:C consolidated the ECOS-C architectural foundations into one alignment record; it discovered nothing new, created no domain, and designed no implementation — downstream alignment against ratified architecture is now the recorded path, and any further formalisation is an authority act.)*

---

## 7. Authority Disposition — ECOS-C:5 (AD-ECOS-C-5, 2026-10-20)

Ruling received from **figurativelycthulhu** (Tech Lead) on the ECOS-C:5 record — Authority Record **AD-ECOS-C-5**, disposition type *Acceptance of Assessment, Interpretation, and Routing Determination*; recorded verbatim-structured (also appended to `ECOS-C-5-O3-POSTURE-ASSESSMENT-FUTURE-SCOPE-CLASSIFICATION.md` §Authority Disposition; DECOR Exit Expectations carries the assessment-baseline note):

| # | Decision |
|---|---|
| 1 | ECOS-C:5 **ACCEPTED AS COMPLETE** for posture assessment, future-scope classification, authority decision support, and criterion evaluation input. This acceptance does not constitute tranche-exit determination, closure approval, remediation authorisation, or satisfaction of any Charter §11 criterion; posture findings remain evidential classifications only. |
| 2 | Posture matrix **RATIFIED** as the authoritative ECOS-C assessment baseline: O3-R1 **Partially Satisfied** (one coherent registry structure evidenced; membership convergence incomplete — live-wired legacy family elements, unresolved usage-share evidence); O3-R2 **Satisfied (evidence-bounded)** — deterministic selection, replay equivalence, identity assignment, precedence resolution, chord load behaviour, with the executor's bounded caveats adopted without modification and explicitly not interpreted as a tranche-level completion claim; O3-R3 **Partially Satisfied**; O3-R4 **Partially Satisfied** (de-facto composition/convergence/enforcement substrate evidenced — not yet definitive local entrypoint); O3-R5 **Partially Satisfied** (classification and bounds accepted); O8-R1 **Partially Satisfied** (independently assessable — never collapsed into O3). |
| 3 | **Blueprint interpretation ruling (U-C5-1):** accepted as a valid assessment outcome; "blueprint" presently unevidenced as an executable or registry-resident artefact class → **Blueprint Status = Undefined Domain Concept**, pending future authority interpretation; executor obligation to define/infer/implement/reinterpret/retroactively map **rejected**; no follow-on implementation activity authorised from this finding. |
| 4 | **FS-1 accepted:** Evidence Sources · Reference Implementations · Shared Infrastructure · Future Alignment Targets — no cognition findings absorbed into ECOS-C; no ECOS-C findings absorbed into cognition work. |
| 5 | **FS-2 accepted:** HITL3-M preservation maintained; no cognition-defect interpretation accepted; no cognition-engine corrective work authorised from ECOS-C findings. |
| 6 | **FS-3 accepted:** capabilities, traits, constraints, identity remain independent architectural domains. |
| 7 | **FS-4 accepted:** tranche routing classifications accepted; no new work commissioned; no future tranche ownership altered. |
| 8 | **FS-5 accepted:** twenty-entry future-opportunity register classification model accepted without amendment; acceptance of classification does not constitute approval to commence any item. |
| 9 | **Criterion guidance:** ECOS-C:5 provides admissible input toward Charter §11 criterion evaluation; **no criterion (a)–(g) ruled satisfied** within this disposition; separate criterion determination remains required; criterion-relevant until separately ruled — RegistryHub definitiveness questions, usage-share unknowns, discovery-model residuals, validation-artefact population considerations, blueprint-domain ambiguity. |
| 10 | **Result: ECOS-C:5 ACCEPTED · posture matrix RATIFIED · no remediation commissioned · no additional ECOS-C work unit authorised · criterion determinations reserved to authority · tranche-closure decision deferred pending Charter §11 evaluation.** Authority Disposition: COMPLETE. |

**Authority conclusions (adopted summary interpretation, verbatim intent):** *Proven* — coherent registry structure; coherent precedence hierarchy; deterministic registry behaviour; RegistryHub convergence role; absence of competing resolution model; capability-aware consumption patterns. *Not Yet Proven* — full convergence of family membership; RegistryHub definitive status; production usage predominance; unified discovery completion; lookup-time capability ranking; blueprint-domain meaning.

Executor state after disposition: read-only posture maintained; no ECOS-C:6 opened; no reconciliation, closure, criterion, or remediation act self-authorised — awaiting authority direction on Charter §11 evaluation.

---

## 8. Authority Disposition — ECOS-C:6:B (AD-ECOS-C-6-B, 2026-10-21)

Ruling received from **figurativelycthulhu** (Tech Lead) on **ADR-0100 Architectural Identity Model** (`docs/adr/ADR-0100-architectural-identity-model.md`), reviewed together with ECOS-C:6:A (Identity Model Evidence Collection & Architectural Framing) and ADR-0095–0099 — Authority Record **AD-ECOS-C-6-B**, disposition type *Ratified with Amendments*; recorded verbatim-structured (also appended to `ECOS-C-6-B-ARCHITECTURAL-IDENTITY-MODEL-ADR.md` §Authority Disposition):

| # | Decision |
|---|---|
| 1 | **ADR-0100 RATIFIED WITH AMENDMENTS.** Identity accepted as a first-class architectural domain distinct from Capabilities, Traits, and Constraints; the ten-category identity model accepted as an architectural baseline; the findings accepted that Identity is distributed, layered, and deterministic, and participates in selection, freeze, audit, replay, recovery, and governance; RegistryHub accepted as not evidenced as Identity Authority and not evidenced as Identity Freeze Owner. |
| 2 | **Amendment A1 — identity categories as architectural categories:** the ten categories are architectural categories evidenced at the time of ratification, not exhaustive implementation classes — extensible rather than exhaustive; future identity forms may emerge without invalidating the category structure. Incorporated at ADR-0100 §Identity Categories. |
| 3 | **Amendment A2 — correlation-surface non-decision:** ADR-0100 neither requires nor implies the existence of a unified identity correlation surface; future consideration requires separate evidence, authority direction, and architectural review. Incorporated at ADR-0100 §Future Concerns row 1. |
| 4 | **Amendment A3 — identity authority boundary:** Identity Authority and Identity Access are distinct concerns (Authority determines identity; Access consumes identity); RegistryHub is evidenced as identity access host and carrier, not as the identity authority for any ratified identity category — protecting ADR-0097 from future reinterpretation. Incorporated at ADR-0100 §RegistryHub Relationship. |
| 5 | **Amendment A4 — freeze scope:** Identity Freeze is an architectural pattern rather than a specific runtime implementation; current implementations provide the evidence base for the pattern but do not exclusively define it. Incorporated at ADR-0100 §Identity Participation Model (Freeze). |
| 6 | **Amendment A5 — trait→identity boundary:** trait-informed deterministic selection ending in identity outcomes is recognised; no generic Trait→Identity resolution mechanism is defined by ADR-0100 and no such mechanism is ratified by this decision. Incorporated at ADR-0100 §Future Concerns row 4. |
| 7 | **Identity domain status (adopted interpretation):** Identity is now a peer domain to Capability, Trait, and Constraint within the ECOS semantic architecture; Identity shall not be treated as metadata only, implementation detail, or by-product of selection. |
| 8 | **Cognition boundary reaffirmed:** Cognition is evidence; Cognition is precedent; Cognition is not ownership — nothing in ADR-0100 shall be interpreted as transfer of Identity ownership to Cognition, transfer of Registry ownership to Cognition, or future migration direction. |
| 9 | **NATOs boundary (noted):** Identity forms may eventually participate in envelope architectures; no envelope model is ratified by ADR-0100; no NATOs alignment decision is made by ADR-0100 — future work. |
| 10 | **Future concerns accepted** (cross-domain identity correlation; identity retirement lifecycle; identity-model evolution) as legitimate future architectural concerns — acceptance does not constitute approval, commissioning, or roadmap commitment. |
| 11 | **Closure guidance executed:** upon incorporation of amendments A1–A5, ADR-0100 is considered **ratified** and added to the ECOS-C architectural baseline, which comprises ADR-0095 (Semantic Resolution Domains) · ADR-0096 (Deterministic Selection & Identity Freeze) · ADR-0097 (RegistryHub Architectural Role) · ADR-0098 (Semantic Resolution Participation Model) · ADR-0099 (Common Resolution Vocabulary) · ADR-0100 (Architectural Identity Model). |

**Executor execution of closure guidance:** amendments A1–A5 incorporated into ADR-0100 at the recorded locations; ADR-0100 header Status and Filed footer updated Proposed → **Ratified — AD-ECOS-C-6-B (RATIFIED WITH AMENDMENTS)**; no other ADR text altered; ADR-0095–0099 remain **Proposed** pending separate authority acts; governance record §Authority Disposition appended (record body unchanged); zero new unknowns (sixteen carried); suite untouched (`tests/results/ECOS/ECOS-C/` state unchanged).

---

## 9. Tranche Reconciliation (2026-10-21)

Executed per `fugue-reconcile` v1.0, bound by the Fugue Governance Core (changelog current through v1.4). Commissioned by authority directive (figurativelycthulhu, Tech Lead, 2026-10-21): "ECOS-C — TRANCHE RECONCILIATION, RATIFICATION & CHARTER §11 CLOSURE ASSESSMENT" (tranche-level; anchor DECOR-ECOS.3; transition notice recorded — ECOS-C:6, ECOS-C:6:A, ECOS-C:6:B, ECOS-C:6:C concluded and become consumed evidence; execution transitions back to the primary ECOS-C tranche context).

**Phase-5 disposition grants (verbatim):**

| # | Grant | Recorded interpretation |
|---|---|---|
| Q1 | "Q1 (a) Accepted — ECOS-C:1, ECOS-C:1:A, ECOS-C:1:B, ECOS-C:2, ECOS-C:3, ECOS-C:4 → RECORDED and CLOSED" | Work-unit acceptance within the reconcile taxonomy (2026-10-21); work-unit closure only — NOT tranche closure (hard gate respected) |
| Q2 | "Q2 (b) Explicit disposition — C-2 remainder: ADOPTED AS SUCCESSOR INPUT" | Exit expectation (e) input = Satisfied; justification basis C-R7 + DECOR Routed Items row 1 + FS-5 row 1; adoption ≠ commissioning (authorisation-in-waiting) |
| Q3 | "Q3 Approved — reconciliation-report.md" | Report location `.fugue/history/ECOS-ecosystem-expansion/ECOS-C/reconciliation-report.md` (verified not pre-existing) |

**Disposition counts:** work units 11 RECORDED / 0 PARTIAL-RECORDED / 0 UNRECORDED / 0 UNDECLARED / 0 DEFERRED — :1, :1:A, :1:B, :2, :3, :4 via grant Q1; :5 via AD-ECOS-C-5 (§7); :6, :6:A, :6:C via directive transition notice; :6:B via AD-ECOS-C-6-B (§8); terminal `Status: COMPLETE` verified in all eleven records. Routed DECOR rows 8: 3 RECORDED (row 1 C-2 via Q2; row 7 O3/O8 absorbed; row 8 P-2 absorbed) + 5 DEFERRED (rows 2–6, destinations unchanged from activation; 0 UNKNOWN). Unknowns 17/17 dispositioned: 7 Closure Relevant / 9 Future Programme / 1 Authority Reserved (U-C5-1) / 0 Closure Blocking — conditional note: if criterion (d) is held as written, U-C2-4 becomes blocking-in-effect. UNDECLARED outputs: none.

**Charter §11 evaluation input (D2):** strategic Satisfied; (a) Satisfied; (b) Partially Satisfied; (c) Partially Satisfied; (d) Not Satisfied as written (`tests/results/ECOS/ECOS-C/` empty, verified 2026-10-21; U-C2-4); (e) Satisfied (grant Q2); (f) Unable To Determine; (g) Unable To Determine. No criterion ruled satisfied by reconciliation — determinations reserved to Authority (AD-ECOS-C-5 row 9).

**ADR ratification readiness (D4):** ADR-0095–0099 Ratification Ready (status lines L3 "Proposed — awaiting authority act"; ECOS-C:6 VT-1…VT-7 PASS §6, §9 consistency PASS); ADR-0100 already Ratified — AD-ECOS-C-6-B (recorded, never re-ratified). Ratification decisions reserved to Authority.

**Export package (D5):** ECOS-D/E/F/G/H consumption maps + C-2 adopted-successor-input row, per ECOS-C:6:C §4.5 and DESIGN-05 consumption rules. **Forward concerns (D6):** six registers consolidated by reference; directive attention list classified (Trait Request → Identity Outcome — Future ECOS; Identity Correlation Surfaces — Future ECOS; Identity Retirement — Future ECOS; NATOS — Unassigned/reserved; Blueprint — Authority Reserved; Discovery Completion — Future ECOS; Usage-share split U-C1-1 Closure Relevant / U-C3-3 Future RC).

**Capability assessment:** determined NOT required — classification/architecture tranche, artefact-creating, no runtime behaviour; no Phase-7 mandatory trigger fired; no BATCH file recommended.

**Open decisions (authority-reserved):** Charter §11 determinations (strategic, a–g); ADR-0095–0099 ratification (five acts); U-C5-1 blueprint referent; C-2 commissioning-in-waiting; FM-M1 close summary at closure; FM-M1/M2/M3 combined review deferred (C-R8).

**Recommended disposition (D8): Option C — Conditional Closure Pending Authority Acts** (pending: ADR-0095–0099 ratification decisions; criterion (d)/(f)/(g) rulings; U-C5-1 interpretation). Recommendation only — closure, ratification, and criterion determinations remain unexercised tech-lead authority decisions; this reconciliation self-authorises none of them.

**Confidence: 30/100 — LOW band (proceed with warning; evidence sufficiency only).** Arithmetic: 0 +20 (all declared items RECORDED with acceptance rulings) +10 (all deferred items routed, 0 UNKNOWN) +10 (session log/records/state mutually consistent; zero conflicts) +5 (working-state mirrors agree) −15 (exit-(d) validation artefacts absent) = 30.

**Report:** `.fugue/history/ECOS-ecosystem-expansion/ECOS-C/reconciliation-report.md` (§1 readiness; §3 DECOR intent; §6 disposition table; §7 routing; §11 D2 §11 matrix; §12 D3 unknown matrix; §13 D4; §14 D5; §15 D6; §16 D7; §17 D8; §18 methodology observations M1–M7; §19 confidence; §21 grants verbatim; §22 VT-1…VT-10 PASS; §23 verdict). Working-state status line appended to `.fugue/state/active-tranche.md`; staging mirror `.fugue/state/tranche-reconcile-report.md`; `tranche-map.md` untouched.

Executor state after disposition: ECOS-C architectural baseline comprises ADR-0095–0100 (ADR-0100 **Ratified**; ADR-0095–0099 Proposed awaiting separate authority ratification acts); no reconciliation, closure, criterion, or remediation act self-authorised — awaiting authority direction.

## 10. Authority Dispositions — ADR-0095–0099 Ratification (AD-ECOS-C-R1…R5, 2026-10-21)

Rulings received from **figurativelycthulhu** (Tech Lead) ratifying the five ECOS-C:6 architecture ADRs — Authority Records **AD-ECOS-C-R1** … **AD-ECOS-C-R5** (2026-10-21), disposition type *Ratified* for each; plus one companion authority note **AN-ECOS-C-01** (Criterion (d) Interpretation Guidance), recorded separately below per the Authority's instruction ("I would record this separately from the ADR actions"). Recorded verbatim-structured (also appended to `ECOS-C-6-SEMANTIC-RESOLUTION-FOUNDATION-ARCHITECTURE-ADR-FORMATION.md` §Authority Disposition):

| # | Act | Subject | Decision |
|---|---|---|---|
| 1 | AD-ECOS-C-R1 | ADR-0095 Semantic Resolution Domains | **RATIFIED.** Reviewed together with ECOS-C:2 (Semantic Resolution Model Assessment), ECOS-C:3 (Trait Resolution & Identity Freeze Assessment), ECOS-C:6 (Semantic Resolution Foundation Architecture), and ECOS-C:6:C (Unified Semantic Resolution Architecture & Foundation Alignment). Authority accepts that Capability, Trait, Constraint, and Identity constitute distinct architectural domains, that domain interaction ≠ domain equivalence, and adopts the **no-collapse rule as binding architectural guidance**. Ratified findings: Capability answers "What can this thing do?"; Trait answers "What properties does this thing possess?"; Constraint answers "What is required?"; Identity answers "What thing was selected?". Authority notes: creates no implementation work, no runtime obligation, no domain-merger authority; future domain changes require a dedicated ratifying ADR. **ADR-0095 RATIFIED.** |
| 2 | AD-ECOS-C-R2 | ADR-0096 Deterministic Selection & Identity Freeze | **RATIFIED.** Authority accepts the architectural pattern Selection → Freeze → Audit → Replay → Recovery as evidenced throughout ECOS-C. Ratified findings: deterministic selection; deterministic identity generation; deterministic freeze; replay equivalence; recovery participation — as the architectural baseline. Authority notes: Identity Freeze is an architectural pattern; current implementations provide evidence; current implementations do not exclusively define the pattern. **ADR-0096 RATIFIED.** |
| 3 | AD-ECOS-C-R3 | ADR-0097 RegistryHub Architectural Role | **RATIFIED.** Authority accepts the RegistryHub classification established during ECOS-C. Ratified findings: RegistryHub is ratified as Composition Layer, Convergence Surface, Access Surface, Hosting Surface, Enforcement Participant; RegistryHub is **not** ratified as Primary Authority, Identity Authority, Semantic Authority, or Selection Authority. Authority notes: Authority ≠ Hosting ≠ Consumption ≠ Enforcement — these concerns remain architecturally distinct. **ADR-0097 RATIFIED.** |
| 4 | AD-ECOS-C-R4 | ADR-0098 Semantic Resolution Participation Model | **RATIFIED.** Authority accepts the participation model describing how semantic domains engage with the resolution lifecycle. Ratified findings: the participation model spanning Discovery → Resolution → Selection → Freeze → Audit → Replay → Recovery, and the domain participation mappings recorded within the ADR. Authority notes: participation does not imply ownership; the participation model describes where domains interact, not which domains govern. **ADR-0098 RATIFIED.** |
| 5 | AD-ECOS-C-R5 | ADR-0099 Common Resolution Vocabulary | **RATIFIED.** Authority accepts the recorded vocabulary as the ECOS semantic-resolution baseline vocabulary. Ratified findings: the meanings and boundaries of Discovery, Resolution, Selection, Filtering, Ranking, Freeze, Replay, Capability, Trait, Constraint, Identity as recorded by ADR-0099. Authority notes: **Blueprint remains an Undefined Domain Concept**; ADR-0099 shall not be interpreted as defining the term; future interpretation remains an authority-reserved act. **ADR-0099 RATIFIED.** |

### AN-ECOS-C-01 — Criterion (d) Interpretation Guidance (recorded separately per Authority instruction)

Companion authority note issued alongside AD-ECOS-C-R1…R5, framed by Authority as a "Suggested Companion Authority Note on Criterion (d)". Recorded verbatim:

> Authority observes that ECOS-C was commissioned as: Investigation; Assessment; Classification; Architecture formation; Architecture consolidation.
>
> The tranche: created architecture artefacts; created ADRs; created design baselines; created alignment artefacts; did not modify runtime code; did not modify execution behaviour; did not generate validation runs.
>
> Therefore the absence of validation artefacts within `tests/results/ECOS/ECOS-C/` shall not, by itself, be interpreted as evidence that semantic capability-aware resolution behaviour was absent.
>
> The criterion should be evaluated in light of the tranche's chartered scope and operating model rather than as though ECOS-C were an implementation or validation tranche.

**Executor classification:** interpretation guidance — **not** a criterion determination. Criterion (d) remains reserved to Authority; this note conditions its evaluation (absence of validation artefacts is no longer self-dispositive counter-evidence) but never by itself upgrades (d) to Satisfied. The quoted text contains "should" — inside verbatim Authority quotation, exempt from the wording audit.

**Executor execution of the acts (2026-10-21):**

- **ADR status lines (L3):** ADR-0095 → `Ratified — AD-ECOS-C-R1, 2026-10-21`; ADR-0096 → `Ratified — AD-ECOS-C-R2`; ADR-0097 → `Ratified — AD-ECOS-C-R3`; ADR-0098 → `Ratified — AD-ECOS-C-R4`; ADR-0099 → `Ratified — AD-ECOS-C-R5` (format mirroring ADR-0100's ratified header; no parenthetical — no amendments were directed; no ADR body text altered).
- **ADR Filed footers:** all five updated to the ADR-0100 footer convention (bold `**Filed:**` + ratification sentence: "Ratified without amendments; added to the ECOS-C architectural baseline; ADR-0095–0100 now fully ratified.").
- **ECOS-C:6 record:** consolidated `## Authority Disposition — ADR-0095–0099 Ratification` appended (concluded variant unit, mutable while ECOS-C ACTIVE — AD-ECOS-C-6-B precedent).
- **Reconciliation report:** `## Addendum (2026-10-21, post-reconciliation)` appended after §23 and synced to the staging mirror `.fugue/state/tranche-reconcile-report.md` (content parity); §1–§23 of the report reflect reconciliation-time posture and are not retro-edited.

**Posture effects of the acts:**

- **Open decision O-2 (ADR ratification) RESOLVED** — all five reconciliation-report ratification-ready rows discharge; the ECOS-C architectural baseline ADR-0095–0100 is now **fully ratified**. Reconciliation risk R-2 (ADR ratification posture) resolved; reconciliation deliverable D4 rows stand as Ratified as recorded.
- **D2 criterion-(d) matrix effect:** the (d) counter-evidence row ("validation artefacts absent") is no longer self-dispositive per AN-ECOS-C-01; the (d) determination itself remains **reserved to Authority** (open decision O-1 now guided, not discharged, on (d)).
- **U-C2-4 conditional note softened:** the unknown's conditional dependence on validation-artefact interpretation is eased by AN-ECOS-C-01, but the unknown and its recorded disposition (Closure Relevant) stand unchanged until criterion determination.
- **ADR-0100 footer staleness noted:** ADR-0100's Filed footer final clause ("ADR-0095–0099 remain Proposed pending separate authority acts") is now stale — ratified records are never amended post-hoc, so the staleness is recorded here and stands.
- **Open decisions after this processing:** O-1 (Charter §11 criterion rulings — (d) evaluation now guided by AN-ECOS-C-01), O-3 (U-C5-1 blueprint domain — authority-reserved), O-4 (C-2 commissioning-in-waiting), O-5 (FM-M1 close summary), O-6 (FM-M1/M2/M3 review, C-R8). The reconciliation recommendation remains **Option C** with its ADR condition now discharged; criterion rulings and U-C5-1 remain pending authority acts. Tranche ECOS-C remains **ACTIVE** — closure is never self-authorised.

Executor state after the disposition acts: ECOS-C architectural baseline comprises ADR-0095–0100, **all six Ratified**; no reconciliation revision, closure, criterion determination, or remediation act self-authorised — awaiting authority direction on Charter §11 evaluation and remaining open decisions.

---

## 11. Tranche Closure — AD-ECOS-C-CLOSE (2026-10-21)

Authority act received from **figurativelycthulhu** (Tech Lead): **AD-ECOS-C-CLOSE** — Disposition type *Tranche Closure Determination*; decision **CLOSED WITH RECORDED RESERVATIONS**; recorded verbatim at `closure-authority-record.md` (act text reproduced in full there). Act structure and determinations: closes ECOS-C:1, :1:A, :1:B, :2, :3, :4, :5, :6, :6:A, :6:B, :6:C and DECOR-ECOS.3 subject to the recorded reservations; **AUTHORITY FINDING** (investigation / architecture formation / architecture consolidation / reconciliation successfully completed — "Authority therefore finds that ECOS-C has fulfilled the purpose for which DECOR-ECOS.3 was commissioned"); **RATIFIED ARCHITECTURAL BASELINE** (ADR-0095–0100 — "Future tranches shall align against these artefacts"); **CHARTER §11 DETERMINATION** (Strategic Success Condition SATISFIED; (a) SATISFIED; (b) SATISFIED; (c) SATISFIED WITH RESERVATION; (d) **SATISFIED AS INTERPRETED** — AN-ECOS-C-01 adopted; (e) SATISFIED — C-2 ADOPTED AS SUCCESSOR INPUT; (f) SATISFIED WITH RESERVATION; (g) SATISFIED WITH RESERVATION); **RECORDED RESERVATIONS** (five — RegistryHub definitiveness residuals; usage-share/production-population; identity-retirement; identity-correlation; Trait Request → Identity Outcome classified-not-formalised — recorded, non-blocking); **BLUEPRINT DOMAIN** (reaffirmed Undefined Domain Concept — Authority Reserved); **UNKNOWN DISPOSITION** (reconciliation dispositions accepted; 0 Closure Blocking); **PROGRAMME EXPORT** (approved to ECOS-D/E/F/G/H per the reconciliation export package — no new scope commissioned); **FM POSTURE** (FM-M1 closure-stage obligations; FM-M2 accepted; FM-M3 separately reviewable under C-R8); **FINAL DETERMINATION** (DECOR-ECOS.3 CLOSED; ECOS-C CLOSED; recorded COMPLETE / CLOSED / ARCHIVED).

**Closure execution (`fugue-tranche-closure` v1.1, Phases 1–15; 2026-10-21):**

- **Phase 1 — readiness:** PASS (reconciliation §23 COMPLETE; grants Q1–Q3 recorded at §21; closure authority in hand; all mandatory closure questions answerable). No `TRANCHE_CLOSURE_BLOCKED.md` condition existed.
- **Tier-6 consolidation:** `ratification-record.md` authored — consolidates AD-ECOS-C-5 (posture matrix RATIFIED), AD-ECOS-C-6-B (ADR-0100 RATIFIED WITH AMENDMENTS), and AD-ECOS-C-R1…R5 (ADR-0095–0099 RATIFIED without amendments) into the Tier-6 record form; consolidation provenance recorded in the record header and here: the acts were recorded at §7/§8/§10 and in the reconciliation Addendum; ECOS-C was ACTIVE and its programme records mutable at authoring time; no ruling created, nothing re-ratified, no evidence inferred.
- **Tier-7 consolidation:** `BATCH_ECOS-C_CAPABILITY_ASSESSMENT.md` authored — basis AD-ECOS-C-CLOSE §AUTHORITY FINDING (quoted verbatim at §2); eight capabilities Demonstrated Governance/Architecture Capability (C-1…C-8); explicit negative determination (no new runtime capability, no new execution capability, no new validation-artefact capability); reconciliation §16's Phase-7 determination (capability assessment not required by the reconciliation trigger set) recorded and honoured — the consolidation adds the Tier-7 record form without creating findings; provenance recorded in the record header and here.
- **Phase 2 — state preservation:** `ECOS-C/state/` created; seven artefacts copied verbatim (active-tranche.md, initial-decor.md, startup-report.md, tranche-decor.md, tranche-map.md, tranche-open-report.md, tranche-reconcile-report.md); SHA-256 verified both sides — all seven pairs byte-identical at preservation.
- **Phases 3–9 — reconstruction and successor derivation:** lifecycle, authority, execution, reconciliation, and capability narratives recorded in `closure-record.md` (fifteen sections; fundamental rule observed — closure explains what the tranche meant, never re-litigating success); strategic outcome assessed (authorised objective **YES**; programme vision **PARTIAL** — posture bounds carried as reservations); `SUCCESSOR_INPUTS.md` generated (7 routed rows with verbatim destinations, 0 UNKNOWN; five reservations carried; ratified baseline + approved export package; standing pauses; capability boundaries; consumption notes); `SUCCESSOR_TRANCHE_CHARTER.md` formed under the successor-charter-formation procedure (ECOS-D — Plugin Formalisation & Architecture — 1st Pass; **Status: DRAFT; Authority: NOT APPROVED**; fourteen sections + confidence assessment MEDIUM-HIGH with the Tier-1/Tier-2/Tier-3 basis listed).
- **Phases 10–11 — closure record and recommendation:** `closure-record.md` authored (fifteen sections); Phase-11 recommendation recorded: **CLOSE** — closure itself never self-authorised by the executor.
- **Phase 12 — closure recording:** live `.fugue/state/active-tranche.md` updated `Status: ACTIVE` → `Status: CLOSED` + closure status line (closure date, authority, act reference, closure-record location, export note, retirement note); `closure-authority-record.md` created (act verbatim + evidence basis + recorded effect); this session-log entry appended.
- **Phase 13 — state retirement:** preservation re-verified first (the six remaining live↔history pairs byte-identical; the preserved `active-tranche.md` deliberately retains the pre-closure snapshot recording `Status: ACTIVE` — the live file was mutated at Phase 12); the six tranche-local artefacts deleted (active-tranche.md, initial-decor.md, startup-report.md, tranche-decor.md, tranche-open-report.md, tranche-reconcile-report.md); `.fugue/state/tranche-map.md` updated in place (ECOS-C `[>]` → `[✓]` CLOSED 2026-10-21 with chronology, records, and successor-material notes; heading updated to "ECOS-A CLOSED; ECOS-B CLOSED; ECOS-C CLOSED; ECOS-D…I NOT OPENED"; Confidence section records "ECOS-C CLOSED: KNOWN"; ECOS-D…I rows and opening rules untouched); `.fugue/state/prior-tranche.md` replaced with the ECOS-C inter-tranche reference (ECOS-B record superseded losslessly, supersession note recorded). Final working state: `tranche-map.md` + `prior-tranche.md` + programme-level artefacts (`programme-inputs.md`, `programme-open-report.md`, `programme-close-checklist.md`, `programme-close-report.md`, `ecos-readiness/`, `fm-29-validation/`) — no tranche-local artefact survives closure.
- **Phase 14 — executive close summary:** `TRANCHE_CLOSE_SUMMARY.md` authored (FM-M1: eight template sections + one-paragraph executive summary + informational/non-authoritative footer; derived from the closure evidence package; completes the FM-M1 close-side obligation).
- **Phase 15 — final verification:** `TRANCHE_CLOSURE_REPORT.md` authored (verification checklist, preserved-evidence inventory with SHA-256 digests, closure artefacts, successor artefacts, final disposition).

**Post-closure posture:** ECOS-C recorded **CLOSED WITH RECORDED RESERVATIONS**; DECOR-ECOS.3 closed with the tranche; ECOS-C programme records **protected post-closure** (amendment only with explicit user approval); ECOS-D remains **NOT OPENED** (the DRAFT successor charter approves nothing — opening is a separate `fugue-tranche-open` authority event consuming `SUCCESSOR_INPUTS.md`, `SUCCESSOR_TRANCHE_CHARTER.md`, `programme-charter.md`, `programme-completion-model.md`, and `programme-debt-register.md`); export of the architectural baseline approved (no new scope commissioned); standing pauses unchanged (ADR-RX-01 in force; post-closure cluster authority ungranted; P-R2 expired unexercised; O-R10 binding; XM8 discipline unchanged — programme-close owned; DP-7 boundary unchanged; HITL-3 five-fixture corpus unchanged; P-S4–P-S8 expired with the tranche); no implementation authority created; no git operations performed.

Executor state after closure: ECOS-C is **COMPLETE / CLOSED / ARCHIVED**; `.fugue/state/` holds exactly `tranche-map.md` + `prior-tranche.md` + programme-level artefacts; awaiting authority direction on the ECOS-D charter evaluation and the FM-M3 review scheduling.

---