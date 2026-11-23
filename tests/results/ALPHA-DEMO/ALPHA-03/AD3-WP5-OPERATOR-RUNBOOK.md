# AD3-WP5A — Operator Runbook (AUTHORITATIVE)

**Tranche:** ALPHA-DEMO:3 · **Date:** 2026-11-23 · **Status:** AUTHORITATIVE (written against `AD3-WP1-NARRATIVE-V1.md`)
**Audience:** the demonstration operator. **Assumed knowledge: none.** Every command below was executed and verified during :3 rehearsals (2026-11-23). If a command fails, consult the Fallback Matrix (`AD3-WP5-FALLBACK-MATRIX.md`) — never improvise on stage.
**Golden rule:** the audience must never see uncertainty. Every failure has a rehearsed response. Say what is true; show what is real; follow the book.

Companion documents: Presenter Guide (`AD3-WP5-PRESENTER-GUIDE.md`) · Fallback Matrix (`AD3-WP5-FALLBACK-MATRIX.md`) · AP-1 Checklist (`AD3-WP5-AP1-CHECKLIST.md`) · Go/No-Go Checklist (`AD3-WP5-GONOGO-CHECKLIST.md`).

---

## 1. Environment Preparation

### 1.1 What this demonstration is

A 15-minute live demonstration of **Chorais — governed AI orchestration** across three seats: developer (Chord language/CLI), operator (runtime observability), end user (governed congregation). It runs from two repositories on this machine, one local runtime origin, and one certified provider endpoint.

### 1.2 Repositories and baseline

| Item | Location | Required state |
|---|---|---|
| Chorais | `~/dev/chorais` | ALPHA-D3 preserved baseline (`bb596dbe`) + committed :2/:3 delta. Verify: `git --no-pager log --oneline -1` |
| Lattice | `~/dev/lattice` | Committed baseline (`a48b2e4`) + fabric delta. Verify same way |
| Evidence dir | `chorais/tests/results/ALPHA-DEMO/ALPHA-03/` | Contains all rehearsal scripts and logs referenced below |

### 1.3 Pre-flight checks (run all; every one must pass)

```bash
cd ~/dev/chorais
.venv/bin/chord --help                                   # exit 0 — Chord CLI present
ls chorais/web/static/index.html                         # built one-screen SPA present
test -d ~/dev/lattice && echo lattice-ok
go version                                               # in ~/dev/lattice only
```

### 1.4 Staging directories (fresh per demonstration)

```bash
rm -rf /tmp/ad3-s4 && mkdir -p /tmp/ad3-s4/sqlite        # Lattice fresh store root
                                                         # (sqlite dir created up front — C-2 amendment 2026-11-23;
                                                         #  sqlite provider writes a file INTO this directory, so the
                                                         #  parent must exist — its absence was Run 1's only staging fault)
ls /tmp/lattice-s4-rehearsal/scratch/                    # fixture payloads: coll.yaml, coll-invalid.yaml,
                                                         # ff-b-000.yaml, ff-c-001.yaml, disc-in-scope.yaml,
                                                         # disc-out-of-scope.yaml   (disc-alpha.yaml: re-derive per §5.3)
ls /tmp/alpha-demo/                                      # operator harness scripts (moment1/2/3)
ls ~/dev/chorais/tests/results/ALPHA-DEMO/ALPHA-03/assets/alpha-congregation.json   # congregation manifest
```

**Never** reuse a Lattice store from a previous run: every persist must be a first persist, every digest freshly earned (script §5 AP-1). **Never** delete `outputs/traces/` — that is runtime evidence.

---

## 2. Service Startup

Single origin serves everything: API, operator live channels, and the built end-user/operator SPA.

```bash
cd ~/dev/chorais
.venv/bin/sutarti --endpoint http://127.0.0.1:8080 --node-id sutarti-alpha-demo start
```

