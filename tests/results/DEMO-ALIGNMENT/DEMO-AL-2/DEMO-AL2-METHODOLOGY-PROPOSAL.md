# DEMO-AL2 Narrative Classification Methodology Proposal

**Work Item:** E-1 (Beat Inventory & Narrative Methodology)
**Tranche:** DEMO-AL:2 Narrative Alignment
**Programme:** DEMO-ALIGNMENT
**Authority Basis:** DEMO-AL:2-E1; AD-DEMO-AL1-CLOSURE-01 §7
**Status:** PROPOSAL — ratification sought at AD-DEMO-AL2-METHOD-01 (Q1)
**Date:** 2026-11-24

---

## 1. Purpose

Propose the classification model by which every inventoried demonstration beat
receives exactly one primary disposition under the DEMO-AL:2 mandate
(prove · show · explain · defer · remove).

**DA-P1 is controlling.** No classification may improve narrative quality at
the expense of truthfulness.

## 2. The Five Classes — Definitions

Definitions are explicit and mutually exclusive. A beat receives **exactly one
primary class**, determined by first-failure precedence in the decision tree
(§4). Secondary annotations (e.g. pending authority questions, risk flags) are
permitted and do not alter the primary class.

### PROVE

The claimed capability **exists, operates on the governed pathway, and is
faithfully presented**. The beat's narrative objective is true as stated.
PROVE beats are confirmatory: demonstrate them live or cite recorded evidence.

**Evidence requirement:** live runtime demonstration, or a citation to
recorded evidence (burn-in record, test output, authority determination).

**Exclusivity:** no PROVE beat may be unfaithfully presented (that is SHOW),
narratively divergent (that is EXPLAIN), or non-existent (that is DEFER/REMOVE).

### SHOW

The claimed capability **exists on the governed pathway, but its presentation
does not faithfully display real runtime or governance state**. The gap is in
the display, labelling, or framing — not in the underlying capability.

**Evidence requirement:** side-by-side of what is displayed vs what the
runtime/records actually state, with citations to both.

**Exclusivity:** if the capability itself were absent, the class would be
DEFER or REMOVE, not SHOW. If only the narrative wording diverged while the
display was faithful, the class would be EXPLAIN.

### EXPLAIN

The capability and surface are **faithful to recorded behaviour, but the
narrative wording or surrounding context diverges from, or fails to disclose,
recorded behaviour**. Corrective activity is explanatory: relabel, disclose,
document, re-word. Nothing functional changes.

**Evidence requirement:** the narrative text (quoted) plus the recorded
behaviour it diverges from (cited).

**Exclusivity:** EXPLAIN never authorises functional change. If display
fidelity itself is broken, the class is SHOW. If capability is absent, it is
DEFER or REMOVE.

### DEFER

The claimed capability **cannot be truthfully demonstrated now**. The beat is
retained as a recorded deferral with: destination (work stream/work package),
binding preconditions, and the authority route that governs any future
activation. No removal, no fabrication, no interim façade.

**Evidence requirement:** destination + preconditions + authority reference
(e.g. DEMO-AL:4 intake rulings, DPI-WP-1 commission).

**Exclusivity:** DEFER preserves the beat in a dormant, truthfully-marked
state. If there is no defensible future destination, the class is REMOVE.

### REMOVE

The beat/surface/claim is **retired**. Under R-6 (preserve-on-remove), removal
prefers recorded archival over deletion wherever development context would be
lost: aligning the demo must not make the system appear cleaner but
functionally weaker.

**Evidence requirement:** archival record + provenance trail (what was
removed, where archived, under which authority act).

**Exclusivity:** REMOVE is terminal for the beat. DEFER requires a recorded
destination; REMOVE requires a recorded provenance trail.

## 3. Mutuality Matrix

| | Capability absent | Capability present, display unfaithful | Capability + display faithful, wording divergent | Capability + display + wording faithful |
|---|---|---|---|---|
| **Primary class** | DEFER (destination exists) / REMOVE (no destination) | SHOW | EXPLAIN | PROVE |

No cell overlaps; the matrix is total over the observed states.

## 4. Decision Tree (first-failure precedence)

```text
1. Does the claimed capability exist and operate on the governed pathway?
     NO  → does it have a recorded defensible destination?
             YES → DEFER
             NO  → REMOVE
     YES → continue

2. Does the presentation faithfully display real runtime/governance state?
     NO  → SHOW
     YES → continue

3. Does the narrative wording faithfully reflect recorded behaviour,
   including required disclosures?
     NO  → EXPLAIN
     YES → PROVE
```

Step 1 failure dominates: a beat that cannot run truthfully is never SHOW or
EXPLAIN, regardless of wording quality.

## 5. Class Authority Boundary

| Class | Authority requirement |
|---|---|
| PROVE, SHOW, EXPLAIN | Corrective/confirmatory; executable in-tranche under the ratified methodology, with evidence recorded |
| DEFER | Requires recorded destination + preconditions; destination governed by existing authority rulings (e.g. DEMO-AL:4 intake, DPI-WP-1) |
| REMOVE | Requires explicit authority act; R-6 archival preference applies |

No DEFER or REMOVE is executed under E-1 or E-2 until AD-DEMO-AL2-METHOD-01
ratifies this model and any item-specific authority acts exist.

## 6. Classification Constraints Inherited from Prior Authority

1. **A2-lineage debt** (debt register §A1; disposition rule R-3): any beat
   touching A2-lineage canned responses is an explicit recorded re-route —
   flagged, not actioned (OP-16, OP-17).
2. **D-A ruling** (AD-P7-REVIEW-01): OAuth retired from front-end surface
   only; backend retained. Dormant front-end clients are flagged for Q5.
3. **C9**: resurrection-path retirement destination proposed for DEMO-AL:4
   intake review; expanded scope flagged for Q3/Q6.
4. **D-1/D-4 (P6)**: truthful Unknown rendering for background jobs and
   DEMO-AL:4 surfaces is approved design — those beats classify EXPLAIN at
   most, never REMOVE.
5. **Simulator-fed evidence prohibition (E-1 constraints):** beats relying on
   simulated evidence are flagged for authority, not self-classified as
   compliant (GV-04).

## 7. Alignment with Existing Governance

- **DA-P1** (demonstrations must be true) — controlling throughout.
- **DA-R2** (no porting the unneeded) — REMOVE requires justification when
  the beat would be intentionally rebuilt (P7-WP-7 question inherited).
- **AD-DA-02** — Truthfulness Corrections via the six admission categories;
  truth-correcting fabricated stubs (OP-16/17) follows this route if
  authority selects it (Q4).
- **R-6 / §38–§39 closure direction** — REMOVE prefers archival.
- **Truthful 404 principle (P6)** — 404/Unknown is a truthful state; its
  presence never triggers implementation, only EXPLAIN.

## 8. Ratification Sought (Q1)

Authority is asked to ratify:

1. The five definitions (§2) and mutuality matrix (§3).
2. First-failure precedence (§4).
3. The class authority boundary (§5), including that PROVE/SHOW/EXPLAIN are
   in-tranche correctives and DEFER/REMOVE remain authority-gated.
4. The inherited constraints (§6).

**Recommendation:** ratify as proposed, with any authority amendments
recorded verbatim in the session log before E-2 begins.
