# OSSD-D6 — Candidate Service Contract Catalogue

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

Catalogue potential future service interfaces and determine, for each: **Justified**, **Premature**, or **Rejected** (OSSD-6). Trust classifications per OSSD-D5. This catalogue is a design inventory only — no contract is created by this commission (Explicit Non-Goals honoured).

## 2. Catalogue

| # | Contract | Posture | Determination | Rationale |
|---|---|---|---|---|
| S-1 | `Resolve(identifier) → verdict + posture + lineage` | Network service, TR-3 | **Justified (future, first-in-sequence)** | Deterministic, replayable, stateless read plane (RR-PD-2/3); strongest service candidate; contract semantics already fixed by RR-D2. |
| S-2 | `Query(class, id)` / `Enumerate(class)` | Network, TR-2/TR-3 | **Justified (future, with S-1)** | Same read-plane discipline; natural companions of S-1 in a Registry read contract family. |
| S-3 | `Discover(goal, scope) → ranked candidates + record` | Network, TR-3 | **Premature** | Governance-coupled (B-7, authority consultation); CF-PFR-2 reopening conditions (FR-1..FR-4) apply to any material change of discovery semantics; trust fabric must exist first, and an explicit Authority act should re-confirm discovery semantics unaltered. |
| S-4 | `Explain(ref) / Trace(ref)` | Network, TR-2 | **Premature** | Contract shape already stable in CLI/SDK, but explainability disclosure to external callers raises provenance-expectation questions best settled with WS-S. |
| S-5 | `Formulate(request) → understanding + advisory tension disclosure` | Network, TR-3 | **Premature** | Perspective invocation authorisation (TR-3) and TI-5A advisory-integrity guarantees must be preserved across a network boundary — only meaningful with identity/authorisation (WS-S). |
| S-6 | `AssessTension(scope) → TensionAssessment[]` | Any service posture | **Rejected** | Doctrine: tension is derived, recreatable, advisory-only; services derive, never own (ADR-0160; TDI-PD-5). A standalone tension contract creates ownership implication and governance-coupling risk (PT-5). Exposure remains via derivation surfaces inside other contracts' disclosures (e.g. S-5's advisory block). |
| S-7 | `Persist(document)` / write contracts | Network | **Rejected (pre-WS-S); Justified (post-WS-S, as governed write contract)** | The SP-3 governed write plane must not cross a trust-less boundary; post-WS-S a governed write contract is legitimate. |
| S-8 | `Exchange(export/import manifests)` | Network | **Premature** | Realised as CLI/SDK offline posture (RM-E); network transfer of record manifests is trust-sensitive (TR-3). |
| S-9 | `Reconcile() / Audit()` administrative contracts | Local administrative | **Rejected for T17** | Administrative operations belong to operator surfaces (P3, realised) until a multi-operator posture exists — which itself requires trust fabric. |

## 3. Recommended sequencing (informing OSSD-D10)

```text
Post-WS-S sequence:  S-1/S-2 (registry read family)
                  → S-4 (explain/trace disclosure family)
                  → S-5 (formulate, with tension advisory disclosure)
                  → S-7 (governed write contract)
Deferred/independent: S-3 (requires Authority re-confirmation of discovery
                       semantics), S-8 (exchange-over-network)
Permanently excluded: S-6 (tension as standalone contract)
```

## 4. Determinations

```text
OSSD-D6-A  Two contract families are Justified futures: the Registry read
           family (S-1/S-2) and the disclosure family (S-4); write (S-7)
           becomes justified post-WS-S.
OSSD-D6-B  Three are Premature: Discover (S-3), Formulate (S-5), Exchange
           (S-8) — gated on trust fabric and, for S-3, on explicit semantic
           re-confirmation under CF-PFR-2 conditions.
OSSD-D6-C  One is Rejected absolutely: AssessTension as a standalone
           contract (S-6) — doctrine, not sequencing.
OSSD-D6-D  Administrative contracts (S-9) are P3 territory; no service
           justification exists.
```

## 5. Traceability

```text
Finding:      The strongest future contract's semantics are already contract-fixed.
Evidence:     RR-D2 Resolve contract accepted in REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01.
Determination: S-1 is design-ready the moment trust posture exists.
Implication:  Post-WS-S service realisation starts from an accepted contract,
              reducing realisation risk to transport + trust integration only.
```
