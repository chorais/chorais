# DECOR — DEMO-AL:1

> Authoritative tranche DECOR (promoted 2026-11-24 from working-state staging copy
> `.fugue/state/DEMO-ALIGNMENT/tranche-decor.md`). Reconciliation and closure disposition
> every category per decor-model §8/§9.

```text
Status: ACTIVE
DECOR anchor: DECOR-DEMO-AL:1 (Surface Alignment Tranche Activation) —
              activated 2026-11-24 by recorded opening authority (A2 grant,
              verbatim, 2026-11-23) under programme DEMO-ALIGNMENT
Charter provenance: TIER-2 (programme-charter.md · programme-map.md · tranche-map.md
                    + AD-DA-03 tranche topology)
Structure: five sections per fugue-governance/decor-model.md §3
Filesystem note: tranche directory DEMO-AL-1 (authority decision, colon-free storage);
                 governance identifier DEMO-AL:1 remains canonical
```

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| DA-R1 | AD-DA-02 admission rule is mandatory | Permitted work categories only: Truthfulness Correction · Alignment Correction · Readiness Improvement · Defect Remediation · Evidence Generation · Governance Preservation. All other categories default deny. Priority order on conflict: Truthfulness > Governance > Evidence > Readiness > Convenience. |
| DA-R2 | Mandatory consolidation sequence | Add → Validate → Burn-In → Retire. Do Not Delete First. Do Not Rewrite History. Do Not Port The Unneeded. |

## Design

**Mandate.** Deliver, through execution of CAND-0146 phases P1, P2, P3, P6, P7 and associated
supporting work:

```text
Single Operator Origin
Surface Consolidation
Authentication Alignment
Authorisation Alignment
Fabrication Elimination
Burn-In Validation
Retirement Readiness
```

**Success statement (verbatim intent, opening interview).** DEMO-AL:1 succeeds when: every
operator-facing capability is served through the consolidated surface, and every mounted value
is traceable to Runtime, Governance, or Evidence — or explicitly declared Unknown.

**Authority-context framing (FM-M3, interpretation guidance).** The tranche's true objective is
authority consolidation (many surfaces → one authority chain); success is structural prevention
— "the architecture no longer enables fabrication" — not corrective cleanup; Unknown is a
first-class state; every work package produces evidence as a primary output; sutarti is the
governed operator entry point, Presence the user-facing experience.

**Programme outcomes supported:** O-1 Single Operator Origin (primary), O-2 Truthful Surfaces,
O-6 Demonstration Provenance Integrity (foundation). Programme acceptance criteria advanced:
AC-1 (single operator origin, real data only), AC-2 (CAND-0146 executed phases evidenced;
disposition remains an external authority act).

**Exit expectations.** Closure requires: one operator origin only; no fabricated mounted values
on the consolidated surface; burn-in evidence (CAND-0146 VR-6 posture); reconciliation of all
five DECOR sections (decor-model §8/§9) with routed-item and register-row disposition; session
log carrying the evidence package (promotion evidence is a primary deliverable, not a
by-product).

### Non-Goals

- Narrative Audit (DEMO-AL:2 scope — debt register C11)
- Runtime Path Validation (DEMO-AL:3 scope)
- Mesh / Chaos / Telemetry Recovery (DEMO-AL:4 scope — debt register C7)
- ADR Promotion (external authority act; explicitly deferred — AD-DA-01 promotion NOT authorised)
- New Capability Development
- Platform Expansion

## Extensions

**Work streams authorised beyond inherited scope** (source: Authorised — CAND-0146 under
AD-DA-01 pre-promotion execution authority; each produces evidence as a primary output):

- **WS-1 · P1 Authentication plane into sutarti** — AuthMiddleware + `/auth` router, CSRF,
  sessions, tightened CORS; protect `/api/shutdown` and `/api/cluster/proxy` (debt register C3).
- **WS-2 · P2 Unified, config-driven security module** — collate multiple CSRF implementations
  and session-fingerprint strategies into one module; session and CSRF policies selectable via
  configuration; rate limiting becomes a policy choice, not duplicated code (debt register C4).
- **WS-3 · P3 Authorisation unification** — single RBAC layer through `rbac/enforcer.py`;
  RoleManager interface with a first backend in `~/.chorais/roles.yaml`; permission-vocabulary
  map reconciling the three vocabulary families (debt register C4, C8).
- **WS-4 · P6 Burn-in** — parallel operation of consolidated and legacy surfaces under
  validation; burn-in evidence collected.
- **WS-5 · P7 Retirement readiness** — route inventory disposition (not-ported rule applied at
  port time), Docker entrypoint defect (C9), `/api/presence/cluster` double registration (C10);
  no deletion before burn-in completion.

**Never ported (fabricated/surrogate surfaces — standing within DA-R2):**
`chorais/web/routes/runtime.py:51–56,117–153,179–183` (C1); `security/csrf.py` literal
`"token"` (C2); `performance/certification_endpoints.py` fabricated success (C6); simulator
mesh facades; routing endpoints ×2; `web/plugins/endpoints.py`; `auth_stub.py`.

### Routed DECOR Items

No predecessor tranche exists (first tranche of the programme); items routed from the
programme debt register §C (per its preamble, admission to tranche :1 scope requires this
tranche-opening record — admission is recorded here):

