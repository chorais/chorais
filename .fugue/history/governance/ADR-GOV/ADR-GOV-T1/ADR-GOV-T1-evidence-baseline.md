# ADR-GOV-T1 Evidence Baseline
## Core Governance Codification

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T1 |
| Document Type | Tranche Evidence Baseline |
| Subject | Authorised Evidence for T-1 Codification |
| Status | ACTIVE |
| Record Class | Programme Record |
| Classification | Constitutional |
| Discipline | Governance |

---

# 1. Purpose

Establishes the authoritative evidence set for ADR-GOV-T1 codification and maps it to the three candidate ADRs. All drafting under this tranche cites this baseline by path and locator. No other evidence is admissible without governed admission.

# 2. Evidence Constraint

All source material resides under `.fugue/history/governance/FM-M4/` and is immutable: citable, never amendable (FM-M4-CLOSURE-01 §7; commission CB-03). Observed behaviour is citable; it is never automatically normative (R2).

# 3. Baseline Map

## 3.1 Programme and Authority Evidence

| Artefact | Locator | Role in T-1 |
|---|---|---|
| FM-M4-tranche-charter.md | whole | Original discovery mandate |
| FM-M4-programme-record.md | §6 Evidence Baseline | Evidence population definition |
| FM-M4-shared-understanding.md | whole | Methodology framing |
| FM-M4-evidence-catalogue.md | whole | Catalogue structure (itself a candidate artefact for 0102) |
| fm-m4-evidence-inventory.md | whole | Inventory structure (candidate artefact for 0102) |
| FM-M4-D11-AUTHORITY-01.md | §6 candidate dispositions; §7 BC-01…BC-05; §8 skills; §9 templates | Authority conditions binding T-1 drafting |
| FM-M4-RECONCILIATION-01.md | §3 RF-01…RF-07; §4 OI-01…OI-06 | Open concerns carried forward |
| FM-M4-CLOSURE-01.md | §7 successor relationship; §8 closure | Evidence-not-authority relationship |
| fm-m4-state-transition-record.md | whole | FM-M4 closure-execution evidence: state-domain governance observation (0101 §3.7) — admitted by governed admission, AM-02 of ADR-GOV-0101-AMP-01 |
| fm-m4-closure-inventory.md | whole | FM-M4 closure-execution evidence: state-domain governance observation (0101 §3.7) — admitted by governed admission, AM-02 of ADR-GOV-0101-AMP-01 |

## 3.2 Analysis Evidence (D3–D10)

| Artefact | Key locators | Role in T-1 |
|---|---|---|
| fm-m4-governance-pattern-analysis.md (D3) | trail-level pattern records | Observed behaviour source for 0101/0102/0103 |
| fm-m4-governance-primitives-analysis.md (D4) | §2 Cluster R — Recording (L37); §2 Cluster G — Gating (L52); §2 Cluster V — Verification (L63); §2 Cluster D — Determination (L80); §2 Cluster T — Traceability (L90) | Primitive register: source of lifecycle, artefact and review codification content |
| fm-m4-governance-model-analysis.md (D5) | §4.1 The composition (L62); §4.2 Composition bindings (L79); §4.3 Cycle closure (L91); §7.1–§7.4 coherence assessment (L145–167) | The single coherent composition — primary source for 0101 lifecycle and 0102 artefact composition |
| fm-m4-governance-gap-analysis.md (D6) | §2.1 Absent (L39); §2.2 Weakly evidenced (L52); §2.3 Incomplete (L61); §2.4 Variant-dependent (L73); §2.5 Unresolved (L85) | Gap population — defines what must NOT be codified and what carries visible caveats |
| fm-m4-governance-skill-opportunities.md (D7) | whole | Capability context; no skill design in T-1 |
| fm-m4-governance-risk-analysis.md (D8) | whole; structural singularity finding | Risk visibility requirement for 0101–0103 drafting |
| fm-m4-governance-institutionalisation-assessment.md (D9) | §6 IC-01…IC-06 | Institutionalisation conditions binding drafting |
| fm-m4-governance-adr-programme-recommendation.md (D10) | §4.1 Repeatability STRONG (L94); §4.2 Consistency (L101); §4.3 Traceability (L106); §4.4 Composability (L111); §4.5 Transferability WEAK (L116); §5.2 What is mature (L134); §5.3 What is not yet mature (L141); §6.2 Unknown (L168); §6.3 Weakly evidenced (L179); §7.1–7.3 ADR scope assessments (L198+) | Sufficiency boundaries per candidate ADR |

