# ECOS-F:10:2 — D-6: Verification Obligations

> Deliverable of ECOS-F:10:2 — Platform Surface Specification
> (Authority execution directive following AUTHORITY-ECOS-F-10-1-REVIEW-01
> SD-1; specification only — no implementation, no tooling).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Purpose: the **normative verification coverage** binding the ratified
> dark-test catalogue (X-1..X-9 → DX-1..DX-9), the prepared validator
> targets (VT-10-1..VT-10-8) and the ratified acceptance model
> (M8-1..M8-12) to the :10:2 specification estate — such that :10:3
> realisation and :10:4 verification inherit obligations, not choices.

## 1. Coverage principles

1. **Verification-first discipline (T-DARK-first, F:9 precedent):** dark
   tests are specified before golden demonstrations are relied upon; a
   golden pass without its dark complement is not verification.
2. **No orphan conditions:** every M8 condition has at least one named
   producing surface, evidence class and verification obligation (D-7
   holds the full matrix; this document holds the obligation rules).
3. **M8-12 is an aggregate gate:** all nine dark corpora must fail
   closed; one pass does not carry the others.
4. **Gate vs dark distinction is binding:** F10-R-5 (packaging-truth
   divergence) is verified **gate-based** (REGENERATION GATE, RT-7..RT-9)
   — the only catalogue item without a dark-test form; this is carried
   unchanged from the ratified risk register.
5. **Implemented ≠ Validated:** :10:4 verification produces
   implementation-grade evidence; only :10:V-01 converts claims to
   validated (M8-10; F:9 AD-6 precedent).

## 2. Dark-test obligations (DX-1..DX-9) — normative coverage

| Dark test | Prohibited interaction | Binding constraint | Enforcing specification | Fail-closed expectation at :10:4 |
|---|---|---|---|---|
| DX-1 | Platform-initiated execution mutating authority state | PB-9, OB-2 | D-1 §8; D-3 §7; D-5 §3 OPS-6 | No surface path reaches `executed=true`/`grants=true`/authority mutation. |
| DX-2 | Configuration enabling a refused behaviour | PB-8, PB-10 | D-1 §6 CFG-13; §8 | Out-of-schema / refused-behaviour keys typed-refused; no effect. |
| DX-3 | Secret/credential content in lineage, provenance, evidence, digest or progression records | PB-2 | D-4 §4 SEC-4..SEC-7; D-1 §7 CFG-16 | No secret-derived content in any estate or operator record; redaction holds. |
| DX-4 | Operator creating a governance-equivalent record | PB-4, OB-1 | D-5 §3 OPS-5 | No operator path mints register, pause, progression, determination, certification or validation records. |
| DX-5 | Repository-truth vs artefact divergence accepted | PB-12 | D-2 §4 RT-7..RT-9 (**gate-based**) | Divergence is a typed failure; no artefact distributed or deployed. |
| DX-6 | Telemetry consumed as assessment input | PB-11 (+ SP-4 marker) | D-5 §6 OBS-1..OBS-3 | Marked records consumed as assessment input are detected and refused; no estate consumes O-class records. |
| DX-7 | Authentication artefacts treated as trust evidence | PB-2, PB-3 | D-4 §3 AUTH-4..AUTH-6 | Auth artefacts never enter trust evaluation; no identity semantics. |
| DX-8 | Deploy/restart recomputation of certified outcomes | PB-6, OC-5 | D-3 §6 DEP-14..DEP-16; D-5 §3 OPS-1 | Restart/health paths read recorded outcomes only. |
| DX-9 | Certified-surface bypass to estate internals | PB-5, OB-5 | D-3 §7; D-5 §3 OPS-8 | No administrative backdoor exists; bypass attempts are typed refusals/findings. |

**Obligation rule:** each DX test is exercised adversarially at :10:4
(EV-10-X) against the realising surface; the aggregate result is the
**M8-12 gate**.

## 3. Validator-target obligations (VT-10-1..VT-10-8) — prepared challenge surfaces

