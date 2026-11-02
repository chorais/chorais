# Burn Batch 02 — Contributor and Adoption Reality Audit

| Field | Value |
|---|---|
| **Review** | Chorais Strategic Review Programme |
| **Pass** | 1 — Contributor and Adoption Reality Audit |
| **Status** | Complete; awaiting confirmation before Pass 2 |
| **Purpose** | Record how contributor-facing repository surfaces appear to a newcomer. This is evidence generation, not an architecture, implementation, security, performance, or release review. |

## 1. Scope and evidence method

This pass treats the Burn Batch 01 evidence as existing context. It does not repeat the architectural consistency or ADR analysis. The audit sampled the repository root README, root contributor file, documentation indexes, getting-started and quickstart guides, contributor/architecture/governance/ADR landing pages, and the provider/blueprint ecosystem entrypoints. Relative links were checked for this scoped set.

The six personas below are analytical perspectives, not people interviewed or usability-test participants. “Likely” describes an evidence-based first impression from repository material; it is not a measured user outcome. The link check is scoped, not a repository-wide broken-link census. No claim is made about externally hosted documentation content or rendered navigation not present in the inspected repository files.

Burn Batch 01 remains the source for architectural authority and status distinctions. For example, AF-02 and AF-06 in [Burn Batch 01 Authority Findings](../architectural-evidence-review-2026/BURN-BATCH-01-AUTHORITY-FINDINGS.md) record that RegistryHub's definitive-entrypoint status is Not Yet Proven and that decision status is distinct from implementation maturity. This pass considers how visible those distinctions are to a new reader.

“Likely Owning Programme” is an evidence-routing hypothesis, not a work assignment. DX is a recognized future consumer/candidate in Burn Batch 01; its appearance here does not create DX ownership. No newly discovered architectural concern or unassigned adoption owner was established from this sampled evidence.

## 2. Contributor Journey Report

### First contact

The root [README](../../../README.md) gives a strong and specific identity: a governance-first, deterministic execution engine for the Chord language. It foregrounds replay, a frozen API surface, provider binding, MCP, a detailed pipeline, Presence, HITL, and multiple command-line entrypoints. This makes the project's ambition and technical vocabulary visible immediately.

The first impression is less consistent after the opening. The [Getting Started guide](../../../docs/guides/getting-started.md) calls Chorais a “distributed execution platform”; the package metadata calls `chorus-runtime` a “Chorus and Scena runtime, parser, and execution stack”; the installation quickstart lists several related command products. A newcomer could reasonably be uncertain whether Chorais is primarily a runtime, a language platform, a distributed orchestration product, or the umbrella for an ecosystem. These descriptions may be compatible, but the relationship is not made explicit in the first-contact sequence.

### Persona journeys

