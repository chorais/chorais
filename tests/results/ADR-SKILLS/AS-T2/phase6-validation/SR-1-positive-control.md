# Project-Local Authoritative Agent Skills

**Candidate Number:** CAND-0107
**Status:** Candidate
**Created:** 2026-11-04
**Provenance:**
  Origin: strategic-work
  Source Refs: `tests/results/ADR-SKILLS/AS-T2/phase6-validation/SR-1-context-package.md`; `tests/results/ADR-SKILLS/AS-T2/phase6-validation/SR-1-analysis-package.md`; `.fugue/history/governance/ADR-SKILLS/AS-T2/session-log.md` §2 (scope note); `.fugue/history/governance/ADR-SKILLS/AS-T1/session-log.md` (IC-4)
  Disposition Authority: external

## Status

Candidate — awaiting quality review, strategic assessment and readiness determination. Disposition reserved for external authority.

## Context

Fugue's agent-facing skills are not documentation; they are **executable methodology**. The eight `adr-*` skills implemented by ADR-SKILLS AS-T2 encode ratified behaviour down to individual scoring anchors and band thresholds (`adr-quality` implements Q-01…Q-10 with exact anchor text; `adr-decor` implements ratified bands and ED overrides). The `fugue-*` governance skills similarly encode tranche-opening, reconciliation and closure discipline. A skill copy that diverges from its ratified text is a governance defect, not a stale document.

Two populations of skill copies exist in practice:

1. **Project-local** — `.agents/skills/` in this repository: the 8-skill ADR suite plus the fugue-* governance suite and supporting skills.
2. **User-global** — `~/.agents/skills/`: an overlapping but non-identical set (e.g. `code-review`, `tdd`, `graphify`); it contains neither the `adr-*` suite nor the `fugue-*` suite.

No sync tooling, versioning scheme, or alignment mechanism exists between the two populations. Recorded authority constraints already lean one way — the AS-T2 commission designates project-local skills as "the authoritative agent skill location for this commission" with global versions "separately aligned … at some point in the future", and AS-T1 IC-4 required "Project-local skills only" — but these exist as commission scope notes, not as an architectural decision.

Agent hosts resolve skills by their own conventions, which this repository does not control. [Evidence: E-1 Observed for all factual claims — locator detail in the Context Package, K-1…K-8.]

## Problem Statement

Without a recorded decision on which skill population is authoritative, agent sessions may execute divergent methodology copies, and divergence grows silently with every local edit. Specifically:

- a global copy edited or left stale can be resolved by a host and executed as if authoritative;
- a programme's executed behaviour can become untraceable to its ratified records, because the skill that executed it is not the skill that was ratified;
- the existing authority constraints (project-local authoritative) are recorded only inside individual commissions, where no future session is obliged to look.

The problem is bounded to the authority and alignment model of agent-facing skills; it does not concern skill *content* (already ratified) or host resolution mechanics (external, uncontrollable).

## Decision Drivers

1. **Governance fidelity** — executed methodology must be reproducible per programme baseline and traceable to authority acts.
2. **Traceability of authority** — the authoritative location must be recorded in an artefact future sessions will actually encounter, not only inside historical commissions.
3. **Existing constraints** — AS-T1 IC-4 and the AS-T2 scope note already designate project-local authority; the decision cannot reverse them, only record and extend them.
4. **Operational convenience** — multi-repo use of Fugue must remain possible at acceptable cost.
5. **No phantom capability** — the decision may not assume tooling that does not exist (no sync mechanism is present today).

## Options Considered

**Option A — Project-local authoritative; global copies are unmanaged mirrors.** `.agents/skills/` is the single source of truth. Global copies carry no authority; alignment to local is an explicit, recorded act performed on demand.
[Evidence: E-1 — current authority constraints and observed populations; E-4 — divergence behaviour observed across sessions, justified in the Analysis Package.]

**Option B — Global authoritative; projects consume global skills.** Maximum convenience; any global edit immediately changes methodology in every project simultaneously, including projects pinned to ratified baselines.

**Option C — Dual-authoritative with sync tooling.** Both locations authoritative for their scope, reconciled by versioned sync tooling. Requires tooling that does not exist (E-1, K-7); building it is a separate capability programme.

