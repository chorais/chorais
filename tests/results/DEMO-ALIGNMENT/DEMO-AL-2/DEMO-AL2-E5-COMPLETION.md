# DEMO-AL2 E-5 Completion Record — Deferred Beat Routing

**Work Item:** E-5 (Deferred Beat Routing)
**Tranche:** DEMO-AL:2 Narrative Alignment
**Programme:** DEMO-ALIGNMENT
**Authority Basis:** AD-DEMO-AL2-FINAL-CYCLE-01 §6 (FM-M7 delegated completion)
**Date:** 2026-11-24

---

## 1. Purpose

Record the routing of all six DEFER-classified beats (OP-25, OP-26, DV-03,
DV-05, IN-03, SP-02) to their recorded destinations, with destination-acceptance
verification (each destination record read and confirmed to receive the item)
and dormancy-state verification (each dormancy claim checked by direct file
read or grep on 2026-11-24). No source, config, docs, scripts, or other-tranche
records were modified; the sole write is this file.

**Method note.** The destinations bound in the register are *estates* handed to
DEMO-AL:4 (telemetry estate, resurrection-path estate, mesh estate), not
per-beat rulings. Destination-acceptance is therefore verified at estate
granularity: a beat is ACCEPTED when the destination artefact verifiably
receives the estate the beat belongs to, and the register row binds the beat to
that estate. Where a destination record names the estate but not the beat id,
that is recorded explicitly rather than inflated into a per-beat claim.

---

## 2. Routing Register (per beat)

### 2.1 OP-25 — Presence REST panels (nodes, node detail, health, observability)

- **Scope (one line):** Presence REST endpoints exist and are truthful on the
  governed origin, but no Presence surface imports their clients — orphan
  capability.
- **Source record:** `DEMO-AL2-NARRATIVE-REGISTER.md` §2.1 row OP-25 (Final:
  DEFER); §5 "DEFER (6 — all destination + precondition bound)" row 1.
- **Destination:** DEMO-AL:4 telemetry intake.
  **Owning artefacts:** AD-P7-WP7-REVIEW-01 Ruling R-3 (Telemetry & Monitoring
  D2 — "Classification: DEFER TO DEMO-AL:4") at
  `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-WP7-REVIEW-01.md` §R-3;
  R-10 (D2–D6 formally deferred to DEMO-AL:4 intake); DEMO-AL:2 DECOR routed
  item SI-3 (D2–D6 deferred recovery estates + binding preconditions →
  DEMO-AL:4, "route, do not absorb"); intake-side carrier:
  `DEMO-AL2-C9-INTAKE.md` §3 D1 (presence.ts REST client, review decision).
- **Authority basis:** AD-P7-WP7-REVIEW-01 R-3/R-10 (recorded authority
  determination, DEMO-AL:1 ratification chain entry 9).
