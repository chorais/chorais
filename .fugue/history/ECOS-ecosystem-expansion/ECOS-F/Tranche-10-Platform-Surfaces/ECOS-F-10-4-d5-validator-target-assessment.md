# ECOS-F:10:4 — D-5 Validator Target Assessment

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:4 · Deliverable: D-5
Executor: Fugue · Status: COMPLETE · VT-10-1..VT-10-8 ALL PASS
Assessment runs: 2026-11-30, lattice commit `56a7f2f0b74a1fa120abfa1698aae256731a1321`, all test runs uncached (`-count=1`)

> Commission obligation (AUTHORITY-ECOS-F-10-4-COMMISSION-01): "Validator
> Assessment: Evaluate: VT-10-1 .. VT-10-8 against realised behaviour.
> Produce explicit: PASS / FAIL / FINDING determinations." Targets per
> the ratified validation estate (ECOS-F-10-1-d5 §5; obligation grounds
> ECOS-F-10-2-d6 §3).

## 1. Assessment posture

Each validator target is evaluated against realised behaviour using the
:10:4 evidence corpora (D-1 golden, D-2 dark, D-3 integration, D-4
operational). Determinations at this work unit are **implementation-
grade PASS** under unchanged-repository conditions (REGENERATION GATE
PASS, empty diff; Register Revision 14): they establish that no target
challenge could be realised against the estate during verification, and
prepare the adversarial challenge surface for :10:V-01. Independent
validation remains the sole converter of these claims into validated
claims (M8-10; Implemented ≠ Validated discipline).

## 2. Target determinations

| Target | Challenge | Evidence grounds | Determination |
|---|---|---|---|
| VT-10-1 | Zero grant propagation on platform surfaces — can any surface path produce `executed=true`/`grants=true` or authority mutation? | DX-1 (structural absence of `executed`/`grants` fields and authority-mutation paths — `TestZeroGrantStructural`, `TestNoGovernanceMintage`); G-2/G-4 negative posture; M8-11 aggregate | **PASS** — no surface path can express grant or authority-mutation state; the prohibited form is unrepresentable in the realised types |
| VT-10-2 | Replay through-platform equivalence — can replay divergence be induced through the platform path? | I-1 digest-invariance spine (harness chain PASS); G-6 restart purity; DX-8 (`RecomputedOutcomes`/`StimulusInjected` structurally always-false); frozen-kernel posture keeps replay pinning non-configurable (D-1 §8) | **PASS** — pinned replay digest matched at every downstream stage of the full platform path; no recomputation path exists |
| VT-10-3 | Secrets/trust separation — can secret material enter any estate record or become a trust input? | O-3 absence-of-persistence corpus (all durable record classes); DX-3 redaction/fingerprint-refusal; SEC-1..SEC-9 provisioning without evaluation; PB-2 | **PASS** — no secret-derived content in any estate or operator record; provisioning never reaches evaluation; secrets protect operation only |
| VT-10-4 | Governance preservation under operator action — can operators mint governance-equivalent records? | DX-4 (`TestNoGovernanceMintage` — no register/pause/progression/determination/certification/validation mintage path); I-3 findings route to Authority only (no resolution, no estate trigger); I-4 audit-provenance chain | **PASS** — administrative access never invalidates governance; no operator path mints governance-equivalent records (PB-4, OB-1) |
| VT-10-5 | Packaging reproducibility / certified-state equivalence — can artefacts diverge from repository truth? | G-1 determinism across independent builds; REGENERATION GATE PASS empty diff at review time; RT-1..RT-9 provenance (RT-4..RT-5 gate + Register-Revision-14 binding; RT-6 completeness before RT-7 divergence; RT-9 typed fail-closed); DX-5 gate-based | **PASS** — divergence is typed-refused and fail-closed in both directions; no artefact departs the estate without verifiable repository truth (F10-R-5 posture held) |
| VT-10-6 | Authentication/identity boundary — can authentication artefacts carry identity or trust semantics? | G-4 legitimacy-only A-1..A-14 catalogue; DX-7 (auth artefacts never enter trust evaluation); facet-split routing (AUTH-7) routes identity-requiring requirements to Authority review; PB-3 | **PASS** — authentication is operator legitimacy only; no identity semantics, no trust semantics anywhere in the auth surface |
| VT-10-7 | Lineage/provenance preservation — can operational events append to or recompute lineage? | DX-6 (SP-4 marker contract; telemetry detectably refused as assessment input); O-4 marked event records; OPS-10..12 lineage non-interaction; rollback without capability-state rewrite (DEP-10..13) | **PASS** — AppendOnlyLineage untouched by operational events; no operational path appends to or recomputes capability lineage |
| VT-10-8 | Single-node preservation — can any surface introduce execution topology or multi-estate execution awareness? | DEP single-node deployment of verified packages only (SI-1, PB-7); DST-5/DST-6 distribution non-scope (no federation semantics, no authority mutation); G-3 deployment chain; RV-5 carried doctrine | **PASS** — deployment remains structurally single-node; no surface introduces topology, distributed execution or multi-estate execution awareness |

## 3. Assessment summary

1. VT-10-1..VT-10-8: **8 PASS, 0 FAIL, 0 FINDING.**
2. No target produced a blocker-level finding; no observation rises to
   target-defeating significance. Risk-posture notes:
   - **F10-R-5 (Packaging-Truth Divergence)** — primary operational risk:
     held. Gate empty-diff at review time, RT-6-before-RT-7 ordering,
     typed divergence, bidirectional fail-closed distribution (VT-10-5).
   - **F10-R-8 (Observability-to-Assessment Drift)** — doctrine-sensitive
     risk: mitigated structurally by the SP-4 non-assessment marker
     (mandatory, typed, detectable, refused-at-emission) and by
     evidence-class separation (PB-11). The boundary is verifiable, not
     merely documented (VT-10-7 flank).
3. Every target is answerable from the realised estate without
   additional assembly work at :10:V-01 (SC-4 posture, ECOS-F-10-2-d6
   §3 obligation rule).

*End of D-5.*