- This runs **in the foreground** — leave this terminal visible but do not demo from it.
- Expected: startup banner ("Runtime Server Starting", mode STANDALONE, node id, endpoint) then silence while serving.
- The origin serves the built Presence SPA at `/` (mounted after API routes) and mounts the live polling/WS channels (`/api/live/{channel}`).

**Rehearsal-only alternative (Scenario C harness, used when the certified cluster path must be driven end-to-end):** `tests/results/ALPHA-DEMO/ALPHA-03/AD3-SCC-LIVE-REHEARSAL.py` starts its own origin on `127.0.0.1:8791` — never run both on overlapping ports; stop the main origin first if switching.

---

## 3. Health Verification

Run each; all must pass before doors open:

```bash
# Origin alive
curl -s -m 5 http://127.0.0.1:8080/api/health            # JSON health payload, no error object
.venv/bin/sutarti --endpoint http://127.0.0.1:8080 status # runtime status (text)
.venv/bin/sutarti --endpoint http://127.0.0.1:8080 health # detailed diagnostics

# One-screen end-user surface reachable
curl -s -m 5 http://127.0.0.1:8080/ | head -c 200        # HTML (SPA index)

# Operator live channels: truthful idle state
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8080/api/live/executions   # 204 = empty (correct, idle)
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8080/api/live/artifacts    # 204 until events exist
```

A **204** from the live channels is the *correct idle state* (truthful-empty, AP-1) — not a fault. A 500 or connection refusal is a fault → Fallback Matrix §4.

---

## 4. Scenario Startup (operator duties per beat)

Open **three terminals**: (T1) sutarti origin · (T2) operator polling window · (T3) commands. Plus the browser showing the operator dashboard (built SPA) on a second display.

**T2 — operator polling loop (run during beats 3–4):**

```bash
watch -n 2 "curl -s http://127.0.0.1:8080/api/live/executions; echo; curl -s http://127.0.0.1:8080/api/live/artifacts"
```

During an execution you will see a completion event carrying `exec_id` and `trace_hash`, and the trace artefact name in the artifacts list — **these must match what the presenter shows the audience**. That match IS the two-window story.

**Beat 4 operator window — HARNESS ORIGIN (approved demonstration posture, F-2 RESOLVED: OPTION A, 2026-11-23).** During beat 4 the operator second window polls the **harness origin (127.0.0.1:8791)**, which the congregation harness starts and stops itself:

```bash
watch -n 2 "curl -s http://127.0.0.1:8791/api/live/executions; echo; curl -s http://127.0.0.1:8791/api/live/artifacts"
```

While beat 4 runs, the main origin's (8080) executions channel **stays truthful-idle (204)** and its artifacts list does not surface the harness-driven run — this is the expected, truthful state (AP-1), **not a fault**; never narrate it as one. The 8791 origin exists only while the harness runs; after it exits, the T2 window returns to 8080. Future programme work may revisit main-origin propagation; it is outside Alpha readiness scope (F-2 CLOSED — No Further Work Required).

**Beat 1 (Compiler Refuses To Guess) — typo staging (verified recipes, C-2 amendment 2026-11-23).** Two staging files are produced by sed from `examples/chord/basic.chord`; **the closing brace in recipe 1 matters** — omitting it changes the parse error and the staging silently breaks (this was the verified failure mode during rehearsal):

```bash
cd ~/dev/chorais
mkdir -p /tmp/ad3-verify
sed 's/  stage Complete {}/  stage Complet {}/' examples/chord/basic.chord > /tmp/ad3-verify/typo_stage.chord   # misspelled stage name — KEEP the closing brace
sed '28s/stage ReadFile/stge ReadFile/'       examples/chord/basic.chord > /tmp/ad3-verify/typo_kw.chord      # misspelled keyword, line 28
```

Verify each staged file still parses *structurally* (i.e. the refusal is about the typo, not a broken document) before the beat.

**Beat 3 (Denied Before the Model)** — no provider needed; provider is never invoked:

```bash
cd ~/dev/chorais
.venv/bin/python /tmp/alpha-demo/moment1_x9_block.py        # unauthorised persona → X.9 block + decision record
.venv/bin/python /tmp/alpha-demo/moment2_safety_denial.py   # forbidden term → pre-execution denial, zero tokens
.venv/bin/python /tmp/alpha-demo/moment3_govern_verify.py   # denial decision replays deterministically
```

**Beat 4 (Governed Congregation)** — certified cluster path (three-member congregation manifest):

```bash
cd ~/dev/chorais
curl -s -m 5 http://192.168.68.86:11434/api/tags | grep -o '"name":"gemma4:12b"'   # must succeed FIRST
CHORAIS_OLLAMA_ENDPOINT=http://192.168.68.86:11434 .venv/bin/python \
  tests/results/ALPHA-DEMO/ALPHA-03/AD3-SCC-LIVE-REHEARSAL.py
```

Expected: 12/12 checks PASS; congregation execution 20–50 s (observed range); consensus ranking `ethicist → creative → analyst`; trace hash printed; artefact `exec-0.json` lands in `outputs/traces/` and appears in the artifacts channel.

**Rehearsal evidence discipline:** keep every rehearsal log (`AD3-SCC-LIVE-REHEARSAL.log` etc.). They are the recorded-run fallback if the provider dies on stage.

---

## 5. Lattice Startup (beat 5)

All commands run from `~/dev/lattice`. Fresh store per demonstration (§1.4).

```bash
cd ~/dev/lattice

# Stage 1 — Known (persist + fail-closed admission)
go run ./cmd/lattice persist -provider filesystem -location /tmp/ad3-s4/fs -file /tmp/lattice-s4-rehearsal/scratch/coll.yaml
go run ./cmd/lattice persist -provider filesystem -location /tmp/ad3-s4/fs -file /tmp/lattice-s4-rehearsal/scratch/ff-b-000.yaml
go run ./cmd/lattice persist -provider filesystem -location /tmp/ad3-s4/fs -file /tmp/lattice-s4-rehearsal/scratch/ff-c-001.yaml
go run ./cmd/lattice persist -provider filesystem -location /tmp/ad3-s4/fs -file /tmp/lattice-s4-rehearsal/scratch/coll-invalid.yaml   # → ET-1 FAIL (expected)

# Stage 2 — Discoverable (scoped read; content-free denial)
go run ./cmd/lattice discovery -provider filesystem -location /tmp/ad3-s4/fs -file /tmp/lattice-s4-rehearsal/scratch/disc-in-scope.yaml
go run ./cmd/lattice discovery -provider filesystem -location /tmp/ad3-s4/fs -file /tmp/lattice-s4-rehearsal/scratch/disc-out-of-scope.yaml   # → denial: true (expected)

# Stage 3 — Connected (deterministic DOT fabric)
go run ./cmd/lattice fabric -provider filesystem -location /tmp/ad3-s4/fs -class FA-COLLECTION -class FABRIC-FF-B -class FABRIC-FF-C

# Stage 4 — Restricted/Denied (corruption staging; EXACT procedure verified 2026-11-23)
cp /tmp/ad3-s4/fs/records/FA-COLLECTION/fa-collection-001.yaml /tmp/ad3-s4/fa-collection-001.yaml.bak
printf 'not: a lattice document\n' > /tmp/ad3-s4/fs/records/FA-COLLECTION/fa-collection-001.yaml
go run ./cmd/lattice fabric -provider filesystem -location /tmp/ad3-s4/fs -class FA-COLLECTION -class FABRIC-FF-B -class FABRIC-FF-C   # → DENIED node
# RESTORE IMMEDIATELY AFTER THE MOMENT:
cp /tmp/ad3-s4/fa-collection-001.yaml.bak /tmp/ad3-s4/fs/records/FA-COLLECTION/fa-collection-001.yaml
rm /tmp/ad3-s4/fa-collection-001.yaml.bak
go run ./cmd/lattice fabric … | grep fa_collection_001   # verify node returned to normal form

# Stage 5 — Growth (one envelope, three stores, byte-identical)
go run ./cmd/lattice persist -provider sqlite -location /tmp/ad3-s4/sqlite -file /tmp/lattice-s4-rehearsal/scratch/coll.yaml
# disc-alpha.yaml: derive from scratch/disc-in-scope.yaml with a FRESH request id (e.g. s4-disc-alpha) —
# a request id already consumed by a store fails closed (ET-1 record already exists). That failure is itself
# the bonus fail-closed beat, never a staging accident.
go run ./cmd/lattice discovery -provider filesystem -location /tmp/ad3-s4/fs    -file /tmp/lattice-s4-rehearsal/scratch/disc-alpha.yaml
go run ./cmd/lattice discovery -provider sqlite    -location /tmp/ad3-s4/sqlite -file /tmp/lattice-s4-rehearsal/scratch/disc-alpha.yaml
go run ./cmd/lattice discovery -provider postgres  -location "postgres://127.0.0.1:5432/postgres?sslmode=disable" -file /tmp/lattice-s4-rehearsal/scratch/disc-alpha.yaml
# Verify: identical record_sha256 AND ordering_digest across all three.
```