## 3.3 Trail Evidence (primary citation base)

```text
archive/fm-m4-evidence-review-adr-0101.md
archive/fm-m4-evidence-review-adr-0102.md
archive/fm-m4-evidence-review-adr-0103.md
archive/fm-m4-evidence-review-adr-0104.md
archive/fm-m4-evidence-review-adr-0105.md
archive/fm-m4-evidence-review-adr-0106.md
```

Six chronological reconstructions (358 GB-IDs population-wide). Drafting cites specific GB-IDs by trail document; GB-ID locators are resolved at drafting time, not pre-enumerated here.

# 4. Candidate-to-Evidence Mapping

## ADR-GOV-0101 Fugue Governance Lifecycle

| Aspect | Primary sources |
|---|---|
| Lifecycle states | D5 §4.1; D4 Cluster G (gating) |
| Transitions | D5 §4.1, §4.3 (cycle closure); D3 |
| Controls | D4 Clusters G, V (gating, verification) |
| Variants | D5 §4.2 (four binding variants); D6 §2.4 (variant-dependent gaps) |
| Traceability | D4 Cluster T; D10 §4.3 |
| Constraint | R6: observed lifecycle distinguishable from inferred |

## ADR-GOV-0102 Governance Artefact Model

| Aspect | Primary sources |
|---|---|
| Shared Understanding | FM-M4-shared-understanding.md as observed instance; D3 |
| Evidence Catalogue / Inventory | FM-M4-evidence-catalogue.md, fm-m4-evidence-inventory.md as observed instances |
| Review artefacts | D3; trail reviews (review records); D4 Cluster R |
| Amendment artefacts | D3; trail reviews (amendment packages); D4 Cluster R |
| Ratification artefacts | D3; trail reviews; D4 Clusters R, D |
| Authority artefacts | D3; D4 Cluster D — CAUTION: weakest-evidenced dimension (D6 §2.2; D8); authority-act observations begin at ADR-0105 trail |
| Programme records | D3; FM-M4 programme records as observed instances; D5 two-scale composition |
| Constraint | R6: artefacts must be evidenced within the FM-M4 population |

## ADR-GOV-0103 Review and Challenge Process

| Aspect | Primary sources |
|---|---|
| Review behaviour | D3; D10 §4 (most stable, densely evidenced area); all six trail reviews |
| Challenge behaviour | D3; trail reviews (independent challenge observations) |
| Amendment behaviour | D3; trail reviews (amendment cycles) |
| Verification behaviour | D4 Cluster V; D3 |
| Ratification preparation | D3; D4 Clusters R, D |
| Constraint | R6: review mechanisms evidence-traceable — every mechanism cites trail GB-IDs |

# 5. Weakly-Evidenced Concerns (IC-A…IC-E — visible in all drafting)

```text
IC-A  Authority continuity        — D10 §6.3; D6 §2.2
IC-B  Authority variation         — D10 §6.3; D6 §2.2
IC-C  Binding selection rules     — D10 §4.2 (PARTIAL on bindings); D6 §2.4
IC-D  Between-cycle governance    — D6 §2.1 (absent: no observed instance)
IC-E  Governance measurement      — D6 §2.1 (absent: no observed instance)
```

These shall appear in the affected sections of each draft as explicit caveats
or open questions — never resolved by assumption (R5; BC-03; IC-05).

# 6. Inadmissible Evidence

```text
Any source outside this baseline            — requires governed admission
FM-M4 evidence reinterpreted as normative   — prohibited (R2)
ECOS architecture documents                 — outside tranche scope (CB-01)
Unobserved authority structures             — prohibited (IC-02; BC-04)
```

---

# ADR-GOV-T1 State

```text
ADR-GOV-T1
STATE = OPEN

Evidence Baseline:
ACTIVE

Next Stage:
Candidate ADR Drafting (ADR-GOV-0101, 0102, 0103)
```

---

End of Evidence Baseline