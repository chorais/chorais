# ECOS-F:10:0 — D-2: Platform Boundary Model

> Deliverable of ECOS-F:10:0 — Platform Surface Definition Review
> (commission AUTHORITY-ECOS-F-10-0-COMMISSION-01 §4 D-2; review only).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Commission questions served: Q2, Q3, Q5 (AC-10-0-2, AC-10-0-3).

## 1. Included responsibilities (the F:10 perimeter)

ECOS-F:10 owns the **operational realisation** of the PS-1..PS-8 surface
model (D-1 §3) for the already-validated capability estate:

| # | Included responsibility | Anchor |
|---|---|---|
| I-1 | Deployment model for single-node instances of the validated estate | PS-1; opening act TO-1; SI-1 |
| I-2 | Formal configuration model with provenance and validation | PS-2; TO-2 |
| I-3 | Secrets-handling requirements and absence-of-persistence evidence | PS-4; TO-3; F10-R-2 |
| I-4 | Platform-plane authentication boundaries (operator legitimacy only) | PS-3; TO-4; F10-R-3 |
| I-5 | Packaging and distribution with reproducibility and integrity evidence | PS-5, PS-6; TO-5 |
| I-6 | Operator-facing operational and observability surfaces | PS-7, PS-8; TO-6 |
| I-7 | Preservation of all certified architectural boundaries established by F:8/F:9 | TO-7; every surface |

## 2. Excluded responsibilities (the F:10 exclusions)

| # | Excluded responsibility | Routed to |
|---|---|---|
| E-1 | Re-opening Understanding, Re-Evaluation or Lifecycle | No tranche — settled estates (opening act §6) |
| E-2 | Modification of M-6 or M-7 | Prohibited (opening act §6) |
| E-3 | Revisiting CP-4 conclusions | Prohibited (opening act §6) |
| E-4 | Distributed execution machinery | Pause-gated; SI-1 (opening act §6) |
| E-5 | Lifting F:12 pauses or realising F:12 candidate capabilities | ECOS-F:12 (opening act §6, §8) |
| E-6 | Identity architecture | ECOS-F:12 (F12-A; D-4 §2) |
| E-7 | Snapshot Runtime | ECOS-F:12 (F12-A; D-4 §2) |
| E-8 | Sub-Lattice Realisation and the F12-B family | ECOS-F:12 (D-4 §2) |
| E-9 | Concurrency architecture, Sharding, Snapshot Distribution, Runtime Scale Controls | ECOS-F:12 (F12-C; D-4 §2) |
| E-10 | New reasoning capability of any kind | Prohibited (opening act §3) |
| E-11 | Trust evaluation of any kind | Prohibited — trust remains use-time only (ECOS-CON-TRUST-01 lineage) |
| E-12 | Certification-floor or certification-family modification | Prohibited — no new family; CP-5 DOES NOT EXIST |

## 3. Boundary constraints (binding on all F:10 work)

Each constraint is stated as an invariant that later F:10 specification
and realisation work must preserve and demonstrate. Where a constraint
carries forward a certified doctrine, the doctrine remains authoritative
and unchanged.

**PB-1 — Consumption, never redefinition.** Platform surfaces consume
the validated estates; no surface may modify capability semantics,
governance posture, or evidence behaviour. (TO-7; F10-R-1 response.)

**PB-2 — Secrets protect operation; secrets never create trust.** No
secret, credential or authentication artefact may become an input to,
or evaluator of, capability trust. Trust remains use-time only.
(F10-R-2 response.)

**PB-3 — Authentication ≠ Identity.** The authentication surface
establishes operator legitimacy for administrative actions only; it
does not create, carry or attest platform identity architecture.
(F10-R-3 response; identity remains F:12.)

**PB-4 — Administrative access never invalidates governance.** No
operator action, credential, or configuration may bypass, mutate, or
simulate a governance act; operators execute governance-recorded state,
they do not create it. (F10-R-4 response.)

**PB-5 — No certified-surface bypass.** Deployment and operation must
not require bypassing any certified surface; if an operational need
appears to require one, that need is routed to the Authority as a
finding, never implemented as a bypass. (M8-9 anchor.)

**PB-6 — Replay and lineage preservation.** Platform operations must
preserve pinned replay (REQ-9-08 lineage; F:8 deterministic replay
RP-1..RP-6) and AppendOnlyLineage provenance; packaging must reproduce
certified state byte-for-byte. No operational event may append to, or
recompute, capability lineage.

**PB-7 — Single-node posture.** All surfaces assume and preserve the
single-node deployment model (SI-1); no surface may introduce execution
topology, distribution of execution, or mesh propagation.

**PB-8 — Configuration is not governance state.** Configuration records
carry operational provenance only; they are not governance records, do
not alter register state, and confer no authority.

**PB-9 — Zero grant propagation.** No surface may create a path where
platform operation results in `executed=true`, `grants=true`, or any
equivalent authority mutation (REQ-9-05 doctrine carried onto the
platform plane).

**PB-10 — Fail-closed operations.** Every surface handles missing
credentials, invalid configuration, absent store/registry state and
secrets failures by typed refusal — never by fallback-to-open behaviour.

**PB-11 — Evidence-class separation.** Operational records (PS-7/PS-8)
are maintained in the operational plane and are never merged into the
certified evidence estate (EV-9-B/X/C and successors); consumption of
certified evidence by operators is read-only.

**PB-12 — Register and regeneration integrity.** Platform packaging and
deployment must preserve Register Revision 14 lineage and pass the
REGENERATION GATE unchanged; no operational act may modify the register.

## 4. The operational-control / governance boundary (Q5)

| Question | Operational control (F:10) | Governance (never F:10) |
|---|---|---|
| Who decides what runs? | Operators deploy/configure/pack what governance has already certified | Governance determines what may exist and what may be reconsidered |
| What can operators change? | Deployment placement, configuration values within schema, operational procedures | Nothing in the capability, boundary, certification or register estates |
| What happens on refusal? | Typed operational refusal; incident surfaced via observability | Governance act if a doctrine question arises (Authority-owned) |
| State created | Deployment, configuration, operational event records | Register state, lineage, progression, certification, validation records |

The boundary rule: **operational control acts on state that governance
has already created; it never creates state that governance would have
to create.** Any surface design that would require an operator to mint
a governance-equivalent record is a boundary violation and must be
rejected at specification review.

## 5. Relationship to the F:8/F:9 certified estates

The boundary model preserves, without modification:

- `ecos/understanding` boundary clause and BC-1..BC-8 (F:8).
- F:9 boundary estate: SR-1..SR-7 separation requirements; BX-9-1..BX-9-9
  exclusions; zero grant paths (REQ-9-05); pinned replay (REQ-9-08);
  fail-closed RI-5 posture.
- Trust separation doctrine: no trust caching, persistence or
  propagation anywhere in the platform plane (T-DARK-4 posture carried).

## 6. Adoption recommendation

The Authority is asked to adopt PB-1..PB-12 as the binding F:10
boundary constraints, and the I-1..I-7 / E-1..E-12 allocation as the
authoritative included/excluded responsibility model, subject to
Authority disposition at AUTHORITY-ECOS-F-10-0-REVIEW-01.

*End of D-2.*
