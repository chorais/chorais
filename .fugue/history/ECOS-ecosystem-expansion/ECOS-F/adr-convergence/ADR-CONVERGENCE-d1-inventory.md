# ADR-CONVERGENCE-d1 — ADR Inventory

**Commission:** ECOS ADR Convergence Analysis Commission (analysis-only; no authority-act chain)
**Programme:** ECOS (ECOS-ecosystem-expansion) — post-F:12 closure analysis
**Deliverable:** D-1 of 6
**Effect:** Analytical record. Creates no architecture, ratifies nothing, modifies nothing.

---

## 1. Scope and Method

Inventoried:

- The authoritative promoted ADR corpus: `docs/adr/` (156 ADR files + README).
- The candidate estate: `.fugue/work/adr-candidates/` (131 files).
- Promoted-ADR provenance headers, status lines and supersession markers (grep-verified at source).
- The accepted F:12 determination estate (Tranche-12 history directory) for relevance mapping (detailed in D-3).

Classification conventions used throughout D-1..D-6:

- **ADR record** = a file in `docs/adr/` carrying a decision (ratified, accepted or proposed).
- **Supporting record** = a file under an ADR number that is not itself a decision (amendment review, supporting evidence).
- **Candidate main** = a numbered/labelled candidate draft in `.fugue/work/adr-candidates/`.
- **Supporting artefact** = candidate sidecar (quality review, readiness determination, remediation report, validation check) or stage package (analysis package, discovery package, conformance artefact). Sidecars and packages are **not ADRs** and are never classified P-1..P-6 as ADRs.

---

## 2. Promoted Estate Summary

| Measure | Value |
|---|---|
| Files in `docs/adr/` | 157 (156 ADR-area files + README) |
| Distinct ADR numbers | 152 |
| Distinct decision records | ~154 (two ADRs share number 0064; number 0093 comprises 1 ADR + 2 supporting records) |
| Unnumbered gaps in 0001–0144 range | 0145–0150 (six numbers unused) |
| Status evidence | All 156 files carry status/provenance; 10 files use non-standard placement (see §2.4) |

### 2.1 Family map (by number band)

| Band | Family | Count | Typical status |
|---|---|---|---|
| 0001–0009 | Registry core (registry, versioning, visibility, compatibility) | 9 | Proposed / Accepted (mixed) |
| 0010–0040 | Provenance, versioning, shims, compat | 31 | Mostly Proposed/Accepted |
| 0041–0059 | Test, federation-readiness, scena lifecycle | 19 | Mixed; 0046 explicitly Superseded |
| 0060–0073 | Docs, IDE, blueprints, CLI, agent bundles | 14 | Accepted/Ratified |
| 0074–0089 | Runtime v2, IR v2, debuggers, profilers | 16 | Accepted (some with implementation caveats) |
| 0090–0106 | Persona grammar, engine boundary, semantic-resolution foundation, identity, plugin/capability/resource, provenance-trust | 17 | Ratified/Accepted |
| 0107–0114 | Memory layer separation family | 8 | Ratified |
| 0115–0138 | Knowledge-fabric chain (ontology → assertion → facts → relationships → engram → understanding → governance → collection → discovery suite → mesh re-evaluation → visibility → federation trust → bridge lattice → lifecycle/tiering → preservation → operational governance) | 24 | Ratified (ECOS-F Architecture Authority dispositions, 2026-11-10..12) |
| 0139–0144 | Stage 1–6 completion chain (relationship storage + aggregates, canonical object schema, governance framework form, DF-A distributed fabric foundations, DF-B node/mesh membership, DF-C placement policy) | 6 | Ratified |
| 0151–0159 | Registry model corpus Wave 1–3 (identity, addressability, resolution, overlay reconciliation, federation architecture, registry discovery, trust & provenance, family governance, family federation) | 9 | Accepted (AD-ADR-*-SUBMISSION-01 determinations, 2026-11-25..26) |

### 2.2 Explicitly superseded / retired records (verified)

| Record | Supersession evidence |
|---|---|
| 0014 registry-version-compatibility-model | Header `# Superseded ADR`; duplicate-title with 0006 |
| 0046 federation-readiness-contract | Header `# Superseded ADR`; superseded by adopted federation doctrine (FED-1); duplicate-title with 0008 |
| 0077 / 0078 IR v2 pair | Self-described as preservable "unless superseded by approved ADR" (conditional, not superseded) |
| ADR-0092 | Supersedes an out-of-corpus design decision draft (`m3-superseding-decision-draft.md`) — lineage note only |
| ADR-0112 | Internal: co-tenancy model reclassified as Disclosed Co-tenancy (superseded per declared space) |
| ADR-0125 | Internal: Addendum A working data model superseded by Determination 6 |
| ADR-0129 | Records historical Group-DF candidate chain 0134→0135→0136→0137 as superseded (candidate numbering, not ADR supersession) |
| ADR-0130 | Records ADR-0126's provisional Wave 9 venue as explicitly superseded; carries FED-family supersession notes |
| ~20 further files | Contain 'supersed' in historical/lineage context only (no current-record supersession) |

