# D-REAL-CHO-7 — Compatibility Assessment (PC-2)

Commission: AUTHORITY-REAL-CHO-02-COMMISSION-01 · Programme: REGISTRY-ARCHITECTURE · Track B Chorais

This is a **meaning-changing** commission (the first behaviour-changing Chorais commission). Every behaviour
change below was authorised by the mandate items 1–5. This document records, explicitly: inputs that
previously succeeded and now fail; outputs that change; and the affected call sites, tests, and CLI paths.

---

## 1. Behaviour changes — inputs that previously succeeded and now FAIL

### 1.1 Versionless registrations (mandate items 1, 2, 4)

| Surface | Before | After |
|---|---|---|
| `BaseCategoryRegistry.register(...)` (all category registries) | Version silently defaulted (internal fallback / hook default) | `RegistryIdentityVersionError` unless the name carries `@version`, an explicit `identity_version` kwarg is passed, or the category declares a version (e.g. `ScenaConfig.version`) |
| `WorkspaceRegistry.register(...)` | Versionless entries accepted | Fail-closed; `identity_version` required (kwarg threaded through `RuntimeRegistryHubBuilder.with_workspace_entry`) |
| `ScenaConfig(...)` | `version` optional (implicitly defaulted) | `ScenaMetadataError` on absent/empty version |
| `RuntimeRegistryHubBuilder.with_provider/with_memory/with_safety(...)` | Versionless accepted | `identity_version` required |
| Entry-point discovery (`RegistryExtensionLoader`) | `getattr(ep, "version", "1.0.0") or "1.0.0"` silent default; hardcoded `"version": "1.0.0"` construct default | `ep.version` required; absent → `RegistryIdentityVersionError` collected as a discovery load error (scan continues; discovery still never raises out of `scan`) |
| `register_ollama_production_provider(...)` | `identity_version` optional (silent default) | Required keyword; CLI transport caller (`chorais/cli/provider_transport.py`) declares `"1.0"` |
| Workspace asset manifests (`chorais.workspace.json`) | Assets without a `version` field registered fine | Asset `version` field required; absent → registration fails closed (CLI path exits non-zero; loader paths surface the registration error) |
| Pipe manifests (workspace-category pipes), scena manifests, chain manifests, plugin pipe payloads | Absent versions defaulted/fabricated | Declared version required; absence fails through the existing manifest-ingestion diagnostics (X7B93/X7B97/X7B98/X7C98) or `ValueError`/`ScenaMetadataError` per surface |

Previously-succeeding callers that must now declare versions: every direct registry registration, every
discovery entry point, every manifest that feeds a registration, every `ScenaConfig` construction, the
Ollama production transport registration, ensemble bundle/workspace loaders (now propagate declared bundle
versions). Test-suite impact: ~100 test files updated with explicit declarations (full list and reasons in
D-REAL-CHO-6 §9.3).

### 1.2 Semver aliasing removed — exact matching (mandate item 3)

- Before: `x@1.0` matched `x@1.0.0` and vice versa; alias resolution produced ghost entries (golden X710
  showed duplicate `clusters:Review@1.0.0` / `personas:Analyst@1.0.0` alias-ghosts alongside declared
  `@1.0` keys); resolver expanded variants; sutarti sort fallbacks used phantom `"0.0.0"`.
- After: versions match **exactly**. A lookup for `x@1.0` no longer finds an entry stored as `1.0.0`, and
  vice versa. Inputs that previously succeeded via cross-matching now fail with the existing lookup error
  (or the typed `E-SUT-REG-VERSION` in sutarti).
- The aliasing compatibility-shim test file (`tests/unit/test_semver_registry_compatibility.py`, 17 tests)
  encoded exactly this behaviour and was deleted (mandate-authorised); replaced by
  `tests/unit/test_registry_version_exactness.py` (10 tests).
- Chord CLI persona default in HITL CLI mode B tests moved from the aliased `analyst@1.0.0` expectation to
  the declared `Analyst@1.0` form.

### 1.3 Identity contract shape change (mandate items 4, 5)

