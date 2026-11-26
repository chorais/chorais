# D-REAL-LAT-14 — Resolution Model

**Deliverable:** D-REAL-LAT-14
**Commission:** REAL-LAT-04 (PL-5 "Registry Seam Activation")
**Programme:** REGISTRY-ARCHITECTURE
**Repository:** `/Users/calum.shaw-mackay/dev/lattice` (uncommitted working-tree diff; nothing committed)
**Register revision:** 14
**Date:** 2026-11-26

This document specifies the resolution model of the activated Registry Seam (`internal/registryseam`): the outcome model, the typed failure taxonomy (RLQ-12), the arbitration model, and the runtime resolution contracts consumed by the B-9 query executor. The seam design and Layer A/B interaction are D-REAL-LAT-13; the behavioural deltas this model introduces are D-REAL-LAT-15.

---

## 1. Resolution regime

All resolution occurs under **regime RG-1 (exact)**, per the register-declared `registry_seam.regime`. RG-1 is version-specific resolution: the identity's declared version is the pinned register revision itself; there is no expansion, no selection freedom and no latest-rule. No other regime (RG-2..RG-5) is realised — RG-5 federation is excluded by commission, and RG-2 (recorded-latest) would fail closed by doctrine because no recorded latest-rule exists, so it is not declared.

Every resolution consults the pinned Canonical Contract Register (id CCR) at `registryseam.RegisterRevision` (14). The seam refuses construction against any other register revision; every outcome therefore carries `Revision` = the pinned consultation revision.

## 2. Outcome model

`registryseam.Outcome` is a successful resolution — a **condition, never a record** (register `outputs: resolution-outcomes-conditions-never-records`). The struct admits exactly six fields:

| Field | Type | Semantics |
|---|---|---|
| `Mode` | `Mode` (`"class"` / `"scheme"` / `"registry"`) | The resolution path that arbitrated the designation |
| `Class` | `string` | The resolved register class ID |
| `Scheme` | `string` | The designation scheme actually consulted (empty for class mode; lowercased scheme otherwise) |
| `Regime` | `string` | Always `"RG-1"` in the local seam (`registryseam.RegimeRG1`) |
| `Revision` | `int` | The pinned register revision the consultation occurred against |
| `Designation` | `string` | The resolved designation verbatim |

The struct admits no trust, admission, capability, record-ref or content surface of any kind — the type system enforces "conditions, never records" (`TestSeamAdmissionAndTrustPreservation` asserts the exact struct value). An outcome grants no authority (designation ≠ grant, ADR-0152; ADR-0153 D-5).

## 3. Typed failure taxonomy (RLQ-12)

`registryseam.Failure` is the typed failure surface. Fields: `Kind` (closed kind set), `FFClass` (FF resolution-failure class; empty for grammar failures), `Rule` (the rule the consuming runtime surfaces: an E-rule for grammar failures, the FF class for resolution failures), `Target` (the offending designation verbatim), `Detail` (explanation). `Resolve` never returns an untyped error.

### 3.1 Failure kinds

| Kind | Class | Rule surfaced | Meaning |
|---|---|---|---|
| `FailureInvalidTarget` (`"invalid-target"`) | — (E-classified) | `E-UNKNOWN-FIELD` / `E-MALFORMED-VALUE` | Designation-grammar failure: the target does not name anything the designation grammar admits. An addressability refusal at the earliest applicable layer (ADR-0152 locator classification preserved), **not** a resolution failure. |
| `FailureNoAuthority` (`"no-authority"`) | `FF-4` | `FF-4` | The designation names a registry authority with no local realisation; authority consultation cannot complete. |
| `FailureUnresolved` (`"unresolved"`) | `FF-4` | `FF-4` | The designation is well-formed and names a locally consultable authority, but does not exactly resolve to a register-declared class under the pinned revision (exactness; scope never widens). |

There is **no ambiguity kind**: ambiguity is structurally eliminated at seam construction (duplicate knowledge schemes and mode/scheme collisions are construction refusals, ADR-0153 D-4), so a runtime resolution can never observe it (RQ-RLAT4-4).

### 3.2 Full designation → surface table

