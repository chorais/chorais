# DEMO-AL:3 Runtime Alignment — Session Log

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:3 Runtime Alignment
**Authority Basis:** AD-DEMO-AL3-OPEN-01 (verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-DEMO-AL3-OPEN-01.md`, including
Addenda A1–A3)
**Method:** FM-M7 Fugue-Fast (exception-only escalation)
**Status:** OPEN

---

## §1 — Tranche Opening and AL3-WP-1 Execution (2026-11-24)

DEMO-AL:3 Runtime Alignment was opened by authority determination
AD-DEMO-AL3-OPEN-01 (with Addenda A1 runtime-path checklist, A2 risk
register structure, A3 CLI correlation requirement), following closure of
DEMO-AL:1, DEMO-AL:2, DPI-WP-1 and DEMO-AL:4 (AD-AL4-CLOSE-01).

Tranche mandate: establish truthful execution — correspondence between
demonstration, narrative, capability and runtime reality. Controlling
principle: `Demonstrated = Executed`. Non-scope: no new capability, no
archived-estate recovery, no simulation, no reopening of closed
dispositions. DX-FC-CHAOS-01 and DX-FC-STRESS-01 excluded per §9.

### AL3-WP-1 Runtime Path Inventory — executed

Method: read-only static analysis across `sutarti/`, `presence/`, `chord/`,
`chorais/`, the AL:2 narrative estate and the ratified carried baselines
(WS-1, WS-3, P6, P7, DPI-WP-1, AL4-WP-1/4/5). No server, CLI command or
workflow was executed; every behavioural claim is grounded in a cited
file/line locator or explicitly marked UNKNOWN. **AL3-WP1-AC-5 (no
implementation changes) holds throughout.**

Deliverables produced at
`tests/results/DEMO-ALIGNMENT/DEMO-AL-3/AL3-WP-1/`:

- `AL3-WP1-CAPABILITY-INVENTORY.md` — 68 capabilities in groups G1–G17,
  each with the RA-C1..C10 checklist (RA-C3 runtime paths carried in the
  runtime map per the rendering constraint noted in the inventory).
- `AL3-WP1-RUNTIME-MAP.md` — canonical governed-origin execution path,
  per-group RA-C3 hop-named paths, and the Addendum A3 CLI correlation
  matrix (chord CLI, sutarti CLI, chorais helper commands, plus
  documented-but-unwired commands) with CLI-1..CLI-6 answers.
- `AL3-WP1-RISK-REGISTER.md` — 27 risks across all nine RTA categories.
- `AL3-WP1-AUTHORITY-QUESTIONS.md` — Q1–Q7 with recommendations.

### Headline findings

- Heatmap: **ALIGNED 41 / PARTIAL 17 / MISALIGNED 8 / UNKNOWN 2** of 68.
- Risks: **0 CRITICAL / 5 HIGH** (R-01 sutarti CLI auth gap; R-02 HITL-2
  WS channels outside WS-3 classification; R-03 cluster proxy drops
  session/CSRF; R-04 legacy `chorais/web/app.py` + docker-compose
  resurrection path; R-05 sutarti docs omit authentication), 14 MEDIUM,
  6 LOW, 2 INFORMATIONAL.
- The governed origin, fabric, performance, telemetry and provenance
  paths remain clean under the runtime-alignment lens; no fabricated
  success exists on a PROVE-classified governed surface.
- Principal misalignments: chord run/test execute via `DefaultRuntimeLoop`
  (not `SutartiRuntime`) and produce no evidence artefact; sutarti
  governed CLI commands cannot pass origin authentication; four WS
  channels are unclassified, ungated and producer-less; cluster proxy
  bypasses session enforcement; presence serves hardcoded presentation
  values; orphan SPA pages fetch absent WS endpoints; the legacy serving
  path remains runnable outside the governed origin.
- UNKNOWN items preserved as Unknown (not inferred): `/auth/me`
  classification (G5-2) and `sutarti stop` peer resolution (G11-5).

### Register-vs-estate drift recorded (not re-litigated)

- `lib/stability/adapter.ts` removal executed post-AL:2-register (DV-06);
  archive verified.
- Story twin / `story_mode.py` archived beyond the register's "no deletion
  in AL:2" statement; C11 ARCHIVE FINAL (Q2) remains authoritative.
- AL:2-era line citations against `api.py` have drifted (AL:4 routes
  added); this WP cites current-estate locators throughout.

### Authority questions posed (awaiting ruling)

Q1 WS + identity-plane classification · Q2 chord-path evidence parity
(correction vs capability) · Q3 sutarti CLI auth posture · Q4 narrative
correction batch · Q5 presence presentation defaults · Q6 legacy-path
ownership confirmation · Q7 SPA presentation for UI-less AL4 surfaces.

No dispositions were executed. No completion record was created — the
commission lists the four deliverables only; AL3-WP1 completion bundle
review is the next authority event.

---

## §2 — AL3-WP-1 Acceptance, Closure and AL3-P Controls Recorded (2026-11-24)

Authority determination **AD-AL3-WP1-REVIEW-01** issued (verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL3-WP1-REVIEW-01.md`).

