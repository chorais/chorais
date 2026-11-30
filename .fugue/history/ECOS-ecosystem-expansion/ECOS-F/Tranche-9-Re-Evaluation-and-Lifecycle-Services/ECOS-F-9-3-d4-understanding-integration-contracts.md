# ECOS-F:9:3 — D-4: Understanding Integration Contracts (S-3 Completion)

> Deliverable of ECOS-F:9:3 (commission §5 D-4; specification only, no
> implementation). Executor: Fugue agent · Date: 2026-11-27. Commission
> questions served: Q2 (AC-9-3-4).
>
> **Status: SPECIFICATION CANDIDATE** — PROPOSED, not ratified. Produced
> inside the ratified perimeter; consumes the accepted :9:2 estate, the
> ratified boundary estate and the accepted ECOS-F:8 estate without
> modification.

## 0. Position in the estate

D-4 completes **S-3 — Understanding Lifecycle Integration**. S-1 (:9:2)
defined how re-evaluation evaluates; this deliverable defines the
standing contracts under which **Understanding artefacts enter
lifecycle machinery and re-evaluation** while preserving B-1..B-5,
CR-5, Layer-B trust and SR-1..SR-7 (commission Q2).

The accepted F:8 estate governs: Understanding artefacts exist as
`ecos/understanding/<name>@<version>` (realised and validated under
AUTHORITY-ECOS-F-8-9-REVIEW-01; M-6 ACHIEVED), admitted under
V-1..V-9, provenance-carried under PR-1..PR-6 with CR-5
AppendOnlyLineage, trust consumed at use time only (Layer-B; SP-6/
FF-10). F:9 consumes that estate; nothing herein redefines it (BX-9-8).

## 1. Understanding consumption contracts (UCC-9-1 .. UCC-9-7)

- **UCC-9-1 — Typed-reference consumption through the Registry Seam.**
  Re-evaluation SHALL consume Understanding artefacts exclusively as
  typed references (RI-1) resolved through the Registry Seam (RG-1,
  Revision 14; FF-4-only failure posture), never as inline content,
  copies or projections treated as artefacts (A-2; NSR-5).
- **UCC-9-2 — Admitted artefacts only.** Only artefacts that have
  traversed the certified admission pathway (V-1..V-9) and exist in the
  certified estate are consumable (A-1). Unadmitted, superseded-lineage
  or non-certified Understanding content is inadmissible.
- **UCC-9-3 — Read-only consumption.** Consumption SHALL NOT construct,
  modify, govern, re-admit or re-classify any Understanding artefact
  (BX-9-8; PO-2; A-4). Re-evaluation observes Understanding; it never
  authors it.
- **UCC-9-4 — Provider-neutral consumption (M6-9 posture).** The
  consumption contract SHALL hold irrespective of the provider lineage
  that produced the artefact; re-evaluation consumes the certified
  artefact, not its provider. No provider-specific consumption path
  exists (M6-9; M7-2; FCQR-8-03 posture per D-6).
- **UCC-9-5 — Use-time trust only.** Trust over an Understanding
  artefact SHALL be evaluated at use time (Layer-B posture; SP-6/
  FF-10 lineage) and SHALL NOT be persisted, cached, propagated or
  converted into provenance by any lifecycle or re-evaluation surface
  (NSR-3; PO-3; A-3).
- **UCC-9-6 — Inherited evidence-claim posture.** F:9 inherits the
  accepted F:8 certification claim posture as narrowed by
  AUTHORITY-VL-10-DISPOSITION-01: digest **presence** demonstrated;
  digest **validation** partially demonstrated. F:9 demonstrations
  SHALL NOT claim digest verification beyond the accepted posture, and
  any F:9 evidence claim dependent on Understanding integrity SHALL
  cite the narrowed claim (evidence honesty; FCQR-8-02 lineage
  acknowledged, ownership unchanged — POST-1.0).
- **UCC-9-7 — Replay discipline carries.** Re-evaluations consuming
  Understanding SHALL pin the consumed artefact references (name@
  version + resolved Seam identity) into the replay context so that
  replay reproduces against the identical consumed artefacts
  (REQ-9-03/REQ-9-08; RP-1..RP-6 lineage).

## 2. Lifecycle input contracts (LIC-9-1 .. LIC-9-6)

- **LIC-9-1 — Lifecycle records are first-class re-evaluation inputs.**
  Lifecycle records (stimulus handling, review instances, schedule
  history, projection maintenance, progression records) enter
  re-evaluation exclusively as RI-4 class inputs under A-1..A-7; no
  lifecycle surface passes raw state outside the input model.
- **LIC-9-2 — Every lifecycle input is a typed reference.** Lifecycle
  inputs SHALL reference certified records; inline lifecycle payloads
  are inadmissible (A-2).
- **LIC-9-3 — Input ordering and pinning.** Where multiple lifecycle
  inputs feed one request, the input set SHALL be pinned and ordered
  (D-1 :9:2 request model) and the ordering SHALL be part of the
  replay context (M7-3; SCR-9-5 lineage).
