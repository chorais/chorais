# `.fugue/work/` — Project Working Artefact Surface

> Established by ADR-SKILLS AS-T2-D1 (Repository Bootstrap), 2026-11-04, under the
> authorised AS-T2 Opening Commission. Implements the ratified AS-T1 baseline:
> D4 as amended (DA-1, DA-2 — `.fugue/history/governance/ADR-SKILLS/AS-T1/AS-T1-CLOSE-01-closure-record.md` §4)
> and D5-4 Project Working Artefact rules PWA-1…PWA-8
> (`.fugue/history/governance/ADR-SKILLS/AS-T1/AS-T1-D5-implementation-plan.md` §D5-4).

## What this surface is

**Project Working Artefacts** — the transient stratum between informative Project
Artefacts (`.fugue/*.md`, `.fugue/future/`) and Programme Working State
(`.fugue/state/<programme>/`): in-flight, project-scoped work products awaiting
disposition by an external authority.

Current occupants:

| Directory | Purpose |
|---|---|
| `adr-candidates/` | Candidate ADRs, review sidecars, readiness outputs (see its README) |

## What this surface is NOT

- **Not programme state** — nothing here is Priority-1 lifecycle evidence; nothing
  enters `.fugue/state/`; `fugue-reconcile` and tranche lifecycle are unaffected (PWA-3)
- **Not programme records** — nothing here is authoritative history; authoritative
  records live in `.fugue/history/governance/<programme>/` and `docs/adr/`
- **Not Project Scope formalisation** — no project-scope schema file is created here;
  D4-R4's schema remains draft and FM-M6 (Project Scope formalisation) remains a
  recorded future concern (`.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md`),
  not implemented (AS-T2 constraint AC-04)
- **Not authoritative** — artefacts here are working material; only an explicit
  external authority act dispositions them (PWA-6, CR-05)

## Standing rules

1. **Ownership: project scope** (PWA-2) — artefacts here are project-owned; ownership
   never depends on the liveness of any programme (PWA-7)
2. **Discovery: by direct read** (PWA-5) — this surface is not surfaced in the
   programme registry (that would require an R-2 write-point authority amendment,
   out of scope)
3. **Record-class boundary** (PWA-8) — no Governance Core record-class amendment is
   created by this surface; the sixth-class/§8-subclass question is flagged for the
   successor formalisation effort (FM-M6), not decided here

## FM-M8 governance cross-reference

Ratified 2026-12-15: the Fugue Work-State and Tranche Lifecycle Model
(FM-M8 —
`.fugue/history/governance/FM-M8/RAT-D2-FM-M8-RATIFIED-DIRECTIVE-01.md`)
now governs future work-state transitions, forward-only; the PWA-1..PWA-8
standing rules above are unchanged and continue to bind this surface. Under
FM-M8: a new working-artefact population is not created by default where an
existing governed record location is suitable; a substantial in-flight
artefact without a compliant home requires a narrow Authority working-surface
determination; ownership follows the amended O-1 Authoritative Ownership
Determination (an applicable Authority instrument or the owning programme's
authoritative state-domain records only — directory proximity and derived
registries never establish ownership); unresolved ownership is retained
without mutation pending Authority determination.

---

End of `.fugue/work/` README.