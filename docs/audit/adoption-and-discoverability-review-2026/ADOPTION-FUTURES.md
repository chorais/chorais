# Burn Batch 02 — Adoption Futures Analysis

| Field | Value |
|---|---|
| **Review** | Chorais Strategic Review Programme |
| **Pass** | 4 — Adoption Futures Analysis |
| **Status** | Complete; awaiting confirmation before Pass 5 |
| **Purpose** | Compare plausible adoption outcomes using evidence generated in Passes 1–3 and accepted Burn Batch 01 evidence. Scenarios are not forecasts, recommendations, or programme decisions. |

## 1. Scope and evidence discipline

This analysis uses only repository evidence already recorded in:

- [Contributor and Adoption Reality Audit](CONTRIBUTOR-ADOPTION-AUDIT.md)
- [Repository Archaeology Audit](REPOSITORY-ARCHAEOLOGY.md)
- [External Positioning and Differentiation Audit](POSITIONING-AUDIT.md)
- [Burn Batch 01 Authority Findings](../architectural-evidence-review-2026/BURN-BATCH-01-AUTHORITY-FINDINGS.md)

The scenarios describe conditional ways the evidence could interact over time. They assign no probabilities and do not claim that adoption has succeeded or failed. “Success” is used in the commission's qualitative sense of meaningful adoption and ecosystem participation, not as a measured user or revenue target. “Likely Owning Programme” denotes a plausible existing evidence consumer, not an assignment.

Burn Batch 01's authority finding that architecture maturity currently exceeds evidence-discoverability maturity is carried forward as an accepted evidence statement, not re-tested here. Its distinction between Ratified, Implemented, Demonstrated, Operational, Production-Proven, and Not Yet Proven remains in force. In particular, evidence of a documented or ratified capability is not automatically evidence of successful adoption, deployment readiness, or ecosystem use.

## 2. Failure Scenario — technically credible, difficult to enter and trust

Assume Chorais does not achieve significant adoption beyond people already familiar with its design and history.

The repository's wide capability surface may fail to resolve into a simple product picture for an unfamiliar evaluator. The root README positions Chorais as a governance-first, deterministic execution engine for Chord; other first-contact material describes a platform, a distributed execution platform, a runtime/parser stack, and a dashboard. If a reader cannot infer how Chord, Chorais, Cognition, Sutarti, Ensemble, Presence, providers, and ecosystem catalogues fit together, the breadth can be interpreted as product sprawl rather than an integrated toolchain. This is a plausible reading, not observed market feedback.

An interested engineer may encounter avoidable orientation cost before reaching the core value. The documented routes include mismatched root README paths, multiple getting-started routes, and a contributor entrypoint split between a narrow root contribution file and a wider documentation guide. Plugin and provider contributors can find substantial ADRs and catalogue structure, but the sampled path is not a single practical author journey. A prospective contributor may therefore need prior context or personal assistance to turn the architecture into a first contribution.

An evaluator may also have difficulty deciding how much of the stated breadth is currently usable. README, package, and runtime API version labels have distinct scopes but no visible crosswalk in the sampled first-contact surfaces; several ecosystem indices explicitly call themselves implementation scaffolds. If ambition is read as evidence of completion, later experience can undermine trust. If scaffold status and open questions are interpreted as project incompleteness without the existing programme history, the opposite misreading is also possible.

The architecture's governance and deterministic-replay strengths could become adoption friction if their user-facing value is not connected to a clear runnable workflow. A governance-first description might be interpreted as process overhead; a distributed-platform label may be read as a deployment promise; and detailed authority/history artefacts can impose context-loading costs. In a failure trajectory, the expected benefits of auditability and reproducibility remain difficult to verify before a new user invests effort.

Historical context compounds the same risk if indexes are treated as current maps. The Pass 2 evidence found the history index's count and topic/status coverage differ from the dated migration record and later corpus; the documentation index does not route to the Burn Batch 01 archive. A future participant could repeat earlier discovery, rely on a stale status label, or miss the evidence needed to distinguish a deliberate deferral from a gap.

