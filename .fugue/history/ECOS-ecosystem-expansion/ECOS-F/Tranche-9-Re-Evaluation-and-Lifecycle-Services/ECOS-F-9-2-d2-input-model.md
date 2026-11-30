# ECOS-F:9:2 — D-2: Input Model (Valid Re-evaluation Inputs and Admissibility)

> Deliverable of ECOS-F:9:2 (commission §5 D-2; specification only). Executor:
> Fugue agent · Date: 2026-11-27. Commission question served: Q2
> (AC-9-2-2).
>
> **Status: SPECIFICATION CANDIDATE** — PROPOSED, not ratified.

## 1. Common admissibility rules (apply to every input class)

- **A-1 Certified existence.** The input SHALL exist in the certified
  estate — admitted where admission applies (Understanding artefacts per
  V-1..V-9; determination/assessment records per the :7:1/:7:2 certified
  persistence), with CR-5 lineage intact.
- **A-2 Typed reference.** The input SHALL be referenced by typed
  identity resolved through the Registry Seam (RG-1 lineage; FF-4-only
  failure posture). Inline values, untyped pointers and out-of-estate
  content are inadmissible.
- **A-3 No trust carriage.** The input SHALL NOT carry a trust verdict
  as content. Trust relevant to the request is evaluated at use time
  (NSR-3); verdict-bearing inputs are inadmissible.
- **A-4 Read-only consumption.** RE-EVALUATE SHALL NOT mutate any input
  artefact. Inputs are consumed; only outcomes (D-3) are produced.
- **A-5 Provenance binding.** Every consumed input SHALL be bound into
  the request's provenance context (REQ-9-02/REQ-9-06): the re-evaluation
  record identifies exactly which inputs were consumed.
- **A-6 Distribution origin.** Inputs distributedly originating are
  admissible under governed consumption (RF-RC-3; BX-9-1 clarification
  AD-4). The input model imposes no distributed **execution** anywhere
  (NSR-6).
- **A-7 Pause respect.** Inputs whose consumption would exercise a
  paused capability are inadmissible while the pause stands (BX-9-6;
  thirteen pauses UNLIFTED).

## 2. Input classes (RI-1 .. RI-6)

### RI-1 — Understanding Artefact references

- Content: admitted Understanding artefacts
  (`ecos/understanding/<name>@<version>` — identity, provenance
  PR-1..PR-6, inspection and consumption per the :8:9 estate).
- Role: the mandatory F:8→F:9 dependency — Understanding outputs feed
  re-evaluation (commission §2/§3; M7-2; S-3).
- Admissibility additions: consumed read-only through the certified
  consumption path; interactions reference canonical B-1..B-5 and
  respect IP-1..IP-6 / IX-1..IX-8 (NSR-5; BX-9-8 — re-evaluation never
  constructs or governs Engrams).
- Provider posture: consumption is provider-neutral (M6-9 equivalence).

### RI-2 — Execution outcomes

- Content: persisted outcomes of governed execution from the certified
  :7:1 assessment runtime and the governed execution path (assessment
  results, evaluation outputs persisted via the Store seam).
- Admissibility additions: outcome records only — never the live
  in-process state of a running assessment (single-node, certified-path
  consumption).

### RI-3 — Determination artefacts and status states

- Content: determination artefacts, FF persistence states,
  FB-GOVERNANCE-RECORDS and status-evolution positions from the
  certified :7:2 determination runtime.
- Role: the objects that re-evaluation may propose for reconsideration
  (RO-1) — the primary "existing decisions" the capability revisits.
- Admissibility additions: consumed read-only; status fields are never
  written by RE-EVALUATE (PO-1).

### RI-4 — Lifecycle events

- Content: records produced by S-2 lifecycle machinery — schedule-due
  notices, projection observations, review-instance records (D-4
  LC-1..LC-6).
- Admissibility additions: a lifecycle event is admissible only if it
  itself carries CR-5 provenance and was produced on the certified path
  (NSR-2/NSR-4) — unrecorded or out-of-path events are inadmissible.

### RI-5 — Stimulus events

- Content: admitted trigger signals handled by S-2 stimulus handling
  (internal or external origin, single-node).
- Admissibility additions: stimulus content is a trigger, never an
  evaluation input in itself; a stimulus MAY cause a REVAL request whose
  input set is assembled from RI-1..RI-4/RI-6 classes. Stimulus handling
  grants nothing (PO-1; AD-7/AD-8 orchestration boundary).

### RI-6 — Evolution candidates and linkage structures

- Content: FF-EVOLUTION-CANDIDATE structures, linkage-resolution records
  and re-evaluation input assemblies from the certified :7:3
  foundations.
- Role: the certified substrate data the engine was deferred to consume
  (Tranche-7 closure record L81) — RE-EVALUATE's native input family.
- Admissibility additions: consumed through the certified linkage
  machinery; no re-implementation of linkage resolution (NSR-2).

## 3. Explicitly invalid inputs

- Unadmitted or unprovenanced artefacts (A-1 failure) → typed
  rejection; the request fails closed (REQ-9-10).
- Trust-verdict-bearing content (A-3 failure) → typed rejection.
- Any construct outside the certified estate (A-2 failure) → typed
  rejection; no fetch outside the Seam.
- Pause-gated capability content (A-7 failure) → typed rejection until
  the pause is lifted by Authority act.

## 4. Finding

**F-9-2-D2-1.** Six input classes cover the commission Q2 enumeration —
Understanding artefacts (RI-1), execution outcomes (RI-2),
determinations (RI-3), lifecycle events (RI-4), stimulus events (RI-5) —
plus the :7:3 foundation family (RI-6) required by the certified
substrate. Common admissibility rules A-1..A-7 bind every class to the
certified, provenance-monotonic, use-time-trust, single-node, pause-
respecting posture; no input class conflicts with BX-9 or SR
requirements (AC-9-2-7 spot-check; full check in D-5). AC-9-2-2 is
served at candidate grade.

*End of D-2.*
