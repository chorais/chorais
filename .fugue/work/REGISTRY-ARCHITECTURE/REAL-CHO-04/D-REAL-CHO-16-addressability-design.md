# D-REAL-CHO-16 — Addressability Layer Design (PC-4, Addressability Layer And Designation)

Commission: REAL-CHO-04 · Programme: REGISTRY-ARCHITECTURE · Track B Chorais · Governing questions: RCQ-9 (cross-ref D-17 §2), RCQ-11, RCQ-13

---

## 1. Doctrine anchors and scope

This design aligns Chorais runtime addressability behaviour with the accepted Registry Addressability model (ADR-0152): the four-tier layering **identity → reference → locator → discovery expression**. The discovery-expression tier is **out of scope** for this commission (no discovery runtime; no discovery capability expansion); this design therefore realises the **identity → reference → locator** tiering only, and records the discovery-expression tier as a deliberately unrealised layer boundary.

Hard constraints honoured:

- **Identity semantics UNCHANGED** (PC-2 closed): canonical identity triple namespace+name+version, fail-closed versioning (ADR-0151). The addressability layer consumes `chorais/core_identity.py` surfaces; it never redefines, wraps-with-different-semantics, or bypasses them.
- **Admission semantics UNCHANGED** (PC-3): admission terminology and pipeline untouched; the addressability layer sits beside admission, never replaces it.
- **Trust semantics UNCHANGED**: the trusted-authority allowlist reconciliation (D-17 §6) re-sources the allowlist token set from the designation layer with **byte-identical classification outcomes**; no trust predicate, input value, or enforcement action is altered.
- **Addressability may be clarified, aligned and implemented; it may NOT be redefined.** What follows implements the ADR-0152 tiering as it stands; it does not propose a variant model.

## 2. The three realised tiers (M-C6)

| Tier | What it asserts | Canonical form(s) | Implemented by |
|---|---|---|---|
| **Identity** | What a thing **is**: the canonical triple {namespace, name, version}, immutable once realised, fail-closed versioning | `category:name@version` (canonical entry identity) + `namespace` in the identity contract | PC-2 surfaces: `chorais/core_identity.py` (`resolve_identity_version`, `canonical_entry_identity`, `build_identity_contract`), `BaseCategoryRegistry.register` |
| **Reference** | How a thing is **named/referenced** from elsewhere: a string that points at an identity without being one | `category:name@version` (canonical reference); `name@version` (qualified reference); `namespace-family composed form` (ADR-0101 §7.1); `name` / `name@latest` (shorthand reference, ADR-0101 §6.6 — never an identity) | New `chorais/addressability.py` (`AddressabilityTier.REFERENCE`, `parse_addressability_reference`, `resolve_addressability_reference`) |
| **Locator** | How a thing is **found** in a runtime registry surface: a resolvable address whose target existence is verified against the registry substrate, never fabricated | `(category, canonical_id)` resolved through a caller-supplied lookup | New `chorais/addressability.py` (`AddressabilityTier.LOCATOR`, `AddressabilityLocator`, `resolve_addressability_locator`) |
| Discovery expression | How things are found **without a prior address** | — | **Out of scope (commission exclusion).** Recorded as `DISCOVERY_EXPRESSION_TIER_OUT_OF_SCOPE = True` in `chorais/addressability.py`; no discovery capability is built or implied |

The layering invariant, enforced fail-closed: **a locator resolves through a reference to an identity; each tier names the same thing or the chain fails.** No tier promotion exists: a reference never *becomes* the identity (it references it), a locator never *becomes* the entry (it locates it). This is the structural expression of "a designation references a thing; it does not become the thing" at the addressability level.

## 3. Reference-form classification (fail-closed)

`parse_addressability_reference(raw)` classifies a reference string into exactly one `AddressabilityReferenceKind`:

| Form | Detection rule | Kind | Version present? |
|---|---|---|---|
| `category:name@version` | contains `:` and `@` | `CANONICAL` | yes (delegated to `resolve_identity_version` for validation) |
| `name@version` | contains `@`, no `:`, version ≠ `latest` | `QUALIFIED` | yes |
| `namespace-family composed form` | no `:`, contains `.` in the name part, `@version` present | `COMPOSED` (ADR-0101 §7.1 composed addressing) | yes |
| `name@latest` | ends `@latest` | `SHORTHAND` | no (`latest` is not a version — ADR-0101 §6.6) |
| `name` | no `@`, no `:` | `SHORTHAND` | no |
| anything else (empty, whitespace-only, malformed) | — | `MALFORMED` → `AddressabilityError` (X7500) | — |

Fail-closed properties:

- **Shorthand is never resolved silently.** `resolve_addressability_reference` raises `ReferenceResolutionError` (X7501) for a shorthand reference unless the caller supplies an explicit `declared_version`. There is no `latest`-resolution, no ambient default, no runtime convenience override (PC-2 ambiguity A4 posture is preserved: versionless scena invocation targets are DSL references, not registry identities, and no version is fabricated for them).
- **Version conflict fails closed.** A reference carrying `@version` plus a caller `declared_version` that disagrees raises `ReferenceResolutionError` (X7502) — same exact-match semantics as `resolve_identity_version`.
- **No normalisation beyond stripping surrounding whitespace.** Case is preserved; `Provider@1.0` and `provider@1.0` are **different references** (no implicit equivalence).