### Acceptance and closure

All five acceptance criteria ratified PASS (AC-1..AC-5). The four WP-1
deliverables become the authoritative runtime-alignment baseline.

```text
AL3-WP-1 STATUS = COMPLETE
```

### Rulings recorded

- **Q1** — CLASSIFY-OR-ARCHIVE for the four HITL-2 WS channels
  (`/ws/presence`, `/ws/observability`, `/ws/registry`, `/ws/cluster`):
  archive to `archive/DEMO-ALIGNMENT/` if no producer/strategic consumer,
  or classify + gate + RBAC if future value exists; producer creation
  remains future capability. `/auth/me` SHALL be classified (identity
  plane is first-class authority surface).
- **Q2** — chord finding accepted as Evidence Gap, not Capability Gap;
  narrative correction APPROVED; evidence-parity enhancement recorded as
  FUTURE CAPABILITY CANDIDATE. No capability reduction authorised.
- **Q3** — governed token mechanism adopted as target architecture;
  ruled Capability Required (not a narrative problem). Interim:
  documentation correction authorised; implementation requires successor
  commission authority.
- **Q4** — narrative correction batch APPROVED, objective modified to
  "reduce narrative inflation, not capability ambition": no future
  capability shall be declared impossible merely because currently
  incomplete.
- **Q5** — truthful-unknown remediation APPROVED; `Unknown > Incorrect`
  but `Unknown ≠ Permanent` — producers replace unknown rendering when
  they emerge.
- **Q6** — legacy-path ownership confirmed outside AL:3; ARCHIVE
  preferred over destruction; retirement work must preserve provenance,
  authority, recovery and design history.
- **Q7** — API-SURFACE PROVE classification adopted for UI-less AL4
  surfaces; rich presentation classified as Capability Expansion, not
  Correction.

### Binding controls (AL3-P1..P10)

The determination introduces standing tranche controls binding all
successor AL:3 work: preservation-first (P1, P3, P5, P9); disposition
order Align → Correct/Complete → Defer → Archive (P2); retirement ≠
deletion with `archive/DEMO-ALIGNMENT/` as mandatory destination (P4,
P7); DELETE = PROHIBITED absent separate determination (P6); capability
preservation test with burden of proof on retirement (P8); historical
estate protection for archived chord/chorais/sutarti estates, DX future
concerns, authority/programme records, recovered AL4 estates and retired
runtime paths (P10).

### Successor disposition framework

All WP-1 findings route into: Category A Correction (`/auth/me`
classification, truthful-unknown remediation, documentation defects);
Category B Capability Completion (CLI authentication, chord evidence
parity, presentation consumers); Category C Archive (preservation
disposition, provenance retained); Category D Future Concern.

