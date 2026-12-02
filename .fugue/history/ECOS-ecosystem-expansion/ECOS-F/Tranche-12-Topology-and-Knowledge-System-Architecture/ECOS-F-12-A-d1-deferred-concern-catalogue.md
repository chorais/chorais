# ECOS-F:12:A — D-1: Deferred Concern Catalogue

**Tranche:** ECOS-F:12 — Topology and Knowledge-System Architecture
**Work unit:** ECOS-F:12:A — Deferred Concern and Future-Scope Analysis
**Commissioned by:** AUTHORITY-ECOS-F-12-ANALYSIS-COMMISSION-01 (AD-12-A-1)
**Deliverable:** D-1 of D-1..D-6 (commission §4)
**Date:** 2026-12-01
**Classification:** Recommendation-grade discovery artefact — NOT doctrine, NOT architecture approval, NOT a tranche charter (commission §7 restrictions observed)

---

## 0. Purpose and Method

This catalogue identifies and records every **deferred** concern relevant to
Lattice 1.0 completeness, per commission §3.A, including successors,
descendants and related concerns. Each entry records: origin, substance,
current recorded status, recorded routing, and a recommended disposition for
Authority review (SD-12-A-1). Dispositions in this document are
**recommendations only**; recorded routings are quoted from the records of
record and are not altered here.

Sources verified against programme records 2026-12-01. Lattice untouched at
`56e0536`; Register Revision 14; thirteen standing pauses UNLIFTED.

---

## 1. Primary deferred concerns

### DC-1 — F12-RFC-REG-01: Federated Registry Architecture

| Field | Record |
|---|---|
| Record of record | `ECOS-F/F12-RFC-REG-01-deferred-concern-federated-registry-architecture.md` (ECOS-F programme-record root, beside AUTHORITY-ECOS-F-12-MANDATE-REVISION-01) |
| Origin | F:11 realisation estate (SIF-6 review observation), filed as a standing deferred-concern record |
| Status | **IDENTIFIED · DEFERRED · NON-BLOCKING** (unchanged through validation and closure) |

**Substance.** The F:11 Registry Mode estate implements Registry
Conformance, Revision Awareness, Class Awareness and Registry-Gated
Admission against the existing Canonical Contract Register. It does **not**
provide: Registry Federation, Registry Families, Taxonomy Architecture,
Cross-Registry Discovery, Cross-Estate Registry Relationships, Registry
Authority Delegation, or Lattice ↔ Chorais Registry Interoperability.

**Recorded routing history (verbatim lineage):**

- AUTHORITY-ECOS-F-11-3-REVIEW-01 SIF-6 / **AD-11-3-R7**: "Registry Mode ≠ Federated Registry Architecture. The concern remains IDENTIFIED, DEFERRED, NON-BLOCKING. The Authority confirms routing to the F:12 review domain."
- AUTHORITY-ECOS-F-11-M11-REVIEW-01 RF-M11-7 / **AD-M11-7**: reaffirmed unchanged.
- AUTHORITY-ECOS-F-11-CLOSURE-REVIEW-01 RF-CLOSE-5 / **AD-CLOSE-1**: reaffirmed; RF-CLOSE-6 additionally finds the standing DP-1/DP-V-4 dispositions remain valid; **SD-CLOSE-2**: "F12-RFC-REG-01 remains under the future F:12 review domain."

**D-1 recommended disposition (recommendation-grade).** Treat F12-RFC-REG-01
as the anchor deferred concern of the F:12 review domain. Its seven missing
capability areas should be carried individually into the D-3 future
capability map and the D-6 chartering recommendation, so that the Authority
reviews each on its own merits rather than as an undifferentiated
"federation" bundle. No pause is lifted and no F:12 authority beyond the
opened review domain is exercised by carrying it forward.

### DC-2 — DP-1 / DP-V-4: `ecos/platform` class registration

| Field | Record |
|---|---|
| Origin | F:10 :10:5 limitation **FL-5** ("`ecos/platform` class registration not yet performed") forwarded as decision point **DP-1** to the :10:5 review (`ECOS-F-10-5-d5-findings-and-limitations-register.md` §2) |
| Chain | :10:5 **RF-16** (defer until after successful independent validation) → :10:V-01 disposition **DP-V-4** → ISR RF-ISR-3 (standing position) → F:11 closure **RF-CLOSE-6** (recorded dispositions remain valid) |
| Status | **Deferred programme decision — recorded, non-blocking** |

**Substance.** The realised platform estate satisfies the
registration-doctrine posture, but the `ecos/platform` namespace/class
registration is an Authority-ratified Register mutation that was never
commissioned. Certification attaches to surfaces and evidence, not to a
class registration, so the deferral does not impair the certified estate.

**D-1 recommended disposition (recommendation-grade).** Carry DP-1/DP-V-4
into the F:12 charter review as a candidate Register-governance decision
item. It is a Register mutation question, not a topology question; the D-6
recommendation should present it as separable from the federated-registry
architecture concern (DC-1) so that a routine Register decision is not
bundled into an architectural review. The executor records no Register
mutation here (commission §7).

### DC-3 — FL-C-1: Digest-depth assurance limitation

| Field | Record |
|---|---|
| Origin | FCQR-9-01 / FCQR-8-02 lineage (F:9 validation O-1 → VL-10); carried through F:10 (FL-1) and F:11 (FL-C-1) |
| Status | **Recorded, carried, non-blocking** — future assurance scope under POST-1.0 routing (F:9 closure §4) |

