# ECOS-CON-TRUST-01
## Trust Reconciliation Record — ECOS Trust Consumption Model vs ADR-0157 Layer-A / Layer-B Model

> Tranche: ECOS-F:POST-7-RESTART · Commission: RESTART-ECOS-01 · Phase 4
> Date: 2026-11-27
> **RECONCILIATION RECORD — CLASSIFY · MAP · TRACE · ROUTE ONLY.**
> This record changes no behaviour, amends no ADR, introduces no trust
> propagation, and implements nothing.

---

## 1. Concern

ECOS-F:7 certified a trust consumption model (TRUST-USE-DECISION,
certified at CP4-C3) **before** ADR-0157 (Trust & Provenance, adopted
corpus) defined the two-layer model. Successor trust work must map the
ECOS-era consumption onto Layer B and leave Layer A untouched, without
weakening any fail-closed property or introducing propagation.

## 2. Surfaces as realised (no reinterpretation)

**A — ECOS-F:7 TRUST-USE-DECISION** (certified CP4-C3; unchanged):

| Property | Realised posture | Locator |
|---|---|---|
| Evaluation timing | Trust evaluated **at use** (proposal-detected, use-time) | CR §Historical Determination L106–119 |
| Caching | Never cached | same |
| Failure | Fail closed; restart-stable; provider-stable | CR §Capability Summary |
| Grant posture | Zero grant paths (Assessment Never Guards—Assessment Never Grants; Trust Never Cached) | Doctrines D-1..D-7 |

**B — ADR-0157 two-layer model** (adopted corpus, normative):

- **Layer A** — authority trust; an **admission** concern; structurally
  separate; neither consumes nor produces Layer B outcomes (ADR-0157
  D-1/D-2/D-3).
- **Layer B** — use-posture evaluation; INV-2-owned; local evaluation
  posture, never propagated (ADR-0157 D-2/D-7).
- **Provenance** — PR-1..PR-6 chain travels with records, never becomes
  trust (ADR-0157 D-4..D-6).

## 3. Mapping (classification only)

| ECOS-F:7 element | ADR-0157 element | Classification |
|---|---|---|
| Use-time, never-cached trust evaluation | **Layer B** (use-posture, INV-2-owned) | **Conformant — confirmed and subsumed.** The ECOS-F:7 model is a realisation of Layer B semantics: local, use-time, uncached, fail-closed, provider-stable. CP4-C3 validated the behaviour ADR-0157 later doctrinised |
| (Absent in ECOS-F estate) | **Layer A** (authority trust at admission) | **Conformant-by-absence.** The ECOS-F estate performs no authority-trust admission; no Layer-A surface exists to reconcile. Successor work touching admission consults ECOS-CON-ADM-01 |
| Provenance carriage on ECOS determination/evolution artefacts | PR-1..PR-6 carriage floor (ADR-0157 D-5) | **Consumption rule recorded**: any new ECOS artefact class carries PR-1..PR-6 as the carriage model; chains extend only (D-CON-1 CR-5) |

## 4. Deltas and their disposition

| # | Delta | Disposition |
|---|---|---|
| D1 | Trust Never Cached doctrine (ECOS D-3) vs ADR-0157's structural separation | **No conflict.** The ECOS doctrine is preserved and strengthened by the corpus: Layer B's never-propagate rule (D-7) is stricter than and compatible with never-cache |
| D2 | Layer A/B structural separation has no ECOS-F-era counterpart | **Conformant-by-absence** — no change commissioned; the separation constrains *future* ECOS work only (any successor capability touching admission must keep Layer A concerns out of Layer B paths) |
| D3 | No trust propagation existed in ECOS-F; corpus prohibits it absolutely | **Confirmed — unchanged.** Zero propagation paths in the ECOS estate; prohibition inherited normatively |

## 5. Governance conclusion

The ECOS trust consumption model is **subsumed by** the ADR-0157 model
with no behavioural conflict, no weakened property, and no required
change. Successor constraint: ECOS trust work is Layer-B consumption only;
Layer A remains an admission-side authority concern consumed via the
certified pipeline (ECOS-CON-ADM-01); trust propagation remains absolutely
excluded from all successor scopes.

*End of ECOS-CON-TRUST-01.*
