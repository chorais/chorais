# ECOS-F:8:V-01 D-5 — Certification Challenge Log

> Work unit: **ECOS-F:8:V-01** — Independent Validation
> (AUTHORITY-ECOS-F-8-V-01-COMMISSION-01 §4 D-5; acceptance criteria
> **AC-V01-4**, and the challenge half of **AC-V01-1/AC-V01-2**).
> Date: 2026-11-27.
> Status: **COMPLETE — 29 challenges logged: 0 BLOCKER · 8 MAJOR ·
> 8 MINOR · 13 OBSERVATION.**
>
> **VALIDATION RECORD** — this log aggregates every challenge raised by
> the independent validation reviews (D-2, D-3, D-4) plus the
> integrative validation performed for D-1/D-6. It creates no
> implementation, no evidence and no doctrine; it modifies nothing
> (commission §6). Findings route through established review
> mechanisms for Authority disposition — nothing here is
> self-resolved, and no certification is conferred by this log.

---

## 1. Purpose

Commission §4 D-5 requires a completed Certification Challenge Log.
This log consolidates all validator challenges raised during ECOS-F:8:V-01,
maps each to its source review and affected accepted record, assigns a
severity and a disposition class (RECOMMENDED corrective action /
DEFER TO AUTHORITY / NOT REQUIRED / INFORMATIONAL), and answers the
commission's challenge-facing questions (**VQ-7** blocker-level
findings, **VQ-8** the four :8:9 execution observations, **VQ-9** ΔR-8).

## 2. Method

Challenges were raised independently within three validation reviews
(D-2 repository truth; D-3 replay; D-4 boundary), each instructed to
challenge rather than confirm, plus integrative cross-review of the
accepted :8:0..:8:10 record chain. Each challenge is reproduced here
with its source, the accepted record it touches, and a disposition.
The unifying rule applied: **a challenge is BLOCKER only if an
accepted certification claim is false in a way that voids a milestone
or a fail-closed guarantee; MAJOR if an accepted record materially
overstates realised enforcement or evidence and requires Authority
disposition; MINOR if a record correction; OBSERVATION if accuracy or
scope note.**

## 3. The challenge log

Severity counts: **BLOCKER 0 · MAJOR 8 · MINOR 8 · OBSERVATION 13.**

### 3.1 From D-2 Repository Truth Assessment (8 challenges)

| ID | Sev | Challenge | Touched record | Disposition |
|---|---|---|---|---|
| VL-1 (D2-CH-1) | MINOR | ΔR-5 states an "18-field digest-input surface"; `canonicalDigestInput` has **17** fields (`admission.go` L309–327) | :8:9 CR-9 register ΔR-5 | Record correction; RECOMMENDED |
| VL-2 (D2-CH-2) | MINOR | ΔR-8 provenance attributes the "12 fixtures" figure to "the commission brief"; the :8:9 commission act contains no fixture count — only :8:9 D-1 §3 carries it | :8:9 CR-9 register ΔR-8 | Record correction; RECOMMENDED; feeds VQ-7 |
| VL-3 (D2-CH-3) | MINOR | Replay P-1 check (`replay.go` L105–110) is stricter than the recorded posture (provenance-or-digest pinning per ΔR-7/INV-8-21) — fail-closed, but the record and code diverge | :8:9 D-5 §4 | Record correction or code alignment; RECOMMENDED |
| VL-4 (D2-CH-4) | OBS | :8:10 D-3 §5 documents `-evidence-out /tmp/d3-ev1.yaml`; the flag names a directory that receives `evidence-package.yaml` | :8:10 D-3 §5 | Accuracy note; NOT REQUIRED |
| VL-5 (D2-CH-5) | OBS | ΔR-8 13-vs-12 independently re-confirmed: **13 fixture files + 13 index rows, 13 governing**; stale "12" remains in :8:9 D-1 §3 | :8:9 D-1 §3 | Stale record; RECOMMENDED correction |
| VL-6 (D2-CH-6) | OBS | CP-5 text estate clean; one coincidental binary byte-pattern in `./restartcheck` is not a CP-5 | — | INFORMATIONAL |
| VL-7 (D2-CH-7) | OBS | EB-4 builder guard (`evidence.go` L270–274) contains a dead defensive branch; fail-closed preserved | :8:9 D-8 | Accuracy note; NOT REQUIRED |
| VL-8 (D2-CH-8) | MINOR | :8:10 D-1 §2 states 2,743 implementation lines; verified **2,752** — matching D-1 §4's own inventory | :8:10 D-1 §2 | Record correction; RECOMMENDED |

### 3.2 From D-3 Replay Validation Review (11 challenges)

