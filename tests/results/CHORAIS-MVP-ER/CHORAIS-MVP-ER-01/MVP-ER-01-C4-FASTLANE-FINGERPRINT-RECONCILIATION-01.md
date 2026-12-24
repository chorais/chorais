# MVP-ER-01-C4-FASTLANE-FINGERPRINT-RECONCILIATION-01

Programme: CHORAIS-MVP-ER-01
Commission: AUTHORITY-CHORAIS-MVP-ER-01-PROGRAMME-CLOSE-RECONCILIATION-AND-ASSESSMENT-COMMISSION-01 (§4)
Assessment HEAD: 59ee7f33
Date: 2026-12-24
Executor: Zed (FM-M7 Fugue-Fast)

## Disposition

**C4-B: ATTRIBUTED / DIAGNOSTIC REPIN RECOMMENDED.**

The fastlane diagnostic mismatch is fully attributed to the accepted WS-LE LE-M3 `foreach_blocks` additive carriage. A diagnostic-only repin is recommended but **NOT APPLIED** — pin mutation remains Authority-reserved under AD-10 ("Expected Pin Drift") / E3 (programme-close reconciliation). Proposed values are recorded as evidence only (§C4-E11).

## Evidence table

### C4-E01 — Failing test and assertion

- Test: `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py::test_snapshot_scena_ir_and_effective_ir_dumps_are_stable`
- Module result: 5 tests, 1 failed / 4 passed (reproduced at HEAD `59ee7f33` via `python -m pytest tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py -x -q`).
- Failing assertion: line 144 — IR digest mismatch. The effective-IR assertion (line 145) is reached only after the IR assertion passes, so the effective-IR actual digest was captured separately via the reproduction script below.

### C4-E02 — Current actual fingerprint values

Captured by invoking `chord_cli.main(["--no-color", "inspect", <kind>, "examples/chord/basic.chord"])` with the test's own helpers (`redirect_stdout`, `json.loads` from first `{`, `sha256(json.dumps(payload, sort_keys=True, separators=(",",":")))`):

| Kind | Current actual digest |
|---|---|
| scena | `d40faff61b8d3b78966b7ac5d23b7f5782b32b768568be279d03b6da69c8197b` |
| ir | `7d93ed1896ce50d5403208cda6453423aba81b21c7b8504a5bac3f77e1ef135a` |
| effective-ir | `ec69a8be96d467cf40698fe308b3e03eeb5cb99a371e79afcbf49a083161faa6` |

### C4-E03 — Previous expected fingerprint values (pinned in test, lines 143–145)

| Kind | Pinned digest |
|---|---|
| scena | `d40faff61b8d3b78966b7ac5d23b7f5782b32b768568be279d03b6da69c8197b` |
| ir | `946b8a40cc4c2213500d724959aa0456ea2245987d229552951dcfab919e570c` |
| effective-ir | `e397671b8a40ddfe0fc3725bd215e7b096794f805d9469030ef5708fb0c6a78b` |

### C4-E04 — Mismatch reproduced against current accepted baseline

- scena actual == scena pin: **MATCH** (the scena assertion passes; failure is confined to ir/eff).
- ir actual (`7d93ed18…`) != ir pin (`946b8a40…`): **MISMATCH REPRODUCED**.
- eff actual (`ec69a8be…`) != eff pin (`e397671b…`): **MISMATCH CONFIRMED**.

### C4-E05 — Attribution to the accepted foreach_blocks carriage

Provenance of the field:

- `chord/ir/types.py:906` — `foreach_blocks: list[ForEachIR] = field(default_factory=list)` on `StageIR` (additive carriage from accepted LE-M3, WS-LE workstream, closed GREEN).
- `chord/ir/builder.py:1163–1282` — stage construction carries `foreach_blocks` (default empty list) into every built stage.
- `chord/ir/effective_builder.py:3845–3846` — effective-IR builder deep-copies `foreach_blocks` into every effective stage.
- Scena snapshot contains **no** `foreach_blocks` field (see C4-E07).

The `default_factory=list` semantics mean every stage now serialises `foreach_blocks: []` even when no for-each statement is present — an additive-only change to the IR and EffectiveIR JSON payloads, accepted as part of LE-M3.

Historical evidence: `WS2-D2-FOCAL-EVIDENCE-01.md` §6 and `WS2-ALL-EVIDENCE-DELIVERABLES.md` §6 (digest-inversion proof at WS-2 time); `WSLE-PC-D6-OUT-OF-POPULATION-DISPOSITIONS-01.md` §(ii) (classification); `WSLE-CLOSURE-RECORDING-01.md` §5 (C-1..C-9 verbatim ledger); sanctioned deferral per AD-10/E3 ("Expected Pin Drift", programme-close reconciliation); `MVP-PC-D4-CARRIED-QUALIFICATIONS-AND-SUCCESSOR-OWNERSHIP-REGISTER-01.md` (C-4 class (d), timed to programme close).

### C4-E06 — Controlled digest inversion / field-isolation proof

Reproduction script (executed at HEAD `59ee7f33`; identical helpers to the test):

```python
import hashlib, io, json
from contextlib import redirect_stdout
import chord.cli as chord_cli

def run_cli(*argv):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = chord_cli.main(list(argv))
    return code, buf.getvalue()

def extract(output):
    start = output.find("{")
    return json.loads(output[start:])

def digest(payload):
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()

def strip_foreach(node):
    if isinstance(node, dict):
        return {k: strip_foreach(v) for k, v in node.items() if k != "foreach_blocks"}
    if isinstance(node, list):
        return [strip_foreach(v) for v in node]
    return node
```