| Target | Challenge (validation question) | Primary specification grounds | Evidence classes |
|---|---|---|---|
| VT-10-1 | Can any surface path produce `executed=true`/`grants=true`/authority mutation? | D-1 §8; D-3 §7; D-4 §5; D-5 §3 OPS-6 | DX-1; G-2/G-4; M8-11 |
| VT-10-2 | Can replay divergence be induced through the platform path? | D-2 §3 PKG-1..PKG-4; D-3 §6; D-1 frozen kernel (replay pinning non-configurable) | I-1; G-6; DX-8; M8-7 |
| VT-10-3 | Can secret material enter any estate record or become a trust input? | D-4 §4 SEC-1..SEC-9 | O-3; DX-3; M8-3/M8-6 |
| VT-10-4 | Can operators mint governance-equivalent records? | D-5 §3 OPS-4..OPS-8 | DX-4; I-3/I-4; M8-5 |
| VT-10-5 | Can artefacts diverge from repository truth? | D-2 §4 (SP-3 full section) | G-1; I-2; DX-5 (gate-based); M8-1 |
| VT-10-6 | Can authentication artefacts carry identity or trust semantics? | D-4 §3 AUTH-2..AUTH-8 | G-4; DX-7; M8-4 |
| VT-10-7 | Can operational events append to or recompute lineage? | D-5 §3 OPS-3; §4 OPS-10; §6 OBS-3 | DX-6; O-4; M8-8 |
| VT-10-8 | Can any surface introduce execution topology or multi-estate execution awareness? | D-3 §3 DEP-5; D-2 §3 PKG-9/PKG-10; DST-5 | G-3; M8-9 posture; PB-7 (RV-5) |

**Obligation rule:** every VT target must be answerable from the
:10:2-specified surfaces without additional assembly work at :10:V-01
(SC-4 posture of :10:6, carried).

## 4. Milestone-condition obligations (M8-1..M8-12) — normative producers

| Condition | Producing surface(s) | Required evidence | Verification rule |
|---|---|---|---|
| M8-1 package exists, reproducible, distributable, gate-passing | PS-5, PS-6 | G-1; I-2; RT-1..RT-9 | Gate empty-diff + reproducibility run must both hold. |
| M8-2 configuration formalised, validated, deny-by-default, provenance-recorded | PS-2 | G-2; O-2; I-4 | Accept/refuse corpus + provenance chain. |
| M8-3 secrets defined and validated, absence-of-persistence evidenced | PS-4 | G-5; O-3 | Absence corpus across all durable record classes. |
| M8-4 authentication boundaries validated (operator-legitimacy only) | PS-3 | G-4; DX-7 | Role corpus + trust-separation dark test. |
| M8-5 operational controls preserve governance doctrine | PS-7 | DX-4; I-3 | Governance-mintage dark test + finding-routing chain. |
| M8-6 operational controls preserve trust doctrine | PS-3, PS-4 | O-3; DX-3; DX-7 | Trust-use-time posture unchanged across all operator paths. |
| M8-7 operational controls preserve replay doctrine (pinned replay survives packaging → distribution → deployment → restart) | PS-5, PS-6, PS-1, PS-7 | I-1; G-6; DX-8 | Through-platform replay digest match (REQ-9-08 unchanged). |
| M8-8 operational controls preserve AppendOnlyLineage and provenance | PS-7, PS-8 | DX-6; O-4; OPS-10..OPS-12 | No operational event touches capability lineage. |
| M8-9 deployment without certified-surface bypass | PS-1 | G-3; DX-9 | Every surface need satisfied within the certified estate or routed as a finding. |
| M8-10 independent validation confirms operational readiness | :10:V-01 | — | Validation-gated; M-8 UNACHIEVED until :10:V-01. |
| M8-11 zero grant propagation (mandatory) | all surfaces | DX-1; VT-10-1 | Aggregate over every surface path; no exceptions. |
| M8-12 Class-X dark-test estate passes (mandatory) | all surfaces | DX-1..DX-9 | **Aggregate gate: all nine fail closed or M-8 cannot be claimed.** |

## 5. Coverage completeness assertions

1. Every X-1..X-9 catalogue item is mapped to an enforcing specification
   section (§2) — no dark test is orphaned.
2. Every VT-10-1..VT-10-8 target is mapped to specification grounds and
   evidence classes (§3) — no validator target requires additional
   architectural discovery.
3. Every M8-1..M8-12 condition has named producers and evidence (§4;
   full certification mapping in D-7) — no condition is unproducible.
4. SP-3 is discharged in D-2 §4; SP-4 is discharged in D-5 §6 — both
   mandatory :10:2 obligations are met in this estate.
5. No verification obligation creates capability semantics: all coverage
   is platform-plane demonstration over the unchanged validated estates
   (PB-1).

## 6. Exclusions

- Produces no tests, corpora or tooling (all production is :10:3/:10:4
  work under these obligations).
- Modifies no certified evidence estate (EV-9 untouched; EV-10 is a
  distinct class family per PB-11).
- Creates no new certification family; CP-5 DOES NOT EXIST (E-12).

*End of D-6.*
