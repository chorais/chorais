# ECOS-F-13-2-d3 — DM-9 Verification (Access Control Alignment)

Work Unit: ECOS-F:13:2 — Conformance Remediation and Hardening
Work Package C (GAP-4 / HR-4)

Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-13-2-REVIEW-01

---

## 1. Authority Basis

- AUTHORITY-ECOS-F-13-2-COMMISSION-01 §7 (Work Package C)
- ADR-0146 DM-9 (Access Control Alignment; ADR-0146-addressability-and-discovery-architecture.md L745-762)
- AUTHORITY-ECOS-F-13-1-REVIEW-01 RR-13-2 (Discovery-Doctrine Conformance, DM-9 route)

## 2. Obligation

Produce formal evidence that Access Control Alignment (DM-9) conforms to
the accepted doctrine: access control in the realised estate aligns to the
authority axis — access decisions are governance-proposed, never granted;
denials are content-free; access surfaces carry no grant vocabulary; and
designation is never elevation into grant.

## 3. Realisation

| Artefact | Path |
|---|---|
| DM-9 alignment corpus | `lattice/tests/dm9_access_alignment_test.go` (ACA-1 .. ACA-6) |

## 4. Alignment Matrix

| Test | DM-9 posture | Evidence |
|---|---|---|
| ACA-1 | Proposes, never grants | Mesh-classified visibility: `held == false`; every access decision emitted as a governance proposal (`Governance == true`); no decision carries a grant-shaped type |
| ACA-2 | Denials are content-free | Denial payloads scanned: must not contain the record identifier, the record class or statement text; denial is a fact about the request, never a carriage of the denied content |
| ACA-3 | Governance-first identifier scan | Five access surfaces (`internal/{behaviour, discovery, query, registryseam, authoritytrust}`) scanned for grant vocabulary (`acl`, `permiss*`, `grant`, `requester`, `identitycheck`, `role`) — zero hits |
| ACA-4 | Designation ≠ grant | Reflective field scan of the seam resolution outcome: `Outcome` carries exactly `{Mode, Class, Scheme, Regime, Revision, Designation}` and `Failure` exactly `{Kind, FFClass, Rule, Target, Detail}` — designation is a routing fact, not a permission |
| ACA-5 | Reference minimality | `RecordRef` decodes to `{Class, ID}` only — no authority, permission or identity field travels on the reference |
| ACA-6 | Evaluation is observational | Ten consecutive evaluations leave the store estate byte-identical — access evaluation writes nothing, mutates nothing, grants nothing |

### 4.1 ACA-3 scan scoping (recorded for review)

The grant-vocabulary stems are scoped to the five access surfaces because
`role`, `grant` and `permiss*` legitimately exist elsewhere in the estate:

- `role` — platform `RoleConfig`/`RoleDeploy` (database roles, not authority roles)
- `grant` — `ZeroGrant*` posture names (a refusal posture, not a grant)
- `permiss*` — the `PermissiveProvider` test harness
- determination-plane `Roles` fields

All legitimate occurrences were enumerated and verified outside the access
surfaces by a throwaway scan before scoping. No access surface carries any
of them.

## 5. Honest Negatives (posture notes routed to review)

Two posture notes, shared with d2 (where they are recorded as (c) and (d)),
are material to DM-9 and recorded here for completeness:

| # | Posture note | DM-9 consistency |
|---|---|---|
| (c) | Content is retrieved before the visibility gate in-process; the gate decides the result entry, not the store reads | DM-9 governs access **alignment**, not storage-read gating. The gate is the access decision point on the result plane; no ungated content crosses a result boundary |
| (d) | The `FB-TRUST-POSTURE-RECORD` estate is consumed ungated by ACCESS evaluation | Trust-posture records are doctrine inputs to evaluation; they confer no access and the must-not-travel discipline (d4, FID-4) prevents trust semantics riding content |

Fixing either would be new architecture: prohibited within F:13:2.

## 6. Verification Evidence

```
$ go test ./tests/ -run TestDM9 -count=1 -v
ACA-1 .. ACA-6  PASS
```

Log: `tests/results/ECOS/ECOS-F/Tranche-13-Integration-Hardening-and-Certification/ECOS-F-13-2-go-test-corpus.log`

## 7. Authority-Axis Statement

- **Where authority does not live:** in access surfaces. No access surface
  carries grant vocabulary; designation and references carry no permission;
  evaluation exercises no authority.
- **Where authority does live:** in governance, which receives proposals
  (`VISIBILITY-ACCESS-DECISION`) and alone owns the access decision; and in
  the Authority review act accepting this evidence.
- **What authority is exercised:** governance proposal authority only —
  access decisions are emitted as proposals and held; denials are exercised
  as content-free refusals.
- **What authority is prohibited:** positive grant at any access surface;
  permission vocabulary in any access surface; authority carriage on
  references or designations; access evaluation that mutates the estate.

## 8. Disposition

GAP-4 closed; HR-4 completed. DM-9 (Access Control Alignment) is formally
verified against the realised estate with an alignment matrix, scoped
vocabulary analysis and honest negatives routed.
