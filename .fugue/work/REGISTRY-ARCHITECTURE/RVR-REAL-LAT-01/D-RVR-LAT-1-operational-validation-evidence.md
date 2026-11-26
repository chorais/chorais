# D-RVR-LAT-1 — Operational Realisation Validation Evidence (Track A: Lattice)

- **Programme:** REGISTRY-ARCHITECTURE
- **Authority act:** AD-REAL-LAT-01-SUBMISSION-01 §7
- **Subject repo:** `/Users/calum.shaw-mackay/dev/lattice`
- **Deliverable location:** `/Users/calum.shaw-mackay/dev/chorais/.fugue/work/REGISTRY-ARCHITECTURE/RVR-REAL-LAT-01/`
- **Executor:** Track A operational realisation validation agent
- **Date:** 2026-11-26
- **Register revision in force:** 12 (read from the Register at runtime via `registergen.LoadContractSource()`; never hardcoded)

## PROVISIONAL-MAPPING FLAG (mandatory disclosure)

The determination AD-REAL-LAT-01-SUBMISSION-01 directs execution of "LV-1 .. LV-6 from RVR-REAL-01", but the RVR-REAL-01 definition document was **not included** in the issued authority act — only the six-item evidence list. The LV-1..LV-6 numbering used throughout this deliverable is an **executor-side provisional mapping** that treats the six §7 evidence items, in the order listed, as LV-1..LV-6:

| Provisional LV | §7 evidence item |
|---|---|
| LV-1 | FA-PERSPECTIVE creation |
| LV-2 | FA-LENS creation |
| LV-3 | locator generation |
| LV-4 | locator resolution |
| LV-5 | identity invariance |
| LV-6 | addressability round-trip |

This mapping is provisional and pending the **RVR-REAL-LAT-01 Review**. If the reviewed RVR-REAL-01 assigns different LV identifiers or additional constraints to these items, this deliverable must be re-indexed before ratification.

## Basis of evidence

All six items were instantiated at runtime through **real machinery** — no unit-test citation stands alone:

- **Entry point (CLI, existing):** `go run ./cmd/lattice persist -provider filesystem -location <root> -file <fixture>` — validates the document against the generated contract layer (`internal/contract/gen` `ValidateLatticeDocument`), extracts the WP-04 envelope, and persists atomically at `records/<class>/<Id>.yaml` (fail-closed ET-1 on any violation).
- **Entry point (harness, added):** `tests/operational_validation_test.go` (new, additive-only file) exercising the real store provider pattern (`internal/store/fs` Persist/Retrieve/Exists/Enumerate), the generated contract layer, and the registergen-derived identity machinery (`IdentityOf`, canonical `ns/name@version` grammar). No existing behaviour, contract, register input, or generator was changed.
- **Storage keying observed:** records are keyed by `RecordRef{Class, ID}`; the filesystem provider keys at `records/<class>/<object-Id>.yaml`. Note: the brief described keying as "class+ULID"; what was actually observed at runtime is class + record object Id (`fa-perspective-001` etc.). Recorded here verbatim for the Review.
- **Identity derivation:** `latticecontracts.IdentityOf(class, declaredRevision)` → `RecordIdentity{Namespace, Name, Version}` rendered `FA/PERSPECTIVE@12` etc. Version component = the record's declared document revision (WP-02 §6.1). Fail-closed: unknown class / unsupported revision yields ok=false, never an invented identity.
- **Locator posture:** per ADR-0152 the locator address is an opaque implementation-layer expression; the register ratifies **no generator grammar**. Locator generation (LV-3) and resolution (LV-4) are therefore instantiated in the harness with one explicit deterministic rendering — scheme `lattice`, address `local://<class>/<record-id>` — and resolution resolves only that rendered form (fail-closed on other schemes). This is harness-side instantiation of the locator layer, not a ratified locator grammar. Flagged as a deviation in the Deviations section.

## Per-item evidence table