| Persona | Likely first path in the repository | What is readily understandable | Likely point of friction or misconception |
|---|---|---|---|
| **Senior Architect** | Root README → [Documentation Index](../../../docs/index.md) → [Architecture](../../../docs/design/architecture/README.md) → [ADRs](../../../docs/adr/README.md) / [Governance](../../../docs/governance/README.md) | The README foregrounds determinism and governance; contributor navigation exposes architecture, ADR, governance, and tranche categories. | The README's index path is `docs/INDEX.md`, but the checked-in index is lowercase `docs/index.md`. The ADR landing page is a curated starting point, not a complete status index, as Burn Batch 01 already established. |
| **Staff Engineer** | Root README → [For Contributors](../../../docs/for-contributors.md) → architecture and tranche links | Contributor navigation has a broad map to architecture, governance, ADRs, tranches, and named ecosystem areas. | The guide is extensive and organized by topic/programme artefact rather than by a short “first contribution” sequence. The root [CONTRIBUTING.md](../../../CONTRIBUTING.md) emphasizes canon refresh and CLI pipeline behavior, while the docs contributor guide carries the broader navigation map. |
| **Mid-Level Engineer** | [Getting Started](../../../docs/guides/getting-started.md) or [Installation Quickstart](../../../docs/installation-and-guides/QUICKSTART.md) → sample `.chord` → commands | A runnable path and a simple example are supplied; command names and pipeline layers are explained. | Two guides provide different prerequisites and framing, and the quickstart's local links include paths that do not exist relative to its location. Runtime, language, and ecosystem layers are described differently across guides. |
| **Open Source Contributor** | Root [CONTRIBUTING.md](../../../CONTRIBUTING.md) → [For Contributors](../../../docs/for-contributors.md) → relevant category landing page | Contribution-related documentation exists in both the root file and docs navigation; specialized notes cover docs, providers, IDEs, and ecosystem categories. | The root contributor file reads as a canon/test and CLI workflow note, not a general contribution guide. A newcomer must discover the second, more comprehensive guide through another navigation path. |
| **Plugin Author** | Root README → ADR landing page or search for “plugin” → [ADR-0101](../../../docs/adr/ADR-0101-plugin-distribution-manifest-identity.md) | The repository contains a ratified plugin distribution, manifest, identity, registration, and lifecycle model; it explicitly distinguishes unrelated web/editor plugin mechanisms. | The scoped documentation search surfaced architecture/governance material rather than one obvious practical author onboarding path. A reader must distinguish the ADR-defined distributed Plugin from other uses of “plugin” and infer which implementation state is current. |
| **Product Evaluator** | Root README → quickstart/install links → maturity and capabilities | The root claims Beta v0.14.x and presents a wide feature set; a quickstart exists. | Install/index links and maturity/version signals do not form one clearly validated evaluator journey. The README says `INSTALL.md` and `docs/INDEX.md`; those exact paths are absent, while installation guidance and the index exist under different paths/casing. `pyproject.toml` identifies package version 0.1.0; the relationship to the README's Beta v0.14.x is not explained by these surfaces. |

### Repository navigation and information location

**Recognizable entrypoints:** Root README, `docs/index.md`, `docs/for-contributors.md`, `docs/adr/README.md`, `docs/governance/README.md`, `docs/design/architecture/README.md`, and ecosystem catalogues each provide an identifiable start for a particular information class.

**Competing maps:** The root README points to `docs/INDEX.md`, `PROJECT_STRUCTURE.md`, and root `INSTALL.md`; the actual documentation index is `docs/index.md`, and installation guidance is at `docs/installation-and-guides/INSTALL.md`. The `docs/index.md` describes an older organization with “Audits,” “Phases,” and “Deliverables,” whereas `docs/for-contributors.md` gives a current category/programme-oriented route into architecture, ADRs, governance, tranches, and ecosystem catalogues. The exact relationship between these maps is not apparent from first contact.

**Information hidden in specialized locations:** The architectural distinction between Host/Boundary/Engine, RegistryHub scope, plugin identity, and query semantics is primarily discoverable through ADRs and linked supporting records. The project overview introduces some of the vocabulary but does not offer a compact route from product description to authoritative meaning and current maturity.

**Ecosystem shape:** `ecosystem/` contains multiple substantial catalogue/library README entrypoints, including blueprints and provider capability catalogues. No top-level `ecosystem/README.md` was present in the checked paths. The categories are structured and cross-linked once found; their relationship to a prospective plugin/provider author's first task is less immediately visible.

## 3. Adoption Barrier Register

“Barrier” here means a plausible source of extra orientation work, not a demonstrated cause of adoption failure.