### Successor direction

AL3-WP-2 shall execute the rulings, priority order: Identity & Authority
Alignment → Runtime Truthfulness Corrections → Narrative Corrections →
Capability Completion Candidates. The executor awaits the AL3-WP-2
commission before implementation activity; Category A corrections are
effect-ruled but not yet commissioned with deliverables and acceptance
criteria.

---

## §3 — Standing Controls AL3-P11..P14 Recorded (2026-11-24)

Authority addendum **AD-AL3-WP1-REVIEW-01-A1** issued (verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL3-WP1-REVIEW-01-A1.md`),
extending the AL:3 standing controls:

- **AL3-P11** — Supersession does not authorise deletion; default
  disposition for superseded estates is Superseded → Archived →
  Referenced; burden of proof on removal.
- **AL3-P12** — Capability non-regression gate: no AL:3 successor WP may
  close without demonstrating `Post-tranche Capability >= Pre-tranche
  Capability` per affected domain, recording Capability Before / After /
  Net Change (IMPROVED / UNCHANGED / REDUCED). A REDUCED finding requires
  explicit Authority approval — delegated authority insufficient.
- **AL3-P13** — Archive restoration guarantee: every archived estate
  must preserve location, ownership history, authority chain, disposition
  rationale and restoration instructions; archive without recoverability
  is non-compliant.
- **AL3-P14** — Demonstration integrity principle: Align Runtime Upward
  is always considered before Lower Demonstration Expectations;
  Completion over Retrenchment, compatible with DA-P1.

Executor operational note: AL3-P12 makes the capability before/after
ledger a mandatory WP-2 deliverable element for every disposition action
(including each Q1 WS-channel archive, each narrative correction and any
Category C routing); AL3-P11 reinforces that the dormant client modules
(G15-3) and HITL-2 WS channels remain archive candidates, never deletion
candidates, under AL:3 delegated authority.

---

## §4 — AL3-WP-2 Commission Receipt (2026-11-24)

Commissioning act **AL3-WP-2-COMMISSION-01** received (verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AL3-WP2-COMMISSION-01.md`).
Work package AL3-WP-2 Runtime Alignment Corrections is OPEN.

Four tracks commissioned in parallel: A Identity & Authority Alignment
(R-01, R-02, R-03, R-17); B Runtime Truthfulness Corrections (R-08,
R-11, R-12, R-13); C Narrative Alignment Corrections (R-05, R-09, R-10,
R-16, R-21); D Archive & Preservation Actions (Q1 archive candidates,
R-20 housekeeping). Seven deliverables specified at
`tests/results/DEMO-ALIGNMENT/DEMO-AL-3/AL3-WP-2/`; AC-1..AC-11 and
CC-1..CC-8 binding; completion delegated under FM-M9 — correction, FM-M7
— gated on the capability ledger: any REDUCED finding suspends delegated
closure and returns to Authority review.

Non-scope confirmed: CLI governed-token implementation, chord evidence
parity implementation, new SPA consumers, chaos/stress recovery, runtime
capability expansion — routed as successor capability candidates
(CC-5).

---
## §5 — AL3-WP-2 Execution & Completion (2026-11-24)

All four tracks executed. Seven deliverables recorded at
`tests/results/DEMO-ALIGNMENT/DEMO-AL-3/AL3-WP-2/`.

### Track A — Identity & Authority Alignment

- **A-1 (R-17):** `/auth/me` classified `(GET) → READ` in
  `ROUTE_PERMISSIONS` (`sutarti/web/authorisation.py:136-143`) with an
  enforced `require_permission` dependency on the route
  (`sutarti/web/security.py:977-995`). Login/logout deliberately remain
  unclassified authentication mechanics. Discovery correction: the /auth
  router mounts as a nested `_IncludedRouter`; the WS-3 parity test's route
  walker was widened to recurse into it so the identity plane is observable
  by the one-authority checks.