**Conditional outcome:** Chorais can remain technically substantial and internally well-evidenced while external adoption stays narrow because product identity, maturity, first-use proof, contributor entry, and historical context are expensive to assemble. The evidence supports these as plausible failure multipliers; it does not establish that they have caused actual adoption failure.

## 3. Success Scenario — reproducibility and governed extensibility become legible

Assume Chorais achieves meaningful adoption among users who value execution traceability, reproducibility, and a language-based workflow model.

In this trajectory, the product is understood as a Chord-to-runtime toolchain: users can describe work in a declarative language, inspect the language/IR/EffectiveIR path, and execute it through a runtime whose stated differentiators include deterministic metadata and replay. The project is not evaluated solely as a generic agent wrapper or orchestration UI; its language/compiler/runtime composition and governance boundary become part of the value proposition.

Users who need more than a successful run can value the visible emphasis on what executed, under which capabilities, and how the result can be inspected or replayed. A frozen runtime API, typed error taxonomy, read-only diagnostics, provider binding, and MCP contracts provide concrete evidence surfaces for evaluating change and integration. This is a plausible value path grounded in documented claims and contracts; the audit does not independently verify every property.

Ecosystem participants can extend the core through structured artefacts rather than starting from unbounded conventions. Blueprint and pattern libraries, provider-capability catalogues, agent context bundles, publishing structures, and runtime contract suites define intended reusable categories and cross-links. If those surfaces acquire clear authoring paths and evidence about their maturity, they may reduce the cost of building compatible materials around the runtime.

Governance can be an adoption asset when it is understood as preserving boundaries, explicit decisions, compatibility, deterministic behavior, and interpretable status—not as an approval ritual disconnected from use. Burn Batch 01 found meaningful ownership and decision boundaries; Passes 1–3 show those strengths exist but are often discovered through cross-reading. In a success trajectory, the repository's authority distinctions and programme lineage prevent repeated debates and support confidence across teams.

The historical record can support continuity as the ecosystem grows. Ratification chains, amendment reviews, programme closure records, and migration provenance preserve why decisions were made and which questions were assigned or deferred. A contributor can build on that history rather than mistaking old placeholders for current status or treating every open question as an architectural defect.

**Conditional outcome:** Adoption grows when the technical strengths are discoverable and their maturity is interpretable. The same breadth that can look fragmented becomes a composable ecosystem; governance becomes evidence of predictability; and the detailed history becomes institutional memory rather than a navigation burden. The repository provides evidence of these assets, but no adoption metrics establish that this outcome has occurred.

## 4. Comparative Analysis

### Success multipliers

- **Traceable execution:** deterministic/replay concepts are prominent in product descriptions and have detailed runtime reference material.
- **Language-level structure:** the Chord → AST → IR → EffectiveIR → runtime path offers a legible technical model when the reader reaches the relevant guides.
- **Governed boundaries:** Burn Batch 01 identifies stronger ownership and architectural boundaries than anticipated, with explicit differences between authority and implementation state.
- **Reusable ecosystem forms:** specialized catalogues cover blueprints, providers/capabilities, runtime contracts, publishing, and agent context.
- **Historical continuity:** decision and programme chains preserve rationale, successor routing, and evidence status for future consumers.
- **Inspectable behavior:** diagnostics and replay artifacts provide ways to reason about execution beyond a pass/fail result.

### Failure multipliers

- **Identity ambiguity:** engine, platform, distributed platform, runtime stack, and dashboard framings are not explicitly reconciled.
- **First-use orientation cost:** sampled onboarding paths include stale path references and multiple routes with different framing.
- **Contributor conversion gap:** rich architecture and catalogue material do not yet present one obvious practical author path for every ecosystem role in the sampled entrypoints.
- **Maturity interpretation risk:** project, package, runtime API, and catalogue maturity signals are scoped differently or explicitly scaffolded.
- **History-map divergence:** older index labels and counts do not consistently reflect later records; audit evidence is not prominent in the general docs route.
- **Governance misread risk:** status distinctions and authority boundaries are valuable but require cross-reading and can be mistaken for either unresolved defects or process burden.
- **Unverified external fit:** neither the intended evaluator's problem/need nor actual adoption behavior was measured in this repository audit.

