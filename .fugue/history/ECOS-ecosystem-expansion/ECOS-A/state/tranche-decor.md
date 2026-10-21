# Tranche DECOR — ECOS-A

> Working-state staging copy. Authoritative copy promoted to:
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-A/DECOR.md`

Status: ACTIVE (staged)
DECOR anchor: DECOR-ECOS.1 (ECOS-A Tranche Activation) — activated 2026-10-15 by figurativelycthulhu (Tech Lead)
Charter provenance: TIER-2 — `programme-charter.md` §10 + `.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` §4.1 + `programme-completion-model.md` §2. No ECOS-A successor charter exists (confirmed by authority, Q7).

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| A-R1 | Opening Authorisation | ECOS-A authorised to open by figurativelycthulhu (Tech Lead); authority basis: ECOS programme-open completed 2026-10-15; programme OPEN; all tranche-open preconditions satisfied. (Verbatim grant in `session-log.md` §5.) |
| A-R2 | §A1 Debt Disposition | Debt-register §A1 (CLI Mode B transport wiring + operator-facing installed-CLI provider invocation) **RE-ROUTED to ECOS-D** Plugin Formalisation & Architecture (1st Pass) — provider-surface concern, not semantic-unification concern; "D1 remains inherited debt. It is not ECOS-A's mission." Execution disposition (execute/retire + certified-surface authority event, deterministic-path byte-identity per D2 precedent) is owned by ECOS-D's charter evaluation. |
| A-R3 | DP-7 Boundary Decision | Debt-register §A2: DP-7 arbitrary-provider validation boundary **re-affirmed unchanged** — no narrowing, no expansion; real-wired-tests discipline reserved for any future modification. |
| A-R4 | P-S4–P-S8 Re-adoption | P-S4, P-S5, P-S6, P-S7, P-S8 **re-adopted for ECOS-A** as standing tranche rules (the recorded next-opening charter-evaluation mechanism executed). |
| A-R5 | Standing-Pause Carriage | No lifts authorised. ADR-RX-01 in force; cluster authority ungranted; P-R2 expired; O-R10 binding — all standing pauses and inherited constraints carry forward unchanged. |

## Mandate and Scope

(verbatim authority mandate, Q8, structure normalised only)

> Establish a single authoritative Stage & Action semantic model for Chorais execution surfaces.
>
> Unify: stage semantics · action semantics · tool invocation semantics · orchestration semantics — across: scena · chord · runtime execution.
>
> Closure target: Single semantic contract, ratified by ADR, consumed by lowering and runtime without per-surface semantic forks. **"Existing tests and regression suite remains green - any failures should be raised and surfaced."**

Scope basis: recorded frame §4.1 (`.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` L225–229) — "unify stage/action semantics across scena, chord, and runtime execution — one authoritative model for stages, actions, tools, and their invocation semantics." The authority mandate **refines** this by naming orchestration semantics explicitly and adding the suite-green clause; it contradicts nothing in the programme charter.

## Programme Alignment

**Supported Programme Outcomes**
- **O1 — One semantic model** (single authoritative stage/action semantics across scena, chord, runtime) — ECOS-A is the primary locus (`programme-completion-model.md` §2).
- **O7 — Entry debt consumed** — progressed by A-R2 (§A1 re-routed with recorded destination) and A-R3 (§A2 boundary re-affirmed); §A4 already resolved.

**Programme Acceptance Criteria Supported**
- AC1 (capability demonstrated — via the tranche closure criteria below)
- AC2 (debt dispositioned — this opening's charter evaluation took the first disposition event)
- AC3 (governance integrated — A-R5 carriage; no pause touched)
- AC7 (honest boundaries — claims triaged on the truth scale at closure)

**Inherited Programme Obligations** (classification per programme-open Phase 2 requirement)
- §A1 (D1) — **re-routed to ECOS-D** (A-R2); deferred from ECOS-A
- §A2 (DP-7) — **adopted as standing boundary** (A-R3); no work created
- §A3 (P-S4–P-S8) — **adopted** as standing tranche rules (A-R4)
- §A4 (register consolidation) — **already satisfied** (AD-3)
- §A5 (suite-green early concern) — **adopted into ECOS-A scope** by the authority mandate clause: suite remains green; failures raised and surfaced (R2/R3 ownership unchanged — outside ECOS)
- Capability floor (E9) — inherited baseline; extended, never rewritten
- Governance corpus (E10) — inherited operating pattern (verbatim authority capture, ratified records, standing-pause discipline)
- Recorded frame S6 — adopted as scope source; ADR substrate S8 — read-before-implementation

**Relevant Programme Constraints**
- xm8 freeze discipline (digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`) — any pinned-file change breaks pins loudly; authority-owned re-freeze
- HITL-3 five-fixture reference corpus — parse/IR regression sentinel; grammar changes are separate authority events
- Federated-platform shape — six peer roots; per-subsystem contract tests (`-contract.md`); frozen API surface
- Registry posture — unify first, extend second (ECOS-C consolidation); no new first-class registry systems
- Deterministic-path byte-identity expectation for any transport work (relevant only if §A1 were executed — it is re-routed)
- Governance lifecycle/protected-area rules

### Non-Goals

(per `programme-charter.md` §12, confirmed exactly by authority Q8)

