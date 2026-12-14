# D5: Golden Fingerprint Corrective Disposition

Commission: AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01
Work Unit B. Executor: Zed. Date: 2026-12-14.
Classification: PROPOSED CORRECTION — nothing implemented; execution requires separate Authority act.

## §1 Required recommendation

**RE-PIN JUSTIFIED.**

Per commission §3: the fingerprint discrepancy is attributable to authorised
language/coordination evolution (ECOS-F-8 gate rename; WS-4 runtime work), the
artefacts are independently validated as correct (D4 §1.5), and the smallest
preservation action is a three-value re-pin of the pin file.

## §2 Verified facts underpinning the disposition (recap)

- Pin file manifest-green (`b87107dc…` on-disk = manifest); failure is in
  three pinned fingerprint values only; all projected scalars match (D4 §1.1–1.2).
- Fingerprint computation is deterministic (`_project_artifacts()` in the dark
  test); pin file is hand-curated (D4 §1.3).
- Bisect attribution: admission pair → `25392108` (ECOS-F-8); `runtime_result`
  → `a3ca5fc0` (WS-4, whose sibling companion was re-baselined but the pin
  missed) (D4 §1.4).

## §3 Exact proposed modification (GF-07, GF-08)

**File: `tests/fixtures/mvp/golden_artifact_fingerprints.json` — three
fingerprint sub-field substitutions, nothing else:**

| Entry | Field | From (pinned) | To (observed at HEAD) |
|---|---|---|---|
| `admission_conformance_report` | `fingerprint` | `6677518a48ed8d8215e79f3fe731bc7e892b414c82afa1081241c5cbf4f27b1c` | `1ae4954005591fa4e259e2b38ae62cec251e60caddbdc346c20522b632d2d201` |
| `admission_replay_log` | `fingerprint` | `fbd796a311398e8200b147f763dec4723339c1df2a56cc0bd2b33966eed1504d` | `3eae3da676e6107d9650c8c358ab98318f10ee12d30acb840e8c4389052a9787` |
| `runtime_result` | `fingerprint` | `9b32b6e228a7d010778a36faa7aabe9fca8657f9c2d730409b21bb58b7b7360f` | `2b27aa1daaef5601451edc6f9569d816534e0894415a7cbeb866b4442de26be4` |

**Constraints:**

1. The "To" values above are **observation records** from this commission's
   investigation runs. At execution time each value SHALL be recomputed from a
   verified deterministic generation run at the then-current HEAD; the
   recomputed value is authoritative. If any recomputed value differs from the
   observation record, execution SHALL stop (§6).
2. No other field, entry, key ordering or file is changed (GF-08).
3. No artefact, generator, test or pipeline code is changed.
4. Prospective post-correction pin-file SHA-256, recorded during investigation:
   `9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f`
   (recompute at execution; treat as a cross-check, not an input).

**Manifest impact:**

- Pin-file entry (`lockdown_manifest.json` L327) re-pins
  `b87107dc…` → the recomputed post-correction digest.
- Manifest **membership is unchanged** (the pin file is already a member; 397
  entries remain 397).
- The suspended six-entry act converts to a **seven-entry** act (six existing
  entries + the pin-file entry). All other act controls (§4–§8 of the
  six-entry act) apply unchanged.

## §4 Attribution integrity

- The fingerprint re-pin is attributed to **ECOS-F-8** (admission pair) and
  **WS-4** (`runtime_result`) — explicitly **not** to the aggregate-strategy
  commission, C-7a, or the fixture-limitations commission.
- The consolidated preservation package therefore carries four distinguishable
  attribution chains:

| Chain | Surfaces | Origin |
|---|---|---|
| A | `runtime_loop.py`, `ir/builder.py`, `ast.py`, `ChordParser.py` | Aggregate-strategy + C-7a correction |
| B | `ir_error.chord`, `validation_error.chord` | D-REQ-1 fixture corrections (fixture-limitations commission) |
| C | `ir_error.json`, `validation_error.json`, `scena_validation_error.chord` (if D3 Option C adopted) | Companion/fixture re-baseline (this commission's Work Unit A recommendation) |
| D | `golden_artifact_fingerprints.json` | ECOS-F-8 / WS-4 fingerprint re-pin (this commission's Work Unit B recommendation) |

No chain may silently absorb another; the execution record must state the
attribution per entry.

## §5 Execution preconditions

1. This commission's D1–D7 recorded and the Authority disposition issued.
2. All six suspended six-entry digests re-verified on-disk at execution time
   (A1 `0b4dacd9…`, A2 `2bf83b42…`, A3 `5dab9f08…`, A4 `9d5ba6c2…`,
   B1 `89c15117…`, B2 `583ab009…`).
3. Pre-edit manifest digest verified = `c29c6aeb…`; membership = 397.
4. Dark pipelines green — including the fingerprint-consuming tests
   (`tests/mvp/test_xm7_full_system_validation.py`) **after** the re-pin.
5. Fastlane admission/replay tests green.
6. `chord-sanity-all` green, both canonical invocations, repeat-stable.
7. Full unit suite green (baseline: 10,262 passed / 12 skipped).
8. Recomputed pin-file digest matches the prospective `9f26bc98…` cross-check
   (or the difference is recorded and explained before proceeding).
9. Lockdown validation executed after the manifest edit and fully green, with
   zero unexplained drift.
10. Recoverable pre-edit manifest copy preserved (per the six-entry act §5).

## §6 Failure / stop conditions

Execution SHALL stop and return to the Authority if:

- Any recomputed fingerprint value differs from its D4 observation record.
- The recomputed pin-file digest differs from the prospective cross-check
  without explanation.
- Any fingerprint other than the three listed requires change (GF-08 breach).
- Any projected scalar that previously matched ceases to match.
- A seventh non-listed manifest entry requires modification.
- Any precondition in §5 fails.
- Any change exceeds the issued authority.

No silent re-pin or automatic correction is permitted (GF-06 carries into
execution).

## §7 GF-01..GF-09 disposition summary

| ID | Requirement | Disposition |
|---|---|---|
| GF-01 | Every failing fingerprint identified | D4 §1.2 |
| GF-02 | Original and current values recorded | D4 §1.2; §3 table repeats the pair |
| GF-03 | Generating procedure verified | D4 §1.3 |
| GF-04 | Historical attribution established | D4 §1.4 |
| GF-05 | Artefact correctness independently validated | D4 §1.5 |
| GF-06 | No automatic fingerprint acceptance | D4 §1.6; §6 carries it into execution |
| GF-07 | Exact proposed modification identified | §3 |
| GF-08 | No unrelated fingerprint changes proposed | §3 constraints 2–3; §6 stop condition |
| GF-09 | Regression and preservation requirements specified | §5 preconditions; D6 §1/§4 |
