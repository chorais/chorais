# XM8 Re-Freeze Review

```text
Commission:     XM8-REFREEZE-REVIEW-01
Register:       Future Concerns & Open Questions Register (FCQR)
Concern:        DA-FC-17 (EX — External Dependency; Priority 0)
Subject:        Deferred XM8 re-freeze event
Executor:       ZED (FM-M7 delegated execution)
Date:           2026-11-25
Mode:           Read-only review — no freeze files modified, no baselines
                updated, no re-freeze performed (commission §8 honoured)
Status:         COMPLETE — READY FOR AUTHORITY DETERMINATION
Next event:     AD-XM8-REFREEZE-01
```

**Boundaries honoured:** this review is assessment-only. The lockdown
manifest, its frozen digest, and every pinned file were left untouched.
The live census was executed read-only (`PYTHONDONTWRITEBYTECODE=1
python -B -m pytest … -p no:cacheprovider`); the only artefacts written
were temporary captures outside the repository (`/tmp`). The Batch-P
re-freeze script (`tests/results/HITL-3/Batch-P/p7-refreeze-script.py`)
was read as recorded evidence, never executed.

---

## 1. Executive Summary

The XM8 freeze estate is **structurally intact**: the lockdown manifest
itself is unchanged since the P7 provenance freeze (2026-10-13) — its
live SHA-256 equals the frozen digest `72586f2b…8c6` recorded across the
governance corpus — and membership remains 403 entries with `version =
X.M.8` and `status = locked` unchanged.

The drift is not in the freeze estate; it is in the pinned tree. The
manifest's expected hashes predate the P7 freeze relative to a tree that
has legitimately advanced through five subsequent programme waves
(ECOS-A..C, ECOS-E, ALPHA-DEMO:1–4, DEMO-AL:1–3, DEMO-AL:5). A live
lockdown census on 2026-11-25 records:

```text
97 subtest failures
 3 passed
312 subtests passed
```

of which **92 files are present-but-drifted** and **5 pinned files have
been deleted from disk** (3 × `x9_enforcement_*`; 2 × RET-1 scena
retirements).

The commission's six-file inventory is confirmed **as the seed record**
— all six files remain drifted and individually dispositioned below —
but the review records a **material variance**: the re-freeze scope has
grown from 6 to 97 paths through later-tranche accumulation, exactly as
the original deferral chain anticipated ("the five WU-3D files +
`builder.py` plus whatever later ECOS tranches legitimately accumulate" —
WU-3E §3.5).

**Recommendation: Outcome A — REFREEZE NOW**, at full-inventory scope
(all 97 paths absorbed), executed under the ratified Batch-P/P7
precedent, as an authority-owned event. Rationale and conditions in §8.

---

## 2. XR-1 — Current Freeze Inventory

| Property | Observed value (2026-11-25) |
|---|---|
| Manifest | `tests/fixtures/mvp/lockdown_manifest.json` |
| Live SHA-256 | `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6` |
| Frozen digest (governance corpus) | `72586f2b…8c6` — **MATCH** |
| Membership | 403 entries (unchanged since P7) |
| Version / status | `X.M.8` / `locked` (unchanged; enforced by passing lockdown subtests) |
| Rebaseline ledger keys | `date, authority, epoch_source, epoch_target, closure_note, m21_closure_note, reconstructed, reconstruction_note, recovery_re_pinned, pruned, x8133_closure_determination, s4_re_pinned, s4_note, m5s3_re_pinned, m5s3_note, p7_re_pinned, p7_freeze_note` |
| Pinned-file drift | 92 present-but-drifted + 5 pinned-deleted = 97 subtest failures |

The manifest-owning file has not drifted since the P7 freeze; every
recorded digest citation in `.fugue/` (ALPHA-01 DECOR, ECOS-A/B DECOR and
closure records, programme inputs, tranche maps) remains accurate *as a
statement about the manifest file*. The discipline is working exactly as
designed: pinned changes break loudly (97 loud failures), nothing was
silenced, membership never expanded.

---

## 3. XR-2 — Original Freeze Baseline