| LV item | Evidence | Command / test | Key result (verbatim) |
|---|---|---|---|
| LV-1 FA-PERSPECTIVE creation | Real FA-PERSPECTIVE record created through the real validated persist path: the generated positive fixture `tests/fixtures/generated/fa-perspective-positive-full.yaml` was admitted by `fs.Provider.Persist` (contract validation → envelope extraction → atomic write) | `go run ./cmd/lattice persist -provider filesystem -location /tmp/rvr-lat-op-evidence -file tests/fixtures/generated/fa-perspective-positive-full.yaml` | `PERSISTED: FA-PERSPECTIVE/fa-perspective-001` |
| LV-1 (harness leg) | Same creation re-instantiated through the harness with identity derivation | `go test ./tests/ -run TestOperationalLV1FAPerspectiveCreation -v` | `LV-1 created record storage key: FA-PERSPECTIVE/fa-perspective-001` · `LV-1 derived identity triple: FA/PERSPECTIVE@12` · `LV-1 register revision in force: 12` |
| LV-2 FA-LENS creation | Real FA-LENS record created through the same real machinery, fixture `fa-lens-positive-full.yaml` | `go run ./cmd/lattice persist -provider filesystem -location /tmp/rvr-lat-op-evidence -file tests/fixtures/generated/fa-lens-positive-full.yaml` | `PERSISTED: FA-LENS/fa-lens-001` |
| LV-2 (harness leg) | Same creation with identity derivation | `go test ./tests/ -run TestOperationalLV2FALensCreation -v` | `LV-2 created record storage key: FA-LENS/fa-lens-001` · `LV-2 derived identity triple: FA/LENS@12` |
| LV-3 locator generation | Locator `{scheme: lattice, address: local://FA-PERSPECTIVE/fa-perspective-001}` rendered for the persisted record (harness rendering, see posture note) and admitted through the real contract layer: an FA-UNDERSTANDING-EVENT whose `Perspective Contributors[0]` carries the locator was validated and persisted; the locator survived persistence unchanged and did not alter the reference identity `{FA-PERSPECTIVE, fa-perspective-001}` | `go test ./tests/ -run TestOperationalLV3LocatorGeneration -v` | `LV-3 locator generated: {scheme: "lattice", address: "local://FA-PERSPECTIVE/fa-perspective-001"}` · `LV-3 referencing record admitted by the real validated path: FA-UNDERSTANDING-EVENT/fa-understanding-event-001` · `LV-3 locator survived validated persistence unchanged inside reference {FA-PERSPECTIVE, fa-perspective-001}` |
| LV-4 locator resolution | The rendered locator address was parsed back to the storage key `FA-PERSPECTIVE/fa-perspective-001`, confirmed present (`Exists`), retrieved through the real store (`Retrieve`, with retrieval revalidation), and its derived identity matched the created record | `go test ./tests/ -run TestOperationalLV4LocatorResolution -v` | `LV-4 locator: {scheme: "lattice", address: "local://FA-PERSPECTIVE/fa-perspective-001"}` · `LV-4 resolved storage key: FA-PERSPECTIVE/fa-perspective-001` · `LV-4 resolved record identity: FA/PERSPECTIVE@12 (matches created)` |
| LV-5 identity invariance | The same FA-PERSPECTIVE document persisted at two distinct store roots yielded the identical storage key and the identical identity triple; and a record whose references carry locator + designation layers persisted to the same storage key and identity triple as the bare document (layers carry no identity standing, ADR-0152 D-C) | `go test ./tests/ -run TestOperationalLV5IdentityInvariance -v` | `LV-5 identical storage key at two distinct store roots: FA-PERSPECTIVE/fa-perspective-001` · `LV-5 identity triple (identical at both locations): FA/PERSPECTIVE@12` · `LV-5 reference layers (locator+designation) left the storage key unchanged: FA-UNDERSTANDING-EVENT/fa-understanding-event-001` · `LV-5 reference layers left the identity triple unchanged: FA/UNDERSTANDING-EVENT@12` |
| LV-6 addressability round-trip | Full create → reference → resolve → identity cycle in one store: FA-PERSPECTIVE and FA-LENS created; FA-UNDERSTANDING-EVENT created referencing both (locator on both legs; designation `{class: Acceptance, symbolic_identifier: ue-designation-001}` on the perspective leg); each locator resolved back to its key; each resolved record retrieved; each derived identity matched the originally created record | `go test ./tests/ -run TestOperationalLV6AddressabilityRoundTrip -v` | `LV-6 created FA-PERSPECTIVE: key FA-PERSPECTIVE/fa-perspective-001, identity FA/PERSPECTIVE@12` · `LV-6 created FA-LENS: key FA-LENS/fa-lens-001, identity FA/LENS@12` · `LV-6 created FA-UNDERSTANDING-EVENT referencing both via locator+designation: FA-UNDERSTANDING-EVENT/fa-understanding-event-001` · `LV-6 Perspective Contributors[0]: locator {scheme: "lattice", address: "local://FA-PERSPECTIVE/fa-perspective-001"} → key FA-PERSPECTIVE/fa-perspective-001 → identity FA/PERSPECTIVE@12 (matches created)` · `LV-6 Lens Chain[0]: locator {scheme: "lattice", address: "local://FA-LENS/fa-lens-001"} → key FA-LENS/fa-lens-001 → identity FA/LENS@12 (matches created)` |
| Storage confirmation (LV-1/LV-2) | Both created records confirmed present through the read-only enumeration surface | `go run ./cmd/lattice enumerate -provider filesystem -location /tmp/rvr-lat-op-evidence -class FA-PERSPECTIVE` / `-class FA-LENS` | `FA-PERSPECTIVE/fa-perspective-001` + `ENUMERATION: 1 records` · `FA-LENS/fa-lens-001` + `ENUMERATION: 1 records` |