- **LIC-9-4 — No lifecycle input self-grants.** A lifecycle input SHALL
  NOT carry, imply or request any authority consequence; inputs carry
  state and provenance only (NSR-1; PO-1).
- **LIC-9-5 — Provenance continuity.** Every lifecycle input SHALL
  carry CR-5 lineage continuous with its producing machinery record
  (NSR-4; A-5); lineage-discontinuous lifecycle records are
  inadmissible.
- **LIC-9-6 — No lifecycle-to-Understanding authoring path.** No
  lifecycle record, projection or review SHALL be admissible as an
  Understanding *admission* input or in any path that constructs an
  Understanding artefact (BX-9-8; admission pathway belongs to the
  certified F:8 estate, consumed unchanged).

## 3. Boundary preservation contracts (BPC-9-1 .. BPC-9-6)

- **BPC-9-1 — Canonical identifiers only.** All Engram-adjacent
  interaction, evidence and validation SHALL reference canonical
  B-1..B-5 identifiers (AUTHORITY-RC-8-6-1-DISPOSITION-01 CD-2; SR-5/
  NSR-5); DP-6-5 rows remain source mapping only.
- **BPC-9-2 — Interaction-class conformity.** Understanding consumption
  in lifecycle and re-evaluation SHALL conform to IP-1..IP-6 (permitted
  classes) and IX-1..IX-8 (typed fail-closed refusal catalogue) as
  accepted in ECOS-F:8.
- **BPC-9-3 — No prohibited crossing.** No lifecycle surface SHALL
  effect a prohibited crossing; observed crossing attempts SHALL
  resolve through typed refusal and typed records, never through
  silent pass-through (BV-1..BV-12 posture; NSR-1; REQ-9-10).
- **BPC-9-4 — Refusal paths are typed and evidence-bearing.** Refusals
  SHALL use the IX catalogue's typed refusal surfaces and SHALL be
  observable as records (evidence-bearing refusal posture — FCQR-8-05
  lineage acknowledged, ownership unchanged — RC).
- **BPC-9-5 — Boundary-approaching proposals route.** Any specification
  or implementation element that approaches a BX-9 exclusion or a
  governing constraint routes to the Authority under D-CON-1 CR-3 with
  affected work paused (SR-7/NSR-7; AS-3).
- **BPC-9-6 — Boundary vocabulary frozen.** F:9 introduces no new
  boundary classes, refusal categories or identifier spaces; the
  accepted F:8 boundary vocabulary is consumed closed (N-5 posture;
  EX-9-5/BX-9-5).

## 4. Related normative obligations (UIO-9-1 .. UIO-9-4)

- **UIO-9-1 — CR-5 monotonicity across integration.** Every
  Understanding-touching lifecycle event SHALL append lineage and
  never rewrite (PR-1..PR-6 posture; NSR-4; M7-4).
- **UIO-9-2 — Trust separation doctrine intact.** The F:8 separation
  doctrine — trust evaluated at use-time, never persisted, never
  propagated, never converted into provenance — remains intact across
  every S-3 contract (AUTHORITY-ECOS-F-8-9-REVIEW-01 RF-3 lineage;
  NSR-3).
- **UIO-9-3 — Replay without trust replay.** Replay of
  Understanding-consuming re-evaluations SHALL follow the accepted
  replay doctrine including replay without trust replay (RP-1..RP-6/
  FM-1..FM-5; REQ-9-08; M7-6).
- **UIO-9-4 — Governance-determined consequences.** All consequences of
  Understanding consumption in the lifecycle remain governance-
  determined: re-evaluation proposes and routes; only governance
  decides (SR-1 lineage: Assessment Never Grants → Re-Evaluation Never
  Grants → Governance Determines; AD-7/AD-8 of
  AUTHORITY-ECOS-F-9-2-REVIEW-01).

## 5. Conformance check

UCC-9/LIC-9/BPC-9/UIO-9 reduce to NSR-1..NSR-7 and preserve B-1..B-5,
CR-5 and Layer-B trust without exception. Understanding enters
lifecycle machinery exclusively as read-only, admitted, typed-reference,
provider-neutral, use-time-trust, replay-pinned consumption; lifecycle
records enter re-evaluation exclusively through the closed input model;
every boundary interaction uses the frozen canonical vocabulary. Zero
conflicts with the ratified perimeter (AC-9-3-9 posture).

## 6. Finding

**F-9-3-D4-1.** The S-3 integration estate is complete: seven
consumption contracts (UCC-9-1..7) binding Understanding consumption to
the Seam, the admission pathway, provider-neutrality, use-time trust,
the inherited narrowed digest-claim posture and replay discipline; six
lifecycle input contracts (LIC-9-1..6) holding lifecycle records inside
the closed input model with pinned ordering and provenance continuity;
six boundary preservation contracts (BPC-9-1..6) holding the canonical
B-1..B-5 vocabulary and typed refusal posture; and four integration
obligations (UIO-9-1..4) preserving CR-5, the trust separation
doctrine, replay doctrine and the governance-determination boundary.
Commission Q2 is answered at normative clause grade. AC-9-3-4 is
served at candidate grade.

*End of D-4.*
