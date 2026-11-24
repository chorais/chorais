# DEMO-AL2 Risk Closure Register

**Work Item:** E2-W4 (Narrative Integrity Verification)
**Tranche:** DEMO-AL:2 Narrative Alignment
**Programme:** DEMO-ALIGNMENT
**Authority Basis:** AD-DEMO-AL2-COMPOSITE-01 (composite authority, FM-M7) — determination §4 E2-W4 mandate: *challenge every PROVE beat; verify every SHOW beat; verify every EXPLAIN beat; identify unsupported claims. Expected outcome: no beat stronger than its evidence chain.*
**Inputs:** `DEMO-AL2-BEAT-INVENTORY.md` (70 beats); `DEMO-AL2-NARRATIVE-REGISTER.md` (final classifications); `DEMO-AL2-RISK-REGISTER.md` (22 risks); `DEMO-AL2-AUTHORITY-QUESTIONS.md`; `DEMO-AL2-C9-INTAKE.md`
**Date:** 2026-11-24
**Verification mode:** read-only inspection, read-only git commands (`git --no-pager show/log/status/branch`). No test suites run, no servers started, no code/docs/archive modified. Sole write: this file.

**DA-P1 governing note:** where verification failed or weakened a claim, the failure is recorded below — nothing is papered over. Two findings of substance were produced: (1) the DS-01 defining-message evidence chain is **not supported** by the cited artefact (§5, item U-1); (2) several register line citations drifted after the E2-W1 edit (§1 note, §5 item U-3). Both are recorded, not repaired.

---

## 1. Independent Verification of the Five E2-W1 Execution Facts

### Fact 1 — Registry export/merge fabricated stubs truth-corrected to structured 501 (Q4) — **VERIFIED**

- `sutarti/web/api.py:602–635` — `POST /api/registry/export` now raises `HTTPException(status_code=501)` with structured detail `{"error": "not_implemented", "implemented": False, ..., "authority": "AD-DEMO-AL2-COMPOSITE-01 ruling Q4 (2026-11-24)"}`; docstring records the removal of the prior fabricated `status: exported` claim and the AD-P7-REVIEW-01 ruling D-D posture.
- `sutarti/web/api.py:637–669` — `POST /api/registry/merge` identical pattern; fabricated `status: merged` removed; authority citation Q4 present in the detail payload.
- No occurrence of `"exported"` / `"merged"` success responses remains on either surface (verified by direct read of both handler bodies).
- A2-lineage re-route is recorded in both docstrings ("A2-lineage re-route recorded via Q4"), satisfying the debt-register §A1 disposition rule.

### Fact 2 — OAuth front-end residue removed and archived (Q5) — **VERIFIED**

- `presence/src/lib/api/auth.ts` now contains only `login` / `logout` / `getMe`; `getOAuthLoginUrl` and `startOAuthFlow` are absent. Explanatory comment at `presence/src/lib/api/auth.ts:41–46` cites AD-DEMO-AL2-COMPOSITE-01 ruling Q5, the archive path, and the D-A backend-preservation boundary.
- **Archive copy verified:** `archive/DEMO-ALIGNMENT/presence/src/lib/api/auth.ts` exists and is **byte-identical to the git HEAD (pre-edit) version of the file** (verified: `git show HEAD:presence/src/lib/api/auth.ts | diff - archive/...` → no differences). The archived copy contains the removed OAuth functions (former lines 41–56), so the pre-edit content is preserved exactly.
- **Importer safety verified:** the two live importers (`presence/src/lib/components/Header.svelte:3` imports `logout`; `presence/src/routes/login/+page.svelte:4` imports `login`) import only surviving functions; no importer of the removed OAuth functions exists anywhere in `presence/src` (verified by grep).

### Fact 3 — README quickstart replaced with governed origin; INSTALL link fixed (Q6b) — **VERIFIED**

- `README.md:90–91` — quickstart is now `sutarti start --endpoint http://127.0.0.1:8080` under the heading "Web Server (Governed Operator Origin)".
- **Entry point verified:** `sutarti/cli/main.py:516–537` — the `start` command builds `create_sutarti_api(runtime)` and runs it under `uvicorn.run`, i.e. the documented command boots the governed origin.
- `README.md:86` — INSTALL link now points to `docs/installation-and-guides/INSTALL.md`; **target file exists** (verified on disk).
- `README.md:96–99` — retirement note present, explaining the retired `cd chorais/web && python app.py` no-op and citing AD-DEMO-AL2-COMPOSITE-01 ruling Q6b.

### Fact 4 — Narrative estate committed under Q7 — **VERIFIED**

- `git --no-pager show --stat 975f6c7e`: **40 files changed, 2869 insertions(+), 1 deletion(-)**.
- Path conformance verified: `git show --name-only --format= 975f6c7e | grep -v -E '^(examples/demo/|tests/results/ALPHA-DEMO/ALPHA-04/|tests/results/ALPHA-DEMO/ALPHA-03/README.md)'` returned **zero** lines — every committed path is within the three authorised locations.
- `git --no-pager branch --contains 975f6c7e` → `main`. Commit is on main as recorded.

