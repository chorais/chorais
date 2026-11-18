# GOV concern records — ECOS-E-derived

Filed by authority commission (figurativelycthulhu), 2026-11-06, into the GOV
concern directory (`.fugue/future/gov/`; `GOV/` resolves to this directory).

**Source material:** [ECOS-E-12 Future GOV Integration Report
(E12-7 handoff package)](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-12-FUTURE-GOV-INTEGRATION-REPORT.md),
as accepted by the ECOS-E:12 Authority Disposition (Future Concern Registration
Determination). The ECOS-E:12 disposition recorded the concerns as IDENTIFIED
but NOT YET REGISTERED and stated that creation of these concern records
"remains a separate authority action." That authority action is now executed.

**Record contract:** GC identifiers are consumption records, not commissions.
They are registered future concerns only: no GOV concern below is active,
commissioned, scheduled or routed. ECOS-E does not own governance decisions
(ECOS-E:10 Governance Integration Determination; ADR-0093) — evaluation and
adjudication remain Host-owned. Each record cites the E:12 deliverable section
it derives from.

---

## GC-01

| Field | Record |
|---|---|
| Concern ID | GC-01 |
| Title | Capability Trust Evaluation |
| Source | [E:12 GOV Integration Report §7.1](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-12-FUTURE-GOV-INTEGRATION-REPORT.md#7-recommendations-future-concerns-only--not-implemented-here) |
| Status | Registered — not commissioned |
| Primary Category | GOV |
| Description | Future Host-owned evaluation of capability trust using governance-facing facts |
| Required Inputs | `GovernanceMetadata` plus the E:10 trust inputs: verification vocabulary (V-D/V-B/V-Du/V-C; states Unverified → Verified / Misadvertised / Unsupported / Unverifiable), maturity ladder (L1–L5), evidence classes (E-S/E-T/E-R/E-C/E-D/E-O), trust-audit baseline (`supports_write` trusted; no provider at L4/L5) |
| Constraints | ECOS-E assigns no trust; facts, not verdicts (E:12 disposition) |

## GC-02

| Field | Record |
|---|---|
| Concern ID | GC-02 |
| Title | Capability Verification Governance |
| Source | [E:12 GOV Integration Report §7.2](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-12-FUTURE-GOV-INTEGRATION-REPORT.md#7-recommendations-future-concerns-only--not-implemented-here) |
| Status | Registered — not commissioned |
| Primary Category | GOV |
| Description | Define verification workflows mapping the E:10 verification classes to evidence packages |
| Required Inputs | Capability projection supplies declaration-consistency (V-D) inputs today; behavioural (V-B), durability (V-Du) and condition-reachability (V-C) inputs require future evidence machinery |
| Constraints | Verification assignment is a GOV concern; ECOS-E exposes inputs only |

## GC-03

| Field | Record |
|---|---|
| Concern ID | GC-03 |
| Title | Capability Maturity Governance |
| Source | [E:12 GOV Integration Report §7.3](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-12-FUTURE-GOV-INTEGRATION-REPORT.md#7-recommendations-future-concerns-only--not-implemented-here) |
| Status | Registered — not commissioned |
| Primary Category | GOV |
| Description | Promotion/regression rules and evidence gates for the E:10 maturity ladder |
| Required Inputs | Maturity ladder L1 Declared → L5 Operational with Misadvertised / Unsupported / Unverifiable as valid non-promotional states; current baseline: no provider qualifies above L3 Demonstrated |
| Constraints | Maturity assignment is a GOV concern; not implemented within ECOS-E |

## GC-04

| Field | Record |
|---|---|
| Concern ID | GC-04 |
| Title | Capability Compliance Governance |
| Source | [E:12 GOV Integration Report §7.4](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-12-FUTURE-GOV-INTEGRATION-REPORT.md#7-recommendations-future-concerns-only--not-implemented-here) |
| Status | Registered — not commissioned |
| Primary Category | GOV |
| Description | Evaluate controlled-vocabulary conformance using projection diagnostics |
| Required Inputs | Unclassified-key diagnostics (`E12-CP-002`, `E12-CT-001`); derived-property declaration violations (`E12-CP-001`, `E12-CT-002`); ADR-0114 controlled vocabulary |
| Constraints | Adjudication stays Host-owned; diagnostics surface facts, never verdicts |

## GC-05

| Field | Record |
|---|---|
| Concern ID | GC-05 |
| Title | Capability Admissibility Governance |
| Source | [E:12 GOV Integration Report §7.5](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-12-FUTURE-GOV-INTEGRATION-REPORT.md#7-recommendations-future-concerns-only--not-implemented-here) |
| Status | Registered — not commissioned |
| Primary Category | GOV |
| Description | Define admissibility predicates over provider descriptor facts |
| Required Inputs | Structured facts from `ProviderDescriptor` / `GovernanceSurface`; registry admission remains registry-owned (`MemoryRegistry` admission validation, FC-003B G-1); security (`trust_level`) and provenance contract metadata domains required at admission; capability mismatch must fail loudly (ADR-0114 Determination 3) |
| Constraints | Registry admission and governance admissibility remain distinct; no admission authority shift (ADR-0093 / EBA-P) |

## GC-06

| Field | Record |
|---|---|
| Concern ID | GC-06 |
| Title | Provider Certification |
| Source | [E:12 GOV Integration Report §7.6](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-12-FUTURE-GOV-INTEGRATION-REPORT.md#7-recommendations-future-concerns-only--not-implemented-here) |
| Status | Registered — not commissioned; sequenced after deployment ownership exists |
| Primary Category | GOV |
| Description | Certification of providers against capability and evidence requirements |
| Required Inputs | Deployment (E-D) and operational (E-O) evidence classes — not yet producible by the Memory subsystem; must be supplied by future deployment/operations ownership before any capability can be elevated toward L4/L5 |
| Constraints | Certification decisions must not be embedded in provider implementations |

## GC-07

| Field | Record |
|---|---|
| Concern ID | GC-07 |
| Title | Provider Governance |
| Source | [E:12 GOV Integration Report §7.7](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-12-FUTURE-GOV-INTEGRATION-REPORT.md#7-recommendations-future-concerns-only--not-implemented-here) |
| Status | Registered — not commissioned |
| Primary Category | GOV |
| Description | Provider evolution oversight consistent with the ratified capability-evolution model |
| Required Inputs | ADR-0114 Determination 7 (additive evolution, tolerant readers, controlled vocabulary, loud failure; capability removal prohibited absent supersession-level authority review; identity-affecting change = deliberate migration); E:10 provider-evolution and migration-risk taxonomy (R1/R2/R3) |
| Constraints | Evolution remains governed by ADR-0114 Determination 7 and the E:10 evolution model; no protocol or contract change is authorised by registration |

---

## Related outstanding inputs

Audit backlog carried into GOV consumption (E:12 GOV Integration Report §4):
E:9 findings of record INV-9-5 through INV-9-12 (Faiss capability
misadvertisement, Qdrant durability unverified, namespace enforcement
asymmetry, delete absent from protocol, embedder/score incomparability,
fallback machinery absent, JSON CRUD gaps, decorative capability
declarations).

Targets: [A09 evaluation](../EVIDENCE-DISPOSITION-CATALOGUE.md#a09---governance-evaluation-and-frozen-evidence),
[A14 authority](../EVIDENCE-DISPOSITION-CATALOGUE.md#a14---authority-history-and-unresolved-meaning).
Potential `GOV-T*` tranche topics remain suggestions only.
