# AS-T1-D4-REFINEMENT-01 — Project Scope Assessment & D4 Refinement

## ADR-SKILLS / AS-T1 — Architectural Assessment (Commission D4-REFINEMENT-01)

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-SKILLS |
| Tranche | AS-T1 — ADR Capability Suite Design & Specification |
| Commission | D4-REFINEMENT-01 — D4 Refinement & Project Scope Assessment Commission (Status: AUTHORISED, 2026-11-04) |
| Deliverables | D4-R1…D4-R7 (single consolidated assessment record) |
| Status | ASSESSMENT COMPLETE — determination rendered; modifies nothing (assessment only) |
| Type | Architectural Assessment |
| Determination | **D4 AMENDMENT** (§D4-R7); FM-M6 assessed justified as non-binding successor work |
| Authority Basis | D4-REFINEMENT-01 Commission; AS-T1 Opening Commission; DECOR-ADR-SKILLS.T1 (R1–R8); Fugue Governance Core §8 (Project Artefacts record class, v1.1) |
| Recorded By | Fugue agent (executor session ADR-SKILLS-T1-OPEN-01), 2026-11-04 |
| Record Date | 2026-11-04 |

---

# Recording Note

This record discharges commission D4-REFINEMENT-01 in full. It modifies nothing: AS-T1-D4 remains PROPOSED, and all skill/repository/methodology artefacts are untouched (commission Explicit Non-Goals honoured). Every load-bearing claim is evidence-verified with locators (§Evidence); inferences are labelled. The determination is advisory to authority per CR-05 — ratification remains external.

---

# Evidence Population (verified this session)

| # | Evidence | Locator | Verified |
|---|---|---|---|
| E1 | Governance Core v1.1 (2026-10-15) introduced a fifth record class **Project Artefacts** (§8): "durable, project-scoped, non-authoritative context/positioning/configuration artefacts", with Precedence / Non-Binding / Consumption / Contradiction rules | `.agents/skills/fugue-governance/SKILL.md` §8 Record-Class Model; §Governance Changelog v1.1 | Yes (grep) |
| E2 | Project Artefacts record class is explicitly non-operational: "Immediate behavioural effect: none. Skills consume Project Artefacts only when future skill integrations define those behaviours" | Governance Changelog v1.1 (same file) | Yes (grep) |
| E3 | Record-class model recognises exactly: Working State `.fugue/state/`; Programme Records `.fugue/history/` + `docs/`; Ratified Records; Archived Records `archive/`; Project Artefacts (informative) — **no project-scoped working-artefact class exists** | fugue-governance SKILL.md §8; FUGUE_ARCHITECTURE_V1.md §3 | Yes (grep/read) |
| E4 | Project-scoped artefacts already populate `.fugue/` root: `project-roadmap.md` (self-declared project-level positioning artefact, generated 2026-10-15), `repository-map.md`, `codebase-guide.md`, `FUGUE_ARCHITECTURE_V1.md`, `fugue-config.yaml`, `future/` (deferred-concern register: future-concern-register.md, programme-mapping-register.md, tranche-opening-constraints.md + domain subdirs) | `.fugue/` and `.fugue/future/` listings; project-roadmap.md header (read) | Yes (listed/read) |
| E5 | `.fugue/programmes/INDEX.md` is a project-level cross-programme discovery surface (FM-M5-APPLICATION-02) — derived, non-authoritative | Registry header + discipline R-1…R-6 (read this session) | Yes (read) |
| E6 | Accepted ADRs already record cross-cutting provenance informally: ADR-0101 header `Origin: Plugin Architecture Authority Discussions Topic 1 + ECOS-E Preparatory Evidence Review`; ADR-0106 records ratification `AD-ADR-0106-RATIFICATION-01` and self-identifies as "the final planned ADR in the Plugin Architecture Programme" | `docs/adr/ADR-0101…` head; `docs/adr/ADR-0106…` §1 (read) | Yes (read) |
| E7 | The ADR corpus is project-level while its producers are programme-scoped: ECOS-D tranche deliverables (ECOS-D-1…D-7, plugin/capability architecture) live in `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/`; the ADRs they produced live in `docs/adr/` | `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/` listing; `docs/adr/` listing | Yes (listed) |
| E8 | Programme state domains are Priority-1, machine-consumed lifecycle evidence consumed by fugue-tranche-open (STOP on ACTIVE marker) and fugue-reconcile (requires ACTIVE marker) | `.agents/skills/fugue-tranche-open/SKILL.md`, `.agents/skills/fugue-reconcile/SKILL.md` fundamental rules (verified in prior FM-M5 evidence, M5-D1 §2 E13) | Yes (prior-verified) |
| E9 | `.fugue/work/` does not exist; no `.fugue/` surface other than state/history/programmes/future + root artefacts | `.fugue/` listing (this session) | Yes (listed) |
| E10 | Dormant-programme precedent: ADR-GOV domain is frozen at OPEN · DORMANT (dormancy marker Priority-1; no mutation permitted) — a programme domain cannot host new working artefacts without violating dormancy discipline | `.fugue/state/adr-gov/programme-dormancy.md` (dependency, read-only) | Yes (established corpus state) |

