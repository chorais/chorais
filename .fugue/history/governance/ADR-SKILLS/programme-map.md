# ADR-SKILLS Programme Map

## ADR Capability Suite Design and Implementation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-SKILLS |
| Document Type | Programme Map |
| Stage | Programme Open — COMPLETE |
| Classification | Programme Record |
| Discipline | Governance |
| Date | 2026-11-04 |

---

# Programme

| Field | Value |
|---|---|
| Programme | ADR-SKILLS |
| Name | ADR Capability Suite Design and Implementation |
| Type | Capability Creation Programme |
| Status | **OPEN** |
| Opened | 2026-11-04 |
| Working-State Domain | `.fugue/state/adr-skills/` (exclusive) |
| Historical Record | `.fugue/history/governance/ADR-SKILLS/` |
| Relationship to ADR-GOV | Standalone programme — lineage and authority provenance only; NOT a sub-programme or tranche of ADR-GOV (IC-3); ADR-GOV remains OPEN · DORMANT (IC-2) |

# Purpose

Create a complete ADR skill suite capable of discovering ADR context, analysing evidence, drafting, quality-assuring, determining readiness for, and managing the lifecycle of Architectural Decision Records — producing ADRs that remain valid, industry-standard artefacts independent of Fugue, while consuming ADR-GOV governance and FM-M5 lifecycle capability without recreating or modifying either.

# Expected Topology

```text
ADR-SKILLS
  ├── [ ] AS-T1   Design & Specification — D1 (Skill Architecture), D2 (Capability
  │               Specifications), D3 (Quality & DECOR Methodology), D3A (DECOR
  │               Evaluation Framework), D4 (File & Skill Mapping), D5 (Implementation
  │               Plan) — conditional: opened only when authorised
  └── [ ] AS-T2   Implementation — execute the D5 plan; deliver the project-local
                  skill suite; demonstrate SC-01…SC-07 and AC-1…AC-7 — conditional:
                  opened only when authorised, and only if implementation is not
                  completed within AS-T1
```

# Topology Notes

- The tranche identifiers and split are **expectations, not a binding plan**. AS-T2 exists because the commission's success criteria (SC-01…SC-06) require demonstrated capability, which exceeds the commissioned D5 deliverable (an implementation plan); whether implementation completes within AS-T1 or requires AS-T2 is an AS-T1-level decision subject to recorded authority.
- No tranche is opened or authorised by programme open. The commission authorises the programme, not execution.
- Topology may evolve during programme execution through recorded authority.

# Programme Records

| Artefact | Location |
|---|---|
| Programme Charter | `.fugue/history/governance/ADR-SKILLS/programme-charter.md` |
| Programme Completion Model | `.fugue/history/governance/ADR-SKILLS/programme-completion-model.md` |
| Programme Debt Register | `.fugue/history/governance/ADR-SKILLS/programme-debt-register.md` |
| Programme Map | `.fugue/history/governance/ADR-SKILLS/programme-map.md` (this document) |
| Programme Inputs Report | `.fugue/state/adr-skills/programme-inputs.md` |
| Tranche Map (expectation) | `.fugue/state/adr-skills/tranche-map.md` |
| Programme Open Report | `.fugue/state/adr-skills/programme-open-report.md` |

---

End of ADR-SKILLS Programme Map