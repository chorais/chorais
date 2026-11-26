# D-REAL-CHO-17 — Designation Model (PC-4, Addressability Layer And Designation)

Commission: REAL-CHO-04 · Programme: REGISTRY-ARCHITECTURE · Track B Chorais · Governing questions: RCQ-9, RCQ-10, RCQ-12, RCQ-14

---

## 1. Doctrine anchors

- **ADR-0152 layering**: designation is a classification surface riding the identity → reference → locator tiering; it is **not** a fourth tier and confers no tier.
- **"Designation grants nothing."** A designation is a label; it is not an authority grant, not a trust class, not an admission decision, and not a capability. Every designation object carries this as an enforced invariant (`grants_nothing=True`, frozen dataclass; no API can construct a designation without it).
- **V-C3/U-4 determination**: the estate's hard-coded trusted-authority allowlist (tokens tracing to `registry-hub`) is a **legacy runtime bootstrap construct** — not an Authority Domain, not a trust authority, not a designation grant source. Recorded Authority direction: the allowlist's tokens become **DECLARED DESIGNATIONS** or are retired; registry-hub is **Legacy Bootstrap Behaviour to be reconciled during PC-4**.
- **Scope non-widening** is asserted at the designation layer (not at the trust layer, not at admission).

## 2. RCQ-9 — what constitutes a valid designation?

A **valid designation** is all of:

1. a **token** that exactly matches an entry in the frozen declared designation registry (`chorais/designation.py` `DECLARED_DESIGNATION_TOKENS`);
2. attached to exactly one **target reference** (an ADR-0152 reference-tier surface, D-16 §3) by an **explicit declaration surface** — never by inference, inheritance, or runtime convenience;
3. carrying **no authority grant**: the designation object structurally cannot confer trust, admission, capability, or authority (frozen `grants_nothing` invariant);
4. classified at the moment of use — an unclassified or ambiguous designation is not a designation.

Anything else — a case-variant token, a substring match, a semantic "equivalent" token, an unregistered token, a designation attached without classification — is **not a valid designation** and every consuming surface fails closed (§4).

## 3. RCQ-10 — designation classification (M-C7)

Classification model in `chorais/designation.py`:

| Field | Values | Meaning |
|---|---|---|
| `status` | `DECLARED` / `UNDECLARED` | Exact-token membership in the frozen registry. **Exact match only** — no case folding, no aliasing, no fuzzy match, no fallback classification (implicit equivalence is non-conformant) |
| `origin` | `LEGACY_BOOTSTRAP_RECONCILED` / `AUTHORITY_DECLARED` | Why the token is in the registry. The four reconciled allowlist tokens carry `LEGACY_BOOTSTRAP_RECONCILED` with the V-C3/U-4 determination reference; future tokens may only enter (by Authority act recorded outside this layer) as `AUTHORITY_DECLARED` |
| `grants_nothing` | `True` (enforced) | The ADR-0152 non-grant invariant |

The **declared registry** contains exactly the four reconciled tokens:

```
chorus-stdlib, chorus-runtime, workspace-root, registry-hub
```

all classified `DECLARED` / `LEGACY_BOOTSTRAP_RECONCILED`, reconciling the trusted-authority allowlist per the recorded direction. `registry-hub` carries the explicit note that it is legacy runtime bootstrap behaviour reconciled under PC-4 — not an Authority Domain. The `AUTHORITY_DECLARED` origin is currently **empty** (no Authority act has added designations beyond the reconciliation); the classification layer is built to accept such entries but nothing fabricates them.

**Tokens cannot be retired.** Retiring any of the four would change trust classification (TRUSTED → UNTRUSTED/BLOCK) — prohibited by the trust-semantics-unchanged constraint. Reconciliation by declaration is therefore the only conformant route, and is taken.

## 4. RCQ-12 — outcomes that must fail closed

| # | Outcome | Behaviour | Diagnostic |
|---|---|---|---|
| F1 | An **undeclared token** is used as a designation (`classify_designation`, `resolve_designations`, `require_declared`) | `UNDECLARED` status / `UndeclaredDesignationError` — never a fallback or nearest-match | X7550 |
| F2 | **Conflicting designations**: more than one distinct declared token attached to one target (`arbitrate_designations`) | `DesignationConflictError` — no precedence-based silent winner (that would be fallback classification / implicit equivalence between the tokens) | X7551 |
| F3 | **Implicit equivalence attempt**: any surface treating a case-variant, alias, or "equivalent" token as a declared one | Structurally impossible — exact-match classification; test-guarded | X7550 |
| F4 | **Designation expansion**: any runtime attempt to add tokens to the registry | No mutation API exists; module constant frozen; expansion attempt raises `DesignationExpansionError` | X7553 |
| F5 | **Designation used as authority/trust/admission evidence** | Structurally impossible — `grants_nothing` invariant; the designation layer exposes nothing an enforcement surface could consume as a grant | — |
| F6 | **Unclassified use**: a designation consumed without classification | `require_declared` is the only consumption path; it always classifies first | X7550 |

