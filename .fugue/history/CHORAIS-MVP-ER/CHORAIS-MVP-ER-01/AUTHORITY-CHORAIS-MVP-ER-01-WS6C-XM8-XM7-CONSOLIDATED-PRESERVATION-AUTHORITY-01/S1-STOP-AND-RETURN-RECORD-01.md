# S1: WS6-C Consolidated Preservation — Stop-and-Return Record

- **Programme:** Chorais MVP Execution Realisation
- **Tranche:** CHORAIS-MVP-ER-01
- **Instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS6C-XM8-XM7-CONSOLIDATED-PRESERVATION-AUTHORITY-01
- **Executor:** Zed
- **Date:** 2026-12-17
- **Disposition:** STOP AND RETURN under instrument §8 — smallest corrective Authority decision input requested
- **Repository state at record time:** HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`, working tree uncommitted, no remote push

## 1. Stop condition triggered

Instrument §8 stop condition: a required preservation outcome cannot be reached within the authorised change population. Specifically:

The authorised XM7 golden-fingerprint correction (§5) necessarily changes the file digest of `tests/fixtures/mvp/golden_artifact_fingerprints.json`. That file is itself an XM8-pinned member (manifest line 328, current pin `9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f`, verified green pre-edit). After the authorised XM7 edit the file digest is `77b577ef94c10618543ae875ba038d4854fe2c5e7f13ef626f105d1df483bf7d`, producing one XM8 lockdown subfailure that the approved ten-re-pin schedule does not cover.

The instrument authorises "exactly ten XM8 existing-member re-pins" (§4). An eleventh existing-member re-pin exceeds the letter of the authority. Per §8 the Executor does not self-authorise it and returns the smallest corrective decision input.

This is a preservation-proposal gap, not unexplained drift: both authorised acts were executed exactly as approved; the gap is that the approved schedule omitted the golden fixture's own manifest entry, without which the two authorised acts cannot jointly reach a green validation state.

## 2. Pre-preservation checklist results (PRES-C01..C12)

| Gate | Requirement | Result |
|---|---|---|
| PRES-C01 | Instrument 1 recorded and R-28 closure completed | PASS (recorded in programme-history prior to execution) |
| PRES-C02 | Repository HEAD and working-tree state recorded | PASS — HEAD `6217047b…`, 247 dirty entries |
| PRES-C03 | Starting XM8 manifest digest verified | PASS — `7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081` |
| PRES-C04 | Starting membership verified as 399 | PASS — 399, status `locked`, version X.M.8 |
| PRES-C05 | All ten re-pin targets independently identified | PASS |
| PRES-C06 | Complete original and resulting digests verified | PASS — 10/10: recomputed working-tree digests equal proposal after-digests; manifest values equal proposal before-digests |
| PRES-C07 | Interim M1..M7-FIX ledger fully reconciled | PASS — all ten rows map to ledger entries (M1-6..M1-10; M2-1+M2-2; M3-1+M3-2/M4 correction; M4-1; M5-2; M5-3; M5-4; M6-1; M7F-1) |
| PRES-C08 | Zero unexplained drift | PASS — hygiene recomputation of nine excluded/stable surfaces byte-identical (structured_consumption `2e010eb1`, parallel_coordinator `59cb23b7`, consensus engine `e0ce4ec9` UNWIRED, assembly_lowering `26187b5d`, scena/ast `3363393a`, ChordLexer `cfc9c0c6`, Chord.g4 `8d3d3ea3`, chord.ebnf `233d4220`, accepted_output_journal `d3f6394a`) |
| PRES-C09 | XM7 exact fixture and fingerprint verified | PASS — flat fixture, 8 fingerprints, exactly ONE mismatch: `effective_ir` pinned `172e202dc751aae42367b3443969375b9d02c55dd71b46042a47f3f7b9aea83b` vs actual `bf5ae09695b9e04babe85588e01bdd641da3e65941a176eded70d7f4fa5d6a68` (independently recomputed via the test's `_project_artifacts` derivation) |
| PRES-C10 | XM7 causal attribution confirmed | PASS — attributed to authorised M2/M3 Effective IR PPRST/alias-carriage changes; all seven other fingerprints unchanged |
| PRES-C11 | No unrelated preservation changes required | PASS (with the §1 exception discovered during validation) |
| PRES-C12 | Recoverable pre-edit snapshot prepared | PASS — `.fugue/state/CHORAIS-MVP-ER/WS6C-XM8-REFREEZE-PRE-EDIT-MANIFEST-COPY-01.json` (digest-verified `7d4c4093…`) and `.fugue/state/CHORAIS-MVP-ER/WS6C-XM7-PRE-EDIT-GOLDEN-FIXTURE-COPY-01.json` (`9f26bc989…`) |

## 3. Executed authorised edits (both within authority)

1. **Ten XM8 re-pins** — executed as targeted per-line replacement of the ten current pin values in the `files` section, keyed on `path + before-digest`. Diff vs pre-edit copy: exactly ten changed lines; historical `rebaseline` entries (including their `"to"` digests) untouched; JSON valid; membership 399; status `locked`. Resulting manifest SHA-256: `1109d3dfa0d32a12638ea85dbd369e0a35ab9fd6f39b45816daedfee59c99d6a`.
2. **XM7 single-field correction** — `effective_ir.fingerprint` in `tests/fixtures/mvp/golden_artifact_fingerprints.json` replaced `172e202dc751aae42367b3443969375b9d02c55dd71b46042a47f3f7b9aea83b` → `bf5ae09695b9e04babe85588e01bdd641da3e65941a176eded70d7f4fa5d6a68`. Diff vs pre-edit copy: exactly one changed line (L26); resulting fixture SHA-256 `77b577ef94c10618543ae875ba038d4854fe2c5e7f13ef626f105d1df483bf7d`.

## 4. Validation results at stop time

| Check | Result |
|---|---|
| XM7 golden validation (`tests/mvp/test_xm7_full_system_validation.py`) | **15 passed, 12 subtests — GREEN** (previously failing fingerprint test now passes) |
| Chord sanity (`.venv/bin/python scripts/chord-sanity tests`) | **175/175 PASS** |
| Manifest integrity | PASS — valid JSON, `locked`, 399 members, X.M.8, ten re-pins present, no stale pin values, rebaseline history intact |
| XM8 lockdown (`tests/mvp/test_xm8_lockdown.py`) | **1 subfailure** — `tests/fixtures/mvp/golden_artifact_fingerprints.json`: manifest pin `9f26bc989…` vs on-disk `77b577ef…` (the §1 gap). All other subtests pass. Pre-edit state was 10 ledger-attributed subfailures; the ten executed re-pins cleared those; the single remaining subfailure is the discovered plan gap, fully explained |

No full unit suite rerun performed (instrument §6 forbids it for preservation-only edits).

## 5. Smallest corrective Authority decision input requested

The Authority is requested to issue one of:

- **(A) RECOMMENDED** — Authorise one additional existing-member XM8 re-pin: `tests/fixtures/mvp/golden_artifact_fingerprints.json` `9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f` → `77b577ef94c10618543ae875ba038d4854fe2c5e7f13ef626f105d1df483bf7d`, as a necessary consequence of the already-authorised XM7 single-field correction. Membership remains 399; no other manifest change. On grant, the Executor will apply the re-pin, verify XM8 lockdown fully green, and complete PRES-D01..D07 and ledger closure.
- **(B)** Reverse the XM7 golden-field correction (restore `172e202d…` from the pre-edit snapshot) and defer the XM7 correction — this would leave the golden fingerprint stale against the accepted implementation baseline and is not recommended.
- **(C)** Other Authority direction.

## 6. Continuing restrictions observed

No behavioural modification; no membership change; no historical record rewritten; no full-suite rerun; no remote push; pre-edit snapshots preserved; interim ledger left open pending preservation completion.