---

# D4-R1 — Project Scope Assessment (A-01, A-02)

## Finding: Project Scope exists as a record class, not as an operational model

The corpus demonstrates that Fugue already formalised **half** of Project Scope:

| Dimension | Status | Evidence |
|---|---|---|
| Project Artefacts as records | **Formalised** — fifth record class, v1.1 (2026-10-15), with precedence/consumption/contradiction rules | E1, E2 |
| Project Artefacts as operational state | **Deliberately absent** — "no skills modified; no lifecycle behaviours mandated" | E2 |
| Project-scoped *working artefacts* (transient, authority-relevant) | **Absent** — no record class, no placement, no ownership model | E3, E9 |
| Project → Programme hierarchy | **Implicit** — registry (E5), roadmap (E4) and dormancy records all navigate project↔programme relations informally | E4, E5, E10 |
| Project-level authority acts | **Emerging informally** — AD-ADR-0106-RATIFICATION-01 ratified a project-corpus ADR; programme-close directives act at project level | E6 |

**Conclusion (A-01):** the canonical hierarchy **Project → Programme → Tranche → Work Unit** is already operative in observed behaviour but is formalised only at its middle two levels. Project is a record class without a scope model; Work Unit has no project-level analog for cross-cutting work. The hierarchy *should* become a first-class Fugue concept — but its formalisation is framework-lifecycle methodology work (see D4-R7), not ADR-capability work.

## Project-scope decision rule (A-02)

An artefact is **project-scoped** rather than programme-scoped when **all** of the following hold (evidence-classified: analytical, grounded in E1–E10):

1. **Span** — it concerns the repository/architecture as a whole, or spans multiple programmes/tranches
2. **Ownership** — no single programme owns its lifecycle
3. **Survival** — it must remain meaningful when its producing programme closes, retires or becomes dormant (test: ADR-GOV is dormant, yet the architectural corpus it shaped remains live — E10, E7)
4. **Authority basis** — its disposition authority is project/authority-level, not programme-tranche-level (test: ADR-0106 ratified by a project-corpus authority disposition, E6)

Artefact classes that satisfy the rule today (A-02 particular attention):

| Class | Project-scoped? | Basis |
|---|---|---|
| Cross-cutting ADRs (accepted corpus, `docs/adr/`) | Yes | E6, E7 |
| Candidate ADRs (proposed `.fugue/work/adr-candidates/`) | Yes — see D4-R3 | E9; promotion target E6 |
| Architecture studies / repository-wide concerns | Yes (as realised in `future/` register, E4) | E4 |
| Roadmap / strategic direction | Yes — already formalised as Project Artefacts (E1, E4) | E1 |
| Multi-programme outputs | Yes (registry is the existing example, E5) | E5 |

# D4-R2 — Project Artefact Model

Four project-scoped artefact strata, reconciling the existing v1.1 record class with the proposed model:

| Stratum | Nature | Authority | Existing formalisation |
|---|---|---|---|
| **Project Artefacts** (records) | Durable, informative context/positioning/config | Non-binding; amended via owning mechanism or explicit user approval | ✅ Governance Core §8 v1.1 |
| **Project Working Artefacts** (transient) | In-flight project-scoped work products — **candidate ADRs** are the first identified instance | Owned by project scope; dispositioned by authority act | ❌ absent — D4's `.fugue/work/` gesture |
| **Project Discovery Surfaces** (derived) | Cross-programme navigation (registry; future: project index) | Derived, non-authoritative | ✅ registry (FM-M5-APPLICATION-02) |
| **Project Corpus** (authoritative content) | The repository's architectural record — `docs/adr/` | Authority-gated | ✅ existing repository rule (Fugue Architecture v1 §4) |

The gap is exactly one stratum: **Project Working Artefacts**. This is what `.fugue/work/` was reaching for without a scope model behind it.

# D4-R3 — Candidate ADR Ownership Model (A-03)

| Model | Definition | Assessment |
|---|---|---|
| **P — Programme-owned** (`.fugue/state/<programme>/`) | Candidates live in the originating programme's state domain | **REJECTED.** State domains are Priority-1 machine-consumed lifecycle evidence (E8); mixing transient drafts pollutes state semantics and reconcile/tranche-open consumption. Dormant/frozen domains (ADR-GOV, E10) cannot host new artefacts without violating dormancy discipline. Cross-cutting ADRs would require artificial programme ownership — an A-04 violation. |
| **X — Project-owned** | Candidates are Project Working Artefacts: owned by Project scope, placed in a project-scoped working surface, provenance mandatory | **PREFERRED.** Ownership symmetry with the promotion target (`docs/adr/` is project corpus, E6/E7); survives programme closure/dormancy; supports cross-cutting provenance naturally. |
| **R — Repository-owned** (D4's original framing) | Candidates exist at a repository-level surface without scope ownership | **REJECTED as ownership, RETAINED as placement.** "Repository" is not an ownership construct in Fugue's model; unscoped placement creates dual-authority ambiguity (who disposes, who promotes). |

**Determination:** placement and ownership converge once Project Scope is recognised — **Model X ownership over Model R placement**. Concretely: `.fugue/work/adr-candidates/` is retained (pragmatic: single project today; E9), but re-scoped as **project-owned Project Working Artefacts** with mandatory provenance metadata. This is the D4 Amendment (§D4-R7).

# D4-R4 — Project Scope Schema (A-05) *(draft form — adoption is application work)*

Preferred form (extends the commission's illustrative schema; governance-aware):

```yaml
project:
  id: chorais
  name: Chorais
  mission: "<project vision — by reference to project-roadmap.md, not duplicated>"

  discovery:                      # Project Discovery Surfaces (derived, non-authoritative)
    programme_registry: .fugue/programmes/INDEX.md
    repository_map: .fugue/repository-map.md
    roadmap: .fugue/project-roadmap.md

  artefacts:                      # Project Artefacts record class (Governance Core §8; informative)
    - .fugue/FUGUE_ARCHITECTURE_V1.md
    - .fugue/codebase-guide.md
    - .fugue/future/              # deferred-concern / programme-mapping registers

  working_surfaces:               # Project Working Artefacts (transient; owned by project scope)
    adr_candidates:
      location: .fugue/work/adr-candidates/
      ownership: project
      provenance: required        # origin block mandatory (see below)

  programmes: []                  # by reference to programme_registry — never duplicated
  active_tranches: []             # by reference to programme state domains — never duplicated

  architectural_concerns: []      # cross-cutting, project-level (consumed by future/ register)
  roadmap: []                     # positioning only — non-binding (§8 rules)

  repository_assets:
    adr_corpus: docs/adr/         # Project Corpus; authority-gated (Fugue Architecture v1 §4)

  governance_dependencies:
    - fugue-governance-core
    - fm-m5-capability           # dormancy/registry — consumed, never modified (R2)
```

Candidate provenance block (mandatory per D4-R3):

```yaml
provenance:
  origin: programme | authority-act | strategic-work | unaffiliated
  source_refs: []                 # programme/tranche/work-unit/authority act, by reference
  created: <date>
  disposition_authority: external  # always — CR-05
```

**Status:** draft. Schema adoption, placement of the canonical file (e.g. `.fugue/project-scope.yaml`) and its owning mechanism are **application work outside AS-T1's remit** — they belong to the successor formalisation effort (§D4-R7) or an authority-directed application act. This assessment delivers the preferred form only.

# D4-R5 — Repository Mapping Analysis (A-06)

Mapping of current `.fugue/` artefacts into the proposed hierarchy (evidence: §Evidence E3–E5, E9):

| Artefact | Hierarchy level | Class under proposed model |
|---|---|---|
| `FUGUE_ARCHITECTURE_V1.md` | Project | Project Artefact (already §8-classed; note placement decision 2026-10-06) |
| `project-roadmap.md` | Project | Project Artefact — positioning, non-binding (self-declared; E4) |
| `repository-map.md`, `codebase-guide.md` | Project | Project Artefacts — repository understanding |
| `fugue-config.yaml` | Project | Project Artefact — configuration |
| `future/` (concern register, mapping register, tranche-opening constraints) | Project | Project Artefacts — deferred/strategic parking (E4) |
| `HISTORY_MIGRATION_REPORT.md`, `PROJECT-ROADMAP-INTEGRATION-PROPOSAL.md`, `READINESS_DETERMINE_…INTEGRATION_REPORT.md`, `ROADMAP_ADDENDUM_CR1_RESOLUTION.md` | Project | Project Artefacts — historical/integration reports |
| `programmes/INDEX.md` | Project | Project Discovery Surface (derived) |
| `state/<programme>/` domains | Programme | Programme Working State (Priority-1) |
| `.fugue/state/` **root** files | Programme (ECOS) — *known placement anomaly, recorded in registry* | Programme Working State (pre-programme-local placement) |
| `history/governance/<programme>/`, `history/ECOS-…/` | Programme / Tranche | Programme Records |
| `docs/adr/` | Project | Project Corpus (repository content; authority-gated) |
| *(none yet)* | Project | **Project Working Artefacts — the empty stratum `.fugue/work/` would fill** |

**Finding:** the repository already contains four of the five strata; only Project Working Artefacts is unformalised. `.fugue/work/` is therefore not an alien intrusion but the *missing stratum arriving without its model*.

# D4-R6 — Required Skill Amendments (A-07) *(mandatory section)*

Assessed for a formalised Project Scope (Project as first-class concept + Project Working Artefacts stratum). **No amendment is made by this assessment**; the table is the impact determination. All Fugue skill amendments require separate authority acts (established application discipline — FM-M5-APPLICATION precedent).

| Skill | Current behaviour | Required behaviour (if formalised) | Migration impact | Compatibility concerns |
|---|---|---|---|---|
| `fugue-governance` | §8 defines Project Artefacts (informative record class) | Recognise the Project → Programme → Tranche → Work Unit hierarchy; add **Project Working Artefacts** as a sixth class or a §8 subclass (transient, owned by project scope, dispositioned by authority) | Core §8 amendment via application act; changelog entry | Additive; dormancy (D-1), registry discipline and precedence rules untouched |
| `fugue-startup` | Discovers programmes via registry + state domains | Consult project scope model for project-level context and working surfaces during briefing | Low — additive discovery step | None; registry remains authoritative for programme discovery |
| `fugue-tranche-open` | Opens tranches; writes programme state domains; no ADR awareness | Optionally record originating tranche ID in candidate provenance when authoring occurs within a tranche | Low — provenance convention only | Compatible with R5/D5; state-domain semantics untouched |
| `fugue-programme-open` | Opens programmes; writes registry rows | Link opened programmes to the project scope model (by reference) | Low | Registry R-2 write points unchanged |
| `fugue-reconcile` | State-domain authoritative; consumes active-tranche marker | **No behavioural change** — candidates are not programme state | None | Fully compatible |
| Registry (`INDEX.md` discipline) | Rows only at state-changing acts (R-2) | Optional: surface the candidate area in discovery. **Requires registry-discipline review** — R-2's write-point rule would need an authority amendment before any candidate-related row exists | Medium | Must not evolve into dual-authority over ADR candidates; discovery-only |
| ADR skills (AS-T2 outputs) | Not yet implemented | Implement directly against the **amended** D4 (project-owned candidates, provenance mandatory) | None — in-remit | Direct consumer of this assessment |
| Roadmap/positioning skills (readiness-determine, future planning) | Consume project roadmap as §8 Project Artefact | Posture unchanged; schema (D4-R4) makes project↔programme linkage explicit | Low | §8 non-binding rules fully apply |

**Boundary note:** none of these amendments fall within ADR-SKILLS's authority (IC-4/IC-6 — project-local ADR skills only; no governance modification). They are recorded as impact determination only.

# D4-R7 — Recommendation

Exactly one determination is rendered:

## **D4 AMENDMENT**

AS-T1-D4 shall be amended, within ADR-SKILLS's remit and subject to authority ratification, as follows:

| # | Amendment |
|---|---|
| DA-1 | Candidate ADRs are re-scoped from "repository-level working artefacts" to **Project Working Artefacts — owned by Project scope** (Model X ownership; D4-R3) |
| DA-2 | Placement retained: `.fugue/work/adr-candidates/` (Model B's location survives; pragmatic for the single-project present; E9) |
| DA-3 | **Provenance becomes mandatory**: every candidate carries the origin block (D4-R4) — origin class, source references by reference, date, external disposition authority |
| DA-4 | Cross-cutting ADRs (A-04) originate, are owned and are promoted as project-scoped artefacts; provenance names participating programmes/tranches/authority acts by reference without forcing programme ownership — matching live corpus practice (ADR-0101 Origin field, E6) |
| DA-5 | Promotion preserves provenance into the accepted ADR header (formalising existing practice, E6) |
| DA-6 | Supersession metadata and candidate naming rules are confirmed as D5 deliverable content (carried from D4 §12 V-4) |

**FM-M6 assessment (non-binding, informational):** the formalisation of Project Scope as a first-class Fugue concept — hierarchy, Project Working Artefacts class, schema adoption, and the skill amendments of D4-R6 — is assessed as **justified successor framework-lifecycle work** of FM-M5 scale and character (a lifecycle/scope extension, not governance expansion). It is **not required for AS-T1 closure**: the D4 Amendment resolves the ADR-capability need in-remit, and the methodology formalisation is severable. Recorded as a candidate successor recommendation for authority; no FM-M6 is created by this assessment (commission non-goal honoured).

## Key Architectural Question — explicit answer

> **Is `.fugue/work/` a genuine repository concern, or a symptom of an unformalised Project Scope concept already emerging within Fugue?**

**Both — and the symptom reading is the primary one.** The evidence shows Project Scope already emerging across the corpus: a formal Project Artefacts record class (v1.1, E1), a project roadmap (E4), a project-level programme registry (E5), a project-scoped deferred-concern register (E4), and a project-level authoritative ADR corpus fed by programme-scoped producers (E6, E7). What is missing is the operational stratum between "informative project artefacts" and "programme state": **Project Working Artefacts**. `.fugue/work/` is the genuine placement for that stratum's first instance (candidate ADRs), but proposed without scope ownership it was a symptom; re-scoped under project ownership with mandatory provenance it becomes the stratum's correct first citizen. Placement: retained. Ownership: Project. Formalisation: successor work, justified.

---

# Executor Observations (informational, non-authoritative)

| # | Observation | Disposition path |
|---|---|---|
| O-1 | The determination is advisory (CR-05). Ratification of the D4 Amendment (DA-1…DA-6) and of the FM-M6 successor recommendation rests with authority. | Authority ratification; D4 record remains PROPOSED until then |
| O-2 | ADR-GOV untouched (OPEN · DORMANT; dormancy marker read-only); FM-M5 capability untouched (R2); no skill, repository structure or governance artefact modified (commission non-goals + IC-4/IC-6 verified). | None — boundary compliance at assessment |
| O-3 | Cumulative ratification register now: ED-1…ED-6 (D3A), RV-1…RV-3 (D4, with RV-2 superseded in substance by DA-1/DA-2 — `.fugue/work/` retained but re-scoped), DA-1…DA-6 (this assessment), plus the FM-M6 successor recommendation. | Track for reconciliation/closure |

---

End of AS-T1-D4-REFINEMENT-01 — Project Scope Assessment. DETERMINATION = D4 AMENDMENT