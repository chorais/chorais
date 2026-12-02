# ECOS-F-12-1-d5 — Hypothesis Assessment (AD-12-OPEN-3)
## Topology Determination Work Unit · ECOS-F:12:1

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-5 of 7

Record class: **Work-unit determination record — review-ready.** Answers TQ-7: does the AD-12-OPEN-3 hypothesis survive challenge? The hypothesis was recorded by the Authority as a **working architectural hypothesis only — not adopted doctrine** (AD-12-OPEN-3). This unit challenges it; any adoption remains an Authority act (OQ-7).

---

## 1. The Hypothesis Under Test

```text
H (AD-12-OPEN-3):
  "Mesh semantics should first be explainable within a single Lattice
   before they are projected across a mesh."
```

Charter OQ-7 assigns :12:1 the hypothesis as its first review question, with :12:6/:12:7 downstream consumers (under the ratified A-3 split, :12:6 Federation and :12:7 Mesh). The expected determination type is Architecture.

---

## 2. Challenge Method

The hypothesis is challenged against four evidence classes rather than accepted on its face:

1. **The topology census (TM-1..TM-9)** — does any estate model *require* mesh semantics to be defined multi-lattice-first?
2. **The ratified reduction lineage** — do the ratified distributed records actually reduce to single-lattice forms?
3. **The contradiction and tension estate** — does accepting H prejudice C-3, TR-1 or TR-2?
4. **The negative authority doctrine** — is H consistent with the apophatic chain and AD-12-C-4?

---

## 3. Challenge 1 — The Census

No census model asserts or requires multi-lattice-first semantics:

- TM-1 (ADR-0142) builds the fabric plane from identity and advertisement constructs that exist identically in the single-node case; meshes are "operational coordination contexts" (D-4) whose semantics are never defined cross-fabric.
- TM-3 (ADR-0129) ratifies distributed discovery *within one logical fabric*, explicitly preserving the single-logical-fabric doctrine and deferring all cross-fabric semantics (F9-FC3 → CAND-0135).
- TM-4 (ADR-0143) authors membership "assuming the single-mesh operational posture the corpus carries (F10-FC1 cross-mesh federation deferred, unchanged)" — the record *states* the intra-lattice-first posture.
- TM-2 (ADR-0155) defines authority topology over domains, which is well-formed for a single domain (the degenerate case).
- TM-8 (IA-09) is the only record whose authority claims are inherently multi-node — and it is the estate's contradiction (C-3), not its precedent.

**Result:** the census is *structurally aligned* with H — the estate already behaves as if H were true — but no record ratifies H as a principle.

---

## 4. Challenge 2 — The Reduction Lineage

The strongest evidence for H is that the estate's distributed records demonstrably reduce:

- **ADR-0126** was ratified under an explicit single-logical-Lattice assumption.
- **ADR-0129 D-2** ratifies the degenerate anchor: the distributed model "must reduce to, never deviate from, the ratified single-fabric semantics"; the single-node case "is exactly the ADR-0126 model".
- **ADR-0143** precludes nothing in the single-node case; membership standing and participation are defined so that a one-node fabric is simply the degenerate membership posture.
- **ADR-0134**'s no-record = None fail-closed posture makes cross-fabric trust a no-op in the single-fabric case (feasibility-report lineage).

**Result:** the single-lattice-first pattern is not merely consistent with the corpus — it is the corpus's *ratified construction method*. H generalises that method from discovery and membership to mesh semantics as a class.

---

## 5. Challenge 3 — Prejudice Check

- **C-3 (IA-01 vs IA-09):** H does not adjudicate it. H orders *explanation* (single-lattice semantics first), not *authority locus*. Both C-3 outcomes remain expressible within the DT-1 frame (AT-4). No prejudice.
- **TR-1 (mesh-reduction unproven):** H is weaker than TR-1's claim. H says mesh semantics must first be *explainable* within a single Lattice; TR-1's working assumption A-6 claims mesh concerns are *reducible* to sub-lattice concerns lifted across trust boundaries. Accepting H does **not** prove A-6 (a thing explainable single-lattice need not reduce to sub-lattices). TR-1 remains OPEN, routed :12:7. **This distinction is load-bearing and is recorded in DT-8.**
- **TR-2 (intra-fabric mesh without federation):** H is *compatible* with TR-2 and indeed illuminates it: if mesh semantics are first explained within a single Lattice, then intra-fabric mesh (no authority boundary crossed) is the primary case and cross-boundary projection is the derived one — which is exactly the evidence basis of the ratified :12:6/:12:7 split. H supports the split; the split does not depend on H.

**Result:** H prejudices no open contradiction; it sharpens TR-2's framing and leaves TR-1 untouched.

---

## 6. Challenge 4 — Authority Doctrine

H is consistent with the apophatic chain: explaining mesh semantics within a single Lattice first means explaining them where authority attribution is simplest (one domain, record-authoritative posture per IA-01) before any multi-domain attribution question arises. H also enforces the discipline that projection across meshes cannot smuggle authority across boundaries — the cross-mesh case must be *derived* from the single case plus explicitly determined crossing semantics (:12:6/:12:7), never assumed. Under DT-6 (single-authority-domain reduction discipline), H becomes the F:12-wide enforcement mechanism of exactly the construction method ADR-0129 ratified for discovery.

---

## 7. Assessment

```text
DT-8 (restated at assessment grade):

  VERDICT:  The hypothesis SURVIVES challenge on all four axes.

  RECOMMENDATION (OQ-7, recommendation-grade): adopt AD-12-OPEN-3 as
  the F:12 architecture-shaping principle, refined wording:

    "Mesh and federation semantics shall first be explainable within
     a single authority domain — the single-Lattice degenerate case —
     before being projected across authority boundaries; projection
     semantics are derived from the single-domain case plus explicitly
     determined crossing semantics, never assumed."

  (The refinement adds the DT-1 vocabulary and DT-6's reduction
  discipline; the Authority may adopt H verbatim, adopt the
  refinement, or record its own wording.)

  BINDINGS IF ADOPTED (for :12:6/:12:7 commissions):
    - :12:6 (Federation) and :12:7 (Mesh) shall each state the
      single-domain degenerate case of every construct they
      determine, per DT-6;
    - cross-boundary mesh/federation semantics shall be presented as
      derived, with the derivation recorded;
    - adoption does NOT prove TR-1; :12:7 still determines mesh
      independently of the sub-lattice determination (:12:2).
```

---

## 8. Findings Register

| ID | Finding | Grade |
|---|---|---|
| HF-1 | The census is structurally aligned with H but ratifies it nowhere; H is a generalisation of the corpus's ratified construction method, not a restatement of any single record | Analysis |
| HF-2 | The reduction lineage (ADR-0126 → ADR-0129 D-2 → ADR-0143 → ADR-0134 fail-closed) is affirmative evidence for H | Analysis |
| HF-3 | H ≠ TR-1: explainability-first does not entail reducibility; TR-1 remains OPEN for :12:7 | Determination |
| HF-4 | H is compatible with and supportive of the ratified :12:6/:12:7 split (TR-2) | Analysis |
| HF-5 | H prejudices no contradiction and is consistent with the apophatic authority doctrine and AD-12-C-4 | Analysis |

Zero code change; Lattice `56e0536`; Register Revision 14; thirteen standing pauses UNLIFTED; RM-12 no mutation.
