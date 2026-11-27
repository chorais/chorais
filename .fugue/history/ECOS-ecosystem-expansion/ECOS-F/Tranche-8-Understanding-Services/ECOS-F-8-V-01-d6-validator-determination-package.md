# ECOS-F:8:V-01 D-6 — Validator Determination Package

> Work unit: **ECOS-F:8:V-01** — Independent Validation
> (AUTHORITY-ECOS-F-8-V-01-COMMISSION-01 §4 D-6; acceptance criteria
> **AC-V01-5**, and the determination half of **AC-V01-1..4**).
> Date: 2026-11-27.
>
> ## VALIDATOR DETERMINATION: **PASS WITH OBSERVATIONS**
>
> **RECOMMENDATION:** ECOS-F:8 is fit to proceed toward tranche-closure
> consideration ONLY AFTER the eight MAJOR challenges (VL-9..VL-12,
> VL-20..VL-23) are dispositioned by the Authority through established
> review mechanisms. No blocker-level finding exists; the accepted
> claims survive independent scrutiny at executed-behaviour grade; but
> eight accepted-record narratives materially overstate realised
> enforcement or evidence and must be dispositioned (corrective
> activity, explicit Authority acceptance, or narrative correction)
> before the affected claims are relied on at closure.
>
> **VALIDATION RECORD** — determination issued under the commission's
> D-6 obligation. This package creates no implementation, no evidence
> and no doctrine; it modifies nothing (commission §6). Final
> certification and closure authority rest with the Authority; the
> thirteen standing pauses remain UNLIFTED.

---

## 1. Purpose

Commission §4 D-6 requires the Validator Determination Package,
including a PASS / PASS WITH OBSERVATIONS / FAIL recommendation. This
package issues that determination on the basis of D-1..D-5, answers
VQ-1..VQ-9 in determination form, and states what the Authority now
possesses for the tranche-closure-readiness decision (SC-V01-3).

## 2. Determination basis

| Source | Contribution to the determination |
|---|---|
| D-2 Repository Truth Assessment | VQ-1 **YES** (40 citations spot-checked: 38 exact, 2 drifted-minor, 0 broken); VQ-2 **YES** (live demonstration reproduced exactly — ADMIT/INSPECT/RESOLVE/TRUST/REPLAY/USE; two-run byte-identity; SHA-256 matches the accepted anchor; 40/40 tests fresh cache; build/vet clean); VQ-6 repository dimension satisfied (regen gate PASS; Revision 14 in register and seam; no CP-5); VQ-9 **NO effect** |
| D-3 Replay Validation Review | VQ-3 **YES at executed-behaviour grade** — every accepted replay obligation maps to a real code path and (except FM-3, structural-only) a real passing test; verdict-free reporting and RP-6 confirmed; **four MAJOR gaps** (VL-9 nil-resolver fail-open, VL-10 digests presence-checked only, VL-11 E-5 provider variance absent, VL-12 P-4 self-referential comparison); VQ-8 dispositions per D-3 §5 |
| D-4 Boundary Validation Review | VQ-4 **YES at executed-behaviour grade** — no prohibited crossing is executable; IX→BV map, BV surfaces, IP classes, EC routing, trust statelessness, Layer-A absence all verify as claimed; **four MAJOR narrative/evidence overstatements** (VL-20 dormant refusal constants/tautological EB observations, VL-21 key-only scans value-evasion, VL-22 shallow read-only aliasing, VL-23 unconditional EB-3/EB-7/EB-8 builders) |
| D-5 Certification Challenge Log | VQ-7 **NO blocker-level findings** — 0 BLOCKER · 8 MAJOR · 8 MINOR · 13 OBSERVATION, all routed for Authority disposition |

## 3. VQ determination table

| VQ | Question | Determination |
|---|---|---|
| VQ-1 | Do repository-truth references support certification claims? | **YES** — zero broken citations; three minor record corrections (VL-1, VL-2, VL-8) alter no conclusion |
| VQ-2 | Do Understanding Artefacts perform as claimed? | **YES** — all six lifecycle stages reproduce exactly; evidence byte-identity and SHA-256 match the accepted record; 40/40 tests on fresh cache |
| VQ-3 | Are replay obligations correctly implemented? | **YES, with MAJOR qualifications** — obligations implemented and tested; VL-9..VL-12 require disposition |
| VQ-4 | Are boundary obligations correctly implemented? | **YES, with MAJOR qualifications** — no executable prohibited crossing; VL-20..VL-23 require disposition |
| VQ-5 | Does M-6 remain supported by evidence? | **YES, at accepted behavioural grade** — the :8:9 RF-10 eight-capability acceptance survives independent re-execution; the MAJOR challenges qualify the evidence narrative (notably VL-11, VL-23) without overturning any capability's demonstrated existence |
| VQ-6 | Do CP4-C1..CP4-C8 remain satisfied? | **YES** — regeneration gate PASS (empty diff); Revision 14 confirmed in `contracts/register.yaml` and `registryseam.RegisterRevision`; no CP-5 anywhere in the text estate; the floor remains intact beneath the extension |
| VQ-7 | Do any blocker-level findings exist? | **NO** — 0 BLOCKER; 8 MAJOR require disposition |
| VQ-8 | Do the four :8:9 execution observations require corrective action? | Obs 1 **NOT REQUIRED**; Obs 2 **RECOMMENDED** (VL-13); Obs 3 **RECOMMENDED** (VL-9); Obs 4 **CONFIRMED CORRECT — NOT REQUIRED** (definite answer given) |
| VQ-9 | Does ΔR-8 affect certification conclusions? | **NO** — stale sibling-record count; 13 governing; VL-2/VL-5 record corrections |