- **A-2 (Q1, R-01/R-02):** HITL-2 WS estate
  (`sutarti/web/websocket_handlers.py`; channels /ws/presence,
  /ws/observability, /ws/registry, /ws/cluster) ARCHIVED verbatim to
  `archive/DEMO-ALIGNMENT/sutarti/web/websocket_handlers.py`; api.py import
  and registration blocks replaced with pointer comments; `/ws/live`
  retained (classified, real producers). Sole-importing test class
  withdrawn with verbatim preservation; WS parametrizations reduced to
  `/ws/live`.
- **A-3 (R-03 + B-4/R-13):** cluster proxy now forwards cookie + CSRF,
  returns 401 when unauthenticated, and preserves deliberate 4xx fidelity
  (`sutarti/web/api.py:883-925`).

### Track B — Runtime Truthfulness Corrections

- **B-1 (R-12):** presence nodes/node/health surfaces render verbatim
  runtime values; truthful `unknown_nodes` bucket replaces invented
  health/timestamps (`sutarti/web/api.py`).
- **B-2 (R-11):** presence GET mutation-on-read removed (`api.py:768`);
  real startup producer retained.
- **B-3 (R-08):** registry convergence now stores/compares peer
  content-hash, records `last_sync_timestamp`, and returns
  `converged: None` when no evidence exists
  (`sutarti/registry/distributed.py:126,253,275`). Residual recorded:
  `sutarti/mesh/clustering.py::MeshPropagation` (unwired) deliberately not
  edited.
- **B-4 (R-13):** deliberate 4xx no longer rewrapped as 500 in the proxy.

### Track C — Narrative Alignment Corrections

- **R-05:** sutarti CLI authentication documented across
  index/start/stop/cluster docs; framed as successor capability candidate
  (Q3 interim doc correction only).
- **R-09:** join semantics corrected (local record, truthful unknown
  health, real response fields); `docs/user/sutarti/05-cluster-commands.md`
  fabricated handshake/response/errors fully rewritten.
- **R-10:** shutdown semantics corrected (real runtime shutdown scope;
  server process termination not implied).
- **R-16:** run/test `--output` help changed to "Reserved — not consumed";
  epilog precedence claim corrected; visualise docs rewritten to post-E-3A
  truth (`--type plan|scena|ir|runtime|auto`); mermaid guide
  ".chord not supported" claim corrected. Ghost commands verified confined
  to immutable historical records + already-truthful concern registers —
  no live-surface edit required. Shared global flags retained (chorais CLI
  consumes them; AL3-P6).
- **R-21:** exec persona/scenario help + docs corrected to
  recorded-and-echoed semantics (CLI `sutarti/cli/main.py:146-157`,
  `docs/cli/sutarti/exec.md`, index).

### Track D — Archive & Preservation

Nine estates archived verbatim to `archive/DEMO-ALIGNMENT/` (WS handler
estate + 8 dormant presence modules incl. atomic spec); full P13 records +
verbatim restoration text in `AL3-WP2-ARCHIVE-REGISTER.md`; archive README
extended with the AL:3 additions table. Assessed-and-retained: `mesh_ws.ts`
(wired), `ws_error_formatter.py` (test-consumed). No deletion anywhere.

### Verification

- authorisation + security suites: 47 passed
- operator-live + fabric AL4-WP4 + performance AL4-WP5 + P6 truthfulness: 80 passed
- HITL-2 websockets: 17 passed
- broader sweep: 378 sutarti-k unit tests; 40 HITL-3/registry tests
- presence SPA build: exit 0; `import sutarti.web.api` ok
- evidence files: `verify-*.txt` in the WP-2 results directory

### Posture

