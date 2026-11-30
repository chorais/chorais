# ECOS-F:9:3 — D-6: Provider Variance Disposition (FCQR-8-03)

> Deliverable of ECOS-F:9:3 (commission §5 D-6; specification only, no
> implementation). Executor: Fugue agent · Date: 2026-11-27. Commission
> questions served: Q7 (AC-9-3-7).
>
> **Status: DISPOSITION RECOMMENDATION** — PROPOSED, not ratified. The
> FCQR-8-03 record remains at its recorded destination
> (`.fugue/future/fcqr/FCQR-8-ECOS-F-8-FORWARDING.md`); only the
> Authority can close or re-route it. This deliverable answers the
> commission question *for F:9 certification purposes* and absorbs no
> scope (BX-9-4; BX-9-9).

## 1. The consumed record

| Field | Value |
|---|---|
| Record | **FCQR-8-03 — Provider Variance Demonstration** |
| Source | VL-11 (E-5 never varies a provider — carriage-vs-re-execution on one filesystem provider) |
| Destination | ECOS-F:9 — Future Provider Evolution |
| Question | What level of provider variance evidence is required beyond M6-9? |
| Classification | Provider Assurance |
| Source disposition | AUTHORITY-VL-11-DISPOSITION-01 — CLOSED AS FORWARD WORK (M6-9 remains accepted; future provider expansion activity shall extend variance testing) |

Standing constraints consumed: **BX-9-4** — provider onboarding is
excluded from ECOS-F:9 (destination ECOS-G); **BX-9-9** — FCQR-8-03 as
scope is prohibited (forward question only); commission D-6 authorises
answering *what evidence is required* while prohibiting absorption of
provider governance or provider onboarding.

## 2. Analysis — where provider variance belongs in F:9

F:9's capability consumes **certified artefacts, not providers**:

- Re-evaluation inputs are typed references to admitted certified state
  (A-1/A-2); the provider that produced an Understanding artefact is
  not an evaluation input (RI model) and cannot influence evaluation
  without violating determinism (REQ-9-03) or boundary doctrine
  (UCC-9-4).
- M6-9 (provider-equivalence/independence obligations, accepted in
  ECOS-F:8) holds at the artefact level; F:9 inherits it through
  UCC-9-4 (provider-neutral consumption).
- Therefore the provider-variance question for F:9 is not *"how many
  providers must be exercised?"* but *"what evidence shows the F:9
  capability is provider-independent?"* — an evidence-level question,
  exactly what the commission authorises answering.

## 3. Required evidence level for F:9 (PV-9-1 .. PV-9-5)

- **PV-9-1 — Provider-neutral consumption demonstration.** M7-2
  demonstrations (CD-9-2) SHALL be performed in a provider-neutral
  posture: the demonstration consumes certified artefacts and SHALL
  record no provider-dependent behaviour. At least the M6-9 equivalence
  posture carries forward into the F:9 evidence estate.
- **PV-9-2 — No provider-specific code path.** Repository-truth
  inspection (CP4-C8 posture) SHALL verify that no F:9 implementation
  surface contains a provider-specific consumption, evaluation or
  variance-handling path (zero provider branches; NSR-5/UCC-9-4).
- **PV-9-3 — Determinism independent of provider lineage.** M7-3
  demonstrations (CD-9-3) SHALL include at least one pinned-input
  reproduction whose input set includes Understanding artefacts of
  differing provider lineage, demonstrating outcome invariance to
  provider origin.
- **PV-9-4 — Variance testing beyond the certified estate is NOT
  required for M-7.** Multi-provider exercise, carriage-vs-re-execution
  variance studies and provider expansion testing are **not** required
  for M-7 certification: they concern provider *capability* (ECOS-G
  domain) and provider *evolution*, not the F:9 consumption capability.
  This answers FCQR-8-03's question at the level the source
  disposition anticipated (forward work routed to provider expansion
  activity — ECOS-G).
- **PV-9-5 — F:9 certification claims stay inside the answered level.**
  The F:9 certification estate (:9:6) SHALL claim provider-neutrality
  at the PV-9-1..3 level and SHALL NOT claim multi-provider variance
  assurance. Any validation observation in excess of this level routes
  as a validation observation, not a certification failure (VL-11
  lineage).

## 4. Disposition recommendation (NOT an Authority act)

Recommended disposition of FCQR-8-03 for Authority consideration:

- **DISPOSITION RECOMMENDATION — ANSWERED-FOR-F:9 / REMAINS AT
  DESTINATION.** The question *"what level of provider variance
  evidence is required beyond M6-9?"* is answered for F:9 purposes by
  PV-9-1..PV-9-5: F:9 requires provider-neutral consumption evidence
  (PV-9-1), no-provider-branch verification (PV-9-2) and
  provider-lineage-invariant determinism evidence (PV-9-3); it does
  not require multi-provider variance testing for M-7 (PV-9-4).
- **Scope:** No provider governance, provider onboarding or provider
  expansion scope is absorbed (BX-9-4; BX-9-9; commission §5 D-6
  restriction). The FCQR-8-03 record remains at its recorded
  destination; its closure, re-routing or adoption of this answer is
  an Authority act outside this work unit.
- **Owner of deeper variance work:** ECOS-G (provider evolution) per
  the recorded destination and the :9:1 ownership map (unchanged,
  N-8).

## 5. Finding

**F-9-3-D6-1.** FCQR-8-03 is answered for F:9 certification purposes at
the evidence level (PV-9-1..PV-9-5) without absorbing provider
governance or onboarding scope: F:9 requires and claims only
provider-neutral, provider-branch-free, provider-lineage-invariant
consumption evidence; multi-provider variance testing remains forward
work owned by ECOS-G, and the FCQR record itself remains at its
recorded destination pending Authority disposition. AC-9-3-7 is served
at candidate grade.

*End of D-6.*
