# ECOS-F
# ACA-10 Execution Record — Resolution Failure Doctrine & AR-02 Authority Determination

## Status

Execution Record — Complete

**Authority act:** `ECOS-F-ACA-10-resolution-failure-doctrine-ar-02-authority-determination.md` (transcribed verbatim this session, prior to execution)
**Executed:** 2026-11-18
**Disposition coverage:** F-1 ✓ · F-2 ✓ · F-3 ✓ · F-4 ✓ · F-5 ✓ · D-1 ✓ · D-2 ✓ · D-3 ✓ · D-4 ✓ · D-5 ✓ · D-6 ✓ · D-7 ✓ · D-8 ✓ (recorded position; no act performed) · D-9 ✓ (review authorised; execution pending)
**Registry impact:** NONE (no tranche opened; no programme state change — R-2 discipline)

---

# 0. Input Basis

```text
Authority act:      ACA-10, transcribed verbatim to this records root
Prior state:        ACA-07 executed (corpus reconciled, addenda in place)
                    ACA-08 executed (estate ALIGNED WITH CONDITIONS;
                    AC-08-2 open — ADR-C11 / AR-02 live at Medium)
                    ACA-09 executed (AC-08-1, AC-08-3, AC-08-4, AC-08-5
                    discharged; AC-08-2 explicitly NOT DISCHARGED,
                    execution record §10)
                    Final Tranche A Readiness Assessment issued RC-1:
                    the Authority should issue the AR-02 scoping
                    statement
ACA-10 acts on:     RC-1 / AC-08-2 — the last open ACA-08 condition
Write scope:        3 ADR files under chorais/docs/adr/ + 2 PSU files
                    under ECOS-F/platform-decisions/ + the ACA-10
                    transcription + this record. No SU, IA, ontology,
                    foundations or ADR file beyond the three named
                    surfaces was modified by this act.
Method:             Addendum-only annotations. Zero body-text changes
                    to any annotated file. Normative doctrine outside
                    the authority granted by ACA-10 was not altered.
Direction:          Authority Direction received this session:
                    re-verify all referenced locators before
                    annotation; annotation-only reconciliation on the
                    identified ADR and PSU surfaces; produce this
                    execution record; confirm ADR-C11 / AR-02 /
                    AC-08-2 closure on completion.
```

---

# 1. Locator Re-Verification (Executed Before Annotation)

All locators cited by ACA-08 execution record §3 for ADR-C11 were re-verified against the current corpus before any annotation was applied:

| Surface | Cited locator | Verification | Result |
|---|---|---|---|
| `docs/adr/ADR-0126-discovery-model.md` | fail-closed doctrine, L621–647 | Failure behaviour block read at L618–638 (governance denial fail-closed L621; collection-scope denial L628; discovery-stage failure L635–637); monotonic constraint propagation L640–647 | **VERIFIED** |
| `docs/adr/ADR-0129-distributed-discovery-model.md` | Determination 5, L586–644 | `### Determination 5 — Distributed Visibility Enforcement` confirmed at L586; body read in full through L644 (Determination 6 begins L646) | **VERIFIED** |
| `docs/adr/ADR-0133-visibility-model.md` | L938–992 | `### Determination 9 — Failure Behaviour (CQ-09)` confirmed at L938–992, exactly as cited | **VERIFIED** |
| `PSU-006-persistence-runtime-registries-storage.md` | PSU-006.16–.18, L870–898 | PSU-006.16 at L870, .17 at L880, .18 at L892 | **VERIFIED** |
| `PSU-007-reference-resolution-knowledge-lifecycle.md` | PSU-007.15, L552–557 | PSU-007.15 at L552; "degradation over invalidation" at L556; Resolution Philosophy block L545–548 also consumed | **VERIFIED** |

No locator required correction. One supplementary locator consumed: PSU-007 resolution-degradation examples list (L561–573), cited in the PSU-007 annotation.

---

# 2. ADR-0126 — Discovery Model — ANNOTATED

**File:** `docs/adr/ADR-0126-discovery-model.md` (1430 → 1438 lines)
**Mutation:** New `### ACA-10 Scoping Annotation — Resolution Failure Doctrine Boundary` appended inside the existing `## Authority Reconciliation Annotations` section (established by ACA-09 D-9), after the ACA-09 D-9 provenance block. Contains:

```text
ACA-10 scoping annotation (D-4, D-5, D-6, D-7):
  fail-closed doctrine (Failure behaviour L618–638; constraint
    propagation L640–647) retains full authority unchanged
  discovery/visibility/governance = protection disciplines,
    fail closed (ACA-10 D-1, D-2, D-3)
  resolution = availability discipline, may degrade per policy
    (ACA-10 D-4), as expressed by PSU-006.16–.18 and PSU-007.15
  complementary planes, not contradiction (ACA-10 D-6)
  composition with discovery-stage failure semantics L635–637:
    degraded resolution outcomes remain explicitly identifiable
    (ACA-10 D-5) and never relax, widen or bypass fail-closed
    disciplines, never constitute discovery success
Provenance block
```

---

# 3. ADR-0129 — Distributed Discovery Model — ANNOTATED

**File:** `docs/adr/ADR-0129-distributed-discovery-model.md` (1356 → 1374 lines)
**Mutation:** New `## Authority Reconciliation Annotations` section appended at end of file (this ADR carried no prior reconciliation annotations). Contains:

```text
ACA-10 scoping annotation (D-4, D-5, D-6, D-7):
  Determination 5 (Distributed Visibility Enforcement, L586–644)
    and Determination 8 degrade-or-suspend failure semantics
    retain full authority unchanged
  the ACA-10 D-6 boundary recorded in full
  composition discipline: resolution degradation never widens
    visibility, weakens a filter, resurrects an artefact denied
    at any contributing node, converts unavailability into
    access, or constitutes discovery success — consistent with
    this ADR's prohibitions on silent visibility widening and
    filter weakening, and with "Unavailable ≠ Denied"
    (ADR-0133 Determination 9; ADR-0130)
Provenance block
```

---

# 4. ADR-0133 — Visibility Model — ANNOTATED

**File:** `docs/adr/ADR-0133-visibility-model.md` (1526 → 1538 lines)
**Mutation:** New `### ACA-10 Scoping Annotation — Resolution Failure Doctrine Boundary` appended inside the existing `## Authority Reconciliation Annotations` section (established by ACA-09 D-9), after the ACA-09 D-9 provenance block. Contains:

```text
ACA-10 scoping annotation (D-4, D-5, D-6, D-7):
  Determination 9 failure behaviour (L938–992) retains full
    authority unchanged
  visibility fails closed (ACA-10 D-2) — visibility uncertainty
    never grants access; authority and governance fail closed
    (D-1, D-3)
  resolution = availability discipline, may degrade per policy
    (ACA-10 D-4)
  composition: resolution degradation never constitutes or
    implies visibility admission — a degraded, stale or
    unresolved outcome is unavailable/unresolved, not visible,
    consistent with "Unavailable ≠ Denied" (Determination 9,
    L967–973); ACA-10 D-5 identifiability requirement lives on
    the availability (resolution) plane; this ADR's distinct
    unavailability recording is the enforcement-side complement
Provenance block
```

---

# 5. PSU-006 — Persistence, Runtime Registries And Storage — ANNOTATED

**File:** `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/PSU-006-persistence-runtime-registries-storage.md` (1016 → 1036 lines)
**Mutation:** New `# Authority Reconciliation Annotations` section appended at end of file. Contains:

```text
ACA-10 scoping annotation (D-4, D-5, D-6, D-7):
  PSU-006.16–.18 (L870–898) recorded as the expression of the
    availability-plane degradation posture
  resolution MAY degrade according to policy (ACA-10 D-4);
    PSU-006.16–.18 with PSU-007.15 affirmed by the act
  fail-closed side is a distinct protection plane (D-1, D-2,
    D-3); complementary, not contradictory (D-6)
  resolution degradation never grants visibility, access or
    governance approval, never relaxes a fail-closed discipline
  ACA-10 D-5 degradation-identifiability metadata requirement
    (Partial / Fallback / Incomplete / Unresolved / Stale)
Provenance block
```