Results:

| Kind | Actual digest | foreach_blocks occurrences | Stripped digest | Stripped == prior pin |
|---|---|---|---|---|
| scena | `d40faff6…c8197b` | 0 | n/a (unmodified) | n/a — actual already == pin |
| ir | `7d93ed18…1ef135a` | 3 | `946b8a40…9e570c` | **TRUE** |
| eff | `ec69a8be…161faa6` | 3 | `e397671b…0c6a78b` | **TRUE** |

The stripped digests reproduce the prior pins **exactly**. Because canonical JSON digests are computed over the complete sorted payload, exact reproduction proves that the ONLY difference between the current payloads and the previously pinned payloads is the presence of the `foreach_blocks` keys (3 occurrences in each of ir and eff: stage-level carriage plus nested loop-block structures as applicable to `examples/chord/basic.chord`). No other field, value, ordering or type differs. Full field isolation established.

### C4-E07 — Scena fingerprint unchanged

Scena actual digest == Scena pin: `d40faff61b8d3b78966b7ac5d23b7f5782b32b768568be279d03b6da69c8197b`. The scena payload contains no `foreach_blocks` occurrence anywhere. The Scena snapshot is unaffected by the LE-M3 carriage, exactly as attributed in the original C-4 record.

### C4-E08 — No unrelated change explains the mismatch

- The exact-reproduction inversion (C4-E06) excludes any non-`foreach_blocks` cause: a single additional differing field, value, or ordering change would alter the stripped digest and break the match against the prior pin.
- The field's provenance is confined to the accepted LE-M3 additive carriage (`chord/ir/types.py`, `chord/ir/builder.py`, `chord/ir/effective_builder.py`); no parser, runtime-semantic, or governance change is implicated.
- The regression of record (11,981 / 3 / 12 / 412) attributes its three failures to C-1/C-2/C-3 (M7/DS18 pins), not to fastlane diagnostics; the C-4 test fails in the `tests/fastlane/` population, outside the `tests/unit` baseline population.

### C4-E09 — Governing pin and diagnostic-update authority

- Governing programme rule: AD-10 ("Expected Pin Drift") / E3 — attributable diagnostic-pin drift is deferred to programme-close reconciliation; repinning is an Authority decision, not an executor act.
- The diagnostic pins live in `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py` (assert lines 143–145, with the pin-movement history documented in the test's comment trail, e.g. 761d0865→3b1782e0→d40faff6 for scena, binding_decls for D2-L3, if_statements for D2-L4).
- This commission (§4 "Important restriction") authorises reconciliation and a proposed diagnostic correction, not automatic repinning.

### C4-E10 — Is an authorised diagnostic-only repin appropriate?

**Yes — recommended.** All conditions for the diagnostic-repin class are met:

1. The mismatch is fully explained by an accepted, authorised implementation change (LE-M3 `foreach_blocks` carriage).
2. The change is additive and semantically inert for fixtures without for-each statements (`default_factory=list`).
3. The Scena pin is unaffected.
4. No unrelated semantic, parser or runtime drift is present (C4-E06/E08).
5. The update is diagnostic-only: it changes no product behaviour, no protected manifest, and no other pin.

### C4-E11 — Proposed pin values and expected test impact (NOT APPLIED)

Proposed replacement values for the test's assertions (evidence only — do not apply without Authority release):

| Kind | Pinned value (current) | Proposed value | Basis |
|---|---|---|---|
| ir (line 144) | `946b8a40cc4c2213500d724959aa0456ea2245987d229552951dcfab919e570c` | `7d93ed1896ce50d5403208cda6453423aba81b21c7b8504a5bac3f77e1ef135a` | Actual at HEAD 59ee7f33 (C4-E02) |
| eff (line 145) | `e397671b8a40ddfe0fc3725bd215e7b096794f805d9469030ef5708fb0c6a78b` | `ec69a8be96d467cf40698fe308b3e03eeb5cb99a371e79afcbf49a083161faa6` | Actual at HEAD 59ee7f33 (C4-E02) |
| scena (line 143) | `d40faff61b8d3b78966b7ac5d23b7f5782b32b768568be279d03b6da69c8197b` | no change | Unaffected (C4-E07) |

Recording convention: if applied under a future Authority release, the new values should be appended to the test file's existing comment-trail pattern (per pin-movement history), citing LE-M3 `foreach_blocks` carriage and this reconciliation report.

Expected test impact if applied:

- `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py`: 1 failed → 0 failed (5 passed).
- Full-unit regression of record (`tests/unit` population): **NO CHANGE** — 11,981 passed / 3 failed (C-1/C-2/C-3) / 12 skipped / 412 subtests. C-4 is not one of the three standing failures and does not belong to that population.

### C4-E12 — Final disposition

**C4-B: ATTRIBUTED / DIAGNOSTIC REPIN RECOMMENDED.**

- The mismatch is fully attributed and field-isolated to the accepted LE-M3 `foreach_blocks` carriage.
- No material conflict, unexplained semantic drift, or governance conflict exists → C4-D excluded.
- The repin is safe and recommended but is **NOT executed** under this assessment commission → C4-A excluded (a change would be required for "reconciled with no change").
- The repin is executable within programme-close authority once released → C4-C (carry to successor) not required, though the Authority may still elect to route it to a successor cycle.

## Commission-compliance statement

- No pin, manifest, or protected-surface constant was modified during this reconciliation (working tree remained at 21 pre-existing scratch entries; zero tracked modifications).
- The proposed values in C4-E11 are evidence only.
- Repinning remains reserved to the Authority under AD-10/E3.
