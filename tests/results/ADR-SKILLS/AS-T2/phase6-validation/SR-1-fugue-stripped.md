# Project-Local Authoritative Agent Skills (Q-10 Stripped Variant)

**Purpose:** AS-T2-D7 Q-10 governance-independence test artefact. This is CAND-0107 with all Fugue-specific context removed — provenance block deleted, all internal record locators deleted, authority constraints generalised to their architectural content. The test question: *does the architecture still stand?*

---

## Context

An organisation's agent-facing skills are not documentation; they are **executable methodology** — they encode decision procedures down to individual scoring anchors and thresholds. A skill copy that diverges from its ratified text is a process defect, not a stale document.

Two populations of skill copies exist in practice:

1. **Project-local** — `.agents/skills/` in the repository that owns the methodology.
2. **User-global** — `~/.agents/skills/`: an overlapping but non-identical set, with no sync mechanism between the two populations.

No tooling, versioning scheme, or alignment mechanism connects them. Prior project decisions already lean one way — project-local authority — but exist only inside scattered working records, not as an architectural decision. Agent hosts resolve skills by their own conventions, which the repository does not control.

## Problem Statement

Without a recorded decision on which skill population is authoritative, agent sessions may execute divergent methodology copies, and divergence grows silently with every local edit. Specifically:

- a stale global copy can be resolved by a host and executed as if authoritative;
- executed behaviour can become untraceable to the ratified records, because the skill that executed it is not the skill that was ratified;
- the existing authority constraints are recorded only inside scattered working documents where future sessions are not obliged to look.

The problem is bounded to the authority and alignment model of agent-facing skills.

## Decision Drivers

1. **Process fidelity** — executed methodology must be reproducible per baseline and traceable to the decisions that ratified it.
2. **Traceability of authority** — the authoritative location must be recorded in an artefact future sessions actually encounter.
3. **Existing constraints** — prior decisions already designate project-local authority; the decision records and extends them.
4. **Operational convenience** — multi-project use must remain possible at acceptable cost.
5. **No phantom capability** — the decision may not assume tooling that does not exist.

## Options Considered

**A — Project-local authoritative; global copies are unmanaged mirrors.** Alignment to local is an explicit, recorded act.
**B — Global authoritative; projects consume global skills.** Any global edit changes methodology in every project simultaneously.
**C — Dual-authoritative with sync tooling.** Requires tooling that does not exist; preserves session-level ambiguity.
**D — Status quo.** No designation; ambiguity persists; divergence grows unrecorded.

## Decision

**Option A:** the project-local location is authoritative. Global copies are convenience mirrors with no authority; alignment is explicit, one-directional (local → global), and performed knowingly. The designation is recorded in the architectural corpus rather than in scattered working records. Nothing prohibits sync tooling later; nothing assumes it today.

## Consequences

**Benefits:** per-project baselines are stable and traceable; the authority question is answered once in the corpus; no phantom global suite.

**Costs and trade-offs:** convenience is deliberately traded for traceability — multi-project use requires per-project installation; global copies are permanently second-class; every alignment is manual.

**What becomes harder:** centrally updating all consumers in one act. **What becomes easier:** auditing which methodology a project executed; pinning a project to a baseline; onboarding with an inspectable skill set.

## Risks

| Risk | Mitigation posture |
|---|---|
| Global copies drift until aligned; a session may resolve a stale copy | Designation recorded; alignment explicit and one-directional; divergence visible by direct comparison |
| Host resolution order is outside repository control | Accepted: designation is documentary; revisit if enforcement becomes possible |
| Multi-project adoption multiplies maintenance | Small consumer population today; sync tooling becomes the natural follow-on |
| "Project-local authoritative" misread as "locally editable without governance" | This decision governs location authority, not content authority |

## Alternatives Rejected

- **B** — silent, untraceable methodology drift across projects; contradicts process fidelity.
- **C** — requires non-existent tooling; preserves the ambiguity the decision exists to remove; retained as a credible future follow-on.
- **D** — not neutral; preserves the defect and buries the authority constraints.

## Follow-On Considerations

- Record an alignment-act convention if alignment frequency justifies it.
- If a second active consumer project appears, open a sync-tooling decision with version pinning.
- **Revisit when:** a host-agnostic enforcement mechanism becomes available; consumer count makes per-project installation painful; or an incident is traced to a resolved stale global copy.

---

## Q-10 Re-Review (post-strip)

**Result: the architecture still stands.**

- The argument — one authoritative source for executable methodology, mirrors carry no authority, alignment is explicit — is intact without any Fugue artefact. Every load-bearing premise survived the strip.
- What was lost by stripping: only locator-level traceability (which records said what) — that is provenance context, not the architectural reasoning. This is exactly the Q-10 distinction: **process without architecture** would have collapsed; the argument did not.
- Re-scored Q-10: **5** — complete architectural independence (unchanged from the full review; the original scored 5 on the same basis).
- Other criteria: unchanged in substance (Q-09 loses locator depth in this variant but is scored against the real candidate, which retains its references).
- Reproducibility (DR-01): still PASS — the decision reconstructs from the stripped text alone.

**Q-10 validation: PASS** — the ADR remains architecturally understandable and decision-complete with Fugue-specific context removed.

---
End of Q-10 stripped variant and re-review.