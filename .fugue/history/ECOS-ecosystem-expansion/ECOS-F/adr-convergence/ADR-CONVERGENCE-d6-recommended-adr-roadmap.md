# ADR-CONVERGENCE-d6 — Recommended ADR Roadmap

**Deliverable:** D-6 of 6 (terminal) · Analysis-only. Nothing in this roadmap is executed by this commission; every step requires Authority authorisation.

---

## 1. Recommended Convergence Creation Order

Dependency-sequenced (each record consumes its predecessors by reference; CONV-06 is terminal):

1. **CONV-01 — Authority-Boundary Topology of Lattice 1.0** — the anchor. Every later record's authority-axis section depends on DT-1/DT-2/DT-6 being corpus-stated first.
2. **CONV-02 — Addressability and Discovery Architecture** — depends only on CONV-01; unlocks the DM chain for registry and federation records.
3. **CONV-03 — Registry Architecture and Canonical Meaning** — depends on CONV-01/02 (REG-1 needs both the topology primitive and the addressing layers); highest corpus-retirement value (legacy registry core).
4. **CONV-04 — Collaboration and Federation Across Authority Boundaries** — depends on CONV-01/03 (instruments reference domains and registries); retires the federation-readiness pair.
5. **CONV-05 — Mesh Architecture and the Federation Seam** — depends on CONV-01/04 (the seam rule is defined against both); carries the ADR-0144/F10-OQ3 reconciliation pointer.
6. **CONV-06 — Lattice 1.0 Definition** — terminal umbrella; consumes CONV-01..05; the F:13 entry citation.

Parallelisation is possible for CONV-02‖CONV-03 after CONV-01, but serial order preserves the citation chain cleanly and matches the F:12 work-unit order — recommended.

## 2. Accompanying Hygiene Steps (separate authorisation, not convergence ADRs)

- **H-1** — Records-hygiene correction note (Authority/GOV): DF-C = ADR-0144 Ratified; F10-OQ3..OQ6 resolved at the ratified plane; amend the :12:8-d3 D-3 classification and :12:7-d6 accounting accordingly. Does not reopen any :12:8 determination.
- **H-2** — Add `# Superseded ADR` pointer header to 0008 (matching 0046/0014 treatment), pointing at CONV-04.
- **H-3** — Add convergence pointers to the legacy registry core (0001–0009, 0014) pointing at CONV-03.
- **H-4** — `docs/adr/README.md`: add a "Governing Doctrine (Convergence)" section listing CONV-01..06.
- **H-5** — Numbering decision: **RESOLVED BY AUTHORITY ACT.** AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (AD-NR-1/AD-NR-2) allocates the reclaimed 0145–0150 gap to the convergence programme — ADR-0145=CONV-01 … ADR-0150=CONV-06 — and establishes the standing policy (AD-NR-6/AD-NR-7): no gap repurposing without an explicit Authority act; candidate-number alignment no longer presumed; dependency recorded in provenance where numbering order misleads (AD-NR-8). AD-NR-4 confirms CAND-0146 and ADR-0146 as distinct namespaces; AD-NR-5 confirms CAND-0146 remains governed by DA-FC-18 with no action authorised against it. The original recommendation in this item (0160+ band) is superseded. **Residual open item:** H-6 (marking CAND-0160/0161 as non-ADR realisation artefacts in the candidates README) was not covered by the act and remains available for a future candidate-estate hygiene pass.
- **H-6** — Candidate-estate hygiene: mark CAND-0160/0161 as realisation-phase artefacts (non-ADR) in the candidates README; retain CAND-0146 as live under DA-FC-18. *(Not addressed by AUTHORITY-ADR-NUMBERING-RECONCILIATION-01; optional.)*

**Preconditions note (act §7):** the Authority has made H-1 (DF-C/ADR-0144 correction note), H-2 (ADR-0008 supersession marker), H-3 (legacy registry-core pointers) and H-4 (README convergence section) formal preconditions — each shall be assessed and dispositioned before any convergence ADR is created, and may be executed alongside the convergence programme (SD-NR-1: next eligible activity = AUTHORITY-ADR-CONVERGENCE-01 or equivalent commission). These hygiene items remain unexecuted by this analysis commission; none has been performed.

## 3. Promotion / Merge / Retirement Lists

**Promotion recommended (independent):** CAND-0146 only — non-F:12 scope, owned by DEMO-ALIGNMENT/successor activity; not F:13-gated.

**Merge (absorbed into convergence, content preserved by pointer):**
- 0001–0009, 0014 → CONV-03 (legacy registry core; 0014 already superseded).
- 0008, 0046, 0047–0052 → CONV-04 (federation-readiness doctrine).
- 0095–0099 → CONV-02 (semantic-resolution vocabulary; retained, reconciled).

**Retirement (mark superseded, no rewrite):** 0014 (already), 0008 (H-2). No other record is retired — 19 major-overlap records remain authoritative as-promoted, read through the convergence layer.

**Standalone untouched families (authoritative as-is):** memory 0107–0114 (minus interpretive partials), relationship 0116–0120/0139, engram/understanding 0122/0123, lifecycle/tiering/preservation 0136/0137, operational governance 0138, canonical schema 0140, governance form 0141.

## 4. Final Output (per commission)

| Metric | Value |
|---|---|
| Current ADR count | **152 numbered ADR records** (156 files incl. 2 supporting records + 2 shared-number ADRs; + README) |
| Candidate ADR count | **40 candidate mains** (+ 91 supporting artefacts: sidecars, packages, reports — not ADRs) |
| Convergence ADR count | **6** (CONV-01..CONV-06, proposed identifiers) |
| ADRs recommended for promotion | **1** (CAND-0146, non-F:12 scope) |
| ADRs recommended for retirement | **2** (0008 via marker; 0014 already retired) |
| ADRs recommended for merge/absorption | **15** (registry core 0001–0009/0014 → CONV-03; federation-readiness band → CONV-04; 0095–0099 → CONV-02) |
| Estimated documentation simplification | ~19 records shift from "must be read whole for authority doctrine" to "read mechanism content + convergence pointer"; retrieval ambiguity on 4 of 6 planes eliminated; 2 absent-plane subjects gain corpus homes; net corpus growth of 6 files against de-facto doctrine surface reduction of roughly 20–25 records; zero content loss (pointers only) |

## 5. Creation Order (explicit, as required)

`CONV-01 → CONV-02 → CONV-03 → CONV-04 → CONV-05 → CONV-06`, with H-1 (records-hygiene correction) executed before or alongside CONV-05 (which cites it), and H-2/H-3/H-4/H-5 executed after the convergence records exist (pointers need targets).

## 6. Commission Compliance Statement

- **No ADRs created or modified.** All six deliverables are analysis records at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/adr-convergence/`.
- The commission defines no authority-act chain and no propagation obligations; no session-log/INDEX propagation has been performed for this analysis, and no pauses were lifted.
- The single doctrine-conflict finding (DF-C/ADR-0144 vs :12:7/:12:8 records) is routed to Authority/GOV as records hygiene (H-1); it does not reopen any accepted determination.
- Lattice repository untouched; documentation/analysis-only work; zero code changes.