## 4. Why PASS WITH OBSERVATIONS (not PASS, not FAIL)

- **Not FAIL:** no blocker-level finding exists (VQ-7). Every
  fail-closed guarantee verified as claimed at the executed-behaviour
  grade: no executable prohibited crossing (D-4 adversarial sweep),
  typed fail-closed replay handling (D-3 test verification), trust
  never persisted/propagated, CR-5 lineage append-only, regeneration
  gate PASS, Revision 14 intact. The milestone estate M6-1..M6-10 and
  the CP4 floor (VQ-5, VQ-6) remain supported by evidence.
- **Not clean PASS:** eight MAJOR challenges establish that several
  accepted-record narratives materially overstate realised enforcement
  or evidence — notably: the typed-refusal narrative (VL-20), whole-
  value carriage integrity (VL-21), deep read-only consumption
  (VL-22), the fully-behavioural EB corpus claim (VL-23), replay
  resolution and digest-verification boundaries (VL-9, VL-10), the
  P-4 comparison surface (VL-12), and provider-variance evidence
  (VL-11). Under the commission's standard — "whether the accepted
  tranche claims survive independent scrutiny" — these survive **with
  material observations**, not unqualified.
- The observations do not void any milestone; they define the
  conditions under which the estate may be relied on at closure.

## 5. Recommendation

1. **Determination: PASS WITH OBSERVATIONS.**
2. **Routing:** the eight MAJOR challenges (VL-9..VL-12, VL-20..VL-23)
   are routed to the Authority for disposition through established
   review mechanisms — per challenge: corrective activity (VL-9, VL-10,
   VL-12, VL-13, VL-20, VL-21, VL-22, VL-23 candidates), explicit
   Authority acceptance of the recorded posture, or accepted-record
   narrative correction (VL-11 at minimum requires an Authority
   scope decision). None is self-resolved by this validation.
3. **Closure posture:** the Authority possesses sufficient evidence to
   determine tranche closure readiness (SC-V01-3): the determination
   supports proceeding toward **ECOS-F:8 Tranche Closure Review**
   consideration once the MAJOR challenges are dispositioned. This
   validation does not perform or open any closure activity.
4. **Record corrections:** the eight MINOR challenges (VL-1, VL-2,
   VL-3, VL-8, VL-13, VL-14, VL-15, VL-16, VL-24, VL-25 — of which
   the pure record-correction subset is VL-1, VL-2, VL-5, VL-8,
   VL-14) are available to any subsequent correction activity; they
   alter no certification conclusion.

## 6. Acceptance criteria disposition

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-V01-1 All certification claims independently examined | **PASS** | D-1 §3 (M6-1..M6-10, E-1..E-5, EB-1..EB-8, CP4 floor each examined); D-2..D-4 |
| AC-V01-2 All validator targets reviewed | **PASS** | D-3 §5 (the four :8:9 observations, each dispositioned); D-2 §6 (ΔR-8); D-5 §3 |
| AC-V01-3 Repository-truth verification performed | **PASS** | D-2 (build/vet/tests/gate/byte-identity/SHA-256/citation spot-check, 2026-11-27) |
| AC-V01-4 Challenge log completed | **PASS** | D-5 (29 challenges, severities, dispositions, routing) |
| AC-V01-5 Certification recommendation issued | **PASS** | §2–§5 of this package (PASS WITH OBSERVATIONS) |

## 7. Success conditions

| Condition | Disposition |
|---|---|
| SC-V01-1 A complete independent assessment exists | **MET** — D-1..D-5 + this package |
| SC-V01-2 Certification confidence is established | **MET** — qualified confidence: claims verified at executed-behaviour grade, 0 blockers, 8 MAJOR qualifications routed |
| SC-V01-3 The Authority possesses sufficient evidence to determine tranche closure readiness | **MET** — §5.3 |

## 8. Non-claims

- **No certification is conferred** by this determination; final
  certification, milestone conferment and tranche closure remain
  Authority acts.
- **No implementation, doctrine, evidence or certification-policy
  modification** was performed (commission §6; all verification
  read-only or /tmp outputs only).
- **No pause was lifted** (thirteen standing pauses remain UNLIFTED);
  **no closure activity was performed or opened**; the successor
  (Tranche Closure Review) remains Authority-directed and PROPOSED —
  NOT OPENED.

*End of D-6.*
