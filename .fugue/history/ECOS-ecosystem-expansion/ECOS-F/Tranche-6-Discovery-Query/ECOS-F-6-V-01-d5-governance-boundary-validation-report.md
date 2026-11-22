# ECOS-F:6:V-01 D-5 — Governance Boundary Validation Report

Work unit ECOS-F:6:V-01. Deliverable D-5: adversarial challenge to
**Schema ≠ Governance** and **Engines Propose, Governance Decides**
(VV-5; AC-5). The review searched specifically for grant paths,
escalation paths, status-grant paths, visibility-grant paths and
trust-grant paths within certified runtime execution. Status:
Submitted for Authority Acceptance Determination (no self-acceptance).

## 1. Grant-path search (executed this review)

Production code only (`internal/query`, `internal/discovery`,
`internal/invocation`, `internal/store`, `internal/behaviour`
runtime core):

| Search | Pattern | Result |
|---|---|---|
| Grant / escalation verbs | `Grant\|Escalat\|Promote\|Demote` | **0 matches** |
| Status mutation in executors | `.Status\s*=` | **0 matches** |
| Governance field usage | `governance_decision` / `Governance` | proposal-emission flag only (`internal/behaviour/behaviour.go` L109–112): `Proposal.Governance bool` records that a *proposed* outcome is governance-classified — the runtime issues proposals and observations only (behaviour.go L26–28) |

**Zero grant paths found.** Discovery Never Grants and Query Never
Grants hold: no grant surface exists in runtime execution.

## 2. Proposal architecture (Engines Propose)

- The behaviour runtime's `Proposal{Type, Subject, Governance, Detail}`
  is the sole governance-adjacent emission; discovery and query
  outcomes tally `governance_proposals` (counts only — never
  dispositions).
- Trust positive resolution is detected **exclusively through proposal
  outcomes** (`TRUST-USE-DECISION` from the ASSESS surface), never
  through a governance grant path — consistent with the adopted
  OBS-6:3-C determination (6:3-F-11).
- The discovery outcome's `governance_proposals: 1` observed in probe
  outputs is proposal emission (Engines Propose), not a grant.

## 3. Registry-mode boundary (§16)

The §16 registry surface remains fail-closed: any registry-scheme FROM
target (`chorais://…`, `plugins://…`) is recognised and rejected with
`E-REGISTRY-SURFACE`, with no registry capability advertised (§18.3
posture). No registry metadata path exists through which governance
authority could be simulated (OBS-6:3-A posture re-verified live this
review).

## 4. Visibility / trust grant-path hunt

- Visibility evaluation returns an access-event evaluation (held /
  denied tally); it confers nothing: denial is uniform and holding an
  ACCESS evaluation grants no status, trust or governance outcome.
- Trust evaluation consumes posture state and returns an evaluation;
  it never writes, promotes or demotes posture state (no write path
  exists in the query or discovery executors — the only `Persist` call
  in either package is the mandated discovery-result round-trip).

## 5. Determination

Schema ≠ Governance and Engines Propose, Governance Decides remain
preserved under live runtime execution. Determination VD-4 (Governance
Preserved) is carried in D-7/D-8.
