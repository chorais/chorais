# ECOS-F:7:C-01
# D-4 Exclusion & Routing Assessment (CE-4)

## Status

Deliverable of ECOS-F:7:C-01 Charter Evaluation. Evaluation only (C-8):
challenge EX-1..EX-9 and verify routing coherence to :8/:9/:10/:11.

## EX-1..EX-9 Review (AC-4)

```text
EX-1  B-10 Understanding -> :8        COHERENT — matches :5 SI-5
                                      routing and D5/D4 programme
                                      structure.

EX-2  IA-05 Understanding Services -> :8
                                      COHERENT — IA-05 conformance
                                      is M-6/:8 territory (D6 T5).

EX-3  Distributed Discovery, Stimulus, Scheduling, Runtime Lifecycle
      Services -> :9                  COHERENT — D6 T6 places these in
                                      :9 (M-7 "the platform runs").
                                      BOUNDARY NOTE (-> D-7/C-3): the
                                      wholesale exclusion of lifecycle
                                      services must not be read to
                                      evict evolution-candidate
                                      lifecycle *record semantics*
                                      from IS-4 — candidate lifecycle
                                      records are :7 knowledge-model
                                      concerns; lifecycle services
                                      (stimulus/scheduling/projection
                                      machinery) are :9 runtime
                                      concerns. Explicit boundary
                                      language recommended.

EX-4  Platform Surfaces, Authentication, Secrets, Deployment Forms -> :10
                                      COHERENT — D6 T7/:10 (M-8
                                      "platform consumable"); matches
                                      the Authority Brief watch item
                                      (advisory only, C-7) that these
                                      are governance-significant and
                                      must not be silently absorbed.

EX-5  OP-1/OP-2/OP-4/OP-5 -> :11      COHERENT — repository-operations
                                      concentration is :11 territory
                                      per :5 SI-5 and the P-03-era
                                      routing posture.

EX-6  Registry Mode (§16) -> :11      COHERENT — :6 SI-3: §16 remains
                                      fail-closed (E-REGISTRY-SURFACE)
                                      and routes to :11. :7 neither
                                      consumes nor weakens it.

EX-7  Indexing, Pagination, General Enumeration -> :11
                                      COHERENT — carried exclusions
                                      since :3/:6 (E-1/E-2 class);
                                      R-01 D-8/RR-8 confirmed :7 has
                                      no dependency on any of these.

EX-8  Any governance authority         COHERENT — absolute prohibition;
                                      complements D-1/D-2/D-7.

EX-9  Any direct grant path            COHERENT — absolute prohibition;
                                      complements D-5..D-7 and M5-7.
```

## Explicitly-Ordered Items Reviewed

```text
Registry Mode         correctly EXCLUDED (EX-6); fail-closed posture
                      untouched.
General Enumeration   correctly EXCLUDED (EX-7); :7 consumes existing
                      realised enumeration; generalisation is :11.
Pagination            correctly EXCLUDED (EX-7); standing exclusion.
Indexing              correctly EXCLUDED (EX-7); standing exclusion.
Understanding         correctly EXCLUDED (EX-1/EX-2); IA-05 vs
                      IA-07/IA-09 separation maintained (ACA-08/09
                      doctrine).
Runtime Distribution  correctly EXCLUDED (EX-3); R-6 scoped to
                      foundations only (IS-6), with distributed
                      service aspects on the :9 side of the line.
```

## Routing-Coherence Cross-Check

```text
:8   receives understanding (EX-1/EX-2) — no :7 item depends on :8.
:9   receives distribution/lifecycle services (EX-3) — IS-6 stays on
     the foundations side; no :7 item depends on :9 machinery.
:10  receives platform surfaces (EX-4) — no :7 dependency.
:11  receives OP/registry/enumeration-generalisation (EX-5..EX-7) —
     R-01/RR-8 independently confirmed no :7 -> :11 dependency.
```

No exclusion creates an orphan capability inside :7; no inclusion
requires an excluded capability. Routing is coherent in all four
directions.

## Determination

**EX-1..EX-9: COHERENT** — all commissioned explicit-review items
verified correctly excluded and correctly routed. One boundary-language
recommendation (EX-3 vs IS-4 lifecycle distinction) carried to D-8 as
part of the C-3/WI-6 amendment recommendation.

## Completion

CE-4 executed; D-4 complete. ECOS-F:7 remains NOT OPENED; no charter
approved; no routing altered; all thirteen standing pauses remain
unlifted.
