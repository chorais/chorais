# AD3-WP5E — Demonstration Readiness Go / No-Go Checklist

**Tranche:** ALPHA-DEMO:3 · **Date:** 2026-11-23
**Use:** run top-to-bottom immediately before every demonstration (and at rehearsal start). Every line is a command or an observable state — no judgement calls. **Rule: any NO-GO in a section marks the whole section; any section NO-GO triggers the Fallback Matrix (`AD3-WP5-FALLBACK-MATRIX.md`) — a NO-GO never improvises, it routes to a rehearsed fallback.**

## 1. Provider Route (DP-7)

- [ ] `curl -s -m 5 http://192.168.68.86:11434/api/tags | grep -o '"name":"gemma4:12b"'` → match. **GO** if match; **NO-GO** → FB-DP7 (recorded run path is pre-scripted, so a provider NO-GO downgrades beat 4, it does not cancel the demo).
- [ ] No other provider/model will be named or implied on stage (DP-7 standing pause).

## 2. Congregation Route

- [ ] `ls tests/results/ALPHA-DEMO/ALPHA-03/assets/alpha-congregation.json` present (manifest `alpha_congregation@1.0.0`).
- [ ] Rehearsal harness runnable: `CHORAIS_OLLAMA_ENDPOINT=… .venv/bin/python tests/results/ALPHA-DEMO/ALPHA-03/AD3-SCC-LIVE-REHEARSAL.py` (rehearsal evidence: 12/12 PASS; 20–50 s).
- [ ] Recorded-run fallback evidence present: `AD3-SCC-LIVE-REHEARSAL.log` (12/12) + `outputs/traces/exec-0.json`.
- [ ] F-1 wording known: pipeline-default confidence/dissent phrasings (AP-1 Checklist §1 signed).

## 3. Operator Route

- [ ] Origin up: `curl -s http://127.0.0.1:8080/api/health` → healthy JSON.
- [ ] `.venv/bin/sutarti --endpoint http://127.0.0.1:8080 status` → running.
- [ ] `curl -s http://127.0.0.1:8080/` → HTML (one-screen SPA served).
- [ ] Live channels idle-truthful: `curl -o /dev/null -w "%{http_code}" …/api/live/executions` → **204** (correct idle) or 200 after events; 500 = NO-GO → FB-OPS.
- [ ] Harness scripts present: `/tmp/alpha-demo/moment1_x9_block.py`, `moment2_safety_denial.py`, `moment3_govern_verify.py`.

## 4. Replay Route

- [ ] `.venv/bin/chord --help` exit 0 (Chorais venv).
- [ ] Golden leg: `.venv/bin/chord test /tmp/ad3-verify/basic.chord` → exit 0 (golden present; `--generate-golden` on first staging only). Rehearsed: replay hash `c7143191ce…` stable across sessions.
- [ ] Double-run staging ready: `examples/chord/basic.chord` + `/tmp/ad3-verify/` copies.

## 5. Lattice Route

- [ ] `go version` ok from `~/dev/lattice`.
- [ ] Fresh store staging: `rm -rf /tmp/ad3-s4 && mkdir -p /tmp/ad3-s4` done **today**.
- [ ] Fixtures present: `/tmp/lattice-s4-rehearsal/scratch/{coll,coll-invalid,ff-b-000,ff-c-001,disc-in-scope,disc-out-of-scope}.yaml` (`disc-alpha.yaml` re-derived with a FRESH request id).
- [ ] Corruption staging rehearsed and restore step verified (script Stage 4, procedure verified 2026-11-23).
- [ ] Postgres leg: reachable → three-store growth; unreachable → two-store + scripted truthful announcement (NO-GO is acceptable with the rehearsed degradation).

## 6. Demonstration Assets

- [ ] Authoritative script: `AD3-WP1-NARRATIVE-V1.md` at hand.
- [ ] Presenter guide + fallback matrix + AP-1 checklist + this checklist at hand (printed or second screen).
- [ ] AP-1 Presenter Checklist **signed** (`AD3-WP5-AP1-CHECKLIST.md`).
- [ ] Slides (cold open / close) available, or their spoken fallbacks known.
- [ ] Second display/browser on operator dashboard; three operator terminals staged (runbook §4).

## 7. Timing

- [ ] Clock against the spine: beats 0–6 slots per `AD3-WP1-NARRATIVE-V1.md` §1; presenter briefed on beat-4 tolerance (±60 s, absorbs all provider variance).
- [ ] Rehearsal bar met: at least one full run today with zero unrehearsed fallbacks (two consecutive for first public delivery).

## Verdict

**GO** requires: §1–§5 all GO (with only the two pre-authorised degradations: provider→recorded-run; postgres→two-store), §6 all ticked, §7 confirmed.
**NO-GO on anything else** → postpone or convert to the rehearsed fallback demonstration — never improvise.

**Operator signature / date:** ____________________________
