# ECOS-F-11-3-d2-implementation-delta-map.md

> Work unit: ECOS-F:11:3 — Repository Capability Realisation, executed under **AUTHORITY-ECOS-F-11-3-COMMISSION-01** (EFFECTUAL UPON ISSUE).
> Status: realisation. PROVISIONAL pending AUTHORITY-ECOS-F-11-3-REVIEW-01.

## 1. Delta Summary

Realisation delivered as a single commit in the lattice repository:

- Commit: `56e053637956bdec57cf385d76710d8fadd25383` — "ECOS-F-11 repository capability realisation"
- 60 files changed, 3,706 insertions, 0 deletions of pre-existing lines (additive realisation; no ratified code or fixture was removed or rewritten).

## 2. Modified Files (CR-8 additive Store-seam extension)

| File | Change |
|---|---|
| `internal/store/store.go` | Added `SupportsGeneralEnumeration`, `SupportsRepositoryIndex`, `SupportsRegistryMode` to the `Capabilities` struct, with doc comments declaring them provider capability declarations (truth statements about a provider, not entitlements). No existing field, interface method or behaviour was altered. |
| `internal/store/fs/fs.go` | Filesystem provider declares `SupportsGeneralEnumeration: true`, `SupportsRepositoryIndex: false`, `SupportsRegistryMode: false`. |
| `internal/store/sqlite/sqlite.go` | SQLite provider: `GeneralEnumeration: true`, `RepositoryIndex: false`, `RegistryMode: false`. |
| `internal/store/postgres/postgres.go` | PostgreSQL provider: `GeneralEnumeration: true`, `RepositoryIndex: false`, `RegistryMode: false`. |

Capability-declaration interpretation (recorded for Authority review): General Enumeration is declared composable at provider level because it composes provider `Enumerate` surfaces; repository index and registry mode are declared provider-level `false` because they are realised at the repository layer, which re-declares them `true` for the composed surface. See D-3 §9.

## 3. New Package: `internal/repository`

| File | Content |
|---|---|
| `layer.go` | Package documentation (SSI-1 layering, OC-0 exhaustive-surface posture, AUP-8, RM-9 rule labelling, marker convention lineage AQ-1/INV-8-8, completion ≠ M-11); rule constants `F11-RM-REVISION`, `F11-RM-CLASS`, `F11-UPS-BINDING`, `F11-UPS-CLASS`, `F11-UPS-COMPETING`, `F11-UPS-CONFLICT`, `F11-DEL-CARRIER`, `F11-DEL-BINDING`, `F11-DEL-TERMINAL`, `F11-DEL-CONFLICT`, `F11-IDX-DIVERGENCE`, `F11-PAG-CURSOR`, `F11-PAG-SIZE`, `F11-PAG-SCOPE`; marker/metadata field constants; `DefaultMaxPageSize = 256`; `Option`/`WithRegistryMode`/`WithMaxPageSize`; `New` (RM-3 refusal of non-positive register revision); `Store` exposure; `Capabilities` (composed-surface re-declaration); `Posture` (RM-11); `Persist` (registry gate → marker-carrier refusal → `st.Persist`); `Update`; `Retire`; `registryGate`; `chainRetirement`. |
| `document.go` | Document-object view: `docObject`, `mapValue`, `refListOf` (contract RecordReference form `{target_class, identifier}`), `supersedesRefs`, `bindsPredecessor`, `retirementMarkerOf` (marker form `{target_class, target_id}` under Metadata; malformed marker → ET-1 F11-DEL-BINDING). |
| `chains.go` | Supersession-chain model: `ChainState` (ACTIVE/RETIRED), `graph()` (single EnumerateAll+Retrieve pass; >1 successor per predecessor → F11-UPS-CONFLICT; cycle guard → F11-UPS-CONFLICT; >1 tombstone per chain identity → F11-DEL-CONFLICT), `root`, `retiredBy`, `tipOf`, `CurrentRecords`, `CurrentOf`. |
| `enumeration.go` | `Posture` (register revision + registry-mode disclosure, RM-11), `RefState`, `Listing`, `EnumerateAll`, `EnumerateClass`, `EnumerateAllState`, `EnumerateClassState`, `RetiredTargets`, `graph.listing`. |
| `index.go` | `Index` (refs, digest, successorOf, tombstones), `BuildIndex`, `RebuildIndex`, `SuccessorOf`, `TombstoneOf`, `Tombstones`, `EnumerateAllIndexed` (fail-closed on nil index or digest mismatch → F11-IDX-DIVERGENCE), `DigestRecordRefs` (SHA-256 over canonical `class/id\n` lines). |
| `pagination.go` | `Scope`/`ScopeAll`/`ScopeClass` (F11-PAG-SCOPE), `Page` result (refs, next cursor, exhausted, posture), base64url-JSON cursor `{c,i}`, `Layer.Page` (size discipline, cross-scope cursor refusal, exhausted empty page), declared PAG-6 posture (a). |
| `layer_test.go` | Table-driven unit suite across all three providers: capability declaration, registry declaration, `New` refusals, update chain and refusals, retire model and refusals, read-path conflict detection via raw-surface corruption, registry gates, enumeration, index build/consume/diverge/rebuild, pagination walk/determinism/scope/discipline/cursor refusals, cross-provider estate-digest equivalence (INV-11-7), INV-11-5 atomicity assertion on every refusal. |
| `corpus_test.go` | Corpus runner (see D-4). |

## 4. New Fixture Estate

`tests/fixtures/repository/` — 48 files: `index.yaml` (estate provenance, Register-14 pin, document and fixture manifests), 18 hand-authored scenario documents, 29 scenario fixtures (12 positive `rep-pos-*`, 17 dark `rep-dark-*`). See D-4.

## 5. Not Changed

- `internal/contract/gen/*` and `tests/fixtures/generated/`: untouched (registergen territory).
- `cmd/`: no new command surfaces committed; a temporary diagnostic utility (`cmd/classdump`) used during realisation grounding was removed before commit.
- No provider was added; no provider's existing semantics were altered beyond capability declaration.
- Register Revision remains 14; `REGENERATION GATE` empty-diff PASS recorded pre-commit.
