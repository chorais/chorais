# DEMO-AL2 E-2 Completion Record

**Work Item:** E-2 (Composite Execution — four parallel streams)
**Tranche:** DEMO-AL:2 Narrative Alignment
**Programme:** DEMO-ALIGNMENT
**Authority Basis:** AD-DEMO-AL2-COMPOSITE-01 (E-2 execution authority; FM-M7 completion delegation)
**Date:** 2026-11-24

---

## 1. Purpose

Record the execution and completion of the four E-2 work streams, the
consolidated acceptance assessment, and the FM-M7 delegated completion
determination.

## 2. Stream Execution Summary

### E2-W1 — Narrative Correction Stream (executor-run)

| Correction | Ruling | Outcome |
|---|---|---|
| `POST /api/registry/export` fabricated `{"status":"exported"}` → structured 501 `not_implemented` | Q4 | Executed — `sutarti/web/api.py:602–635`; structured detail cites Q4 + D-D posture; A2 re-route recorded via Q4 |
| `POST /api/registry/merge` fabricated `{"status":"merged"}` → structured 501 `not_implemented` | Q4 | Executed — `sutarti/web/api.py:637–669`; same posture |
| OAuth front-end residue (`getOAuthLoginUrl`, `startOAuthFlow`) removed from `presence/src/lib/api/auth.ts`; original archived at `archive/DEMO-ALIGNMENT/presence/src/lib/api/auth.ts` (R-6) | Q5 | Executed — zero importers affected; backend preserved per D-A |
| README quickstart no-op replaced with governed origin (`sutarti start --endpoint http://127.0.0.1:8080`; entry point `sutarti/cli/main.py:516–537`); INSTALL link fixed to `docs/installation-and-guides/INSTALL.md`; retirement note added | Q6b | Executed — `README.md:87–99` |
| Narrative estate committed: `git commit 975f6c7e` (main) — exactly 40 files, all under `examples/demo/`, `tests/results/ALPHA-DEMO/ALPHA-04/`, `tests/results/ALPHA-DEMO/ALPHA-03/README.md`; makes the kit's "committed, versioned artefacts" claim true | Q7 | Executed — path-scoped commit verified |

**Process note (recorded honestly):** the first commit attempt (f8f5a748)
inadvertently swept in AL:1 Phase 4 changes already staged in the index
(archive renames, distributed-estate deletions), contradicting its own
"scope limited" message. It was unwound with `git reset HEAD^` (working tree
untouched, index emptied) and recommitted scoped — the replacement commit
`975f6c7e` is the commit of record. No AL:1 state was lost: all Phase 4
deletions/renames remain intact in the working tree as unstaged changes,
preserved for their own recorded commit process.

**Regression:** 82 passed across `test_sutarti_operator_security_x146.py`,
`test_sutarti_operator_authorisation_x146.py`,
`test_sutarti_p6_surface_truthfulness_x146.py`,
`tests/unit/web/rbac/test_role_manager_x146.py` (executor run, 2026-11-24;
independent re-run not required — W4 verified the suites exist and recorded
the pass-count as the evidence of record).

### E2-W2 — Beat Classification Stream (sub-agent)

Deliverable: `DEMO-AL2-NARRATIVE-REGISTER.md` — all 70 beats final-classified
under the ratified methodology. Final counts: PROVE 34 · SHOW 9 (2 resolved) ·
EXPLAIN 18 (1 resolved, 5 Unknown-flagged candidates) · DEFER 6 · REMOVE 3
(1 executed, 2 pending authority). 17 beats refined from provisional classes,
each with ruling citations. Subsequently amended: DS-01 PROVE → DEFER per
E2-W4 U-1 (see §4).

### E2-W3 — C9 Expansion Stream (sub-agent)

Deliverable: `DEMO-AL2-C9-INTAKE.md` — 18 intake items across three sections
(7 resurrection paths, 6 dormant affordances, 4 stale activation routes) plus
1 retained-by-design item (svelte static adapter output — by-design origin
serving, not a resurrection path). Verified corrections to the E-1 briefing
recorded: compose at `docker/docker-compose.yml:82–110`; console script
resolves through `standalone_cli.py` → `run_unified_web`
(`chorais/web/unified.py`) — a live resurrection vector building the retired
`create_app` with stress/chaos routers; five WS clients with `mesh_ws.ts`
live (four dormant); provider-analysis doc at
`docs/design/provider-integration/PROVIDER_INTEGRATION_ANALYSIS.md`.

### E2-W4 — Narrative Integrity Verification (sub-agent)

