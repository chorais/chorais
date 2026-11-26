# D-REAL-CHO-20 — Conformance Position (PC-4, Addressability Layer And Designation)

Commission: REAL-CHO-04 · Programme: REGISTRY-ARCHITECTURE · Track B Chorais · Self-assessment against AC-RCHO4-1..AC-RCHO4-10

---

## 1. Acceptance-criteria self-assessment

| AC | Criterion | Position | Evidence |
|---|---|---|---|
| AC-RCHO4-1 | Addressability layer implemented | **Conformant** | `chorais/addressability.py` (new) implements the ADR-0152 realised tiers: `AddressabilityTier` (IDENTITY/REFERENCE/LOCATOR), six-form `AddressabilityReferenceKind` classification, fail-closed `parse_addressability_reference` (X7500), `resolve_addressability_reference` (X7501/X7502), `resolve_addressability_locator` (X7503, caller-injected lookup — no registry seam), `validate_addressability_chain` (X7504). Canonical forms computed only via the closed PC-2 identity functions; identity is consumed, never reproduced (D-16 §2–§5). 39 unit tests (x145) pass. |
| AC-RCHO4-2 | Designation model implemented | **Conformant** | `chorais/designation.py` (new) implements the frozen declared-designation registry (`LEGACY_BOOTSTRAP_DESIGNATION_TOKENS`: chorus-stdlib, chorus-runtime, workspace-root, registry-hub), `Designation` with enforced `grants_nothing=True`, `resolve_designations`, `arbitrate_designations` (RESOLVED/UNDESIGNATED/CONFLICT/FAIL_CLOSED), `assert_designation_registry` guard, non-widening constants, snapshot (D-17 §2, §5). 26 unit tests (x147) pass. |
| AC-RCHO4-3 | Designation classification implemented *(commission text labels this "AC-RCHO3-3" — treated as AC-RCHO4-3 per recorded instruction)* | **Conformant** | Exact-token, fail-closed classification with no case folding, no aliasing, no fallback: `classify_designation` returns DECLARED only for exact declared tokens, UNDECLARED otherwise; `require_declared` raises X7550 on undeclared input (D-17 §3). Tests assert both sides of the A-D-1 divergence: case-variant tokens are UNDECLARED at the designation layer while the gate's legacy case-normalisation is preserved unchanged (x147 `TestDesignationClassification`; x148 `TestTrustPreservation`). |
| AC-RCHO4-4 | Fail-closed behaviour implemented | **Conformant** | Every unresolved/unclassified path raises a typed error in the dedicated X7500–X7599 diagnostic space: malformed reference (X7500), shorthand-unresolved (X7501), version-conflict (X7502), locator-unresolved (X7503), chain-mismatch (X7504), undeclared designation (X7550); arbitration FAIL_CLOSED on unknown outcome class; registry-expansion guards reject mutation of the frozen token set (F4, D-17 §4). No silent designation expansion, implicit equivalence, or fallback classification exists anywhere in the new layer (D-16 §3–§5; D-17 §4). |
| AC-RCHO4-5 | Identity semantics preserved | **Conformant** | PC-2 identity surfaces untouched: `core_identity.py` unmodified (D-18 §3); the addressability layer consumes `canonical_entry_identity`/`resolve_identity_version` exclusively and never re-derives identity values. Identity-preservation tests pass (`x148 TestIdentityPreservation`: fail-closed versioning errors, canonical triple, `x13.core.identity.v2` unchanged) and the golden suite matched baseline exactly — 307 passed / 19 deselected, zero regeneration (D-19 §1–§2). |
| AC-RCHO4-6 | Admission semantics preserved | **Conformant** | PC-3 admission pipeline untouched; the two synthetic `"registry-hub"` sites in `execution/admission.py` received comment-only legacy-bootstrap labelling (D-18 §3) — payloads byte-identical. The trusted-authority allowlist was re-sourced from the declared designation registry with **identical frozenset contents**, so gate outcomes are byte-identical. Admission-preservation tests pass (`x148 TestAdmissionPreservation`; `tests/admission` green in the 339-test targeted battery); full-pipeline pair 10 passed; golden 307/19 unchanged (D-19 §1). |
| AC-RCHO4-7 | Trust semantics preserved | **Conformant** | Trust layer unmodified: `_assess_binding_trust`, X.8 binding-trust outcomes, guest token posture, and the X.8.4.1 gate's accepted-value set and case-normalisation behaviour are all unchanged. The allowlist re-sourcing is a provenance change only — tokens now trace to the declared designation registry (Authority direction V-C3/U-4) while producing identical classification for every caller. Trust-preservation tests pass (`x148 TestTrustPreservation`: all four declared tokens TRUSTED/ACCEPT; undeclared tokens UNTRUSTED/BLOCK unchanged) (D-17 §6; D-19 §3). |
| AC-RCHO4-8 | Operational validation completed | **Conformant** | D-19 §1 battery all green: unit **9102 passed / 12 skipped** (delta = exactly the 80 new PC-4 tests, §2), golden **307 passed / 19 deselected** (exact baseline match, no regeneration), `registry inspect` **exit 0** (21 entries), full-pipeline pair **10 passed**, XM8 lockdown **3 passed / 403 subtests** after the loud re-freeze (membership 397 → 397, ledger entry `real_cho_04_addressability_refreeze`), targeted battery **339 passed**. Import smoke and residual allowlist-literal audit (0 matches outside the designation module/tests) recorded (D-19 §5). |
| AC-RCHO4-9 | ADR-0152 conformance demonstrated | **Conformant** | The identity → reference → locator tiering is realised as executable code with tier-distinct types and fail-closed transitions (D-16 §2). Identity and addressability are operationally distinct: chain validation (X7504) requires the locator's resolved canonical form to match the identity surface's canonical form exactly, without merging the two concepts — a designation references a thing and never becomes the thing. The discovery-expression tier is explicitly out of scope: `DISCOVERY_EXPRESSION_TIER_OUT_OF_SCOPE=True` is a declared constant, no discovery capability was added (D-16 §8). RCQ-13's mapping of runtime designations onto admission/registry constructs is recorded without widening either (D-16 §6). |
| AC-RCHO4-10 | PC-4 complete | **Conformant** | All governing questions answered (RCQ-9/11/13 → D-16; RCQ-10/12/14 → D-17), the legacy trusted-authority allowlist reconciled per determination V-C3/U-4 (declaration-not-retirement; D-17 §6), identity/admission/trust preserved with exact-baseline golden evidence, and all validations green. Scope exclusions honoured (§2 below). Remaining items are conservative dispositions or Authority-routed questions (§3) — none is doctrinal ambiguity that blocks closure; the most conservative fail-closed interpretation was taken in each case. |

