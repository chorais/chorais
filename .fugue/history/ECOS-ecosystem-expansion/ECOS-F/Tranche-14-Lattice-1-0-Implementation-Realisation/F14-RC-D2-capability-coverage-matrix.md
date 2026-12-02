# F14-RC-D2 — Capability Coverage Matrix (F14-RC-D2)

> Work unit: **ECOS-F:14:5** — Lattice 1.0 Release Candidate Assessment
> Commission: AUTHORITY-ECOS-F-14-5-COMMISSION-01 (§7)
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-5-REVIEW-01.

## 1. Classification rules

Status values (commission §7): **IMPLEMENTED / PARTIAL / DEFERRED / ROUTED / MISSING**,
each with evidence. DEFERRED is used only where the absent capability is explicitly
routed to the adopted F:15 boundary (AD-14-UL-3 + COND-B of
AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01). ROUTED is used where an Authority act
explicitly routed the concern (PSU-004 / COND-A; DS-RV-1 / COND-DS-A). No capability is
promoted beyond its executable evidence (F:14:4 standing instruction, inherited here).

## 2. The twenty mandatory categories

| # | Capability | Classification | Evidence (executable) |
|---|---|---|---|
| 1 | Registry | **IMPLEMENTED** | WS-14-A F14-1-D1..D6; ten registry operations + families; AUTHORITY-ECOS-F-14-1-REVIEW-01 PASS; golden/dark/integration estates; Register Revision 14 |
| 2 | Addressing | **IMPLEMENTED** | WS-14-B F14-2-D2; `address://` parse/resolve/verify/trace/explain/inspect; typed failure taxonomy (INVALID-ADDRESS / AUTHORITY-BOUNDARY / NO-AUTHORITY / UNRESOLVED / VISIBILITY-DENIED / ESTATE-INCONSISTENCY); AC-2..7 PASS |
| 3 | Topology | **IMPLEMENTED** | WS-14-B F14-2-D1; derived topology, seven boundaries, pairwise disjointness, `Validate` six checks; node-test executable; AUTHORITY-ECOS-F-14-2-REVIEW-01 PASS (Sections A–E) |
| 4 | Discovery | **IMPLEMENTED** (within ratified scope set) | DM-1 six-stage chain, deterministic, monotonic narrowing, fail-closed on estate inconsistency (LS-2, `TestLS2CorporateReorganisation`); **interpretive discovery (perspective/lens inputs) absent** — routed F:15 (G-1, WTW-4) |
| 5 | Resolution | **IMPLEMENTED** | `Resolver.Resolve` staged resolution for all 45 mapped classes; `RunChain` end-to-end; E2E-8b addressing chain over active estate (WS-14-C) |
| 6 | Lifecycle | **IMPLEMENTED** (with disclosed evolution boundary) | Full lifecycle for assertions (create/show/query/update/retire/export/import/verify) across three providers; create/show/query/list/retire/verify (+export/import) for perspectives/lenses/engrams (F14-3B-D3..D7). **Mutation (update) is lawful only for assertions** — UPS-9 typed refusals elsewhere (G-6); evolution beyond assertions routed F:15 |
| 7 | Verification | **IMPLEMENTED** | Golden + dark + integration + E2E estates per workstream; `tests/scenarios_test.go` Mode A 7/7 PASS (Canonical Behavioural Regression Assets per COND-DS-C); CG-C-1..10 gates recorded in `ECOS-F-14-3-execution-record.md` |
| 8 | Provider Abstraction | **IMPLEMENTED** | Filesystem / SQLite / Postgres configurable by configuration only (AC-CLI-7/8, AC-B3-7/8); provider list/use/show/verify; behavioural-equivalence tests (`tests/lifecycle_integration_test.go`); E2E scenarios A/B/C |
| 9 | CLI | **IMPLEMENTED** | `cmd/lattice` dispatch: registry/topology/address/node/operator/provider/lifecycle/export/import commands; U-1..U-8 usability walkthroughs; 66-command operator workflow, all exit 0 |
| 10 | Object Addressability | **IMPLEMENTED** | 45-class mechanically derived registry mapping (`gen.ContractClassIDs()`, REG-17); AC-21..26 evidenced; AUTHORITY-ECOS-F-14-2-REVIEW-01 object-addressability section PASS |
| 11 | Understanding | **PARTIAL** | Defined (`f-ecos-understanding.yaml:56`); stored/addressable via the demonstration path only (`cmd/understanding` ADMIT/INSPECT; no operator CLI surface); execution is an **echo producer** (IA-05/WTW-8); no discovery participation; generation/services routed F:15 (D11 row: Understanding) |
| 12 | Perspective | **PARTIAL** | Record plane IMPLEMENTED (defined/stored/addressable/verifiable; immutable UPS-9); content withheld on all CLI surfaces (B-7, G-7); **execution proven absent** by identical ordering digests (LS-1 `9d8dd600…`, LS-3 `e929d81a…`, LS-7 `4c12e5f7…`) → Perspective Execution routed F:15 (DS-RV-1) |
| 13 | Lens | **PARTIAL** | Record plane IMPLEMENTED; no lens input surface on `discover`; execution routed F:15 (D11/D12; WTW-10-B) |
| 14 | Engram | **PARTIAL** | Defined/stored/addressable/verified in LS-1/6/7 estates; content withheld (G-7); **production is operator craft** over placeholder `fa-understanding-event-000` (`internal/operator/craft.go:296`, G-2); no maturity machinery → Engram Production / Maturity routed F:15; AD-14-ENGRAM-1 field gaps disclosed in D11 §4 |
| 15 | Confidence | **PARTIAL** | Canonical Confidence / PCP / Engram Confidence stored and validated (LS-4 CC 0.55/0.80 asserted); confidence **invariant** in retrieval and discovery ordering (G-5); evolves only by riding UPS-2 succession (0.60→0.72→0.84, LS-5) → Confidence-Aware Retrieval routed F:15 |
| 16 | Identity | **PARTIAL / ROUTED** | Admin-plane authentication AUTH-1..9 on 14 admin actions IMPLEMENTED (F:14:4 d6); **record-path identity, attribution, principals ABSENT** — anonymous mutation (PSU-004, WTW-2; G-9) → routed per COND-A (non-blocking F:14; blocking multi-actor) |
| 17 | Roles | **MISSING / ROUTED** | No role model exists (d9: "Roles/permissions ABSENT"); visibility is classification-driven only (Standard delivers; Mesh denied) (G-8, SM-14-D-7) → routed with PSU-004 posture per COND-A |
| 18 | Permissions | **MISSING / ROUTED** | No permission model exists; only B-7/VG-2 classification gates operate (d9; WTW-3) → routed with PSU-004 posture per COND-A |
| 19 | Re-Evaluation | **DEFERRED** | FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS declared (`fd-discovery-exchange.yaml:1195`; `ff-evolution-maturity-dissonance.yaml`) but **never materialised**; `re_evaluation_executed: false`; no executable loop (D11/D12) → F:15 (AD-14-UL-3) |
| 20 | Derived Assertions | **DEFERRED** | Doctrine-defined (UD-2 output); carried structurally as Understanding Results/Candidates (`internal/understanding/admission.go:314-316`); **no derived-assertion record ever materialised**; echo producer returns pinned results only → F:15 (AD-14-UL-3) |

## 3. Coverage profile

- **IMPLEMENTED (10):** Registry, Addressing, Topology, Discovery (scoped), Resolution,
  Lifecycle (assertion-plane evolution disclosed), Verification, Provider Abstraction,
  CLI, Object Addressability — exactly the WTW-10-A domain list.
- **PARTIAL (6):** Understanding, Perspective, Lens, Engram, Confidence, Identity —
  all "defined/stored/addressable, not behavioural", per D11/D12.
- **MISSING with routing (2):** Roles, Permissions (PSU-004 posture; COND-A).
- **DEFERRED (2):** Re-Evaluation, Derived Assertions (F:15 boundary, AD-14-UL-3).

## 4. Classification integrity note

No category was promoted from PARTIAL to IMPLEMENTED without executable evidence, and
no routed/deferred capability is presented as a defect (commission §14). The two-sided
result for the understanding concepts (infrastructure objects IMPLEMENTED-as-objects,
behaviour DEFERRED/absent) **is** the WTW-10 boundary and is recorded as such, not as
defect.
