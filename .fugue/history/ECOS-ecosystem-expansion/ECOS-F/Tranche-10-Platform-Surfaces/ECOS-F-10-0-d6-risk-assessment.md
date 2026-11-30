# ECOS-F:10:0 — D-6: Risk Assessment

> Deliverable of ECOS-F:10:0 — Platform Surface Definition Review
> (commission AUTHORITY-ECOS-F-10-0-COMMISSION-01 §4 D-6; review only).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Commission obligation: refine F10-R-1..F10-R-4 and identify additional
> operational risks (AC-10-0-6).

## 1. Refinement of the opening-act risk register

### F10-R-1 — Operational Surface Creep (refined)

- **Opening-act statement:** the tranche may attempt to absorb runtime
  concerns already settled by F:8/F:9; surfaces consume validated
  capabilities, they do not redefine them.
- **Refinement:** the creep vector is now specific — the most likely
  first creep is *packaging or deployment "convenience" behaviour*
  that recomputes, re-validates or re-interprets capability state
  (e.g. a deploy-time health check that re-runs engine outcomes).
- **Refined response:** the three-class interaction model (D-3 §2)
  makes creep classifiable: any Class-X interaction is a violation by
  construction; the Class-X catalogue X-1..X-9 (D-3 §4) is the
  dark-test target list. D-4's facet-split test (operational vs
  architectural facet) is the second defence.
- **Residual risk:** MEDIUM — mitigated structurally, but every future
  surface specification must be reviewed against D-3/D-4.

### F10-R-2 — Secret Governance Leakage (refined)

- **Opening-act statement:** secrets handling may inadvertently become
  a trust-evaluation system; secrets protect operation, secrets do not
  create trust.
- **Refinement:** three concrete leakage paths identified — (a) secret
  content entering lineage/provenance/evidence/replay-digest records
  (D-3 X-3); (b) authentication material treated as trust evidence
  (D-3 X-7); (c) secrets provisioning logic growing admission-like
  "evaluation" behaviour of its own.
- **Refined response:** PS-4 carries an explicit absence-of-persistence
  invariant (OC-4) as a first-class evidence obligation, not a
  documentation note; PB-2/PB-3/PB-9 bind all surfaces.
- **Residual risk:** MEDIUM — the trust estate is the most
  doctrine-sensitive surface in the programme; dark tests required.

### F10-R-3 — Authentication Expansion (refined)

- **Opening-act statement:** authentication may expand into identity
  architecture work; authentication and identity are distinct.
- **Refinement:** the expansion vector is *scope justification* —
  "deployable authentication needs portable operator identity" is the
  argument by which identity architecture would re-enter. D-4 §2.1
  answers it with the facet split: platform authentication (F:10) vs
  identity architecture (F:12 F12-A), with a recorded handoff note
  instead of realisation.
- **Refined response:** PB-3 binding; D-4 handoff note; any
  authentication requirement that cannot be satisfied without identity
  semantics is routed to Authority review, never implemented.
- **Residual risk:** LOW-MEDIUM.

### F10-R-4 — Operator-Plane Governance Drift (refined)

- **Opening-act statement:** operator tooling may create paths around
  governance; administrative access does not invalidate governance
  doctrine.
- **Refinement:** the drift vector is the *findings path* — A-14
  (raise operational finding) is the single legitimate operator
  response to governance-adjacent conditions; the risk is that
  operational tooling accumulates "helpful" automation that acts on
  findings instead of routing them.
- **Refined response:** OB-1..OB-6 bind the operator model; OC-7 makes
  every administrative action auditable, so drift is observable; the
  closed action catalogue A-1..A-14 (D-5 §2) means any new action is a
  specification change requiring Authority disposition.
- **Residual risk:** LOW-MEDIUM.

## 2. Additional operational risks (executor-identified)

### F10-R-5 — Packaging-Truth Divergence — NEW — MEDIUM-HIGH

- **Description:** distributed artefacts diverge from repository truth
  (stale builds, partial estates, unregistered local modifications
  silently packaged). This directly threatens replay and certification
  continuity (M7-3, CP4-C5 lineage).
- **Consequence:** a deployed estate that is not the validated estate;
  certification claims attach to artefacts that were never validated.
- **Response:** OC-3 (REGENERATION GATE as a packaging gate — empty-diff
  mandatory); PB-12; package provenance records naming the exact
  register revision and gate result.
