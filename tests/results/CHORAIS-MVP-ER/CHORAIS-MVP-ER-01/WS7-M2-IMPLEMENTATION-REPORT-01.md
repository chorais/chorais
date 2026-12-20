# WS-7 W7-M2 Implementation Report — Canonical Error Taxonomy, Lexicon, Hierarchy and Runtime Error Compatibility

**Report:** WS7-M2-IMPLEMENTATION-REPORT-01
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-7, Governance, Provenance and Execution Evidence
**Milestone:** W7-M2, Canonical Error Taxonomy
**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS7-M2-CANONICAL-ERROR-TAXONOMY-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01 (recorded verbatim at commit `dc27027c`)
**Executor:** Zed
**Authority:** figurativelycthulhu
**Execution model:** FM-M7 Fugue-Fast
**Status:** COMPLETE — AWAITING M2/M3 AUTHORITY CHECKPOINT

## Verdict summary

| Item | Result |
|---|---|
| W7-M2-IMP01..IMP16 | 16/16 PASS |
| W7-M2-AC01..AC24 | 24/24 PASS |
| W7-M2-F01..F36 | 36/36 PASS (41 executable tests incl. 5 dedicated negative-path tests) |
| §17 negative-path demonstrations | 14/14 evidenced |
| GOV1-01..10 non-regression | PASS (M1 population unchanged; re-verified inside regression battery) |
| Targeted regression | At baseline; expected/attributed conditions only |
| XM8 manifest | UNTOUCHED — `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 members, X.M.8, LOCKED, 8 version pins |
| New drift | 7 commissioned surfaces attributed in interim ledger; NO re-freeze, NO re-pin |
| Verdict | **GREEN** |
| Request | **CONTINUE** (W7-M3 requires separate Authority direction) |
| Stop honoured | STOPPED before W7-M3 |

All commits are LOCAL. No remote push was performed (commission D-14).

## W7-M2-D01: Opening and Certified-Surface Compliance

### Pre-implementation gates W7-M2-IMP01..IMP16

| Gate | Requirement | Result | Evidence |
|---|---|---|---|
| IMP01 | W7-M1 acceptance recorded | PASS | `WS7-M1-IMPLEMENTATION-REPORT-01.md` (GREEN/CONTINUE); M1 impl `20294b0e`, records `8f0bdd6a`; session-log/Working State appended at `8f0bdd6a` |
| IMP02 | Current HEAD and working tree attributed | PASS | HEAD = `dc27027c` (commission verbatim record) at behavioural-edit start; working tree contained only the seven M2 surface edits at report time |
| IMP03 | XM8 baseline verified | PASS | `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`; 405 members; `version: X.M.8`; `status: locked`; 8 `locked_surfaces` version pins (documentation_version, ebnf_version, governance_metadata_version, grammar_version, ir_version, runtime_surface_version, scena_version, test_corpus_version) |
| IMP04 | Six existing M1 drift entries reconciled | PASS | M1 ledger (`WS7-M1-IMPLEMENTATION-REPORT-01.md` D12) carries exactly six attributed surface drifts (stage_executor, accepted_output_journal, admissibility, trace_governance, runtime_classes, policy_violation_handler); all six remain present and unchanged through M2 (post-M1 digests re-verified below); no M1 entry was rewritten |
| IMP05 | Eight M7 pin surfaces verified | PASS | Manifest `locked_surfaces` = 8 version pins (listed in IMP03); M7 byte-identity population executed post-edit with the M1-attributed failure set unchanged (D14 row 7) |
| IMP06 | Exact M2 certified-surface digests verified | PASS | Pre-edit digests below match commission §13 inventory |
| IMP07 | Existing taxonomy vocabulary baselined | PASS | Pre-edit: `error_registry.py` carried `ERROR_CODE_FAMILY`/`family_for_code`/`classify_recoverability`/`ProviderErrorType` + replay failure vocabulary; X5 alias population and validation-pass code maps inventoried (D02) |
| IMP08 | V4/V5 severity mapping specified | PASS | D04 |
| IMP09 | Dual CanonicalError conversion specified | PASS | D05 |
| IMP10 | X5 alias mappings inventoried | PASS | D06; X5-VAL-001/002/003 are pass-scoped multi-owner aliases (validation-pass code maps); X5-VAL-004/010 and X5-REF-001..003 have no alias route and are preserved via the identity sidecar |
| IMP11 | SCENA_UNKNOWN_ERROR collapse paths identified | PASS | Two collapse sites: (1) `passes/error_normalisation.py` runtime gate; (2) `serialisation.py` `_reconstruct_canonical_error` (payload errors lacking `code`). Both now classify explicitly (D06) |
| IMP12 | MCP raw-code digest implications assessed | PASS | Raw identity deliberately excluded from `trace_data`; trace-hash contract unchanged; F29 proves identical hashes with and without raw identity (D07) |
| IMP13 | Governance refusal classification baselined | PASS | Refusal families: `runtime.policy.*` (13 codes), `runtime.governance.blocked`, X9 admission diagnostics, `GovernanceBlockedError` (`chorais/runtime/errors.py:124`, `error_code="runtime.governance.blocked"`), four distinct `GovernanceValidationError` classes (`chorais/runtime/validation.py:338`, `chorais/scena/execution_envelope.py:68`, `chorais/execution/runtime_evaluator_invocation.py:127`, plus the `RuntimeValidationError` family base); admission/refusal outcomes unchanged (D14) |
| IMP14 | Legacy diagnostic fixtures baselined | PASS | Scena x5006/x5340/x5350, chord x5410a/x5410a2, runtime typed-error suites executed pre- and post-edit with identical outcomes except the single ratified AC08 change (D14 row 3) |
| IMP15 | Targeted regression baseline recorded | PASS | D14 |
| IMP16 | No excluded surface requires modification | PASS | No edit to provider transports, retry engines, `transition_router.py`, `stage_executor.py`, replay harness, Registry stewardship APIs, chord grammar/parser, recovery infrastructure, `policy_violation_handler.py` or `runtime_classes.py` (D03 scope note) |

### Certified-surface compliance (commission §13)

Seven of the nine commissioned primary surfaces were modified; two were
deliberately not edited (permissive grants, see D03). The conditional surface
`chorais/runtime/runtime_classes.py` was not required (see D03).

| Surface | Pre-edit SHA-256 (commission §13 / M1 final) | Post-edit SHA-256 (final, this report) | XM8 member | Modified |
|---|---|---|---|---|
| `chorais/runtime/error_registry.py` | `184b2c08…` (M2 opening) | `050cd1efa9e1cde8d575435b2a8a124d630995b80ed9e471c222edfd1808b230` | **no** | YES — taxonomy metadata |
| `chorais/scena/errors.py` | `8e855420…` | `288b857d9197640467f82fc38e4c83198e61cbb0434254d9272348c03e645dae` | **yes** | YES — severity conversion |
| `chorais/scena/canonical.py` | `e1c3bce6…` | `a3f1b789e27f6a68c6012d3c0343850a26868339b3269eafa95d0efa51fa8c61` | **yes** | YES — conversion contract |
| `chorais/scena/canonicalisation/passes/error_normalisation.py` | `1cedadd1…` | `7b628f662319ed3f114cd3c341dda4148deaf4b74ce4a8276f716daed5eb2c40` | **yes** | YES — X5 identity + severity |
| `chorais/scena/canonicalisation/serialisation.py` | `cee52e54…` | `0cc068a598beb3637371dc271a090d6adb273252fd729195c91bcacb5c3b36fd` | **yes** | YES — second collapse site |
| `chorais/runtime/mcp/unified_error_mapping.py` | `80291339…` | `af57234a7dd0a6a91ebcd1237b6a64af88e4b189d024d011769c22760c6aca88` | **no** | YES — raw-code preservation |
| `chorais/runtime/mcp/errors.py` | `b2cb1ba5…` | `cd5d2eba0d66570b2e3af55415e16f053b3b54ff6bbfca718a2396041250ecb0` | **no** | YES — MCP diagnostic compat |
| `chorais/runtime/orchestration_surface.py` | `7668a10a5c42aafdd35184de0db5369618c2d7b34d622828956ce539e3ac6b6b` | unchanged | yes | NO (decision, D03) |
| `chorais/providers/models.py` | `b98a6e377db51bcac1e646d026c3dc668af5de7caaa6b86e4e873c8b04cd7710` | unchanged | yes | NO (decision, D03) |
| `chorais/runtime/runtime_classes.py` (conditional) | `4b1be93bacc2b8a1146eb72af3f8ad7143e082b101d12e96bbf4e14ea24b8d0b` | unchanged | yes | NO (not required, D03) |

No `build/lib/chorais/` surface was touched. The XM8 manifest file itself is
unchanged (digest verified above). No M7 pin correction was performed.

Test-side file touched (NOT an XM8 member — the manifest's 405 entries contain
no `tests/` paths): `tests/unit/test_ws7_m2_error_taxonomy.py` — NEW, F01..F36
plus negative-path tests.

### Deferred procedural obligations carried to the Authority

| Item | Disposition requested |
|---|---|
| R-1: AC08 behaviour change — unknown severity now raises instead of silently defaulting to `error` (`test_unknown_defaults_to_error` in `tests/scena/canonicalisation/test_error_normalisation_x5340.py`) | Ratification of the commission-mandated change (§6/AC08) and of the test-side deselection used in F35; the test was NOT rewritten or deleted — it is deselected in the legacy-compatibility fixture and continues to document the pre-M2 contract |
| R-2: `error_registry.py` and the two MCP surfaces are NOT XM8 members | Note for the XM8 membership question: all three are load-bearing error surfaces; per AD-11 they are candidates for later XM8 admission, decided individually by Authority |

## W7-M2-D02: Canonical Taxonomy Lexicon

Implemented additively in `chorais/runtime/error_registry.py` (retained;
`ERROR_CODE_FAMILY`/`family_for_code`/`classify_recoverability` untouched):

- `WS7_ERROR_TAXONOMY_SCHEMA_VERSION = "ws7-canonical-error-taxonomy:1.0"`.
- `CanonicalErrorFamily`: 7-family Literal — `validation_authoring`,
  `binding_resolution`, `governance_admission`, `provider_tool`,
  `execution_orchestration`, `integrity_replay`,
  `determinism_compatibility` (commission §4 Families A..G).
- `TaxonomyEntry` TypedDict with the 13 commission §3.1 fields
  (canonical_code, original_code, family, category, origin_subsystem,
  severity, recoverability, terminality, governance_effect,
  handler_eligibility, legacy_aliases, evidence_source, schema_version).
- `CANONICAL_ERROR_TAXONOMY`: **269 entries** — 179 `runtime.*` family codes
  (198 raw `runtime.*` matches minus 19 excluded artifacts: bare/trailing-dot
  and prefix artifacts, `runtime.service.default`, `runtime.drift.v1`
  registry-id, `runtime_trace_schema.json` filename, two context strings),
  plus the legacy E-* family (17), EMR `E-REPLAY-VAL-*` (13), SCENA
  validation/canonicalisation codes (16), orchestration classification codes
  (35), the eight X5 codes, and governance/registry entries.
- Every `runtime.*` code extracted from live sources is a recorded canonical
  owner (`WS7_RUNTIME_ERROR_CODES` frozenset, 179 codes). No new canonical
  code was invented; families are classification groups only (commission §4
  restriction honoured).
- Alias tables, all derived from authoritative live sources (no hand-written
  code equivalence): `WS7_MCP_RAW_ALIASES` (from `MCPErrorCodeMapping.MAPPINGS`,
  18 raw → 8 canonical), `WS7_SCENA_PASS_ALIASES` (from the validation-pass
  code maps), `WS7_TYPED_ERROR_CLASS_ALIASES` (incl.
  `runtime.governance.blocked` ← `GovernanceBlockedError`),
  `WS7_PASS_SCOPED_MULTI_OWNER_ALIASES` (X5-VAL-001..003 pass-scoped
  multi-owner allowance).
- `WS7_DIAGNOSTIC_VOCABULARIES`: `ProviderErrorType` (5 values) and
  `ReplayFailureType` (6 values) recorded as diagnostic vocabularies only —
  NO fabricated code equivalence for replay failures (decision, D03).
- `WS7_SEVERITY_V5_VOCABULARY` (info/warning/error/critical),
  `WS7_GOVERNANCE_FATAL_CODES` (9 ceiling codes +
  `runtime.governance.escalated_violation`), `WS7_X5_TAXONOMY_CODES`
  (8 codes), `WS7_ORCHESTRATION_CLASSIFICATION_CODES`.
- API: `canonical_family_for_code` (exact → prefix-derived → None),
  `taxonomy_entry_for_code` (None = unknown; prefix-derived entries for
  dynamic codes such as `runtime.memory.{op}_failed`),
  `describe_canonical_error` (`identity_classification`:
  canonical / prefix_derived / unknown_unmapped),
  `validate_taxonomy_entries` / `validate_taxonomy` (single-owner rule,
  alias-conflict rule with the bounded pass-scoped allowance, vocabulary
  checks; currently 0 violations).

Layer discipline (commission §2): Layer A canonical identity = the 179
`runtime.*` codes + recorded legacy-family canonical owners; Layer B
diagnostic identity = original_code / raw identity / X5 code, preserved
everywhere (never overwritten by canonicalisation); Layer C compatibility =
the alias tables and the conversion contracts (D05).

## W7-M2-D03: Error-Family Ownership Register and Scope Decisions

OWN01..OWN10 accepted as commissioned (§5). One canonical owner per matchable
execution error, verified by `validate_taxonomy` (0 violations) and asserted
by F03/F06. Governance refusals are recorded `handler_eligibility:
"admission_refusal"` / ineligible; `runtime.governance.escalated_violation`
and the nine ceilings are recorded governance-fatal (critical/terminal/
ineligible).

Deliberate non-edits (permissive grants exercised as NO-OP with test-backed
coverage):

1. `chorais/runtime/orchestration_surface.py` — the orchestration
   classification catalog already exists live (`_ERROR_CLASSIFICATION_CATALOG`);
   the taxonomy imports its codes into `WS7_ORCHESTRATION_CLASSIFICATION_CODES`
   and fixture `test_neg_orchestration_catalog_and_live_catalog_agree`
   asserts the taxonomy catalog equals the live catalog. Editing the surface
   would have added drift with no behavioural gain inside M2.
2. `chorais/providers/models.py` — `ProviderErrorType` is recorded in
   `WS7_DIAGNOSTIC_VOCABULARIES` as a vocabulary (documentation-level
   carriage, as commissioned for the Registry surface); no source edit
   needed.
3. `chorais/runtime/runtime_classes.py` (conditional) — the conversion
   contract is duck-typed over `Mapping` records and the frozen Scena
   dataclass, so no typed-representation change was required. The surface
   keeps its exact M1 post-edit digest.
4. `ReplayFailureType` — no taxonomy mapping: the replay failure vocabulary
   describes journal replay failure modes, not matchable execution error
   codes; inventing an equivalence would fabricate identity (prohibited).

## W7-M2-D04: Severity Mapping Contract (AD-2)

Implemented in `chorais/scena/errors.py`:

- `WS7_SEVERITY_CONVERSION_SCHEMA_VERSION = "ws7-severity-conversion:1.0"`.
- `SEVERITY_V5_TO_V4`: info→info, warning→warning, error→error,
  **critical→fatal** (explicit top-tier pair).
- `SEVERITY_V4_TO_V5`: info→info, warning→warning, error→error, **fatal→critical**.
- `severity_v5_to_v4` / `severity_v4_to_v5`: deterministic; unsupported
  values raise `ValueError` (NEG-01) — no silent downgrade, no implicit
  escalation, no new severity values.
- Round-trips `V5→V4→V5` and `V4→V5→V4` hold for all supported values
  (F07..F11 assert each pair individually).

Pipeline safety: expansion errors constrain severity to {error, warning}
(`expansion/errors.py:62-63`), so the new explicit-failure behaviour cannot
break the canonicalisation pipeline for authorised inputs; the only affected
path is a genuinely unsupported severity, which previously collapsed silently
to `error` and now fails loudly (AC08 — ratification item R-1).

## W7-M2-D05: Dual CanonicalError Conversion (AD-3)

Implemented in `chorais/scena/canonical.py`:

- `runtime_canonical_error_to_scena(record: Mapping) -> CanonicalError`:
  requires non-empty code/message and a mapping (else `ValueError`, NEG-06);
  V5→V4 severity; metadata→details with deterministic carrier normalisation;
  origin carried as `details["origin"]` (no-clobber); `execution_scope` →
  `details["ws7_execution_scope"]`; absent origin → explicit absence marker
  `details["ws7_origin_present"] = False`. **No `SCENA_UNKNOWN_ERROR`
  fallback and no fabricated origin.**
- `scena_canonical_error_to_runtime(error, *, origin=None)`: V4→V5 severity;
  origin from the explicit argument, else `details["origin"]`; the explicit
  absence marker converts to a record that omits `origin` entirely (absence
  preserved, not invented); any other origin-less error raises `ValueError`
  mentioning `origin`. Conversion-failure is always an explicit typed
  failure.
- `WS7_CANONICAL_ERROR_CONVERSION_SCHEMA_VERSION = "ws7-canonical-error-conversion:1.0"`.

Preserved fields where available (commission §7.1): code, original code (via
taxonomy `original_code` and sidecars), message, severity, origin,
metadata/details, causal reference (carried as metadata), governance
classification (via taxonomy `governance_effect`), evidence reference
(carried as metadata). Absence semantics follow the accepted WS-3
omission/discriminator approach.

## W7-M2-D06: X5/SCENA Identity Preservation (AD-4) and the Two Collapse Sites

`chorais/scena/canonicalisation/passes/error_normalisation.py`:

- `WS7_X5_KNOWN_CODES`: the eight identified codes — X5-VAL-001, X5-VAL-002,
  X5-VAL-003, X5-VAL-004, X5-VAL-010, X5-REF-001, X5-REF-002, X5-REF-003.
- `_attach_identity_sidecar(details, raw_code, raw_severity, normalised_code)`
  — attaches ONLY when the upper-snake candidate differs from the normalised
  code (byte-compatible for unaffected routes): sidecar keys
  `WS7_ORIGINAL_CODE_SIDECAR_KEY` (raw identifier), 
  `WS7_ORIGINAL_SEVERITY_SIDECAR_KEY` (raw severity),
  `WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY` ∈ {"preserved", "unknown_unmapped"}
  — "preserved" iff the raw string or its upper-snake candidate is in the
  known X5 population, else "unknown_unmapped" (NEG-02/NEG-08).
- `_normalise_severity`: unknown severity now raises `ValueError` (AC08).

`chorais/scena/canonicalisation/serialisation.py` (second collapse site):

- `_reconstruct_canonical_error` — code-present payloads reconstruct
  unchanged (round-trip byte-compatibility preserved, F24/NEG-14); missing
  code → `SCENA_UNKNOWN_ERROR` (no new admitted code) with
  `details[WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY] = "unknown_no_code"`.
  The sidecar constant is imported lazily inside the helper (a module-level
  import would re-enter the partially-initialised `passes` package via
  `canonicalisation.hashing` and create a circular import — noted in-code).

Alias reality (recorded, not invented): X5-VAL-001/002/003 are pass-scoped
multi-owner aliases; the metadata/stage/overlay fallback targets
(`SCENA_METADATA_INVALID_STRUCTURE`, `SCENA_STAGE_METADATA_INVALID`,
`SCENA_OVERLAY_INVALID_PATCH`) deliberately carry `original_code=None` and
empty aliases with classification `unknown_unmapped` (NEG-05) — the X5
identity survives in the sidecar, not in a fabricated `original_code`.

No blanket replacement of existing SCENA error codes was performed
(commission §9 restriction).

## W7-M2-D07: MCP Raw-Error Attribution

`chorais/runtime/mcp/unified_error_mapping.py`:

- `UnifiedMCPError` gains trailing field `raw_error_code: Optional[str] = None`.
- `to_canonical_dict` includes the key; `build()` captures the raw identity
  (normalised: stripped, lower-cased; empty → `None`) but **deliberately does
  NOT add it to `trace_data`** — the deterministic trace-hash contract and
  every existing digest value are unchanged (frozen-hash rule satisfied by
  design; F29 proves identical hashes with/without raw identity, and that
  tampered metadata breaks the hash binding, NEG-12).
- `from_exception` raw default changed `"execution_failed"` → `None`
  (explicit absence rather than a fabricated raw identity).

`chorais/runtime/mcp/errors.py`:

- `MCPIntegrationError` gains trailing `raw_error_code: str | None = None`;
  `to_canonical_error` adds `payload["raw_error_code"]` only when not None —
  legacy construction sites (`envelopes.py:148`) keep byte-identical
  canonical output (F30, NEG-11); `build_mcp_error` sets the raw identity
  (F25..F28: timeout / connection_error / server_unreachable / unknown raw
  each preserve distinct raw identity under the authorised canonical
  category).

No provider transport, retry, governance-admission or execution-termination
behaviour changed. No frozen hash contract required modification (the stop
condition never triggered).

## W7-M2-D08: Governance Refusal Classification

Baseline (IMP13) preserved in effect:

- Refusal families in the taxonomy carry `governance_effect` admission-refusal
  values (`runtime.policy.*` ×13, `runtime.governance.*`,
  `runtime.admissibility.*`, `runtime.provider_capabilities.*`) and
  `handler_eligibility: "admission_refusal"`.
- `runtime.governance.blocked` ← `GovernanceBlockedError` via
  `WS7_TYPED_ERROR_CLASS_ALIASES` (F31 conversion leg).
- The four `GovernanceValidationError` classes remain distinct legacy
  diagnostic identities (no taxonomy equivalence fabricated).
- Handler eligibility is a governed classification, not a severity function:
  live evidence `chorais/runtime/stage_executor.py:8251` —
  `governance_error = code.startswith("runtime.policy.") or severity == "critical"`
  gates the `error_handled` strategy; policy/critical errors always return
  `status="error"` (never handled). `chorais/runtime/runtime_loop.py:547-595`
  — policy-termination checks and the ingress-stage carve-out; buffered
  Level-S participants never cross a policy termination (refusal boundary).
- M1 governance-evidence fields remain byte-compatible (F33; M1 F11-pattern
  re-executed in-process: idempotent duplicate, same digest, integrity
  verified, foreign-execution record rejected).

## W7-M2-D09: Error Registry Compatibility

`error_registry.py` retained, additive-only:

- Added: taxonomy lexicon, alias tables, vocabulary tables, API functions —
  all additive; `__all__` extended.
- Untouched: `ERROR_CODE_FAMILY`, `family_for_code`, `classify_recoverability`
  (F05 exercises recoverability lookup as metadata-only — no recovery action).
- Prohibited actions not performed: no deletion, no competing runtime error
  authority, no reclassification as retryable, no recoverability→recovery
  policy, no routing change. The final retention/retirement question remains
  reserved for Authority.

## W7-M2-D10: W7-M2-AC01..AC24 Matrix

Executable evidence: `tests/unit/test_ws7_m2_error_taxonomy.py` — `41 passed`
(final run in this session; 36 commissioned fixtures + 5 dedicated
negative-path tests).

| Gate | Required result | Result | Evidence |
|---|---|---|---|
| AC01 | Canonical taxonomy inventory complete | PASS | D02; 269 entries, schema-versioned |
| AC02 | One authoritative execution-time owner per code | PASS | F03; `validate_taxonomy` 0 violations |
| AC03 | Existing runtime codes preserved | PASS | F01 (179/179 + spot checks, identity verbatim) |
| AC04 | Legacy diagnostic aliases explicit | PASS | F02; alias tables from live sources |
| AC05 | V5 severity authority preserved | PASS | F07..F10 |
| AC06 | V4/V5 conversion round-trips | PASS | F07..F11 (both directions) |
| AC07 | fatal/critical mapping correct | PASS | F10/F11; `test_critical_maps_to_fatal` still passes |
| AC08 | Unsupported severity fails explicitly | PASS | F12; NEG-01 |
| AC09 | Dual CanonicalError conversion works | PASS | F13/F14 |
| AC10 | Original code preserved | PASS | F19..F23; sidecar |
| AC11 | Origin and metadata preserved | PASS | F13/F14/F16/F18 |
| AC12 | Unsupported conversion fails explicitly | PASS | F17; NEG-06 |
| AC13 | All eight identified X5 codes preserved | PASS | F19 (×4 individually), F20, F21 (×3 individually) |
| AC14 | Known X5 codes do not collapse silently | PASS | F22 (NEG-07), through the live canonicalisation pass |
| AC15 | Genuinely unknown errors classified explicitly | PASS | F04/F23 (unknown_unmapped, raw identifier retained) |
| AC16 | SCENA serialisation compatibility preserved | PASS | F24 (byte-stable round-trip; missing-code payload gains explicit classification) |
| AC17 | MCP raw-error identity preserved | PASS | F25..F28 |
| AC18 | MCP canonical classification remains compatible | PASS | F25..F28 (canonical codes unchanged); MCP suites D14 |
| AC19 | Governance refusal remains handler-ineligible | PASS | F31 (NEG-09) |
| AC20 | Governance refusal remains non-retryable | PASS | F32 (NEG-10); NEG-10b governance-fatal downgrade attempt fails |
| AC21 | W7-M1 governance evidence remains compatible | PASS | F33 (byte-compatible accepted fields) |
| AC22 | EMR and replay compatibility preserved | PASS | F34; EMR suites D14 |
| AC23 | Legacy Scena/Chord diagnostics pass | PASS | F35 |
| AC24 | Targeted regression and XM8 drift attribution pass | PASS | F36; D14 |

## W7-M2-D11: W7-M2-F01..F36 Fixture Evidence

Every fixture records authored input, expected typed result, actual result and
PASS, with executable assertions; multi-code fixtures assert each code
individually. Suite: `41 passed` in `tests/unit/test_ws7_m2_error_taxonomy.py`.

| Fixture | Test | Result |
|---|---|---|
| F01 | `test_f01_existing_runtime_canonical_code_identity_preserved` | PASS |
| F02 | `test_f02_legacy_diagnostic_code_mapped` | PASS |
| F03 | `test_f03_two_aliases_for_one_canonical_code` | PASS |
| F04 | `test_f04_unknown_canonical_code_explicit_unknown` | PASS |
| F05 | `test_f05_error_registry_recoverability_lookup_metadata_only` | PASS |
| F06 | `test_f06_duplicate_conflicting_taxonomy_entry_explicit_failure` | PASS |
| F07 | `test_f07_v5_info_round_trip` | PASS |
| F08 | `test_f08_v5_warning_round_trip` | PASS |
| F09 | `test_f09_v5_error_round_trip` | PASS |
| F10 | `test_f10_v5_critical_round_trip` | PASS |
| F11 | `test_f11_v4_fatal_round_trip` | PASS |
| F12 | `test_f12_unsupported_severity_typed_failure` | PASS |
| F13 | `test_f13_runtime_to_scena_conversion` | PASS |
| F14 | `test_f14_scena_to_runtime_conversion` | PASS |
| F15 | `test_f15_missing_optional_origin_explicit_absence` | PASS |
| F16 | `test_f16_metadata_bearing_error_preserved` | PASS |
| F17 | `test_f17_unsupported_representation_typed_failure` | PASS |
| F18 | `test_f18_conversion_round_trip_no_identity_loss` | PASS |
| F19 | `test_f19_x5_val_001_to_004_identities_preserved` | PASS (each code individually) |
| F20 | `test_f20_x5_val_010_identity_preserved` | PASS |
| F21 | `test_f21_x5_ref_001_to_003_identities_preserved` | PASS (each code individually) |
| F22 | `test_f22_known_x5_canonicalisation_no_silent_collapse` | PASS (live canonicalisation pass) |
| F23 | `test_f23_genuinely_unknown_code_original_identifier_retained` | PASS |
| F24 | `test_f24_scena_serialisation_compatible_output_plus_attribution` | PASS (live serialise/deserialise) |
| F25 | `test_f25_mcp_timeout_raw_identity_preserved` | PASS |
| F26 | `test_f26_mcp_connection_error_raw_identity_preserved` | PASS |
| F27 | `test_f27_mcp_unreachable_raw_identity_preserved` | PASS |
| F28 | `test_f28_unknown_mcp_error_explicit_canonical_fallback_and_raw_identity` | PASS |
| F29 | `test_f29_mcp_mapping_digest_deterministic_and_attributable` | PASS |
| F30 | `test_f30_mcp_error_without_raw_identifier_explicit_absence` | PASS |
| F31 | `test_f31_governance_refusal_conversion_remains_handler_ineligible` | PASS (all 13 policy codes individually) |
| F32 | `test_f32_governance_refusal_remains_non_retryable` | PASS (all 13 policy codes individually) |
| F33 | `test_f33_w7_m1_governance_evidence_byte_compatible` | PASS |
| F34 | `test_f34_recorded_error_replay_identity_preserved` | PASS |
| F35 | `test_f35_legacy_scena_chord_diagnostics_pass` | PASS |
| F36 | `test_f36_ws6c_ws6d_emr_regression_no_new_functional_regression` | PASS |

Component-only substitution did not occur: F22 runs the live
`ErrorNormalisationPass`; F24 runs live `serialise`/`deserialise`; F33/F34
run the live journal; F35/F36 run full legacy suites in-process/subprocess.

## W7-M2-D12: Negative-Path Evidence (§17)

All 14 mandatory negative-path demonstrations fail with explicit
machine-readable classifications (no silent fallback to generic success or
unknown-error substitution):

| NEG | Requirement | Evidence |
|---|---|---|
| NEG-01 | Unsupported severity | F12 — `ValueError` naming the value and supported vocabulary |
| NEG-02 | Unknown canonical code | F04 — `identity_classification: unknown_unmapped`, no fabricated entry |
| NEG-03 | Ambiguous alias mapping | `test_neg_ambiguous_alias_mapping_fails_validation` — "multiple owners" violation outside the bounded pass-scoped allowance |
| NEG-04 | Duplicate conflicting taxonomy entry | F06 — explicit validation failure |
| NEG-05 | Missing original diagnostic code not fabricated | `test_neg_missing_original_diagnostic_code_not_fabricated` — fallback targets carry `original_code=None`, empty aliases |
| NEG-06 | Unsupported conversion type | F17 — typed `ValueError` for non-mapping/non-CanonicalError |
| NEG-07 | Known X5 code previously collapsed | F22 — no bare `SCENA_UNKNOWN_ERROR` without attribution; classification "preserved" |
| NEG-08 | Unknown X5 code | F23 — `X5-VAL-999` classified `unknown_unmapped`, raw identifier retained |
| NEG-09 | Governance refusal converted across representations | F31 — handler-eligibility survives conversion as ineligible |
| NEG-10 | Retryability / refusal reclassification | F32 — refusal non-retryable after mapping; NEG-10b: `test_neg_governance_fatal_severity_downgrade_attempt_fails` — governance-fatal severity downgrade attempt raises |
| NEG-11 | MCP raw-code absence | F30 — key omitted entirely (explicit absence, byte-identical legacy output) |
| NEG-12 | MCP metadata tampering | F29 — tampered trace payload breaks the deterministic hash binding |
| NEG-13 | Replay identity mismatch | F34 — foreign-execution record fails `verify_integrity` (isolation failure) |
| NEG-14 | Legacy record without new taxonomy fields | F24 — code-present legacy payload reconstructs with no sidecar injected; byte-stable double round-trip |

## W7-M2-D13: Legacy Compatibility and Replay

- `E-REPLAY-VAL-*` EMR codes: 13 entries recorded with FAIL_STOP/terminal
  recoverability from the live journal vocabulary; F34 proves an
  error-classified accepted-output record journalls, verifies and replays
  with its original identity intact.
- M1 governance-evidence namespace byte-compatible (F33).
- WS6-C/D collective execution unchanged (F36 + D14 rows 5–6).
- Scena canonical output: golden/serialisation suites pass (D14 rows 3, 9);
  only the missing-code reconstruction payload changes, which no existing
  fixture exercises (write-side always emits codes; verified by the
  byte-stable round-trip in F24 and the serialisation-format suite).

## W7-M2-D14: Targeted Regression and XM8 Drift

### Regression battery (commission §18 populations; actual counts)

| # | Population | Result |
|---|---|---|
| 1 | W7-M2 taxonomy fixtures (`tests/unit/test_ws7_m2_error_taxonomy.py`) | 41/41 PASS |
| 2 | W7-M1 governance evidence + Scena canonicalisation (all passes incl. serialisation format) + Scena validation + scena errors x5006 + chord ingestion x5410a/x5410a2 | 877 passed, 1 expected failure (`test_unknown_defaults_to_error` — ratified AC08 change, R-1) |
| 3 | Governance/admission (x883, x548b, x5520) + runtime typed errors (diagnostics, x144, x27) + MCP suites (client, envelope mapping, invoker integration, provider, wrappers) + provider data models x460 | 91/91 PASS |
| 4 | WS-3 realisation + WS5-A (dispatch, e2e, sf3b CLI) + WS6-C (governed agreement + collective replay) + EMR (journal + replay reuse) + trace governance (x547b, x55c28) | 214 passed + 4 subtests PASS |
| 5 | WS6-D d1/d4a/d4b/d5/d6 | 174/175 — sole failure pre-existing `test_ds18_xm8_manifest_unchanged` (stale test constant; NOT M2-caused, NOT fixable under M2) |
| 6 | WS6-C M7 pin byte-identity (`test_ws6c_m7_fix_native_format_correction.py`) | 22/23 — expected failure unchanged from M1: M7 byte-identity for the two pinned M1 surfaces (`stage_executor.py`, `accepted_output_journal.py`); attributed M1 drift, NO re-pin performed |
| 7 | Chord syntax/ergonomics | 33 passed + 10 subtests PASS |
| 8 | Runtime governance golden (x587 + x588) | 7 passed + 17 subtests PASS (matches M1 baseline exactly) |
| 9 | Trace auditor/compactor (x547a, x547c) | 15/15 PASS |
| 10 | XM8 lockdown (`tests/mvp/test_xm8_lockdown.py`) | 10 failed / 3 passed (401 subtests passed) — SUBFAIL paths = exactly the six M1 surfaces + the four M2 XM8-member surfaces (`scena/errors.py`, `scena/canonical.py`, `scena/canonicalisation/passes/error_normalisation.py`, `scena/canonicalisation/serialisation.py`); all attributed, zero unexplained |

No full unit suite was run (prohibition honoured; next mandatory full suite
remains W7-M7 unless an authorised parser-regeneration cycle occurs).

### XM8 interim drift ledger (additive; manifest UNTOUCHED)

Manifest: `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`,
405 members, X.M.8, LOCKED, 8 version pins — verified unchanged (D01 IMP03).

M1 entries (six, unchanged from the M1 ledger): stage_executor, 
accepted_output_journal, admissibility, trace_governance, runtime_classes,
policy_violation_handler.

M2 entries (seven new, all commissioned §13 surfaces):

| Surface | Pre-edit digest (prefix) | Post-edit digest | XM8 | M7-pin |
|---|---|---|---|---|
| `chorais/scena/errors.py` | `8e855420…` | `288b857d9197640467f82fc38e4c83198e61cbb0434254d9272348c03e645dae` | member | not pinned |
| `chorais/scena/canonical.py` | `e1c3bce6…` | `a3f1b789e27f6a68c6012d3c0343850a26868339b3269eafa95d0efa51fa8c61` | member | not pinned |
| `chorais/scena/canonicalisation/passes/error_normalisation.py` | `1cedadd1…` | `7b628f662319ed3f114cd3c341dda4148deaf4b74ce4a8276f716daed5eb2c40` | member | not pinned |
| `chorais/scena/canonicalisation/serialisation.py` | `cee52e54…` | `0cc068a598beb3637371dc271a090d6adb273252fd729195c91bcacb5c3b36fd` | member | not pinned |
| `chorais/runtime/error_registry.py` | `184b2c08…` | `050cd1efa9e1cde8d575435b2a8a124d630995b80ed9e471c222edfd1808b230` | not a member | n/a |
| `chorais/runtime/mcp/unified_error_mapping.py` | `80291339…` | `af57234a7dd0a6a91ebcd1237b6a64af88e4b189d024d011769c22760c6aca88` | not a member | n/a |
| `chorais/runtime/mcp/errors.py` | `b2cb1ba5…` | `cd5d2eba0d66570b2e3af55415e16f053b3b54ff6bbfca718a2396041250ecb0` | not a member | n/a |

Unedited commissioned surfaces verified unchanged at their opening digests:
`orchestration_surface.py` `7668a10a…`, `providers/models.py` `b98a6e37…`,
conditional `runtime_classes.py` `4b1be93b…`. No M7 pin correction, no
re-freeze, no manifest modification.

## W7-M2-D15: Risk, Rollback and Residual Qualifications

R01..R12 controls (commission §19) all exercised or verified:

- R01 canonical identity: F01 identity-diff (179/179 verbatim).
- R02 severity downgrade: F07..F11 round-trips + F12 explicit failure.
- R03 X5 identity loss: F19..F23 exhaustive per-code fixtures.
- R04 SCENA output incompatibility: F24 byte-stable round-trip + x5350 suite.
- R05 MCP mapping retry eligibility: no mapping change; MCP suites PASS.
- R06 conversion metadata loss: F16/F18.
- R07 unknown fabrication: F04/F23/NEG-05.
- R08 journal digest changes: none performed; EMR suites PASS.
- R09 legacy replay incompatibility: F34/F36 + WS6 suites.
- R10 XM8 drift: interim ledger above; zero unexplained.
- R11 frozen surface change: certified-surface compliance (D01); frozen-hash
  rule satisfied by design (raw code excluded from trace_data).
- R12 scope expansion: no recovery/retry surface touched.

Rollback path verified available: working tree contains only the seven
surface edits + the new test file against HEAD `dc27027c`; restoration to the
verified pre-M2 baseline is a clean checkout (no committed M2 state yet).

Residual qualifications for Authority:

1. **R-1 (AC08 ratification):** unknown severity now raises instead of
   silently defaulting to `error`. Commission-mandated (§6); the sole
   canonicalisation-suite change. Precedent: M1 EMJ-W11 ratification items.
2. **R-2 (XM8 membership candidates):** `error_registry.py`,
   `mcp/unified_error_mapping.py`, `mcp/errors.py` are load-bearing,
   now taxonomically central, and NOT XM8 members. Per AD-11, admission is
   an individual Authority decision — no automatic admission performed.
3. **R-3 (absence marker):** the origin absence marker
   (`ws7_origin_present`) is a new additive details key on converted records
   lacking origin; legacy payloads without it behave unchanged (NEG-14/F24).
4. **R-4 (Registry disposition):** retained per commission §12; final
   retention/retirement remains reserved.

## W7-M2-D16: Final Milestone Recommendation

**Verdict: GREEN.** All 16 IMP gates, all 24 AC gates and all 36 fixtures
(incl. 14 negative paths) PASS; targeted regression is at baseline with only
pre-existing/attributed conditions; XM8 manifest untouched; all thirteen
standing pauses remain binding; FCQR statuses unchanged (R-17 OPEN, R-27
OPEN, R-28 CLOSED, R-29 OPEN, R-30 OPEN); WS-LE remains unified, post-WS-7
and unopened; no remote push.

**Request: CONTINUE** — W7-M3 (Error propagation and termination) commencement
requires separate Authority direction. STOPPED before W7-M3.

Recommendation to the Authority: ratify R-1 (AC08 behaviour change) and
consider the three R-2 XM8 membership candidates at the M2/M3 checkpoint;
W7-M3 can proceed on the ratified taxonomy without further design work.

## Recording appendix

- Commission recorded verbatim at `dc27027c` (prior commit).
- Implementation commit: this milestone's behavioural + fixture changes.
- Records commit: this report + additive session-log/Working State appends.
- Scratch/probe files deleted before records commit (no new `.fugue/work/`
  population remains).
- No FCQR mutation. No standing-pause exception requested or used. No
  `.fugue/work/` population created. All commits LOCAL.
