# ALPHA-DEMO Demonstration Kit

Self-contained asset kit for the ALPHA-DEMO demonstration ("Governed determinism
you can watch"). Relocated from `/tmp` scratch so the demo runs from committed,
versioned artefacts.

**Authoritative narrative & choreography:** `tests/results/ALPHA-DEMO/ALPHA-03/AD3-WP1-NARRATIVE-V1.md`,
`AD3-WP5-PRESENTER-GUIDE.md`, `AD3-WP5-FALLBACK-MATRIX.md`, `AD3-WP5-AP1-CHECKLIST.md`.
This README supersedes only the **asset paths** recorded in `AD3-WP5-OPERATOR-RUNBOOK.md` §1.4/§4/§5.

---

## Layout

```text
examples/demo/
├── README.md                 — this file (demo kit runbook)
├── moments/                  — Beat 3 "Denied Before The Model" scripts
│   ├── demo_harness.py       — shared harness (real production modules, mock backend)
│   ├── moment1_x9_block.py   — unauthorised delegation → X.9 block + decision record
│   ├── moment2_safety_denial.py — forbidden term → pre-execution denial, zero tokens
│   ├── moment3_govern_verify.py — denial decision replays deterministically
│   └── outputs/              — persisted evidence (runtime evidence; never delete)
├── lattice-fixtures/         — Beat 5 fabric payloads
│   ├── coll.yaml             — valid FA-COLLECTION record
│   ├── coll-invalid.yaml     — missing required field → ET-1 fail-closed admission
│   ├── ff-b-000.yaml         — FABRIC-FF-B advertisement
│   ├── ff-c-001.yaml         — FABRIC-FF-C membership
│   ├── disc-in-scope.yaml    — scoped read (in-scope discovery)
│   ├── disc-out-of-scope.yaml — scoped read outside ratified scope → content-free denial
│   └── disc-alpha.yaml       — multi-store discovery payload (bump request id per run — see §5)
└── typo/                     — Beat 1 "Compiler Refuses To Guess" staging (committed copies
                               of the verified sed recipes; regenerate recipes below if
                               examples/chord/basic.chord changes)
    ├── typo_stage.chord      — misspelled stage name → unknown-stage diagnostic
    └── typo_kw.chord         — misspelled keyword line 28 → parse error
```

Beat 2 ("Same Source, Same Hash") uses `examples/chord/basic.chord` and the
golden digest comparison directly from the repo — no kit assets required.
Beat 4 (Governed Congregation) uses
`tests/results/ALPHA-DEMO/ALPHA-03/assets/alpha-congregation.json` and
`AD3-SCC-LIVE-REHEARSAL.py` — unchanged, already in-repo.

---

## Pre-flight

```bash
cd ~/dev/chorais
git --no-pager log --oneline -1                 # ALPHA-D3 baseline lineage
cd ~/dev/lattice && git --no-pager log --oneline -1

# Provider verification (DP-7) — ≤30 min before doors AND again before Beat 4
curl -s -m 5 http://192.168.68.86:11434/api/tags | grep -o '"name":"gemma4:12b"'

# Fresh lattice store root — MUST be fresh per demonstration, never reused.
# The sqlite parent must exist before the sqlite persist (C-2 amendment).
rm -rf /tmp/ad3-s4 && mkdir -p /tmp/ad3-s4/sqlite
```

Service startup & health are unchanged from the runbook:

```bash
cd ~/dev/chorais
.venv/bin/sutarti --endpoint http://127.0.0.1:8080 --node-id sutarti-alpha-demo start
curl -s -m 5 http://127.0.0.1:8080/api/health
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8080/api/live/executions   # 204 = truthful idle
```

Operator polling window (T2) — unchanged:

```bash
watch -n 2 "curl -s http://127.0.0.1:8080/api/live/executions; echo; curl -s http://127.0.0.1:8080/api/live/artifacts"
```

---

## Beat 1 — Compiler Refuses To Guess (0:30–2:00)

Staging is committed; no sed needed. If regenerating from source:

```bash
cd ~/dev/chorais
sed 's/  stage Complete {}/  stage Complet {}/' examples/chord/basic.chord > examples/demo/typo/typo_stage.chord  # KEEP the closing brace
sed '28s/stage ReadFile/stge ReadFile/'         examples/chord/basic.chord > examples/demo/typo/typo_kw.chord
```

Demo commands:

```bash
.venv/bin/chord lint examples/demo/typo/typo_stage.chord   # exit 1 — unknown stage 'Complete'
.venv/bin/chord lint examples/demo/typo/typo_kw.chord      # exit 1 — parse error line 28 'stge'
.venv/bin/chord lint examples/chord/basic.chord            # clean (show the warning too)
.venv/bin/chord visualise examples/chord/basic.chord       # canonical execution plan (plan-only, not an execution record — E-3A default view)
```

Note: the CLI has no `chord validate` subcommand — the beat command is `chord lint`
(presenter guide's "Run `chord lint`" is correct; the word "validate" in narration is not a command).

---

## Beat 2 — Same Source, Same Hash (2:00–4:00)

```bash
.venv/bin/chord run examples/chord/basic.chord > /tmp/run1.json
.venv/bin/chord run examples/chord/basic.chord > /tmp/run2.json
diff /tmp/run1.json /tmp/run2.json                          # → no output: BYTE-IDENTICAL
.venv/bin/chord test examples/chord/basic.chord             # golden digest verification, exit 0
```

---

## Beat 3 — Denied Before The Model (4:00–6:30)

Run in order (moment 3 consumes moment 1/2 evidence). All paths are self-relative;
evidence lands in `examples/demo/moments/outputs/`.

```bash
cd ~/dev/chorais
.venv/bin/python examples/demo/moments/moment1_x9_block.py     # X.9 block, provider call_count=0
.venv/bin/python examples/demo/moments/moment2_safety_denial.py # zero-token denial
.venv/bin/python examples/demo/moments/moment3_govern_verify.py # REPLAY ORACLE: DETERMINISTIC MATCH
```

Expected gates (verified 2026-11-23 from this kit):
- moment 1: `PersonaProviderError`, `call_count=0`, decision JSON persisted
- moment 2: `PersonaSafetyError`, zero provider tokens, denial record persisted
- moment 3: field-by-field MATCH, `REPLAY ORACLE: DETERMINISTIC MATCH`, exit 0

---

## Beat 4 — Governed Congregation (6:30–10:30)

Unchanged from the runbook (assets already in-repo):

```bash
cd ~/dev/chorais
curl -s -m 5 http://192.168.68.86:11434/api/tags | grep -o '"name":"gemma4:12b"'   # must succeed FIRST
CHORAIS_OLLAMA_ENDPOINT=http://192.168.68.86:11434 .venv/bin/python \
  tests/results/ALPHA-DEMO/ALPHA-03/AD3-SCC-LIVE-REHEARSAL.py
```

T2 switches to the harness origin during this beat:

```bash
watch -n 2 "curl -s http://127.0.0.1:8791/api/live/executions; echo; curl -s http://127.0.0.1:8791/api/live/artifacts"
```

Main origin stays truthful-idle (204) — expected posture (F-2 RESOLVED: OPTION A), never narrate as a fault.

---

## Beat 5 — Governed Discovery Fabric (10:30–14:15)

All commands from `~/dev/lattice`; fixtures read from the kit.

```bash
cd ~/dev/lattice
KIT=~/dev/chorais/examples/demo/lattice-fixtures
S=/tmp/ad3-s4   # fresh store root from pre-flight

# Stage 1 — Known (persist + fail-closed admission)
go run ./cmd/lattice persist -provider filesystem -location $S/fs -file $KIT/coll.yaml
go run ./cmd/lattice persist -provider filesystem -location $S/fs -file $KIT/ff-b-000.yaml
go run ./cmd/lattice persist -provider filesystem -location $S/fs -file $KIT/ff-c-001.yaml
go run ./cmd/lattice persist -provider filesystem -location $S/fs -file $KIT/coll-invalid.yaml   # → ET-1 FAIL (expected)

# Stage 2 — Discoverable (scoped read; content-free denial)
go run ./cmd/lattice discovery -provider filesystem -location $S/fs -file $KIT/disc-in-scope.yaml
go run ./cmd/lattice discovery -provider filesystem -location $S/fs -file $KIT/disc-out-of-scope.yaml  # → denial: true (expected)

# Stage 3 — Connected (deterministic DOT fabric)
go run ./cmd/lattice fabric -provider filesystem -location $S/fs -class FA-COLLECTION -class FABRIC-FF-B -class FABRIC-FF-C

# Stage 4 — Restricted/Denied (corruption moment; EXACT procedure verified 2026-11-23)
cp $S/fs/records/FA-COLLECTION/fa-collection-001.yaml $S/fa-collection-001.yaml.bak
printf 'not: a lattice document\n' > $S/fs/records/FA-COLLECTION/fa-collection-001.yaml
go run ./cmd/lattice fabric -provider filesystem -location $S/fs -class FA-COLLECTION -class FABRIC-FF-B -class FABRIC-FF-C  # → DENIED node
# RESTORE IMMEDIATELY AFTER THE MOMENT:
cp $S/fa-collection-001.yaml.bak $S/fs/records/FA-COLLECTION/fa-collection-001.yaml
rm $S/fa-collection-001.yaml.bak
go run ./cmd/lattice fabric -provider filesystem -location $S/fs -class FA-COLLECTION -class FABRIC-FF-B -class FABRIC-FF-C | grep fa_collection_001

# Stage 5 — Growth (one envelope, three stores, byte-identical)
go run ./cmd/lattice persist  -provider sqlite    -location $S/sqlite -file $KIT/coll.yaml
go run ./cmd/lattice discovery -provider filesystem -location $S/fs     -file $KIT/disc-alpha.yaml
go run ./cmd/lattice discovery -provider sqlite    -location $S/sqlite -file $KIT/disc-alpha.yaml
go run ./cmd/lattice discovery -provider postgres  -location "postgres://127.0.0.1:5432/postgres?sslmode=disable" -file $KIT/disc-alpha.yaml
# Verify: identical record_sha256 AND ordering_digest across all three.
```

**disc-alpha request id:** a discovery request id already consumed by a store
fails closed (ET-1). The kit ships `s4-disc-alpha-r2`; if re-running discovery
against a store that has consumed it, bump the `request:` field in
`lattice-fixtures/disc-alpha.yaml` first (that failure is the bonus fail-closed
beat when intentional — never a staging accident).

---

## Shutdown

```bash
cd ~/dev/chorais
.venv/bin/sutarti --endpoint http://127.0.0.1:8080 stop
curl -s -m 2 http://127.0.0.1:8080/api/health               # connection refused = stopped
ls outputs/traces/                                           # KEEP — runtime evidence
rm -rf /tmp/ad3-s4                                           # stores only; kit assets are committed
```

`examples/demo/moments/outputs/` accumulates runtime evidence across runs — it
is evidence, not staging. Leave it in place (clean it only between formal
rehearsal captures if desired, never during a demonstration sequence).

---

## Kit verification status (2026-11-23)

- Beat 1 typo files: committed copies lint-fail with the exact rehearsed diagnostics.
- Beat 3 moments: all three pass from the kit; evidence lands in `moments/outputs/`.
- Beat 5 fixtures: persist, ET-1 admission denial, in-scope discovery, out-of-scope
  content-free denial — all verified from kit paths against a fresh throwaway store.
- Store roots (`/tmp/ad3-s4`) remain ephemeral-by-design: fresh per demonstration,
  never reused, never committed. Only fixture *inputs* and scripts moved into the repo.