The authoritative baseline is the **P7 HITL-3 Provenance Freeze**
(2026-10-13, tech-lead ruling P-R11, Batch P Work Session 7 Authority):

- Re-pinned all stale M-era entries to the then-accepted tree state;
  membership validated, never expanded (403 entries; all present).
- `version`, `status`, and `locked_surfaces` asserted unchanged; no
  epoch advancement authorised.
- Executed loudly: before-copy (`p7-lockdown-manifest-before-freeze.json`),
  re-pin map, and post-freeze pytest capture preserved under
  `tests/results/HITL-3/Batch-P/`.
- The re-freeze procedure is fully recorded in the evidence artefact
  `p7-refreeze-script.py` — re-pin in place, double-hash stability
  assertions, loud freeze note appended to the manifest `rebaseline`
  ledger. **This is the ratified precedent any new re-freeze act should
  follow.**
- The frozen digest `72586f2b…8c6` dates from this event and is cited as
  an inherited constraint across ALPHA-01, ECOS-A, ECOS-B, and successor
  DECOR/state records (§B5 freeze discipline: pinned changes break
  loudly; authority-owned re-freeze; membership never expanded).

XM8 was green at the HITL-3 closure analysis (2026-10-13: 3 passed +
409 subtests).

---

## 4. XR-3 — Current Drift Inventory (live census, 2026-11-25)

Command: read-only `python -B -m pytest tests/mvp/test_xm8_lockdown.py`.

```text
97 failed · 3 passed · 312 subtests passed (3.87s)
```

### 4.1 Composition

| Class | Count |
|---|---|
| Present, hash-drifted | 92 |
| Pinned but deleted from disk | 5 |
| **Total loud failures** | **97** |

Deleted-pinned: `chorais/execution/x9_enforcement_conformance_report.py`,
`chorais/execution/x9_enforcement_contract.py`,
`chorais/execution/x9_enforcement_runtime.py` (X9 realignment,
DEMO-AL WP-3 era); `chorais/scena/compiled.py`,
`chorais/scena/expanded.py` (RET-1 retirement, ECOS-A era — already
noted in ECOS-D:6).

### 4.2 Attribution (last-touching commit per path)

| Commit | Date | Message | Paths | Wave |
|---|---|---|---|---|
| `994901bf` | 2026-10-15 | "Post HITL" | 1 | Post-HITL-3 docstring path correction (`chord/ir/builder.py`) |
| `91636a6f` | 2026-10-21 | ECOS-A through ECOS-C implementation | 71 | WU-3D convergence + scena family + RET-1 retirements |
| `21f6ef05` | 2026-11-06 | ECOS-E:8:B memory/AI providers | 5 | ECOS-E memory/provider work |
| `f0c99acb` | 2026-11-18 | ECOS-E memory providers / ECOS-F part 1 | 2 | ECOS-E/F continuation |
| `415e85ce` | 2026-11-23 | ALPHA-DEMO implementation delta (congregation, presence, replay) | 1 | ALPHA-DEMO demo plumbing (`cluster_executor.py`) |
| `66e3d0cf` | 2026-11-24 | DEMO-AL:2 completion | 3 | Demo plumbing (`stage_executor.py`, `chord_to_scena.py`, `run_chord.py`) |
| `a212ec26` | 2026-11-24 | X9 enforcement realignment + DEMO-AL WP-3 | 14 (incl. 3 deletions) | DEMO-AL WP-3 |

Every one of the 97 paths is **committed, accepted work from closed
programmes**; the working tree carries no uncommitted drift on any
pinned path (verified against `git status`).

Full per-path attribution preserved at review time in
`/tmp/xm8-attr.txt`; the commit-wave table above is the authoritative
summary for this review.

---

## 5. XR-4 — Historical Deferral Chain