### Strategic assets and risks

| Category | Evidence-backed asset or risk | Interpretation boundary |
|---|---|---|
| **Strategic asset** | Chord-language pipeline paired with deterministic execution and replay-oriented runtime evidence. | Documents and contracts support the claim; this pass did not revalidate operational behavior. |
| **Strategic asset** | Existing governance and architectural distinctions that preserve ownership and separate authority from implementation state. | Accepted Burn Batch 01 evidence; not a new authority act or adoption outcome. |
| **Strategic asset** | Rich ecosystem artefact families and cross-linked category indexes. | Some indexes are scaffolds; their presence does not prove a functioning public ecosystem. |
| **Strategic asset** | Historical decisions and programmes are preserved with provenance and ratification records. | Retrieval and status indexes remain uneven, as Pass 2 records. |
| **Adoption risk** | The product's central identity and deployment meaning are open to multiple plausible readings. | Inferred from repository wording, not tested with external users. |
| **Adoption risk** | New users may mistake package/runtime versions or scaffold status for a single project-wide maturity statement. | Version scopes may be legitimately distinct; no crosswalk was found in the sampled entrypoints. |
| **Adoption risk** | Governance and breadth may cost more to understand than the first-run materials make clear. | A possible conversion barrier, not a measured cause of abandonment. |

## 5. Strategic Adoption Register

| ID | Adoption condition, evidence, and scenario effect | Current Status | Likely Owning Programme | Evidence Value | Future Utility |
|---|---|---|---|---|---|
| **SA-01** | **Identity coherence influences whether breadth reads as integration or sprawl.** Pass 3 records engine/platform/runtime/distributed-platform framings and separate tool identities. In the failure scenario they fragment evaluation; in the success scenario users understand their relationship. | Partially Evidenced Concern | DX; ECOS | High | Compare future product-facing descriptions without repeating identity research. |
| **SA-02** | **A successful first run must be reachable before a reader needs the full governance/history model.** Pass 1 records broken/misdirected root paths and divergent onboarding routes; Pass 3 finds the core language-to-runtime flow comparatively easy to discover once the user reaches Start Here. | Discoverability Concern | DX | High | Preserve the distinction between first-contact friction and the documented runnable path. |
| **SA-03** | **Contributor conversion depends on practical author context, not only architecture existence.** Plugin/provider models and ecosystem catalogues exist, while sampled plugin author guidance is architecture-first and catalogue root navigation is distributed. | Adoption Concern | ECOS; DX | High | Provide a baseline for later ecosystem-participation evidence. |
| **SA-04** | **Maturity credibility depends on scope-aware status interpretation.** README, package, runtime API, and scaffold labels vary; Burn Batch 01 separately preserves the difference between ratified, implemented, demonstrated, operational, and production-proven. | Partially Evidenced Concern | RC; DX; FM-M4 | Critical | Prevent future adoption claims from conflating architecture, package, runtime, and ecosystem maturity. |
| **SA-05** | **Governance can multiply trust or amplify perceived burden.** Strong ownership boundaries and explicit decision records are accepted Burn Batch 01 evidence; Passes 1 and 3 record that a newcomer must cross-read governance, ADR, and runtime sources to see how they connect. | Partially Evidenced Concern | GOV; DX; ECOS | High | Preserve both the governance asset and the discoverability condition on its value. |
| **SA-06** | **Determinism and replay are potential adoption magnets where reproducibility is valued.** The README and runtime reference foreground replay, canonical metadata, invocation identity, and stable provider ordering. | Already Assigned Concern; adoption effect not measured | ECOS; RC | Critical | Retain a product-specific evidence package for users evaluating reproducibility. |
| **SA-07** | **A declarative language and inspectable pipeline can create a distinct technical entry point.** Start Here, Chord overview, diagnostics, and Getting Started describe the compile/materialize/execute stages. | Already Assigned Concern | ECOS; DX | High | Preserve the language/runtime differentiator as an adoption asset. |
| **SA-08** | **Historical record quality supports ecosystem continuity only if maps remain usable.** Pass 2 found ratification and programme histories, but a stale/mismatched index and low visibility of the Burn Batch 01 audit archive. | Discoverability Concern | FM-M4; DX | High | Reduce repeated archaeology and avoid stale records shaping future assessments. |
| **SA-09** | **Ecosystem breadth multiplies success only when contributors can distinguish intended structure from current readiness.** Catalogues cover reusable artefacts but several state that they are Prompt B scaffolds. | Partially Evidenced Concern | ECOS; RC | High | Preserve stage-aware descriptions of ecosystem assets without treating plans as delivered capability. |
| **SA-10** | **External fit remains unknown.** Repository evidence does not establish what problem external users prioritize, whether the distributed-platform label matches their need, or whether the stated strengths change adoption behavior. | Unassigned Concern; no external evidence owner established by this review | Unknown | High | Bound future authority decisions and prevent repo-only inference from becoming a market conclusion. |