| ID | Sev | Challenge | Touched record | Disposition |
|---|---|---|---|---|
| VL-9 (D3-CH-1) | **MAJOR** | **RP-4 fail-open when the resolver is nil** — replay with a nil resolver skips re-resolution; fail-closed holds only under caller discipline (the caller-supplies-resolver observation, now quantified as an API-boundary gap) | :8:9 D-5 §4; :8:5 RP-4; DP-5-1 | Corrective action RECOMMENDED (or explicit Authority acceptance of the caller-discipline posture); feeds VQ-8 obs 3 |
| VL-10 (D3-CH-2) | **MAJOR** | Canonical input digests are **presence-checked only, never verified against pins** during P-1..P-3 — a carried digest mismatch surfaces only at the P-4 comparison | :8:5 D-2 identity model; :8:9 D-5 | Corrective action RECOMMENDED; affects the replay-identity narrative |
| VL-11 (D3-CH-3) | **MAJOR** | **E-5 never varies a provider** — the "rides" are carriage-vs-re-execution on one filesystem provider, not provider variance; provider-independence evidence is weaker than the accepted narrative | :8:9 D-8 E-5; :8:10 D-3 §3 E-5 | DEFER TO AUTHORITY (accept scope or commission variance evidence); affects M6-9 evidence grade |
| VL-12 (D3-CH-4) | **MAJOR** | **P-4 comparison is self-referential** (`reproduced := a` in the realised path); four-surface byte identity is witnessed only under caller-supplied discipline | :8:9 D-5 §4; :8:10 D-3 §3 E-1 | Corrective action RECOMMENDED (compare independent reconstruction, not the original) |
| VL-13 (D3-CH-5) | MINOR | P-1 floor check is a subset of :8:5 D-1 §6 P-1: PR-2/PR-4/PR-5 unchecked at replay | :8:5 D-1 §6; :8:9 D-5 §4 | Corrective action RECOMMENDED; feeds VQ-8 obs 2 |
| VL-14 (D3-CH-6) | MINOR | E-4 failure paths are **declared, not executed** in the CLI corpus (2 of 5 paths exercised in-test); :8:10 D-3's test citation for E-4 is inaccurate | :8:9 D-8; :8:10 D-3 §3 E-4 | Record correction + evidence-scope note; RECOMMENDED |
| VL-15 (D3-CH-7) | MINOR | FM-3 has no direct named test (structural-only coverage) | :8:9 D-5; understanding_test.go | Test gap; RECOMMENDED |
| VL-16 (D3-CH-8) | MINOR | Assertion-stamping builders; hardcoded `pinned_revision: 14`; E-2 not coupled to the replay loop's own resolutions | :8:9 D-8 | Evidence-quality note; RECOMMENDED |
| VL-17 (D3-CH-9) | OBS | `ReplayPins` surface vs DP-5-2-a "PR-3/PR-4" phrasing divergence | DP-5-2-a | DEFER TO AUTHORITY (labelling) |
| VL-18 (D3-CH-10) | OBS | D-3 replay inputs caller-supplied vs "reconstructed in the replay context" — consistent with :8:7 doctrine | :8:7 D-1 | NOT REQUIRED |
| VL-19 (D3-CH-11) | OBS | FF-10 carried as detail text within the FM-4 wrapper | :8:9 D-5 | NOT REQUIRED |

### 3.3 From D-4 Boundary Validation Review (10 challenges)

