# DEMO-AL2 Narrative Risk Register

**Work Item:** E-1 (Beat Inventory & Narrative Methodology)
**Tranche:** DEMO-AL:2 Narrative Alignment
**Programme:** DEMO-ALIGNMENT
**Authority Basis:** DEMO-AL:2-E1 (risk identification only — no mitigation executed)
**Date:** 2026-11-24

---

## 1. Purpose

Identify the five commissioned narrative risk categories as they manifest in
the inventoried beat estate (`DEMO-AL2-BEAT-INVENTORY.md`). This register
records risk only; mitigation occurs only through ratified methodology and
authority-approved dispositions.

Severity scale: HIGH (would fabricate or overstate capability) · MEDIUM
(misleading or stale) · LOW (cosmetic or provenance hygiene).

## 2. R-1 — Fabricated Narrative Risk

Narrative implies capability that does not exist, or state that is not real.

| ID | Beat(s) | Finding | Evidence | Severity |
|---|---|---|---|---|
| RISK-R1-1 | OP-16 | `POST /api/registry/export` returns fabricated `{"status":"exported"}` — a live, mounted beat asserting success for work that did not occur | `sutarti/web/api.py:602–618`; debt register §A1 lineage | **HIGH** |
| RISK-R1-2 | OP-17 | `POST /api/registry/merge` returns fabricated `{"status":"merged"}` — same pattern | `sutarti/web/api.py:620–635` | **HIGH** |
| RISK-R1-3 | OP-22 | Shutdown response sets `shutting_down` state without implementing background shutdown — implies availability-changing action occurred | `sutarti/web/api.py:806–821` | MEDIUM |
| RISK-R1-4 | DV-07 | Unused pure-frontend certification modules (`lib/security/certification.ts`, `envelope.ts`) — certification claims without a certification engine | Handoff discovery (static) | MEDIUM (dormant) |
| RISK-R1-5 | GV-04 | Demo Beat 3 runs on `demo_harness.py` = "real production modules, mock backend" — whether mock-backend evidence violates the no-simulator-fed-evidence constraint is unresolved | `examples/demo/README.md`; AD3-WP1-NARRATIVE-V1 Beat 3 | MEDIUM — **authority call, flagged not decided** |

**Position:** RISK-R1-1 and RISK-R1-2 are the only live fabricated-success
beats found on the governed origin. Both are A2-lineage-constrained; touching
them is an explicit recorded re-route. Raised as authority question **Q4**.

## 3. R-2 — Unsupported Claim Risk

Narrative asserts properties without recorded evidence.

| ID | Beat(s) | Finding | Evidence | Severity |
|---|---|---|---|---|
| RISK-R2-1 | OP-10 / US-04 | Operator tagline asserts "every event below originates from a real execution" — asserted in UI, runtime verification pending | `routes/operator/+page.svelte:95–99`; no live verification this session | MEDIUM — verifiable in E-2 |
| RISK-R2-2 | SP-05 / OP-09 | "Visible consensus (rank/dissent/veto)" claims exceed displayed state: dissent values are pipeline defaults, not live governance signals | ALPHA-03 F-1; AD3-WP1-NARRATIVE-V1 §4.1 | MEDIUM |
| RISK-R2-3 | DS-02 | Demo kit claims "committed, versioned artefacts" while `examples/demo/` and `ALPHA-04/` are untracked | `examples/demo/README.md:5`; git status (handoff) | MEDIUM — corrective is a commit (Q7) |

## 4. R-3 — Stale Narrative Risk

Documentation or instructions describe retired or absent estate.

| ID | Beat(s) | Finding | Evidence | Severity |
|---|---|---|---|---|
| RISK-R3-1 | IN-01 | README quickstart `cd chorais/web && python app.py` is a no-op (no `__main__`) | `README.md:88–94`; `chorais/web/app.py` | MEDIUM |
| RISK-R3-2 | IN-02 | README INSTALL.md link broken (actual: `docs/installation-and-guides/INSTALL.md`) | `README.md:85` | LOW |
| RISK-R3-3 | SP-01 | `docs/guides/web-ui.md` documents two-server topology (`chorais web` :8080 + `chorais presence` :5173) superseded by consolidated origin | `docs/guides/web-ui.md`; `chorais/cli/main.py:835,845` | MEDIUM |
| RISK-R3-4 | SP-03 | Drift-detection status doc claims `chorais.distributed` module — retired/absent | `docs/design/drift-detection/DRIFT_DETECTION_FRAMEWORK_STATUS.md:19, :287–293` | MEDIUM |
| RISK-R3-5 | SP-04 | Provider integration analysis claims `/chorais/distributed/endpoints/` and `provider_telemetry.py` — absent | `docs/design/PROVIDER_INTEGRATION_ANALYSIS.md:17, :1194` | MEDIUM |
| RISK-R3-6 | IN-03 | `install.sh:216` verifies `chorais-web` console script — verification of a resurrection path, not of the governed origin | `install.sh:216` | MEDIUM |

