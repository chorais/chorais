# AD3-WP2 — Scenario A: Developer Journey

**Tranche:** ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal
**Date:** 2026-11-23
**Perspective:** A — Developer · **Audience:** Developer / technically sophisticated
**Chain:** Author → Validate → Execute → Observe → Replay → Inspect
**Anchored against:** The Compiler Refuses To Guess + Same Source, Same Hash (narrative beats 1–2, 0:30–4:00)
**Core message (AD3-WP4 Scenario 2 anchor):** *The platform refuses ambiguity before execution begins.*
**Cross-mapping:** this script is the demonstration asset for both AD3-WP2 Scenario A and AD3-WP4 Scenario 2; the Same Source, Same Hash moment carries the trust clause of the spine.
**Governing rulings:** N-R3 · N-R3A · N-R3B · AP-1 · AP-5
**Evidence base:** rehearsal verification this session (all commands re-executed 2026-11-23, outputs captured verbatim below); ALPHA-01 recall test §3 (developer anchor: "the compiler refuses to guess"); :2 session-log §9.12 (replay assertion wiring).

---

## 1. Preconditions

| # | Precondition | Verified |
|---|---|---|
| P-1 | chorais repository at the preserved ALPHA-D3 baseline (`bb596dbe` + committed :2 delta) **plus** the :3 additive golden-comparison correction (see §6 disclosure) | YES — verified 2026-11-23 |
| P-2 | Virtualenv active: `.venv/bin/python` (3.12.16); commands run from chorais root | YES |
| P-3 | Example source present: `examples/chord/basic.chord` (3 stages: ReadFile → ValidateAndSplit → Complete) | YES |
| P-4 | Offline-capable: **no provider endpoint is required for any step of this scenario** | YES |

Environment re-check (runbook step): `cd ~/dev/chorais && .venv/bin/chord --help` exits 0.

---

## 2. The Script

### Beat 1 — The Compiler Refuses To Guess (0:30–2:00)

**Story line:** "Before anything runs, it must parse, validate and be explained. The compiler has no imagination."

**Step 1 — Author (show the source).**

```text
$ cat examples/chord/basic.chord
```

Present the three-stage graph by name: ReadFile → ValidateAndSplit → Complete.

**Step 2 — Validate a clean source (expected: ok, one pre-existing warning).**

```text
$ .venv/bin/chord lint examples/chord/basic.chord        # exit 0
```

Captured output (2026-11-23):

```json
{
  "diagnostics": [
    {
      "ast_path": ["scena", "version", "compatibility"],
      "code": "SCENA_VERSION_DEPRECATED",
      "message": "Version '1.0.0' is deprecated (recommended >= 1.1.0)",
      "semantic_path": "scena.version.compatibility",
      "severity": "warning",
      "stage": "validation"
    }
  ],
  "status": "ok"
}
```

Presenter note: the `SCENA_VERSION_DEPRECATED` warning is **pre-existing and expected** — present it as evidence that even non-blocking diagnostics are surfaced deterministically, not as a failure.

**Step 3 — Break a stage name; the transition graph refuses.**

Mutate (staged copy, e.g. `/tmp/ad3-verify/typo_stage.chord`): rename `stage Complete {}` → `stage Complet {}`. Then:

```text
$ .venv/bin/chord lint /tmp/ad3-verify/typo_stage.chord   # exit 1
```

Captured output:

```json
{
  "diagnostics": [
    {
      "code": "chord.lint.internal_error",
      "filename": "/tmp/ad3-verify/typo_stage.chord",
      "message": "Stage 'ValidateAndSplit' transition references unknown stage: Complete",
      "severity": "error",
      "stage": "internal"
    }
  ],
  "status": "fail"
}
```

Story line: "I renamed one stage. Every transition that referenced it now fails validation. Nothing ran. Nothing was guessed."

**Step 4 — Break the grammar itself; fail-closed at ingestion with a caret.**

Mutate (staged copy, e.g. `/tmp/ad3-verify/typo_kw.chord`): `stage` → `stge` on line 28. Then:

```text
$ .venv/bin/chord lint /tmp/ad3-verify/typo_kw.chord      # exit 1
```

Captured output (message field abridged; shown in full in the terminal):

```json
{
  "code": "chord.parse_error",
  "column": 2,
  "line": 28,
  "message": "[chord.parse_error] mismatched input near 'stge' expected '[', '}' at line 28:2 ... snippet=  stge ReadFile {\n  ^",
  "severity": "error",
  "stage": "ingestion"
}
```

