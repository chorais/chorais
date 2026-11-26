# D-REAL-CHO-18 — Implementation Changes (PC-4, Addressability Layer And Designation)

Commission: REAL-CHO-04 · Programme: REGISTRY-ARCHITECTURE · Track B Chorais · Design basis: D-REAL-CHO-16 (addressability layer §2–§7), D-REAL-CHO-17 (designation model §3–§6)

---

## 1. Execution method

Changes were applied in four stages: (1) the two new governed modules (`designation.py`, `addressability.py`) were implemented standalone with no runtime dependencies beyond PC-2 identity surfaces; (2) the allowlist reconciliation re-sourced the two trust-surface token sets from the frozen designation registry; (3) the hub-builder legacy-bootstrap labelling was applied at the two synthetic `registry-hub` sites; (4) the three-file test suite and lockdown re-freeze were executed. Identity surfaces (`core_identity.py`, `registry/base_registry.py`), admission surfaces (pipeline, terminology), and trust predicates were **not modified** — the reconciliation changes only *where the token sets are declared from*, never what they contain or how they are compared.

## 2. New modules

| Path | Kind | Content | Mapped AC / scope |
|---|---|---|---|
| `chorais/designation.py` | New production module (M-C7) | Designation model: `Designation`, `DesignationOrigin` (`LEGACY_BOOTSTRAP_RECONCILED` / `AUTHORITY_DECLARED`), `DesignationStatus` (`DECLARED`/`UNDECLARED`), frozen declared registry (`DECLARED_DESIGNATION_TOKENS` = the four reconciled allowlist tokens, `registry-hub` carrying the V-C3/U-4 legacy-bootstrap note), exact-token fail-closed classification (`classify_designation`, `require_declared` — X7550), resolution (`resolve_designations`), runtime arbitration (`arbitrate_designations`: RESOLVED / UNDESIGNATED / CONFLICT / FAIL_CLOSED — X7551 conflict, no silent winner), non-widening constants (`DESIGNATION_NON_WIDENING`, no mutation API, `assert_designation_registry` guard — X7553 posture), deterministic snapshot. `grants_nothing=True` is a structural invariant of every `Designation` | AC-RCHO4-2, AC-RCHO4-3, AC-RCHO4-4 |
| `chorais/addressability.py` | New production module (M-C6) | ADR-0152 identity → reference → locator tiering: `AddressabilityTier`, `AddressabilityReferenceKind` (canonical / qualified / composed / shorthand / unversioned / malformed), fail-closed reference parsing and resolution (`parse_addressability_reference` — X7500; `resolve_addressability_reference` — X7501 shorthand-unresolved, X7502 version-conflict), injected-lookup locator resolution (`resolve_addressability_locator` — X7503; no registry consultation subsystem), exact-canonical chain validation (`validate_addressability_chain` — X7504). `DISCOVERY_EXPRESSION_TIER_OUT_OF_SCOPE = True` records the excluded fourth tier. Canonical forms are computed exclusively by PC-2 surfaces (`canonical_entry_identity`, `resolve_identity_version`) | AC-RCHO4-1, AC-RCHO4-9 |

## 3. Reconciliation edits (existing files)

| Path | Edit | Why | Behaviour delta |
|---|---|---|---|
| `chorais/admission_security_gate.py` | `_AUTHORITATIVE_TRUSTED_AUTHORITIES` re-sourced from `chorais.designation.LEGACY_BOOTSTRAP_DESIGNATION_TOKENS`; import added; module docstring gains the reconciliation note (allowlist = declared legacy-bootstrap designations; designation grants nothing; X.8.4.1 classification predicate unchanged; T1 dormant `"discovery"` keep re-annotated) | V-C3/U-4 determination: the allowlist is legacy runtime bootstrap behaviour, not an Authority Domain. Reconciliation by declaration (retirement impossible — would change trust classification) | **None** — the frozenset contents are identical; `_classify_authoritative_trust` untouched; outcomes byte-identical (D-19 §1, x148 suite) |
| `chorais/scena/execution_envelope.py` | `_TRUSTED_AUTHORITIES` re-sourced from the same designation constant; import added; labelling comment | Same reconciliation for the X.8 binding-trust assessment surface | **None** — `_assess_binding_trust` untouched; classification outcomes byte-identical |
| `chorais/execution/admission.py` | Legacy-bootstrap labelling comments at the two synthetic `"registry-hub"` sites (`_authoritative_gate_for_manual_registration` payload `signature_authority`; `_operational_manual_security_contract` `trust_authority` default) | Registry-hub is "Legacy Bootstrap Behaviour to be reconciled during PC-4": tokens retained (retiring would drop manual registrations to UNTRUSTED/BLOCK — prohibited trust change); now labelled as declared legacy-bootstrap designations at the point of use | **None** — comment-only; emitted payloads byte-identical (golden suite matched baseline exactly) |

