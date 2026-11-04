# ADR-GOV Tranche Map
## Expected Programme Topology

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | None (Programme-Level) |
| Document Type | Working State — Tranche Map |
| Subject | Expected Tranche Topology |
| Status | EXPECTATION — NOT A BINDING PLAN |
| Record Class | Working State Record |
| Stage | Programme Open |
| Classification | Operational |
| Discipline | Governance |

---

# 1. Status of This Map

This map records the **expected** tranche topology for ADR-GOV, derived from the D10 recommendation and FM-M4-D11-AUTHORITY-01 §6.

```text
THIS IS NOT A BINDING PLAN.

No tranche identifier other than those confirmed by
authority commissions is reserved or approved. Actual
tranche identifiers, sequencing and grouping are
established at tranche opening under the
fugue-tranche-open lifecycle.
```

# Tranche Status

```text
[X] ADR-GOV-T1  CLOSED 2026-11-02 (ADR-GOV-T1-CLOSURE-01, ENACTED);
                charter complete — 0101/0102/0103 ACCEPTED GOVERNANCE;
                records: .fugue/history/governance/ADR-GOV/ADR-GOV-T1/
[X] ADR-GOV-T2  CLOSED 2026-11-03 (ADR-GOV-T2-CLOSURE-01, ENACTED);
                charter complete — 0105 ACCEPTED GOVERNANCE;
                34 active open questions carried forward unchanged;
                records: .fugue/history/governance/ADR-GOV/ADR-GOV-T2/
[X] ADR-GOV-T3  CLOSED 2026-11-03 (ADR-GOV-T3-CLOSURE-01, ENACTED);
                charter complete — 0104 ACCEPTED GOVERNANCE (DG-02 reached
                via T3-D4; authority mechanics adopted AD-01…AD-11, authority
                structure explicitly non-adopted NA-01…NA-12);
                39 active open questions carried forward unchanged;
                successor recommendation: ADR-GOV-0106 REQUIRE ADDITIONAL
                EVIDENCE (scope-free, non-authorising);
                records: .fugue/history/governance/ADR-GOV/ADR-GOV-T3/
[X] ADR-GOV-T4  CLOSED 2026-11-03 (ADR-GOV-T4-CLOSURE-01, ENACTED);
                charter complete — evidence-acquisition objective discharged;
                T4-D4 rendered DG-04 (REQUIRE ADDITIONAL EVIDENCE; ADR-GOV-0106
                position unchanged); T4-D5 not authored (valid absence per R5);
                carry-forwards transferred unchanged (39 questions, IC-A…IC-E,
                0106 territory, 0104 residual risks, IR-6/IR-T4-1, TL-01…06);
                successor recommendation: ADR-GOV-0106 REQUIRE ADDITIONAL
                EVIDENCE (scope-free, non-authorising);
                records: .fugue/history/governance/ADR-GOV/ADR-GOV-T4/
```

---

# 2. Topological Principle

D5 found one coherent composition with two object scales and four binding variants. D10 recommended staged formalisation: strongest-evidenced areas first, weakest-evidenced last.

The topology therefore follows the evidence-strength gradient:

```text
Strong evidence        →  earliest tranches
Weak evidence          →  later tranches
Weakly-evidenced areas →  explicitly caveated tranches
```

---

# 3. Expected Tranche Topology

## T-1 — Core Cycle Formalisation

Expected scope:

```text
ADR-GOV-0101  Fugue Governance Lifecycle
ADR-GOV-0102  Governance Artefact Model
ADR-GOV-0103  Review and Challenge Process
```

Rationale: the lifecycle, artefact model and review/challenge process are the most stable and densely evidenced areas (D3, D4, D5). This tranche formalises the centre of the composition.

## T-2 — Open Question Governance

Expected scope:

```text
ADR-GOV-0105  Open Question Governance
```

Rationale: strongly evidenced across all six trails. Awaiting the T-1 artefact model so that destination governance and execution responsibilities can be reviewed against the ratified artefact concepts.

## T-3 — Authority Formalisation

Expected scope:

```text
ADR-GOV-0104  Ratification and Authority Model
```

Rationale: conditionally approved; weakest-evidenced dimension. Requires explicit treatment of the single-authority population, authority continuity gaps and authority variation gaps. Deferred until the T-1/T-2 vocabulary exists so caveats can be expressed precisely.

Refinement note (recorded at T3 opening, 2026-11-03): the ADR-GOV-T3 Opening Commission refines the T-3 expectation to evidence-first operation — evidence acquisition and evaluation (TO-12…TO-17) with conditional 0104 drafting (T3-D5) only on a DG-02/DG-03 decision-gate outcome. Consistent refinement of programme intent, not a contradiction: D11 §6 marks 0104/0106 CONDITIONALLY APPROVED, this map is explicitly not a binding plan, and the T2-CLOSURE-01 successor recommendation itself required additional evidence before 0104 work.

## T-4 — Programme Governance and Closure

Expected scope:

```text
ADR-GOV-0106  Programme Governance and Closure
```

Rationale: conditionally approved; depends on the multi-scale composition being codified through earlier tranches. Observed vs inferred programme behaviour must be distinguished per authority condition.

Refinement note (recorded at T4 opening, 2026-11-03): the ADR-GOV-T4 Opening Commission refines the T-4 expectation to evidence-first operation — evidence acquisition and evaluation (TO-18…TO-22) toward a future 0106 readiness decision gate (DG-04/DG-05), with T4-D5 conditional only on a DG-05 outcome. Consistent refinement of programme intent, not a contradiction: D11 §6 marks 0106 CONDITIONALLY APPROVED, this map is explicitly not a binding plan, and T3-CLOSURE-01's successor recommendation itself required additional evidence before 0106 work.

---

# 4. Expected Dependencies

```text
T-1 ──→ T-2
T-1 ──→ T-3
T-1, T-2, T-3 ──→ T-4
```

Dependencies are expectations. A single-tranche or other grouping remains possible if a future tranche-opening commission determines it — subject to evidence availability and review capacity.

---

# 5. Cross-Cutting Constraints (Apply to Every Tranche)

```text
BC-01–BC-05      authority boundary conditions
IC-01–IC-06      institutionalisation conditions
IC-A–IC-E        weakly-evidenced concerns remain visible
AG-01–AG-08      shared-understanding pre-drafting agreements
SP-01–SP-03      separation principles
```

---

# 6. Boundary Compliance

Working state recorded only under `.fugue/state/adr-gov/`. No tranche opened. No ECOS or FM-M4 artefacts touched.

---

End of Tranche Map