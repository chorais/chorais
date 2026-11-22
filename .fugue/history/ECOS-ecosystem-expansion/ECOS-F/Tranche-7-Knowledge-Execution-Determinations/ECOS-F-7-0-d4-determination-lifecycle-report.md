# ECOS-F:7:0
# D-4 Determination Lifecycle Report (S-4 / A-3)

## Status

Deliverable of ECOS-F:7:0 Tranche Establishment & Planning Validation.
Lifecycle MODEL only — no runtime behaviour created (S-4/C-4); no
artefact persisted (E-2).

## Artefact Classes (AC-10)

```text
Assessment artefact    Output of B-11 evaluation (evolution, maturity,
                       dissonance) over realised records. Produced by
                       the runtime (engine). Pure proposal-plane data.

Proposal artefact      A recorded proposed transition (e.g., proposed
                       status evolution) or candidate promotion, with
                       provenance. Produced by the runtime. Awaiting
                       governance.

Determination artefact The governance-recorded outcome respecting a
                       proposal (accepted / rejected / amended /
                       deferred). Produced ONLY by authority acts —
                       never by the runtime. Persisted as an F-F-class
                       artefact via the certified Store seam.
```

## Lifecycle Model

```text
        engine (runtime, :7)                governance (Authority)
        ---------------------               -----------------------
  1. OBSERVE   read realised records
               (visibility evaluated at access)
  2. ASSESS    B-11 evaluation -> assessment artefact
               (trust evaluated at use; never cached)
  3. PROPOSE   assessment -> proposal artefact / evolution candidate
               (provenance attached; ordinary pipeline entry)
  4. PERSIST   proposal/candidate persisted via Store seam   |
                                                               v
                                                    5. DETERMINE
                                                    authority act only
                                                               |
  6. RECORD    determination artefact persisted; governed state
               progression reflected as recorded fact (not runtime-
               asserted change)
  7. RE-EVALUATE  mesh re-evaluation foundations consume ladder/
               determination outcomes -> new assessment round
               (loop closes via the ordinary pipeline — ADR-C09)
```

## State Model (per artefact)

```text
assessment:   generated -> consumed (feeds proposal or candidate)
proposal:     proposed -> determined(accepted|rejected|amended|
              deferred) [by authority only] -> recorded
candidate:    generated -> assessed -> proposed -> determined ->
              (re-entered via ordinary pipeline if re-evaluation)
determination: recorded (immutable governance fact)
```

## Ownership Boundaries (AC-10)

```text
Stages 1-4 (observe/assess/propose/persist-proposal):
  runtime / ECOS-F:7. Engine-owned. No governance outcome possible.

Stage 5 (determine):
  Authority only. No runtime path exists or may exist (EX-8/EX-9;
  D-2/D-7; M5-7).

Stage 6-7 (record/re-evaluate):
  recording = governance-authorized persistence; re-evaluation =
  runtime consumption of recorded outcomes (proposing plane again).
```

## Certification Touchpoints (AC-13 preview)

```text
Stages 1-2  CP4-C3 (trust consumption certified; no-cache tests)
Stages 2-4  CP4-C7 (evolution-candidate certification); CP4-C4
            (governance boundary: no grant path 3-4)
Stage 5     outside runtime certification — governance record
            integrity is asserted by CP4-C2 (determination
            correctness) and CP4-C8 (repository truth)
Stage 6     CP4-C2; provider/restart equivalence of persisted
            artefacts via CP4-C6
Stage 7     CP4-C7; R-6 foundations certification in CP4-C1/C7 scope
```

## Persisted-Artefact Surfaces

```text
Determination artefacts ride the certified Store seam
(internal/store; fs/sqlite/postgres). Any store-semantics change
activates DI-4 (direct tests MANDATORY) and SD-1 (restart discharge)
— see D-7. Provider equivalence (CP4-C6) and restart equivalence must
hold for the new artefact classes exactly as for existing records.
```

## Completion

S-4 executed; AC-10 satisfied; D-4 complete. Model documented; nothing
implemented or persisted. ECOS-F:7 remains in planning mode; all
thirteen standing pauses remain unlifted.
