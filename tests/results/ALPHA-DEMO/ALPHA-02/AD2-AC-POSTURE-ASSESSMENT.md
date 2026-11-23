# AD2 — Acceptance Criteria Posture Assessment (AC-1 … AC-7)

Programme: ALPHA-DEMO
Tranche: ALPHA-DEMO:2 — Implementation and Demonstration Integration
Date: 2026-11-23
Method: FM-M7 Fast-Fugue; evidence-led (executor-produced), governance posture assessed per criterion
Sources: session log `.fugue/history/ALPHA-DEMO/ALPHA-02/session-log.md` §9.1–§9.14; evidence files in this directory; truthfulness audit; validation-suite logs recorded therein.

Posture vocabulary (AP-1 — no claim outruns evidence):

- **SATISFIED** — implemented and evidenced within this tranche.
- **READY — PENDING REHEARSAL** — capability implemented and validated; the remaining step is a single continuous scripted demonstration/runbook, which is the ALPHA-DEMO:3 mandate.

---

## AC-1 — Developer Perspective (Author → Validate → Execute → Observe → Replay → Inspect Evidence)

**Posture: READY — PENDING REHEARSAL**

Chain is implemented end-to-end on real Chord surfaces:

- Author: `.chord` source; `chord fmt` canonical formatting (`chord/cli.py`).
- Validate: `chord lint` (deterministic frozen diagnostics), `chord explain`, golden comparison via `chord test` / test_runner `test` mode.
- Execute: `chord run` / test_runner `run` mode through the staged pipeline.
- Observe: `chord visualise` renders real Mermaid graphs from `.chord` sources (§9.12 item 2 — path correction verified live); `chord graph`, `chord inspect {scena,ir,effective-ir,assembly}`.
- Replay: `validate_replay(runtime_result, expected_digest=…)` now performs a real recorded-digest assertion, wired in `run_pipeline` whenever a golden exists (§9.12 item 1).
- Inspect Evidence: CLI trace persistence (P3 suite), golden payloads, inspect artefacts.

Evidence: chord/cluster suites 60 passed; replay/golden sweep 80 passed + 25 subtests (§9.12). The six steps have each been executed and validated, but not yet as one continuous scripted developer journey — that production step belongs to ALPHA-DEMO:3 (runbook + rehearsal), not to :2.

## AC-2 — Operator Perspective (execution visibility, governance visibility, fail-closed controls, traceability)

**Posture: SATISFIED**

AD2-WP3.1–WP3.5 complete (§9.7–§9.8): presence routers mounted on real execution state; live event production (execution/lifecycle/completion/failure); operator evidence panel surfacing execution identity, trace hash, governance outcomes from real artefacts; fabricated metrics removed or excluded from demonstration paths with documented dispositions. WP3.5 dashboard certification: 14/14 PASS (`AD2-WP35-OPS-CERTIFICATION.log`). No fabricated metric appears on the demonstrated path (AC-P35-4).

## AC-3 — End User Perspective (Question → Governed Execution → Answer → Explanation → Evidence)

**Posture: SATISFIED (per recorded live evidence; rehearsal remains for polish)**

D1–D4 implemented (§9.2–§9.3, §9.7): UI ↔ backend addressing, execution surface exposure, live cognition route (DP-7 endpoint `http://192.168.68.86:11434` UP; `gemma4:12b` validated route — §9.8), explanation surface (governance outcomes where real, consensus ordering, dissent visibility, trace hash visibility). Congregation page presents persona-container presentation: `container.argument` as the answer, persona-reported confidence, recorded dissent, raw container under a details toggle (§9.9, AP-1-compliant). Live rehearsal evidence: `AD2-D2-live-rehearsal.log` / `AD2-D2-live-rehearsal-trace.json`.

## AC-4 — Governed Congregation (multiple personas, consensus ranking, governance outcomes, trace hash; certified provider route)

**Posture: SATISFIED (with an AP-1 labelling caveat retained)**

Multi-persona congregation execution via the certified cluster pathway is demonstrated live (§9.8, WP3.5 certification scenario, D2 rehearsal). Governance outcomes and trace hash surface from real artefacts; persona confidence/dissent are labelled persona-reported (§9.9). Consensus ranking surfaces as the recorded consensus ordering where the artefact carries it; arbitration is honestly labelled `first_non_empty` (§9.12 item 3) — consensus→arbitration wiring remains O-R10-forbidden and is NOT claimed.

## AC-5 — Lattice Visibility (discovery, fabric navigation, governance denial, fail-closed; real Lattice artefacts)

**Posture: SATISFIED**

- Discovery: `lattice discovery` (realised provider surface, ECOS-F:6:2).
- Fabric navigation: `lattice fabric` renders a deterministic DOT graph from real store surfaces with class-coloured nodes, labelled canonical references, and a governance-overlay legend (§9.14, AD2-WP4).
- Governance denial / fail-closed: non-conformant documents never persist (ET-1 fail closed via `lattice persist`); stored records failing retrieval validation render as DENIED nodes; referenced-but-absent identities render as unresolved dashed nodes. Live CLI verification post-regeneration: persist (`PERSISTED: FA-COLLECTION/fa-collection-001`) + fabric render PASS.
- Real artefacts: all nodes/edges derive from persisted store records; no synthetic relationships. `TestCertificationMatrixPasses` PASS (regeneration + drift gates hold).

## AC-6 — AP-1 Compliance (no fabricated capability on demonstration paths)

**Posture: SATISFIED**

`AD2-WP3-OPS-TRUTHFULNESS-AUDIT.md`: all 9 AP-1 risk items dispositioned (retained/replaced/disabled/excluded with rationale); item 8 (replay validator) updated to CORRECTED after Priority 4. Subsequent corrections this tranche were themselves truthfulness fixes: arbitration relabel (`first_non_empty`), persona-container labelling (persona-reported), replay no-assertion honesty, `chord visualise` never rendering diagrams from malformed input. No demonstration path relies on fabricated governance evidence, confidence metrics, or runtime telemetry (AC-P33-2..4).

## AC-7 — Alpha Readiness (compelling demo exists for Developer, Operator, End User; remainder is rehearsal/presentation/runbook)

**Posture: READY — PENDING REHEARSAL**

- End-user path: live, evidence-producing, on the certified provider route (§9.8).
- Operator surfaces: certified against the real execution path (14/14).
- Developer chain: implemented and suite-validated.
- Lattice fabric: realised CLI visualisation with fail-closed governance overlay.
- AP-1: audited clean on all demonstration paths.

Residual work is scenario preparation, rehearsal, presentation and runbook production — the exact ALPHA-DEMO:3 mandate ("Demonstration Readiness and Rehearsal"). No further implementation is required to satisfy the :2 commission.

---

## Commissioning Recommendation

ALPHA-DEMO:2 has reached its completion condition subject to the Authority's own demonstration of AC-1…AC-7. Recommend commissioning **ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal** with scope: top-three-perspective demonstration scenarios, a repeatable runbook (AD-SC-10), and the AD-SC-9 three-real-world-scenario set. One flagged scope decision for the Authority (not assumed): whether `lattice fabric` should also surface in the presence dashboard — the :2 commission is satisfied by the DOT CLI command; dashboard surfacing would be additional scope.

## Standing out-of-scope reaffirmed

Provider expansion; governor-runtime activation; mesh membership/placement/federation; DF-B/DF-C; cross-node transparency; consensus→arbitration wiring (O-R10); certification/stability programmes; ECOS reactivation; GOV/DX programme scope beyond demonstration necessity.