| Step | Record |
|---|---|
| 1 | WU-3E (2026-10-16): XM8 ×6 = Expected Freeze Event; both drift classes classified; **authority ruling received: remediation deferred to a programme-closure concern** (§3.5, verbatim recorded). Scope direction: all six files "plus whatever later ECOS tranches legitimately accumulate" |
| 2 | ECOS debt register §E3: six drifted files; consolidated authority-owned re-freeze recommended (P7 precedent); destination = ECOS programme closure |
| 3 | ECOS programme enters dormancy (ECOS-F:7 closed 2026-11-22) — destination becomes ambiguous |
| 4 | ALPHA-DEMO debt register §A4 (dispositioned 2026-11-22): "no action in :1; re-freeze remains an Expected Freeze Event at ECOS programme closure; authority re-route only if a demo need touches a pinned file" |
| 5 | ALPHA-DEMO:4 review F-5: 4 pinned files gained drift from demo plumbing atop the pre-existing inventory; recorded as OPEN, authority-owned, destination unchanged |
| 6 | DEMO-ALIGNMENT debt register §A3: carried by reference, destination unchanged (ECOS programme-closure re-freeze) |
| 7 | FCQR opening (AD-FCQR-OPEN-01): item inherits as **DA-FC-17** (EX, Stream E) |
| 8 | FCQR-1 prioritisation (AD-FCQR-1-REVIEW-01): DA-FC-17 = **Priority 0** — the sole item where "the authority act itself is the work" |
| 9 | XM8-REFREEZE-REVIEW-01 commissioned → **this review** |

---

## 6. XR-5 — Relationship to B5 Freeze Discipline

§B5 (programme-debt-register; origin ECOS §C5) states: pinned changes
break loudly; re-freeze is authority-owned; membership never expanded.
The live state is **compliant**: the 97 failures are the discipline
functioning, not a breach. No pinned-file change was ever silenced,
no manifest entry was edited outside an authority act, and no membership
change occurred. The deferral itself was explicitly authorised (WU-3E
ruling, 2026-10-16) — this is ratified recorded drift, not unauthorised
mutation.

One B5-adjacent obligation the re-freeze act must carry: **the frozen
digest `72586f2b…8c6` will change** when the manifest is re-pinned. Every
governance record citing the digest (ALPHA-01 DECOR ×2, ECOS-A/B DECOR
and closure records, programme inputs, tranche maps, FCQR records) must
be superseded by the re-freeze authority act via citation, not edited
historically — the act should record the old and new digests together,
mirroring the P7 loud-freeze pattern.

---

## 7. XR-6 — Six-File Drift Ledger (individual determinations)

Source inventory: ALPHA-DEMO §A4 / ECOS §E3 / ALPHA-DEMO:4 F-5 /
DA-FC-17, confirmed against WU-3E §3.2 (the authoritative census) and
the 2026-11-25 live census.

**Count confirmation: 6 = CONFIRMED as the seed inventory** — all six
files remain drifted today, with the hashes below. Variance (later
accumulation to 97) is recorded separately in §8 and does not dilute
any individual determination: no file is omitted, grouped, or made to
inherit another's status.

