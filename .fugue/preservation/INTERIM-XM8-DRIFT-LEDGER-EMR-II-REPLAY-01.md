# INTERIM-XM8-DRIFT-LEDGER-EMR-II-REPLAY-01

Interim XM8 drift ledger for the EMR-II-A same-process journal-backed replay
implementation.

Governing instruments:

- AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-READ-SIDE-REPLAY-IMPLEMENTATION-01 (§10)
- AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-A-IMPLEMENTATION-CONTINUATION-01 (§5)

Accepted XM8 manifest baseline (pre-EMR-II-A):

- File: `tests/fixtures/mvp/lockdown_manifest.json`
- SHA-256: `7c3451c53d6fbb05bf636b3771d91e98583a2e229f374693022241393ec65035`
- Membership: 398

Attribution rules:

- Every row below is an AUTHORISED drift entry under the narrow EMR-II-A
  certified-surface exception (commission §3).
- No other pinned-file drift is expected. Unexplained drift triggers an
  immediate stop and Authority return.
- The XM8 lockdown suite will report exactly two ledgered subfailures
  (EMRII-A-1 and EMRII-A-2) until the separately authorised re-freeze is
  executed. No manifest modification is authorised by this ledger.

Repository HEAD at drift creation: `6217047b1753cb224bf1e887cace9e41903f4dbe`.

## Drift rows

| Ledger ID | File | Pre-change digest (commission §3 pin) | Post-change digest (verified) | Attribution | Authorising surface |
| --- | --- | --- | --- | --- | --- |
| EMRII-A-1 | `chorais/runtime/replay_contract.py` | `0903ab4602a4112ad00f9fc25229e94133427a813616fd05abfbd3136bee0010` | `cf42c3856e2bcea32637cbb7c75f2e4bc06d069523d95ff8edada69c71d2332d` | EMR-II-A carriage types, TYPE_CHECKING journal import, JOURNAL_REUSE_FAILURE enum member | replay_contract.py — additive optional journal carriage and strictly necessary compatible failure representation |
| EMRII-A-2 | `chorais/runtime/replay_harness.py` | `c9d33b09e785439ebfc5757d715577a611fc2ebbb3f2405bac8a116fdfed1e09` | `21e5a3afdabd95c6790bd0dad678463ec7b85f0a5b87c00a2006ba534d399d05` | EMR-II-A post-admissibility journal consumption, reuse provenance, explicit failure exits | replay_harness.py — post-admissibility journal consumption and reuse provenance |

Verification notes:

- Pre-change digests were recomputed and matched the commission §3 pins before
  any edit was applied.
- Post-change digests were recomputed after the final edit pass (including the
  missing `OperationalEvent` import correction in `replay_harness.py`) and
  after the EMJ-W12 clause-(c) test amendment (test-side only; test file is
  additive and not XM8-pinned).
- No other pinned file was modified. The new EMR-II test file
  `tests/unit/test_emr_replay_reuse.py` and this ledger are additive and
  outside the pinned population.

## Prepared re-freeze request (NOT EXECUTED)

The following single-entry re-pair is PREPARED and RECOMMENDED for a separate
Authority instrument. It has NOT been executed; the manifest remains at the
accepted baseline digest until separate authorisation.

| File | Current pinned digest | Proposed resulting digest |
| --- | --- | --- |
| `chorais/runtime/replay_contract.py` | `0903ab4602a4112ad00f9fc25229e94133427a813616fd05abfbd3136bee0010` | `cf42c3856e2bcea32637cbb7c75f2e4bc06d069523d95ff8edada69c71d2332d` |
| `chorais/runtime/replay_harness.py` | `c9d33b09e785439ebfc5757d715577a611fc2ebbb3f2405bac8a116fdfed1e09` | `21e5a3afdabd95c6790bd0dad678463ec7b85f0a5b87c00a2006ba534d399d05` |

Proposed instrument name:
`AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-A-XM8-REFREEZE-01` — two-entry digest
re-pin, membership unchanged at 398, all other manifest entries preserved,
post-edit XM8 lockdown to zero failures, ledger rows EMRII-A-1 and EMRII-A-2
reconciled on execution.

## Reconciliation (EXECUTED) — additive note

The two-entry re-pin above was EXECUTED under
AUTHORITY-CHORAIS-MVP-ER-01-EMR-IIA-ACCEPTANCE-PRESERVATION-AND-FINAL-CLOSURE-READINESS-01
(§5), which authorises exactly these two re-pins (§5.1).

Execution evidence (Phase CL-1, recorded by Zed):

- Pre-edit manifest copy preserved at
  `.fugue/state/CHORAIS-MVP-ER/EMRII-A-XM8-REFREEZE-PRE-EDIT-MANIFEST-COPY-01.json`
  (SHA-256 `7c3451c53d6fbb05bf636b3771d91e98583a2e229f374693022241393ec65035`,
  identical to the accepted starting manifest).
- Pre-edit XM8 lockdown baseline: 3 passed / 402 subtests, exactly 2
  subfailures = ledger rows EMRII-A-1 and EMRII-A-2 (zero unexplained drift).
- Manifest diff against the pre-edit copy: EXACTLY two lines
  (lines 168–169), being the two authorised digest replacements. No other
  entry, key or byte changed; membership verified 398 after edit.
- Resulting manifest SHA-256:
  `e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b`.
- Post-edit XM8 lockdown: **3 passed / 404 subtests, ZERO failures — fully
  green.**
- Ledger rows EMRII-A-1 and EMRII-A-2 are hereby RECONCILED AND CLOSED:
  the interim drift they recorded is now the accepted frozen baseline. This
  ledger is complete; no further interim rows are expected for EMR-II-A.
