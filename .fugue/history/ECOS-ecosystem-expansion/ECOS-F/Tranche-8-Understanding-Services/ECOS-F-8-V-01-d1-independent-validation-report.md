# ECOS-F:8:V-01 D-1 — Independent Validation Report

> Work unit: **ECOS-F:8:V-01** — Independent Validation
> (AUTHORITY-ECOS-F-8-V-01-COMMISSION-01 §4 D-1; acceptance criteria
> **AC-V01-1** and **AC-V01-2**). Date: 2026-11-27.
>
> **VALIDATION RECORD** — this report consolidates the independent
> assessment of the accepted Understanding Capability Extension
> certification package assembled under ECOS-F:8:10. It consumes the
> accepted :8:0..:8:10 estate without modifying it: no implementation,
> no doctrine, no evidence and no certification policy was changed;
> no standing pause was lifted; no closure activity was performed or
> opened (commission §6). Final certification and closure authority
> rest with the Authority; the thirteen standing pauses remain
> UNLIFTED.

---

## 1. Purpose

Commission §2 commissions ECOS-F:8:V-01 "to independently assess the
accepted Understanding Capability Extension certification package"
and determine "whether the accepted tranche claims survive independent
scrutiny." This report is the D-1 consolidation of that assessment:
it records the validation method, answers all nine validation
questions (VQ-1..VQ-9), indexes the deliverable estate D-1..D-6,
summarises the challenge outcome, and states the validator
recommendation carried in D-6.

## 2. Validation scope consumed

Per commission §2, validation consumed:

| Scope element | Source |
|---|---|
| Certification floor | CP4-C1..CP4-C8 (governing; **no CP-5** preserved) |
| Milestone estate | M6-1..M6-10 |
| Replay evidence | E-1..E-5 |
| Boundary evidence | EB-1..EB-8 |
| Tranche record chain | ECOS-F:8:0 .. ECOS-F:8:10 and all associated review/acceptance acts |
| Validator review targets | the four :8:9 execution observations (D-7 of :8:10) and ΔR-8 of the :8:9 CR-9 register |
| Repository truth | lattice `internal/understanding/`, `cmd/understanding`, `cmd/registergen`, `contracts/`, `docs/adr/` — consumed read-only; verified 2026-11-27 |

## 3. Validation method

Three independent validation reviews were executed, each instructed
to **challenge rather than confirm** the accepted record, and each
performed its verification read-only (or to `/tmp` outputs only):

1. **D-2 — Repository Truth Assessment** (VQ-1, VQ-2, VQ-6 repository
   dimension, VQ-9): citation spot-check of 40 load-bearing
   repository references; live six-stage artefact demonstration
   (ADMIT / INSPECT / RESOLVE / TRUST / REPLAY / USE); two-run
   evidence byte-identity; fresh-cache test suite; build and static
   analysis; regeneration gate; CP-5 text sweep; ΔR-8 recount.
2. **D-3 — Replay Validation Review** (VQ-3, VQ-8): obligation-by-
   obligation trace of RP-1..RP-6 and FM-1..FM-5 from accepted
   specification → realised code path → executed passing test; the
   four :8:9 execution observations each dispositioned.
3. **D-4 — Boundary Validation Review** (VQ-4): B-1..B-5, IP-1..IP-6,
   IX-1..IX-8 and BV-1..BV-12 traced through InteractionGate, coded
   refusal surfaces and EB builders, plus an adversarial sweep for
   executable prohibited crossings (Engram/lifecycle machinery,
   authority grant, trust persistence/propagation, Layer-A presence).

The three reviews were then consolidated integratively: D-5 unified
all 29 challenges (VL-1..VL-29) with severities and dispositions, and
D-6 issued the determination. No challenge was self-resolved; all
route through established review mechanisms for Authority
disposition.

## 4. Validation questions — determination table

| VQ | Question | Determination |
|---|---|---|
| VQ-1 | Do repository-truth references support certification claims? | **YES** — 40 citations spot-checked: 38 exact, 2 drifted-minor, **0 broken**; three minor record corrections (VL-1, VL-2, VL-8) alter no conclusion |
| VQ-2 | Do Understanding Artefacts perform as claimed? | **YES** — all six lifecycle stages reproduced exactly; two-run evidence byte-identity; SHA-256 `c853e692…df8a26` matches the accepted :8:9 anchor; 40/40 tests fresh-cache; build/vet clean |
| VQ-3 | Are replay obligations correctly implemented? | **YES, at executed-behaviour grade, with MAJOR qualifications** — every obligation maps to a real code path and (except FM-3, structural-only) a real passing test; VL-9..VL-12 routed for disposition |
| VQ-4 | Are boundary obligations correctly implemented? | **YES, at executed-behaviour grade, with MAJOR qualifications** — no executable prohibited crossing exists; the IX→BV map, IP classes, EC routing, trust statelessness and Layer-A absence verify as claimed; VL-20..VL-23 routed |
| VQ-5 | Does M-6 remain supported by evidence? | **YES, at accepted behavioural grade** — the :8:9 RF-10 eight-capability acceptance survives independent re-execution; MAJOR challenges qualify the evidence narrative without overturning any capability's demonstrated existence |
| VQ-6 | Do CP4-C1..CP4-C8 remain satisfied? | **YES** — regeneration gate PASS (empty diff); Revision 14 confirmed in `contracts/register.yaml` and `registryseam.RegisterRevision`; no CP-5 anywhere in the text estate |
| VQ-7 | Do any blocker-level findings exist? | **NO** — 0 BLOCKER · 8 MAJOR · 8 MINOR · 13 OBSERVATION (D-5) |
| VQ-8 | Do the four :8:9 execution observations require corrective action? | Obs 1 **NOT REQUIRED**; Obs 2 **RECOMMENDED** (VL-13); Obs 3 **RECOMMENDED** (VL-9); Obs 4 **CONFIRMED CORRECT — NOT REQUIRED** |
| VQ-9 | Does ΔR-8 affect certification conclusions? | **NO** — 13 fixture files + 13 index rows, 13 governing; stale "12" is a sibling-record correction (VL-2, VL-5) |

