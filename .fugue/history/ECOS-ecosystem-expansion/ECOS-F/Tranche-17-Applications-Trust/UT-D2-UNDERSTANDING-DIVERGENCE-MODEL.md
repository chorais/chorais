# UT-D2 — Understanding Divergence Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

When do two understandings stand as equivalent, competing or divergent — and what is the divergence of record from which Understanding Tension is derived?

## 2. Divergence digest of record

The divergence digest is `DivergenceDigest` (`internal/synthesis/tension.go`): SHA-256 over the canonical YAML marshalling of

```go
type understandingDivergenceDigestInput struct {
    UnderstandingResults   []map[string]any
    UnderstandingSignals   []map[string]any
    CanonicalInputDigests  map[string]any
}
```

**Record identity is deliberately excluded from the digest input.** Two understandings formed over equivalent inputs producing equivalent formed outcomes therefore carry *the same divergence digest* — equivalent formed outcomes never compete, no matter which record carries them. This is the replay-identity principle (UTT-1) expressed structurally rather than by special case.

The digest is **verified against carriage**: each admitted understanding's `ComputeDigest` result is checked against its carried `CanonicalProductionDigest` before it may contribute (UTT-N1 — a corrupted digest is a typed refusal, not a derivation input).

## 3. Classification of record

| Class | Condition | Consequence |
|---|---|---|
| **Equivalent** | Same divergence digest within the same formation scope | No signal, no contributor — no tension produced |
| **Competing** | Distinct divergence digests within the same formation scope (`reasoning-goal` pin) | Formation-scope assessment over `ECOS-UNDERSTANDING-SCOPE:<goal>` |
| **Divergent (recorded opposition)** | `conceptual-opposition` marker naming an existing, non-superseded understanding with a distinct divergence digest | Pairwise assessment over `ECOS-UNDERSTANDING:<idA>->ECOS-UNDERSTANDING:<idB>` (both sides class-qualified, sorted, unordered-pair dedupe) |

Superseded understandings — any record on a Supersedes chain, or named as a supersession target — are excluded from every class of derivation (UTT-N5).

## 4. Weight and band of record

All contributors carry the uniform `UnderstandingDivergenceWeight = 0.6`. Score resolution rides the accepted `tension.Assess` formula (`2·W2/(W1+W2) · min(1, (W1+W2)/2)`) with no understanding-axis adjustments, and band resolution rides the accepted `tension.BandFor` ladder:

- canonical two-way pair (0.6 vs 0.6) → score 0.6 → **HIGH**;
- volume effects (one understanding declaring opposition against multiple holders: 1.2 vs 0.6) → score 0.6 → **HIGH** — declared opposition is not diluted below HIGH, and never exceeds it.

The weighting model is deliberately degenerate (uniform) so no future contributor-count heuristic can silently change band resolution without a derivation-revision change.

## 5. Formation scope of record

`formationScopeOf` resolves the declared formation scope from the `reasoning-goal` replay pin. The pin is the commission's declared replay pin for formation (the formation scope declared at formation time, carried verbatim). A missing, non-string or empty pin is a typed refusal — formation scope is declared, never assumed. Scope identity is `ECOS-UNDERSTANDING-SCOPE:<goal>`, keeping the scope namespace disjoint from record-pair scopes.

## 6. Scenario battery (UT-G1)

`TestUTG1DivergenceScenarios` (`internal/synthesis/tension_test.go`) evidences the formal derivation explanation across the required scenarios:

| Scenario | Divergence axis exercised | Expected posture |
|---|---|---|
| (a) results divergence | `UnderstandingResults` differ, same goal | formation-scope assessment, HIGH, 2 contributors |
| (b) signals divergence | `UnderstandingSignals` differ, same goal | formation-scope assessment, HIGH, 2 contributors |
| (c) recorded opposition | explicit `conceptual-opposition` marker, distinct digests | pair-scope assessment, HIGH, 2 contributors |
| (d) volume | mutual declarations A↔B | single deduped pair assessment (UTT-N4) |
| (e) equivalence | identical divergence digests, same goal | **no** assessment over the scope — equivalence arm signalled |

## 7. Finding / Evidence / Determination / Implication

- **Finding**: divergence of record is fully specified — digest input, classification, weight, band and scope identity are all closed and versioned under `tension-derivation-r1`.
- **Evidence**: `DivergenceDigest`, `formationScopeOf`, `oppositionTargets`, `understandingContributor` and `DeriveUnderstandingTensionSignals` in `internal/synthesis/tension.go`; `TestUTT1EquivalenceProducesNoTension`, `TestUTT2CompetingUnderstandingsSignal`, `TestUTG1DivergenceScenarios`, `TestEqualDivergenceOppositionProducesNoContributors`, `TestUTTN5SupersededChainExcluded` — all PASS.
- **Determination**: the Understanding Divergence Model of record is realised and evidenced; equivalent understandings do not create tension, divergent understandings do.
- **Implication**: future divergence-driver extensions (TDI-D6) require a derivation-revision change, not an amendment to accepted doctrine.

## 8. Determination

The Understanding Divergence Model is accepted as realised: SHA-256 divergence digest over results/signals/canonical-input-digests with record identity excluded; Equivalent/Competing/Divergent classification; uniform 0.6 weight with HIGH canonical band; declared formation scope with fail-closed pin discipline; superseded exclusion throughout.