## 6. Adoption Evidence Catalogue

| Evidence Package | Why It Matters | Future Use |
|---|---|---|
| **AE-01 — Product identity and component boundary** | Records how a newcomer may understand Chorais as an engine, platform, language toolchain, runtime package, governance-first system, or ecosystem. | Positioning and evaluator evidence; prevents another repository-wide identity pass. |
| **AE-02 — First-use and contributor conversion** | Carries forward onboarding routes, exact-link friction, plugin-author discoverability, and strong core pipeline entrypoints. | Compare future first-run or contributor onboarding work against the existing journey evidence. |
| **AE-03 — Maturity and status interpretation** | Separates README/package/runtime versions, scaffold labels, and Burn Batch 01's authority-versus-implementation distinctions. | Evaluate future release or adoption claims at the right scope. |
| **AE-04 — Differentiation and evidence boundary** | Preserves deterministic replay, declarative Chord compilation, governance, provider integration, and inspectable diagnostics as documented differentiators while recording that uniqueness and behavior were not externally tested here. | Support evidence-based product evaluation without converting repository claims into comparative or operational proof. |
| **AE-05 — Ecosystem activation surface** | Catalogues reusable blueprints, provider capabilities, context bundles, patterns, publishing, and contracts alongside scaffold and navigation limitations. | Future ECOS evidence work and contributor participation studies. |
| **AE-06 — Historical continuity and non-duplication** | Joins Pass 2's historical records and index limitations with Burn Batch 01's preserved evidence corpus. | Future programmes can distinguish extant evidence from newly discovered questions. |
| **AE-07 — External evidence boundary** | No user interviews, adoption measurements, deployment validation, or market comparisons were conducted. | Keep these questions open for appropriately commissioned evidence instead of treating scenario analysis as observation. |

## 7. Pass 4 conclusion

The failure and success scenarios share one central dependency: adoption turns on whether a newcomer can connect Chorais's identity, first usable workflow, actual maturity scope, and governance value. The repository contains assets consistent with a credible success trajectory—deterministic execution claims, a declarative language pipeline, inspectability, governance boundaries, reusable ecosystem forms, and preserved decision lineage. It also contains evidence consistent with a failure trajectory—identity variation, first-contact path friction, uneven author discoverability, scaffold/maturity ambiguity, and history maps that do not consistently expose later work.

These are comparative, conditional readings of repository evidence. No scenario is a forecast, no owner is reassigned, and no work is commissioned by this report.

**Pass 4 is complete.** This report records adoption conditions and evidence boundaries only. It makes no adoption recommendation or authority decision.
