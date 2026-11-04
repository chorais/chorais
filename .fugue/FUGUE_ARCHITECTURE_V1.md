# Fugue Architecture — v1

**Version:** 1.0
**Date:** 2026-10-06
**Status:** Active — Fugue governance overlay for the Chorais repository
**Placement note:** held in `.fugue/` by tech-lead decision (2026-10-06) — the Fugue governance overlay is committed as a persistent repository artefact. `docs/architecture/`, `docs/design/`, and `docs/adr/` remain approval-gated areas; this Fugue artefact deliberately sits outside them. Fugue artefacts are governance overlays, not replacements for existing repository organisation.

---

## 1. Purpose

Fugue is the governance methodology under which the Chorais programme is
executed. It encodes how the repository is understood, how programme state is
reconstructed, how tranches are lawfully opened and closed, and how evidence,
authority, and confidence are handled by agents operating in this repository.

This document is the architecture record of the Fugue skill suite: what the
skills are, how they chain, what record classes and lifecycle rules they
enforce, and how they are bound to a single shared governance core.

---

## 2. The Fugue Skill Chain

```mermaid
flowchart TD
    GC[fugue-governance v1.0 - shared core] --> A
    GC --> B
    GC --> C
    GC --> E
    A[fugue-initialise v1.1] --> B[fugue-startup v1.1]
    B --> C[fugue-tranche-open v1.3]
    C --> D[Tranche work - agents and humans under tranche authority]
    D --> E[fugue-reconcile v1.0]
    E --> F[Closure and ratification - tech-lead authority]
    F --> B
```

- **fugue-initialise** teaches the repository: discovers structure, runs the
  repository interview, and generates `.fugue/codebase-guide.md`,
  `.fugue/repository-map.md`, and `.fugue/fugue-config.yaml`.
- **fugue-startup** reconstructs current programme state: initiative, tranche,
  open decisions, risks — producing `.fugue/state/` startup artefacts and
  Initial Decor.
- **fugue-tranche-open** performs the governed inter-tranche → active-tranche
  transition: verifies lawfulness, captures A1/A2/A3 authority grants, creates
  authoritative active-tranche working state and tranche DECOR, and promotes
  opening records into programme-record locations.
- **fugue-reconcile** prepares closure evidence: reconciles an active
  tranche's declared work against its recorded programme outputs, dispositions
  every item, and routes deferred items to recorded destinations. It never
  closes, ratifies, or commits.
- **Closure and ratification** remain a tech-lead authority decision, outside
  the suite. Fugue prepares and records evidence; people decide.

Every skill binds the shared governance core and is read-only unless its
mandate declares otherwise.

---

## 3. Record-Class Model

Canonical in the governance core (§7). Every artefact belongs to exactly one
class; classes are never blurred.

| Class | Location | Authority | Mutability |
|---|---|---|---|
| **Working State** | `.fugue/state/` | Staging artefacts. NOT authoritative programme records. Machine-consumable current-state. | Mutable by Fugue skills. |
| **Programme Records** | `.fugue/history/`, `docs/` | Authoritative record of programme evolution. | Mutable only while their tranche is open, and only for that tranche's recorded outputs. |
| **Ratified Records** | Programme-record locations of closed/ratified tranches | Authoritative and final. | Protected; amendable only with explicit user approval. |
| **Archived Records** | `archive/` | Legacy. | Always protected. Never modified. |

Promotion is the one-way act of copying content from working state into
programme records; after promotion the programme record is authoritative and
the working-state copy is a staging mirror.

### 3.1 Programme State Domains

Recorded under ADR-GOV-CLARIFICATION-01 (Programme State Domain
Normalisation, 2026-11-04):

- **State ownership.** Every governed programme owns a dedicated state
  domain `.fugue/state/<programme-id>/`. State ownership belongs to the
  programme — never to a tranche, work unit, or feature.
- **Programme responsibility.** A programme owns, maintains and retires its
  state domain. Tranches operate *within* their programme's state domain;
  they never own independent top-level state roots. Tranche-local working
  artefacts (active-tranche, startup-report, initial-decor, etc.) live in
  the programme's domain while the tranche is open and are retired into the
  tranche's preserved `state/` records at closure.