Capability ledger: 11 IMPROVED · 5 UNCHANGED · 0 REDUCED — delegated
completion authority intact. Acceptance AC-1..AC-11 PASS (no variance);
Completion CC-1..CC-8 PASS. `AL3-WP-2 = COMPLETE` recorded under FM-M7.
CC-5 routing: CLI governed-token mechanism, chord evidence parity, SPA
consumers for AL4 surfaces — routed to successor authority consideration.

**NEXT AUTHORITY EVENT:** AL3-WP-2 Completion Review.

---

## §6 — Authority Review: AD-AL3-WP2-REVIEW-01 (recorded verbatim)

**Source:** Programme Authority, issued in-session.
**Recorded at:** `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL3-WP2-REVIEW-01.md`.

### Determination Summary

The Authority reviewed the AL3-WP-2 completion bundle and accepted it in full.

- All 12 formal findings SATISFIED (F-01..F-12).
- All 11 acceptance criteria PASS (AC-1..AC-11).
- Capability preservation confirmed: 11 IMPROVED / 5 UNCHANGED / 0 REDUCED; AL3-P12 gate satisfied without escalation.
- Archive governance review passed: AL3-P6 / AL3-P7 / AL3-P13 all honoured; "Archive ≠ Delete" confirmed.
- Findings A–D CLOSED; Finding E OPEN (residual successor candidates preserved).

### Rulings

```text
AL3-WP-2 STATUS = ACCEPTED
AL3-WP-2 STATUS = CLOSED
```

Results ratified as the authoritative runtime-alignment correction baseline for DEMO-AL:3.

### Successor Direction

Remaining DEMO-AL:3 work is predominantly Capability Completion, not Runtime Alignment Correction. Focus candidates:

1. Governed Token Mechanism (CLI authentication)
2. Chord Evidence Parity
3. AL4 Presentation Consumers

plus residual disposition of the unwired MeshPropagation estate.

### Executor Actions

- Authority record filed.
- No code changes performed (determination is ratification-only).
- No commit performed (awaiting explicit instruction).

**NEXT AUTHORITY EVENT:** Successor Capability Completion Determination.

---

## §7 — Commission: AD-AL3-SCCD-01 / AL3-WP-3-COMMISSION-01 (recorded verbatim)

**Source:** Programme Authority, issued in-session.
**Recorded at:** `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL3-SCCD-01.md`.

### Determination Summary

- Runtime Alignment Discovery / Correction / Preservation all COMPLETE.
- Finding E RECAST from Residual Concern to Capability Completion Intake.
- Four capability candidates ratified: CC-1 Governed Token Mechanism, CC-2 Chord Evidence Parity, CC-3 AL4 Presentation Consumers, CC-4 MeshPropagation Disposition.

### Commission

```text
AL3-WP-3 Capability Completion = OPEN
```

Four streams: A (token mechanism), B (chord evidence parity), C (AL4 presentation consumers), D (MeshPropagation disposition). Permitted outcomes for D: Wire / Archive / Retain — DELETE prohibited. AL3-P12 ledger mandatory per stream; REDUCED suspends delegated completion.

### Executor Actions

- Authority record filed.
- Execution beginning under FM-M7 (delegated completion, exception-only escalation).

**NEXT AUTHORITY EVENT:** AL3-WP-3 Completion Review.

---

## §8 — AL3-WP-3 Execution & Completion (2026-11-24)

**Commission:** AD-AL3-SCCD-01 / AL3-WP-3-COMMISSION-01.
**Mode:** FM-M7 delegated completion; exception-only escalation.

### Stream A — Governed Token Mechanism (IMPLEMENTED)