### Fact 5 — Targeted regression 82 passed — **VERIFIED (LIMITED: artefact-existence only; not independently re-run)**

- All four cited test files exist: `tests/unit/test_sutarti_operator_security_x146.py`, `tests/unit/test_sutarti_operator_authorisation_x146.py`, `tests/unit/test_sutarti_p6_surface_truthfulness_x146.py`, `tests/unit/web/rbac/test_role_manager_x146.py`.
- The 82-pass result is **executor-asserted (2026-11-24)**. This work stream did **not** re-run the suites — the E2-W4 constraints explicitly forbid running test suites — so the pass count rests on the executor's record and cannot be independently confirmed from this session. Recorded honestly per DA-P1; no contradiction was found in any artefact inspected.

### Verification note — citation drift (recorded, not repaired)

The register and inventory cite `sutarti/web/api.py` line numbers captured **before** the E2-W1 export/merge rewrite, which lengthened those two handlers by ~34 lines net. Post-edit actuals: `POST /auth/login` is defined in `sutarti/web/security.py:934` (router mounted at `api.py:302`), `POST /api/shutdown` at `:841`, `GET /api/diagnostics` at `:860`, WS channels at `:890–929`, presence REST at `:944–1040`. All cited **endpoints were located and verified at their current lines**; only the line numbers are stale. This is a citation-hygiene finding (§5, item U-3), not an evidence-chain failure — no beat's claim rests on a missing endpoint.

---

## 2. Risk Closure Register (22 risks)