Note: this is the first PSU mutation by an ACA execution pass (ACA-09's write scope was ADRs only). It is authorised by the ACA-10 Authority Direction received this session, which explicitly names "the identified ADR and PSU surfaces" — the same two PSUs the ACA-08 register cited as the degradation side of ADR-C11.

---

# 6. PSU-007 — Reference Resolution And Knowledge Lifecycle — ANNOTATED

**File:** `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/PSU-007-reference-resolution-knowledge-lifecycle.md` (852 → 872 lines)
**Mutation:** New `# Authority Reconciliation Annotations` section appended at end of file. Contains:

```text
ACA-10 scoping annotation (D-4, D-5, D-6, D-7):
  Resolution Philosophy (L545–548) and PSU-007.15 (L552–557)
    recorded as the expression of the availability-plane
    degradation posture
  resolution MAY degrade according to policy (ACA-10 D-4);
    Resolution Philosophy and PSU-007.15 with PSU-006.16–.18
    affirmed by the act
  fail-closed side is a distinct protection plane; complementary,
    not contradictory (D-6)
  resolution degradation never grants visibility, access or
    governance approval
  ACA-10 D-5 identifiability requirement composed with this
    PSU's own degradation-example enumeration (L561–573:
    Unavailable, Retired, Archived, Federation Failures,
    Temporary Resolution Failures)
Provenance block
```

---

# 7. D-7 — Condition Closure Map

| Item | Prior state | Post-execution state |
|---|---|---|
| **ADR-C11** (ACA-08 execution record §3) | LIVE — Medium — "Authority Determination — scoping statement" required | **CLOSED.** The scoping statement was issued by ACA-10 (D-4, D-5, D-6) and annotated onto all five surfaces it named. |
| **AR-02** (prior finding; `part1-authority-report.md` Part A) | LIVE — discovery degradation behaviour vs PSU degradation postures | **CLOSED.** Resolved as a doctrinal boundary, not a contradiction: discovery/visibility authorisation fails closed; reference-resolution may degrade per PSUs (ACA-10 D-6). |
| **AC-08-2** (ACA-08 condition; ACA-09 execution record §10 "NOT DISCHARGED") | OPEN — last open ACA-08 condition | **DISCHARGED / CLOSED** by ACA-10 D-7. |

Closure is executed by annotation record only; no register file was mutated (R-2 discipline — no tranche registry impact).

---

# 8. D-8 — Tranche A Readiness Position — RECORDED, NOT ACTED

ACA-10 D-8 determines that no remaining architecture condition prevents commencement of Tranche A activities authorised by ACA-07. This execution record records that determination; it performs no readiness act itself. Remaining concerns are implementation, technology, operational or future-tranche concerns, per D-8's clarification.

Cross-reference: the Final Tranche A Readiness Assessment (`ECOS-F-ACA-09-final-tranche-a-readiness-assessment.md`) recorded RC-1 — issue the AR-02 scoping statement before Tranche A opens (cleanest) or as a named build-time condition. ACA-10's issuance and execution discharges RC-1 via the cleanest path.

---

# 9. D-9 — Final Readiness Review — AUTHORISED, PENDING

ACA-10 D-9 authorises a final readiness review following execution of ACA-09, ACA-10 and all associated reconciliation work, concluding Ready / Ready With Conditions / Not Ready, verifying no unresolved doctrinal conflicts, reconciliation actions, ownership conflicts or architecture conditions remain.

Per the ACA-09 precedent, this review is a separate review document, not part of this execution record. Inputs it must verify include: the ACA-10 annotations on the five surfaces (this record §§2–6); AC-08-2 / ADR-C11 / AR-02 closure (§7); the standing tracked items already registered (ADR-0140 F-4 Canonical Contract Register, G-3 crosswalk acceptance, D2-5 flags, future-tranche G1/G2/G4a/G4b items).

---

# 10. Non-Goals Honoured

```text
- No normative doctrine altered outside ACA-10's authority: all
  five mutations are append-only annotations; zero body-text
  changes (verified per file by targeted re-read after edit).
- No SU, IA, ontology or foundations file modified.
- No ADR modified beyond the three surfaces ACA-08 named for
  ADR-C11.
- No tranche opened; no programme state mutated (R-2).
- No new concerns registered; no future-concern-register change.
- The ACA-10 transcription itself is unaltered from the supplied
  determination text; the transcription note carries only
  verified cross-references.
```

---

# Provenance

```text
Executed:       2026-11-18
Authority:      ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02
                Authority Determination), D-4, D-5, D-6, D-7
Direction:      Authority Direction received this session — re-verify
                locators first; annotation-only reconciliation on the
                identified ADR and PSU surfaces; produce this record;
                confirm ADR-C11 / AR-02 / AC-08-2 closure
Review basis:   ACA-08 execution record §3 (ADR-C11), §8 (O7),
                §11 (AC10 closure recommendation AC-08-2);
                ACA-09 execution record §10 (AC-08-2 NOT DISCHARGED);
                ECOS-F-ACA-09-final-tranche-a-readiness-assessment.md
                (RC-1)
Mutation type:  Addendum annotations only; zero body-text changes
                across all annotated files
```