- `build_identity_contract` payload gains an explicit `"version"` field; schema `x13.core.identity.v1` →
  `x13.core.identity.v2`. **Every identity contract hash changes.** Consumers of stored
  `identity_contract` payloads (metadata snapshots, replay sealing payloads, optimizer identity payloads)
  see the new shape. This is the documented identity contract transition; no reader in the estate parses
  schema-versioned payloads in a way that breaks (enforcement recomputes with the same function).
- Core hash spec tooling: `scripts/regenerate_core_hashes.py` write/validation aligned to
  `compute_identity_hash` (the function all enforcement surfaces use). Spec content unchanged
  (byte-identical to the committed spec). Any out-of-tree consumer that validated the spec with
  `canonical_hash` (none exists in-repo) would have been broken already.

### 1.4 Runtime/CLI behaviour

- Versionless `using` refs in assembly execution: previously resolved (defaulted/aliased); now raise loudly
  ("expected Name@Version" convention). Affected: assembly executor paths; tests declare versions.
- Shadow boundary validation (`context_builder`): keys carrying `@` probed strictly; versionless scena
  invocation targets are skipped (A4) — previously they were probed with fabricated versions via
  `validate_registry_entry` whose result was discarded; no user-visible success/failure change (probe
  result was discarded), only internal probing behaviour.
- HITL CLI default persona: `Analyst@1.0` (declared form) replaces the aliased `analyst@1.0.0` default in
  expectations.
- Sutarti precedence/resolution/verification: entries lacking `registry_version` — previously ranked with
  phantom `"0.0.0"` fallbacks and possibly matched — now fail closed (`E-SUT-REG-VERSION`,
  `RegistryVerificationError`, candidate exclusion) at precedence rank, version compatibility check, and
  strict projection. Delegation mode records and excludes rather than failing the whole projection.

### 1.5 Outputs that change

- Identity contract hashes (all entries) — schema v2.
- Golden X710 contract-wiring snapshot: alias-ghost keys removed (two keys).
- Envelope/replay sealing payloads embed declared version strings; hashes change where the declared version
  is not `major.minor.patch` (observed golden impact: none beyond X710; golden suite count unchanged).
- Memory capability/governance descriptors project the *declared* version (e.g. `1.0` stays `1.0`, no
  normalisation to `1.0.0`).

---

## 2. Call sites / CLI paths affected

- `chorais` CLI: `registry inspect` verified working post-change (exit 0). Registration-requiring commands
  now surface typed errors for versionless inputs instead of silently defaulting.
- Ensemble CLI `workspace --onboard` / chord `workspace-list` / `workspace-overlays`: workspace manifests
  must declare asset versions (fixture updated; production manifests with absent versions now fail).
- `sutarti` app surfaces: precedence/projection/resolution fail closed on absent `registry_version`.
- Discovery (production): versionless plugin entry points are skipped with a collected error rather than
  silently registered at `1.0.0` — a behavioural tightening for any deployed plugin lacking versions.

## 3. What did NOT change

- Canonical identity string rendering (`category:name@version`) — unchanged (ADR-0151 rendering alignment
  not authorised here).
- Addressability, consultation, trust, discovery-model doctrine, federation, replication, family constructs —
  untouched.
- `chorais/runtime/replay_contract.py` (`canonical_hash`, `_parse_semver`) — untouched.
- Protected-core catalog membership — the nine canonical ids and their semantics are unchanged.
- `spec/core/core-artefact-hashes-v1.json` — content unchanged (byte-identical to committed spec).

## 4. Residual (recorded, not changed)

- `chord/stdlib/loader.py` still fabricates `"version": "1.0.0"` for stdlib entries (~L736 and siblings) —
  pre-existing silent default outside the inventoried sites, with no failing test and latent (not
  test-visible) mismatch against name-carried versions. Flagged in D-REAL-CHO-5 §6 for authority
  disposition; changing it would move stdlib identity keys beyond the inventoried PC-2 scope.

## 5. Migration guidance

- Registrations: declare `identity_version` explicitly (or carry `@version` in the name, or rely on the
  category hook where one exists — e.g. `ScenaConfig.version`).
- Entry points: declare `version` in the entry-point definition.
- Manifests (pipes/chains/scenas/workspace assets): add the `version` field.
- Lookups: use the exact declared version string; no 2↔3-part cross-matching.
- Downstream consumers of identity contracts: expect schema `x13.core.identity.v2` with an explicit
  `version` payload field.