- `sutarti/web/security.py`: `auth.api_tokens_file` policy (`~/.chorais/api_tokens.json`, `SUTARTI_API_TOKENS_FILE`); `/auth/token` + `/auth/token/revoke` exempt routes; `ApiTokenRecord`/`hash_api_token`/`bearer_token_from_headers`/`ApiTokenStore` (SHA-256 hash-only, 0o600, lazy load); middleware bearer branch synthesises a session-shaped authority object (`auth_via="api_token"`), CSRF skipped only for bearer, no cookie refresh for bearer; truthful 401/403/404 on token routes; `api_token` added to the mechanism catalog (10 mechanisms); store constructed at `sutarti/web/api.py:312`.
- CLI: `sutarti/cli/client.py` token/transport params, structured 401/403 error payloads, `issue_token`/`revoke_token`; `sutarti/cli/main.py` `~/.sutarti/token` helpers (0o600, `SUTARTI_TOKEN` env), `_authed_client` on all 7 governed commands, `sutarti login`/`logout` wired.
- Tests: 17 unit tests pass (`tests/unit/test_sutarti_cli_token_mechanism_al3wp3.py`). Docs: `docs/cli/sutarti/*`, `docs/user/sutarti/05-cluster-commands.md`.
- Deliverable: `AL3-WP3-TOKEN-MECHANISM.md`.

### Stream B — Chord Evidence Parity (IMPLEMENTED)

- `chord/test_runner/evidence.py` (NEW): `persist_run_evidence` writes a DPI-aligned artefact (`chord_run_trace`, canonical runtime digest matching `replay_validator.validate_replay`) to `outputs/traces`; engine/envelope hashes omitted so DPI renders "Unavailable" truthfully.
- `chord/test_runner/cli.py:181-191`: wired default-on for run mode, before the exit-status decision, silent side-channel (stdout determinism contract preserved).
- Tests: 10 unit tests pass (`tests/unit/test_chord_run_evidence_al3wp3.py`, incl. DPI surface integration); 7 fastlane tests pass. Docs: `docs/cli/chord/run|test|config` ghost flags removed.
- Deliverable: `AL3-WP3-CHORD-EVIDENCE-PARITY.md`.

### Stream C — AL4 Presentation Consumers (IMPLEMENTED)

- `presence/src/lib/telemetry/adapter.ts` (NEW) + `presence/src/routes/telemetry/+page.svelte` (NEW): consumer of READ-governed `/api/telemetry/summary`; engine telemetry rendered as truthful UNKNOWN with the origin's reason and authority; 404 → `SurfaceUnknown`.
- `presence/src/routes/performance/+page.svelte` (REWRITTEN): re-wired from the dead `/api/mesh/performance/dashboard` to the runtime-evidence `/api/performance/summary`; unavailable-metric register rendered visibly. `presence/src/lib/performance/adapter.ts`: evidence payload model added; dead zero-caller write methods `recordMetric`/`clearMetrics` removed under the AL3-P8 preservation test (ledger L-C2 = UNCHANGED). `Sidebar.svelte`: Telemetry nav link added.
- Validation: presence `npm run build` PASS (committed `_app` bundle regenerated); editor diagnostics clean.
- Deliverable: `AL3-WP3-PRESENTATION-CONSUMERS.md`.

### Stream D — MeshPropagation Disposition (RETAINED)

- `sutarti/mesh/clustering.py::MeshPropagation` estate retained in place; provenance recorded; AL3-P6/P12/P14 honoured.
- Deliverable: `AL3-WP3-MESHPROPAGATION-DISPOSITION.md`.

### Completion

- Acceptance AC-1..AC-10: all PASS (`AL3-WP3-ACCEPTANCE.md`).
- Capability ledger (AL3-P12): 3 IMPROVED, 2 UNCHANGED, 0 REDUCED (`AL3-WP3-CAPABILITY-LEDGER.md`). Escalation rule not triggered.
- Final validation run: 200 passed (WP-3 suites + x146 parity/x146 security/RBAC x27/DPI/fabric/telemetry/performance/P6 guards) + 7 fastlane.
- `AL3-WP-3 STATUS = COMPLETE` recorded under delegated authority (commission §11). No exception trigger fired.
- No commit performed (awaiting explicit instruction).

