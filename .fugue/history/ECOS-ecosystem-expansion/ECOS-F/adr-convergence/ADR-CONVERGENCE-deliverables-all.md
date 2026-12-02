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

1. **Gap 0145–0150** — six numbers unused; the 0141–0144 chain consumed 0144 (DF-C) and stopped.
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
# ADR-CONVERGENCE-d2 — Promotion Analysis

**Deliverable:** D-2 of 6 · Analysis-only. Creates, promotes, merges or retires nothing.
**Consumes:** D-1 inventory; `.fugue/work/adr-candidates/README.md` lifecycle rules; promoted-ADR provenance headers; the accepted F:12 estate.

---

## 1. Classification Scheme (per commission)

| Class | Meaning |
|---|---|
| P-1 | Already promoted |
| P-2 | Promotion recommended |
| P-3 | Merge into another ADR |
| P-4 | Superseded by accepted doctrine |
| P-5 | Requires redesign |
| P-6 | Historical only |

Classes apply to **candidate mains**. Supporting artefacts (sidecars, packages) are not ADRs and are dispositioned separately in §6. Convergence recommendations for the *promoted* corpus are carried in D-4 (the commission's merge/supersede analysis at corpus level).

---

## 2. Classification of Candidate Mains

### 2.1 P-1 — Already promoted (37 mains)

CAND-0107..0115, CAND-0117..0124, CAND-0126, CAND-0128, CAND-0130..0132, CAND-0134..0137, CAND-0139, CAND-0140, CAND-0141, CAND-0143..0145, CAND-0149, CAND-0150, DF-A, DF-B, DF-C — 37 mains, each with a verified promoted counterpart (D-1 §3.1):

- CAND-0107..0114 → ADR-0107..0114 (Ratified).
- CAND-0115..0150 chain → ADR-0115..0140 (Ratified via ECOS-F Architecture Authority dispositions).
- CAND-0149 → ADR-0141; CAND-0150 → ADR-0140.
- DF-A → ADR-0142; DF-B → ADR-0143; **DF-C → ADR-0144** (Ratified 2026-11-13 — see §5).

Rationale: title and provenance match at every position; the candidates are stage artefacts of promoted records under the PWA-2 lifecycle (candidate state is frozen at promotion; candidates never become programme state).

### 2.2 P-2 — Promotion recommended (1 main)

**CAND-0146** — Operator surface consolidation into Sutarti / demonstration truthfulness (revision D1, status Candidate, origin DEMO-ALIGNMENT).

Rationale:
- Live, non-superseded draft (its draft-r1 was superseded *within* the candidate by D1; the candidate itself is active).
- Subject matter (operator HTTP surface consolidation, demonstration truthfulness) is outside the F:12 knowledge-architecture estate — F:12 neither supersedes nor consumes it. No overlap with any F:12 determination (D-3).
- It therefore retains independent promotion value, **owned by its originating concern (DEMO-ALIGNMENT / successor programme activity), not by F:12 or F:13**. Timing is not F:12-gated; the F:13 entry estate does not require it (D-1 category in :12:8-d3 terms: not blocking).

### 2.3 P-6 — Historical only (2 mains)

**CAND-0160** (Registry Architecture Implementation Assessment, IMP-01) and **CAND-0161** (Registry Conformance Pathways, CON-01).

Rationale:
- These are **not ADR drafts**. Both are REGISTRY-ARCHITECTURE realisation-phase deliverables (D-IMP-2, D-CON-1), status SUBMITTED 2026-11-26 — assessment and conformance records, not architectural decisions.
- They consume ADR-0151..0159 and the F:12 registry estate; they do not propose new architecture and have no promotion target.
- Classified P-6 as *ADR candidates* (historical working artefacts) while remaining **valid, live inputs for realisation and F:13 certification work** — P-6 here means "no ADR future", not "no value".

### 2.4 P-3 / P-4 / P-5 — nil among candidate mains

No candidate main is un-promoted-yet-superseded (P-4): everything superseded was promoted first, and supersession happened in the promoted corpus. No main requires redesign (P-5): the two defective drafts (CAND-0146-r1, CAND-0149 pre-remediation) were remediated or superseded within the candidate discipline. No merge candidate (P-3) exists at candidate level; merging applies to the *promoted* corpus via convergence ADRs (D-4).

---

## 3. Promoted-Corpus Disposition Signals (feeding D-4)

The commission's P-3/P-4 classes find their real application here:

- **Merge signals (→ convergence ADRs):** the registry core band 0001–0009 (largely *Proposed*-status legacy doctrine now redefined by REG-1..REG-18 and ADR-0151..0159), the legacy federation-readiness pair (0008/0046, with 0046 already `# Superseded ADR`), and the addressing/resolution scatter (ADR-0095..0099, ADR-0151..0153, ADR-0156) which now coexists with the AM-1..AM-8 and DM-1..DM-10 estates.
- **Supersession signals:** 0014 and 0046 are already `# Superseded ADR`; ADR-0155 carries the FED-1 supersession of federation-readiness doctrine; :12:6 FD-1..FD-4 is now the governing federation doctrine.
- **No signal:** memory (0107–0114), relationship (0116–0120, 0139), engram/understanding (0122/0123), lifecycle/tiering/preservation (0136/0137), operational governance (0138), canonical schema (0140), governance form (0141) families are untouched by F:12 and remain authoritative as-promoted.

---

## 4. Answer to Q2 (which candidates should still be promoted independently)

Exactly one: **CAND-0146**, deferred to its owning concern. Everything else is either already promoted, a non-ADR assessment record, or a stage artefact. No F:12-driven independent promotions are required — F:12's determinations enter the corpus through convergence ADRs (D-4), not through new candidate flows.

---

## 5. The DF-C / ADR-0144 Doctrine Conflict (P-class irrelevant, records-hygiene finding)

Recap from D-1 §4 (verified at source):

- ADR-0144 (Placement Policy Framework) is **Ratified** (2026-11-13) and resolved F10-OQ3 (re-evaluation deployment/placement), F10-OQ4, F10-OQ5, F10-OQ6 and F9-FC10 routing.
- The accepted **:12:8-d3** deferred-concern record instead consumed DF-C via "ADR-0142 AD-05" and candidate-grade F10-OQ standings (`distributed-fabric-model.md` L4225–4418), classifying DF-C as *UNCOMMISSIONED, pause-listed* and routing F10-OQ3..OQ6 to **D-3 (future-programme candidates)**.
- **:12:7-d6** likewise carries F10-OQ3 as Deferred/Unassigned in its deferred-concern accounting.

Assessment:

- ADR-0142 AD-05 ("DF-C as successor consumer only, neither commissioned nor implied") was a **point-in-time** statement superseded the following day by the Stage-6 commission; the F:12-A analysis estate read AD-05 as standing, and :12:7/:12:8 accepted it. Root cause: the terminal work units consumed candidate-grade/shared-understanding standings instead of re-verifying the ratified plane.
- Consequence: the closed :12:8 deferred-concern record contains a **factual error** (DF-C *was* commissioned, executed and ratified) and two D-3 classifications (F10-OQ3, and by extension OQ4–OQ6) that are already resolved at the ratified plane.
- This is **not** a reopened architectural question: ADR-0144's doctrine and the F:12 mesh/placement boundaries (MD-1..MD-5) are compatible — ADR-0144 governs placement policy *within* the fabric; F:12 determined that mesh/placement exercises no authority. The conflict is **records hygiene**, not doctrine.

Disposition route (for Authority/GOV; not executed here): a records-hygiene correction note against the :12:8 deferred-concern record (and :12:7-d6's F10-OQ3 accounting), confirming DF-C = ADR-0144 ratified, moving F10-OQ3..OQ6 from D-3 to resolved-at-ratified-plane. This does not reopen :12:8 determinations (Lattice 1.0 completeness is unaffected: ADR-0144 is *realisation-adjacent placement policy*, not an architectural determination).

---

## 6. Supporting Artefacts (non-ADR) Disposition

| Group | Count | Disposition |
|---|---|---|
| Quality reviews + readiness determinations of promoted candidates | ~74 | Historical stage evidence; retain per revision discipline; never promote |
| Remediation reports (CAND-0149, CAND-0150, DF-B) | 3 | Historical stage evidence |
| Validation check (DF-B) | 1 | Historical stage evidence |
| CAND-0151..0159 analysis + discovery packages | 18 | Pre-promotion stage artefacts of ADR-0151..0159 (P-1 estate); historical |
| CAND-0146 analysis package | 1 | Live sidecar of the P-2 candidate |
| CAND-0160/0161 artefacts | 6 | Counted with their mains (P-6); live realisation inputs |

---

## 7. Promotion Analysis Verdict

| Class | Mains |
|---|---|
| P-1 Already promoted | 37 |
| P-2 Promotion recommended | 1 (CAND-0146 — non-F:12, deferred to owning concern) |
| P-3 Merge | 0 (merge operates at promoted-corpus level via convergence ADRs) |
| P-4 Superseded | 0 |
| P-5 Redesign | 0 |
| P-6 Historical only | 2 (CAND-0160, CAND-0161 — live realisation inputs, no ADR future) |
| **Total** | **40** |

Supporting artefacts: 91 — all historical stage evidence or live sidecars; no ADR classification.

One records-hygiene finding (DF-C/ADR-0144 vs :12:8-d3) routed to Authority/GOV; no doctrine correction performed under this commission.
# ADR-CONVERGENCE-d3 — F:12 Overlap Matrix

**Deliverable:** D-3 of 6 · Analysis-only.
**Consumes:** D-1/D-2; accepted F:12 estate — :12:1 Topology (DT-1/DT-2/DT-6), :12:2 Sub-Lattice (TD-7R, AC-2 negative), :12:3 Addressing & Discovery (AM-1..AM-8, DM-1..DM-10, AKS-1..AKS-6, AA-1..AA-6), :12:4 Registry Architecture (REG-1..REG-18), :12:5 Collaboration Boundary (CB-1..CB-7, AB-1..AB-5, XE-1..XE-5), :12:6 Federation (FD-1..FD-4, FP-1..FP-5, FE-1..FE-4, FT-1..FT-4, M-1..M-4), :12:7 Mesh (MD-1..MD-5, MA-1..MA-4), :12:8 Completeness (LD-1..LD-3, CRC, D-1..D-5, F12-RFC-REG-01 closed).

## 1. Overlap Grades

| Grade | Meaning |
|---|---|
| None | No subject-matter contact with F:12 |
| Partial | Shares a plane or vocabulary with F:12 but F:12 does not determine its subject |
| Major | F:12 determines the governing doctrine of the subject; the ADR must be read through F:12 |
| Superseded | F:12 (or F:12-consumed ratified doctrine) has replaced the record's governing content |

Terminology discipline: "topology" below means the authority-boundary sense (DT-1); Addressable Knowledge Space is used per AKS except under TD-7R scoping.

---

## 2. Candidate Mains ↔ F:12 Work Units

| Candidate (promoted ADR) | :12:1 Topology | :12:2 Sub-Lattice | :12:3 Addr/Disc | :12:4 Registry | :12:5 Collab | :12:6 Fed | :12:7 Mesh | :12:8 1.0 | Grade | F:12 units responsible |
|---|---|---|---|---|---|---|---|---|---|---|
| CAND-0107..0110 → ADR-0107..0110 (memory separation/boundaries) | – | – | – | – | – | – | – | – | None | — |
| CAND-0111 → ADR-0111 (identity carriage) | Partial (identity vs L1 Identity) | – | Partial | – | – | – | – | – | Partial | :12:3 (AM-1 L1 layer only) |
| CAND-0112 → ADR-0112 (memory space topology) | Partial (word "topology"; DT-1 discipline applies to interpretation) | – | – | – | – | – | – | – | Partial | :12:1 (DT-1 vocabulary rule) |
| CAND-0113/0114 → ADR-0113/0114 (memory lifecycle/provider capability) | – | – | – | – | – | – | – | – | None | — |
| CAND-0115 → ADR-0115 (ontology stewardship) | – | – | – | Partial (meaning plane context) | – | – | – | Partial (1.0 includes knowledge system) | Partial | :12:4 (REG-14 layering), :12:8 (LD-1) |
| CAND-0116..0119 → ADR-0116..0119 (assertion/fact/relationship/vocabulary) | – | – | – | Partial | – | – | – | Partial | Partial | :12:4, :12:8 |
| CAND-0120/0121 → ADR-0120/0139 (relationship storage/aggregates) | – | – | – | – | – | – | – | – | None | — |
| CAND-0122 → ADR-0121 (perspective/lens registry model) | – | – | – | Partial (registry-plane vocabulary) | – | – | – | – | Partial | :12:4 |
| CAND-0123/0124 → ADR-0122/0123 (engram/understanding) | – | – | – | – | – | – | Partial (mesh re-evaluation consumers) | – | Partial | :12:7 (MD-1 context only) |
| CAND-0126 → ADR-0124 (governance stewardship) | Partial (authority vocabulary) | – | – | Partial | Partial (governance instruments) | – | – | Partial | Partial | :12:1, :12:4, :12:5 |
| CAND-0128 → ADR-0125 (collection model) | – | – | Partial (AKS composition inputs) | Partial (collections vs registries, CQ-4 of :12:4) | Partial | – | – | Partial | Partial | :12:3 (AKS), :12:4, :12:8 |
| CAND-0130 → ADR-0126 (discovery model) | – | – | **Major** | Partial | – | Partial | – | Partial | **Major** | :12:3 (DM-1..DM-10 governing chain) |
| CAND-0131/0132 → ADR-0127/0128 (discovery context/ranking) | – | – | **Major** | – | – | – | – | – | **Major** | :12:3 |
| CAND-0134 → ADR-0129 (distributed discovery) | – | – | **Major** | – | Partial | **Major** | – | Partial | **Major** | :12:3, :12:6 (FD/FP/FE) |
| CAND-0135 → ADR-0130 (federated discovery exchange) | Partial (XB-6 authority boundary) | – | Partial | – | **Major** (cross-boundary instruments) | **Major** | – | Partial | **Major** | :12:5 (AB/XE), :12:6 |
| CAND-0136 → ADR-0131 (discovery analytics) | – | – | Partial | – | – | – | – | – | Partial | :12:3 |
| CAND-0137 → ADR-0132 (mesh re-evaluation) | – | – | Partial | – | – | Partial (cross-mesh) | **Major** | Partial | **Major** | :12:7 (MD-1..MD-3, MA) |
| CAND-0139 → ADR-0133 (visibility model) | – | – | **Major** (visibility governs discovery) | – | Partial | – | – | Partial | **Major** | :12:3 (DM estate) |
| CAND-0140 → ADR-0134 (federation trust/governance alignment) | – | – | – | – | **Major** | **Major** | Partial | Partial | **Major** | :12:5, :12:6 (FT/M-1..M-4) |
| CAND-0141 → ADR-0135 (bridge lattice pattern) | Partial | – | – | – | **Major** (cross-estate) | **Major** | – | Partial | **Major** | :12:5 (XE-1..XE-5), :12:6 |
| CAND-0143 → ADR-0136 (lifecycle/tiering) | – | – | – | – | – | – | – | Partial | Partial | :12:8 |
| CAND-0144 → ADR-0137 (preservation) | – | – | – | – | – | – | – | – | None | — |
| CAND-0145 → ADR-0138 (operational governance) | – | – | – | – | – | – | – | Partial | Partial | :12:8 (realisation-plane) |
| CAND-0149 → ADR-0141 (governance framework form) | Partial | – | – | Partial | – | – | – | Partial | Partial | :12:1, :12:4 |
| CAND-0150 → ADR-0140 (canonical object schema) | – | – | – | Partial | – | – | – | Partial | Partial | :12:4, :12:8 |
| DF-A → ADR-0142 (distributed fabric foundations) | **Major** (fabric/node/authority vocabulary must be read through DT-1/DT-2) | **Major** (TD-7R plane discipline) | Partial | – | Partial | Partial | **Major** | Partial | **Major** | :12:1, :12:2, :12:7 |
| DF-B → ADR-0143 (node/mesh membership) | **Major** (Node = Authority Domain, DT-2) | – | – | – | Partial | **Major** (participant classes) | **Major** | Partial | **Major** | :12:1, :12:6, :12:7 |
| DF-C → ADR-0144 (placement policy) | Partial | – | – | – | – | – | **Major** (mesh-plane placement boundary; nil authority confirmed) | Partial | Major (with conflict — §4) | :12:7 |
| CAND-0146 (unpromoted) | – | – | – | – | – | – | – | – | None | — |
| CAND-0160/0161 | – | – | – | Partial (realisation inputs) | – | – | – | – | Partial | :12:4 (REG estate consumed) |

### 2.1 CAND-0151..0159 packages → promoted ADR-0151..0159

| Promoted ADR | Grade | F:12 units responsible |
|---|---|---|
| ADR-0151 Registry Identity Model | Partial | :12:3 (L1/L2 layers), :12:4 (REG-1 meaning-plane surface) |
| ADR-0152 Registry Addressability Model | **Major** | :12:3 (AM-1..AM-8 four-layer model governs scheme/authority discipline) |
| ADR-0153 Registry Resolution Model | **Major** | :12:3 (locator plane, DM chain terminus) + :12:4 |
| ADR-0154 Resolution Overlay Reconciliation | Partial | :12:3, :12:4 |
| ADR-0155 Federation Architecture Model | **Major** | :12:5 (CB/AB/XE) + :12:6 (FD-1..FD-4 is governing doctrine; FED-4 admission test) |
| ADR-0156 Registry Discovery Model | **Major** | :12:3 (DM chain) + :12:4 |
| ADR-0157 Registry Trust & Provenance Model | **Major** | :12:6 (FT-1..FT-4, M-1..M-4 trust-object mapping) |
| ADR-0158 Registry Family Governance Model | **Major** | :12:4 (REG-6/REG-7 — families own/grant/transfer nothing; REG-8 ownership model) |
| ADR-0159 Registry Family Federation Model | **Major** | :12:4 + :12:6 (structural-only participation) |

---

## 3. Legacy Corpus ↔ F:12 (condensed)

| Corpus band | Grade | Responsible units | Note |
|---|---|---|---|
| 0001–0009 registry core | **Major** (conflicting doctrine — see D-5) | :12:4 | Legacy registry doctrine largely *Proposed*-status; redefined by REG-1..REG-18 |
| 0008/0046 federation-readiness | **Superseded** | :12:6 | 0046 already `# Superseded ADR` (FED-1); 0008 same title, superseded by adopted federation doctrine and now by FD estate |
| 0047–0052 federation/scena band | Partial | :12:6 | Federation-adjacent vocabulary predating FD doctrine |
| 0095–0099 semantic-resolution foundation | **Major** | :12:3, :12:4 | Resolution/registry doctrine predating AM/DM/REG estates |
| 0105–0106 provenance-trust / chord query surfaces | Partial | :12:3, :12:6 | Trust vocabulary alignment (TR-6 → M-1..M-4) applies |

---

## 4. Special Entries

**DF-C / ADR-0144 (Major, with conflict):** Overlaps :12:7 (mesh-plane placement; placement exercises no authority — consistent with MA-1..MA-4). **Conflict:** :12:8-d3 and :12:7-d6 account F10-OQ3 (and DF-C itself) as deferred/unassigned/uncommissioned although ADR-0144 (Ratified 2026-11-13, pre-dating both reviews) resolved F10-OQ3..OQ6. Doctrinally compatible; records-hygiene conflict per D-2 §5. Cited under both :12:7 and :12:8 in the matrix above with the conflict flag.

**AKS-family constructs (collections/discovery/visibility candidates):** :12:3 determined Addressable Knowledge Space remains a composition (AKS-1..AKS-6; AD-12-5-R2). No candidate proposed elevation, so no candidate is superseded *by* the elevation rejection; the composition posture constrains interpretation of ADR-0125/0126/0133 jointly.

**Unoverlapping families:** memory (0107–0114 minus 0111/0112 partials), relationship storage (0120/0139), engram/understanding cores, preservation (0137) — Lattice 1.0 includes them as realised knowledge-system substance (LD-1) but F:12 determines nothing about them.

---

## 5. Matrix Verdict

- **Completely superseded at corpus level:** 0008/0046 federation-readiness doctrine (by FD estate / FED-1), 0014 (already retired).
- **Major overlap (must be read through F:12):** ADR-0126, 0127, 0128, 0129, 0130, 0132, 0133, 0134, 0135, 0142, 0143, 0144 (conflict-flagged), 0152, 0153, 0155, 0156, 0157, 0158, 0159 — 19 records.
- **Partial overlap:** 15 records. **No overlap:** ~18 records plus CAND-0146.
- No promoted record's *ratified content* is invalidated by F:12; the overlap is interpretive (F:12 supplies governing authority/visibility/discovery discipline), except the legacy federation-readiness pair and the legacy registry core, where doctrine conflict is real (D-5).
# ADR-CONVERGENCE-d4 — Convergence ADR Candidates

**Deliverable:** D-4 of 6 · Analysis-only. **No ADR is created, drafted or modified by this commission.** This record defines what convergence ADRs *would* be, for later authorisation.

---

## 1. Purpose of the Convergence Layer

F:12 determined architecture in governance records (work-unit deliverables + review acts) that live in the history estate, while the ADR corpus holds older, partly conflicting doctrine on the same subjects. Convergence ADRs are the promoted-plane records that make the ADR corpus state **one architectural truth** per plane, so that documentation, discovery skills, implementation and F:13 all retrieve the same doctrine.

Design rule adopted (from the F:12 estate itself): a convergence ADR **promotes and reconciles determinations; it never re-determines them**. Each convergence ADR cites the accepted review acts as its authority basis.

## 2. The Set — Six Convergence ADRs

### CONV-01 — Authority-Boundary Topology of Lattice 1.0

- **Purpose:** Make DT-1/DT-2/DT-6 the corpus-level topology doctrine: topology is authority-boundary structure; nodes are Authority Domains; sub-lattice constructs are locator/organisation/visibility-plane disciplines only (TD-7R); addressing/visibility/registry/collaboration/federation/mesh create no authority surfaces.
- **Inputs:** :12:1 and :12:2 deliverables + review acts; DT-1, DT-2, DT-6; N-1/N-2/N-5.
- **Determinations promoted:** DT-1..DT-6 estate; TD-7R plane discipline; AC-2 (negative); the corpus-wide "no new authority surface" refrain (REG-10, AD-12-4-R3, MD-2, AD-12-8-R10).
- **Superseded sources:** scattered authority statements in ADR-0092 (host/registry ownership language), ADR-0124 governance-authority vocabulary, ADR-0142 fabric-boundary phrasing ("Fabric routes. Fabric does not decide." — retained, now read through DT-1); legacy topology vocabulary in ADR-0112 ("memory space topology" — interpretation constrained, content retained).

### CONV-02 — Addressability and Discovery Architecture

- **Purpose:** Adopt the four-layer addressing model (L1 Identity, L2 Reference, L3 Locator, L4 Discovery Expression) and the fixed discovery chain (Governance → Visibility → Discovery → Addressing/Resolution) as corpus doctrine; fix the Determinism-of-Intent classification rule and the visibility-derived discovery posture.
- **Inputs:** :12:3 deliverables + AUTHORITY-ECOS-F-12-3-REVIEW-01; AM-1..AM-8; DM-1..DM-10; AKS-1..AKS-6; AA-1..AA-6.
- **Determinations promoted:** AM estate (address = L3 locator construct, no authority standing; designation references never grants); DM estate (discovery derives from visibility-governed scope; locators constructed at resolution; discovery requires visibility, not conversely); AKS composition posture.
- **Superseded sources:** ADR-0126/0127/0128/0129 discovery-doctrine passages that imply discovery-first or address-derived discovery; ADR-0152/0153 addressability/resolution passages read against AM estate; ADR-0095–0099 semantic-resolution vocabulary (mapped, not rewritten); the superseded "discovery derives from addressing" assumption recorded in AD-12-3-R1.

### CONV-03 — Registry Architecture and Canonical Meaning

- **Purpose:** Adopt REG-1..REG-18 as corpus doctrine: Registry = the governed meaning-plane surface of an Authority Domain; registry authority = Exercise Point, not Authority Source; Registry Families own/grant/transfer nothing; meaning becomes canonical through governed admission; ontology ⊃ taxonomy ⊃ meaning ⊃ registry holdings layering; registry architecture complete without federation.
- **Inputs:** :12:4 deliverables + AUTHORITY-ECOS-F-12-4-REVIEW-01; REG-1..REG-18; F12-RFC-REG-01 closure act.
- **Determinations promoted:** REG estate; AD-12-4-R1..R12; F12-RFC-REG-01 CLOSED (architecturally fully determined).
- **Superseded sources:** legacy registry core 0001–0009 (largely Proposed; doctrine conflicts with REG-1 — see D-5 §4); 0014 (already superseded); ADR-0093 amendment's "Registry = Host-owned authority" framing (reconciled: host ownership is domain ownership; the registry exercises, never sources); ADR-0097 RegistryHub role (architectural role restated under REG estate); ADR-0121 perspective/lens registry vocabulary; ADR-0151–0159 passages re-read under REG-1..REG-18 (content largely consistent — convergence records the reconciliation).

### CONV-04 — Collaboration and Federation Across Authority Boundaries

- **Purpose:** Adopt the collaboration model (governed crossing between independently governed Authority Domains via recorded instruments I-1..I-8; collaboration ≠ federation) and the federation model (cross-boundary governed interaction; FED-4 admission test; only Authority Domains participate; fail-closed; exchange = mechanism-class family; registry federation = composed behaviour; trust-object mapping M-1..M-4) as corpus doctrine.
- **Inputs:** :12:5 and :12:6 deliverables + review acts; CB-1..CB-7; AB-1..AB-5 (L-1..L-7, R-1..R-7, N-1..N-7); XE-1..XE-5; FD-1..FD-4; FP-1..FP-5; FE-1..FE-4; FT-1..FT-4.
- **Determinations promoted:** the instrument-attribution doctrine (unattributed instrument void — AD-12-5-R1); never-transfer set; Lattice↔Chorais = Authority Boundary (XE-1); ownership never crosses (XE-2/XE-3); C-4, C-5, C-9, C-10 closures.
- **Superseded sources:** 0008/0046 federation-readiness contract (already superseded — convergence records the final resting place); ADR-0130 XB-1..XB-6 (retained as mechanism doctrine, now nested under FD/FP); ADR-0134/0135 trust and bridge-lattice doctrine (reconciled with FT/M-1..M-4); ADR-0155 federation model (read under FD estate).

### CONV-05 — Mesh Architecture and the Federation Seam

- **Purpose:** Adopt MD-1..MD-5 and MA-1..MA-4 as corpus doctrine: mesh = operational coordination context of a single logical fabric instance, below authority and trust boundaries, exercising no authority; the seam rule (no boundary crossed → mesh; boundary crossed → federation); mesh not elevated to first-class construct; TR-1 resolved-negative, TR-2 resolved.
- **Inputs:** :12:7 deliverables + AUTHORITY-ECOS-F-12-7-REVIEW-01; MD-1..MD-5; MA-1..MA-4.
- **Determinations promoted:** the mesh/federation seam; plane separation (State/Responsibility/Authority — C-3 resolution); the completed authority-axis inventory.
- **Superseded sources:** ADR-0132 mesh re-evaluation passages that read "mesh" as a distributed scope (re-scoped to MD-1); ADR-0143 node/mesh membership (membership doctrine retained, mesh scope restated); ADR-0142 distributed-fabric vocabulary. **Includes the F10-OQ3/ADR-0144 reconciliation note** (D-2 §5): placement policy is realisation-plane policy under ADR-0144; it exercises no authority and does not alter the seam.

### CONV-06 — Lattice 1.0 Definition (Terminal/Umbrella)

- **Purpose:** Adopt LD-1..LD-3 as the corpus-level definition of Lattice 1.0: a single-estate, single-node, authority-bounded knowledge system whose architecture is fully determined by the accepted F:12 estate; the exclusions (not distributed execution, not multi-estate, not realised federation, not delegation, not agent coordination, not workflow orchestration); architectural completeness stated (CRC-12 YES).
- **Inputs:** :12:8 deliverables + AUTHORITY-ECOS-F-12-8-REVIEW-01 + CLOSURE-REVIEW-01; LD-1..LD-3; CA-1..CA-3; D-1..D-5 deferred-concern mapping; F12-RFC-REG-01 closure.
- **Determinations promoted:** the terminal estate; F:13 entry condition satisfied; TR-10 architectural component fully discharged (residual → GOV).
- **Superseded sources:** any corpus implication that Lattice is already distributed/federated in the realised sense; "Superseded ADR" band inheritance for 0008/0046/0014 referenced as history, not doctrine.

---

## 3. Question Set Answers

**Q1 — Which candidates are already obsolete because F:12 determined the subject explicitly?**
None at candidate level (all relevant candidates were promoted before F:12). At corpus level: the federation-readiness pair (0008/0046) and the legacy registry core (0001–0009, 0014) are doctrinally obsolete on subjects F:12 determined explicitly.

**Q2 — Which candidates should still be promoted independently?**
One: CAND-0146 (non-F:12 scope; deferred to its owning concern — D-2 §2.2).

**Q3 — Which candidates should be merged into convergence ADRs?**
No *candidate* merges; the convergence ADRs absorb and reconcile *promoted* doctrine as listed in each "Superseded sources" block above. Candidates CAND-0151..0159 packages are already absorbed via their promoted ADRs.

**Q4 — How many convergence ADRs are actually required?**
Six (CONV-01..CONV-06). Fewer would lose plane separation (the authority-axis discipline requires per-plane records); more would fragment — e.g. splitting collaboration from federation would contradict CB-3/FD-2's adjacency doctrine and re-invite the C-5/C-10 vocabulary failure mode.

**Q5 — Can the ADR estate be simplified without information loss?**
Yes — materially. Six convergence ADRs let the estate (a) mark the legacy registry core and federation-readiness pair as superseded-with-pointer rather than rewritten, (b) stop duplicating authority-boundary caveats in ~19 records (each keeps its mechanism content and defers authority doctrine to CONV-01/04), and (c) give F:13 a single entry citation per plane. No determination content is lost: every superseded passage remains in its source record; convergence adds pointers, not rewrites.

**Q6 — What ADR structure best supports documentation, discovery skills, implementation and F:13?**
- Keep the existing numbered corpus (`ADR-NNNN`) — numbering continuity is a discovery asset.
- Convergence ADRs take the next free band (0160+ is untidy in the candidates space; recommend the 0145–0150 gap or the 0160+ continuation, decided by the Authority — recommendation: **0145–0150 band is reserved-feeling; use ADR-0160+** to avoid re-igniting the numbering anomalies of D-1 §2.3).
- Structure: Status (Accepted — convergence; authority basis = cited review acts) · Purpose · Governing Determinations (verbatim determination IDs with citations into the Tranche-12 history estate) · Reconciled Sources (per-ADR pointer table) · Authority Axis (the four mandatory questions per the F:12 discipline) · Non-Responsibilities · Successor Direction.
- Each convergence ADR consumes prior convergence ADRs by reference; CONV-06 consumes all.

---

## 4. Convergence ADR Specification Table (summary)

| ID | Title | Promotes | Primary superseded sources | Depends on |
|---|---|---|---|---|
| CONV-01 | Authority-Boundary Topology of Lattice 1.0 | DT-1/2/6, TD-7R | 0092, 0112, 0124, 0142 (interpretive) | — |
| CONV-02 | Addressability and Discovery Architecture | AM-1..8, DM-1..10, AKS, AA | 0095–0099, 0126–0129, 0131, 0133, 0152, 0153 | CONV-01 |
| CONV-03 | Registry Architecture and Canonical Meaning | REG-1..18, F12-RFC-REG-01 closure | 0001–0009, 0014, 0093-amendment framing, 0097, 0121, 0151–0154, 0158, 0159 | CONV-01, CONV-02 |
| CONV-04 | Collaboration and Federation Across Authority Boundaries | CB, AB, XE, FD, FP, FE, FT, M-1..4 | 0008, 0046, 0047–0052, 0130, 0134, 0135, 0155, 0157 | CONV-01, CONV-03 |
| CONV-05 | Mesh Architecture and the Federation Seam | MD-1..5, MA-1..4 (+ ADR-0144 reconciliation note) | 0132, 0142, 0143 (interpretive) | CONV-01, CONV-04 |
| CONV-06 | Lattice 1.0 Definition | LD-1..3, CA, terminal estate | umbrella references | CONV-01..05 |
# ADR-CONVERGENCE-d5 — Discovery & Documentation Impact

**Deliverable:** D-5 of 6 · Analysis-only.
**Question answered:** would the current documentation–discovery estate retrieve Current Doctrine, Superseded Doctrine, Conflicting Doctrine, or Mixed Doctrine for each F:12-determined plane?

---

## 1. Retrieval Model Assessed

Discovery surfaces that read `docs/adr/` (docs site, agent context bundles per ADR-0066/0072, discovery skills over the corpus) plus the `.fugue/` governance estate and shared-understanding records. A query for any F:12 plane subject (e.g. "what is a registry", "how does discovery work", "what is mesh") currently traverses:

1. Legacy ADR bands (0001–0099) — oldest doctrine, highest rank for exact-title matches.
2. The ratified knowledge-fabric chain (0115–0144).
3. The registry model corpus (0151–0159).
4. Governance history records (Tranche-12 estate) — outside `docs/adr/`, weaker retrieval presence.
5. Candidate-grade shared-understanding records (`distributed-fabric-model.md` etc.).

## 2. Per-Plane Retrieval Assessment

| Plane (query subject) | Would retrieve | Doctrine class | Risk |
|---|---|---|---|
| Registry — "what is a registry" | 0001–0009 (Proposed, legacy), ADR-0093 (host-owned framing), ADR-0097 (RegistryHub), ADR-0121, ADR-0151–0159 | **Mixed** | Two registry doctrines surface: legacy Proposed core vs REG-1 meaning-plane definition. Legacy rank advantage makes superseded framing likely to outrank current. |
| Addressing/discovery | ADR-0095–0099, 0126–0129, 0131, 0152/0153/0156 | **Mixed** | DM chain and AM four-layer model exist only in the history estate; no promoted record states them. Discovery-first phrasings in 0126/0129 predate AD-12-3-R1. |
| Federation | 0008, 0046 (Superseded ADR), 0047–0052, 0130, 0134, 0135, 0155 | **Conflicting/Mixed** | 0008 (not marked superseded) and 0046 (marked) both surface for title-matched queries; 0046 header says superseded but body remains retrievable. |
| Collaboration | ADR-0130, 0134, 0135; XE estate only in history | **Current-adjacent** | Collaboration model (CB-1..7, instruments I-1..I-8) not present in corpus at all — retrieval yields exchange/federation mechanisms only; collaboration-as-distinct-doctrine invisible. |
| Mesh | ADR-0132, 0142, 0143, 0144 | **Mixed** | "Mesh" used in three senses across the corpus (re-evaluation scope, fabric instance, membership). MD-1's binding definition is history-only. MD-2.11-era F10-OQ3 standings conflict with ADR-0144 (see §3). |
| Topology / authority | ADR-0092, 0112, 0124, 0142 | **Mixed** | Authority vocabulary scattered and pre-DT-1; no corpus record states "topology = authority-boundary structure". |
| Lattice 1.0 | Nothing in corpus | **Current-absent** | The definition of the system itself exists nowhere in the promoted plane. |

## 3. Conflicting-Doctrine Findings (priority-ordered)

**CF-1 — DF-C/F10-OQ3/ADR-0144 vs :12:7/:12:8 records.** ADR-0144 (Ratified 2026-11-13) resolves F10-OQ3..OQ6; the accepted :12:8-d3 record classifies DF-C as uncommissioned/pause-listed and routes OQ3..OQ6 to future-programme, consuming candidate-grade standings (`distributed-fabric-model.md` L4225–4418) instead of the ratified plane; :12:7-d6 carries the same accounting. Retrieval by "F10-OQ3" or "re-evaluation deployment" yields **two authoritative-looking answers**. Doctrinally compatible (placement exercises no authority either way); records-hygiene conflict. → Correction note routed to Authority/GOV (D-2 §5); CONV-05 carries the reconciliation pointer.

**CF-2 — Legacy registry core vs REG estate.** 0001–0009 (mostly *Proposed*) define registry/visibility/versioning on a pre-REG-1 basis; ADR-0151–0159 + REG-1..REG-18 are current. A "registry" query returns both with legacy records ranking high on title match.

**CF-3 — Federation-readiness pair.** 0008 and 0046 are the same title under two numbers; 0046 is header-marked superseded, 0008 is not. Both predate FED-1/FD-1..FD-4.

**CF-4 — Duplicate numbers/titles degrade skill grounding.** 0064×2, 0093×3, 0006/0014, 0008/0046 — discovery skills citing "ADR-0064" or "ADR-0093" are ambiguous without filename completion.

**CF-5 — Candidate-grade shared-understanding standings treated as current.** `distributed-fabric-model.md` still shows F10-OQ3 Deferred/Unassigned despite ADR-0144 (same root as CF-1); other shared-understanding records may carry similar stale standings consumed by :12:8. General rule surfaced: **history and analysis estates must not be treated as doctrine retrieval surfaces without ratified-plane verification** — this is the root cause of CF-1.

## 4. Where Convergence ADRs Are Necessary

Without CONV-01..CONV-06, every plane row in §2 stays Mixed or Conflicting indefinitely, and F:13's certification work (per FE-1..FE-4) would inherit the same retrieval ambiguity the F:12 estate was built to eliminate. With them:

- CONV-01 resolves the topology/authority mixed-doctrine row.
- CONV-02 makes the AM/DM estates corpus-retrievable and re-anchors 0095–0099/0126–0129.
- CONV-03 is the single highest-value record: it retires legacy registry doctrine by pointer and unifies 0151–0159 under REG-1..REG-18.
- CONV-04 retires the federation-readiness pair cleanly and gives collaboration a corpus home.
- CONV-05 binds "mesh" to one definition and carries the CF-1 reconciliation.
- CONV-06 gives "Lattice 1.0" a retrieval target and serves as the F:13 entry citation.

## 5. Documentation Estate Impact

- `docs/adr/README.md` navigation list should (post-authorisation) add a "Governing Doctrine (Convergence)" section pointing at CONV-01..06 — the single highest-leverage documentation change; until then the README's flat list surfaces legacy and current doctrine with equal weight.
- Supersession markers: 0008 needs the same `# Superseded ADR` header treatment 0046 already has (pointer to CONV-04); 0014 already marked. Legacy registry core records need convergence pointers rather than rewrites (information-preservation rule from D-4 Q5).
- The ten status-placement anomalies (D-1 §2.4) are a minor retrieval drag; not blocking.
- History-estate linkage: each convergence ADR should cite its Tranche-12 review act by path so discovery skills can traverse ADR → authority act without leaving the corpus.

## 6. Verdict

Current state: **Mixed/Conflicting retrieval on four of six planes; two planes (collaboration, Lattice 1.0 definition) absent from the promoted corpus entirely.** The convergence set fixes all six rows with six records and three hygiene acts (0008 marker, legacy-core pointers, CF-1 correction note). No content rewrite required anywhere — all fixes are additive pointers or authority-recorded corrections.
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
- **H-5** — Numbering decision: assign convergence ADRs from the 0160+ continuation band (avoids re-opening the 0064/0093 duplicate-class anomalies; keeps 0145–0150 as a deliberate gap or reserve).
- **H-6** — Candidate-estate hygiene: mark CAND-0160/0161 as realisation-phase artefacts (non-ADR) in the candidates README; retain CAND-0146 as live under its owning concern.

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
