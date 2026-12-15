# FM-D6 — Workstream Commissioning and Session-Log Model

Commission §§6–7 · Executor: Zed · Date: 2026-12-15 · Status: PROPOSED MODEL (generalisation only; WS-5 recording determination remains the operative authority for CHORAIS-MVP-ER-01).

## 1. Workstream Formalisation — the A–F Routing (commission §6)

Every classified project working artefact routes to exactly one disposition:

| Route | Meaning | Governing authority | Evidence |
|---|---|---|---|
| A — Existing commissioned work | Continue under its existing Authority commission | The commission instrument itself | WS-1/WS-3/WS-4 execution commissions |
| B — Uncommissioned but relevant work | Prepare a commission or work-unit proposal for the owning tranche; **no implementation begins** | Future Authority instrument; R-17-4 | WS-5 preparatory posture (recording governance without implementation authority) |
| C — Completed evidence | Assess historical promotion/preservation per FM-D7 | PWA-6/CR-05 act until FM-M8 ratified | D-ACT-1 (396/396 preserved) |
| D — Deferred work | Route through the future-concern process (`.fugue/future/`, FCQR) | Future-concern governance | Seven currency concerns (Stream G, population 15) |
| E — Cross-programme material | Return to owning programme under owner approval | D-ACT-2 gates | REGISTRY-ARCHITECTURE, adr-extraction, ECOS-F-15/16, semantic-matrix-capture.txt (all HELD pending owner authority) |
| F — Unresolved ownership | Retain without mutation; Authority clarification | W-I discipline | DEMO-AL-MINI-1 (held) |

**Classification is never commissioning**: no artefact may be treated as commissioned implementation merely because it has been classified (commission §6; honoured throughout WR-D4/D-ACT-1..4).

## 2. Session-Log Lifecycle Model (commission §7)

### 2.1 Opening tranches (existing governance — unchanged)

`fugue-tranche-open` creates `session-log.md` at `<history root>/<programme>/<tranche>/` at opening; placement inside the owning tranche directory; anti-bleed rule (cite other logs by path+locator; never duplicate content across tranche boundaries; SKILL.md L574–586).

### 2.2 Mid-tranche establishment (new generalisation — S-rules for FM-D10)

- **S-1 Requirement trigger.** An open tranche without a session log SHALL establish one before its next commissioned work unit records narrative — via an Authority determination (as WS-5 recording determination did) or under a ratified general rule; the establishment is itself a recorded session entry.
- **S-2 Disclosure.** Mid-tranche establishment discloses: no opening log existed; where pre-establishment narrative lives (active-tranche record sections, programme-history instruments, preserved evidence); that no retrospective duplication or backfill occurs.
- **S-3 Anchor structure.** The log opens with a tranche identity/record anchor (locations, opening instrument, commissioning discipline, standing pauses), a pre-establishment status table citing closure instruments by reference only, and the recording rules of record — mirroring `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md` §1–§3.
- **S-4 Narrative scope.** Exactly the Work Model binding set (work-model.md L77–80): work-unit creation, implementation transitions, authority changes, material governance observations, reconciliation outcomes, evidence references, acceptance/closure milestones.
- **S-5 Citation control.** External evidence cited by exact path + stable locator (+ originating work unit, Authority instrument, validation status, digest where preservation requires); the log never duplicates the evidence corpus (C-3; anti-bleed).
- **S-6 Working-State primacy.** `.fugue/state/<programme>/active-tranche.md` remains the authoritative position marker (current tranche position); the session log is the narrative record — the two are complementary, neither subsumes the other.

### 2.3 Closure protection

Recorded outputs of an open tranche are mutable while open (config history exception) and become protected at tranche closure (Ratified Records). Evidence born in tranche-record locations therefore requires **no later relocation** — the principal preservation advantage of the session-log pathway over `.fugue/work/` populations (WS5 compatibility report §6).

## 3. Evidence Placement (commission §7/§10)

| Evidence kind | Location |
|---|---|
| Implementation narrative, transitions, governance observations | Tranche session log |
| Execution/validation test evidence | `tests/results/<programme>/<tranche>/` (config convention) |
| Approved design artefacts | `docs/design/` (approval-gated per config) |
| Working-state governance documents awaiting disposition | `.fugue/state/<programme>/` (compatibility-report pattern) |
| Authority instruments | Programme history (verbatim) |
| Substantial project-scoped in-flight products with no compliant home | Narrow Authority working-surface request — never a default `.fugue/work/` population (C-2) |

## 4. Acceptance

FM-WA-09 PASS. Session-log rules S-1..S-6 drafted for ratification in FM-D10.