## 4. Locator resolution (fail-closed)

`AddressabilityLocator(category, canonical_id)` resolves through a **caller-supplied lookup callable** (`lookup(category, canonical_id) -> object | None`). The addressability layer owns no registry state and performs no registry consultation subsystem work (exclusion honoured: the lookup is injected by the caller; the layer merely defines the fail-closed contract).

- Target present → `LocatorResolutionResult(status=RESOLVED, target=<returned object>)`.
- Target absent → `LocatorResolutionError` (X7503) — no fallback lookup, no fuzzy match, no closest-key suggestion.
- Canonical-id form invalid for the category → `AddressabilityError` (X7500).

## 5. Chain validation (identity/addressability distinctness made operational)

`validate_addressability_chain(reference, canonical_id)` enforces the layering invariant: the reference, once fail-closed-resolved, must equal the canonical identity **by exact string match of canonical forms** (`canonical_entry_identity` on the resolved components). Any disagreement raises `AddressabilityError` (X7504). This is the operational answer to **RCQ-11**:

- **Identity surfaces** assert and enforce what a thing is (creation, hashing, protection class, fail-closed versioning) — `core_identity.py`, `BaseCategoryRegistry`, identity contract schema `x13.core.identity.v2`. **Untouched.**
- **Addressability surfaces** assert and enforce how a thing may be referenced and located (tier classification, reference resolution, locator resolution, chain validation) — the new `chorais/addressability.py`. **Additive.**
- The only permitted contact point is *consumption*: addressability reads `resolve_identity_version` / `canonical_entry_identity` outputs and compares them exactly. It never writes identity state, never re-derives a canonical form differently, and never treats a reference as an identity.

## 6. RCQ-13 — mapping runtime designations to admission and registry constructs

Designations do not introduce a new admission or registry construct. The mapping is observational and reconciliatory:

| Runtime construct (existing, unchanged) | Designation-layer observation (new, additive) |
|---|---|
| `admission_security_gate.py` `_AUTHORITATIVE_TRUSTED_AUTHORITIES` (X.8.4.1 loader gate trust classification) | The token set is **re-sourced from** `chorais.designation.LEGACY_BOOTSTRAP_DESIGNATION_TOKENS` — the frozen declared designation registry. Classification predicate, inputs, and outcomes unchanged (D-17 §6) |
| `scena/execution_envelope.py` `_TRUSTED_AUTHORITIES` (X.8 binding trust assessment) | Same reconciliation: token set sourced from the declared designation registry; `_assess_binding_trust` behaviour unchanged |
| `RuntimeRegistryHubBuilder` synthetic `"registry-hub"` signature/trust authority tokens | Retained **unchanged** (retiring them would change trust classification — prohibited). Reconciled by declaration: the tokens are recorded as declared legacy-bootstrap designations, with the V-C3/U-4 determination that `registry-hub` is **not** an Authority Domain, not a trust authority, and not a designation grant source — it is legacy runtime bootstrap behaviour, now labelled as such at the designation layer |
| `security_contract` payloads flowing into registry entries | **Unchanged** — designations ride no payload; no new emitted keys (golden preservation) |
| Admission pipeline (PC-3 terminology) | Untouched. Designation classification is *not* admission and never gates admission; the gate's own enforcement (unchanged) remains the only admission-affecting authority |

Scope non-widening is asserted **at the designation layer**: the declared token registry is a frozen module constant with no runtime mutation API (D-17 §5), so no admission, registry, or runtime surface can widen the designation set as a side effect.

## 7. Diagnostic code space

X7500–X7599 is allocated for PC-4 addressability/designation diagnostics (X7400–X7499 X.7.4 and X7700+ X.8.X spaces are already occupied; X7500–X7699 verified unused estate-wide).

| Code | Surface | Meaning |
|---|---|---|
| X7500 | `addressability.py` | Malformed / unrecognized addressability surface form |
| X7501 | `addressability.py` | Shorthand reference unresolved (no declared version) |
| X7502 | `addressability.py` | Reference version conflict (name-carried vs declared) |
| X7503 | `addressability.py` | Locator target absent from the consulted registry surface |
| X7504 | `addressability.py` | Addressability chain mismatch (reference ≠ canonical identity) |

Designation diagnostics (X7550–X7553) are specified in D-17 §4.

## 8. Exclusions honoured

No discovery runtime or discovery-expression capability; no registry consultation subsystem (locator lookup is caller-injected); no federation runtime; no trust-layer behaviour changes (token-set re-sourcing only, outcomes byte-identical); no Layer A rework; no provenance rework; no family constructs; no registry seam work. Identity and admission surfaces are consumed, not modified.