| ID | Barrier and evidence | Current Status | Likely Owning Programme | Evidence Value | Future Utility |
|---|---|---|---|---|---|
| **AB-01** | **Project identity has multiple unconnected framings.** Root README: governance-first deterministic execution engine; getting-started guide: distributed execution platform; package description: Chorus/Scena runtime, parser, execution stack. | Partially Evidenced Concern | DX; ECOS | High | Positioning and onboarding consistency evidence. |
| **AB-02** | **First-run references diverge from checked-in paths.** Root README links to absent root `INSTALL.md`, `PROJECT_STRUCTURE.md`, and `docs/INDEX.md`; corresponding installation/index documents exist at other paths/casing. | Discoverability Concern | DX | High | A concrete first-contact journey and documentation-link check baseline. |
| **AB-03** | **Two getting-started routes do not establish one canonical path.** They differ in audience framing, prerequisites, and command descriptions; the installation quickstart also links to several missing relative targets. | Discoverability Concern | DX | High | Future onboarding work can distinguish installation, first program, runtime, and contributor paths. |
| **AB-04** | **Contribution guidance is split by location and purpose.** Root `CONTRIBUTING.md` covers canon status and CLI behavior; `docs/for-contributors.md` provides broader architecture, governance, ADR, tranche, and ecosystem navigation. | Partially Evidenced Concern | DX; FM-M4 | Medium–High | Preserves evidence about which contributor journey different entrypoints currently serve. |
| **AB-05** | **Plugin author entry is architecture-first in the scoped documentation.** ADR-0101 defines a detailed governance/identity model, but the sampled contributor navigation does not surface a practical plugin-author journey as a single obvious entry. | Adoption Concern | ECOS; DX | High | Future ecosystem onboarding evidence, while keeping the ADR's normative scope distinct. |
| **AB-06** | **Product maturity and package version are not reconciled for evaluators.** README says Beta v0.14.x, while package metadata says 0.1.0; inspected surfaces do not explain their relation. | Partially Evidenced Concern | DX; RC | High | Evaluator-facing maturity and release-surface context. |
| **AB-07** | **Ecosystem navigation is distributed among peer catalogues.** Several catalogue/library READMEs exist, but no top-level `ecosystem/README.md` was present in the checked paths to explain their relationship. | Discoverability Concern | ECOS; DX | Medium–High | Orientation evidence for plugin, provider, blueprint, and ecosystem contributors. |
| **AB-08** | **Authoritative meaning and present state require cross-reading.** Product claims are prominent, while detailed architectural boundaries and status distinctions are in ADRs, governance documents, and audit records. | Partially Evidenced Concern | DX; FM-M4; ECOS | High | Future context-preservation work can link product capability claims to authority and maturity evidence without re-performing analysis. |

## 4. Discoverability Findings Register

| ID | Finding and evidence | Current Status | Likely Owning Programme | Evidence Value | Future Utility |
|---|---|---|---|---|---|
| **DF-01** | **The repository has several strong category landing pages.** ADR, governance, architecture, contributing, blueprint, and provider-catalogue pages explain their scope and link to adjacent categories. | Already Assigned Concern | DX; ECOS | High | Preserve useful navigation structures as a baseline, not just defects. |
| **DF-02** | **The root README's named documentation entrypoints are partly stale or path-inaccurate.** Exact checked paths for `INSTALL.md`, `PROJECT_STRUCTURE.md`, and `docs/INDEX.md` are absent. | Discoverability Concern | DX | High | Reproducible first-contact link evidence. |
| **DF-03** | **The documentation index's declared map differs from the contributor guide's map.** One is category/phase-based and carries a stated total of 798; the other links ADR, governance, architecture, tranches, and ecosystem areas. | Discoverability Concern | DX | High | Historical/current navigation comparison and index ownership context. |
| **DF-04** | **Architectural and governance discovery is possible but requires navigating multiple source types.** Architecture landing page points to data model and invariants; governance and ADRs have separate landings; cross-cutting authority status is not a single newcomer-facing route. | Partially Evidenced Concern | DX; FM-M4; GOV | High | Future authority discoverability map, keeping source authority visible. |
| **DF-05** | **Plugin-specific terms are discoverable in ADR-0101, but practical adoption context is not surfaced by the sampled entrypoints.** ADR-0101 itself warns that “plugin” is used loosely elsewhere. | Adoption Concern | ECOS; DX | High | Concept-to-authoring map and preservation of non-equivalent plugin meanings. |
| **DF-06** | **Provider and blueprint catalogue structures are well-indexed internally.** Their README pages expose taxonomy, usage, maintenance, categories, examples, governance, and cross-links. | Already Assigned Concern | ECOS | Medium–High | Identify reusable catalogue patterns for future ecosystem contributors. |
| **DF-07** | **Historical and authority context exists in separate archives and state records.** Burn Batch 01's audit archive and existing `.fugue`/authority artefacts are not prominent in the root contributor journey. | Partially Evidenced Concern | FM-M4; DX | Medium–High | Future repository archaeology and context-retention maps. |

