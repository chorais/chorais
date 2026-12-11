# TI-D4 — Determinism Suite

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D4 (Determinism Suite)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable records the mandatory determinism suite (TI-7): every
assessment artefact of record — score, band, identity — is a pure function
of its declared inputs, with acceptable variance of none (TDI-D5).

## 2. Determinism Posture of the Implementation

`Assess` and every helper it calls are pure: no wall clock, no randomness,
no environment dependence, no provider interaction, no I/O. The identity
seed is the derivation revision, scope, axis and the sorted deduplicated
contributor set — ordering is structurally insignificant.

## 3. Determinism Evidence of Record

| Test | Posture proven |
|---|---|
| `TestTIT1IdentityDeterminism` | Same contributors, same digests, same revision → same identity, every execution. |
| `TestTIT2OrderingInvariance` | Contributor order randomly permuted → score, band and identity unchanged. |
| `TestBandMappingOfRecord` | The five-band taxonomy boundaries of record. |
| `TestAssessScoreFormulaOfRecord` | The score function of record across representative side postures. |
| `TestAssessSingleSideIsNotTension` | Fewer than two distinct sides → score 0 — agreement is not tension. |
| `TestAssessContributorDeduplication` | Duplicate contributions deduplicate deterministically. |
| `TestTIT8DerivationDeterminismAndReadOnly` | Two derivations over an unchanged CE-3 estate produce byte-identical signals and assessments; FA-RELATIONSHIP and FB-GOVERNANCE-RECORDS enumerations unchanged. |
| `TestTIT13MassContradictionEvent` | CE-8 scale (1000-relationship import + 50 negation escalations): deterministic scoring at mass-event scale, no runtime instability, every replay passing. |
| `TestTIT14EmptyEstateReadOnlySurfacing` | An empty estate derives zero signals and writes nothing — a disclosed absence, never a fabricated assessment. |
| `TestTensionDerivationRevisionPinned` | Synaptic `r1` pinned to primitive `DefaultPolicy().Revision` — revision participation is enforced, not assumed. |

The Synthesis-side battery extends determinism to carriage: TIT-16..19,
TIT-21 and TIT-22 prove the formation fingerprints (every chain-derived
digest of record) are byte-identical with and without tension carriage
under LOW, HIGH and CRITICAL bands.

## 4. Fixture Fidelity Note

The TIT-13 mass-event fixture was corrected during execution (disclosed,
not silently patched): the original fixture generator produced 325
reverse-direction claimKey collisions across its 1000 pairs — claimKey
compares participants as an unordered set, so reversed pairs are the same
claim. The corrected fixture enumerates 1000 distinct **unordered** pairs
(50 seeded assertions, triangular enumeration), preserving the CE-8
posture while making the deduplication semantics of the mass event
genuinely exercised.

## 5. Evidence

All determinism tests passing (TI-D7).
