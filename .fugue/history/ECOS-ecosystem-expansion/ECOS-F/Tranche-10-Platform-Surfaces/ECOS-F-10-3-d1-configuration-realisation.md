# ECOS-F:10:3 — D-1 Configuration Realisation (PS-2)

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:3 · Deliverable: D-1
Executor: Fugue · Status: REALISED · Verified (build, vet, uncached tests, REGENERATION GATE PASS)

## 1. Scope

Realises the ratified Configuration Specification (ECOS-F-10-2-d1) — surface PS-2, requirements CFG-1..CFG-18 — in `lattice/internal/platform/config.go`, preserving PB-1..PB-12 (cornerstones PB-2..PB-5 priority treatment) and serving M8-2 (formalised, governed configuration) with G-2 grounds.

## 2. Realisation Map

| Requirement | Realised by | Posture |
|---|---|---|
| CFG-1 | `Schema`/`Document` — declarative, versioned document validated against schema; never imperative state | Configuration is not governance state (PB-8) |
| CFG-2 | `SchemaVersion`, `SchemaV1` — version identity on every schema and document; unknown/missing version typed-refused (`ClassUnknownSchemaVersion`, `ClassMissingSchemaVersion`) | closed |
| CFG-3 | `ConfigKey` with `KeyFamily` (CF-E, CF-O, CF-V) and `ValueDomain` (path, interval, enum); out-of-domain values unrepresentable (`validateValue`) | typed |
| CFG-4 | `ConfigKey.Default`/`DefaultDeclared` — optional keys require schema-resident defaults; absence-sentinel defaults (e.g. `estate.evidence.read.path`) are explicitly declared, never implicit | no implicit behaviour |
| CFG-5 | `NewSchema` — closed catalogue; construction is the specification boundary; change is an Authority-dispositioned spec change, never an implementation opportunity (F10-R-6) | closed |
| CFG-6 | `RegistrySchema()` — ratified V1 inventory; evolution additive-by-default only | Authority-routed |
| CFG-7 | `secretOrIdentityConflict` — no key may reference/embed/fingerprint secret or credential material (X-3); refused at construction (`ClassSecretMaterial`) | structural |
| CFG-8 | identity-semantics screening — no key carries identity semantics (PB-3); refused at construction | structural |
| CFG-9 | `Schema.Validate` — typed acceptance/refusal; no warnings | typed |
| CFG-10 | `Validate`/`Apply` — all-or-nothing; a failing document is never partially applied | fail-closed |
| CFG-11 | `Validate` (OC-2/A-5 read-only posture) and `ProvenanceLog.Records` (read-only inspection; nothing mutates) | read-only |
| CFG-12 | `Apply` — unprovenanced or schema-version-mismatched configuration cannot take effect (`ClassProvenanceAbsent`) | provenance-required |
| CFG-13 | typed denial corpus (a) unknown key `ClassUnknownKey`; (b) out-of-domain `ClassOutOfDomain`; (c) unknown version; (d) missing version; (e) frozen-kernel reference `ClassFrozenKernel` (X-2); (f) provenance refused at Apply, not Validate | every class typed |
| CFG-14 | `ConfigProvenance`/`NewProvenance` — who (authenticated role), what (key set + CFG-16 fingerprints), when, under which authority record, which schema version | record contract |
| CFG-15 | `AppliedConfig`, `ConfigProvenance` — operational-plane artefacts (PB-8, PB-11) | plane-bounded |
| CFG-16 | `fingerprintValue` — deterministic SHA-256 over non-secret projections only; `SecretMaterial.Fingerprint` is a hard refusal (SEC-7), so no secret-derived artefact can exist | redaction-disciplined |
| CFG-17 | `ProvenanceLog.Append`/`Supersede` — append-only; supersession references prior sequence; correction impossible | append-only |
| CFG-18 | `Apply` linkage, `BindConfig` (deploy.go), `SettingString` (audit rendering: fingerprints only) — configuration supplies parameters to deployed instances; never governance | S-class supply |

## 3. Frozen-Kernel Structural Posture (X-2, CFG-13(e))

`frozenKernelDomains` screens construction and validation against: admissibility/stimulus (RI-5), fail-closed/nil-resolver postures, replay pinning/digests (REQ-9-08), progression/monotonic rules, grant/authority semantics (REQ-9-05; PB-9), trust evaluation (PB-2), pause territory (OB-6), Register Revision / REGENERATION GATE behaviour (PB-12). Screening is name-based and deliberately over-inclusive: ambiguity is eliminated at schema construction, never resolved at validation time. Verified by `TestFrozenKernelUnrepresentableAtAnySchemaVersion` — such keys cannot exist at any schema version.

## 4. Verification Evidence

- `TestConfigurationAcceptsValidDocumentAndMaterialisesDefaults` — CFG-1/4/9/10; defaults materialised (`ops.health.interval` = 30s, `config.schema.strictness` = schema-internal); evidence-visibility absence-sentinel materialised as declared-empty (visibility disabled, never broadened — OPS-3/OC-6).
- `TestConfigurationDenyByDefaultCorpus` — CFG-13(a)..(e): ten-case typed-denial table; nothing warned.
- `TestFrozenKernelUnrepresentableAtAnySchemaVersion` — CFG-13(e)/X-2 dark posture (DX-2 structural grounds).
- `TestConfigurationProvenanceAndApplication` — CFG-12/14/16/17; fingerprint leak check; mismatched-provenance refusal; append-only supersession.
- All pass under `go build ./...`, `go vet ./...`, uncached `go test ./...`; REGENERATION GATE PASS (empty diff).

## 5. Boundary Preservation

No governance-equivalent record is produced by any configuration path (PB-8, PB-11); `Apply` produces no authority mutation, no grant, no executed flag (PB-9/M8-11 — structurally verified by `TestZeroGrantStructural`); validation is read-only (OC-2/A-5); no identity semantics exist (PB-3); no secret material can enter a schema, value, fingerprint or record (PB-2/CFG-7/SEC-5).
