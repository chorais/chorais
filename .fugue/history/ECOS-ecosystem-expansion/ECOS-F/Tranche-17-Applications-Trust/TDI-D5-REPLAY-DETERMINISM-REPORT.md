# TDI-D5 — Tension Replay and Determinism Report

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D5 (Replay and Determinism)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable defines the replay obligations for the Tension primitive
under the ratified doctrine: assessments must be **deterministic,
replayable and reconstructable**, with **Equivalent Inputs → Equivalent
Outputs** as the governing principle (ADR-0160 §8). It enumerates the
deterministic inputs, identifies acceptable variance (none, in score),
and defines the replay tiers.

## 2. The Determinism Obligation

**Rule TID-DET-1.** For any (scope, axis, contributor set, derivation
revision), the function

```
Assess(signal, policy) → (TensionScore, TensionBand)
```

must return the identical score (and therefore the identical band) on
every evaluation, on every host, at any time.

Structural enforcement (per TDI-D2 §3):

- The scoring path (`assessment.go`) and weight functions (`derive.go`)
  are pure: no store access, no wall-clock, no randomness, no provider
  calls, no environment reads.
- All thresholds and weights are policy constants carried by
  `DerivationRevision` — the same discipline the runtime already applies
  to governance policy constants of record (`AcceptanceFloor`,
  `ReversalDelta`, `ExactDuplicateDelta` in `internal/synaptic/synaptic.go:84–86`,
  `PolicyOfRecord` in graph.go).

### Deterministic inputs (complete enumeration)

| Input | Source | Participates in identity? |
|---|---|---|
| Scope | Signal | Yes |
| Axis | Signal | Yes |
| Contributor record references | Signal (RecordType, RecordID) | Yes |
| Contributor state digests | Signal (Digest) | Yes |
| Contributor sides and weights | Signal (Side, Weight) — weights are deterministic functions of recorded state + policy constants | Yes |
| Derivation revision (all thresholds/weights) | Signal / policy | Yes |
| Governance admissibility state visible to the derivation scope | Recorded state (e.g. rung, acceptance state) as encoded in the digests | Indirectly — via contributor digests |

### Prohibited inputs

Wall-clock time, randomness, provider-LLM output (C-4: `cmd/lrv`
provider behaviour and lens/MPV/conditioning are protected surfaces), user
agent identity, host identity, cache state, materialised-evidence content.
None of these may affect a score. `DerivedAt` is a stamp only and is
excluded from identity and replay equality (TDI-D1 §4).

## 3. Replay Tiers

The runtime's two-tier replay distinction (established operationally by
the I05 battery and the D04 replay model) is adopted for tension:

### Tier R1 — Deterministic Recompute

The primary replay obligation. Any historical assessment is reconstructable
as:

1. recover the historical contributor set (record references + digests)
   from the assessment identity / evidence artefact;
2. verify the contributor record states match their digests in the store;
3. re-run `Assess` under the recorded `DerivationRevision`;
4. compare (score, band) to the historical values.

Pass criterion: identical score and band. Any divergence is a determinism
defect of record (and, per TDI-D4 §5, a materialised artefact never wins
over recompute — the recompute result stands and the divergence is
reported).

### Tier R2 — Witnessed Derivation Disclosure

Where derivation is witnessed during operation (e.g. an assessment
materialised into acceptance evidence under separately authorised
surfaces, or an assessment cited in a governance briefing), the witness
record carries the full contract identity and contributor digests, so that
R1 recompute remains available even after the underlying records are
revised by Iceberg-preserved later revisions. R2 makes tension replay
possible across record evolution: the witnessed digests pin the exact
record states the assessment was derived from.

### What replay does NOT require

- No regenerated response (the D04 replay principle applies by analogy:
  the replay object is the materialised inputs + witness, not a re-run of
  any generative process — tension has no generative process at all).
- No persistence of assessments for replay: on-demand recompute is the
  mechanism (TDI-D4 §3). Evidence materialisation, where authorised, is a
  witness, not a replay source.

## 4. Acceptable Variance

**None in score. None in band. None in identity.**

The only permitted presentational variance is:

- `DerivedAt` values differ between re-derivations (excluded from
  equality);
- contributors may be reordered in presentation (canonical ordering is
  applied before identity hashing; identity is unaffected);
- optional `Band` may be omitted by a producer (when present it must match
  the versioned mapping exactly).

Any other variance is a defect of record.

## 5. Determinism Test Obligations (for future implementation)

The future TENSION-IMPLEMENTATION-01 test suite must include, at minimum:

1. **Cross-revision isolation:** identical inputs under different
   revisions yield different identities and may yield different scores;
   each is internally consistent.
2. **Reordering invariance:** contributor order permutation leaves score,
   band and identity unchanged.
3. **Digest pinning:** changing any contributor digest changes identity
   and (where the weight function is digest-sensitive) may change score —
   but never silently: the new assessment is a new identity.
4. **R1 regression fixture:** derive → revise an underlying record with
   Iceberg-preserved revision → recompute against pinned digests →
   identical result.
5. **No-environment-dependence:** same inputs, different hosts/times →
   identical outputs (satisfied structurally by purity, asserted by test).

These are design obligations recorded now so that implementation cannot
ship without them; this commission creates no tests.

## 6. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D5-1 | Equivalent inputs must yield equivalent outputs, absolutely | ADR-0160 §8; CAV-1 | Zero variance in score/band/identity; presentational variance only (§4) | Any other variance is a defect of record |
| TR-D5-2 | Policy constants are already versioned-with-determination in the runtime | `AcceptanceFloor`/`ReversalDelta`/`PolicyOfRecord` (internal/synaptic) | `DerivationRevision` carries all thresholds/weights and participates in identity (TID-ID3) | Policy evolution never silently re-interprets history |
| TR-D5-3 | The runtime distinguishes deterministic replay from witnessed replay of non-deterministic surfaces | D04 replay model (Materialised Request + Manifest + Witnessed Response); I05 R1/R2 practice | R1 recompute / R2 witnessed disclosure adopted for tension (§3) | Tension needs only R1 in the common case; R2 covers record evolution |
| TR-D5-4 | C-4 prohibits any lens/MPV/conditioning coupling | C-4 (I05); `cmd/lrv/provider_llm.go:173` disclosure sense subsumed on implementation only | Provider-LLM output is a prohibited input (§2) | Disclosure prose is outside the primitive |
| TR-D5-5 | Recompute must outrank stored evidence | TDI-D4 §5; ADR-0160 §7 "evidence only" | Materialised artefacts are witnesses; recompute wins on divergence | Evidence is self-verifying |
| TR-D5-6 | Determinism must be testable, not just designed | TD-WS-01 A-1/A-2 assumptions marked Verify | §5 test obligations recorded for TENSION-IMPLEMENTATION-01 | Implementation cannot claim determinism without them |

## 7. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified by construction (§2) — structural purity + prohibited-input list |
| A-2 | Replay requirements are achievable | Verified: R1 requires only store digests + policy constants, both already runtime-standard |
| A-3 | All derivation providers share a common contract | Verified: one Assess function; providers supply signals only |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7) — replay never requires stored tension |
| A-5 | Existing service boundaries remain valid | Verify at implementation: R1 digest checks are read-only against the store |

## 8. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).
