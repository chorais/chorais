# D-REAL-LAT-15 — Behavioural Delta Analysis

**Deliverable:** D-REAL-LAT-15 (MANDATORY acceptance artefact)
**Commission:** REAL-LAT-04 (PL-5 "Registry Seam Activation")
**Programme:** REGISTRY-ARCHITECTURE
**Repository:** `/Users/calum.shaw-mackay/dev/lattice` (uncommitted working-tree diff; nothing committed)
**Register revision:** 14
**Date:** 2026-11-26

REAL-LAT-04 is the first Lattice stage authorised to introduce runtime behaviour changes. This document accounts for **every** behavioural delta between the pre-stage estate (register revision 13, L-11 fail-closed seam stub) and the post-stage estate (register revision 14, activated Registry Seam). The delta ledger was maintained continuously during implementation, not reconstructed afterwards. Undocumented behavioural change is non-conformant; this document claims that none exists, and grounds the claim in the completeness of the resolution-surface enumeration (D-REAL-LAT-14 §3.2) plus the preservation evidence in §3.

---

## 1. Behavioural delta ledger

| # | Before (pre-stage) | After (post-stage) | Why intended | Evidence |
|---|---|---|---|---|
| **D-1** | `chorais://<exact register class ID>` (e.g. `chorais://FA-ASSERTION`) → parse-time ET-1 refusal, rule `E-REGISTRY-SURFACE`; no execution | Resolves under regime RG-1 through consultation of the pinned Canonical Contract Register; the query executes and its outcome is identical to the equivalent exact-class designation on every surface except the payload-bound served-request digest | Local registry consultation activated (the commissioned purpose). Consultation, never copy: same class set, same §18.3 advertisement, same pipeline. No new authority, capability or trust | `TestQueryRegistryModeResolutionEquivalence` (`internal/query/query_test.go`); `TestSeamResolvesRegistryExactDesignation` (`internal/registryseam/seam_test.go`); corpus fixture `qry-pos-registry-exact-designation.yaml` |
| **D-2** | `chorais://<non-exact designation>` (miss, case fold, wildcard, nested path, empty) → ET-1, rule `E-REGISTRY-SURFACE`, detail "…the registry provider surface is not realised in ECOS-F:6…" | ET-1 refusal preserved (still fail-closed, still an execution error), but **typed**: rule `FF-4`, kind `unresolved`, resolution-layer detail ("does not exactly name a register-declared class identity under the pinned register revision (exactness; scope never widens)") | Typed failure emission (RLQ-12): the refusal was previously an unclassified surface-level string; it is now the seam's FF-classified resolution verdict. ADR-0153 D-6/D-7. Classification changes; fail-closed posture does not | `TestQueryRegistrySurfaceFailClosed` (asserts `store.ViolationRule == "FF-4"`); `TestSeamTypedFailureEmission`; fixture `qry-neg-registry-chorais.yaml` |
| **D-3** | `plugins://<anything>` → ET-1, rule `E-REGISTRY-SURFACE` | ET-1 refusal preserved, **typed**: rule `FF-4`, kind `no-authority` — the mode designates an authority with no local realisation; consultation cannot complete | Same as D-2, plus explicit authority semantics: the register now *declares* plugins' designated authority (`none-realised-locally`) instead of the code hardcoding a refusal | `TestQueryRegistrySurfaceFailClosed`; `TestSeamDeclaresLocalAuthorityOnly`; fixture `qry-neg-registry-plugins.yaml` |
| **D-4** | behaviourgen dark-path fixture `fa-assertion-envelope-dark` mutated its source with edit anchor `revision: 11` | Edit anchor re-anchored to `revision: 14` (the regenerated source fixture's revision) | Corpus re-derivation event only: the mechanical mutation targets the same surface (`malformed:` injection); the fixture still declares `l1: rejected / expected: fail-closed` and the behavioural corpus semantics are unchanged | `internal/behaviourgen/generate.go` fixture spec; `go run ./cmd/behaviourgen -verify` PASS (D-REAL-LAT-17) |
| **D-5** | Executor register pins: `RegisterRevision = 13` in `internal/{query,discovery,assessment,evolution,determination}` | Pins advanced to 14 (query, discovery, assessment, evolution/foundation, determination) and a new pin added in `internal/registryseam` | Register workflow: executors fail closed if the register source moves off the pinned revision; the register advanced to 14, so the pins advance with it. Semantics unchanged: documents at revision ≤13 remain supported (`supported_revisions` retains 13); certified restart behaviour preserved | `const RegisterRevision` in the five executor files + `internal/registryseam/seam.go`; `go test ./...` green |
| **D-6** | Estate corpus indexes pinned to `pinned_register: 13` (query, discovery, assessment, determination, foundation) with matching header comments and test fatal messages | All pinned to 14 | Same corpus re-derivation event as D-4/D-5: a register advance is a corpus re-derivation event, never a semantic change | `tests/fixtures/*/index.yaml`; `loadCorpusIndex` guards in the five `corpus_test.go` files |
| **D-7** | Generated positive fixture tree carried `revision: 13` envelopes; test literals asserted `13` (headers shape, provenance chain revision + identity triples `@13`, determination envelope revisions) | `cmd/registergen` regenerated all generated fixtures to `revision: 14`; the affected test literals advanced to 14 (one — `tests/trust_layer_test.go` — was made revision-derived instead of hardcoded) | Register advance is a re-derivation event for generated contract artefacts; the documents' semantics are unchanged (same objects, same validation outcomes). Generated artefacts were never hand-edited | `tests/fixtures/generated/` (regenerated); test literal changes listed in §2 |

No other behavioural delta exists. The complete post-stage resolution surface is enumerated in D-REAL-LAT-14 §3.2; every row of that table either preserves a pre-stage surface byte-identically (§3 below) or is covered by D-1..D-3. Outside FROM-target resolution and register-revision regeneration, no code path changed behaviour: the admission pipeline, Layer A gate, Layer B trust evaluation, visibility, store providers, discovery, assessment, determination and evolution executors are untouched apart from pin constants and comments.

## 2. Test changes encoding documented deltas

Every test change in this stage is listed here with its justification. No test was weakened: negative sets remain negative, positive sets remain positive, and the only expectation changes encode deltas D-1..D-7 above.

| Test / fixture | Change | Delta encoded | Justification |
|---|---|---|---|
| `internal/query/query_test.go` `TestQueryRegistrySurfaceFailClosed` | Now additionally asserts the failure rule is `FF-4` (via `store.ViolationRule`) | D-2, D-3 | The refusal must be *typed*; asserting only ET-1 would not prove typed failure emission |
| `internal/query/query_test.go` `TestQueryRegistryModeResolutionEquivalence` (new) | Registry-mode exact designation executes identically to the class-mode designation (all materialisation scopes, digest-normalised); advertisement equality; scheme-path equality | D-1 | Positive-path operational evidence for the activation |
| `internal/query/provider_test.go` `TestQueryProviderMalformedEquivalence` | Malformed request list entry `chorais://FA-ASSERTION` → `chorais://lattice` | D-1 | The former request is now a *positive* (it resolves); the negative set must stay negative, so the entry was replaced with a designation that still fails (non-exact registry designation). Cross-provider failure-surface equality is unchanged and still proven |
| `tests/fixtures/query/qry-neg-registry-chorais.yaml`, `qry-neg-registry-plugins.yaml` | `expect.rule` `E-REGISTRY-SURFACE` → `FF-4`; notes updated; `kind: fail-closed` and `et: ET-1` retained | D-2, D-3 | Corpus fixtures declare expectations as data; the declared rule must match the typed surface. Both fixtures remain negative and still fail closed |
| `tests/fixtures/query/qry-pos-registry-exact-designation.yaml` (new) + `tests/fixtures/query/index.yaml` entry | Positive registry-mode corpus fixture (`chorais://FA-ASSERTION`, `as: ids`, count 1) | D-1 | §16 resolution coverage in the certification corpus |
| `internal/query/query_test.go` `TestQueryResultShapes` | headers revision assertion `"13"` → `"14"` | D-7 | Generated fixture envelopes regenerated to revision 14 |
| `internal/provenance/chain_test.go` | `chain.Revision != 13` → `14`; identity triples `FA/*​@13` → `@14`; `gen.IdentityOf(class, 13)` → `(class, 14)` | D-7 | Same regeneration; the chain resolves over the documents as received |
| `internal/determination/determination_test.go` | Three envelope revision literals `13` → `14` | D-7 | Same |
| `tests/trust_layer_test.go` `TestProvenanceChainPersistenceRoundTrip` | `latticecontracts.IdentityOf("FA-ASSERTION", 13)` → `IdentityOf("FA-ASSERTION", after.Revision)` | D-7 | The test's intent is "identity triple matches the persisted record's **declared revision**"; deriving the revision from the resolved chain expresses that intent without hardcoding the regenerated revision |
| `internal/query/query_test.go` `TestQueryNonMutation`; `internal/query/corpus_test.go` `queryCorpusClasses` | Iterate `e.classFields` keys instead of the removed `e.classScheme` values | (refactor) | Same class set by construction (`classFields` keys are exactly the register classes); no expectation changed |
| Five `internal/*/corpus_test.go` pin guards and five `tests/fixtures/*/index.yaml` | `13` → `14` | D-5, D-6 | Corpus re-derivation event |

Unchanged and verified still passing: `TestQueryParseMalformed` entries "from registry mode" / "from plugins mode" (assert ET-1 refusal only — still true); all provider equivalence suites; all admission/Layer A/Layer B suites (untouched).

## 3. Preservation (explicit non-deltas)

| Surface | Preservation claim | Evidence |
|---|---|---|
| Knowledge-scheme resolution (`<scheme>://**`/`*`) | Outcome-identical to pre-stage: same class resolution, same failure rules **and detail texts byte-identical** | `TestSeamAddressabilityPreservation` (byte-exact legacy detail strings); `TestSeamResolutionExecution`; scheme-vs-class outcome equality in `TestQueryRegistryModeResolutionEquivalence` |
| Exact-class designation resolution | Byte-identical: unknown class → `E-UNKNOWN-FIELD`, field=target, legacy detail verbatim | `TestSeamAddressabilityPreservation`; `TestQueryProviderMalformedEquivalence` (cross-provider error equality, filesystem/sqlite/postgres) |
| Identity semantics (PL-1) | Unchanged: seam-resolved classes carry the same register-derived identity triples as direct derivation; `internal/identity` untouched | `TestSeamIdentityPreservation`; identity test suite green |
| Addressability semantics (PL-2) | Unchanged: locator/designation layers untouched; the designation grammar's failure surfaces byte-identical for non-registry paths | `TestSeamAddressabilityPreservation`; `tests/addressability_test.go` green |
| Admission semantics (PL-3) | Unchanged: `internal/store/admission` pipeline untouched; Layer A gate placement untouched; registry-mode execution runs the unmodified pipeline and persists nothing | `TestSeamAdmissionAndTrustPreservation` (non-mutation over every register class); admission suites green |
| Trust semantics (PL-4) | Unchanged: `internal/authoritytrust`, `internal/provenance`, `internal/behaviour` untouched (comments/pins only); B-6 at-use and B-7 at-access consumption per execution unchanged; the seam outcome struct admits no trust surface | `TestSeamAdmissionAndTrustPreservation`; `tests/trust_layer_test.go` green |
| Capability advertisement (§18.3) | Unchanged: a registry-mode FROM advertises exactly the resolved class's fields — no registry metadata capability invented | `TestQueryRegistryModeResolutionEquivalence` (advertisement equality) |
| Store population | Unchanged: seam-mediated query execution is non-mutating over every register class | `TestSeamAdmissionAndTrustPreservation`; `TestQueryNonMutation` |
| Persisted records | Unchanged: no persisted-record revision regenerated; revision ≤13 documents remain supported | `supported_revisions` in `contracts/register.yaml`; certified-restart suites green |

## 4. Consequence for gates

Every estate gate stays green (`go test ./...`: 26 packages ok, 0 failures). The only test changes are those in §2, each encoding a documented delta above. No test was deleted, skipped or weakened; two new positive-evidence tests and one new corpus fixture were added. Exact gate outcomes and counts: D-REAL-LAT-17.
