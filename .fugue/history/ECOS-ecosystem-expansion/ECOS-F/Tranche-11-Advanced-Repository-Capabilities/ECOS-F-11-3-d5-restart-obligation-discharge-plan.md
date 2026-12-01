# ECOS-F-11-3-d5-restart-obligation-discharge-plan.md

> Work unit: ECOS-F:11:3 — Repository Capability Realisation, executed under **AUTHORITY-ECOS-F-11-3-COMMISSION-01** (EFFECTUAL UPON ISSUE).
> Status: realisation. PROVISIONAL pending AUTHORITY-ECOS-F-11-3-REVIEW-01.

## 1. Obligation

RC-11-1 .. RC-11-3 (ratified at AUTHORITY-ECOS-F-11-2-REVIEW-01, AD-11-2-R3): every Store-semantics change requires restart-chain re-execution. Restart-chain re-execution is required and never assumed. This realisation changed Store semantics (capability declarations — RG-5), so the obligation was triggered.

## 2. Discharge Plan

- The change (capability declaration fields and their provider values) affects what a process declares after start; restart re-execution verifies that a fresh process, with no shared memory of the pre-change state, sees the same contract surface and can persist/retrieve the full certified corpus with byte-identity and contract validity.
- Discharge via the established `cmd/restartcheck` three-phase protocol: `persist` phase in one OS process, `verify` phase in a separate OS process reading only the manifest artefact, per provider; then a `compare` phase over the three reports.

## 3. Actual Discharge Record

Executed 2026-12-01, after all edits and before commit, on the realised tree (identical content to commit `56e0536`):

| Leg | Persist phase | Verify phase | Result |
|---|---|---|---|
| filesystem | separate OS process → manifest `/tmp/f11-restart/fs/manifest.yaml` | separate OS process → report `/tmp/f11-restart/fs-report.yaml` | RESTART VALIDATION: PASS — all corpus records exist, retrieve, byte-identical, sha256-match, contract-valid |
| sqlite | separate OS process → manifest `/tmp/f11-restart/sqlite/manifest.yaml` | separate OS process → report `/tmp/f11-restart/sqlite-report.yaml` | RESTART VALIDATION: PASS (same criteria) |
| postgres | separate OS process → manifest `/tmp/f11-restart/pg-manifest.yaml` | separate OS process → report `/tmp/f11-restart/pg-report.yaml` | RESTART VALIDATION: PASS (same criteria) |

Compare phase (fourth OS process):

```
filesystem   vs sqlite       AGREE — after-restart verdict, classification and rule identity agree across providers
filesystem   vs postgres     AGREE
sqlite       vs postgres     AGREE
RESTART EQUIVALENCE: PASS
```

Cross-provider report: `/tmp/f11-restart/cross-report.yaml`.

Evidence digests (SHA-256, recorded for traceability; reports retained as artefacts of discharge):

- filesystem report: `932dc055ce1a4f2f479927eeaa17a287206e12f99fb35c38403557adb063fb1e`
- sqlite report: `7bd83d4ba74b00c89e14298ce73e860ded1102beb12142f9972bfc1480f222ca`
- postgres report: `33cad284f2b19bcd2ebbf1b078961cc6aca54afac20a9cd1e18cf4b529ae7b1b`
- cross-provider report: `ca0a95fafde0005725b7975b2ca4cedc8ac79abe3bfb36a1d95cfef0b18e73c9`

## 4. Disposition

Obligation DISCHARGED by actual execution. Every Store-semantics change in this realisation is covered: the capability declarations were the only Store-semantics change, and the chain was re-run after them. No further Store-semantics change occurred before commit. If the Authority or review requires re-execution after any subsequent change, the obligation re-triggers under RC-11-1.
