# Architecture Analysis Package — SR-1 (Positive Control)

**Produced by:** `adr-analyse` (AS-T2-D7 execution)
**Consumes:** `SR-1-context-package.md` (this directory)
**Validation role:** Positive Control input — SC-01/SC-02 pipeline evidence
**Date:** 2026-11-04

## Problem

Fugue's agent-facing skills are executable methodology: they encode ratified governance behaviour (scoring anchors, banding, authority boundaries). Two populations of skill copies exist — project-local (`.agents/skills/`, authoritative per recorded authority constraints) and user-global (`~/.agents/skills/`, overlapping but non-identical, no sync mechanism). Without a recorded architectural decision on which population is authoritative, sessions may execute divergent methodology versions, and the divergence grows silently with every local edit. **Bounded decision required:** which location is authoritative, and what does that imply for the other?

## Options

### Option A — Project-local authoritative; global copies are unmanaged mirrors
`.agents/skills/` is the single authoritative source of truth for Fugue skills. Global copies carry no authority; alignment to local is an explicit, recorded act performed on demand.
- Evaluation: strongest governance fidelity — a repo's ratified methodology baseline cannot be silently changed from outside (E-1 K-5: skills encode ratified behaviour; K-3/K-4: authority already leans this way). Cost is real: multi-repo use requires per-repo installation, and global convenience copies drift until aligned.

### Option B — Global authoritative; projects consume global skills
`~/.agents/skills/` is the source of truth; projects install nothing locally.
- Evaluation: maximum convenience and cross-repo consistency of a sort. Fatal flaw for governance: any global edit immediately changes methodology in every project simultaneously — a repo pinned to a ratified baseline (e.g. the AS-T1-ratified scoring anchors) would drift without any local record. Governance acts would become untraceable to the executed behaviour (contradicts K-5's premise).

### Option C — Dual-authoritative with sync tooling
Both locations authoritative for their scope, reconciled by a sync tool with versioning.
- Evaluation: resolves the drift problem in principle. But E-1 K-7: no such tooling exists; building it is a capability programme in its own right (new scope), and dual authority recreates the ambiguity the decision is meant to remove — "which copy is authoritative for this session?" remains host-dependent (U-1).

### Option D — Status quo (implicit, unresolved)
Leave both populations in place with no recorded authority designation.
- Evaluation: zero immediate cost; ambiguity persists indefinitely; every future skill edit widens divergence unrecorded. Not neutral — it is the drift option.

## Recommended Option

**Option A.** Reasoning chain: (1) skills are executable ratified methodology (E-1, K-5); (2) ratified methodology must be reproducible per programme baseline and traceable to authority acts (E-1, K-3/K-4/K-8); (3) global authority makes executed methodology drift without trace (Option B evaluation); (4) dual authority preserves ambiguity and requires non-existent tooling (Option C; E-1 K-7); (5) status quo preserves the defect (Option D). Therefore Option A is the only option whose consequences match the governance-fidelity requirement. The recorded authority constraints (K-3, K-4) already lean to A; this decision records them as architecture rather than leaving them as commission scope notes.

## Alternatives Rejected

| Option | Why not chosen |
|---|---|
| B — Global authoritative | Silent, untraceable methodology drift across projects; incompatible with ratified-baseline reproducibility |
| C — Dual + sync tooling | Requires non-existent tooling (new capability programme); preserves the ambiguity under decision; defer as follow-on if multi-repo adoption grows |
| D — Status quo | Preserves the defect; authority ambiguity persists; divergence grows unrecorded |

## Benefits (Option A)

- Per-project methodology baselines are stable and traceable to ratified records (governance fidelity)
- Authority ambiguity removed: one authoritative location, designation recorded
- Programme-specific skills (fugue-*, adr-*) exist only where ratified — no phantom global suite

## Risks (Option A)

- **Divergence risk (operational):** global copies drift until aligned; a session resolving a stale global copy executes outdated methodology. Consequence class: operational/governance. Mitigation posture: designation recorded; alignment is an explicit recorded act; ambiguity documented.
- **Convenience cost (operational):** multi-repo use requires per-repo installation. Consequence class: operational. Mitigation: acceptable while consumer count is small (U-2 limits blast radius).
- **Enforcement limit (governance):** host resolution order is outside repository control (U-1) — designation is documentary, not enforced. Mitigation: record in skill READMEs; revisit if enforcement need arises.

## Consequences

- Positive: fidelity, traceability, ambiguity removal (above).
- Negative/costs: duplicated maintenance if Fugue is used across repositories (N copies); global copies permanently second-class; every alignment is manual and must be recorded.
- Trade-off accepted: **convenience is traded for traceability** — deliberately, because skills are governance surface, not ordinary tooling.

## Dependencies

- YAML frontmatter skill format convention (K-6)
- Ratified AS-T1 skill baseline (the artefacts this decision governs)
- Agent-host resolution behaviour (external constraint, U-1/A-1)

## Constraints

- Recorded authority constraints already bind this decision (K-3, K-4) — the decision cannot reverse them, only record and extend them
- No sync tooling may be assumed to exist (K-7) — Option C's premise fails today
- Host-dependent resolution order cannot be controlled from the repository (U-1)

## Evidence Classes Used

E-1 Observed (K-1…K-8), E-3 Referenced (host conventions via K-6 documentation), E-4 Experienced (A-1, justified: observed behaviour across Fugue sessions). No E-5/E-6 used as decision basis; U-2 kept as Unknown, not assumed.