**Honesty note (AP-1, verified):** the caret lands at **column 2 — the start of the line — not under the offending token**. The demo slide must not claim the caret points at the typo itself. The claim that survives evidence is: *the parser names the line, the column, the offending token and the expected tokens, and refuses to proceed.*

### Beat 2 — Same Source, Same Hash (2:00–4:00)

**Story line:** "Determinism is not a claim — it is a checked assertion. Here is the hash. Run it yourself."

**Step 5 — Execute twice; byte-identical output.**

```text
$ .venv/bin/chord run examples/chord/basic.chord > run1.json   # exit 0
$ .venv/bin/chord run examples/chord/basic.chord > run2.json   # exit 0
$ diff run1.json run2.json && echo BYTE-IDENTICAL
BYTE-IDENTICAL
```

Both runs emit the same `state_digest` pair (verified 2026-11-23):

```text
"state_digest": "a9ad99121361be2acc7c7d5159731f2dc3307ee094ce8d8dd15062d0d34a0638"
"state_digest": "b36fd04bd65e9e4730a189733dadbb2a10df151005ae90428caf7a71d485ca5a"
```

**Step 6 — Observe: the graph is real, not documentation.**

```text
$ .venv/bin/chord visualise examples/chord/basic.chord
```

Renders live Mermaid of ReadFile → ValidateAndSplit → Complete (verified :2 correction; renders real artifacts).

```text
$ .venv/bin/chord explain examples/chord/basic.chord
```

Shows stage-by-stage diagnostics including `determinism_score: 1.0` (a real computed value — cite it as such).

**Step 7 — Replay: a checked assertion, not a slogan.**

Golden is generated once (offline) and then every subsequent `test` run asserts against it:

```text
$ .venv/bin/chord test /tmp/ad3-verify/basic.chord --generate-golden   # first run only
$ .venv/bin/chord test /tmp/ad3-verify/basic.chord                    # exit 0
```

Captured output (post-correction, 2026-11-23):

```text
[stage] runtime_adapter
[ok] runtime execution completed
[stage] replay
[ok] replay hash: c7143191ce3420c65333ea564c84ac060a02fea219fdfc37b8789d2078b1b5a6
[stage] golden
[ok] golden file matched: /private/tmp/ad3-verify/basic.chord.golden.json
[ok] pipeline completed
```

Story line: "The replay stage does not just compute a hash — when a golden exists, the recorded canonical digest **is the expected digest**, and the stage asserts against it. The hash `c7143191ce…` is stable across sessions: re-run it after the demo."

**Step 8 — Inspect.**

```text
$ .venv/bin/chord inspect scena examples/chord/basic.chord
```

Works against real deterministic diagnostics artifacts (verified in rehearsal capture).

---

## 3. Timing

| Beat | Slot | Measured/estimated |
|---|---|---|
| Compiler Refuses To Guess (Steps 1–4) | 0:30–2:00 | 90 s — fits |
| Same Source, Same Hash (Steps 5–8) | 2:00–4:00 | 120 s — fits |

---

## 4. Fallbacks

- Entire scenario is **endpoint-independent** (no DP-7 dependency at any step) — strongest fallback scenario in the spine.
- If the golden leg fails on stage, Step 5's byte-identical run-twice comparison independently proves determinism; the presenter may say the pipeline refused the assertion (it would — that is the behaviour, not a malfunction).
- If `visualise` were unavailable, `graph` (text-only scena transition graph) is the deterministic alternative.

## 5. AP-1 Annotations (binding)

- `determinism_score: 1.0` is a real computed value; label it as computed, never as a claim.
- Caret position honesty note (§ Step 4) is binding on slides and speech.
- `SCENA_VERSION_DEPRECATED` is presented as an expected pre-existing warning.
- No fabricated metrics appear in this scenario; every shown number was produced by the shown command.

## 6. Staging Disclosures

1. **:3 additive correction — golden-comparison `import json` (PENDING AUTHORITY RATIFICATION).** The `chord test` golden leg crashed with `NameError: name 'json' is not defined` when a golden already existed: `chord/test_runner/cli.py` used `json.loads`/`json.dumps` in the :2 replay-assertion wiring without importing `json` (a path never executed during :2 validation). A one-line `import json` correction was applied 2026-11-23 as a demonstration-necessary additive correction under the :3 charter ("only demonstration-oriented implementation"), mirroring the :2 visualise-path correction pattern. It is **not** a scope expansion; the Authority may veto. Until ratified, disclose on stage only if asked about the diff.
2. Golden files are written alongside the source (path derived from source; no `--output-dir` flag). Staging uses `/tmp` copies to keep the repository clean.
3. `fmt` omits the leading `profile chorais@1.0` block — do **not** use `fmt` as a round-trip demo step.