**Post-demo integrity rule:** the corrupted record is ALWAYS restored before the demo ends (the close beat shows the restored baseline). Verify with the Stage-3 baseline render.

---

## 6. Provider Verification (DP-7)

Only the remote Ollama endpoint is claimable, and on it **only `gemma4:12b`** (standing pause DP-7). Verify ≤ 30 minutes before doors and again before beat 4:

```bash
curl -s -m 5 http://192.168.68.86:11434/api/tags | grep -o '"name":"gemma4:12b"'
```

- **Success:** proceed. Never name, imply or attempt any other provider or model on stage.
- **Failure:** do not debug on stage. Inform the presenter: beat 4 runs the recorded governed run (Fallback Matrix §3, FB-DP7). The recorded run is announced as recorded (AP-1) — this is a rehearsed, scripted path, not a failure.

---

## 7. Live Rehearsal Procedure (full end-to-end)

1. Complete §1–§3 (environment, startup, health) and the Go/No-Go checklist (`AD3-WP5-GONOGO-CHECKLIST.md`).
2. Run the full 15-minute spine with the presenter following `AD3-WP5-PRESENTER-GUIDE.md` beat timings.
3. Operator duties during the run: keep T2 polling visible; call out (to presenter only, off-mic) the exec_id/trace_hash match at beat 4; time each beat against the spine table.
4. Capture evidence: save harness logs (they are written automatically: `AD3-SCC-LIVE-REHEARSAL.log`); note actual per-beat timings in the rehearsal record; do not edit captured outputs.
5. After the run: restore any corrupted Lattice record (§5), verify the close-beat baseline, then §8 shutdown.
6. Repeat until **two consecutive full runs** complete with zero unrehearsed fallbacks — that is the repeatability bar (AC-3.4/3.6).

---

## 8. Shutdown Procedure

```bash
# 1. Lattice integrity: confirm no corrupted record remains (§5 restore check)
# 2. Stop the origin
.venv/bin/sutarti --endpoint http://127.0.0.1:8080 stop      # or Ctrl-C in T1
curl -s -m 2 http://127.0.0.1:8080/api/health                # connection refused = stopped

# 3. Evidence hygiene
ls outputs/traces/                                           # KEEP — runtime evidence, never delete
ls tests/results/ALPHA-DEMO/ALPHA-03/                        # KEEP — rehearsal logs
rm -rf /tmp/ad3-s4 /tmp/ad3-verify                           # staging only; fixtures in /tmp/lattice-s4-rehearsal stay
```

The working tree is expected to be dirty (implementation + evidence artefacts). The Authority commits; the operator never commits.