- **Expected layout.**

  ```text
  .fugue/state/
  ├── <programme-id>/          # live programme state domain
  │   ├── prior-tranche.md, tranche-map.md, programme inputs/reports …
  │   └── (retired domains held in place after programme close)
  ├── adr-gov/, adr-skills/, fm-m5/   # retired/retained programme domains
  └── fm-29-validation/        # adjacent working-state domain (not a programme)
  ```

- **Root-level state.** The `.fugue/state/` root holds only non-programme
  artefacts held in place (HITL-3 retirement records) or adjacent
  non-programme working-state domains. No live programme's operational
  state resides directly beneath `.fugue/state/`.
- **Scope.** This rule records repository structure only. It introduces no
  new lifecycle semantics, authority semantics, or programme definitions
  (FM-M6 Project Scope formalisation remains a recorded future concern,
  not authorised).

---

## 4. Lifecycle Rules

Canonical in the governance core (§8); enforced without exception:

- Programme records remain mutable while their tranche is open; once a tranche
  is ratified and closed, its records become protected.
- `archive/` is always protected; `docs/architecture/`, `docs/design/`, and
  `docs/adr/` require explicit approval before modification.
- Records are tranche-scoped: every record lives inside its owning tranche's
  directory (`.fugue/history/<BRANCH_NAME>/<TRANCHE_ID>/`); cross-tranche
  references are citations (`path + locator`), never duplication.
- Test results belong in `tests/results/<BRANCH_NAME>/<TRANCHE_ID>/`;
  fixtures in `tests/fixtures/<purpose>/`; system contracts carry the
  `-contract.md` suffix; architecture decisions are ADRs in `docs/adr`.
- Standing pauses and inherited rulings remain in force until explicitly
  lifted by recorded authority.
- Programme dormancy is a first-class lifecycle state (FM-M5, adopted via
  FM-M5-T1 M5-D3 AO-02, applied via FM-M5-APPLICATION-01): `DORMANT` is
  entered from `INTER-TRANCHE` by an explicit authority act recorded as
  `PROGRAMME-DORMANCY-01`, and exits only to `INTER-TRANCHE` via
  `PROGRAMME-RESTART-01` — there is no `DORMANT → ACTIVE` path. A programme
  carrying a completion determination may not enter dormancy (D-1: dormant
  ≠ retired). Canonical templates live in the governance core (§9).
- Programme discovery is served by the programme registry
  (`.fugue/programmes/INDEX.md`, FM-M5-APPLICATION-02): a derived,
  by-reference, one-read discovery surface for programme existence and
  lifecycle state. It is never authoritative — programme state domains
  remain the only authoritative programme state; on contradiction the
  state domain wins and a registry refresh is proposed, never self-healed.
  Registry rows are written only by the acts that change programme state.

---

## 5. Governance Core Binding

All Fugue skills bind `fugue-governance` (v1.0) — a reference skill read at
session start, never invoked directly. It carries the ten shared sections:
skill contract, evidence discipline, confidence framework, anti-hallucination
rules, contradiction handling, uncertainty handling, record-class model,
lifecycle rules, mutation discipline, and precedence.

- Skills specialise core concepts; where a skill is silent, the core governs;
  where a skill would weaken a core rule, the core wins.
- **Compatibility mode:** if the core cannot be read, the skill warns the
  user, continues under local rules, caps every confidence score at 70 (the
  HIGH band is unreachable), and reports the gap in its briefing.
- Skills keep their own workflow phases, confidence signal tables, and
  hard-stop declarations. The core is the floor, not the ceiling.

---

## 6. Evidence and Confidence Architecture

- **Evidence priority ladder (1–7):** explicit Fugue state → tranche
  artefacts → decision records → recent session logs → architectural
  artefacts → specifications → repository signals. Repository signals never
  override explicit documentation.
- **Citation discipline:** every conclusion, verdict, and disposition cites
  `<artefact path> <locator>`. Uncited verdicts are invalid.
- **Confidence framework:** score 0–100, levels HIGH (80–100) / MEDIUM
  (50–79) / LOW (0–49); threshold bands govern evidence sufficiency only.
- **Decoupling rule:** lawfulness gates (hard stops) are absolute and override
  threshold behaviour in both directions — a HIGH score never licenses
  proceeding past a hard gate, and a hard stop is never waived by score.
- **Anti-hallucination (8 rules):** never invent state; Unknown is valid;
  every conclusion requires evidence; separate facts from inference; faithful
  reproduction; never invent identifiers; never upgrade unsatisfied
  conditions; never split or merge authority grants.