| # | File | Freeze baseline (manifest) | Current state (live) | Origin of drift | Authority chain | Validation status | Recommendation |
|---|---|---|---|---|---|---|---|
| 1 | `chorais/runtime/admissibility.py` | `d50878ce…` | `ed242a13…` (unchanged since WU-3D) | WU-3D recovery-ladder vocabulary consolidation (`RECOVERY_ACTION_*` + ladder) — authorised change under approved WU-3D scope; manifest predates the work | WU-3D D1 → WU-3E independent validation → ECOS-A closure → FCQR DA-FC-17 | Validated: WU-3D full run (18,696 passed), WU-3E re-verification; hash stable since 2026-10-16 | **FREEZE** |
| 2 | `chorais/runtime/runtime_classes.py` | `6e817d40…` | `9891005a…` (unchanged since WU-3D) | WU-3D spine canonicalisation (`canonical_payload`/`canonical_error` consolidation) — authorised WU-3D scope | Same chain as #1 | Same evidence base; hash stable since WU-3D | **FREEZE** |
| 3 | `chorais/runtime/runtime_loop.py` | `1a10b5e0…` | `ce81f2a1…` | Two-stage: WU-3D modification (live `0b90ccb0…` at WU-3E), then further legitimate change in `a212ec26` (X9 realignment / DEMO-AL WP-3 era) | WU-3D → ECOS closure → DEMO-ALIGNMENT WP-3 execution | Validated by the DEMO-ALIGNMENT validation estate (E-TEST suites; AL5-WP2 391 verification tests on this tree) | **FREEZE** |
| 4 | `chorais/runtime/stage_executor.py` | `0fdf292d…` | `40355060…` | Two-stage: WU-3D modification (live `0d92e08e…` at WU-3E), then ALPHA-DEMO:4 WP3 memory-output binding-spec work via `66e3d0cf` | WU-3D → ALPHA-DEMO:4 (accepted, AD review) → DEMO-AL:2 completion commit | Validated: ALPHA-DEMO:4 regression (747 passes incl. memory-output evidence `AC5_memory_outputs.json`); AL5 journeys | **FREEZE** |
| 5 | `chorais/runtime/transition_router.py` | `6d6b2bff…` | `dbb6bda9…` (unchanged since WU-3D) | WU-3D modification — authorised scope | Same chain as #1 | Same evidence base; hash stable since WU-3D | **FREEZE** |
| 6 | `chord/ir/builder.py` | `0dcbd198…` | `55d51be5…` (unchanged since `994901bf`) | Pre-existing post-HITL-3 commit drift (`994901bf`, 2026-10-15 13:27): **one-line docstring path correction** (contract pointer moved to `.fugue/history/…`); zero behavioural content; not WU-3D's | WU-3E §3.3 archaeology → ECOS §E3 → FCQR DA-FC-17 | Validated: WU-3E git archaeology (diff = 1 line, docstring only); XM8 was green one day earlier | **FREEZE** |

**XR-6 distribution: FREEZE 6 · DEFER 0 · EXCLUDE 0 · REQUIRE REVIEW 0.**

---

## 8. Variance From Count = 6 (explicit)

The commission requires count confirmation or explicit variance. The
review determines:

```text
Six-file seed inventory: CONFIRMED (all six still drifted, ledgered above)
Current re-freeze scope: 97 paths (92 drifted + 5 deleted-pinned)
Variance: +91 paths vs the seed record
```

The variance is **recorded, attributed, and legitimate** — it is the
"later-tranche accumulation" the original deferral ruling explicitly
anticipated (WU-3E §3.5; ECOS §E3). It decomposes into four committed,
accepted waves:

| Family | Paths | Provenance of acceptance |
|---|---|---|
| WU-3D / scena / RET-1 (ECOS-A..C) | 71 | ECOS-A convergence validation; closure records; `91636a6f` |
| ECOS-E/F memory & providers | 7 | ECOS-E execution commits `21f6ef05`, `f0c99acb` (ECOS programme later dormant — commit-provenance stands) |
| ALPHA-DEMO / DEMO-AL demo plumbing & goldens | 17 | ALPHA-DEMO:4 acceptance; DEMO-ALIGNMENT AL5-WP1/WP2 acceptance (391 verification tests); `415e85ce`, `66e3d0cf`, `a212ec26` |
| Post-HITL docstring correction | 1 | WU-3E §3.3 archaeology; `994901bf` |

Corrections recorded against predecessor records (truthfulness):

- ALPHA-DEMO:4 F-5 listed `chorais/cli/main.py` as a pinned drifted
  file; the manifest shows `chorais/cli/main.py` is **not pinned** and
  it does not appear in the live failure census. F-5's drift-delta
  finding stands for the other three files; this row should be
  superseded by the re-freeze act's scope list.
- ALPHA-DEMO:4 §3.3 recorded "89 subfailures" (2026-11-22); the live
  census now shows 97 — the delta is the DEMO-AL:3/AL:5-era X9
  realignment and WP-3 wave (`a212ec26`). The inventory is still
  growing slowly with accepted work; deferral compounds scope.

---

## 9. Establishing Concerns Review (Q-4)

Why the re-freeze was deferred, and whether those reasons still hold:

| Original reason (WU-3E, 2026-10-16) | Status today |
|---|---|
| ECOS-A convergence mid-flight; more pinned accumulation expected | **Resolved** — ECOS tranches closed; programme dormant |
| Destination = ECOS programme closure; tranche-level refreeze prohibited | **Resolved** — ECOS, ALPHA-DEMO, DEMO-ALIGNMENT all COMPLETE · CLOSED · HISTORICAL; the closure-window destination has arrived via FCQR routing |
| Mid-programme re-freeze would multiply digest churn | **Resolved** — no active tranches remain; the current tree is the terminal validated estate (ALPHA READINESS = READY) |
| Scope not yet final | **Resolved** — inventory enumerated and attributed (97 paths, 4 waves) |

**All establishing concerns are addressed.** The deferral chain has run
to its own recorded destination (programme closure) and the successor
governance vehicle (FCQR) now owns the event. Deferring again would
serve no recorded purpose and would continue compounding scope as
future work lands.

---

## 10. Risk Assessment (Q-6)

Risks if the re-freeze does **not** occur:

| Risk | Assessment |
|---|---|
| Continuous suite noise — every full-suite run carries 97 loud failures, masking genuine regressions | **Active and compounding** — the Expected-Freeze-Event baseline has grown 6 → 77 → 89 → 97 across the programme arc; signal-to-noise degrades further with each accepted change |
| Scope drift — the re-freeze scope list must be regenerated each time it is deferred; regeneration is itself error-prone | **Active** — this review already had to reconcile a count variance (6 → 97) and one record correction (F-5 `main.py`) |
| Digest-record divergence — governance records cite `72586f2b…8c6`; the longer the estate runs ahead of the manifest, the more the "frozen" state diverges from the demonstrated state | **Bounded but growing** — citation-based correction remains possible at any time, but the reconciliation surface grows |
| Deleted-pinned files (5) — the manifest references files that no longer exist; any future membership validation that assumes presence will hard-fail | **Structural** — cannot self-heal; only a re-freeze (re-pin with membership validation, P7 precedent) or an explicit authority exclusion can resolve it |
| Risk of NOT deferring | Low — the estate is terminal-state validated; the tree is committed and stable; the P7 procedure is fully recorded and was executed successfully once before |

No risk of deferral is offset by any remaining benefit: the original
deferral protected in-flight programmes that no longer exist.

---

## 11. Decision Matrix (Q-7)

| Outcome | Conditions (per commission §7) | Assessment |
|---|---|---|
| **A — REFREEZE NOW** | Drift understood · drift intended · validation sufficient | **MET.** Drift fully attributed (§4.2, §8); all 97 paths are committed, accepted work from closed programmes; the drift-bearing tree is the terminal validated estate (WU-3D full run; ALPHA-DEMO:4 747 regression passes; AL5-WP2 391 verification tests; ALPHA READINESS = READY) |
| B — PARTIAL REFREEZE | Some drift accepted, some excluded, further review needed | Not indicated: no path failed attribution; no path lacks acceptance provenance; no path requires pre-freeze review beyond what this review supplies. The five deleted-pinned files resolve naturally under the P7 procedure (re-pin validates presence — the act must either exclude them explicitly or the re-pin scope list must handle deletion explicitly; this is a procedural detail for the act, not an evidence gap) |
| C — DEFER AGAIN | Evidence insufficient or material uncertainty | Not met: evidence is complete; the original deferral reasons are all resolved (§9) |

---

## 12. Review Answers (Q-1 … Q-7)