**NEXT AUTHORITY EVENT:** AL3-WP-3 Completion Review.

---

## §9 — Authority Review: AD-AL3-WP3-REVIEW-01 (recorded verbatim)

**Source:** Programme Authority, issued in-session.
**Recorded at:** `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL3-WP3-REVIEW-01.md`.

### Determination Summary

- AL3-WP-3 ACCEPTED and CLOSED. Findings F-13..F-20 SATISFIED; AC-1..AC-10 PASS.
- AL3-P12 review: 3 IMPROVED / 2 UNCHANGED / 0 REDUCED; no escalation; Post-WP3 Capability >= Pre-WP3 and Post-WP2 Capability.
- Finding E (AD-AL3-WP2-REVIEW-01) = CLOSED — no successor-capability intake remains unreviewed or silently deferred.
- DEMO-AL:3 reviewed as a whole (WP-1 COMPLETE, WP-2 ACCEPTED/CLOSED, WP-3 COMPLETE); all tranche objectives COMPLETE.

### Tranche Closure

```text
DEMO-AL:3 = COMPLETE
DEMO-AL:3 = CLOSED
```

Closure findings CF-1..CF-6 CONFIRMED (truthfulness, authority alignment, archive governance, capability preservation, demonstration readiness).

### Transition

- Programme transitions from Alignment/Correction/Completion to Validation/Demonstration/Confidence Assessment.
- Estate declared READY FOR DEMO-AL:5 (Demonstration Validation).
- DEMO-AL:5 opening authorised for preparation; previously accepted AL:3 correction decisions shall not be reopened except under explicit Authority determination.

### Executor Actions

- Authority record filed.
- WP-3 estate committed at `010f08d0` (governed CLI token mechanism, chord run evidence parity, AL4 presentation consumers, completion bundle, session log).
- Closure record committed separately upon this determination.
- No tranche closure act performed by the executor — closure effected solely by this determination.

**NEXT AUTHORITY EVENT:** DEMO-AL:5 Opening Determination.

---
## §10 — Closure Package Execution (2026-11-24)

### Direction

AD-AL3-CLOSE-01 Part I §5 directed the executor to run `fugue-tranche-closure`
against DEMO-AL:3 to establish parity with previous tranche closure records
(minimum outputs: closure-record.md, SUCCESSOR_INPUTS.md, reconciliation.md).

### Execution

Closure package assembled under the recorded authority (FM-M7 delegation;
recording acts only — no new authority created, closure not self-authorised):

```text
closure-authority-record.md      dual closure authority (WP3-REVIEW §7-11;
                                 AD-AL3-CLOSE-01 Part I), recorded truthfully
reconciliation-report.md         declared vs recorded vs reviewed work; contract-
                                 tension disclosure per AL:1/AL:2 precedent
ratification-record.md           7-act ratification chain compiled by reference;
                                 determinations govern
DEMO-AL3-CAPABILITY-ASSESSMENT.md  no silent promotion; Production Proven: none
SUCCESSOR_INPUTS.md              SI-1..SI-8 with source/destination/rationale
SUCCESSOR_TRANCHE_CHARTER.md     DEMO-AL:5 DRAFT / NOT APPROVED (act governs)
closure-record.md                Phase-10 record, 16 sections
TRANCHE_CLOSE_SUMMARY.md         FM-M1 informational
TRANCHE_CLOSURE_REPORT.md        Phase-15 verification — 13/13 PASS, incl.
                                 Phase-13 state retirement verification
```

### Contract-Tension Disclosure

DEMO-AL:3 ran under FM-M7 compression: no `fugue-tranche-open` lifecycle run,
no DECOR, no tranche-local state artefacts (recorded at
`state/STATE-PRESERVATION-NOTE.md`). Closure authority predates the closure
package; substance ratification did not depend on it — every work package was
individually accepted by a verbatim authority determination. Compiled by
reference; the underlying determinations govern.

