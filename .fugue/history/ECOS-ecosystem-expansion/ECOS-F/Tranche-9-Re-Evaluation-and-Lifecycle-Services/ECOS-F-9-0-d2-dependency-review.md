# ECOS-F:9:0 — D-2: Dependency Review (F:7 → F:8 → F:9)

> Deliverable of ECOS-F:9:0 (commission §5 D-2; review only). Executor:
> Fugue agent · Date: 2026-11-27. Commission objective served: Q3
> (AC-9-0-3).

## 1. The mandatory chain

```text
ECOS-F:7  Knowledge Execution & Determinations   CLOSED · CP-4/M-5 ACHIEVED AND VALIDATED
   ↓
ECOS-F:8  Understanding Services                 CLOSED · COMPLETE · VALIDATED · M-6 ACHIEVED
   ↓
ECOS-F:9  Re-Evaluation and Lifecycle Services   OPEN · ACTIVE-TRANCHE (this tranche)
```

The F:8 → F:9 dependency is **mandatory** and recorded at every level:

- Reformulation §3.2 dependency graph: "ECOS-F:8 (understanding inputs) →
  **ECOS-F:9**" (TRANCHE-REFORMULATION-01 L82–83).
- Commission §3 (verbatim): the reformulation "repeatedly records F:8 →
  F:9 as a mandatory dependency because Understanding outputs feed
  re-evaluation."
- POST-7-RESTART PROGRAMME-COMPLETION-PATH-01 §1–§2 (L23–24, L51): the
  path classification preserves the five-track BRIEF shape converging at
  F:13.
- F:8 DECOR §2 dependency graph: "→ ECOS-F:9 (consumes understanding
  outputs)".

## 2. Mandatory inputs from ECOS-F:7 (closed)

Consumed as certified capability on the Registry Architecture:

| Input | Source (locator) | Role in F:9 |
|---|---|---|
| B-11 assessment runtime (evolution/maturity/dissonance assessment; proposal artefact generation) | Tranche-7 closure record L79 (:7:1 row) | Assessment substrate that RE-EVALUATE consumes; "Assessment Never Grants" doctrine (closure record L115–117) |
| Determination artefacts, persistence & status-evolution proposals (F-F persistence; FF-EVOLUTION-CANDIDATE; FB-GOVERNANCE-RECORDS via certified Store seam) | Tranche-7 closure record L80 (:7:2 row) | Persistence + status surfaces that re-evaluation reads and proposes against |
| Evolution-candidate consumption, linkage resolution, mesh re-evaluation **foundations**; re-evaluation input assembly and provenance | Tranche-7 closure record L81 (:7:3 row); L114–115 | The certified foundations on which the RE-EVALUATE engine is to be realised |
| Governed execution path (assessment → determination → persistence under CP-4) | :7:1..:7:3 closure rows; reformulation §3.2 ("consuming the demonstrated governed execution path rather than rebuilding one") | Integration-first constraint: F:9 lifecycle machinery consumes, does not rebuild |
| Store seam, discovery estate, CP-4 floor (CP4-C1..C8) | Tranche-7 closure record §Certification (L88–95); PART-II §3 F:9 dependencies | Certification substrate and floor that any F:9 certification extends |

## 3. Mandatory inputs from ECOS-F:8 (closed)

Consumed as realised, validated Understanding capability:

| Input | Source (locator) | Role in F:9 |
|---|---|---|
| Understanding Artefact class — `ecos/understanding/<name>@<version>`, identity, persistence, inspection, consumption | ECOS-F:8:9 commission D-1; AUTHORITY-ECOS-F-8-9-REVIEW-01 RF-2 | The artefact class whose outputs feed re-evaluation (commission §3) |
| Admission pathway (V-1..V-9) | :8:9 RF-2/RF-3 | Admission discipline any lifecycle-produced artefact must traverse |
| Provenance carriage (PR-1..PR-6; CR-5 AppendOnlyLineage monotonicity) | :8:9 RF-3 | Provenance continuity for re-evaluation inputs and lifecycle events |
| Layer-B trust consumption (use-time only; never persisted, never propagated) | :8:9 RF-3; :8:V-01 RF-4 | Trust doctrine binding every lifecycle design (no scheduler-driven trust decisions — reformulation §3.2) |
| Deterministic replay (RP-1..RP-6; FM-1..FM-5) | :8:9 RF-5; :8:5 reviews | Replay doctrine consumed by re-evaluation evidence models |
| Engram boundary (B-1..B-5 canonical; IP-1..IP-6; IX-1..IX-8; BV-1..BV-12) | :8:6 reviews; AUTHORITY-RC-8-6-1-DISPOSITION-01 | Boundary doctrine binding lifecycle/Engram interactions |
| Provider framework (M6-9 equivalence) | :8:9 RF-7 | Provider-neutral posture carried into lifecycle services |
| Certification estate (CP-4 + Understanding Capability Extension; no CP-5) | :8:10 review RF-4 | Certification lineage F:9 extends, never duplicates |

## 4. Mandatory outputs of ECOS-F:9

Per reformulation §3.2 closure criteria (L84–87), consumed as the
tranche-level exit obligations:

1. **RE-EVALUATE disposition recorded and executed** — the ownership
   question ("implement or formally re-route") is answered by the opening
   commission (F:9 owns the responsibility; commission §4 Q1/Q2); the
   engine must be realised and its disposition recorded.
2. **Lifecycle machinery operational on the certified seam** — stimulus,
   scheduling, projections consuming the demonstrated governed execution
   path.
3. **M-7 achieved** — per D-5's prerequisite identification.
4. **Explicit acceptance boundaries recorded** — the BRIEF watch item
   made contractual (scope-aggregation risk).

## 5. What F:9 does NOT feed (successor direction)

- F:10 (platform surfaces — EX-3) and F:11 (advanced repository
  operations — EX-4) receive their own scopes; F:9 realises neither.
- Distributed runtime (DA-FC-03/04; SI-1) belongs to a future Distributed
  Runtime Programme, not F:9.
- F:12 is conditional and pause-gated; F:13 is convergence.

## 6. Finding

**F-9-0-D2-1.** The dependency chain is fully documented and consistent
across the reformulation baseline, the commission, the F:7/F:8 closure
records and both tranche DECORs. F:9's mandatory inputs are certified and
available; its mandatory outputs are exactly the reformulation §3.2
closure criteria. No input required by F:9 is missing from the closed
predecessor estate; no output of F:9 duplicates a predecessor capability.

*End of D-2.*