- **Note:** the lattice repository currently carries the uncommitted
  F:9 realisation estate; until that estate is committed, packaging
  work must treat repository-commit state as a packaging precondition.
  Recorded as an execution observation in the execution record.

### F10-R-6 — Configuration-State Conflation — NEW — MEDIUM

- **Description:** the configuration plane accretes state that is
  functionally governance state (e.g. flags that enable/disable
  fail-closed postures, admissibility behaviours, or pause-gated
  territory), producing a shadow authority channel.
- **Consequence:** PB-8 violated in practice; governance posture
  becomes operator-editable.
- **Response:** configuration schema validation with a **deny-by-default
  posture** (PB-10); schema review as an Authority-reviewed artefact;
  X-2 in the dark-test catalogue.

### F10-R-7 — Provenance Pollution by Secrets — NEW — MEDIUM

- **Description:** secret/credential material leaks into
  configuration-provenance records, operational audit records, or
  error messages, entering durable records contrary to PB-2.
- **Consequence:** protective material persisted in operational or
  certified records; absence-of-persistence evidence (M8-3) fails.
- **Response:** OC-4 as an evidenced invariant; redaction discipline in
  PS-7/PS-8 record formats; X-3 dark test.

### F10-R-8 — Observability-to-Assessment Drift — NEW — MEDIUM

- **Description:** operational telemetry (PS-8) is consumed as input by
  a capability estate (e.g. failure-rate telemetry "informing"
  re-evaluation), silently creating an assessment feedback loop the
  governance estate never ratified.
- **Consequence:** unratified evaluation channel; boundary doctrine
  drift (Assessment Never Grants chain preserved in name, bypassed in
  practice).
- **Response:** X-6 dark test; PB-11 evidence-class separation;
  observability records carry an explicit non-assessment marker in
  their format contract.

### F10-R-9 — Restart Recomputation — NEW — LOW-MEDIUM

- **Description:** restart/health machinery recomputes certified
  outcomes (replay verification evolving into outcome re-derivation),
  creating an unofficial second evaluation path.
- **Consequence:** X-8; replay doctrine erosion (M7-3).
- **Response:** OC-5 restart purity invariant; restart reads recorded
  outcomes only; X-8 dark test.

### F10-R-10 — Single-Node Assumption Erosion — NEW — LOW

- **Description:** surface convenience features (multi-target
  deployment lists, remote coordination) quietly introduce topology
  assumptions that SI-1 forbids, pre-empting F:12 mesh review.
- **Consequence:** L2-R-4 lock-in; distributed-execution pause
  undermined by platform-side assumptions.
- **Response:** PB-7 binding; D-4 §3 AE-3 (addressing awareness
  permitted, execution awareness prohibited); X-9 dark test.

## 3. Risk register summary

| ID | Risk | Rating | Primary defence | Dark-test linkage |
|---|---|---|---|---|
| F10-R-1 | Operational surface creep | MEDIUM | D-3 classes; D-4 facet split | X-1, X-2, X-9 |
| F10-R-2 | Secret governance leakage | MEDIUM | OC-4; PB-2/PB-3 | X-3, X-7 |
| F10-R-3 | Authentication expansion | LOW-MEDIUM | PB-3; D-4 handoff note | X-7 |
| F10-R-4 | Operator-plane governance drift | LOW-MEDIUM | OB-1..OB-6; OC-7 | X-4 |
| F10-R-5 | Packaging-truth divergence | MEDIUM-HIGH | OC-3; PB-12 | (gate-based, not dark) |
| F10-R-6 | Configuration-state conflation | MEDIUM | deny-by-default schema; PB-8 | X-2 |
| F10-R-7 | Provenance pollution by secrets | MEDIUM | OC-4; redaction | X-3 |
| F10-R-8 | Observability-to-assessment drift | MEDIUM | PB-11; non-assessment marker | X-6 |
| F10-R-9 | Restart recomputation | LOW-MEDIUM | OC-5 | X-8 |
| F10-R-10 | Single-node assumption erosion | LOW | PB-7; AE-3 | X-9 |

## 4. Adoption recommendation

The Authority is asked to adopt F10-R-1..F10-R-10 as the standing F:10
risk register (superseding the four-risk opening register), with the
X-1..X-9 dark-test catalogue (D-3 §4) as the mandatory negative-verification
estate for F:10 realisation-stage work.

*End of D-6.*
