# ECOS Entry Debt Register — programme-debt-register.md

**Artefact class:** Programme Record — `programme-debt-register.md` (programme-open Phase 8)
**Programme:** ECOS-ecosystem-expansion — Ecosystem Expansion
**Created:** 2026-10-15 — **ECOS's first operational artefact**, consolidated during programme-open per **AD-3** (`ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` AD-3; confirmed verbatim at interview Q10: "Execute AD-3 exactly as recorded… No redirection.")
**Governance principle:** "Minimal debt is catalogued debt, not silent debt" (`HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L444).
**Sources (per AD-3):** `.fugue/history/HITL-3/Batch-P/SUCCESSOR_INPUTS.md` §2–§4 · `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` Part 7 · `.fugue/state/ecos-readiness/ECOS_READINESS_GAP_REGISTER.md` · supplemented by `.fugue/state/prior-tranche.md` and `programme-closure-record.md` §6.

---

## Disposition Rule

Every **§A row** (ECOS-owned entry debt) requires an **explicit recorded authority disposition** — execute, re-route, or retire — at ECOS charter evaluation (the earliest ECOS tranche opening consumes this register through `fugue-tranche-open`). **No row is ever silently carried.** §B rows have recorded owners outside ECOS and are retained here so nothing is silently absorbed; §C rows are constraints in force; §D rows are already resolved.

---

## §A — ECOS-Owned Entry Debt

| # | Item | Source (recorded) | Owner | Status at opening | Disposition requirement |
|---|---|---|---|---|---|
| A1 | **CLI Mode B transport wiring + operator-facing installed-CLI provider invocation** — the recorded first debt candidate; the most-deferred item in HITL-3 (three deferrals; terminal-routed at Batch P); the gap between "installed deterministic reachability evidenced" and "operator-invocable provider execution evidenced" | `SUCCESSOR_INPUTS.md` §2 row 3, §3; determination Part 7 (Routed, row 1) and §B.3 (L519); gap register G1; DRAFT charter §4 items 1–2, §8 S1 | ECOS (recorded destination: ECOS entry-debt register — unchanged since A3.5, addendum §8 row 4, P-R4 D2) | **OPEN** | Authority disposition at first ECOS charter evaluation: execute (with its own recorded authority event — certified-surface rules; deterministic path byte-identical in transport's absence, D2 precedent), re-route, or retire. **Authority ruling at interview Q8: "D1 is inherited debt. It is not the programme mission."** |
| A2 | **DP-7 arbitrary-provider validation boundary** — provider validation is bounded to the recorded target (remote Ollama, `gemma4:12b`); a recorded claim boundary (qualification), not committed work | `SUCCESSOR_INPUTS.md` §4.2 item 6 (assessment §8 Premature item 4; C-4 boundary); DRAFT charter §4 item 5, §8 S4 | ECOS (claim boundary on the capability ECOS expands) | **OPEN (boundary)** | Any narrowing of the boundary requires a recorded claim-boundary authority decision with the real-wired-tests discipline (live-gate skips recorded as skips). Leaving it unqualified is a valid standing boundary — but it must be explicitly re-affirmed or narrowed, never drifted |
| A3 | **P-S4–P-S8 standing-rule re-adoption** — the five Batch-P disciplines carry via the recorded next-opening charter-evaluation mechanism | `SUCCESSOR_INPUTS.md` §2 row 11, §4.3 item 13; determination Part 7 | ECOS (the next opening is an ECOS tranche) | **CARRIED (mechanism recorded)** | Re-adoption is reserved as a standing matter at the first ECOS tranche's charter evaluation — no new IDs minted before that |
| A4 | **Entry-debt register consolidation (C4/G2/T2)** | `ECOS_READINESS_DETERMINATION.md` T2, G2; determination §B.2 (L518), Part 7 Unknown (L431) | ECOS programme-open | **RESOLVED** — this artefact is the consolidation (AD-3) | None — closed at creation; this row records the resolution for traceability |
| A5 | **Suite-green as an early ECOS concern** — 18,929 collected tests inherited; suite not green at HITL-3 exit (R2/R3 ratified drift, owners recorded); the taxonomy-back-to-zero ritual (K→L pattern) should be available early, not late | `SUCCESSOR_INPUTS.md` §2 rows 4–5; determination §B.4 (L520); gap register G5; readiness determination R2 risk | Owners: Batch-M legacy deferred items (R2); verification-suite owning authority (R3). ECOS carries the *concern*, not the ownership | **CARRIED** | ECOS provides the early environment (suite-green ritual availability) without absorbing ownership unless an authority re-routes the rows into ECOS scope |

## §B — Visible With Recorded Destinations (NOT ECOS-owned; retained so nothing is silently absorbed)

| # | Item | Destination / owner | Source |
|---|---|---|---|
| B1 | R2 residual class — two Batch-M legacy test timeouts (M5S4A ×2) | Owner: Batch-M legacy deferred items (ratified recorded drift) | `SUCCESSOR_INPUTS.md` §2 row 4, §4.2 item 7 |
| B2 | R3 residual class — `tests/verification/test_fastlane_cli.py` intermittent failure | Owner: verification-suite owning authority (ratified recorded drift) | `SUCCESSOR_INPUTS.md` §2 row 5, §4.2 item 8 |
| B3 | V-3 charter-evaluation procedure termination defect | Normal governance maintenance | `SUCCESSOR_INPUTS.md` §2 row 6 |
| B4 | Post-Batch-M grammar-gate re-closure declaration — standing programme-level UNKNOWN | Governance-maintenance visibility (not tranche scope) | `SUCCESSOR_INPUTS.md` §2 row 7; readiness determination R4 |
| B5 | Census observations (P6 retained findings) | Recorded findings — future owning-authority consideration; no work created | `SUCCESSOR_INPUTS.md` §2 row 10, §4.3 item 14 |
| B6 | CS5 underlying authority decisions (consensus/response-contract placement; route-level dissent-sourcing mandate) | Batch-O reconciliation Routing rows 3–4 destinations (existing); O-R10 binding if ever contemplated | `SUCCESSOR_INPUTS.md` §4.1 item 1 |
| B7 | Runtime posture forks ×3 (runtime-carriage, runtime-normalisation, in-recovery) | Post-closure tech-lead authority decisions | `SUCCESSOR_INPUTS.md` §4.1 item 2 |
| B8 | Sutarti internals assessment | Future-activation territory (existence-level ceiling stands) | `SUCCESSOR_INPUTS.md` §4.1 item 3 |
| B9 | Foundations promotion into `docs/design/` (N7/D1) | Separate-authority activity, still unperformed | `SUCCESSOR_INPUTS.md` §4.1 item 4; determination Part 7 |
| B10 | Stale-docstring drift (`cognition/governance/arbiter.py`; `cognition/cluster/model.py`) | The owning authority (recorded finding; P-R2 grant expired unexercised) | `SUCCESSOR_INPUTS.md` §4.2 item 9 |
| B11 | Memory-output integration into the cognition engine (memory reasoning integration) | Future/core capability territory — **not ECOS** (authority distinction, interview Q6: memory *store* = ECOS; memory *reasoning integration* = not ECOS) | `SUCCESSOR_INPUTS.md` §6 (inherited non-goal); interview Q6 |
| B12 | Renderer retirement; stub consolidation; client-family consolidation (CR-12/CR-13/CR-06) | Tech-lead streams | `SUCCESSOR_INPUTS.md` §6 |
| B13 | FM queue — 18 deferred items + 2 open methodology questions; FM-29 layer record PROPOSED / PENDING VALIDATION / Approved NO | Next baseline review | gap register G8; determination Part 7 |
| B14 | Artifact-set-wide SHA pinning | RC-release-candidate (delegated debt) | determination Part 7 (deferred/paused); addendum §5 condition 3, §8 row 2 |
| B15 | xm8 manifest owning authority | UNKNOWN by recorded design (addendum §8 row 1) — noted, never invented | determination Part 7 |
| B16 | Promotion application of the approved baseline-review findings | Separate authority review of `PROMOTION_APPLICATION_PACKAGE.md` | `SUCCESSOR_INPUTS.md` §6 |

## §C — Constraints In Force (paused; unchanged by AD-4 and interview Q8)

| # | Constraint | State | Source |
|---|---|---|---|
| C1 | **ADR-RX-01 standing pause** ("no ADR-RX-01 implementation") | IN FORCE since Batch-M §39; carried into ECOS unchanged; any lift is its own separate recorded authority decision | `SUCCESSOR_INPUTS.md` §5 item 1; `SUCCESSOR_INPUTS.md` §2 rows 9/12; AD-4 |
| C2 | **Post-closure cluster execution/activation + unfencing** — P-S1/P-S2 expired with Batch P closure | EXPIRED; exercise requires separate recorded authority — an authority question, not a capability question | `SUCCESSOR_INPUTS.md` §2 row 8, §5 item 2; AD-4 |
| C3 | **P-R2 docstring first-contact grant** | EXPIRED with Batch P, unexercised; finding remains with owning authority (B10) | `SUCCESSOR_INPUTS.md` §5 item 3 |
| C4 | **O-R10 consensus-before-arbitration** | BINDING on any arbitration work, including CS5 if ever contemplated | `SUCCESSOR_INPUTS.md` §5 item 4 |
| C5 | **xm8 freeze discipline** — frozen digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6` | Any pinned-file change breaks pins loudly; authority-owned re-freeze required (epochs unchanged; membership never expanded) | `SUCCESSOR_INPUTS.md` §4.2 item 12, §7 item 7 |
| C6 | **HITL-3 reference corpus** — 5 standing parse/IR regression sentinels (P-R9) | Grammar/parser work breaking them is a loud, intended signal requiring authority disposition | `SUCCESSOR_INPUTS.md` §7 item 8 |

## §D — Resolved At Entry (for traceability)

| # | Item | Resolution | Evidence |
|---|---|---|---|
| R1 | HITL-3 Completion Determination (unexercised authority stage at Batch P closure) | Exercised 2026-10-14 — AUTHORISED_COMPLETE_WITH_ROUTED_DEBT; determination-of-record accepted | `completion-authority-record.md` §7, §3.3 |
| R2 | ECOS Readiness Determination (unexercised authority stage at Batch P closure) | Exercised 2026-10-15 — accepted (AD-5); CONDITIONALLY_READY 75 MEDIUM is the determination of record | `ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` AD-5 |
| R3 | Post-ECOS lineage divergence (CR-1) | Resolved by AD-1 — recorded lineage retained; roadmap updated via `ROADMAP_ADDENDUM_CR1_RESOLUTION.md` | `ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` AD-1 |
| R4 | DRAFT successor charter standing (raw-material-only ambiguity) | AD-2: approved as programme-open raw material only; consumed by this programme-open (charter generated from it + interview authority) | `ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` AD-2 |
| R5 | Entry-debt register consolidation (C4/G2) | Resolved — §A4 above (this artefact) | AD-3 |

---

## Register Notes

1. **Sourcing fidelity:** every row reproduces its recorded source content — nothing was invented, re-routed, upgraded, or closed by this register beyond A4/R5 (the resolutions AD-3 and AD-2 themselves recorded). Where source records cite pre-migration `conversation_history/<X>` paths, the mapping `conversation_history/<X>` = `.fugue/history/<X>` applies (Governance Core §7).
2. **The five posture-unknown items** from determination Part 7 are traceable: register consolidation → §A4/R5 (resolved); N-era uncommitted surfaces → superseded by commit evidence (`a5e2d52e`/`0d20ecba`, `completion-authority-record.md` §6.2); 001 semver-resolver integration, D-9…D-13 contents, D+1 replay-surface coverage → recorded unknowns with disposition paths, visible to governance maintenance, no ECOS routing created.
3. **First disposition event:** the earliest ECOS tranche's charter evaluation dispositions §A1 (and any §A2 boundary decision). Until then, A1 remains OPEN — recorded, owned, visible — exactly as the readiness stage left it (G1 unchanged).

*End of register. This register catalogues; it dispositions nothing beyond the rows marked RESOLVED, which record authority acts taken elsewhere.*