### 2.3 Numbering anomalies (inventory findings)

1. **Gap 0145–0150** — six numbers unused; the 0141–0144 chain consumed 0144 (DF-C) and stopped. **[Dispositioned post-analysis]** AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (AD-NR-1/AD-NR-2) has since allocated this band to the Architecture Convergence ADR programme (ADR-0145..0150 = CONV-01..CONV-06); the gap is no longer accidental (RF-NR-1).
2. **Duplicate number 0064** — `0064-blueprints` and `0064-ecosystem-blueprints` are two distinct ADRs sharing one number.
3. **Triple 0093** — one ratified ADR (`ADR-0093-engine-boundary-architecture-and-protocol`) plus two supporting records (`ADR-0093-amendment-review-registry-ownership`, `ADR-0093-supporting-evidence`).
4. **Duplicate titles** — 0006 / 0014 (`registry-version-compatibility-model`); 0008 / 0046 (`federation-readiness-contract`).
5. **Prefix split** — files ≤0089 are `NNNN-title.md`; files ≥0090 are `ADR-NNNN-title.md`.

### 2.4 Status-line placement anomalies

Ten files carry no `Status:` field in the conventional position (0001–0009 band, 0014, 0046, 0088, ADR-0090–0094 trio, ADR-0101–0104 provenance-flagged variants, ADR-0151/0153–0159 use full provenance blocks instead). All were individually verified; none is statusless in substance — e.g. ADR-0151–0159 all carry `**Status:** Accepted — AD-ADR-*-SUBMISSION-01` with full ratification provenance.

---

## 3. Candidate Estate Summary

| Measure | Value |
|---|---|
| Files in `.fugue/work/adr-candidates/` | 131 |
| Candidate mains | 40 |
| Supporting artefacts (sidecars + packages) | 91 |
| Conventions | Per `.fugue/work/adr-candidates/README.md` — candidates are Project Working Artefacts (PWA-2); lifecycle IDEA → CANDIDATE → UNDER REVIEW → ACCEPTED / REQUIRES REVISION / DEFERRED / REJECTED / SUPERSEDED; transitions only by external authority |

### 3.1 Candidate mains — promotion mapping (title/provenance-verified)

| Candidate | Promoted as | Note |
|---|---|---|
| CAND-0107..0114 (memory family, 8) | ADR-0107..0114 | Ratified |
| CAND-0115 | ADR-0115 | Ratified |
| CAND-0117 | ADR-0116 | Numbering offset |
| CAND-0118 | ADR-0117 | Offset |
| CAND-0119 | ADR-0118 | Offset |
| CAND-0120 | ADR-0119 | Offset |
| CAND-0121 (relationship-aggregates) | ADR-0139 | Split promotion |
| CAND-0121 (relationship-storage-representation) | ADR-0120 | Split promotion |
| CAND-0122 | ADR-0121 | Offset |
| CAND-0123 | ADR-0122 | Offset |
| CAND-0124 | ADR-0123 | Offset |
| CAND-0126 | ADR-0124 | Offset |
| CAND-0128 | ADR-0125 | Offset (intentional, per ADR-0125 provenance) |
| CAND-0130 | ADR-0126 | Offset |
| CAND-0131 | ADR-0127 | Offset |
| CAND-0132 | ADR-0128 | Offset |
| CAND-0134 | ADR-0129 | Offset |
| CAND-0135 | ADR-0130 | Offset |
| CAND-0136 | ADR-0131 | Offset |
| CAND-0137 | ADR-0132 | Offset |
| CAND-0139 | ADR-0133 | Offset |
| CAND-0140 | ADR-0134 | Offset |
| CAND-0141 | ADR-0135 | Offset |
| CAND-0143 | ADR-0136 | Offset |
| CAND-0144 | ADR-0137 | Offset |
| CAND-0145 | ADR-0138 | Offset |
| CAND-0149 | ADR-0141 | Offset |
| CAND-0150 | ADR-0140 | Offset |
| DF-A | ADR-0142 | Ratified 2026-11-12 |
| DF-B | ADR-0143 | Ratified |
| DF-C | **ADR-0144** | Ratified 2026-11-13 — see §4 |