| ID | Risk | Disposition | Evidence / Destination |
|---|---|---|---|
| RISK-R1-1 | Fabricated registry export success (OP-16) | **RESOLVED** | Truth-corrected under Q4 and verified: `sutarti/web/api.py:602–635` raises structured 501 `not_implemented` citing Q4 and the D-D posture; no success claim remains. A2 re-route recorded via Q4. |
| RISK-R1-2 | Fabricated registry merge success (OP-17) | **RESOLVED** | Same correction verified at `sutarti/web/api.py:637–669`. |
| RISK-R1-3 | Shutdown soft stub implies availability change (OP-22) | **CARRIED** → DEMO-AL:4 | Verified still present: `sutarti/web/api.py:841–856` returns `shutting_down` with an in-code comment admitting no background shutdown. Beat held at SHOW with a presentation/disclosure corrective; any functional change (real background shutdown or truthful response shape) is outside SHOW-class authority — recorded destination DEMO-AL:4 (surface-behaviour intake alongside the deferred capability decisions). |
| RISK-R1-4 | Dormant certification/envelope modules (DV-07) | **CARRIED** → C9 intake (item D4) / DEMO-AL:4 | `presence/src/lib/security/{certification,envelope}.ts` remain present, unused (C9 intake D4: no importers, verified by grep 2026-11-24). Beat DV-07 held at REMOVE-pending-authority; destination recorded in `DEMO-AL2-C9-INTAKE.md` §3 D4 (archive with CEIT-2.8.4.8/.9 provenance). |
| RISK-R1-5 | Beat 3 mock backend vs simulator-evidence constraint (GV-04) | **CARRIED** → open authority question | Mock-backend characterisation verified live in the estate: `examples/demo/README.md:19` ("real production modules, mock backend"). No ruling in Q1–Q7 decided acceptability; beat held at SHOW with the flag; destination: explicit authority ruling (DEMO-AL:3/DEMO-AL:4 readiness review of the demo kit; re-class to DEFER or re-record with real backend if disqualifying). |
| RISK-R2-1 | Operator tagline "every event below originates from a real execution" (OP-10 / US-04) | **PARTIALLY RESOLVED** | **Honest posture (per mandate):** the claim is verified against **recorded AL:1 burn-in evidence** — `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS3-BURN-IN.md:49–55` (BI3-3): authenticated `/ws/live` handshake upgraded (BI3-3-WS-UPGRADE), and executions-channel frames carrying the **real** `exec_id` from the **real** execution path (BI3-3-EXEC-EVENT), plus persisted-trace polling evidence (BI3-3-POLL). This supports the tagline's substance on recorded evidence. **Fresh live re-verification is assigned to DEMO-AL:3 Runtime Alignment.** OP-10/US-04 are **NOT upgraded to PROVE** on recorded evidence alone; both remain EXPLAIN-candidate pending the live pass (inventory §11.2). |
| RISK-R2-2 | "Visible consensus" claims exceed displayed state (SP-05 / OP-09) | **CARRIED** → E-4 relabelling per ALPHA-03 F-1 | F-1 verified real: `tests/results/ALPHA-DEMO/ALPHA-03/README.md:55` (dissent/confidence are pipeline defaults, AP-1 relabelling needed) and `AD3-WP1-NARRATIVE-V1.md:120` (§4.1 "PIPELINE DEFAULTS — F-1 disposition: relabel, disclose, preserve"). Relabelling is not yet applied to the `/personas` display; carried to the F-1 corrective (E-4 relabelling), shared corrective family OP-09 / US-05 / GV-10 / SP-05. |
| RISK-R2-3 | "Committed, versioned artefacts" claim while estate untracked (DS-02) | **RESOLVED** | Q7 executed and verified: commit `975f6c7e` on main, exactly 40 files, all within the authorised estate (Fact 4). `examples/demo/README.md:5` claim is now true against the committed estate. |
| RISK-R3-1 | README quickstart no-op (IN-01) | **RESOLVED** | Q6b executed and verified: `README.md:90–99` now documents the governed origin with a retirement note (Fact 3). |
| RISK-R3-2 | Broken INSTALL link (IN-02) | **RESOLVED** | Q6b executed and verified: `README.md:86` → `docs/installation-and-guides/INSTALL.md`, target exists (Fact 3). |
| RISK-R3-3 | `docs/guides/web-ui.md` documents retired two-server topology (SP-01) | **CARRIED** → C9 intake (item S1) / approval-gated | Verified still present: `docs/guides/web-ui.md:9–23` documents `chorais web` :8080 + `chorais presence` as "recommended" interfaces. docs/guides correction is an in-tranche SHOW corrective per the register, but the C9 intake (S1) sequences the rewrite after the R3 console-script decision; held with destination C9 intake S1. |
| RISK-R3-4 | Drift-detection doc claims `chorais.distributed` (SP-03) | **CARRIED** → C9 intake (item S2) / approval-gated | Verified: `docs/design/drift-detection/DRIFT_DETECTION_FRAMEWORK_STATUS.md:19` makes the claim; `chorais/distributed/**` is absent from the working tree (git status shows the deletions). docs/design is approval-gated; disposition (archive vs annotate) recorded at C9 intake S2 for DEMO-AL:4. |
| RISK-R3-5 | Provider-integration analysis claims absent modules (SP-04) | **CARRIED** → C9 intake (item S3) / approval-gated | Verified: `docs/design/provider-integration/PROVIDER_INTEGRATION_ANALYSIS.md:17, :1194` (path per C9 intake's corrected location); both claimed estates absent. Destination C9 intake S3. |
| RISK-R3-6 | `install.sh:216` verifies `chorais-web` resurrection path (IN-03) | **CARRIED** → C9 intake (item R4) / DEMO-AL:4 | Verified: `install.sh:216` commands array still includes `"chorais-web"` (missing commands only downgrade to a warning). Sequenced with the R3 console-script decision per C9 intake R4; no executor action. |
| RISK-R4-1 | Two divergent stability clients (DV-06) | **CARRIED** → C9 intake (item D3) | `presence/src/lib/stability/adapter.ts` unmounted, divergent; targets `/api/stability/envelope/*` which is not observed on the origin (C9 intake D3). Beat DV-06 held at REMOVE-pending-authority with R-6 archival preference; destination C9 intake D3. |
| RISK-R4-2 | Duplicated presence REST/WS capability surface (OP-25/26 vs DV-05) | **CARRIED** → C9 intake (items D1/D2) → DEMO-AL:4 telemetry intake | Endpoints verified live on the origin (presence REST `:944–1040`; WS `:890–929`); clients dormant (`lib/api/presence.ts` no importers; `lib/live/*_ws.ts` — four unused, `mesh_ws.ts` live per C9 intake D2's corrected count). Held at DEFER with destination DEMO-AL:4 telemetry intake. |
| RISK-R4-3 | Defining-message duplication across ~30 locations (DS-01) | **CARRIED** → C9 intake D-items → DEMO-AL:4, with a verification caveat | **Caveat recorded (DA-P1):** the "~30 mapped occurrences" figure could not be reproduced this session — a repo-wide search (all file types, excluding `node_modules`/`.git`) for the defining message ("show me what you did, how you did it, and why it is true") found it **only in the AL:2 inventory and register themselves**, and not in `examples/demo/README.md` nor the retired SPA bundle. Either the message estate was rephrased/retired since the E-1 session-discovery mapping, or the original mapping used variant phrasings. The duplicate-narrative risk remains carried (C9 intake / DEMO-AL:4) with a **re-mapping precondition** before any de-duplication act. See also §5 item U-1 (DS-01 evidence-chain failure). |
| RISK-R5-1 | Presence REST estate: mounted, truthful, zero consumers (OP-25) | **CARRIED** → DEMO-AL:4 telemetry intake | Endpoints verified present and truthful (`sutarti/web/api.py:944–1040`, incl. AP-1 fabrication-removal notes at `:999–1030`); orphan status per C9 intake D1 (no importers). Beat DEFER with binding precondition (wire a consuming surface or retire; no interim façade). |
| RISK-R5-2 | Dormant OAuth front-end clients (DV-04) | **RESOLVED** | Q5 executed and verified (Fact 2): residue removed, archive byte-identical to pre-edit HEAD, importers safe, backend preserved per D-A. |
| RISK-R5-3 | Dormant live WS clients (DV-05) | **CARRIED** → C9 intake (item D2) → DEMO-AL:4 telemetry intake | Four unused WS clients verified (C9 intake D2, with the corrected five-file count — `mesh_ws.ts` is live and not an intake item). Held at DEFER; paired with OP-26. |
| RISK-R5-4 | C11 story twin orphan export (Q2) | **CARRIED** → C9 intake (item D6) / DEMO-AL:4 intake | `StoryModeGenerator` at `chorais/runtime/user_runtime/story_mode.py:51`, exported via `__init__.py`, unit test live — per Q2 (ARCHIVE FINAL) and C9 intake D6 (atomic archive of module + export + test). No deletion in AL:2. |
| RISK-R5-5 | Resurrection paths can un-retire retired surfaces (DV-03 / IN-03) | **CARRIED** → C9 intake (items R1–R5) / DEMO-AL:4 expanded C9 | Full resurrection set recorded and verified in `DEMO-AL2-C9-INTAKE.md` §2 (R1 Dockerfile entrypoint, R2 compose service, R3 console script, R4 install verification, R5 stress/chaos mounts, R7 clean). Estate-wide review at DEMO-AL:4 per Q3/Q6a; paths dormant-but-reachable, no executor action. |

### Closure counts

- **RESOLVED: 6** — R1-1, R1-2 (Q4); R2-3 (Q7); R3-1, R3-2 (Q6b); R5-2 (Q5).
- **PARTIALLY RESOLVED: 1** — R2-1 (recorded-evidence posture established; live re-verification assigned to DEMO-AL:3).
- **CARRIED: 15** — R1-3 (DEMO-AL:4), R1-4 (C9/D4), R1-5 (authority ruling), R2-2 (E-4/F-1), R3-3 (C9/S1), R3-4 (C9/S2), R3-5 (C9/S3), R3-6 (C9/R4), R4-1 (C9/D3), R4-2 (C9/D1/D2 → telemetry intake), R4-3 (C9 D-items, re-mapping precondition), R5-1 (telemetry intake), R5-3 (C9/D2), R5-4 (C9/D6), R5-5 (C9/R1–R5, expanded C9).

All 22 risks dispositioned. Both HIGH risks (R1-1, R1-2) are RESOLVED with verified evidence. Every carried risk names a recorded destination; none is orphaned.

---

## 3. PROVE-Beat Challenge (34 PROVE beats)

Method: for each PROVE beat the register's cited evidence chain was checked against the underlying artefacts — the AL:1 burn-in records (`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/`), the origin code, and the ALPHA-03 narrative estate. Spot-verification depth is recorded per family; no beat is accepted on the register's word alone where the chain could be checked directly.

### 3.1 Operator family

| Beat | Cited chain | Verdict | Evidence checked |
|---|---|---|---|
| OP-01 | WS1-BURN-IN; WS3-BURN-IN BI3-1 | **VERIFIED** | `WS3-BURN-IN.md:32–39` — BI3-1-LOGIN-200, role resolution from RoleManager (not hardcoded), session cookie contract, runtime access under session. Login route verified real (`sutarti/web/security.py:934`, router mounted `api.py:302`). |
| OP-02 | WS3-BURN-IN | **VERIFIED** | Session lifecycle governed by the same BI3-1 chain; logout/me endpoints present on the auth router (`security.py:903+`). |
| OP-03 | WS3-BURN-IN BI3-4 | **VERIFIED** | `WS3-BURN-IN.md:62–69` — BI3-4-POLICY-200, mechanisms with runtime+policy+evidence traces, route map as data. `GET /api/security/policy` verified at `api.py:317`; `ROUTE_PERMISSIONS` at `authorisation.py:77`. |
| OP-04 | WS3-BURN-IN BI3-2 | **VERIFIED** | `WS3-BURN-IN.md:41–47` — BI3-2-SUMMARY/PRESENCE/OBSERVABILITY 200s; BI3-6-RUNTIME-200 (`:95`). Endpoints verified at `api.py:395, :406, :445`. |
| OP-05 | WS3-BURN-IN BI3-3 | **VERIFIED** | `WS3-BURN-IN.md:49–55` — BI3-3-WS-UPGRADE (authenticated handshake) + BI3-3-EXEC-EVENT (real exec_id from the real execution path). `WS /ws/live` at `api.py:358`. |
| OP-06 | AL:1 implementation evidence (truthful idle 204) | **VERIFIED** | `api.py:381–392` — 204 when no real event exists, with the AP-1 docstring ("never a fabricated payload"). Code-level chain; consistent with the P6 truthful-surface posture. |
| OP-07 | "WS3 burn-in 200" for `/api/personas` | **VERIFIED (citation imprecise)** | `/api/personas` is **not** in `WS3-BURN-IN.md`. The 200 evidence exists in the AL:1 record at `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/session-log.md:1044` ("GET /api/personas, /api/clusters, /api/registry/inspect -> 200"). Chain is real but the cited source is the session log, not the burn-in record. Endpoint verified at `api.py:417–428`. Citation correction recommended; claim itself supported. |
| OP-08 | WS3 burn-in; WS /ws/live events | **VERIFIED** | BI3-3-EXEC-EVENT (`WS3-BURN-IN.md:54`) — `POST /api/execute` produced a live executions-channel frame with the real identity. Endpoint at `api.py:477`. |
| OP-11 | WS3 burn-in 200 | **VERIFIED (same session-log locator as OP-07)** | `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/session-log.md:1044` (`/api/registry/inspect -> 200`); endpoint at `api.py:523`. |
| OP-12 | P6 evidence (0 runtime plugins) | **VERIFIED** | `P6-EVIDENCE.md:17, :26` — BI6-2-POLICY-PUBLISHED for `GET /api/runtime/plugins`; ROUTE_PERMISSIONS published as data. Endpoint at `api.py:536`. |
| OP-15 | AL:1 implementation evidence | **VERIFIED** | `GET /api/registry/distributed` at `api.py:586`; cited in the AL:1 surface inventory (`WS3-MIGRATION-INVENTORY.md`). |
| OP-18 | AL:1 implementation evidence | **VERIFIED** | `GET /api/observe` at `api.py:674`. |
| OP-19 | AL:1 implementation evidence | **VERIFIED** | `GET /api/presence` `:703`; `/api/presence/cluster` `:712`; also BI3-2-PRESENCE 200 (`WS3-BURN-IN.md:46`). |
| OP-20 | WS3 permission mapping (CONFIGURE) | **VERIFIED** | Join/leave/list at `api.py:731, :749, :761`; BI3-4-ROUTE-MAP records `cluster/join=configure` (`WS3-BURN-IN.md:68`); BI3-5-CONFIGURE-403 (`:83`). |
| OP-21 | WS3 permission mapping (EXECUTE) | **VERIFIED** | Proxy at `api.py:798`; BI3-4-ROUTE-MAP `cluster/proxy=execute`. |
| OP-23 | AL:1 implementation evidence | **VERIFIED** | `GET /api/diagnostics` at `api.py:860`. |

### 3.2 User family

| Beat | Cited chain | Verdict | Evidence checked |
|---|---|---|---|
| US-01 | AL:1 implementation evidence | **VERIFIED** | `presence/src/routes/+page.svelte:6–11` — unauthenticated → `goto('/login')`; authenticated → `goto('/runtime')`. |
| US-02 | WS1 burn-in walkthrough | **VERIFIED** | `WS1-BURN-IN.md:48` (AC5-LOGIN-200, wire contract) and `:81` (POST /auth/login 200). |
| US-03 | WS3 burn-in (200 + 101) | **VERIFIED** | BI3-1-RUNTIME-ACCESS (200) + BI3-3-WS-UPGRADE (101). |
| US-06 | WS3 burn-in | **VERIFIED** | Registry-inspect 200 in the AL:1 session log (`:1044`); page exists. |
| US-07 | P6 evidence (truthful 0) | **VERIFIED** | P6-EVIDENCE plugin-route policy chain (`:17, :26`); loader fetches the live `/api/runtime/plugins` (`lib/plugins/loader.ts:55`). |
| US-14 | Implementation evidence | **VERIFIED** | `routes/darkmode/+page.svelte` exists; cosmetic scope as classified. |

### 3.3 Administrative / Developer / Governance / Discovery families

| Beat | Cited chain | Verdict | Evidence checked |
|---|---|---|---|
| AD-01 | WS3-BURN-IN BI3-5 | **VERIFIED** | `WS3-BURN-IN.md:74–85` — live 403s with named permissions across EXECUTE / CONFIGURE / ADMIN_ACTION, plus the 401-vs-403 granularity check. |
| AD-02 | WS3 closure F-3 | **VERIFIED** | `WS3-CLOSURE-DETERMINATION-DRAFT.md:137` (F-3 section) and `:108` (WS3-AC-3: unknown subject / unassigned role / unknown permission → deny). |
| DV-01 | WS1/WS3/P6 test outputs | **VERIFIED** | `WS1-test-output.txt`, `WS3-test-output.txt`, `P6-test-output.txt` all exist under `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/`. |
| DV-02 | WS3 BI3-4; `authorisation.py:77–115` | **VERIFIED** | `ROUTE_PERMISSIONS` at `authorisation.py:77` with the "single source" comment (`:71–75`); served as data at `/api/security/policy` (BI3-4). |
| GV-01 | AD3-WP1-NARRATIVE-V1 (v1.0 AUTHORITATIVE) | **VERIFIED** | File header confirms v1.0 AUTHORITATIVE status; Beat 0 at `:42`. |
| GV-02 | Narrative Beat 1 | **VERIFIED** | `AD3-WP1-NARRATIVE-V1.md:50` ("The Compiler Refuses to Guess"); live re-verification chain recorded in the file header (Scenario A lint fail-closed captures). |
| GV-03 | Narrative Beat 2 | **VERIFIED** | `:58` ("Same Source, Same Hash"); header records `chord run` twice byte-identical. |
| GV-06 | Narrative Beat 5 | **VERIFIED** | `:82` (Beat 5 — Lattice Governed Discovery Fabric); header records Stage-4 corruption re-verification live 2026-11-23. |
| GV-07 | Narrative Beat 6 | **VERIFIED** | `:91` (Beat 6 — Close: Re-verification). |
| GV-08 | WP5 suite | **VERIFIED** | All four cited files exist (`AD3-WP5-PRESENTER-GUIDE.md`, `AD3-WP5-OPERATOR-RUNBOOK.md`, `AD3-WP5-FALLBACK-MATRIX.md`, `AD3-WP5-AP1-CHECKLIST.md`); C-2 amendments verified at `AD3-WP5-OPERATOR-RUNBOOK.md:38–40` and `:112`. |
| GV-09 | Narrative §4.3 | **VERIFIED** | `AD3-WP1-NARRATIVE-V1.md:133` (§4.3 Governance-present vs governance-absent, F-3). |
| **DS-01** | `examples/demo/README.md:3`; ~30 mapped occurrences | **EVIDENCE-CHAIN FAILURE — weaker than claimed** | The cited artefact does not contain the claim. `examples/demo/README.md:3` carries the tagline "Governed determinism you can watch" and the "committed, versioned artefacts" line (`:5`) — **not** the defining message ("show me what you did, how you did it, and why it is true"). A repo-wide search (all file types, excluding `node_modules`/`.git`) finds the defining message **only inside the AL:2 inventory and register themselves** — zero occurrences in the live narrative estate, the demo kit, or the retired SPA bundle. The "~30 mapped occurrences (session discovery)" figure is not reproducible. **Disposition:** DS-01's PROVE class is unsupported as evidenced. Recorded, not repaired (write-only constraint). Destination: C9 intake duplicate-narrative re-mapping / DEMO-AL:4 — either re-map the defining-message estate (if variant phrasings were the basis of the original mapping) and re-cite a real carrier, or re-class the beat. Until then DS-01 must not be presented as a PROVE beat. |

### 3.4 Operator-page tagline beats (OP-10 / US-04) — recorded honest posture

Per the mandate: OP-10 / US-04 are held at **EXPLAIN-candidate** in the register and are **not upgraded** here. The posture recorded:

- **Verified against recorded AL:1 burn-in evidence:** `WS3-BURN-IN.md:49–55` (BI3-3) demonstrates an authenticated WebSocket upgrade on `/ws/live` and executions-channel events carrying the real `exec_id` from the real execution path, with persisted-trace polling confirmation. This is the strongest recorded support the tagline's substance ("events originate from real executions") has.
- **Fresh live re-verification is assigned to DEMO-AL:3 Runtime Alignment.** Recorded evidence alone does not satisfy the PROVE bar for a present-tense runtime claim (inventory §11.2 Unknown stands; no server was started this session).
- If the DEMO-AL:3 pass confirms the claim live, upgrade to PROVE is justified; if it fails, the wording is corrected (EXPLAIN) or narrowed. No self-upgrade occurred.

### 3.5 PROBE result

- 33 of 34 PROVE beats: evidence chain exists and says what is claimed (two with citation-locator imprecision — OP-07/OP-11 cite the burn-in record where the 200 evidence actually sits in the AL:1 session log; both chains verified real).
- **1 of 34 (DS-01): evidence chain missing/weaker than claimed** — recorded above and carried with destination.

---

## 4. SHOW / EXPLAIN Verification

Every SHOW/EXPLAIN beat's divergence/corrective was checked against the cited artefact.

| Beat | Class | Verdict | Checked |
|---|---|---|---|
| OP-09 | SHOW | **VERIFIED** | Divergence real: F-1 records displayed confidence/dissent as pipeline defaults (`ALPHA-03/README.md:55`; `AD3-WP1-NARRATIVE-V1.md:120` §4.1). Corrective (relabel/disclose/preserve) is the recorded F-1 disposition. |
| OP-13 | EXPLAIN | **VERIFIED** | Plugin-detail page fetches `/api/runtime/plugins/{name}` (`presence/src/lib/plugins/loader.ts:331`); no such route exists on the origin (full route decorator scan) → truthful-Unknown; P6 D-1/D-4 determinations verified (`P6-EVIDENCE.md:36, :38`). |
| OP-14 | EXPLAIN | **VERIFIED** | `GET /api/registry/local` returns structured 501 `not_implemented` with AD-P7-REVIEW-01 D-D authority citation (`api.py:553–581`). |
| OP-16 / OP-17 | EXPLAIN (corrected) | **VERIFIED** | Q4 correction verified (§1 Fact 1). Narrative presents not-implemented as designed behaviour. |
| OP-22 | SHOW | **VERIFIED** | Soft stub confirmed: `api.py:841–856` returns `shutting_down` without background shutdown (comment admits it). Presentation-not-faithful divergence real; corrective is display/disclosure only. |
| OP-24 | EXPLAIN | **VERIFIED** | Exemption is deliberate and documented: `authorisation.py:71–75` ("deliberately absent: exempt unauthenticated reachability probes"); `ROUTE_PERMISSIONS` contains no health/ready entries. |
| US-04 | EXPLAIN-candidate | **VERIFIED** | Tracks OP-10; posture recorded in §3.4. |
| US-05 | SHOW | **VERIFIED** | Execution true (OP-08/BI3-3); outcome-display unfaithful (F-1). First-failure precedence correctly applied. |
| US-08 | EXPLAIN | **VERIFIED** | Same loader/detail chain as OP-13. |
| US-09 | EXPLAIN | **VERIFIED** | P6 D-1 (`P6-EVIDENCE.md:36`): no backend route, 404 verified, `BackgroundJobsPanel` renders `<SurfaceUnknown>`. |
| US-10 / US-11 / US-13 | EXPLAIN | **VERIFIED** | P6 D-4 (`P6-EVIDENCE.md:38`): truthful Unknown only, zero wiring, zero façade; `lib/api/surface.ts:1–27` convention verified (Truthful 404 Principle, DEMO-AL:1-P6-OPEN-01). Pages exist. |
| US-12 | EXPLAIN | **VERIFIED** | Truthful statement present in the page itself: `presence/src/routes/performance/+page.svelte:68` ("not served by the operator origin. No metrics are invented here."). |
| US-15 | EXPLAIN | **VERIFIED** | `presence/src/routes/settings/+page.svelte:13` — "Settings will be available in a future release." Deferral wording; no present/imminent-capability implication found. |
| IN-01 | EXPLAIN → resolved | **VERIFIED** | README corrected (Fact 3). |
| IN-02 | SHOW → resolved | **VERIFIED** | Link fixed, target exists (Fact 3). |
| GV-04 | SHOW + flag | **VERIFIED** | Mock-backend characterisation verified (`examples/demo/README.md:19`); authority flag correctly retained open (no Q1–Q7 ruling decides it). |
| GV-05 | EXPLAIN | **VERIFIED** | External dependency real: `examples/demo/README.md:55, :139–140` (Ollama `192.168.68.86:11434`, `gemma4:12b` pre-flight). Corrective (disclosure in narrative/runbook) is pending as classified — carried as the F-class corrective itself. |
| GV-10 | SHOW | **VERIFIED** | F-1 relabelling verified pending (see OP-09). Binding note (verify F-1 applied before next demo) stands. |
| DS-02 | SHOW → resolved | **VERIFIED** | Q7 commit verified (Fact 4). |
| SP-01 | SHOW | **VERIFIED** | Two-server topology text confirmed at `docs/guides/web-ui.md:9–23` ("recommended" language present). |
| SP-02 | DEFER | **VERIFIED** | `scripts/mesh_health_validator.py:317, :329` target `/api/mesh/topology` and `/api/mesh/nodes`; neither exists on the origin (route scan). Destination DEMO-AL:4 mesh intake recorded. |
| SP-03 | EXPLAIN-candidate | **VERIFIED** | Claim confirmed at `DRIFT_DETECTION_FRAMEWORK_STATUS.md:19` (and `:287–293` export list); `chorais/distributed/**` absent. Approval-gated posture correct; Unknown honestly recorded. |
| SP-04 | EXPLAIN-candidate | **VERIFIED** | Claims confirmed at `PROVIDER_INTEGRATION_ANALYSIS.md:17, :1194` (corrected path per C9 intake S3); both claimed estates absent. |

**Result:** every SHOW/EXPLAIN beat's divergence/corrective is backed by a real, locatable artefact. No SHOW/EXPLAIN beat was found over- or under-claimed.

---

## 5. Unsupported-Claim Sweep

Final list of narrative claims lacking (or weakened) evidence chains. Target state: none unsupported without a recorded carry.

| ID | Claim | Finding | Disposition |
|---|---|---|---|
| **U-1** | DS-01 "defining message" beat (PROVE): the message "show me what you did, how you did it, and why it is true" as a platform identity claim carried by `examples/demo/README.md:3` and ~30 mapped occurrences | **Unsupported as cited.** The cited line contains a different tagline; the defining message appears in zero narrative surfaces repo-wide (only in the AL:2 records); the ~30 count is not reproducible. The one genuine evidence-chain failure of the PROVE challenge (§3.3). | **Carried** — destination: C9 intake duplicate-narrative D-items / DEMO-AL:4 with re-mapping precondition. Required correction (by a stream with write authority over the register): re-map the defining-message estate and re-cite a real carrier, or re-class DS-01. Until then DS-01 is not presentable as PROVE. |
| **U-2** | RISK-R4-3's "~30 locations" duplicate-narrative figure | Not reproducible this session (same search as U-1). The *risk category* (message drift across duplicate surfaces) remains plausible in principle but its quantified basis is unverified. | **Carried** — same destination as U-1; the re-mapping must re-establish (or retire) the count before any de-duplication act. |
| **U-3** | Register/inventory `api.py` line citations (e.g. login `:939`, shutdown `:806–821`, WS `:856–906`, presence REST `:910–1011`) | Stale relative to the post-E2-W1 file (citations match the pre-edit snapshot; actuals recorded in §1 note). All cited endpoints verified real at current lines — no capability claim fails. | **Recorded** — citation-hygiene correction to the register is recommended at the next register revision; no beat re-classification implied. |
| **U-4** | Fact 5 pass-count (82) | Executor-asserted; not independently re-runnable under E2-W4 constraints (test suites forbidden). | **Recorded** — the recorded executor run of 2026-11-24 stands as the evidence of record; no contradicting artefact found. |

**No other unsupported claims were found.** All 34 PROVE chains except DS-01 are backed by locatable artefacts that say what is claimed; all 24 SHOW/EXPLAIN divergences/correctives are backed; all 15 carried risks have destinations.

---

## 6. Completion Assessment Against Determination §8

| # | Condition | Verdict | Basis |
|---|---|---|---|
| 1 | All HIGH risks resolved? | **PASS** | RISK-R1-1 and RISK-R1-2 — the only HIGH risks — are RESOLVED and independently verified (structured 501 handlers at `api.py:602–669`, Q4 authority in the response payloads). |
| 2 | All beats classified? | **PASS** | 70/70 beats carry exactly one final primary class in `DEMO-AL2-NARRATIVE-REGISTER.md` (34 PROVE / 9 SHOW / 18 EXPLAIN / 6 DEFER / 3 REMOVE); counts reconciled against the inventory's journey-class structure. |
| 3 | C9 intake prepared? | **PASS** | `DEMO-AL2-C9-INTAKE.md` is a complete ready-for-intake package (7 resurrection paths, 6 dormant-affordance items, 4 stale-activation routes, retained-by-design separation, per-item recommendations and preconditions) incorporating Q3's expansion. All carried risks route into it consistently. |
| 4 | Narrative register produced? | **PASS** | `DEMO-AL2-NARRATIVE-REGISTER.md` is FINAL for E2-W2 with rulings Q1–Q7 reflected, residual DEFER/REMOVE register, and open authority flags carried honestly. (Line-citation hygiene correction recommended — U-3 — but the register's classifications are sound.) |
| 5 | No unsupported claims remain? | **PASS with one recorded carry** | The sweep found exactly one unsupported claim (U-1: DS-01's defining-message evidence chain). It is **explicitly recorded as carried with destination** (C9 intake / DEMO-AL:4 re-mapping) and flagged as not presentable as PROVE until corrected — the sweep's own acceptance standard ("none unsupported, **or** explicitly recorded as carried with destination"). Strict-reading note: if §8 requires zero unsupported claims *with no carry*, this condition is FAIL until the DS-01 correction lands; the carry is recorded rather than papered over, per DA-P1. |

### Net completion posture

E2-W4 mandate outcome **met**: no beat is stronger than its evidence chain. The two HIGH risks are closed with verified corrections; the register's classifications survive challenge everywhere except DS-01, which has been demoted-in-effect by this verification (PROVE unsupported → carried for re-mapping/re-classification); the operator tagline beats were deliberately **not** upgraded to PROVE on recorded evidence, with live re-verification routed to DEMO-AL:3. One evidence-chain failure (DS-01), one unquantifiable legacy figure (U-2), one citation-drift note (U-3), and one not-independently-re-runnable pass count (U-4) are recorded — all with destinations or dispositions, none concealed.

---

## 7. Provenance Trail

- **Determination:** E2-W4 (Narrative Integrity Verification) under composite authority AD-DEMO-AL2-COMPOSITE-01 (FM-M7), executed 2026-11-24. This file records verification results only; it executes no corrections, closes no tranche, and modifies nothing outside itself.
- **Verification method:** direct file reads with line citations; read-only git (`git --no-pager show/log/branch`, `git --no-optional-locks status`); repo-wide greps for claim-occurrence searches; byte-comparison of the archived auth.ts against `git show HEAD:presence/src/lib/api/auth.ts`. No test suites run, no servers started, no code/docs/archive/state modified. Sole write: this file.
- **Inputs consumed:** the five input artefacts named in the header, plus the underlying evidence estate (`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/*`, `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/*`, `tests/results/ALPHA-DEMO/ALPHA-03/*`), the governed origin (`sutarti/web/api.py`, `sutarti/web/security.py`, `sutarti/web/authorisation.py`, `sutarti/cli/main.py`), the Presence front-end, `examples/demo/`, `docs/guides/`, `docs/design/`, `scripts/`, `install.sh`, `README.md`, and `archive/DEMO-ALIGNMENT/presence/`.
- **DA-P1:** the DS-01 evidence-chain failure, the R4-3 count non-reproducibility, the citation drift, and the non-re-run of the regression suite are recorded verbatim above rather than smoothed over.
