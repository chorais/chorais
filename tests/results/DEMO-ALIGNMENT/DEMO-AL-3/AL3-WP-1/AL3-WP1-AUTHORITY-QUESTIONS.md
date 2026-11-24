# AL3-WP1 — Authority Questions

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-1 Runtime Path Inventory
**Authority Basis:** AD-DEMO-AL3-OPEN-01 · DA-P1 · FM-M7 Fugue-Fast Methodology
**Status:** POSED — recommendations only; no dispositions executed (AC-5 honoured)

---

## 1. Purpose

The runtime path inventory surfaced findings that exceed delegated
execution authority: they require classification rulings, disposition
choices between correction and capability, or ownership confirmations
belonging to other tranches. Seven questions are posed for authority
ruling, with the executor's recommendation and supporting evidence for
each.

No implementation is authorised until rulings issue. Recommendations
assume AL:3's non-scope boundaries (no new capability, no archived-estate
recovery, no simulation).

---

## Q1 — WebSocket & Identity-Plane Classification

**Question.** How shall the unclassified WebSocket and identity-plane
surfaces be dispositioned?

**Finding.** Four live WS channels (`/ws/presence`, `/ws/observability`,
`/ws/registry`, `/ws/cluster`) have no `ROUTE_PERMISSIONS` entries, no
subscription RBAC and no producers (R-02, R-07). `/auth/me` is an
unclassified identity-plane endpoint (R-17, alignment UNKNOWN). Only
`/ws/live` is classified and RBAC-gated.

**Recommendation.** Rule the identity-plane classification explicitly:

1. **Classify-or-retire ruling** for the four HITL-2 WS channels. The
   executor recommends **RETIRE** (with archive provenance): they have no
   producers, no consumer in the demonstrated estate, and classify into
   neither the certified `/ws/live` estate nor any AL:4 surface. If any
   channel is retained for future capability, it must receive
   `ROUTE_PERMISSIONS` classification and subscription RBAC **before**
   any producer is wired.
2. **Classify `/auth/me`** into `ROUTE_PERMISSIONS` as an
   authenticated-session read (the executor cannot rule its permission
   level; alignment remains UNKNOWN until classified and verified).
3. **Single-sourcing statement**: `/ws/live` remains the only
   demonstration-grade live channel; the dual-WS-estate ambiguity is
   resolved by this ruling.

**Constraint.** Under FM-M7, classification-and-gating of retained routes
is a correction; wiring any producer would be new capability and requires
separate authority.

---

## Q2 — Chord-Path Evidence Parity

**Question.** Is the missing evidence leg on the chord path a narrative
correction or a capability item?

**Finding.** `chord run`/`chord test` execute genuinely but through
`DefaultRuntimeLoop` (not `SutartiRuntime`), bypassing observability and
trace recording; no evidence artefact is produced (R-06, R-19-adjacent).
The narrative presents chord journeys as part of the governed runtime
story (PROVE-strength).

**Options.**

- **(a) Correction**: align narrative to reality — chord CLI is a local
  developer-execution tool; governed evidence is produced by the
  congregation path (`chorais cognition run/file`) and the governed
  origin. No code change.
- **(b) Capability**: wire the chord path to `persist_run_trace_artefact`
  (or equivalent) so every demonstrated chord workflow terminates in
  evidence.

**Recommendation.** **(a) Correction**, with **(b)** referred to future
capability intake. Reasons: (i) correction preserves the AL:3 non-scope
(no new capability); (ii) the congregation path already provides an
evidenced chord-execution route, so the *demonstrated* evidence journey
can be re-pointed truthfully without new wiring; (iii) option (b) touches
the shared execution chain and would require its own design review under
DA-P1.

R-19 (memory-only observability) is grouped with this ruling: if the
EXPLAIN-strength claim for telemetry persistence is accepted, R-19 is
ACCEPT; if PROVE-strength is required, it becomes a correction target.

---

## Q3 — Sutarti CLI Authentication Posture

**Question.** What credential-acquisition model shall the sutarti CLI use
against the governed origin?

**Finding.** `SutartiClient` sends no login/session/CSRF; every
non-exempt command cannot pass governed-origin auth (R-01). Documentation
omits authentication entirely (R-05). Only `health` (exempt) and `start`
(local) function.

**Options.**

- **(a)** Interactive login flow in the CLI (session acquisition +
  cookie/CSRF handling).
- **(b)** Token/credential file mechanism (governed issue, local storage).
- **(c)** Narrative correction only: document the CLI as requiring the
  operator origin session; defer CLI auth implementation.

**Recommendation.** Rule the **target model now** (the executor
recommends **(b) governed token mechanism**, simplest to keep inside WS-3
without a second identity plane), but sequence it as **capability** in a
successor work package. In the interim, execute the **R-05/R-21
documentation corrections** so no journey claims unauthenticated success.
The executor will not implement any auth mechanism without the ruling.

**Constraint.** Any CLI credential mechanism must not create a competing
authority model with WS-1/WS-3 (AL4-MESH-AC-8 analogue) and must route
through the governed origin's existing session/permission machinery.

---

## Q4 — Narrative Correction Batch

**Question.** May the executor execute the identified narrative
corrections in-tranche under delegated authority?

**Finding.** A batch of narrative defects requires wording-level
correction only, no behaviour change:

1. ghost CLI commands (`chord audit`, `--determinism`, `--pin-versions`,
   `compile`/`validate`, unwired `upgrade`) — R-16;
2. dead CLI flags presented in help/docs (`--output`,
   `--output-format`, `--envelope-version`, `--namespace`) — R-16;