## 5. Concept Discovery

| Discovery band | Concepts | Evidence-based interpretation |
|---|---|---|
| **Easy to discover** | Chord execution, CLI quickstart, determinism/replay claims, examples, Presence, ADR/governance/architecture category existence | Root README and getting-started guides emphasize these, though paths and scope differ. |
| **Difficult to discover** | Relationship among Chorais, Chord, Chorus, Sutarti, Cognition, Presence, and Ensemble; authoritative maturity; current plugin/provider author path; the difference between architecture decisions and implementation evidence | Concepts appear across product copy, package metadata, guides, ADRs, and ecosystem catalogues without a single newcomer-facing orientation map in the sampled sources. |
| **Requires prior context in the sampled journey** | Why Registry and RegistryHub differ; which “plugin” lifecycle applies; which query surface is meant; how programme ownership relates to technical authority; how to interpret Accepted/Ratified/Implemented/Demonstrated/Operational | Burn Batch 01 documented these distinctions, but the ordinary first-contact routes do not foreground all of them. This is a discoverability observation, not a claim that definitions are absent. |

## 6. DX Evidence Catalogue

| Evidence Package | Why It Matters | Future Use |
|---|---|---|
| **DX-E-01 — First-contact path and exact-link inventory** | Captures broken/misdirected README and quickstart paths and multiple competing entrypoints with checked target paths. | A future DX tranche can measure changes against the same newcomer-facing surfaces. |
| **DX-E-02 — Contributor journey split** | Root CONTRIBUTING and docs/for-contributors serve different apparent roles; onboarding and category guidance are distributed. | Preserves the actual contributor routes for developer-experience evaluation. |
| **DX-E-03 — Product identity and maturity vocabulary** | Root README, getting-started prose, and package metadata frame product identity/version differently. | Future positioning and release documentation can make the relationship legible without changing product or release authority. |
| **DX-E-04 — Concept discovery map** | High-centrality terms are present but often require ADR or governance context to interpret correctly. | Documentation navigation, glossary discovery, and contributor onboarding. |
| **DX-E-05 — Plugin/provider entry journey** | Structured ecosystem catalogue material exists, while a practical plugin-author path was not apparent in the sampled navigation. | Ecosystem onboarding evidence and author journey validation. |

## 7. Evidence limits and status discipline

- The personas were not interviewed; journey conclusions are inferred from inspected repository surfaces.
- The broken-link results apply to the root README, selected guides, and contributor/ecosystem entrypoints examined here. They are not a site-wide link audit.
- A missing top-level index does not prove that no community, external site, or informal route exists.
- No plugin/provider was authored or installed as part of this pass.
- The maturity/version discrepancy is reported as unexplained in the sampled evidence, not as a release error.
- Burn Batch 01 findings remain evidence, not new requirements or assignments. In particular, architectural uncertainty is not recast as an adoption defect.

## 8. Pass 1 conclusion

**Observed:** Chorais offers a compelling, technically detailed first-contact identity and a substantial set of navigation surfaces. Several strong architecture, ADR, governance, and catalogue landing pages already exist.

**Observed:** The sampled newcomer paths are fragmented: README targets do not consistently match current paths; multiple guides provide different routes; project identity and maturity appear in different forms; and practical plugin/provider entry is less obvious than the underlying ecosystem structure.

**Inferred:** The main adoption evidence from this pass is about orientation cost and interpretive load, not missing capability. The repository asks a newcomer to reconcile product vocabulary, index structure, source authority, and lifecycle status across multiple document families.

**Unresolved:** This pass does not measure real user comprehension or adoption outcomes, validate the hosted documentation site, or establish which entrypoint is intended to be canonical.

**Pass 1 is complete.** This report records evidence for later passes; it does not prescribe changes or reassign work.