### State

- `state/tranche-map.md` snapshot + preservation note placed in the history
  domain before AL:5 updates (closure-era state preserved as evidence).
- Phase 13 verified: `.fugue/state/DEMO-ALIGNMENT/` holds no AL:3 tranche-local
  artefact to retire (none was ever generated) — verified, not assumed.
- Standing pauses B1–B9 carried unlifted; CAND-0146 unchanged.

**DEMO-AL:3 closure package: COMPLETE.**

---

## §11 — Combined Act Receipt: AD-AL3-CLOSE-01 + AD-DEMO-AL5-OPEN-01 (recorded verbatim)

### Authority Record

The combined act was received and filed verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL3-CLOSE-01-AND-AD-DEMO-AL5-OPEN-01.md`.

### Part I — DEMO-AL:3 Formal Closure (re-affirmed)

- Closure review, findings table, closure conclusions and closure statement
  recorded; Finding E CLOSED; `DEMO-AL:3 = COMPLETE / CLOSED` re-affirmed.
- Closure package direction discharged at §10 above.

### Part II — DEMO-AL:5 Opening

- DEMO-AL:5 **Demonstration Validation** OPENED — tranche active upon issue.
- Governing principle: `Can we prove it? Can we demonstrate it? Can we trust it?`
- Non-scope: not a correction/recovery/implementation tranche except where
  authority determines validation evidence requires it; previously accepted
  AL:3 correction decisions not reopened except under explicit Authority
  determination.
- No `fugue-tranche-open` lifecycle run performed by the executor — the act
  opened the tranche directly; no lifecycle artefacts fabricated (FM-M7
  compression precedent consistent with AL:3/AL:4/DPI-WP-1).

### Part III — AL5-WP1 Commission

- AL5-WP1 **Demonstration Validation** commissioned — OPEN.
- Streams: A operator journeys (Chorais/Chord/Sutarti/Lattice paths where
  available); B runtime reality; C presentation validation (Telemetry,
  Performance, Governance, Provenance, Presence); D narrative validation;
  E confidence assessment (show-and-tell readiness, alpha readiness, operator
  confidence).
- Success conditions SC-1..SC-5; validation rules DA-P1 + AL3-P6/P7/P12/P13
  active; no invention/fabrication/removal/deletion to pass validation.
- Deliverables: AL5-WP1-VALIDATION-PLAN / OPERATOR-JOURNEYS /
  DEMONSTRATION-EVIDENCE / CONFIDENCE-ASSESSMENT / ACCEPTANCE / COMPLETION.
- Acceptance criteria AC-1..AC-8.

### State Updates

- `.fugue/state/DEMO-ALIGNMENT/tranche-map.md`: DEMO-AL:5 row NOT-OPENED →
  `[ ] OPEN 2026-11-24` (authority AD-DEMO-AL5-OPEN-01; AL5-WP1 commissioned).
- `.fugue/programmes/INDEX.md` refresh 44: DEMO-ALIGNMENT row moved
  OPEN · INTER-TRANCHE → OPEN · ACTIVE-TRANCHE per R-2.
- `prior-tranche.md` remains as the inter-tranche reference consumed by the
  opening (AL:3 continuity; not restated — AL:5 is the live tranche).

### Programme State

```text
DEMO-AL:1 CLOSED   DEMO-AL:2 CLOSED   DPI-WP-1 CLOSED
DEMO-AL:4 CLOSED   DEMO-AL:3 CLOSED
DEMO-AL:5 OPEN     AL5-WP1 OPEN
DX-FC-CHAOS-01 / DX-FC-STRESS-01 filed (future concerns)
CAND-0146 PROMOTION DEFERRED
```

**NEXT AUTHORITY EVENT:** AL5-WP1 Demonstration Validation Review.

---