## 2. Scope-exclusion conformance

| Exclusion | Honoured by |
|---|---|
| No discovery runtime | `DISCOVERY_EXPRESSION_TIER_OUT_OF_SCOPE=True` declared; no scan/locate/query/candidate surfaces created; the locator tier resolves only against caller-injected lookups (D-16 §4, §8) |
| No registry consultation subsystem | `resolve_addressability_locator` takes an injected lookup callable; the layer holds no registry reference and performs no consultation (D-16 §4) |
| No federation runtime | No federation surface touched |
| No trust-layer changes | Trust modules unmodified; allowlist re-sourcing is provenance-only with byte-identical outcomes (AC-RCHO4-7 evidence) |
| No Layer A rework | No Layer A surface touched |
| No provenance rework | `execution/admission.py` edits are comment-only legacy-bootstrap labelling; payloads unchanged (D-18 §3) |
| No family constructs | No family surface created; composed references classified per ADR-0101 §7.1 with decomposition deliberately not asserted (A-D-4) |
| No registry seam work | No registry seam touched; registry inspection used only as an operational validation read (`registry inspect` exit 0) |

## 3. Routed questions and conservative dispositions (carried from D-17 §7)

| # | Question | Disposition taken | Needs Authority action? |
|---|---|---|---|
| A-D-1 / RQ-D-1 | Case-variant tokens: gate lowercases before comparison; designation layer is exact-match | Both behaviours preserved as recorded; divergence documented rather than silently harmonised (case-normalised designation semantics would be implicit equivalence — rejected) | **Yes — RQ-D-2 recorded in D-17 §7**: if Authority ever wants case-normalised designation semantics, that is an Authorisation act, not a runtime convenience |
| A-D-2 | Guest authority tokens (guest-ca, …): designations or trust values? | Conservative leave — remain trust-layer classification values, unreconciled | **Yes — RQ-D-2**: if Authority classifies guest tokens as designations, extension is mechanical and non-widening |
| A-D-3 | Multiple declared designations on one target | Arbitrated CONFLICT/FAIL_CLOSED — most conservative; no estate surface currently attaches more than one | Recorded; an ordered designation set would require explicit Authority authorisation |
| A-D-4 | Composed-reference decomposition (`a.b@1.0`) | Treated as composed namespace-family reference; decomposition not asserted (no runtime consequence) | No |
| A-D-5 / RQ-D-3 | Lockdown pinning of new modules | New modules not manifest-pinned; edited pinned files re-pinned; membership 397 → 397 (REAL-CHO-03 precedent) | **Yes — RQ-D-3**: if Authority wants `chorais/addressability.py` / `chorais/designation.py` lockdown-pinned, addition is mechanical |
| A-D-6 | Future designation tokens / `AUTHORITY_DECLARED` origin | No mutation pathway exists; only an explicit Authority act recorded outside this layer can extend the registry; the layer accepts such entries without code change | No; standing constraint recorded |