| ID | Sev | Challenge | Touched record | Disposition |
|---|---|---|---|---|
| VL-20 (D4-CH-1) | **MAJOR** | **Six of eight IX refusal constants + `TrustCrossingRefused` are never returned at runtime**; only BV-6 and BV-11 carry boundary identifiers on real failures; EB `*_refusal_present` observations are tautological constant-embeddings — the typed-refusal narrative overstates realised enforcement | :8:9 D-6; :8:10 D-4 §4; :8:6 IX-1..IX-8 | Authority disposition REQUIRED before boundary claims are relied on at closure (corrective wiring or narrative correction) |
| VL-21 (D4-CH-2) | **MAJOR** | Must-not-travel/absence scans are **key-vocabulary-only**: trust content or Engram machinery in **values** under innocuous keys evades BV-1/BV-5/BV-9/BV-12; limitation unrecorded in the accepted realisation record | :8:9 D-6; :8:6 D-6; INV-8-26..29 | Authority disposition REQUIRED (whole-value scanning or recorded limitation) |
| VL-22 (D4-CH-3) | **MAJOR** | Read-only realisation is **shallow**: `ObserveProvenance`'s view and the consumed artefact alias nested maps; a consumer can mutate the admitted record in memory; tests assert top-level fields only | :8:9 D-6; :8:6 D-4; IP-3 | Authority disposition REQUIRED (deep-copy or recorded limitation) |
| VL-23 (D4-CH-4) | **MAJOR** | **EB-3/EB-7/EB-8 are unconditional constant builders that observe nothing**; ":8:10 D-4 nothing is hand-authored" overstates; EB-3 does not witness the genuine consumption event :8:6 D-7 §5 requires | :8:10 D-4; :8:9 D-8; :8:6 D-7 §5 | Authority disposition REQUIRED (behavioural wiring or evidence-narrative correction) |
| VL-24 (D4-CH-5) | MINOR | EC-1..EC-4 are untyped `errors.New`, not typed conditions | :8:9 D-6; :8:6 D-6 §5 | Corrective action RECOMMENDED |
| VL-25 (D4-CH-6) | MINOR | No enforced route to CR-3: `Escalate` has zero runtime callers; routing is caller-opt-in with no ambiguity/EC-3 detector | :8:9 D-6; :8:6 D-6 | Corrective action RECOMMENDED |
| VL-26 (D4-CH-7) | OBS | No genesis record admittable (zero-lineage floor) — noted for accuracy | :8:4 CR-5 | NOT REQUIRED |
| VL-27 (D4-CH-8) | OBS | FA-ENGRAM typed-target asymmetry | :8:1 D-2 | NOT REQUIRED |
| VL-28 (D4-CH-9) | OBS | EB-4/E-1 trust caller-supplied `ReplayReport` | :8:9 D-8 | NOT REQUIRED (see VL-9/VL-12) |
| VL-29 (D4-CH-10) | OBS | Layer-A gate passes the class's `Authority` through by scope (string, not the StructuredRecord claim surface) — mechanically verified, recorded for accuracy | :8:9 D-3 | NOT REQUIRED |

## 4. Commission challenge questions

### VQ-7 — Do any blocker-level findings exist?

**NO.** No BLOCKER-severity challenge was raised by any validator. The
core claims survive execution: no executable prohibited crossing
(D-4), replay reproduces production without reproducing trust (D-3),
the live demonstration, byte-identity and SHA-256 anchors reproduce
exactly (D-2), zero broken citations, 40/40 tests on fresh cache,
regeneration gate PASS at Revision 14. However, **8 MAJOR challenges
(VL-9..VL-12, VL-20..VL-23) materially qualify the accepted
certification narratives** and require Authority disposition through
established review mechanisms before the affected claims are relied on
at tranche closure. This distinction — claims hold at executed-
behaviour grade, narratives overstate in eight identified respects —
is the load-bearing finding of this validation and is carried into D-6.

### VQ-8 — Do the four :8:9 execution observations require corrective action?

| Observation | Independent disposition (D-3 §5) |
|---|---|
| 1. Revision-14 conformance is structural (seam construction pinning) rather than asserted per call | **CORRECT — NOT REQUIRED.** Construction refusal (`seam.go` L190–193) plus immutable seam is the stronger posture. |
| 2. Replay P-1 floor check reuses the observability-floor check | **CONFIRMED as described — corrective action RECOMMENDED** (VL-13: PR-2/PR-4/PR-5 subset gap vs :8:5 D-1 §6). |
| 3. Replay re-resolution occurs only when a resolver is supplied | **CONFIRMED as described — corrective action RECOMMENDED** (VL-9: nil-resolver path is fail-open w.r.t. RP-4). |
| 4. FF-10 trust refusal at the replay use point classifies as FM-4 | **CONFIRMED CORRECT — NOT REQUIRED** (definite answer, as the observation requested: trust-layer ownership and exactly-once semantics preserved, fail-closed demonstrated, no better alternative class exists; VL-19 records the detail-text note). |

### VQ-9 — Does ΔR-8 affect certification conclusions?

**NO** (D-2 §6). The discrepancy is a stale sibling-record count only
(:8:9 D-1 §3 "12" vs the verified and governing **13** fixture files +
13 index rows); no accepted claim depends on "12"; the 13-item
evidence corpus (E-1..E-5 + EB-1..EB-8) is distinct by design.
VL-2/VL-5 record the provenance and stale-record corrections.

## 5. Routing

Per commission §6, all findings route through established review
mechanisms: the 8 MAJOR challenges are presented to the Authority for
disposition (corrective activity, explicit acceptance of the recorded
posture, or narrative correction) — none is self-resolved here. The
MINOR/OBSERVATION challenges are record-accuracy items available for
any subsequent correction activity. No new doctrine is created by
this log; no pause is lifted; no closure action is taken.

## 6. Non-claims

- **No certification is conferred** by this log or by any V-01
  deliverable; determination authority rests with D-6 and the
  Authority.
- The challenge severities are validator assessments for Authority
  disposition, not programme determinations.
- No implementation, evidence or doctrine was modified during
  validation (all verification read-only or /tmp outputs only).

*End of D-5.*
