# ECOS-F-13-2-d2 — Discovery-Chain Verification

Work Unit: ECOS-F:13:2 — Conformance Remediation and Hardening
Work Package B (GAP-3 / HR-3)

Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-13-2-REVIEW-01

---

## 1. Authority Basis

- AUTHORITY-ECOS-F-13-2-COMMISSION-01 §6 (Work Package B)
- ADR-0146 (Addressability and Discovery Architecture): DM-1 .. DM-10, VG-1 .. VG-5
- AUTHORITY-ECOS-F-13-1-REVIEW-01 RR-13-2 (Discovery-Doctrine Conformance)

## 2. Obligation

The realised discovery estate predates final F:12 doctrine. ECOS-F:13:1
(RR-13-2) recorded that formal verification of the accepted chain —
Governance → Visibility → Discovery → Addressing / Resolution (DM-1;
ADR-0146) — against the doctrine as determined, including the visibility
gates (VG-1 .. VG-5) and the DM-9 access-alignment posture, remained
outstanding. This work package produces the verification evidence: every
stage of the chain tested, evidence-backed and traceable.

## 3. Realisation

| Artefact | Path |
|---|---|
| Discovery-chain validation corpus | `lattice/tests/discovery_chain_validation_test.go` (DCV-1 .. DCV-7) |

The corpus walks the real DM-1 chain (ADR-0146, cited verbatim in the file
header) against the real estate — real store, real admission pipeline, real
discovery executor pinned to Register Revision 14, real visibility runtime.
No chain stage is simulated.

## 4. Stage-by-Stage Verification Matrix

| Test | Chain stage (ADR-0146) | Verified behaviour |
|---|---|---|
| DCV-1 | Governance filter (Stage 1) | Mesh-seeded request denied at governance; `VisibilityDenied=1`; denied seed excluded from evaluated set and results; enumeration count unaffected (enumerated = 2) |
| DCV-2 | Scope gate (content-free denial) | Scope denial persists a content-free denial record; the denial record carries no statement content |
| DCV-3 | Monotonic narrowing + persistence | Narrowing never widens; round-trip record persists; re-execution of the identical request fails closed on identity collision (ET-1: "record already exists") — append-only discovery evidence |
| DCV-4 | Step-5 handoff (seam resolution) | Discovery result reference (`FA-ASSERTION/asrt-positive-001`) resolves through the registry seam in class mode; `assertion://**` and the store class resolve to the same class |
| DCV-5 | Step-6 typed failure classes | Unresolvable references return typed failures with `FFClass=FF-4` only: `chorais://NOT-A-CLASS` → `FailureUnresolved`; `plugins://FA-ASSERTION` → `FailureNoAuthority`; `chorais://FA-ASSERTION/**` → unresolved. FR-CAN-1 realised as FF-4-only, exactly as doctrine records |
| DCV-6 | Layer-A refusal ⇒ invisibility | A document refused at Layer-A admission (`FF-9` refusal at Persist) is invisible to discovery: only admitted records are discoverable |
| DCV-7 | Visibility without discovery | The behaviour runtime `Evaluate(ACCESS)` path directly: mesh-classified visibility produces the `VISIBILITY-ACCESS-DECISION` governance proposal; held visibility never self-grants |

### 4.1 VG coverage

| Gate | Verified by |
|---|---|
| Governance-filtered visibility | DCV-1 |
| Content-free denial records | DCV-2 |
| Held visibility ≠ grant | DCV-7 (proposals only; ACA-1 confirms never-grants posture) |
| Mesh classification boundary | DCV-1, DCV-7 (VIS-CLASS-MESH) |
| Discovery sees only admitted + visible | DCV-1, DCV-6 |

## 5. Honest Negatives (posture notes routed to review)

The verification surfaced four places where the realised estate's posture is
doctrine-consistent but differs from the intuitive reading of the doctrine
text. None is an architectural divergence; each is recorded here and routed
to AUTHORITY-ECOS-F-13-2-REVIEW-01. **Changing any of these would be new
architecture and is prohibited within F:13:2.**

| # | Posture note | Doctrine-consistency rationale |
|---|---|---|
| (a) | `store.Enumerate` is ungated but returns references only, never content | Enumeration is a presence listing by doctrine (ECOS-F:6 Scoped Read-Path Enumeration; store contract §Enumerate). References carry no content; ACA-5 evidences the reference-only shape. Gating enumeration would add an authority surface the doctrine does not determine |
| (b) | Visibility never positively grants; the governance-configured `VISIBILITY-ACCESS-DECISION` proposal is emitted but unconsumed in-process | The access decision is governance-owned; the runtime proposes and holds (Proposal/Held posture, ADR-0146 authority-axis). Consumption belongs to a governance consumer outside the discovery plane |
| (c) | Content is retrieved before the visibility gate in-process; the gate decides the result entry, not the store reads | The visibility gate is a result-plane discipline (what may appear in a discovery outcome), not a storage-read discipline. No content crosses a result boundary ungated; the store read path is not an authority surface (MA-2 posture, ADR-0149) |
| (d) | The `FB-TRUST-POSTURE-RECORD` estate is consumed ungated by ACCESS evaluation | Trust-posture records are doctrine inputs to evaluation, not trust grants; the V-4/INV-8-8 must-not-travel discipline (verified in d4) prevents trust semantics riding the content plane |

## 6. Verification Evidence

```
$ go test ./tests/ -run TestDiscoveryChain -count=1 -v
DCV-1 .. DCV-7  PASS
```

Log: `tests/results/ECOS/ECOS-F/Tranche-13-Integration-Hardening-and-Certification/ECOS-F-13-2-go-test-corpus.log`
(full corpus, includes the DCV suite).

## 7. Authority-Axis Statement

- **Where authority does not live:** in the discovery chain. No chain stage
  — governance filter, scope gate, narrowing, seam resolution, typed
  failure classes — creates, grants or transfers authority (DM doctrine;
  addressability ≠ authority).
- **Where authority does live:** in the governance filter that denies at
  Stage 1, in the accepted F:12 review acts that determine the chain, and
  in the Authority review act accepting this evidence.
- **What authority is exercised:** governance denial authority at the
  chain's entry (DCV-1, DCV-2), exercised as recorded, content-free,
  fail-closed refusals. No grant authority exists anywhere in the chain.
- **What authority is prohibited:** the chain may never positively grant
  visibility or access (proposals only), may never widen a narrowed scope,
  and may never rewrite persisted discovery evidence (DCV-3 identity
  collision).

## 8. Disposition

GAP-3 closed; HR-3 completed. The accepted DM-1 chain is verified
stage-by-stage against the realised estate with evidence-backed, traceable
corpus; honest negatives recorded and routed.