3. stale visualise documentation (pre-E-3A behaviour) — R-16, G14-6;
4. sutarti CLI docs omitting authentication — R-05 (pending Q3 interim
   wording);
5. cluster join / shutdown wording divergence ("would make HTTP call",
   post-wind-down serving) — R-09, R-10;
6. `sutarti exec --persona/--scenario` echo-only wording — R-21;
7. personas tagline — live verification that the DPI-WP-1 wording
   resolution (AC-7) holds on the current estate; re-open only if drift
   is observed.

**Recommendation.** **APPROVE the batch** under FM-M7 delegated
completion, mirroring the AL:2 Q6b "correct in-tranche" precedent. All
items are truthfulness corrections that reduce claim strength to evidence;
none implies new capability. Completion evidence: corrected docs +
before/after register diff appended to the session log.

**Constraint.** DA-P1: corrections must lower claims to evidence, never
raise capability to match wording. No code behaviour changes in this
batch.

---

## Q5 — Presence Presentation Defaults

**Question.** How shall the hardcoded presence presentation values be
dispositioned?

**Finding.** `degraded_nodes: 0` is hardcoded (`api.py:1081`) and a
local-node stub is served (`api.py:1031-1039`) without producers —
fabricated presentation of the AL:1 class on a live surface (R-12).
Additionally `GET /api/presence` mutates `last_heartbeat` as a read side
effect (R-11) and registry convergence renders vacuous `converged: true`
with a dead `last_sync` field (R-08).

**Recommendation.** Correct all three under delegated authority as
truthful-unknown remediation, using the established pattern
(`lib/api/surface.ts:34-86` + `SurfaceUnknown.svelte`):

1. `degraded_nodes` renders **Unknown** (or is omitted) absent a producer;
2. local-node stub values render Unknown where the stub exceeds recorded
   runtime state;
3. `GET /api/presence` stops mutating on read (heartbeat moves to its
   proper write path);
4. convergence renders `last_sync` as **Unknown** and stops reporting
   vacuous `converged: true`.

**Constraint.** These are corrections to match presentation to runtime
state — no new producers are created. If any value has a real producer
the executor has not observed statically, it is verified at runtime before
correction.

---

## Q6 — Legacy Path Ownership Confirmation

**Question.** Confirm ownership and destination of the legacy resurrection
path (`chorais/web/app.py` + docker-compose).

**Finding.** The legacy estate remains runnable outside the governed
origin with no WS-3 classification, evidence or provenance (R-04, HIGH).
AL:2 Q3/C9 scope explicitly includes "retired-estate reactivation
vectors", and AL:4 intake was prepared for resurrection paths.

**Recommendation.** Confirm:

- **Owner**: DEMO-AL:4/C9 intake (as previously routed) — the archival
  execution itself belongs to AL:4/C9 disposition work, **not** AL:3.
- **AL:3 role**: none beyond this record. AL:3 performs no archival
  execution (non-scope: no archived-estate recovery; and archive/retire of
  the legacy estate is a disposition act requiring its own authority
  basis).
- Interim: the path is not part of any demonstrated journey; risk R-04
  stands with severity HIGH, likelihood LOW (resurrection vector only).

If the Authority prefers, the archival execution may instead be
commissioned as a small AL:3 housekeeping item; the executor defers to
Authority on placement.

---

## Q7 — SPA Presentation for UI-less AL4 Surfaces

**Question.** How shall the AL4 surfaces without SPA consumers be
classified and presented?

**Finding.** Telemetry, performance, governance and provenance surfaces
are served and governed but have **no SPA consumer** — they are
API-surface-only (Agent 1 finding). Meanwhile `/performance/[node]` is an
SPA detail view reachable only via broken links (R-15).

**Options.**

- **(a)** Classify the AL4 surfaces as **API-surface PROVE** claims:
  demonstration through API/governed routes is the claimed journey;
  narrative and playbooks cite API paths. No SPA work.
- **(b)** Build SPA consumers (new presentation capability).

**Recommendation.** **(a)** for AL:3: the surfaces are truthful and
governed; the missing piece is presentation, which is capability and
belongs to a future tranche (or AL:5 Demonstration Validation rehearsal
planning). The narrative should cite the API journeys explicitly rather
than implying SPA journeys. R-15 is corrected separately: either fix the
broken links (trivial correction, recommended) or retire the unreachable
detail view — Authority to prefer.

**Constraint.** Option (b) would be new capability requiring a fresh
commission; it is not requested under AL:3.

---

## 3. Consolidated Ruling Matrix (for Authority convenience)

| Q | Topic | Executor recommendation | Type |
|---|---|---|---|
| Q1 | WS + identity-plane classification | Retire 4 HITL-2 WS channels; classify `/auth/me`; `/ws/live` sole live channel | Classification ruling |
| Q2 | Chord-path evidence parity | Narrative correction; capability referred to future intake | Correction vs capability |
| Q3 | Sutarti CLI auth posture | Governed token mechanism (capability, sequenced); interim doc correction | Correction + capability sequencing |
| Q4 | Narrative correction batch | Approve under delegated authority | Correction batch |
| Q5 | Presence presentation defaults | Truthful-unknown remediation, delegated | Correction |
| Q6 | Legacy path ownership | Confirm AL:4/C9 ownership; AL:3 records only | Ownership confirmation |
| Q7 | UI-less AL4 surfaces | API-surface PROVE classification; fix or retire R-15 | Classification + small correction |

Exception-triggers per AD-DEMO-AL3-OPEN-01: none of the above proposes new
capability creation (Q2b/Q3/Q7-b are explicitly *referred*, not
executed), new runtime routes, or unresolvable truthfulness conflicts.

END OF DELIVERABLE
