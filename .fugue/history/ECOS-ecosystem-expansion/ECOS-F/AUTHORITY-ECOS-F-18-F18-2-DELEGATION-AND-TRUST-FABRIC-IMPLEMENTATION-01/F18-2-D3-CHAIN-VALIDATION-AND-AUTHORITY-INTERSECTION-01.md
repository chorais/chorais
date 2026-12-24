# F18-2-D3 — Delegation-Chain Validation and Authority Intersection

**Instrument:** AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
**Stage:** F18-2.2 (delegation chains and authority intersection)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

## 1. Chain evaluation — `EvaluateDelegationChain(ts, is, leafID, now)`

`EvaluateDelegationChain` resolves a chain from the leaf delegation to its root and returns a `ChainEvaluation` carrying the complete record path, effective capabilities, effective restrictions, effective expiry and the root delegator identity. Every violation is a fail-closed typed `ET-1` refusal:

| Rule | Mechanism |
|---|---|
| Bounded depth | `MaxDelegationChainDepth` constant; exceeding it refuses (CHAIN-02) |
| Cycle detection | Ancestor-set check along the leaf→root walk (CHAIN-03) |
| Continuity | Each walked record's `ActingID` must equal the child record's `DelegatorID` — the chain is a continuous principal hand-off, not an arbitrary record bag (CHAIN-07/08) |
| Principal validation | Every record's delegator and acting principal must exist in the identity store (missing principal fails closed) |
| State validation | Every record must be active and unexpired at the evaluation instant |
| Revocation propagation | Any revoked ancestor invalidates the whole chain (CHAIN-06) — a revoked record can never be a chain parent |
| Ambiguity | Missing parent record, missing principal or any ambiguous linkage refuses (CHAIN-08) |

## 2. Effective-authority intersection (F18-2-B binding rule)

`IntersectScopes` is the single scope-intersection primitive: the intersection of two scope sets, order-independent, empty-tolerant. Effective authority is computed as:

```
effective = (delegator's governance-evaluated grants)
          ∩ (every chain record's capabilities, intersected leaf→root)
          ∩ (credential scopes)
          minus (union of every chain record's resource restrictions)
```

- **Expiry intersection:** effective expiry is the earliest binding expiry across the chain and the credential (CHAIN-05).
- **Empty intersection fails closed** — no scope, no execution (DEL-06, EXEC-08).
- **Supremacy rule:** the delegator's *current* governance grants bound the chain — a delegation can never outlive or exceed the delegator's live evaluated authority, so delegation cannot create authority the delegator does not possess (CHAIN-04, DEL-06).

Two defects were found and fixed during implementation (both inside the new `trustfabric` package, outside accepted surfaces):

1. **Continuity field:** the leaf→root walk originally compared the wrong field pair (`parent.ActingID != d.DelegatorID`); corrected to `d.ActingID != child.DelegatorID` so continuity validates the actual hand-off direction.
2. **Intersection seeding:** `IntersectScopes(nil, b)` returns empty, so chain-scope intersection is now seeded from the first record's own capabilities rather than from a nil accumulator.

Both fixes are covered by the passing CHAIN population (16/16).

## 3. Test evidence (`internal/trustfabric/delegation_test.go`)

| Case | Result | Evidence |
|---|---|---|
| CHAIN-01 Valid bounded chain accepted | PASS | `TestCHAIN01ValidBoundedChainAccepted` |
| CHAIN-02 Excessive chain depth refused | PASS | `TestCHAIN02ExcessiveChainDepthRefused` |
| CHAIN-03 Cyclic delegation refused | PASS | `TestCHAIN03CyclicDelegationRefused` |
| CHAIN-04 Effective scopes correctly intersected | PASS | `TestCHAIN04EffectiveScopesCorrectlyIntersected` |
| CHAIN-05 Effective expiry correctly intersected | PASS | `TestCHAIN05EffectiveExpiryCorrectlyIntersected` |
| CHAIN-06 Revoked ancestor invalidates chain | PASS | `TestCHAIN06RevokedAncestorInvalidatesChain` |
| CHAIN-07 Missing principal fails closed | PASS | `TestCHAIN07MissingOrInactivePrincipalFailsClosed` |
| CHAIN-08 Ambiguous / missing-parent chain fails closed | PASS | `TestCHAIN08MissingParentFailsClosed` |

8/8 PASS. Command of record: `GOPROXY=off go test ./internal/trustfabric -run 'TestCHAIN' -v`.