Runtime designation **arbitration** (`arbitrate_designations`) outcomes: `RESOLVED` (exactly one declared token), `UNDESIGNATED` (no tokens presented — a target with no designation is unlabelled, not defaulted to any token), `CONFLICT` → fail closed (F2), `FAIL_CLOSED` (any undeclared token presented, F1).

## 5. Non-widening assertion

The declared registry is a `frozenset` module constant (`DECLARED_DESIGNATION_TOKENS`); `DECLARED_DESIGNATIONS` is its derived, sorted, immutable designation-object registry. There is **no** registration API, no config-file ingestion, no environment-variable pathway, and no runtime convenience that widens it. `assert_designation_registry()` exposes the frozen state for guard tests. Scope non-widening is therefore asserted at the designation layer itself: the trust gate, the scena binding assessment, and the hub builder can only ever observe this frozen set.

## 6. Reconciliation of the trusted-authority allowlist (registry-hub disposition)

The allowlist's tokens become **declared designations** (§3); none is retired (§3, retirement prohibition). Concretely:

- `chorais/admission_security_gate.py`: `_AUTHORITATIVE_TRUSTED_AUTHORITIES` is re-sourced from `LEGACY_BOOTSTRAP_DESIGNATION_TOKENS`. The X.8.4.1 classification predicate (`_classify_authoritative_trust`) is unchanged; the set it compares against is now the declared designation registry. Trust outcomes are byte-identical (validated in D-19).
- `chorais/scena/execution_envelope.py`: `_TRUSTED_AUTHORITIES` re-sourced identically for the X.8 binding trust assessment.
- `chorais/execution/admission.py`: the two synthetic `"registry-hub"` sites (manual-registration gate payload `signature_authority`; operational security-contract `trust_authority` default) are **retained unchanged** and annotated as declared legacy-bootstrap designations under the V-C3/U-4 determination.
- The **guest authority** tokens (`guest-ca`, `external-ca`, `third-party-ca`) are **not** reconciled into the designation layer: they are trust-layer guest-posture classification values, not bootstrap designations; moving them would be a trust-layer change (excluded). Recorded as routed question RQ-D-2 (§7).

The designation layer is a **classification surface**, and the trust gate remains the **authority surface** for trust classes: the gate consumes the declared token set, but designation grants nothing — a token being declared is not what makes an authority trusted; the gate's own (unchanged) legacy bootstrap classification predicate does. The reconciliation removes the *unlabelled* status of the allowlist; it does not re-label its behaviour.

## 7. RCQ-14 — ambiguities currently present in designation handling (inventory)

| # | Ambiguity | Current estate state | Disposition taken | Authority-routed? |
|---|---|---|---|---|
| A-D-1 | Case-variant tokens: the gate lowercases authorities before comparison; designation classification is exact-match | Reconciled set is lowercase; gate normalisation preserved unchanged; case variants are UNDECLARED at the designation layer | Exact-match, no folding (conservative; keeps implicit equivalence out) | Recorded; no action required unless Authority wants case-normalised designation semantics (rejected here as implicit equivalence) |
| A-D-2 | Guest authority tokens: are they designations? | They remain trust-layer classification values, untouched | Not reconciled; conservative leave | **Yes — RQ-D-2**: if Authority classifies guest tokens as designations, extension is mechanical and non-widening |
| A-D-3 | Multiple declared designations on one target: legal set or conflict? | No estate surface attaches more than one | Fail closed (F2) — most conservative | Recorded; Authority could authorise an ordered designation set later |
| A-D-4 | Composed-reference decomposition (`a.b@1.0`: composed form vs dotted shorthand name) | Reference tier is the same either way; only component decomposition differs | Treated as composed namespace-family reference (ADR-0101 §7.1); decomposition not asserted | Recorded; no runtime consequence |
| A-D-5 | Whether newly created governed surfaces enter the XM8 lockdown manifest | New modules not pinned; edited pinned files re-pinned (precedent: REAL-CHO-03) | Membership unchanged 397 → 397; new-surface pinning routed | **Yes — RQ-D-3**: if Authority wants `chorais/addressability.py` / `chorais/designation.py` lockdown-pinned, addition is mechanical |
| A-D-6 | `AUTHORITY_DECLARED` origin is unused — can future tokens self-declare? | No pathway exists | No mutation API (F4); only an explicit Authority act recorded outside this layer can extend the registry | Recorded; the layer is built to accept such entries without code change |

## 8. Exclusions honoured

No designation-driven discovery, consultation, federation, trust, identity, or admission behaviour. The designation layer observes; it does not enforce, gate, or grant. Fail-closed outcomes (§4) are all rejections-to-act, never rejections-of-record.