**Option D — Status quo.** No recorded designation; ambiguity persists; every edit widens unrecorded divergence.

## Decision

**Option A is adopted:** project-local `.agents/skills/` is the authoritative location for Fugue agent skills. Global copies are convenience mirrors with **no authority**; bringing a global copy into alignment with local is an explicit, recorded act, never an implicit drift. The designation is recorded by this ADR — an artefact in the architectural corpus that future sessions encounter directly — rather than living solely inside commission scope notes.

Concretely:

- The authoritative text of any Fugue skill is the project-local copy in the consuming repository.
- A global copy that diverges from local is, by definition, out of alignment — not an alternative version.
- Alignment acts are recorded (where performed under programme discipline) or at minimum are performed knowingly, as one-directional local→global mirrors.
- Nothing in this decision prohibits building sync tooling later (Option C remains a possible follow-on); it prohibits *assuming* it today.

## Consequences

**Benefits**

- Per-project methodology baselines are stable and traceable: a ratified skill cannot change behaviour in a repository without a local, visible edit.
- The authority question is answered once, in the corpus, rather than re-derived per commission.
- No phantom global suite: programme-specific skills exist only where ratified.

**Costs and trade-offs**

- **Convenience is deliberately traded for traceability.** Multi-repo use requires per-repo installation; there is no central upgrade path. This cost is accepted because skills are governance surface: the alternative (Option B) trades traceability for convenience, which is the wrong direction for executable methodology.
- Global copies are permanently second-class; work performed to keep them aligned is unrewarded structurally (mirrors gain no authority by being current).
- Every alignment is manual and must be performed knowingly; an unrecorded alignment is indistinguishable from an unrecorded edit.

**What becomes harder:** centrally updating all consumers of a skill in one act; relying on global skills as shared infrastructure.

**What becomes easier:** auditing which methodology a programme executed; pinning a repository to a ratified baseline; onboarding a new repository with an explicit, inspectable skill set.

## Risks

| Risk | Class | Consequence | Mitigation posture |
|---|---|---|---|
| Global copies drift from local until an alignment act occurs; a session may resolve a stale global copy | Operational / governance | Outdated methodology executed as if authoritative | Designation recorded in the corpus; alignment is explicit and one-directional; divergence is visible by direct comparison |
| Host resolution order is outside repository control — a host may still resolve a global copy despite the designation | Governance | Enforcement is documentary, not mechanical | Accept for now: the designation plus direct-comparison visibility is the mitigation; revisit if an enforcement mechanism becomes available |
| Multi-repo adoption multiplies maintenance (N copies) | Operational | Maintenance cost grows linearly with consumers | Consumer count is small today; if it grows, Option C (sync tooling) becomes the natural follow-on decision |
| This ADR itself could be read as licensing local edits that diverge from the ratified baseline | Governance | "Project-local authoritative" mistaken for "locally editable without governance" | This ADR governs *location authority*, not content authority: skill content remains governed by the ratified programmes that produced it |

## Alternatives Rejected

- **Option B (global authoritative)** — rejected: silent, untraceable methodology drift across projects; a repo pinned to a ratified baseline would change behaviour without any local record, directly contradicting governance fidelity (Driver 1).
- **Option C (dual + sync tooling)** — rejected *for now*: requires non-existent tooling (Driver 5); preserves the session-level ambiguity ("which copy is authoritative here?") the decision exists to remove. Retained as a credible future follow-on if multi-repo adoption grows (Risk 3).
- **Option D (status quo)** — rejected: it is not neutral; it preserves the defect indefinitely and leaves the existing authority constraints buried in commission scope notes where future sessions are not obliged to find them.

## Follow-On Considerations

- Global-skill alignment remains a separate, future authority decision (already anticipated by the AS-T2 commission); when performed, it should be recorded as an alignment act referencing this ADR.
- If Fugue adoption reaches multiple active repositories, open a follow-on decision on sync tooling (Option C) with version pinning.
- Consider recording a "skill alignment act" convention (a minimal record type) if alignment frequency justifies it.
- **Revisit this decision when:** a host-agnostic enforcement mechanism for skill resolution becomes available; or multi-repo consumer count makes per-repo installation operationally painful; or a governance incident is traced to a resolved stale global copy.

---
End of CAND-0107 (SR-1 Positive Control).