| Designation | Surface |
|---|---|
| `<exact register class ID>` | `Outcome{ModeClass}` |
| `<unknown class>` | `Failure{InvalidTarget, E-UNKNOWN-FIELD, "FROM target <t> is not a register class"}` — legacy text byte-identical |
| `<scheme>://**` or `<scheme>://*`, known scheme | `Outcome{ModeScheme}` |
| `<unknown scheme>://**` | `Failure{InvalidTarget, E-UNKNOWN-FIELD, "knowledge FROM scheme <s> resolves to no register class"}` — legacy text byte-identical |
| `<known scheme>://<non-flat path>` | `Failure{InvalidTarget, E-MALFORMED-VALUE, "knowledge FROM path must be ** or * (the provider estate is flat); got <path>"}` — legacy text byte-identical |
| `chorais://<exact register class ID>` | `Outcome{ModeRegistry}` — the activation (delta D-1) |
| `chorais://<anything non-exact>` (miss, case fold, wildcard, nested path, empty) | `Failure{Unresolved, FF-4}` |
| `plugins://<anything>` | `Failure{NoAuthority, FF-4}` |
| `<any other declared mode>://<anything>` | `Failure{NoAuthority, FF-4}` (generic rule: authority ≠ `canonical-contract-register`) |
| Construction-time conditions (nil source, revision drift, declaration drift, duplicate schemes, mode/scheme collision, unrecognised family prefix) | Construction refusal (`New` error) — never a runtime resolution verdict |

### 3.3 FF-class position

`FF-4` ("authority consultation cannot complete") is the **only** resolution-layer failure class reachable in the local seam:

- FF-3 ("authority cannot be verified") is unreachable at runtime (RQ-RLAT4-3): the only consulted authority is the pinned register, verified at construction (revision pinning plus declaration-drift check against generated contract data). A register advance or regeneration drift is a **construction-time fail-closed refusal**, never a resolution verdict. The register declares `failure_classes: [FF-4]` and the seam refuses construction on any other declared class.
- Grammar failures keep their E-* classification unchanged (earliest-applicable-layer precedence; ADR-0152 locator classification preserved untouched). They carry empty `FFClass` by design: an E-rule refusal is not a resolution outcome, so consuming runtimes can distinguish "the designation was malformed" from "the consultation could not complete" structurally.

## 4. Runtime resolution contracts

The contract between the seam and its consumers (the B-9 query executor today):

1. **Delegation is total**: the consumer never resolves a designation itself — no scheme decomposition, no registry-mode special-casing, no fallback re-resolution survives in the consumer (`internal/query/request.go` `resolveFromTarget` is a four-line adapter).
2. **Failures surface verbatim**: the consumer maps a typed failure to its own ET-1 surface with `Rule`, `Target`, `Detail` passed through unchanged (`store.ET1("query", f.Rule, f.Target, f.Detail)`). The consumer never rewrites, reclassifies or swallows a typed failure (no silent fallback, ADR-0153 D-7; ADR-0104 §11.5).
3. **Outcomes bind to the pinned revision**: the consumer may rely on `Outcome.Revision` being the pinned register revision and `Outcome.Regime` being RG-1; it may not infer anything beyond the six documented fields.
4. **Determinism**: the same designation always yields the same outcome or the same failure (`TestSeamResolutionIsDeterministic`).
5. **Construction-guaranteed invariants**: mode/scheme non-aliasing, scheme uniqueness and declaration drift-freedom hold before the first resolution executes; the consumer never re-checks them.

Query's consumption surface: `parseFrom` → `resolveFromTarget` → `e.seam.Resolve` → on success the class joins the FROM union (canonically sorted, deduplicated — unchanged); on failure the typed failure becomes the query's ET-1 refusal. A registry-mode outcome advertises exactly the resolved class's register-declared fields — no registry metadata capability is invented (§18.3 posture preserved; bound 5).

## 5. Arbitration model

`Seam.Arbitrate(target) Mode` returns the owning path for any designation without consulting authority and without failing. The partition (total, mutually exclusive, construction-guaranteed — D-REAL-LAT-13 §4) means arbitration is a classification, not a contest:

- No precedence list exists, because no designation is ever owned by two paths.
- Arbitration is outcome-independent: `chorais://NO-SUCH-CLASS` arbitrates to `ModeRegistry` and then fails typed — the path is identified, never the outcome.
- Arbitration is exposed for operational validation (RV-3) and for any future consumer that must classify designations before resolving them; it introduces no second resolution code path (`Resolve` and `Arbitrate` share the same partition predicate).