- **Contradictions** are first-class outputs: actively searched, surfaced with
  the standard conflict record (`Confidence Impact: -20`, Source A/B with
  locators), never auto-resolved, never silently winner-picked. Each skill
  declares which unresolved categories hard-stop it.
- **Uncertainty triad:** every determination is labelled Known / Inferred /
  Unknown.

---

## 7. Authority Model

- **Tranche opening** decomposes authority into three verbatim grants:
  **A1** standing-pause lift(s), **A2** opening authorisation, **A3**
  per-precondition decisions. General statements are accepted only if they
  explicitly cover each required grant.
- **Charter provenance tiers:** TIER-1 successor charter → TIER-2 documentary
  substitutes (close-out precondition section + DECOR reconciliation routing)
  → TIER-3 user-supplied mandate (opening record becomes charter-of-record).
  The provenance tier is recorded on every tranche-opening artefact.
- **Entry preconditions** use the five-state taxonomy
  (`MET / PENDING-DECISION / PAUSED / UNMET / UNKNOWN`), each state with a
  distinct resolution path; non-MET states are never silently converted to MET.
- **Reconciliation dispositions** use the parallel taxonomy
  (`RECORDED / PARTIAL-RECORDED / UNRECORDED / UNDECLARED / DEFERRED`);
  deferred items are routed only to destinations evidenced by recorded rulings
  or user statement.
- **Closure and ratification** are always tech-lead authority decisions,
  recorded verbatim in programme records. Fugue skills never perform them.

---

## 8. Versions

| Skill | Version | Role |
|---|---|---|
| `fugue-governance` | 1.7 | Shared governance core (reference skill) |
| `fugue-initialise` | 1.1 | Repository discovery, interview, foundational artefacts |
| `fugue-startup` | 1.3 | Programme-state reconstruction, Initial Decor |
| `fugue-tranche-open` | 1.8 | Inter-tranche → active-tranche transition |
| `fugue-reconcile` | 1.2 | Closure-evidence reconciliation (designed 2026-10-06) |

Extraction lineage: `fugue-initialise` v1.1, `fugue-startup` v1.1, and
`fugue-tranche-open` v1.3 were the versions at governance-core extraction;
behavioural intent was unchanged — only duplicated governance concerns were
consolidated (see the core's Governance Changelog and each skill's changelog).

---

## 9. Validation Record

- **fugue-initialise / fugue-startup**: validated against the live Chorais
  repository during the governance adoption programme; outputs ratified with
  Batch M (commits `fea5d41a` → `36ea1854`, pushed).
- **fugue-tranche-open v1.1 dry run** (Batch N candidate, 2026-10-06): the
  live rehearsal correctly **blocked** the hypothetical opening — standing
  pause "no Batch N" in force, no successor charter, no authority; confidence
  30 (LOW) with hard stops firing; zero artefacts. Findings drove the v1.1
  refinements (charter tiers, five-state taxonomy, A1/A2/A3, decoupling rule).
- **fugue-tranche-open v1.3 rehearsal under Governance Core v1.0**
  (2026-10-06): behavioural equivalence with the v1.1 dry run confirmed —
  same verdicts (BLOCKED pending A1; TIER-2 charter provenance; 2 MET / 3
  PENDING-DECISION / 1 PAUSED), same zero-artefact guarantee. The only
  observable delta is the confidence score (30 → 10, both LOW), caused by
  faithfully applying the v1.1-introduced negative signal
  "authority grants absent or incomplete (−20)" which post-dated the original
  dry run's arithmetic.

---

## 10. Planned Work

- Resolved (2026-10-06): `.fugue/` is committed as a persistent governance
  overlay, including this document and the current working state. Note:
  `.fugue/state/` holds session-regenerated staging artefacts; programme-record
  authority remains with `.fugue/history/` and `docs/`.
- Commit the in-repo `fugue-reconcile` v1.0 skill copy
  (`.agents/skills/fugue-reconcile/`, currently uncommitted).
- Resolve the residual uncommitted surface (13 modified files, untracked
  support directories and root strays) — a separate pending user decision.
- Future skill candidates: `fugue-tranche-close` (closure-record preparation
  under tech-lead authority) once reconcile practice stabilises.