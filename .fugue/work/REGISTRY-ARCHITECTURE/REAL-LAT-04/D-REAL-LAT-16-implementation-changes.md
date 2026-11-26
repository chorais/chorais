# D-REAL-LAT-16 — Implementation Changes

**Deliverable:** D-REAL-LAT-16
**Commission:** REAL-LAT-04 (PL-5 "Registry Seam Activation")
**Programme:** REGISTRY-ARCHITECTURE
**Repository:** `/Users/calum.shaw-mackay/dev/lattice` (uncommitted working-tree diff; nothing committed)
**Register revision:** 14
**Date:** 2026-11-26

This document inventories every file changed by REAL-LAT-04 and why. Paths are relative to `/Users/calum.shaw-mackay/dev/lattice`. Generated artefacts were produced exclusively by `cmd/registergen` and `cmd/behaviourgen` and are never hand-edited. Nothing was committed; unrelated pre-existing dirty files were left alone; `docs/adr/` and doctrine records were not touched.

---

## 1. Register amendment

| File | Change | Why |
|---|---|---|
| `contracts/register.yaml` | Revision 13 → 14; `supported_revisions` +14; revision-14 history comment; new machinery block `registry_seam:` (note, purpose, inputs `pinned-canonical-register`, outputs `resolution-outcomes-conditions-never-records`, regime RG-1 + regime note, designation rule, modes `chorais`→`canonical-contract-register` / `plugins`→`none-realised-locally` with authority notes, `failure_classes: [FF-4]` + note, six bounds) | The seam must be register-declared, not code-invented: resolution regime, designation rule, modes/authorities, reachable failure classes and bounds are amendment-gated contract data (the estate's established register workflow) |

## 2. Register/behaviour generators

| File | Change | Why |
|---|---|---|
| `internal/registergen/model.go` | New types `RegistrySeamModeDeclaration`, `RegistrySeamDeclaration` (+yaml keys); `Register.RegistrySeam` field; const `LocalRegistryAuthority = "canonical-contract-register"`; fail-closed accessor `Register.RegistrySeamDeclaration()` | Consume the new register block into the generator's model |
| `internal/registergen/generate.go` | `validateRegister` gains registry-seam validation (regime must be RG-1, modes unique, failure classes FF-4-only, per-class scheme/mode collision check via `familyPrefix(classID)` helper); `emitMachineryDeclarations` emits `gen.RegistrySeamDeclaration` + `DeclaredRegistrySeam()` + `registrySeamModeAuthority` map + `RegistryModes()` + `RegistryModeAuthority(mode)` + `registrySeamFailureClasses`/`registrySeamBounds`; header comment updated | Generate the seam's contract data with the same fail-closed discipline as every other machinery declaration; validate ambiguity away at register-build time |
| `internal/behaviourgen/generate.go` | Dark-path fixture `fa-assertion-envelope-dark` edit anchor re-anchored `revision: 11` → `revision: 14` (corpus re-derivation event comment added) | The mechanical mutation anchors on the source fixture's revision line, which regenerated to 14 |

## 3. New package — the Registry Seam

| File | Change | Why |
|---|---|---|
| `internal/registryseam/seam.go` (new) | The activated seam: `RegisterRevision = 14`; `LocalRegistryAuthority`; `RegimeRG1`; closed `Mode` set (`ModeClass`/`ModeScheme`/`ModeRegistry`); closed `FailureKind` set (`FailureInvalidTarget`/`FailureNoAuthority`/`FailureUnresolved`); `FF4`; `Failure` (typed, implements error); `Outcome` (six documented fields); `Seam` + `New(src)` (fail-closed construction: nil source, revision pin, declaration conformance, mode drift check vs generated data, duplicate schemes, mode/scheme collisions, unrecognised family prefix); `Arbitrate(target) Mode` (total partition); `Resolve(target) (Outcome, error)` (RG-1 resolution; typed failures; legacy byte-identical E-rule texts for non-registry paths); `Declared()`/`Modes()`/`ModeAuthority()`/`Revision()` accessors | The commissioned activation: registry-mode resolution, resolution arbitration, typed failure surfaces, fail-closed behaviour, runtime resolution contracts (contracts 1–5 in D-REAL-LAT-14 §4) |
| `internal/registryseam/seam_test.go` (new) | 10 tests: construction over the real register (vacuity guards), construction fail-closed (nil source, revision drift), all three positive modes, typed failures (8 cases incl. byte-identical legacy texts), arbitration (incl. partition totality, outcome-independence), determinism, local-authority-only rule | Focused seam tests required by the commission (typed failures, arbitration, fail-closed refusals) |

## 4. Query integration (the seam's first consumer)

| File | Change | Why |
|---|---|---|
| `internal/query/query.go` | Package comment: registry-mode paragraph rewritten (resolution through the seam, not refusal); `Executor.classScheme` field removed, `seam *registryseam.Seam` added; `NewExecutor` constructs the seam (fail-closed) and drops scheme decomposition (construction-guaranteed in the seam); `familyPrefix` removed; doc comment updated | The seam owns ALL FROM-target resolution; query consumes outcomes/failures and keeps only the advertisement base (`classFields`) |
| `internal/query/request.go` | `registrySchemes` var deleted; `resolveFromTarget` reduced to a seam adapter (`Resolve` → typed failure → `store.ET1("query", f.Rule, f.Target, f.Detail)`); `errors` and `registryseam` imports added; `parseFrom` doc updated | The L-11 stub's refusal is replaced by real resolution; failures surface verbatim (runtime resolution contract 2) |

## 5. Register-revision advance (D-5..D-7)

| File | Change | Why |
|---|---|---|
| `internal/query/query.go`, `internal/discovery/discovery.go`, `internal/assessment/assessment.go`, `internal/evolution/foundation.go`, `internal/determination/determination.go` | `const RegisterRevision = 13` → `14` | Executors fail closed off the pinned revision; the register advanced |
| `internal/assessment/assessment.go`, `internal/determination/doc.go` | Pin comments "Register Revision 13" → 14 | Comments must state the actual pin |
| `internal/{query,discovery,assessment,evolution,determination}/corpus_test.go` | `PinnedRegister != 13` → `14`; fatal messages "Register Revision 13" → 14 | Corpus re-derivation event (D-6) |
| `tests/fixtures/{query,discovery,assessment,determination,foundation}/index.yaml` | `pinned_register: 13` → 14; header comments updated | Same |
| `internal/determination/determination_test.go` | Three envelope revision literals 13 → 14 | Generated fixture regeneration ripple (D-7) |
| `internal/provenance/chain_test.go` | Revision and identity-triple literals 13 → 14 | Same |
| `tests/trust_layer_test.go` | `IdentityOf("FA-ASSERTION", 13)` → `IdentityOf("FA-ASSERTION", after.Revision)` | Test intent ("matches the record's declared revision") expressed revision-derived instead of hardcoded |

## 6. Corpus fixtures

| File | Change | Why |
|---|---|---|
| `tests/fixtures/query/qry-neg-registry-chorais.yaml`, `qry-neg-registry-plugins.yaml` | `expect.rule` `E-REGISTRY-SURFACE` → `FF-4`; notes rewritten (exactness / no-local-authority); still `kind: fail-closed`, `et: ET-1` | Declared expectations must match the typed surface (D-2/D-3) |
| `tests/fixtures/query/qry-pos-registry-exact-designation.yaml` (new) | Positive registry-mode fixture | §16 resolution coverage (D-1) |
| `tests/fixtures/query/index.yaml` | Fixture entry added | Estate-integrity orphan gate |

## 7. Operational validation harness

| File | Change | Why |
|---|---|---|
| `tests/registry_seam_validation_test.go` (new) | RVR-REAL-LAT-04 harness, RV-1..RV-9: seam instantiation, resolution execution, arbitration, typed failure emission, fail-closed no-silent-fallback, identity preservation, addressability preservation, admission + trust preservation (non-mutation over every register class; exact outcome-struct assertion) | Commission validation requirements as executable evidence against the real runtime surfaces |

## 8. Generated artefacts (regenerated, never hand-edited)

| Tree | Change | Why |
|---|---|---|
| `internal/contract/gen/latticecontracts_gen.go` | +542 lines: `RegistrySeamDeclaration`, `DeclaredRegistrySeam()`, `RegistryModes()`, `RegistryModeAuthority`, failure-class/bounds data; machinery header updated | Emitted by `cmd/registergen` from the revision-14 register |
| `docs/contracts/generated/*.md` (44 files incl. `manifest.md`, `crosswalk.md`) | Regenerated (revision 14 + registry-seam sections) | Same |
| `tests/fixtures/generated/*.yaml` (408 files) | Regenerated: envelope `revision: 13` → `14`; the dark-path fixture gains the re-anchored mutation | Same (D-4/D-7) |

## 9. Explicitly not changed

`docs/adr/` (frozen doctrine) and all doctrine records; `internal/identity`; `internal/store/admission`; `internal/authoritytrust` and `internal/provenance` (no behaviour change — the working tree may carry their PL-4 dirt from prior stages, untouched by this stage); `internal/behaviour`; the store providers' behaviour; persisted-record fixture revisions; no federation/registry-consultation/discovery/family/cross-domain runtime was introduced.
