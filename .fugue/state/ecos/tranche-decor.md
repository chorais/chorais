# Tranche DECOR — ECOS-F:17

> Working-state staging copy. Authoritative copy promoted to:
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-Applications-Trust/DECOR.md`

Status: ACTIVE (staged)
DECOR anchor: DECOR-ECOS.F-17 (ECOS-F:17 Tranche Activation) — activated
  2026-12-10 by ECOS Authority (AUTHORITY-ECOS-F-17-OPENING-01 §15; opening
  executed under that act + ADDENDUM-01)
Charter provenance: TIER-1
Structure: five sections per fugue-governance/decor-model.md §3

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| R-17-1 | Fourteen foundational assumptions inherited | Perspective Conditioning · Multi-Perspective Conditioning · Confidence Families · Interpretation Vocabulary · Knowledge Evolution · Cross-Service Understanding · Operational Recovery · Governed Runtime Behaviour · Replay · Recovery · Governance · Traceability · Evidence Lineage · Buildability remain accepted foundations, not re-litigable unless explicitly reopened by Authority Act (OPENING-01 §5) |
| R-17-2 | lrv remains the Permanent Reference Instrument | Authoritative · Replayable · Auditable; shall not be retired; future operational surfaces coexist with it (OPENING-01 §10) |
| R-17-3 | lrv is a Protected Programme Asset | Roles RP-1..RP-5 permanently assigned (Reference Runtime · Canonical Example Executor · Replay Investigation Runtime · Coverage Verification Runtime · Architecture Validation Runtime); behavioural change classes LC-1..LC-9 require an explicit Authority act before implementation; routine Bug Fix / Refactoring / Documentation / Performance / Build / Developer Ergonomics work producing no behavioural change proceeds without escalation; escalation triggers AT-1..AT-5 (ADDENDUM-01 §§4–8) |
| R-17-4 | Serial commissioning retained | Each workstream activation requires its own recorded authority commission (carried R-16-4; G-11/G-12 retained); WS-G and WS-S are ACTIVE by the opening act but their execution work is commissioned workstream-by-workstream |
| R-17-5 | Documentation runtime distinction | Future documentation shall explicitly distinguish Reference Runtime → Operational Runtime → Application Runtime, avoiding confusion of Validation with Operational Usage (ADDENDUM-01 §12) |
| R-17-6 | Mandatory carry-forward review | The first charter, assessment or execution package of each workstream shall explicitly disposition CF-LRV2-1..3, CF-WSG-1..5, CF-WSS-1..2 (and DP-1..DP-6); no item may silently disappear (OPENING-01 §12; ADDENDUM-01 §7) |

## Design

Mandate: answer the tranche question of record — *How do real people,
real applications, real services and real organisations use and trust
Lattice?* (OPENING-01 §2) — through two workstreams:

- **T17-W1 WS-G — Applications & Runtime Surfaces.** Primary owner of:
  Operational CLI · Developer CLI · Operator Tooling · Knowledge Import ·
  Knowledge Export · Knowledge Query · Engram Operations · Administrative
  Surfaces · Governance Interfaces · Runtime APIs · User-Facing
  Applications (OPENING-01 §6), with stewardship alignment per the
  Service Nomenclature & Stewardship Model, Distributed Fabric Model,
  Operational Model and Knowledge Exchange Model of record. Guiding
  principle: **Proof Of Usability** — can users, operators, developers
  and applications actually use Lattice? (§8)
- **T17-W2 WS-S — Security & Trust.** Primary owner of: Trust Fabric ·
  Identity · Authentication · Authorisation · RBAC · Service Trust ·
  Secrets · Keys · Encryption · Federated Trust, together with the
  security implications of a distributed understanding fabric (§7).
  Guiding principle: **Proof Of Trust** — can users, operators, services
  and organisations trust Lattice? (§9)

Maturity ladder of record: WS-F defined the environment → LRV2 validated
the environment → **WS-G builds the surfaces** → **WS-S establishes
trust** (OPENING-01 §11).

Exit expectations: closure/ratification will require measurable
demonstration against workstream acceptance criteria set at commissioning
(R-17-4), with no loss of replayability, traceability, evidence lineage
or governance in any capability surfaced operationally (ADDENDUM-01
AT-5 concerns), no silent promotion of SR-2/SR-5/dormant capabilities
(Presence ≠ Influence), and explicit Reference/Operational/Application
runtime distinction in documentation (R-17-5).

Supported programme outcomes: the ECOS programme purpose — "governed
cluster capabilities become consumable, distributable, and operationally
usable" (programme-charter.md §2) — is directly advanced by this
tranche's Proof Of Usability and Proof Of Trust objectives.

### Non-Goals

- Re-litigation of the fourteen foundational assumptions (R-17-1)
- Realisation Validation — explicitly excluded by the tranche
  classification (OPENING-01 §3)
- Behavioural change to `lrv` without an explicit Authority act (R-17-3;
  LC-1..LC-9)
- Replacing `lrv` or absorbing its responsibilities (R-17-2; ADDENDUM-01
  §10: WS-G builds operational instruments around the reference
  instrument)
- Forcing reality to look like the clean-room — `lrv` remains the
  definitive single-user, single-runtime, all-other-things-equal answer
  (ADDENDUM-01 §3)
- Security controls automatically applied to the reference instrument —
  security belongs to operational deployments; WS-S shall not alter
  preserved clean-room semantics without an explicit Authority act
  (ADDENDUM-01 §11)
- Thirteen standing pauses (UNLIFTED; carried constraints)
- F:15/F:16 closure reopening; promotion of SR-2/SR-5/dormant
  capabilities without new evidence (Presence ≠ Influence)

## Extensions

- **T17-W1 WS-G** (Authorised — OPENING-01 §4/§6): Applications &
  Runtime Surfaces workstream, chartered of record
  (AUTHORITY-ECOS-F-16-WS-G-CHARTER-01) and declared READY
  (DISPOSITION-02 §9); ACTIVE by this opening.
- **T17-W2 WS-S** (Authorised — OPENING-01 §4/§7): Security & Trust
  workstream; ACTIVE by this opening; commissioning to follow per
  R-17-4.

### Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| COVERAGE-ENRICHMENT-02-DISPOSITION-01-ADDENDUM-01 §3 (SR-2) | CF-LRV2-1 Discovery Influence Differential | Future LRV2 scope | Adopted as carried item — routed out of F:17 (not WS-G/WS-S work); disposition at future-LRV2 activation |
| COVERAGE-ENRICHMENT-02-DISPOSITION-01-ADDENDUM-01 §3 (SR-2) | CF-LRV2-2 Relationship Influence Differential | Future LRV2 scope | Adopted as carried item — routed out of F:17 |
| COVERAGE-ENRICHMENT-02-DISPOSITION-01-ADDENDUM-01 §3 (G-1/G-2) | CF-LRV2-3 Future Lens Expansion | Future LRV2 scope | Adopted as carried item — routed out of F:17 |
| COVERAGE-ENRICHMENT-02-DISPOSITION-01-ADDENDUM-01 §4 (GAP-1) | CF-WSG-1 EX-CONF (Confidence Family Canonical Example) | T17-W1 WS-G | Adopted — mandatory review at first WS-G charter/execution package (R-17-6) |
| COVERAGE-ENRICHMENT-02-DISPOSITION-01-ADDENDUM-01 §4 (GAP-2) | CF-WSG-2 EX-EXCH (Exchange Canonical Example) | T17-W1 WS-G | Adopted — mandatory review (R-17-6) |
| COVERAGE-ENRICHMENT-02-DISPOSITION-01-ADDENDUM-01 §4 | CF-WSG-3 EX-LENS-101 | T17-W1 WS-G | Adopted — mandatory review (R-17-6) |
| COVERAGE-ENRICHMENT-02-DISPOSITION-01-ADDENDUM-01 §4 (R7) | CF-WSG-4 Stewardship Naming Guidance | T17-W1 WS-G | Adopted — binding on all WS-G surfaces and documentation (R-17-6) |
| COVERAGE-ENRICHMENT-02-DISPOSITION-01-ADDENDUM-01 §4 (GAP-7) | CF-WSG-5 Invocation Guidance | T17-W1 WS-G | Adopted — binding on WS-G invocation surfaces and docs (R-17-6) |
| COVERAGE-ENRICHMENT-02-DISPOSITION-01-ADDENDUM-01 §5 (SR-5) | CF-WSS-1 Trust Fabric | T17-W2 WS-S | Adopted — mandatory review (R-17-6) |
| COVERAGE-ENRICHMENT-02-DISPOSITION-01-ADDENDUM-01 §5 | CF-WSS-2 Identity / Keys / Secrets (incl. commission §8 expansion: Authentication · Authorisation · RBAC · Secrets · Keys · Encryption · Federated Trust) | T17-W2 WS-S | Adopted — mandatory review (R-17-6) |
| SUCCESSOR_INPUTS.md §2d | DP-1..DP-6 documentation-preservation obligations (Lens Behaviour · Perspective Conditioning · Knowledge Evolution · Governed Knowledge Transfer · Operational Recovery · Governed Runtime Behaviour) | T17-W1 WS-G (successor documentation work) | Adopted — mandatory review (R-17-6) |
| WS-F-DISPOSITION-01 §5 | Observability Tooling | T17-W2 WS-S | Adopted as carried item |
| WS-F-DISPOSITION-01 §5 | Deployment Model | T17-W2 WS-S | Adopted as carried item |
| F:15 successor inputs (via SUCCESSOR_INPUTS.md §4) | X-8 re-execution/assurance-cycle policy; G16 mesh/federation realisation | T17-W2 WS-S | Adopted as carried items |
| SUCCESSOR_INPUTS.md §4 | X-5, X-6, G1 — executor-proposed destinations | Per §4 flags (WS-G/WS-S adjacency) | Carried as EXECUTOR-PROPOSED — flagged, never asserted as facts of record; confirmation required by successor-charter or Authority act |
| SUCCESSOR_INPUTS.md §4 | X-7 (Belief→Knowledge doctrine elevation + DI-4 ADR promotion); WSF-D1-OD1 (nomenclature amendment) | ECOS Authority | RESERVED-TO-AUTHORITY — carried, not work of this tranche |
| SUCCESSOR_INPUTS.md §4 | SB-8 residual | ECOS Authority | AUTHORITY-DIRECTED-ONLY — carried |
| SUCCESSOR_INPUTS.md §3 | X-1..X-4, F12-OQ5, WSF-D7-OD1 | — | Incorporated of record (executed within LRV2) — carried as incorporated, not open work |
| OPENING-01 §9/§10 (candidates) | Multi-user clean-room execution; additional lens/perspective features; new discovery primitives; relationship influence mechanics; absence-preservation operationalisation | Future authority acts | Recorded as candidates, not pre-approved changes (ADDENDUM-01 §9) |

### Inherited Programme Obligations

- Preservation of the operational baseline without modification
  (closure commission §7; PRESERVATION-01/-02; tag
  `ecos-f16-operational-understanding-baseline` both estates)
- `lrv` preservation, authority control and clean-room runtime
  protection regime (ADDENDUM-01 in full)
- Stewardship naming discipline (CF-WSG-4; WS-F Stewarded Services
  determination)
- PATH-01 pause-gating discipline; thirteen standing pauses carried
  UNLIFTED
- G-11/G-12 programme-governance control of commissioning and commits

## Constraints

- Thirteen standing pauses — UNLIFTED, transferred unchanged from
  F:13/F:14 through F:15/F:16 (`prior-tranche.md` §Standing Pauses);
  none names ECOS-F:17; disposition reserved to the ECOS Authority
- `lrv` Protected Programme Asset regime (R-17-3; ADDENDUM-01) — the
  dominant activation boundary of this tranche
- Serial commissioning (R-17-4): WS-G/WS-S execution requires
  per-workstream authority commissions
- Fourteen foundational assumptions non-re-litigable (R-17-1)
- Classification boundary: this tranche is NOT Realisation Validation
  (OPENING-01 §3)
- Presence ≠ Influence doctrine of record (DISPOSITION-02 §11): surfaces
  must not silently convert presence into claimed influence
- No promotion of SR-2/SR-5/dormant items without new evidence
- Registry/state propagation discipline (refresh-at-act; preservation
  records)
- Executor-proposed destinations (X-5, X-6, G1) require confirmation
  before treatment as of record
- Protected areas: `archive/` always; `docs/architecture/`,
  `docs/design/`, `docs/adr/` approval-gated; generated dirs never
  hand-edited

## Opportunities

- WS-G canonical-example programme (EX-CONF, EX-EXCH, EX-LENS-101) as
  the developer-experience backbone — recognised route to Proof Of
  Usability (CF-WSG register; ADDENDUM-01 §4)
- Documentation runtime-distinction structure (Reference → Operational →
  Application) as a reusable explanation architecture (R-17-5;
  ADDENDUM-01 §12)
- Absence-preservation operationalisation — strongest dormancy finding
  and clearest future-exercise candidate of record (COVERAGE-ENRICHMENT-02
  §5) — remains a candidate for future Authority approval (ADDENDUM-01
  §9), not pre-approved work

## Risks

- **Authority friction risk:** every `lrv` behavioural change requires
  its own Authority act (LC-1..LC-9; AT-1..AT-5) — deliberate friction
  between usability work and the reference instrument; mitigation:
  route usability work to operational surfaces, keep `lrv` stable
  (ADDENDUM-01 §§5–9)
- **Capability-edge risk:** SR-2 (discovery/relationship influence
  differentials) and SR-5 (ontology runtime surface; trust fabric) are
  the honest edges of the accepted record; Presence ≠ Influence —
  surfaces must not overclaim (DISPOSITION-02 §11; charter §13)
- **Naming/trust risk:** presenting stewardship domains as runtime
  services would create a false trust posture — the opposite of Proof
  Of Trust; CF-WSG-4 binds all user-facing surfaces (charter §13)
- **Dependency risk:** WS-G surfaces inherit LRV2 operational variance;
  Journal Evidence Reuse doctrine and replay posture (Preserve →
  Explain → Replay) must survive operational surface construction
  (charter §13)
- **Governance risk:** registry/state propagation drift between act
  filing and state write points; mitigation: refresh-at-act discipline,
  preservation records (charter §13; closure report §6.5)
