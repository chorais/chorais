# PRESERVATION_MANIFEST — ECOS-F:15 State Evidence

**Produced under:** AUTHORITY-ECOS-F-15-TRANCHE-CLOSURE-02 (§2 Commission),
executing `fugue-tranche-closure` v1.1 Phase 2 (State Evidence
Preservation).
**Produced:** 2026-12-09
**Executor:** Fugue closure run (recording act only; no evidence modified)

## 1. Purpose

Verbatim preservation of ECOS-F:15's operational state evidence prior to
state retirement (closure Phase 13). These copies are immutable
historical tranche records; the live `.fugue/state/ecos/` artefacts are
retired after closure authority.

## 2. Preserved Files (byte-exact copies, verified)

Source of record: `.fugue/state/ecos/` at capture time 2026-12-09.

| File | SHA-256 | Lines |
|---|---|---|
| `active-tranche.md` | `4e417b7eefd4270673e2c9803b24bd48e3c2b0c3434969ceaca5ebe6a2e17898` | 3341 |
| `initial-decor.md` | `846a052365a5f6ee44c7f0cabafbec86bcb41123d6bb390956dce8e97cd04c0c` | 133 |
| `startup-report.md` | `3fa571c46db72ab385cdf5bb8dea139d430b2a4f17da8938bc5931ea29b90d00` | 136 |
| `tranche-decor.md` | `5afc81e69af937824e9e8777a88ae3bf516a54ca6a643ab0aaec537bb1c59c1d` | 260 |
| `tranche-open-report.md` | `73b47ffc9fc0fd4eb03faeca6eaadbd613fca15fc9909ec6067d3295698cefc1` | 182 |
| `tranche-map.md` | `244177df0f50bd8e32b846c126730e7cfa3d26bd3075c50cc5dbc6ab89dd24c8` | 11888 |
| `prior-tranche.md` | `d2c85072396e80427e8e18813fc05c9814184dd6d56ed0021c1cd54a7826ebb5` | 95 |

**`tranche-map.md` note:** the map is programme continuity state and
remains live across the tranche boundary; this copy is the F:15-era
snapshot of record. The live file continues to receive closure/opening
entries (append-only, never deletion).

**`prior-tranche.md` note:** the copy preserved here is the F:14-era
prior-tranche content (95 lines) as it stood during F:15's lifecycle. It
is preserved as F:15 entry-condition evidence; the F:15 successor
`prior-tranche.md` is generated separately in Phase 13.

## 3. `tranche-reconcile-report.md` — Absence Disclosure

`tranche-reconcile-report.md` **does not exist** and therefore could not
be preserved. Lifecycle deviation of record: ECOS-F:15 never executed
the `fugue-reconcile` skill as a distinct process; reconciliation was
performed and accepted through the Authority act
AUTHORITY-ECOS-F-15-LRV-RECONCILIATION-01 (captured verbatim in
`../reconciliation-record.md`). Reconciliation evidence of record is the
authority act, not an executor report. This absence is a documented
deviation, not a closure blocker (the closure input contract's
reconciliation-evidence requirement is satisfied by the accepted
authority reconciliation act under the recording-compilation precedent).

## 4. Regeneration Disclosure — `initial-decor.md` / `startup-report.md`

Both `initial-decor.md` and `startup-report.md` were **regenerated on
2026-12-09 during this closure session** (post-dating the preservation
commit). The live working-state copies had been refreshed as part of
state hygiene before closure. Disclosure of record:

- The copies preserved in this directory (§2) are the **regenerated**
  versions — byte-exact with the live files at capture time.
- The **pre-closure-era variants of record** — byte-exact extractions
  from the preservation commit `16011025cf005a6de60b2965513cca634c654152`
  (AUTHORITY-ECOS-F-15-PRESERVATION-01) — are preserved in
  `pre-closure-era/`:

| File | SHA-256 (pre-closure-era) |
|---|---|
| `pre-closure-era/initial-decor.md` | `220aae1bab516de6bd8d661368b70336e79c9e32419d0898337a00e07fab040c` |
| `pre-closure-era/startup-report.md` | `860353fa20adc4874418aa310e856d1e1f818e0550c3c3da65c17f02f8500b74` |

Both variants differ from the regenerated versions (verified by
byte-comparison at capture time). Neither is fabricated; both are
recorded. Where the two variants differ, the pre-closure-era extraction
is the version contemporaneous with the accepted lifecycle evidence, and
the regenerated copy is the version preserved as closure-entry state.
No governance conclusion depends on the difference; the disclosure is
made for evidence integrity.

## 5. Preservation Boundary (of record)

- Preservation commit (chorais): `16011025cf005a6de60b2965513cca634c654152`
- Preservation commit (lattice): `c071e980301bc976b4f409ac5c6687bd75deff5f`
- Authorised by: AUTHORITY-ECOS-F-15-PRESERVATION-01
- Working trees at preservation: clean (recorded §250)
- This manifest and its state/ directory are closure-executor metadata,
  produced under AUTHORITY-ECOS-F-15-TRANCHE-CLOSURE-02; they are not
  part of the preservation-commit evidence set.
