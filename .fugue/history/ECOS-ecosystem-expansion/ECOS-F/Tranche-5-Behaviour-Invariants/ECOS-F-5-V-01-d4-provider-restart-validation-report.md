# ECOS-F:5:V-01 D-4 — Provider & Restart Validation Report

Work unit ECOS-F:5:V-01. Deliverable D-4: independent challenge to
provider equivalence and SD-1 restart equivalence (VV-4; AC-6, AC-7).
Status: Submitted for Authority Acceptance Determination
(no self-acceptance).

## 1. Provider conformance — independent fresh re-execution

All three certified providers re-run as fresh processes (not reused from
the 5:5 battery):

| Provider | Total | Positive accepted | Negative rejected | Failed |
|---|---|---|---|---|
| filesystem | 401 | 42 | 359 | 0 |
| sqlite | 401 | 42 | 359 | 0 |
| postgres | 401 | 42 | 359 | 0 |

All three: `CONFORMANCE: PASS`.

## 2. Provider equivalence (E2-R1) — re-validated

```
EQUIVALENCE filesystem vs sqlite: PASS — verdict, error class and rule
  identity agree corpus-wide
CROSS-PROVIDER EQUIVALENCE postgres vs 2 baseline(s): PASS
```

## 3. SD-1 restart equivalence — full cycle re-executed independently

A complete fresh cycle was run with **new storage roots**
(`/tmp/lv01-fs`, `/tmp/lv01-s`, `/tmp/lv01-p`) rather than reusing the
5:5 artefacts — the independence point of this review:

- persist phase (fresh process per provider, sqlite root pre-created per
  the known invocation requirement): `PERSIST: complete` ×3;
- verify phase (new OS process per provider, reopening storage written
  by the prior process): `RESTART VALIDATION: PASS` ×3;
- compare phase (further fresh process over the three new reports):

```
filesystem   vs sqlite       AGREE
filesystem   vs postgres     AGREE
sqlite       vs postgres     AGREE
RESTART EQUIVALENCE: PASS
```

The `sqlite -storage` pre-existence requirement (5:5 OBS-5:5-B) was
encountered again and again handled operationally — its fail-closed
behaviour is reproducible, which itself corroborates the observation.

## 4. Determination

Provider equivalence and SD-1 restart equivalence **survive independent
challenge**: reproduced fresh, end-to-end, across all three providers
with no provider excluded.
