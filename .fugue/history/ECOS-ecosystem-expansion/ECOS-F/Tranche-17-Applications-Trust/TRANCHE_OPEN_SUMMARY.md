# ECOS-F:17 — Applications, Runtime Surfaces & Trust Foundations

> Informational and non-authoritative (FM-M1). The authoritative records
> of this tranche remain the session log, DECOR, ADRs, and authority
> records.

## Purpose

Tranche-15 (Lattice Realisation Validation) answered *Can Lattice
exist?* — Yes (Proof of Existence, CLOSED/ACCEPTED/RECONCILED,
"LATTICE REALISED"). Tranche-16 (Operationalisation) answered *Can
operational understanding live?* — Yes (Proof of Operational Utility,
COMPLETE/ACCEPTED/PRESERVED, "UNDERSTANDING OPERATIONALISED").
ECOS-F:17 answers the successor question: **How do real people, real
applications, real services and real organisations use and trust
Lattice?** (AUTHORITY-ECOS-F-17-OPENING-01 §2).

The purpose is not to replace the reference runtime — `lrv` remains the
Permanent Reference Instrument and a Protected Programme Asset
(R-17-2/-3). The purpose is to **use and trust** the realised,
operationalised architecture: build the operational surfaces users,
operators, developers and applications actually touch (WS-G — Proof of
Usability) and establish the trust fabric they can rely on (WS-S —
Proof of Trust). Where Tranche-15 proved existence and Tranche-16
proved operational utility, ECOS-F:17 pursues **Proof of Usability**
and **Proof of Trust** (OPENING-01 §14).

## Success Criteria

Per workstream, both ACTIVE by the opening act but commissioned
serially for execution (R-17-4):

- **WS-G (T17-W1) — Applications & Runtime Surfaces.** Primary owner of
  Operational CLI · Developer CLI · Operator Tooling · Knowledge Import ·
  Knowledge Export · Knowledge Query · Engram Operations · Administrative
  Surfaces · Governance Interfaces · Runtime APIs · User-Facing
  Applications (OPENING-01 §6), with stewardship alignment per the
  Service Nomenclature & Stewardship Model, Distributed Fabric Model,
  Operational Model and Knowledge Exchange Model of record. Guiding
  principle: users, operators, developers and applications can actually
  use Lattice (§8). Acceptance criteria are set at the WS-G commissioning
  act (R-17-4); its first charter/execution package must explicitly
  disposition CF-WSG-1..5 and DP-1..DP-6 (R-17-6).
- **WS-S (T17-W2) — Security & Trust.** Primary owner of Trust Fabric ·
  Identity · Authentication · Authorisation · RBAC · Service Trust ·
  Secrets · Keys · Encryption · Federated Trust, together with the
  security implications of a distributed understanding fabric (§7).
  Guiding principle: users, operators, services and organisations can
  trust Lattice (§9). Acceptance criteria are set at the WS-S
  commissioning act (R-17-4); its first charter/execution package must
  explicitly disposition CF-WSS-1..2 (R-17-6).

Exit expectations also require: no loss of replayability, traceability,
evidence lineage or governance in any capability surfaced operationally
(ADDENDUM-01 AT-5 concerns); explicit Reference Runtime → Operational
Runtime → Application Runtime distinction in documentation (R-17-5;
ADDENDUM-01 §12); no behavioural change to `lrv` without an explicit
Authority act (R-17-3); no silent promotion of SR-2/SR-5/dormant
capabilities (Presence ≠ Influence). Closure proceeds under the
established lifecycle with every DECOR category dispositioned
(decor-model §8/§9).

## In Scope

Authorised classification of record (OPENING-01 §3): Applications ·
Runtime Surfaces · Operational Tooling · Developer Experience · Operator
Experience · Trust Foundations · Identity & Security — and **not**
Realisation Validation.

Two workstreams, ACTIVE by the opening act (§4/§15), executed under
per-workstream commissions (R-17-4):

1. **T17-W1 WS-G — Applications & Runtime Surfaces** — builds the
   operational instruments around the realised runtime (ADDENDUM-01
   §10: WS-G shall not replace `lrv` nor absorb its responsibilities).
2. **T17-W2 WS-S — Security & Trust** — may secure operational
   surfaces; shall not alter the preserved clean-room semantics of
   `lrv` without an explicit Authority act (ADDENDUM-01 §11).

Maturity ladder of record: WS-F defined the environment → LRV2
validated the environment → **WS-G builds the surfaces** → **WS-S
establishes trust** (OPENING-01 §11).

Routed carry-forward items of record (SUCCESSOR_INPUTS.md §2–§4; DECOR
§Routed DECOR Items) are adopted into their destination workstreams —
execution requires each workstream's own commissioning act (R-17-4),
and no item may silently disappear (R-17-6).

## Out of Scope

- No re-litigation of the fourteen foundational assumptions (R-17-1;
  OPENING-01 §5); no reopening of F:15/F:16 closure decisions.