## 5. Deliverable index

| Deliverable | One-line summary |
|---|---|
| D-1 — Independent Validation Report | This consolidation: method, VQ table, challenge outcome, recommendation |
| D-2 — Repository Truth Assessment | 40-citation spot-check (0 broken), live six-stage demonstration, two-run byte-identity (SHA-256 match), 40/40 fresh-cache tests, regen gate PASS, no CP-5 |
| D-3 — Replay Validation Review | RP-1..RP-6 / FM-1..FM-5 verified at executed-behaviour grade; 4 MAJOR + 7 further challenges; the four :8:9 observations dispositioned |
| D-4 — Boundary Validation Review | B/IP/IX/BV surfaces verified at executed-behaviour grade; adversarial sweep clean; 4 MAJOR + 6 further challenges |
| D-5 — Certification Challenge Log | Unified VL-1..VL-29 with severities and dispositions; VQ-7/VQ-8/VQ-9 answered |
| D-6 — Validator Determination Package | **DETERMINATION: PASS WITH OBSERVATIONS**, with routing and closure-posture recommendation |

## 6. Challenge outcome summary

Full detail in D-5. Severity counts: **0 BLOCKER · 8 MAJOR ·
8 MINOR · 13 OBSERVATION.**

The eight MAJOR challenges routed for Authority disposition:

| ID | Challenge |
|---|---|
| VL-9 | Nil-resolver replay path is fail-open w.r.t. RP-4 (caller-supplies-resolver discipline not enforced at the API boundary) |
| VL-10 | Canonical input digests are presence-checked only, never verified against pins during P-1..P-3 |
| VL-11 | E-5 never varies a provider — carriage-vs-re-execution on one filesystem provider is not provider-variance evidence |
| VL-12 | P-4 comparison is self-referential (`reproduced := a`); byte identity witnessed only under caller-supplied discipline |
| VL-20 | 6 of 8 IX refusal constants and `TrustCrossingRefused` never returned at runtime; EB `*_refusal_present` observations tautological |
| VL-21 | Carriage-integrity scans match key vocabulary only; trust/Engram content in values evades BV-1/BV-5/BV-9/BV-12 |
| VL-22 | Read-only consumption is shallow (`ObserveProvenance` + consumed-artefact alias nested maps); in-memory mutation possible |
| VL-23 | EB-3/EB-7/EB-8 builders emit unconditional constants observing nothing |

**Not FAIL** because: no blocker-level finding exists (VQ-7) and every
fail-closed guarantee verified as claimed at the executed-behaviour
grade. **Not clean PASS** because: the eight MAJOR challenges
establish that several accepted-record narratives materially overstate
realised enforcement or evidence, and must be dispositioned (corrective
activity, explicit Authority acceptance, or narrative correction)
before the affected claims are relied on at closure.

## 7. Conclusions

| Criterion / condition | Disposition | Evidence |
|---|---|---|
| AC-V01-1 All certification claims independently examined | **PASS** | §3 method; D-2..D-4; M6-1..M6-10, E-1..E-5, EB-1..EB-8 and the CP4 floor each examined |
| AC-V01-2 All validator targets reviewed | **PASS** | the four :8:9 execution observations (D-3 §5) and ΔR-8 (D-2 §6) each dispositioned |
| AC-V01-3 Repository-truth verification performed | **PASS** | D-2 (build/vet/tests/gate/byte-identity/SHA-256/citations, 2026-11-27) |
| AC-V01-4 Challenge log completed | **PASS** | D-5 (29 challenges, severities, dispositions, routing) |
| AC-V01-5 Certification recommendation issued | **PASS** | D-6 §2–§5 (PASS WITH OBSERVATIONS) |
| SC-V01-1 A complete independent assessment exists | **MET** | D-1..D-6 in the tranche directory |
| SC-V01-2 Certification confidence is established | **MET** | qualified confidence: claims verified at executed-behaviour grade; 0 blockers; 8 MAJOR qualifications routed |
| SC-V01-3 The Authority possesses sufficient evidence to determine tranche closure readiness | **MET** | D-6 §5.3 — closure-review consideration supported once MAJOR challenges are dispositioned |

## 8. Non-claims

- **No certification is conferred** by this validation; final
  certification, milestone conferment and tranche closure remain
  Authority acts.
- **No implementation, doctrine, evidence or certification-policy
  modification** was performed; all verification was read-only or to
  `/tmp` outputs; the lattice repository is unmodified (regeneration
  gate: empty diff).
- **No standing pause was lifted** (thirteen pauses remain UNLIFTED);
  **no closure activity was performed or opened**; the successor
  (ECOS-F:8 Tranche Closure Review) remains Authority-directed and is
  PROPOSED — NOT OPENED.
- The register remains **Revision 14**; **no CP-5** exists;
  B-1..B-5 remain the sole canonical boundary identifiers
  (AUTHORITY-RC-8-6-1-DISPOSITION-01).
- The full-suite clean-cache PostgreSQL-dependent failure
  (`internal/query`, ECOS-F:2:3 AC29) is environmental and
  pre-existing; no claim is made about it beyond that recording.

*End of D-1.*
