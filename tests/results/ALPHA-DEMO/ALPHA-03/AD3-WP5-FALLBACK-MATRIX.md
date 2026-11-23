# AD3-WP5C — Fallback Matrix (AUTHORITATIVE)

**Tranche:** ALPHA-DEMO:3 · **Date:** 2026-11-23
**Principle:** the audience never observes uncertainty. Every fallback below is a rehearsed action with a scripted line. Rule: name the state truthfully in one sentence → execute the fallback without apology → resume the narrative.
**Notation:** FB1 = first fallback (lowest cost) · FB2 = second fallback (if FB1 unavailable). All fallbacks are AP-1 compliant by construction: recorded runs are announced as recorded; absent states are announced as absent.

## Beat matrix

| Beat | Failure | Fallback 1 | Fallback 2 |
|---|---|---|---|
| 0 Cold open | Slide/display fails | Speak the one sentence from the idle one-screen surface | Speak from the terminal prompt; the sentence is the artefact |
| 1 Compiler | `chord lint` misbehaves / typo file missing | Re-create the typo live (single stage rename — known failure, rehearsed) | Pre-captured lint transcript; announce as captured |
| 2 Hash | `chord run` fails | Run the golden comparison (`chord test`) — offline, deterministic, rehearsed | Show recorded byte-identical run evidence; announce as recorded |
| 3 Denied | Harness script fails | Re-run once (scripts are deterministic, endpoint-independent); check `/tmp/alpha-demo/` present | Pre-captured denial records; announce as captured |
| 4 Congregation | see §A below | see §A | — |
| 5 Fabric | see §D below | see §D | — |
| 6 Close | Slide fails | Close from the restored baseline fabric render on the terminal | Close verbally over the operator window's completed run |

## §A — Beat 4 failure modes (the fragile beat)

### FB-DP7 — DP-7 provider unavailable

- **Detect:** operator pre-check `curl -s -m 5 http://192.168.68.86:11434/api/tags` fails or lacks `gemma4:12b` (run ≥30 min before doors AND before beat 4).
- **FB1:** presenter line: "Live provider isn't available this minute — let me show you the recorded governed run instead: a live run captured earlier today, hash and all. I'll say plainly: this one is recorded." Show the recorded evidence (`AD3-SCC-LIVE-REHEARSAL.log`: 12/12, consensus, trace hash `32281b01…`, artefact on disk) + golden determinism path from beat 2.
- **FB2:** recorded run unavailable → beats 2+3 carry the determinism/governance story; presenter: "the congregation is the one beat that needs the live provider today — the receipts for it are in the artefacts you can re-run."
- **Never:** attempt another provider/model (DP-7 standing pause); re-roll silently; present recorded as live.

### FB-CONG — congregation execution failure (provider up, run errors/fails)

- **Detect:** result `status: failed` (truthful contract), or harness check failure.
- **FB1:** show the truthful failure state ("the run failed and here is the failure record — governance reports honestly, including about itself"), then run FB-DP7 FB1 (recorded run).
- **FB2:** reduce to the 2-member congregation (rehearsed compression) only during **rehearsal**, never invented on stage — if not pre-staged, go to recorded run.
- **Never:** re-roll until success and present the survivor as typical; the failure record is truthful evidence, not embarrassment.

### FB-ART — artefact/trace generation failure

- **Detect:** trace artefact missing from `outputs/traces/` or absent from the artifacts channel while the run completed.
- **FB1:** presenter: "The answer arrived; the receipt is being written — watch the artefacts channel" (poll once more; write is near-immediate when healthy).
- **FB2:** if the artefact genuinely failed to persist, say so: "the receipt for this run didn't persist — that is exactly the kind of thing the platform refuses to fake. Here is a persisted receipt from the recorded run." Show `outputs/traces/exec-0.json` from the rehearsal.
- **Never:** claim a hash that has no artefact behind it.

### FB-OPS — operator channel failure (live channels empty/500 during beat 4)

- **Posture note (F-2 RESOLVED: OPTION A, 2026-11-23):** during beat 4 the operator window's source is the **harness origin (8791)**; the main origin (8080) is expected to be truthful-idle on executions and to not surface the harness-driven run — that state is correct, not a failure, and is never narrated as one.
- **Detect:** `/api/live/executions` or `/api/live/artifacts` non-responsive or 500 (on the harness origin during beat 4; on the main origin at other beats).
- **FB1 (204/empty is NOT a failure):** idle empty state is truthful — narrate: "the channels are live and quiet until an execution runs."
- **FB2 (500/refused):** presenter keeps the user window as the single window: "the operator feed dropped — the execution record itself is intact; here is the trace hash on the result" (the result still carries exec_id/trace_hash/artefact path). Operator shows `outputs/traces/` listing in a terminal instead of the dashboard.
- **Never:** fabricate a dashboard state; never say "the operator window is just refreshing" if it is down — say what is true.

### FB-LAT — congregation latency blowout (>90 s)

- **FB1:** this is not a failure — it is narrated time: "governed congregation executing — watch it happen" over the operator window (the rehearsed stage device).
- **FB2:** if >2.5 min, presenter offers: "I'll check the receipt while it deliberates" → show a previous artefact's structure; the live result supersedes it on arrival.

## §D — Beat 5 failure modes

### FB-LAT-5 / FB-STORE — Lattice staging failure

- **Detect:** persist/discovery/fabric errors; corrupted record won't restore.
- **FB1:** re-run the command once (all stages are local, deterministic). For a broken store: recreate fresh (§1.4 of runbook) — costs ~30 s, say "fresh store, freshly earned digests".
- **FB2:** recorded transcript of the full six-stage arc; announce as recorded.
- **FB-POSTGRES:** postgres leg unreachable → run fs+sqlite byte-identical, announce: "the third store is postgres; it's not reachable right now, so today you're seeing two kinds of storage agree byte-for-byte" (script §4 — rehearsed, truthful).
- **Never:** re-show rehearsal digests as if live (§5 AP-1); never skip the restore step (the close beat needs the clean baseline).

## §E — Provider-adjacent failure at other beats

Beats 0–3 and 6 have **no provider dependency** (rehearsed: beat 3's moments never invoke the provider — call_count=0). A provider outage therefore only ever touches beat 4 (§A). State this explicitly if asked: "the rest of what you've seen runs without any model at all."