- Realisation Validation is explicitly excluded from the tranche
  classification (OPENING-01 §3).
- No behavioural change to `lrv` without an explicit Authority act
  (LC-1..LC-9; R-17-3; ADDENDUM-01 §5/§6). Routine bug fix /
  refactoring / documentation / performance / build / developer
  ergonomics producing no behavioural change proceeds without
  escalation (ADDENDUM-01 §7).
- No replacing `lrv` or absorbing its responsibilities (ADDENDUM-01
  §10); no forcing reality to look like the clean-room (ADDENDUM-01
  §3); no automatic application of security controls to the reference
  instrument (ADDENDUM-01 §11).
- No product/execution work at activation beyond what the opening acts
  authorise; each workstream's execution requires its own commissioning
  act (R-17-4).
- Carry-forward items routed to Future LRV2 scope (CF-LRV2-1..3) are
  not WS-G/WS-S work; disposition occurs at future-LRV2 activation.
- X-7 and WSF-D1-OD1 are RESERVED-TO-AUTHORITY; SB-8 residual is
  AUTHORITY-DIRECTED-ONLY — carried, not work of this tranche.
- Executor-proposed destinations (X-5, X-6, G1) remain flagged
  EXECUTOR-PROPOSED until confirmed by successor charter or Authority
  act.
- Thirteen standing pauses remain UNLIFTED — routing ≠ lift; disposition
  reserved to the ECOS Authority.
- Charter non-goals bind where not superseded by the authority acts of
  record (charter §7).

## Expected Deliverables

To be defined by the workstream commissioning acts (R-17-4). Of record
at activation:

- **WS-G**: operational surfaces, commands, service APIs and user
  interfaces around the realised runtime (ADDENDUM-01 §10) —
  implementation details set at commissioning; canonical-example
  programme (EX-CONF, EX-EXCH, EX-LENS-101) recognised as the
  developer-experience backbone (CF-WSG register; DECOR §Opportunities).
- **WS-S**: trust fabric and security of operational surfaces —
  implementation details set at commissioning; Observability Tooling,
  Deployment Model, X-8 and G16 carried as adopted items (DECOR §Routed
  DECOR Items).
- Governance surfaces: each carrying visible lineage to the F:15/F:16
  preserved baselines; documentation distinguishing Reference →
  Operational → Application runtime (R-17-5).

## Potential Follow-On Work

- Routed items of record: WS-G — CF-WSG-1..5, DP-1..DP-6 (mandatory
  first-package disposition, R-17-6); WS-S — CF-WSS-1..2, Observability
  Tooling, Deployment Model, X-8, G16. Future LRV2 scope — CF-LRV2-1..3
  (Discovery Influence Differential · Relationship Influence
  Differential · Future Lens Expansion). Full table with locators: DECOR
  §Routed DECOR Items.
- Authority candidates, not pre-approved changes (ADDENDUM-01 §9):
  multi-user clean-room execution · additional lens features ·
  additional perspective features · new discovery primitives ·
  relationship influence mechanics · absence-preservation
  operationalisation.
- RESERVED-TO-AUTHORITY items: X-7 (Belief→Knowledge doctrine elevation
  + DI-4 ADR promotion); WSF-D1-OD1 (nomenclature amendment). SB-8
  residual AUTHORITY-DIRECTED-ONLY.
- Beyond-tranche direction: federated trust and mesh realisation (G16)
  as first steps toward ecosystem-scale trust; completion of the
  programme purpose — governed cluster capabilities become consumable,
  distributable, and operationally usable (programme-charter.md §2).

## Executive Summary

Tranche-15 proved that Lattice can exist — Proof of Existence. Tranche-16
proved that operational understanding can live — Proof of Operational
Utility, preserved under commit and tag `ecos-f16-operational-understanding-baseline`.
ECOS-F:17 opens the next stage under
AUTHORITY-ECOS-F-17-OPENING-01 (+ADDENDUM-01): Proof of Usability and
Proof of Trust. Its question is how real people, real applications, real
services and real organisations use and trust Lattice. Two workstreams
are active from opening: WS-G builds the operational surfaces — CLIs,
tooling, knowledge import/export/query, engram operations, governance
interfaces, runtime APIs and user-facing applications — as operational
instruments around, never replacing, the reference instrument `lrv`;
WS-S establishes the trust fabric — identity, authentication,
authorisation, RBAC, service trust, secrets, keys, encryption and
federated trust — for operational deployments, without altering the
clean-room semantics of the reference runtime. The `lrv` protection
regime (ADDENDUM-01) is the dominant activation boundary: every
behavioural change to the reference instrument requires its own
Authority act, deliberately separating usability work on operational
surfaces from stability of the clean-room. Fourteen foundational
assumptions are inherited as non-re-litigable, thirteen standing pauses
remain carried, carry-forward items are routed with a mandatory
first-package review (no item may silently disappear), and each
workstream executes only under its own recorded authority commission.