### 3.2 Candidate mains NOT promoted

| Candidate | Content | Current state |
|---|---|---|
| CAND-0146 (2 files) | Consolidate operator HTTP surfaces into Sutarti; demonstration truthfulness | Status **Candidate**. draft-r1 (2026-11-23) explicitly superseded within-candidate by revision D1 (`CAND-0146-operator-surface-consolidation-and-demonstration-truthfulness.md`). Origin: DEMO-ALIGNMENT. |
| CAND-0160 (3 files) | Registry Architecture Implementation Assessment (IMP-01) | REGISTRY-ARCHITECTURE realisation-phase artefacts, **SUBMITTED** 2026-11-26 (D-IMP-2). Assessment records, not ADR drafts. |
| CAND-0161 (3 files) | Registry Conformance Pathways (CON-01): conformance model + Chorais/Lattice pathway documents | REGISTRY-ARCHITECTURE realisation-phase artefacts, **SUBMITTED** 2026-11-26 (D-CON-1). Assessment records, not ADR drafts. |

### 3.3 Supporting artefacts (not ADRs)

- **Quality reviews / readiness determinations** — ~37 pairs attached to promoted candidates (e.g. CAND-0128 quality review 49/50 PASS; CAND-0135 45/50 PASS; CAND-0137 48/50 PASS). Historical stage evidence of promotion; retained per revision discipline.
- **Remediation reports** — CAND-0149, CAND-0150, DF-B (3).
- **Validation check** — DF-B review-validation-check (1).
- **Analysis/discovery packages** — CAND-0151..0159 (9 pairs, 18 files): pre-promotion stage artefacts of the registry-model corpus; the full drafts were promoted as ADR-0151..0159 (provenance verified: "promoted from candidate CAND-0151/0153" in ADR-0151/0153 ratification lines).
- **CAND-0146 analysis package** (1) — sidecar of the live candidate.
- **CAND-0160/0161 artefacts** (6) — counted under §3.2.

---

## 4. DF-C / ADR-0144 Verification Note (load-bearing for D-2/D-3/D-5)

Verified at source in `docs/adr/ADR-0144-placement-policy-framework.md`:

- **Status: Ratified**, 2026-11-13.
- Ratification: *ECOS-F Architecture Authority Disposition — ACCEPTED 2026-11-13*.
- Provenance: Stage-6 Commission (2026-11-13) authoring; *Register Reconciliation Act 2026-01* recorded DF-C as a Recommissioned Concern; ownership of **F10-OQ3, F10-OQ4, F10-OQ5, F10-OQ6** routed to DF-C by *ADR-0142 Determination 9* and resolved by ADR-0144; F9-FC10 traversal budgeting also resolved.

The accepted `:12:8` estate (`ECOS-F-12-8-d3-deferred-concern-disposition.md`) consumed "DF-C (ADR-0142 AD-05)" and "F10-OQ1..OQ8 (distributed-fabric-model L4225–4418, candidate-grade standings)" and classifies DF-C as *UNCOMMISSIONED, pause-listed*, routing F10-OQ3..OQ6 to category D-3 (future-programme candidates). ADR-0144 was ratified 2026-11-13 — i.e. **before** :12:7/:12:8 (2026-12-01). The candidate-grade shared-understanding record (`distributed-fabric-model.md`) likewise still shows F10-OQ3 as Deferred/Unassigned, superseded at the ratified plane by ADR-0144.

This is a **conflicting-doctrine finding**, recorded here and analysed in D-2 §5, D-3 §4, D-5 §3 and D-6 §5. Per commission restrictions, no correction act is executed; the finding is routed for Authority/GOV records-hygiene attention.

---

## 5. Inventory Verdict

- **Promoted:** 152 numbered ADR records across 156 files; corpus is complete and provenance-rich; no statusless ADRs in substance.
- **Candidates:** 40 mains — 36 promoted (classified P-1 in D-2), 1 live non-F:12 candidate (CAND-0146), 2 realisation-phase assessment sets never intended for ADR promotion (CAND-0160/0161); 1 promoted under a different label (DF-C → ADR-0144). Formal classification in D-2.
- **Superseded:** two explicitly superseded ADRs (0014, 0046), both legacy registry/federation-readiness material already folded into later doctrine.
- **Numbering hygiene:** five anomaly classes recorded (§2.3) — material for D-5 retrieval analysis.