**Note:** RISK-R3-4/R3-5 sit in `docs/design/` — approval-gated for
modification. Corrections are proposed to authority, not self-executed.

## 5. R-4 — Duplicate Narrative Risk

Two or more surfaces telling the same story differently.

| ID | Beat(s) | Finding | Evidence | Severity |
|---|---|---|---|---|
| RISK-R4-1 | DV-06 | Two stability client implementations (`lib/stability/adapter.ts` vs inline page logic) with divergent paths | Handoff discovery | MEDIUM |
| RISK-R4-2 | OP-25/26 vs DV-05 | Presence REST/WS estate served truthfully on origin while dormant clients exist unimported — duplicated capability surface | `sutarti/web/api.py:856–1011`; `lib/api/presence.ts:40–95`; `lib/live/*_ws.ts` | LOW |
| RISK-R4-3 | DS-01 | Defining message appears in ~30 locations including the retired SPA bundle (`chorais/web/static/_app/immutable/nodes/16.CxV31fiz.js`) — message drift risk if any variant ages differently | Session discovery mapping | LOW |

## 6. R-5 — Orphan Capability Risk

Capability existing without consumer, narrative, or governance anchor.

| ID | Beat(s) | Finding | Evidence | Severity |
|---|---|---|---|---|
| RISK-R5-1 | OP-25/26 | Presence REST estate + 4 WS channels: truthful, mounted, zero page-level consumers | `sutarti/web/api.py:856–1011`; no imports found | MEDIUM |
| RISK-R5-2 | DV-04 | Dormant OAuth front-end clients with no origin route — contradict the D-A front-end retirement ruling | `lib/api/auth.ts:41–52`; AD-P7-REVIEW-01 D-A | MEDIUM — flagged Q5 |
| RISK-R5-3 | DV-05 | Dormant live WS clients (4 files, unused) | `lib/live/*_ws.ts` | LOW |
| RISK-R5-4 | C11 twin (Q2) | `StoryModeGenerator` exported from `chorais/runtime/user_runtime/__init__.py:24–77` + live unit test `test_user_runtime_story_mode_x27.py` — only consumer was the archived fabricated `/story` route | `chorais/runtime/user_runtime/story_mode.py:51`; archive record | MEDIUM |
| RISK-R5-5 | DV-03 | Resurrection paths can restart retired surfaces (compose service, console script, app.py stress/chaos mounts, broken Dockerfile entrypoint) — orphans that un-retire themselves | `pyproject.toml:22–30`; `docker-compose.yml:83–88`; `chorais/web/app.py:82–87`; `docker/web/Dockerfile:61–65,:80–84` | MEDIUM — flagged Q3/Q6 |

## 7. Register Summary

| Category | HIGH | MEDIUM | LOW | Total |
|---|---|---|---|---|
| R-1 Fabricated narrative | 2 | 3 | 0 | 5 |
| R-2 Unsupported claim | 0 | 3 | 0 | 3 |
| R-3 Stale narrative | 0 | 5 | 1 | 6 |
| R-4 Duplicate narrative | 0 | 1 | 2 | 3 |
| R-5 Orphan capability | 0 | 3 | 2 | 5 |

**22 risks recorded.** No mitigation executed under E-1. The two HIGH risks
(RISK-R1-1, RISK-R1-2) are live mounted fabricated-success beats — the single
most consequential narrative finding of E-1 — and are routed to authority
question Q4.

## 8. Constraints on Use

- Risks are inputs to E-2 dispositions, not authorisations.
- All remediation routes respect: A2 re-route discipline (R-3), D-A OAuth
  scope, C9 destination proposal, docs/ approval gates, and R-6
  preserve-on-remove.
- DA-P1 precedence: truthfulness governs every mitigation choice.