## 4. Residual risk register (post-implementation)

| Risk | Status |
|---|---|
| Case-fold divergence between gate normalisation and designation exact-match | Open by design, recorded (A-D-1) — both behaviours are legacy-preserving and tested on both sides; no silent harmonisation was permitted |
| Designation registry staleness (static frozen set) | Bounded — non-widening is the commissioned posture; `assert_designation_registry` fails closed on any drift; extension requires an explicit Authority act (A-D-6) |
| Guest tokens outside the designation layer | Recorded, unreconciled (A-D-2) — trust posture unchanged; zero behavioural exposure |
| New modules unpinned in XM8 manifest | Recorded (A-D-5) — membership-preserving re-freeze per precedent; pinning available as mechanical follow-up |
| Allowlist re-sourcing drifting from designation registry | Closed — single source of truth (`LEGACY_BOOTSTRAP_DESIGNATION_TOKENS`) consumed by both the admission security gate and the scena execution envelope; snapshot + guard tests assert exact membership |
| Diagnostic-space collision | Closed — X7500–X7599 verified unused before allocation; all new codes within the block (D-16 §7) |
| Golden drift from reconciliation edits | Closed — golden suite matched baseline exactly with an empty regeneration-justification ledger (D-19 §1–§2) |
| ruff unavailable in the execution venv | Environmental limitation, recorded (D-19 §5) — lint validation not executable in this workspace |

## 5. Position summary

PC-4 is **complete and conformant**: the ADR-0152 identity → reference → locator addressability tiering and the M-C7 designation model (exact-token classification, grants-nothing enforcement, fail-closed arbitration) are implemented and tested (80 new tests, exact delta), the legacy trusted-authority allowlist is reconciled per determination V-C3/U-4 by declaration rather than retirement — tokens now trace to the declared designation registry with byte-identical trust outcomes — and identity, admission, and trust semantics are preserved with exact-baseline golden and full-pipeline evidence. The discovery-expression tier remains deliberately unbuilt as commissioned. Six ambiguities were inventoried (A-D-1..A-D-6); each received the most conservative fail-closed disposition, with two routed to Authority (RQ-D-2 guest tokens; RQ-D-3 lockdown pinning of the new modules) — none blocks PC-4 completion.