| Source (ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| programme-debt-register §C C1 | Fabricated routes on authenticated chorais-web surface | DEMO-AL:1 | Adopted — not ported per DA-R2 (fabrication eliminated structurally) |
| §C C2 | `security/csrf.py` literal `"token"` | DEMO-AL:1 | Adopted — not ported; replaced by unified P2 module |
| §C C3 | Dual operator surfaces; sutarti unauthenticated; open `/api/shutdown`, `/api/cluster/proxy` | DEMO-AL:1 | Adopted — WS-1 |
| §C C4 | Triplicated CSRF / triple session-fingerprint / dual-RBAC (~117 call sites) / multiple rate-limit strategies | DEMO-AL:1 | Adopted — WS-2, WS-3 |
| §C C5 | ~7,700 LOC dead in `chorais/web` | DEMO-AL:1 | Adopted — WS-5 (retirement readiness; no deletion first) |
| §C C6 | Unmounted certification endpoints returning fabricated success | DEMO-AL:1 | Adopted — not ported |
| §C C8 | RBAC string drift, three vocabulary families | DEMO-AL:1 | Adopted — WS-3 vocabulary map |
| §C C9 | Docker entrypoint defect (`uvicorn chorais.web.app:app`) | DEMO-AL:1 | Adopted — WS-5 (Defect Remediation) |
| §C C10 | `/api/presence/cluster` double registration; `set_current_mesh_topology()` never called | DEMO-AL:1 / DEMO-AL:4 | Adopted (registration fix, Defect Remediation); topology-call wiring deferred to DEMO-AL:4 |
| §C C12 | ADR-0081 boundary clause vs recorded practice | DEMO-AL:1 | Adopted — resolved by CAND-0146 at promotion (external act) |
| §C C7 | Chaos wire-time defects | DEMO-AL:4 | Deferred — out of scope (DA-R1) |
| §C C11 | Fabricated `story` twin; narrative beats | DEMO-AL:2 | Deferred — out of scope (DA-R1) |
| §A A1–A3 | Inherited ALPHA-DEMO obligations (sutarti cross-node stubs; suite-green; XM8 E3 re-freeze) | Unchanged external destinations | Out of scope — carried by reference; no silent absorption |

### Inherited Programme Obligations

- §A A1–A3 (see routed table): destinations unchanged; any touch requires explicit recorded
  re-route (programme charter constraint).
- Certification evidence riding runtime endpoints remains additive-only; historical records
  never edited (§B B9, DA-P3).

## Constraints

- **AD-DA-02 baseline freeze** — work packages admissible only via the six permitted
  categories (DA-R1); excluded categories default deny unless separately authorised;
  priority Truthfulness > Governance > Evidence > Readiness > Convenience.
  Source: `AUTHORITY-AD-DA-02-BASELINE-FREEZE.md`.
- **AD-DA-01 pre-promotion execution** — implementation/validation/integration/burn-in/
  evidence authorised; ADR Acceptance/Ratification/Promotion/Architectural Closure NOT
  authorised. Source: `AUTHORITY-AD-DA-01-PRE-PROMOTION-EXECUTION.md`.
- **Standing pauses carried forward unlifted (A1)** — debt register §B B1–B9 (listed in
  `active-tranche.md`); ADR-RX-01 remains active; no pause blocks this tranche.
- **Programme principles** — DA-P1 Demonstrations Must Be True; DA-P2 AP-1 inherited
  (governing); DA-P3 additive baseline discipline; DA-P4 no explanation dependency.
- **Protected areas** — `docs/adr/`, `docs/design/`, `docs/architecture/` approval-required;
  no protected-area modifications authorised during tranche execution except where separately
  governed; ADR promotion remains a separate authority act (opening interview §9).
- **Consolidation discipline** — DA-R2 sequence mandatory; chorais web retires only after
  burn-in; unneeded routes are not ported, never deleted first (CAND-0146 D3/D7).
- **Filesystem naming** — colon-free storage (`DEMO-AL-1`, `DECOR-DEMO-AL-1`); canonical
  governance identifiers keep the colon (opening interview §4; AD-DA-03 provenance preserved).
- **Activation boundary** — governance operation complete; execution work begins only under
  this DECOR's rulings; CAND-0146 promotion is an evidence-time external act.

## Opportunities

- **Registry refresh** — add the missing DEMO-ALIGNMENT row to `.fugue/programmes/INDEX.md`
  at the next registry-touching act (startup report; governance hygiene, Governance
  Preservation category; non-mandatory).
- **Policy-footprint broadening** — WS-2's config-driven session/CSRF/rate-limit policies may
  later expose a broader policy surface than the demonstration strictly requires (CAND-0146
  P2 design; non-mandatory; admitted only as Alignment Correction if executed).
- **Permission-vocabulary documentation** — the WS-3 vocabulary map may seed future
  documentation of the unified permission model (source: WS-3; non-mandatory).

## Risks

- **Regression surface during unification (C4)** — ~117 call sites across dual-RBAC and
  triple session-fingerprint code paths; mitigation: additive wiring per DA-R2, validation at
  each work stream, burn-in before any retirement.
- **Burn-in complexity** — parallel operation of consolidated and legacy surfaces may surface
  divergent behaviour; mitigation: burn-in evidence collection is a first-class WS-4 output.
- **CAND-0146 promotion timing** — external authority act; DEMO-AL:1 closure may precede
  promotion (AD-DA-01 discharge condition); mitigation: evidence package assembled
  continuously so promotion is evidence-ready.
- **Rate-limit/session policy selection** — config choices may require authority input where
  policy affects demonstrated behaviour; mitigation: surface choices as recorded decisions,
  default to truthfulness-preserving policies.
- **Unknown first-class state adoption** — surfaces accustomed to fabricated values must
  render Unknown without appearing broken; mitigation: explicit Unknown rendering patterns per
  CAND-0146 D4 (Category D).