- No ADR-RX-01 implementation (standing pause in force)
- No multi-node networked execution validation (HITL-4 territory)
- No governance maturation, enforcement, drift detection, or compliance suites (GOV)
- No release qualification, freezing, or artifact-set-wide SHA pinning (RC)
- No DX tooling, documentation experience, onboarding, or adoption UX (DX)
- No core cognition-engine memory integration (memory reasoning integration = future/core territory)
- No Fugue methodology evolution or FM-queue disposition (baseline review)
- No re-litigation of HITL-3 outcomes (ratified, protected records)
- No lifting of standing pauses as a side-effect of any work (each lift is its own recorded authority act)
- No new first-class registry systems where consolidation of existing concepts suffices (registry strategy §5)
- No provider-surface work in this tranche (§A1 re-routed to ECOS-D; ECOS-A establishes the semantic model)

## Routed DECOR Items

| Source (ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| `SUCCESSOR_INPUTS.md` §2 row 3, §3 (D1) | CLI Mode B transport wiring + operator-facing installed-CLI provider invocation | **ECOS-D** (re-route destination, A-R2) | Re-routed — deferred from ECOS-A; ECOS-D's charter evaluation owns execution disposition |
| `SUCCESSOR_INPUTS.md` §4.2 item 6 (DP-7) | Arbitrary-provider validation boundary | ECOS-A standing boundary | Adopted — re-affirmed unchanged (A-R3); never drifted |
| `SUCCESSOR_INPUTS.md` §2 row 11, §4.3 item 13 | P-S4–P-S8 standing rules | ECOS-A | Adopted — re-adopted as standing tranche rules (A-R4) |
| `SUCCESSOR_INPUTS.md` §5 items 1–4 | Standing pauses + O-R10 | ECOS-A constraints | Still Open — carried unchanged (A-R5) |
| `SUCCESSOR_INPUTS.md` §2 rows 4–5 (R2/R3) | Suite drift residual classes | Owners outside ECOS (Batch-M legacy deferred items; verification-suite owning authority) | Deferred — out of ECOS-A scope; suite-green concern adopted per mandate (§A5) |
| `SUCCESSOR_INPUTS.md` §2 rows 6–7 (V-3, grammar-gate UNKNOWN) | Governance-maintenance items | Governance maintenance visibility | Deferred — not tranche scope (register §B3–B4) |
| `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` Part 7 | Posture-unknowns (001 semver-resolver; D-9…D-13; D+1 coverage; xm8 manifest owner) | Recorded disposition paths | Still Open — noted, never invented |

## Inherited Constraints and Standing Pauses

- **"No ADR-RX-01 implementation"** — IN FORCE (`Batch-M/session-log.md` §39; AD-4; A-R5); any lift is its own separate recorded authority decision
- **Post-closure cluster execution/activation/unfencing** — separate recorded authority required (P-S1/P-S2 expired; A-R5)
- **P-R2 docstring first-contact grant** — expired, unexercised (A-R5)
- **O-R10 consensus-before-arbitration** — binding (A-R5)
- **xm8 freeze** — frozen digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`; epochs unchanged; membership never expanded
- **HITL-3 reference corpus** — five parse/IR regression sentinels (P-R9)
- **Federated six-peer-root shape; frozen API surface; per-subsystem contract tests**
- **Certified-surface authority requirement** — noted for ECOS-D (where §A1 now lives), not exercised in ECOS-A
- **Protected-area rules** — `archive/` always; `.fugue/history/` per open-tranche exception; `docs/architecture/`, `docs/design/`, `docs/adr/` approval-gated

## Exit Expectations

(what closure/ratification will require)

1. **Single authoritative stage/action semantic contract ratified by ADR** — the closure criterion (recorded frame §4.1). ADR creation/modification is approval-gated and outside tranche-open; **ECOS-A may prepare ADR material and may not silently ratify ADRs** (authority Q13).
2. **Consumption without forks** — lowering and runtime consume the contract without per-surface semantic forks (recorded frame §4.1); ECOS-B consumption shape evidenced.
3. **Suite green** — existing tests and regression suite remain green; any failures raised and surfaced (authority mandate, Q8; register §A5 concern).
4. **xm8 discipline** — any pinned-file change is a loud break requiring authority-owned re-freeze; reference corpus sentinels must not break silently.
5. **Honest boundaries** — capability claims triaged on the truth scale (HITL-3 pattern); boundaries never upgraded.
6. **Fugue tranche governance** — DECOR reconciliation, ratification, and closure records per repository convention; records protected post-ratification.

## Provenance Differences Surfaced (per skill requirement)

1. **No successor charter (TIER-2):** no ECOS-A-specific `SUCCESSOR_TRANCHE_CHARTER.md` exists; mandate drawn from programme records. Batch P's DRAFT charter was consumed at programme level as raw material only (AD-2) — never as an ECOS-A charter.
2. **Authority mandate refines the recorded frame:** orchestration semantics named explicitly; suite-green clause added (Q8). Refinement within O1 — no contradiction with programme purpose or the recorded frame.
3. **§A1 destination change:** the register's recorded destination (ECOS entry-debt register, first candidate at earliest charter evaluation) is preserved; the *execution* destination is now ECOS-D by A-R2. The register records this disposition.