| Q | Question | Determination |
|---|---|---|
| Q-1 | Current XM8 freeze state? | Manifest intact and digest-matched (`72586f2b…8c6`); 403 membership; `X.M.8`/`locked` unchanged; pinned tree drifted 97 paths loud |
| Q-2 | Which files are recognised as drifted? | 97 paths: 92 hash-drifted + 5 deleted-pinned; four committed waves (§4.2, §8); six-file seed ledgered individually (§7) |
| Q-3 | Why was the re-freeze deferred? | Authority ruling 2026-10-16 (WU-3E §3.5): programme-closure concern; mid-flight programmes, expected further accumulation, digest-churn economy (§5, §9) |
| Q-4 | Have the establishing concerns been addressed? | **YES** — all four deferral reasons resolved; destination arrived; FCQR owns the event |
| Q-5 | What would be frozen today? | The full 403-entry membership re-pinned to the current accepted tree state per the P7 precedent — absorbing all 97 loud failures — with the five deleted-pinned entries handled explicitly by the act |
| Q-6 | Risks if the re-freeze does NOT occur? | Compounding suite noise, scope-regeneration burden, growing digest divergence, structural deleted-pinned failure — with no offsetting benefit (§10) |
| Q-7 | Is the estate ready for re-freeze? | **YES — Outcome A (REFREEZE NOW)** at full-inventory scope, under the ratified P7 procedure, as an authority-owned act |

---

## 13. Recommended Action

```text
RECOMMENDED OUTCOME: A — REFREEZE NOW

Scope:   full membership (403 entries) re-pinned to the current
         accepted tree state, absorbing all 97 loud failures
         (92 drifted + 5 deleted-pinned, the latter handled
         explicitly — exclude-with-record or re-pin-absent per
         the act's choice)
Method:  the ratified P7 precedent (p7-refreeze-script.py pattern):
         membership validated never expanded; version/status/
         locked_surfaces unchanged; no epoch advancement;
         before-copy + re-pin map + post-freeze validation captured;
         loud freeze note appended to the manifest rebaseline ledger
Authority: AD-XM8-REFREEZE-01 (the act itself is the work)
Digest:  the act must record old digest 72586f2b…8c6 and the new
         digest together, and direct citation-based supersession of
         the digest across the governance corpus (never historical
         edits)
Corrections to carry: ALPHA-DEMO:4 F-5's chorais/cli/main.py row
         (not pinned) superseded by the act's scope list
```

The re-freeze must **not** be executed by the executor: it remains an
Authority act (commission §8; §B5). This review supplies the complete
evidence basis for that act.

---

## 14. Provenance

| Evidence | Source |
|---|---|
| Manifest digest + membership + rebaseline ledger | `tests/fixtures/mvp/lockdown_manifest.json` (read-only inspection, 2026-11-25) |
| Live drift census | `python -B -m pytest tests/mvp/test_xm8_lockdown.py` (read-only, 2026-11-25): 97F/3P/312 subtests |
| Per-path last-commit attribution | `git --no-pager log -1` over the 97 paths (2026-11-25) |
| Six-file census + expected hashes | WU-3E §3.2 (2026-10-16) cross-checked against live hashes |
| `builder.py` archaeology | WU-3E §3.3; `git show bfe0ff37/994901bf` |
| P7 re-freeze precedent | `tests/results/HITL-3/Batch-P/p7-refreeze-script.py`; `p7-lockdown-manifest-before/after-freeze.json`; `p7-xm8-before/post-freeze-pytest.txt` |
| Deferral chain | WU-3E §3.5; ECOS `programme-debt-register.md` §E3; ALPHA-DEMO `programme-debt-register.md` §A4; ALPHA-DEMO-4-REVIEW.md F-5; DEMO-ALIGNMENT `programme-debt-register.md` §A3; AD-FCQR-OPEN-01; AD-FCQR-1-REVIEW-01 |
| Freeze discipline | `programme-debt-register.md` §B5 (origin ECOS §C5); digest citations across ALPHA-01 / ECOS-A / ECOS-B DECOR and closure records |
| Validation of the drift-bearing tree | WU-3D full run; ALPHA-DEMO:4 review §3.3; AL5-WP2 evidence (391 verification tests); AD-AL5-WP2-REVIEW-01 (ALPHA READINESS = READY) |
| Stale-pin handling precedent | ECOS-D-6-XM8-S7-STALE-PIN-HANDLING.md |

---

*Filed: FCQR concern DA-FC-17 · XM8-REFREEZE-REVIEW-01 · 2026-11-25.
Read-only review — no freeze file, baseline, or digest was modified.
Status COMPLETE.*

**NEXT AUTHORITY EVENT:** AD-XM8-REFREEZE-01

---
END OF REVIEW