## Harness added

- **File:** `tests/operational_validation_test.go` (new, additive; package `tests`, following the conventions of `tests/identity_test.go` and `tests/addressability_test.go`).
- **Tests:** `TestOperationalLV1FAPerspectiveCreation`, `TestOperationalLV2FALensCreation`, `TestOperationalLV3LocatorGeneration`, `TestOperationalLV4LocatorResolution`, `TestOperationalLV5IdentityInvariance`, `TestOperationalLV6AddressabilityRoundTrip`.
- **No changes** to existing behaviour, commands, contracts, register inputs, or generators. The file is the sole executor-added repo change (verified: all other untracked/modified files in the working tree pre-date this validation run and belong to the accepted PL-1/PL-2 diff).
- **Fixture inputs:** exclusively pre-existing generated positive fixtures (`fa-perspective-positive-full.yaml`, `fa-lens-positive-full.yaml`, `fa-understanding-event-positive-full.yaml` mutated in-memory by the harness for reference layers). No fixture files were created or modified.

## Gates status

After the repo change, both directed gates were re-run:

| Gate | Command | Result |
|---|---|---|
| Register generation gate | `go run ./cmd/registergen -verify` | `REGENERATION GATE: PASS (empty diff)` (exit 0) |
| Behavioural corpus gate | `go run ./cmd/behaviourgen -verify` | `BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans)` (exit 0) |

Full targeted package run (no Postgres dependency in this package):

```
go test ./tests/
ok  github.com/chorais/lattice/tests  0.270s
```

Per instruction, the full `go test ./...` was **not** run (maintenance Postgres dependency elsewhere in the tree).

## Deviations and flags

1. **Provisional LV mapping.** The LV-1..LV-6 numbering is executor-side, mapped positionally onto the six §7 evidence items; RVR-REAL-01 was not issued with the authority act. Pending the RVR-REAL-LAT-01 Review (see flag above).
2. **No ratified locator grammar exists.** The register/contract layer validates the locator *shape* (`{scheme, address}`, E-REF-TYPING) but ratifies no generator or resolver grammar (ADR-0152: address is an opaque implementation-layer expression). LV-3/LV-4 are therefore instantiated through an explicit deterministic harness rendering (`lattice` / `local://<class>/<record-id>`) that round-trips through the real contract validation and real store surfaces. Any future ratified locator grammar would supersede this rendering; the evidence items remain valid as runtime instantiation of generate → persist → resolve → retrieve.
3. **Storage keying observation.** The brief described records as "keyed by class+ULID"; the observed filesystem-provider keying is `records/<class>/<object-Id>.yaml` (`RecordRef{Class, ID=object Id}` — e.g. `FA-PERSPECTIVE/fa-perspective-001`). Recorded verbatim; no claim is made about other providers.
4. **FA-LENS reference leg uses the untyped Lens Chain field.** In the generated contract, `UnderstandingEvent.LensChain` is `[]map[string]any` (not typed `RecordReference`), so the locator on the Lens Chain leg is validated as a mapping layer; the typed locator round-trip evidence rides on `Perspective Contributors` (`[]RecordReference`). Both legs were resolved and identity-matched at runtime (LV-6 output above).
5. **Designation class used:** `Acceptance` — a member of the register-declared closed designation vocabulary (`DesignationVocabulary()` = Acceptance, Review, Approval, Escalation, Replay, Evolution). The designation is a name that references authority without conferring it (C4); it was exercised only as an addressability layer.

## Validation environment notes

- Store roots used for CLI evidence: `/tmp/rvr-lat-op-evidence` (scratch, outside both repositories). Harness stores: per-test `t.TempDir()`. No repository pollution; no commits made.
- Existing PL-1/PL-2 conformance tests in the same package (`identity_test.go`, `addressability_test.go`) continue to pass alongside the added harness.
