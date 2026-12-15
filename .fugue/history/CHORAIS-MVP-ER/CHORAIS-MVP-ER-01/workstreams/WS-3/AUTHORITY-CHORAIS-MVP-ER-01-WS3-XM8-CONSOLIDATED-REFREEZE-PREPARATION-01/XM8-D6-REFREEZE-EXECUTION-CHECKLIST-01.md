# XM8-D6 — Re-freeze Execution Checklist

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01 (§6 XM8-D6).
To be executed ONLY after the Authority issues the re-freeze act (XM8-D7). Executor: Zed.

## 1. Preconditions

- [ ] Authority re-freeze act ISSUED and recorded verbatim in programme history.
- [ ] Working tree clean at the recorded HEAD; no unrelated modifications staged.
- [ ] Re-verify manifest digest immediately before execution equals `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` (397 members). STOP if not.
- [ ] Re-run `shasum -a 256` on all 18 drift paths + `scena_validation_error.chord`; re-verify equality with XM8-D5 "To" values. STOP on any mismatch.

## 2. Manifest modification (single commit, no remote push)

- [ ] Apply the 18 digest re-pins of XM8-D5 Part 1 (in-place value updates only).
- [ ] Add the 1 membership entry of XM8-D5 Part 2.
- [ ] Extend the `rebaseline` provenance block per the act (attribute: consolidated post-WS-3 re-freeze under the issued act identifier; record prior manifest digest `c29c6aeb…`).
- [ ] No other key, member, ordering or formatting change beyond what the chosen JSON serialisation requires (preserve existing indent/sort conventions; verify the diff is exactly 18 value changes + 1 member + the provenance extension).

## 3. Post-execution validation battery

- [ ] XM8 lockdown: expect **0 failed / 3 passed**, all subtests green. STOP on any failure.
- [ ] Full unit regression: `.venv/bin/python3 -m pytest tests/unit -q` → expect **10,541 / 12 / 0**.
- [ ] Chord sanity: `scripts/chord-sanity-all` → expect **141/141**.
- [ ] WS3 conformance modules, CP parity (18), SP-H4 (6), integrated journey (18): all green.
- [ ] Golden + dark-pipeline suites: green modulo the ledgered RC-WS3C-3 population (unchanged).
- [ ] Recompute and record the NEW manifest digest in the execution record.

## 4. Recording and preservation

- [ ] Append a re-freeze execution gate record to the interim ledger (or its successor preservation record): manifest old digest → new digest, membership 397 → 398, per-path digest table, battery results.
- [ ] Record the authorised-manifest state: the 18 paths' "AUTHORISED, PENDING CONSOLIDATED RE-FREEZE" classifications become **RE-PINNED / FROZEN**; the drift population closes to zero.
- [ ] Record `chord/parser/generated/ChordLexer.py` digest-identity verification.
- [ ] Close the suspended six-entry preservation act reference with a supersession note (superseded by the consolidated act).
- [ ] No XM8 manifest membership or digest change beyond this act without further Authority commission.
- [ ] No remote push.

## 5. Stop conditions (mirror of commission §7, execution phase)

Any digest mismatch, any failing subtest after re-pin, any unexpected diff, any regression failure, or any
unexplained population → STOP and return to the Authority with the smallest corrective disposition.
