# ECOS-F:11:4 — D-2: Evidence Catalogue

> Work unit: ECOS-F:11:4 — Repository Capability Verification.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11.
> Executed 2026-12-01 against lattice commit `56e0536`
> (`56e053637956bdec57cf385d76710d8fadd25383`), tree clean,
> Register Revision 14.

## 1. Gate-Lineage Evidence (EV-11-O)

| Gate | Command | Result |
|---|---|---|
| Build | `go build ./...` | PASS |
| Vet | `go vet ./...` | PASS |
| Full test suite (uncached) | `go test ./... -count=1` | PASS — 30 packages `ok`, 0 failures |
| REGENERATION GATE | `go run ./cmd/registergen -verify` | PASS (empty diff) |
| BEHAVIOURAL CORPUS GATE | `go run ./cmd/behaviourgen -verify` | PASS (empty diff, 0 orphans) |
| CERTIFICATION | `go run ./cmd/certify` | PASS |

Repository-relevant packages in the uncached suite: `internal/repository`
(11.067s), `internal/store` + `internal/store/fs` + `internal/store/sqlite`
+ `internal/store/postgres` (postgres leg executed live, 7.336s),
`internal/certify`, `internal/behaviour`, `internal/behaviourgen`,
`internal/registergen`, `internal/restart`, `tests` — all `ok`.

## 2. Golden Evidence (EV-11-B)

Repository-layer test inventory (`internal/repository`, 16 tests — all
PASS, uncached):

- `TestRepositoryCorpus` — the generated fixture corpus, executed per
  scenario on **filesystem, sqlite and postgres** (live).
- `TestUpdateSupersessionChain` · `TestUpdateRefusals` ·
  `TestUpdateTerminalRefusal` — VT-11-1.
- `TestRetireTombstoneModel` · `TestRetireRefusals` — VT-11-2.
- `TestGeneralEnumeration` — VT-11-3.
- `TestPagination` · `TestPaginationScopeRefusals` — VT-11-4.
- `TestRepositoryIndex` — VT-11-5.
- `TestRegistryModeGates` · `TestNewRefusesInventedRegisterRevision` ·
  `TestLayerRegistryModeDeclaration` — VT-11-6.
- `TestCrossProviderEstateEquivalence` (fs/sqlite/postgres) — VT-11-7.
- `TestReadPathConflictDetection` — F11-UPS-CONFLICT / F11-DEL-CONFLICT
  read-path defence (INV-11-1/INV-11-3 protection against out-of-band
  writes).
- `TestLayerCapabilityDeclaration` · `TestLayerRegistryModeDeclaration`
  — capability-declaration posture (CR-8 additive; AD-11-3-R4).

Positive corpus scenarios (12): `rep-pos-persist`, `rep-pos-update-chain`,
`rep-pos-update-chain-tip`, `rep-pos-update-independent`,
`rep-pos-retire-tombstone`, `rep-pos-retire-identity`,
`rep-pos-retire-second-chain`, `rep-pos-enumerate-multi-class`,
`rep-pos-enumerate-empty`, `rep-pos-page-walk`, `rep-pos-index-consume`,
`rep-pos-registry-admit` — each PASS on all three providers.

Fixture corpus estate: `tests/fixtures/repository/` — 48 files
(18 documents, 12 positive + 17 dark fail-closed scenarios,
Register-14-pinned manifest, `index.yaml`).

## 3. Dark Evidence (EV-11-X)

17 dark scenarios, each executed on all three providers — 68/68 PASS
(17 scenarios × parent + 3 providers):

`rep-dark-update-unbound` · `rep-dark-update-competing` ·
`rep-dark-update-absent-predecessor` · `rep-dark-update-terminal` ·
`rep-dark-update-carrier` · `rep-dark-persist-carrier` ·
`rep-dark-retire-unmarked` · `rep-dark-retire-malformed` ·
`rep-dark-retire-absent-target` · `rep-dark-retire-terminal-identity` ·
`rep-dark-registry-stale-revision` · `rep-dark-registry-unknown-class` ·
`rep-dark-lens-update` · `rep-dark-page-size-zero` ·
`rep-dark-page-size-over-bound` · `rep-dark-page-cursor-malformed` ·
`rep-dark-index-divergence`.

Every scenario asserted fail-closed with the declared ET class and
F11-* rule identity (corpus runner RE-3 posture: `expectET1(rule)` /
`expectET2` against the fixture's declared `Expect`). Typing coverage
includes: F11-UPS-BINDING (ET-2, unbound update incl. the FA-LENS
surface), F11-UPS-CLASS (defence-in-depth), F11-UPS-COMPETING,
F11-UPS-CONFLICT, F11-DEL-BINDING, F11-DEL-CARRIER, F11-DEL-TERMINAL,
F11-DEL-CONFLICT, F11-IDX-DIVERGENCE, F11-PAG-CURSOR, F11-PAG-SIZE,
F11-PAG-SCOPE, F11-RM-REVISION, F11-RM-CLASS.

## 4. Integration Evidence (EV-11-I)

- **Cross-provider estate equivalence** (INV-11-7): identical document
  sequences admitted on fs/sqlite/postgres; estate digests compared and
  asserted equal (`TestCrossProviderEstateEquivalence` — PASS on all
  three providers, postgres live).
- **Full-chain scenarios**: admit → update → retire → enumerate →
  paginate → index consumed by the corpus scenarios in sequence.
- **Restart-chain discharge (RC-11-1..3)**: consumed **by recorded
  reference** — discharged by actual execution at realisation
  (AD-11-3-R1, ECOS-F-11-3-d5): separate-OS-process persist+verify per
  provider, all RESTART VALIDATION PASS; compare phase RESTART
  EQUIVALENCE PASS. Report digests (SHA-256): fs
  `932dc055ce1a4f2f479927eeaa17a287206e12f99fb35c38403557adb063fb1e`;
  sqlite `7bd83d4ba74b00c89e14298ce73e860ded1102beb12142f9972bfc1480f222ca`;
  postgres `33cad284f2b19bcd2ebbf1b078961cc6aca54afac20a9cd1e18cf4b529ae7b1b`;
  cross-provider
  `ca0a95fafde0005725b7975b2ca4cedc8ac79abe3bfb36a1d95cfef0b18e73c9`.
  No Store-semantics change has occurred since discharge (tree clean at
  the realisation commit `56e0536`); the RC-11-1 re-trigger condition is
  unmet, so no re-execution was required.

## 5. Operational Evidence (EV-11-O)

- Gate lineage (§1) — register-truth inspection lineage (CP4-C8
  extension posture) executed clean at Revision 14.
- **Non-assessment structural posture**: the realised repository layer
  (`internal/repository`) emits **no** operational records — no audit,
  telemetry or observability output surface exists; all operations
  return typed values/errors only. AUP-5/INV-11-10 hold by structural
  absence (see D-3 VT-11-8 disposition and finding VF-V-1).

## 6. Evidence-Class Separation

All artefacts of this work unit are verification-plane records.
Nothing in this estate merges into a certification estate (PB-11
precedent; VO-11-10). The realised estate was not modified: tree clean
at `56e0536` before and after all gate executions.
