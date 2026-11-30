# ECOS-F:10:0 — D-5: Operator Model

> Deliverable of ECOS-F:10:0 — Platform Surface Definition Review
> (commission AUTHORITY-ECOS-F-10-0-COMMISSION-01 §4 D-5; review only).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Commission question served: Q5 (AC-10-0-5).

## 1. Operator roles

Three operator roles are distinguished. The model deliberately keeps
the role inventory minimal — additional roles can be introduced by
later specification work if a real need appears, but each additional
role is a new administrative-power boundary to defend.

| Role | Definition | Primary surfaces | Powers |
|---|---|---|---|
| **OP-DEPLOY** — Deployment operator | Installs and initialises estate instances | PS-1, PS-6 | Deploy, verify, roll back a deployment |
| **OP-CONFIG** — Configuration operator | Maintains the formal configuration plane | PS-2 | Set/validate configuration within schema; produce configuration provenance records |
| **OP-OPS** — Operations operator | Runs the estate day-to-day | PS-7, PS-8 | Start/stop/restart; health verification; read operational events; raise findings |

Secrets handling (PS-4) and packaging (PS-5) are **procedural
obligations** attached to OP-DEPLOY and OP-CONFIG respectively rather
than separate roles: a secrets custodian role would concentrate
protective material handling in a way that invites F10-R-2 drift, and
packaging is the build-side continuation of OP-CONFIG's
reproducibility duty.

**Authentication mapping:** each role is a platform-plane
authentication subject (PS-3). Authentication establishes role
legitimacy for administrative actions only; it confers no capability
authority and creates no trust (PB-2, PB-3, PB-4).

## 2. Administrative actions catalogue

The following is the closed candidate catalogue of administrative
actions for F:10 specification. Any action outside this catalogue is a
specification finding to be routed, not an implementation opportunity.

| Action | Role | Surface | Governance relationship |
|---|---|---|---|
| A-1 Deploy estate instance | OP-DEPLOY | PS-1 | Acts on already-certified capability state |
| A-2 Verify deployment integrity | OP-DEPLOY | PS-1, PS-6 | Read-only against certified state |
| A-3 Roll back deployment | OP-DEPLOY | PS-1, PS-6 | Restores a prior certified packaged state; never rewrites capability state |
| A-4 Set configuration value | OP-CONFIG | PS-2 | Within schema; produces configuration provenance record (operational plane only — PB-8) |
| A-5 Validate configuration | OP-CONFIG | PS-2 | Read-only |
| A-6 Build package | OP-CONFIG | PS-5 | Must pass REGENERATION GATE unchanged (PB-12) |
| A-7 Verify package integrity | OP-CONFIG | PS-5, PS-6 | Read-only |
| A-8 Distribute package | OP-CONFIG | PS-6 | Integrity-preserving transport only |
| A-9 Provision secrets | OP-DEPLOY | PS-4 | Protective material to the operational plane; never persisted in estate state |
| A-10 Rotate/revoke secrets | OP-DEPLOY | PS-4 | Operational-plane lifecycle only |
| A-11 Start / stop / restart estate | OP-OPS | PS-7 | Restart never recomputes governance outcomes (D-3 §3.4) |
| A-12 Health / readiness check | OP-OPS | PS-7 | Read-only |
| A-13 Read operational events | OP-OPS | PS-8 | Read-only; evidence estate read-only (PB-11) |
| A-14 Raise operational finding | OP-OPS | PS-8 | Creates an operational record routed to Authority review — **not** a governance act |

## 3. Operational controls

Controls are the mechanisms that constrain administrative actions.
Proposed control set for specification:

| Control | Constrains | Doctrine anchor |
|---|---|---|
| OC-1 Role authentication gate — every administrative action requires authenticated role legitimacy | A-1..A-14 | PB-3, PB-4 |
| OC-2 Configuration schema validation — out-of-schema values are typed-refused | A-4, A-5 | PB-8, PB-10 |
| OC-3 Reproducibility gate — packaging must reproduce repository truth (empty-diff) | A-6, A-7 | PB-12 |
| OC-4 Secrets non-persistence invariant — secrets material provably absent from estate records | A-9, A-10 | PB-2 |
| OC-5 Restart purity invariant — restart performs no recomputation of certified outcomes | A-11 | PB-5, D-3 X-8 |
| OC-6 Read-only evidence posture — operational and observability access to the evidence estate is read-only | A-12, A-13 | PB-11 |
| OC-7 Action audit — every administrative action produces an operational audit record (who, what, when, under which configuration provenance) | A-1..A-14 | PB-4, PB-8 |

## 4. Operational boundaries vs governance

The operator model enforces the Q5 boundary (D-2 §4) at the level of
individual powers:

**OB-1 — No governance mintage.** No operator action creates a
governance-equivalent record: no register write, no pause lift, no
progression step, no reconsideration, no determination, no
certification or validation act. Operator records live exclusively in
the operational plane.

**OB-2 — No capability authority mutation.** No administrative action
can produce `executed=true`, `grants=true` or equivalent (PB-9; REQ-9-05
carried onto the platform plane).

**OB-3 — No trust creation.** Authentication, secrets and
configuration never become trust inputs or evaluators (PB-2, PB-3;
T-DARK-4 posture carried).

**OB-4 — Findings, not acts.** When operation surfaces a condition that
*seems* to require a governance response (e.g. a capability refusal
that operators are tempted to work around), the operator's only path is
A-14 (raise finding). The finding is routed to the Authority; it
changes nothing by itself.

**OB-5 — No certified-surface bypass.** Operators act through the
certified CLI/API estate surfaces (D-3 X-9); there is no administrative
backdoor by design, and any request for one is a routed finding (PB-5).

**OB-6 — Standing-pause respect.** No operator action can lift, weaken
or work around any of the thirteen standing pauses; pause-gated
territory is invisible to the operator model.

## 5. Adoption recommendation

The Authority is asked to adopt the three-role model (§1), the closed
administrative-action catalogue A-1..A-14 (§2), the control set
OC-1..OC-7 (§3) and the operational boundaries OB-1..OB-6 (§4) as the
authoritative Operator Model candidate for F:10 specification work,
subject to Authority disposition at review.

*End of D-5.*