- **Binding preconditions (verbatim):** "Intake rules on orphan presence REST
  estate (with DV-05): wire a consuming surface or retire; no interim façade"
  (register §5). Intake-side conditions carried: R-3 binding conditions
  ("governed origin remains authoritative; no fabricated telemetry introduced;
  recovery shall focus on surfacing existing truthful runtime signals").
- **Destination-acceptance verification:** VERIFIED. R-3 read directly — the
  ruling names the telemetry estate and defers it to DEMO-AL:4 with binding
  conditions; R-10 confirms the deferral; DECOR SI-3 routes the estate with the
  constraint note "audit may encounter narrative claims depending on these;
  route, do not absorb". The estate (presence REST surfaces) is received;
  `DEMO-AL2-C9-INTAKE.md` D1 additionally names the specific client file and
  its live endpoints. The beat id "OP-25" appears only in the register —
  estate-level acceptance, as per the method note.
- **Dormancy state (verified):** DORMANT (client side). Repo-wide grep of
  `presence/src/**` for `lib/api/presence` returned **zero importers** — no
  svelte page or module imports the presence REST clients. Endpoint side is
  live and truthful: `/api/presence/nodes` (`sutarti/web/api.py:944–947`) and
  `/api/presence/nodes/{node_id}` (`:967–970`), both
  `require_permission(Permission.READ)`-gated. Dormant-but-aligned code, per
  C9-INTAKE D1.

### 2.2 OP-26 — Presence/observability/registry/cluster WebSockets

- **Scope (one line):** WS channels are auth-gated and truthful on the origin
  (`close 1008` on unauthenticated handshake) but their frontend clients are
  unimported — same orphan status as OP-25.
- **Source record:** `DEMO-AL2-NARRATIVE-REGISTER.md` §2.1 row OP-26; §5 row 2.
- **Destination:** DEMO-AL:4 telemetry intake.
  **Owning artefacts:** same chain as OP-25 — AD-P7-WP7-REVIEW-01 R-3/R-10,
  DECOR SI-3; intake-side carrier `DEMO-AL2-C9-INTAKE.md` §3 D2 (WS clients,
  review per client, drift check precondition).
- **Authority basis:** AD-P7-WP7-REVIEW-01 R-3/R-10.
- **Binding preconditions (verbatim):** "Intake rules on orphan live WS estate
  (with DV-05); truthfully dormant until ruled" (register §5).
- **Destination-acceptance verification:** VERIFIED — same estate-level chain
  as OP-25; C9-INTAKE D2 receives the WS-client estate explicitly, including
  the per-client drift check precondition against `sutarti/web/api.py` WS
  routes.
- **Dormancy state (verified):** DORMANT (client side) — truthfully. Grep of
  `presence/src/**` for `lib/live/` imports returned exactly **one** match:
  `presence/src/routes/mesh/live/+page.svelte` importing `$lib/live/mesh_ws`.
  The four clients relevant to OP-26 (`cluster_ws.ts`, `observability_ws.ts`,
  `presence_ws.ts`, `registry_ws.ts`) have **zero importers**. Server side is
  live: `/ws/presence` at `sutarti/web/api.py:888–892` (unauthenticated
  handshakes rejected 1008). C9-INTAKE D2's surprise correction is noted: the
  directory holds five clients, one of which (mesh_ws) is LIVE and expressly
  not an intake item.

### 2.3 DV-03 — Run `chorais-web` CLI / `make docker-up`: retired-surface resurrection path

- **Scope (one line):** The retired `chorais.web.app` surface remains
  bootable via four resurrection paths; ruling is estate-wide over all four.
- **Source record:** `DEMO-AL2-NARRATIVE-REGISTER.md` §2.4 row DV-03; §5 row 3.
- **Destination:** DEMO-AL:4 intake — expanded C9 scope per Q3/Q6a.
  **Owning artefacts:** `DEMO-AL2-C9-INTAKE.md` §2 items R1–R5
  (Dockerfile entrypoint R1; compose service R2; console script R3;
  install verification R4; app.py stress/chaos mounts R5) — the intake package
  is the destination record for the expanded C9 estate; authority: ruling Q3
  (C9 destination DEMO-AL:4, scope EXPANDED to resurrection paths / dormant
  affordances / stale activation routes / retired-estate reactivation vectors)
  and Q6a, both under AD-DEMO-AL2-COMPOSITE-01.
- **Authority basis:** Q3/Q6a (AD-DEMO-AL2-COMPOSITE-01), resting on the
  estate-wide posture of RISK-R5-5 and the Q3 scope expansion.
- **Binding preconditions (verbatim):** "Estate-wide ruling over all four
  resurrection paths (Dockerfile entrypoint, compose service, console script,
  app.py stress/chaos mounts); paths dormant-but-reachable, no executor
  action" (register §5). Intake-side per-item preconditions recorded in
  C9-INTAKE R1–R5 (e.g. R5: "The stress/chaos ratification decision itself
  (D-F/R-10, DP-PH4-1); inventory of what imports `chorais.stress` /
  `chorais.chaos` outside this app").
- **Destination-acceptance verification:** VERIFIED. All four paths of the
  register's set are received in `DEMO-AL2-C9-INTAKE.md` §2, each with
  verified current state, resurrection mechanism, risk, recommended intake
  disposition, and DEMO-AL:4 review preconditions:
  - Dockerfile entrypoint → R1 (`docker/web/Dockerfile:61–66, 81–85` verified);
  - compose service → R2 (path corrected to `docker/docker-compose.yml:82–110`);
  - console script → R3 (`pyproject.toml:27`, resolves through
    `standalone_cli.py` → `run_unified_web`);
  - app.py stress/chaos mounts → R5 (`chorais/web/app.py:81–85` verified).
- **Dormancy state (verified):** DORMANT-BUT-REACHABLE — confirmed by direct
  reads this session: `pyproject.toml:27` registers
  `chorais-web = "chorais.web.standalone_cli:main"`; the stress/chaos routers
  are mounted at `chorais/web/app.py:81–85` (`include_router(stress_router,
  tags=["mesh-stress"])`, `include_router(chaos_router, tags=["mesh-chaos"])`
  under the comment "only the DEMO-AL:4-deferred capability surfaces"). No
  executor action taken; no path deactivated.

### 2.4 DV-05 — Import presence REST / live WS client libraries

- **Scope (one line):** Dormant frontend client libraries target truthful,
  live endpoints (OP-25/OP-26 estate) — truthful code awaiting an owner.
- **Source record:** `DEMO-AL2-NARRATIVE-REGISTER.md` §2.4 row DV-05; §5 row 4.
- **Destination:** DEMO-AL:4 telemetry intake.
  **Owning artefacts:** AD-P7-WP7-REVIEW-01 R-3/R-10 + DECOR SI-3 (estate
  chain, as OP-25/OP-26); intake-side carrier `DEMO-AL2-C9-INTAKE.md` §3 D1
  (presence REST client) and D2 (WS clients).
- **Authority basis:** AD-P7-WP7-REVIEW-01 R-3/R-10; P7-WP-7 posture
  ("Unmounted code is not presumed valueless", R-3 context).
- **Binding preconditions (verbatim):** "Intake rules on endpoint+client estate
  paired with OP-25/OP-26; no deletion — truthful code awaiting an owner"
  (register §5). Intake-side: D1 precondition "Confirm which client module the
  live routes actually use for presence data, so the decision names the
  survivor"; D2 precondition "Verify each unused client's endpoint paths
  against `sutarti/web/api.py` WS routes (drift check) before deciding retain
  vs archive".
- **Destination-acceptance verification:** VERIFIED. C9-INTAKE D1 and D2
  receive exactly this estate — both files are named with verified line
  ranges, import-status claims, risk, and review disposition; D2 expressly
  corrects the estate's composition (five WS client files, one live).
- **Dormancy state (verified):** DORMANT (paired with OP-25/OP-26 evidence):
  zero importers of `lib/api/presence.ts` and of the four non-mesh WS clients
  across `presence/src/**` (single grep hit repo-wide is the live mesh_ws
  import). No deletion performed this session — the code stands as-is.

### 2.5 IN-03 — Install via `install.sh`: console script verified

- **Scope (one line):** `install.sh` verifies the `chorais-web` console script
  in its post-install command check — a resurrection-path affordance.
- **Source record:** `DEMO-AL2-NARRATIVE-REGISTER.md` §2.7 row IN-03; §5 row 5.
- **Destination:** DEMO-AL:4 intake — expanded C9 scope per Q6a/Q3.
  **Owning artefacts:** `DEMO-AL2-C9-INTAKE.md` §2 R4 (install.sh verification
  targets the chorais-web script) sequenced with R3 (console script).
- **Authority basis:** Q6a/Q3 (AD-DEMO-AL2-COMPOSITE-01) — resurrection
  affordances deferred to DEMO-AL:4 under expanded C9 scope.
- **Binding preconditions (verbatim):** "Ruling on the console-script
  resurrection route; verification stays dormant-but-reachable" (register §5).
  Intake-side: R4 "Must be sequenced with (not before) the R3 decision; verify
  no downstream install docs quote the verified-command list."
- **Destination-acceptance verification:** VERIFIED. C9-INTAKE R4 receives the
  install-verification affordance explicitly: `install.sh:216` — the
  `verify_installation()` commands array is
  `("chord" "chorais" "sutarti" "cognition" "chord-sanity" "chord-test-all"
  "chorais-web" "cognition-ui")`, missing commands downgrade to warning
  (line 223); recommended disposition RETIRE the entry in lockstep with R3.
  Re-verified this session by direct read: the array line is present exactly
  as quoted.
- **Dormancy state (verified):** DORMANT-BUT-REACHABLE — `install.sh:216`
  lists `chorais-web` among verified commands and `pyproject.toml:27` still
  registers it, so a successful install certifies the retired entrypoint. No
  executor action taken.

### 2.6 SP-02 — Run `scripts/mesh_health_validator.py`

- **Scope (one line):** The mesh health validator targets
  `/api/mesh/topology` + `/api/mesh/nodes` — absent on the governed origin;
  mesh endpoints are DEMO-AL:4 deferred scope.
- **Source record:** `DEMO-AL2-NARRATIVE-REGISTER.md` §2.8 row SP-02; §5 row 6.
- **Destination:** DEMO-AL:4 (mesh surface intake, per US-10 / P6 D-4).
  **Owning artefacts:** P6 D-4 ruling (DEMO-AL:4 SURFACE BOUNDARY, verbatim
  at `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/session-log.md` §21,
  L1836–1842); AD-P7-WP7-REVIEW-01 R-4 (Mesh Topology D3 — DEFER TO
  DEMO-AL:4) and R-10; DECOR SI-3/SI-8 (mesh recovery estate → DEMO-AL:4);
  intake-side carrier `DEMO-AL2-C9-INTAKE.md` §4 S4 (mesh_health_validator).
- **Authority basis:** P6 D-4 (authority determination, DEMO-AL:1 ratification
  chain entry 5) + AD-P7-WP7-REVIEW-01 R-4/R-10.
- **Binding preconditions (verbatim):** "Mesh endpoint estate defined;
  validator then retargeted or retired per intake" (register §5). Intake-side:
  S4 "Check CI/scheduler references to the script; identify the sutarti-origin
  equivalents that a rewrite would target."
- **Destination-acceptance verification:** VERIFIED. C9-INTAKE S4 receives the
  validator explicitly: `scripts/mesh_health_validator.py:317` fetches
  `/api/mesh/topology`; `:329` fetches `/api/mesh/nodes`; neither endpoint
  exists on the governed origin; disposition RETIRE or REWRITE at DEMO-AL:4.
  The mesh estate deferral is independently received by R-4/R-10 and DECOR
  SI-3/SI-8. Re-verified this session: grep of `sutarti/web/api.py` for
  `api/mesh/topology|api/mesh/nodes` returns **no matches** (endpoints
  absent), and the validator's fetches are at the cited lines.
- **Dormancy state (verified):** VALIDATOR DORMANT-BY-ABSENCE — the script
  exists (`scripts/mesh_health_validator.py`, targets verified at :317/:329)
  but the estate it targets does not: no `/api/mesh/*` endpoints on the origin.
  Running it against the governed origin yields systematic FAIL/unknown
  results. No removal performed — a recorded destination exists.

---

## 3. Routing Inventory Summary

| Beat | Destination | Authority basis | Acceptance verdict |
|---|---|---|---|
| OP-25 (presence REST panels) | DEMO-AL:4 telemetry intake | AD-P7-WP7-REVIEW-01 R-3/R-10; DECOR SI-3; C9-INTAKE D1 | **ACCEPTED** (estate-level; destination record read and confirmed) |
| OP-26 (live WS channels) | DEMO-AL:4 telemetry intake | AD-P7-WP7-REVIEW-01 R-3/R-10; DECOR SI-3; C9-INTAKE D2 | **ACCEPTED** (estate-level; destination record read and confirmed) |
| DV-03 (resurrection path) | DEMO-AL:4 intake — expanded C9 scope per Q3/Q6a | Q3/Q6a (AD-DEMO-AL2-COMPOSITE-01); C9-INTAKE R1–R5 | **ACCEPTED** — all four paths received by named intake items |
| DV-05 (dormant client libraries) | DEMO-AL:4 telemetry intake | AD-P7-WP7-REVIEW-01 R-3/R-10; DECOR SI-3; C9-INTAKE D1/D2 | **ACCEPTED** — paired endpoint+client estate received |
| IN-03 (install.sh console-script verification) | DEMO-AL:4 intake — expanded C9 scope per Q6a/Q3 | Q6a/Q3 (AD-DEMO-AL2-COMPOSITE-01); C9-INTAKE R3/R4 | **ACCEPTED** — affordance received by named intake item |
| SP-02 (mesh health validator) | DEMO-AL:4 (mesh surface intake, per US-10 / P6 D-4) | P6 D-4; AD-P7-WP7-REVIEW-01 R-4/R-10; DECOR SI-3/SI-8; C9-INTAKE S4 | **ACCEPTED** — validator and mesh estate both received |

**Orphan statement:** No orphan DEFER beats remain. All six DEFER beats in the
register (§5 "DEFER (6 — all destination + precondition bound)") carry a
recorded destination, a named owning programme artefact that verifiably
receives the beat's estate, a recorded binding ruling, and verbatim binding
preconditions. Every destination was read this session and confirmed to
receive what is claimed; every dormancy claim was re-verified by direct read
or grep. Zero variances block acceptance.

---

## 4. Acceptance Assessment

| Condition | Verdict | Evidence |
|---|---|---|
| E5-AC-1: All DEFER beats have destinations | **PASS** | 6/6 register §5 DEFER rows carry destinations; each re-confirmed §2 above |
| E5-AC-2: Authority ownership recorded | **PASS** | Each routing record names the binding ruling with its source file and section (R-3/R-4/R-10, P6 D-4, Q3/Q6a) — all read directly this session |
| E5-AC-3: No orphan DEFER beats remain | **PASS** | §3 orphan statement; every destination record verifiably receives its estate |
| E5-AC-4: Routing inventory reconciles cleanly | **PASS** | §3 table 6/6 ACCEPTED; reconciles with register §5 DEFER table row-for-row; citation-drift variances recorded honestly in §5 (do not affect disposition) |
| E5-AC-5: Future-tranche ownership unambiguous | **PASS** | All six routes name DEMO-AL:4 with a specific intake carrier: C9-INTAKE items (R1–R5, D1, D2, S4) for DV-03/DV-05/IN-03/SP-02, and the R-3/R-10 deferral chain with C9-INTAKE D1/D2 for OP-25/OP-26. No beat routes to more than one owner; no destination is implicit |

---

## 5. Variances and Open Items (recorded honestly)

1. **Estate-level vs beat-level acceptance (by design, not a failure).** No
   destination record names the beat ids "OP-25"/"OP-26"/"DV-05" etc.; the
   destinations receive *estates* (telemetry, resurrection paths, mesh), and
   the register binds each beat to its estate. Acceptance is recorded at that
   granularity; per-beat binding lives in the register rows. A future
   DEMO-AL:4 intake execution that wants per-beat traceability should carry
   the register row references forward.
2. **Citation drift between register and verified estate (hygiene, U-3-class).**
   The register's DEFER rows cite figures superseded by C9-INTAKE's verified
   reads: compose `docker-compose.yml:83–88` (repo root) → verified
   `docker/docker-compose.yml:82–110`; `app.py:82–87` → verified `:81–85`;
   `presence.ts:40–95` → verified `:35–95`; `lib/live/*_ws.ts 4 files` →
   verified 5 files (4 dormant, 1 live `mesh_ws.ts`). All corrections were
   already recorded in C9-INTAKE; no disposition changes. Register §5 row text
   was not edited (out of E-5 write scope).
3. **OP-25 endpoint-range citation.** Register cites `:910–1011` for the
   presence REST estate; C9-INTAKE D1 verifies `sutarti/web/api.py:906–938`
   for the presence endpoints (with `/api/presence/nodes` re-verified at
   `:944+` this session after intervening code). Endpoints are confirmed real
   and live; the range figures differ across records — citation hygiene only.
4. **No executor action taken, per preconditions.** All six preconditions
   require DEMO-AL:4 intake rules before any wire/retire/delete act. E-5
   performed zero code, doc, or script changes; dormancy states are unchanged
   from the register's claims and re-verified as stated.

---

## 6. Deliverables Index

| Artefact | Role |
|---|---|
| `DEMO-AL2-E5-COMPLETION.md` | This routing record (sole E-5 write) |
| `DEMO-AL2-NARRATIVE-REGISTER.md` §5 | Source record (DEFER destination + precondition bindings) — read, not modified |
| `DEMO-AL2-C9-INTAKE.md` | Destination-side intake package (R1–R5, D1, D2, S4) — read, not modified |
| `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-WP7-REVIEW-01.md` | R-3/R-4/R-10 authority rulings — read, not modified |
| `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/session-log.md` §21 | P6 D-4 verbatim ruling — read, not modified |

---

## 7. Reconciliation Addendum (2026-11-24, Final Cycle close-out)

Recorded during Final Cycle reconciliation, per the E-3 completion
variance and the single-writer reconciliation act.

### 7.1 DEFER count correction

This record routes **six** DEFER beats, matching the DEFER population
as it stood at E-5 execution time. E-3 subsequently re-classified
DS-01 from PROVE to DEFER, making DS-01 the **seventh** DEFER beat in
the narrative register. This record's §3 summary therefore reflects a
stale count; the authoritative register is
`DEMO-AL2-NARRATIVE-REGISTER.md` (7 DEFER).

### 7.2 DS-01 routing disposition

| Field | Value |
|---|---|
| Beat | DS-01 (duplicate-narrative beat) |
| Classification | DEFER (per E-3 re-classification) |
| Destination | DEMO-AL:4 — duplicate-narrative re-mapping |
| Authority basis | AD-DEMO-AL2-COMPOSITE-01 §3 Q3 (C9 → DEMO-AL:4, scope including resurrection paths) |
| Acceptance level | DEMO-AL:4 level |

**Variance (recorded, not resolved here):** the specific intake
admission of DS-01 into the C9-INTAKE package is a **DEMO-AL:4
obligation**, not a DEMO-AL:2 one — the "C9 duplicate-narrative
D-items" the original DS-01 destination referenced do not exist as
such in `DEMO-AL2-C9-INTAKE.md`; the destination is concretised at the
AL:4 tranche level. E-5-AC-3 ("no orphan DEFER beats remain") is
assessed at estate/tranche granularity: DS-01 has a valid destination
(DEMO-AL:4) even though its intake-line item awaits AL:4 admission.

No other routing record is affected by this addendum.