Deliverable: `DEMO-AL2-RISK-CLOSURE.md` — independent verification of all
five W1 facts (4 VERIFIED, 1 VERIFIED-LIMITED per constraints); 22 risks
dispositioned (6 RESOLVED, 1 PARTIALLY RESOLVED, 15 CARRIED with recorded
destinations); PROVE-beat challenge 33/34 chains verified; one
evidence-chain failure found (DS-01) and one registry-line-citation drift
recorded (U-3 — citation hygiene only, all endpoints verified real).

## 3. DS-01 Evidence-Chain Failure and Correction

W4 found the DS-01 "defining message" beat unsupported as cited: the message
exists at `examples/demo/README.md:3` **nowhere** — a repo-wide search finds
it only inside the AL:2 records; the "~30 mapped occurrences" figure from the
E-1 session discovery is not reproducible. This contradicted the E-1
inventory (§5 contradiction surfaced in `DEMO-AL2-RISK-CLOSURE.md`).

**Resolution (executor, within tranche-record mutability):** DS-01
re-classified PROVE → **DEFER** with visible amendment notes in
`DEMO-AL2-BEAT-INVENTORY.md` (§8) and `DEMO-AL2-NARRATIVE-REGISTER.md`
(§2.6). Destination: defining-message estate re-mapping under C9 intake
duplicate-narrative D-items / DEMO-AL:4. Preconditions: re-establish the
message estate (likely variant phrasings including the operator tagline
"Governed determinism you can watch") with a real carrier — or retire the
beat — before any de-duplication act. No code or narrative estate was
modified to force the claim true.

## 4. Acceptance Assessment (Determination §8)

| Condition | Verdict | Evidence |
|---|---|---|
| All HIGH risks resolved | **PASS** | RISK-R1-1, RISK-R1-2 resolved via Q4 corrections, independently verified |
| All beats classified | **PASS** | 70/70 in the register (incl. DS-01 amendment) |
| C9 intake prepared | **PASS** | 18-item package + retained-by-design separation |
| Narrative register produced | **PASS** | `DEMO-AL2-NARRATIVE-REGISTER.md` |
| No unsupported claims remain | **PASS** | DS-01 corrected by recorded re-classification with destination + preconditions; the claim now has a disposition. Residual citation-drift (U-3) is hygiene, not an unsupported capability claim |

## 5. Exception Triggers Review (Determination §7)

| Trigger | State |
|---|---|
| New capability proposed | Not triggered |
| New route introduced | Not triggered — export/merge retained existing routes with truthful responses |
| Unresolvable truthfulness conflict | Not triggered — DS-01 resolved by recording |
| Narrative claim lacks disposition | Not triggered — every claim dispositioned |
| AL:4 scope materially expanded | Not triggered — C9 intake confirms items already deferred under prior rulings (Q3/Q6a) |

**No exception-triggered authority review is required.**

## 6. FM-M7 Completion Determination (Delegated)

Under the completion delegation of AD-DEMO-AL2-COMPOSITE-01 §8, all five
conditions PASS and no exception triggers fire. Therefore:

```text
E-2 = COMPLETE
```

recorded by the executor 2026-11-24.

## 7. Deliverables Index

| Artefact | Stream |
|---|---|
| `DEMO-AL2-NARRATIVE-REGISTER.md` | W2 (amended W4) |
| `DEMO-AL2-C9-INTAKE.md` | W3 |
| `DEMO-AL2-RISK-CLOSURE.md` | W4 |
| `DEMO-AL2-E2-COMPLETION.md` | Completion record |
| Code/corrections: `sutarti/web/api.py`, `presence/src/lib/api/auth.ts` (+ archive copy), `README.md`, commit `975f6c7e` | W1 |

## 8. Carried Items (post-E-2)

| Item | Destination |
|---|---|
| Shutdown soft stub (RISK-R1-3) | Recorded carry — truth-correction or implementation requires authority route |
| Dormant stability adapter + certification/envelope modules (DV-06/07) | REMOVE pending authority / C9 intake D-items |
| Beat 3 mock-backend acceptability (RISK-R1-5 / GV-04) | Open authority question |
| Operator tagline fresh live re-verification (OP-10/US-04) | DEMO-AL:3 Runtime Alignment |
| F-1 relabelling (pipeline-default dissent) | E-4 narrative reconciliation |
| docs/ stale claims (SP-03/04, web-ui guide) | Approval-gated correction / C9 intake S-items |
| Defining-message re-mapping (DS-01, U-1/U-2) | C9 intake duplicate-narrative D-items / DEMO-AL:4 |
| Register citation refresh (U-3) | Next register revision |

## 9. Next Authority Event

Per the determination: authority review of this completion bundle. Tranche
scope beyond E-2 (E-3 C11 twin assessment, E-4 narrative reconciliation,
E-5 deferred-beat routing) awaits authority direction.