**Substance.** Digest presence and recomputation match are demonstrated
throughout the evidence corpora; deep digest verification is not performed.
Claims are bounded to the demonstrated digest posture.

**D-1 recommended disposition (recommendation-grade).** Remain carried.
Relevant to F:12 only insofar as any future topology/estate-scoped
addressing scheme (D-4 gap GA-6) would inherit the same digest-depth
boundary; the D-6 recommendation should require any addressing proposal to
state its digest-verification depth explicitly.

### DC-4 — FL-11-1: Structural-absence non-assessment posture

| Field | Record |
|---|---|
| Origin | F:11 verification review **VF-V-1 / AD-11-4-R4** (VT-11-8 / VO-11-9 verified through structural absence rather than a populated observability surface) |
| Status | **Recorded, non-blocking**; carries a standing obligation |

**Substance.** The current repository estate emits no operational records;
the non-assessment requirement (SP-4 pattern) is presently satisfied through
structural absence. AD-11-4-R4 determines that **any future observability or
operational-record capability must adopt the SP-4 non-assessment pattern and
remain subject to separate review.**

**D-1 recommended disposition (recommendation-grade).** Treat FL-11-1 as a
**successor concern of the deferred family** with a binding design
obligation: it is the first F:12-relevant item that is not merely "missing
capability" but "capability whose future shape is already constrained." The
D-6 recommendation should surface it whenever F:12 work touches any surface
that might emit records.

### DC-5 — FL-11-2 and FL-11-3: Restart-discharge and informational posture

| Field | Record |
|---|---|
| Origin | F:11 certification and validation reviews (FL-11-2: restart discharge by recorded reference; FL-11-3: informational observation set) |
| Status | **Recorded, non-blocking, programme history** (AD-M11-6: none alter milestone status) |

**D-1 recommended disposition (recommendation-grade).** Carry as context
only. FL-11-2 matters to F:12 because RC-11-1..RC-11-3 (restart-chain
re-execution on every Store-semantics change, M11-11 binding) remains in
force for any future tranche that touches Store semantics — including any
F:12 realisation the Authority may later authorise.

---

## 2. Successors, descendants and related concerns

| ID | Concern | Origin | Status | F:12 relevance |
|---|---|---|---|---|
| DC-6 | **RC-11-1..RC-11-3 restart obligation** | F:11 M11 review (AD-11-3-R1 discharge; M11-11) — binding on every future Store-semantics change | In force; inherited by F:12 DECOR | Any topology/sub-lattice work touching the Store seam triggers the restart chain — a standing cost input to D-6 sequencing |
| DC-7 | **F11-R-1..R-8 risk register** | F:11 definition estate (AD-11-1) | Accepted with explicit specification dispositions (AD-11-2-R1) | Dispositions are settled; no re-opening recommended; recorded as lineage |
| DC-8 | **SIF-1 tombstone-carrier convention** | F:11:3 review AD-11-3-R2 | ACCEPTED WITH CLARIFICATION | Future schema-level retirement-marker standardisation requires **CR-8 governance** — a routing obligation, not an open defect |
| DC-9 | **SIF-5 O(n) graph-scan posture** | F:11:3 review AD-11-3-R6 | ACCEPTED; no optimisation requirement | Future optimisation permitted via separately authorised derived-artefact work — a possible F:12/F:13 adjacent item, not a deferral |
| DC-10 | **AD-11-3-R3 pagination posture (PAG-6 posture (a))** | F:11:3 review | ACCEPTED; cursor durability across changing populations not guaranteed | Relevant if F:12 sub-lattice addressing changes population semantics; recorded as an interaction caution |
| DC-11 | **DP-7** (standing programme decision, POST-7-RESTART era) | POST-7-RESTART closure record | Recorded | Historical lineage only; no F:12 action identified |
| DC-12 | **FCQR forwarding posture** | Programme governance estate | Standing | No FCQR forwarding is required by the opening or analysis commissions; none performed |

---

## 3. Deferred concerns explicitly NOT re-opened

The following were reviewed and are recorded as **settled** — the analysis
recommends no re-opening:

- F:11 exclusion boundaries: OP-6, OP-12 (deferred repository candidates);
  OP-13, OP-14 (record-envelope coupled); OP-15, OP-16 (future capability
  candidates) — preserved through AD-11-2-RF estate and closure (RF-11-2-3).
- OP-7..OP-11 (F:12-routed review concerns) — these are **routed**, not
  deferred; catalogued in D-2 §2.2.
- Thirteen standing pauses — UNLIFTED; none names F:12 (routing ≠ lift);
  catalogued in D-2 §2.4.
- M-11 achievement chain — complete; no open assurance activity
  (SD-M11-3).

---

## 4. Catalogue completeness statement

Catalogue scope per commission §3.A: F12-RFC-REG-01, DP-1, DP-V-4 "and any
successors, descendants or related concerns." Coverage: DC-1..DC-12 above,
assembled from F:9 (FCQR lineage), F:10 (:10:0..:10:5, :10:V-01, ISR-01),
F:11 (definition, specification, realisation, verification, certification,
validation, milestone, closure estates) and the programme-record root.
No additional deferred concern was identified in the reviewed estate.

*End of ECOS-F-12-A-d1-deferred-concern-catalogue.md — recommendation-grade; awaiting Authority review per SD-12-A-1.*
