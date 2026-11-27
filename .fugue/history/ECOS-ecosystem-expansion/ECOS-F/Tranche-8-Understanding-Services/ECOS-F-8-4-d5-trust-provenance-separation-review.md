# ECOS-F:8:4 — D-5 Trust/Provenance Separation Review

> Work unit: **ECOS-F:8:4** — Provenance Carriage.
> Commission: **AUTHORITY-ECOS-F-8-4-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-4-commission-authority-act.md`). Date: 2026-11-27.
>
> **CONSUMPTION / SPECIFICATION RECORD.** This deliverable is the
> commission §3/D-5 review demonstrating **no trust-state persistence**
> and trust/provenance separation maintained. It implements no code,
> creates no trust records, amends no doctrine, and alters no ADR-0157
> semantics (commission §4).

---

## 1. Authority directives consumed (binding)

> "Trust is evaluated. Trust is not carried." — commission §5.
> "Carried provenance ≠ trusted provenance." — commission §5;
> ADR-0157 D-5 Sufficiency Clarification (L345–355): "Carried provenance
> is NOT trusted provenance. The carriage floor establishes
> EVALUABILITY. It does not establish acceptance, authority or trust."

These directives are consumed as the review's standard: every carriage
element specified in D-1/D-2 is checked below against the separation
requirements.

## 2. Separation architecture (consumed, not redesigned)

ADR-0157 D-10 (L475–515) names three trust surfaces: **Authority
Evaluation** (Layer A gate, admission-side), **Provenance Evaluation**
(the evaluation of the chain feeding Layer A), **Use Evaluation**
(Layer B gate, INV-2-owned). The Understanding Artefact class:

| Surface | Class posture |
|---|---|
| Authority Evaluation (Layer A) | **Absent from the class** — Layer A remains admission-side; no Layer-A surface is created by the class (INV-8-29; ECOS-CON-TRUST-01 §3 "conformant-by-absence") |
| Provenance Evaluation | Not performed by the class — the chain is carried, never evaluated into trust by any class behaviour; favourable provenance never writes a trust outcome (ADR-0157 D-6) |
| Use Evaluation (Layer B) | Not carried by the class — trust relevant to the class is evaluated only **at use**, by the consuming side, INV-2-owned, local and sovereign (INV-8-27; M6-8; ECOS-CON-TRUST-01 §3: ECOS-F:7 TRUST-USE-DECISION confirmed and subsumed as Layer B) |

The class realises none of the three surfaces; it is the *carried
object* whose provenance informs evaluations performed elsewhere.

## 3. Prohibited content — MUST NOT travel

The chain carries no trust verdict, authority grant, interpretation or
acceptance decision in any provenance element or any record field
(ADR-0157 D-5 MUST-NOT-travel L339–344; INV-8-8; validation obligation
V-4, :8:1 D-4 §3). An attempted extension carrying such content is a
typed invariant failure and the record is inadmissible (D-3 S-10).
`register.yaml` `provenance_chain` `carriage_model` `must_not` L245–248
is the register-declared form of the same prohibition: "Must not carry a
trust verdict; must not create trust propagation."

## 4. No stored trust state (AC-8-4-6)

| Check | Result | Trace |
|---|---|---|
| No trust field, trust metadata, trust verdict or trust posture of any kind exists on the record or any cache of it | **Structurally excluded** — the record's five semantic blocks (:8:1 D-1 §3) admit no trust block; absence guarantees are machine-checked | INV-8-26; AD-6; AN-1; ADR-0157 |
| The provenance block contains only PR-1..PR-6 answering surfaces and MAY-travel enrichment | Yes — every element's answer surface is descriptive provenance (D-1 §3); no surface is a trust surface | ADR-0157 D-4; `register.yaml` `provenance_chain` L249–307 |
| No registry-scope Trust Posture Record is created | Yes — none is required by ADR-0157 D-6 and none is created | ADR-0157 D-6 L382–386 |
| Trust evaluated only at use, never before, never at production, never cached | Yes — carriage attaches provenance at production/admission; evaluation happens at use, on the consuming side | INV-8-27; M6-8; ECOS-CON-TRUST-01 §5 |
| Layer-A stay-out | Yes — no Layer-A surface on the class (INV-8-29); any admission-side authority-trust concern routes through ECOS-CON-ADM-01 (ECOS-CON-TRUST-01 §4 D2) | ECOS-CON-TRUST-01 |

## 5. No trust propagation path (AC-8-4-7)

- **Trust outputs never travel as provenance.** Layer-B outcomes never
  travel with the artefact, in provenance, or across boundaries
  (INV-8-28; ADR-0157 D-7 FEDERATES/LOCAL list L415–423: provenance
  federates; trust verdicts are LOCAL, "never carried as provenance").
- **No propagation machinery exists in the model.** D-2 §6: the carriage
  model carries, extends and reads chains; it has no output channel that
  conveys a trust state anywhere. Provenance is consumed read-only
  (INV-8-10); read-only consumption cannot be a propagation path.
- **Federated exchange posture inherited.** If understanding ever
  federates, it would carry references + provenance only, never trust
  verdicts or interpretations (ADR-0156 D-4 / ADR-0157 D-5; :8:0 D-3
  §2.6); no federation runtime is authorised (GC-14).

## 6. Separation demonstration summary

| Separation requirement | Demonstrated by |
|---|---|
| Trust is evaluated, not carried | §2 (class realises no trust surface) + §5 (no propagation channel) |
| Carried provenance ≠ trusted provenance | D-1 §4 answerability-is-evaluability posture; complete floor still permits Authority Rejected (ADR-0157 D-5) |
| No stored trust state | §4 check table (AC-8-4-6) |
| No propagation path | §5 (AC-8-4-7) |
| MUST-NOT-travel enforced | §3 (INV-8-8; V-4; register must_not) |

## 7. Closest-approach review and routing posture (commission §5)

The elements of this work package closest to a trust surface were
reviewed against the commission §5 directive ("Any field design
approaching a trust surface routes under D-CON-1 CR-3 before
implementation proceeds"):

| Design point | Assessment | Disposition |
|---|---|---|
| **PR-2 Authority Domain** — a domain designation carried in provenance | A designation **references authority and never confers it** (ADR-0152 D-C/D-G); the element is a certified provenance element (ADR-0157 D-4), not a trust verdict; realising it as provenance is :8:1 D-3 §1 realised here, not a new trust surface | No CR-3 route raised — carried exactly as certified; no new field designed |
| **PR-5 Delegation posture** | Already routed as **RC-5** (:8:1 D-8): no delegation relationship is created; any future delegation is a separate authority act recorded in provenance | **Remains routed**; not proceeded against; not self-resolved here |
| **MAY-travel enrichment class** (governance-metadata context) | Enrichment is never a substitute for trust evaluation (ADR-0157 D-5). **No concrete enrichment field is specified by this work unit.** Any future enrichment field whose design approaches a trust surface routes under D-CON-1 CR-3 before design proceeds | Routing obligation recorded; nothing to route yet (no field exists) |
| **PR-6 digests** | Change-detectability requirement only; no integrity mechanism adopted (ADR-0157 D-4/D-11); digests are provenance, not attestation of trustworthiness | No route required |

**No field designed in this work package approaches a trust surface
closely enough to require a new CR-3 route before proceeding** — the
carriage elements are the certified ADR-0157 D-4 elements realised over
the :8:1 record blocks, and the review above records why each is not a
trust surface. Had any element required new trust-adjacent semantics,
work would have paused and routed under D-CON-1 CR-3 (commission §5);
none did. RC-2..RC-6 from :8:1 remain routed and were not proceeded
against.

## 8. Certification contact (C-5)

| Claim | Contact |
|---|---|
| **M6-4** | Separation is the boundary condition of the M6-4 provenance claim — provenance carries, trust evaluates |
| **M6-8** | §2/§4/§5 are the M6-8 substance of this work package (evaluated at use, never cached, never propagated); full M6-8 demonstration evidence remains :8:7 scope (:8:1 D-7 §1) |
| **CP4-C3** | Floor claim consumed unchanged — §4 confirms zero contact with the certified trust-consumption behaviour |
| **CP4-C6** | No provider or restart behaviour is added that could carry trust state; §4 cache check covers restart-stable absence |

*End of D-5.*