No other production file was touched. `core_identity.py`, `registry/base_registry.py`, the admission pipeline, compatibility/provenance/federation surfaces, and `docs/adr/`, `docs/spec/**`, `.fugue/history/**`, `.fugue/state/**` are untouched.

## 4. New test files

| Path | Tests | Coverage |
|---|---|---|
| `tests/unit/test_addressability_layer_x145.py` | 39 | Tier model; discovery-expression exclusion; reference-form classification (incl. case preservation, malformed fail-closed matrix); fail-closed resolution (X7501 shorthand, X7502 conflict); locator resolution via injected lookup (X7503) with no-registry-state proof; chain validation (X7504, exact-canonical match, no implicit equivalence); identity-surface delegation |
| `tests/unit/test_designation_model_x147.py` | 26 | Frozen registry composition; `grants_nothing` invariant (construction guard); registry-hub legacy-bootstrap labelling; non-widening (guard detects widening and runtime tampering; no mutation API); exact-token classification with case-variant/alias rejection (no implicit equivalence); resolution splitting; arbitration outcomes incl. conflict fail-closed; deterministic payload |
| `tests/unit/test_designation_reconciliation_x148.py` | 15 | Allowlist↔designation bijection for both trust surfaces; trust preservation (all four tokens TRUSTED/ACCEPT; undeclared/case-variant dispositions; guest posture unchanged; scena binding trust unchanged both ways); admission preservation (hub-builder manual registration with `registry-hub`, `trust_authority` payload unchanged, identity fields unchanged); identity preservation (fail-closed versioning, canonical identity, `x13.core.identity.v2` schema); designation-confers-nothing proof |

**80 new tests total** — the sole source of the unit-suite count delta (9022 → 9102).

## 5. Regenerated assets

**None.** The golden suite matched its baseline exactly (307 passed / 19 deselected, D-19 §1): no emitted payload shape or value changed, so no golden block, generator-owned doc, or derived hash required regeneration. No record under `tests/results/**`, `archive/**`, `.fugue/history/**` was touched.

## 6. Lockdown re-freeze

`tests/fixtures/mvp/lockdown_manifest.json` re-frozen via evidence script `xm8-refreeze-REAL-CHO-04.py` (alongside these deliverables, following the REAL-CHO-03 loud-refreeze precedent): **3 edited entries re-pinned** (`chorais/admission_security_gate.py`, `chorais/scena/execution_envelope.py`, `chorais/execution/admission.py`); no renames; **membership unchanged 397 → 397**; `version`/`status`/`locked_surfaces` asserted unchanged; rebaseline ledger entry `real_cho_04_addressability_refreeze` recorded. The two new governed modules are **not** manifest-pinned (membership preserved; new-surface pinning routed as RQ-D-3, D-17 §7 A-D-5).

## 7. Execution notes

- The file-tooling filesystem view lagged the terminal during implementation (new-module writes initially surfaced at the repository root); every resulting state was verified against the terminal filesystem before validation, and all audits above are single-invocation terminal checks of the final tree.
- `ruff` is not installed in the project virtualenv; static lint was not runnable (recorded in D-19 §5). Imports and formatting follow the estate's existing module conventions.
