# UT-D7 — Advisory Integrity Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Does Understanding Tension preserve advisory integrity exactly as proven for Relationship Tension — Visibility Influence **YES**, Decision Influence **NO** — across corpus selection, understanding selection, governance decisions and conditioning behaviour?

## 2. Integrity posture of record

The proven relationship-tension posture (TI-5A / ADR-0160 / TDI-PD-5) is carried unchanged onto the understanding axis:

| Influence | Posture | Enforcement |
|---|---|---|
| Visibility | **YES** | `lattice synthesis tension` and the replay/witness disclosure make tension visible, explainable and traceable |
| Decision | **NO** | The derivation consumes `store.Store` read-only; it is structurally unreachable from corpus selection, understanding selection, governance or conditioning |

Structural argument of record: `AssessUnderstandingTension(provider store.Store)` — the derivation signature admits the estate for reading and nothing else. The disclosure surface writes zero bytes (`fmt.Fprintf` to stdout/stderr only). There is no code path from a tension value into `Synthesis.Formulate`, corpus selection, conditioning, or any governance outcome — the surfaces are disjoint by construction, not by convention.

## 3. Acceptance battery (UTT-7, UT-G4)

Required gate evidence — selection tests, corpus tests, governance tests, conditioning tests, with the pass condition *Visibility Influence YES, Decision Influence NO*:

| Test | Integrity guarantee | Outcome |
|---|---|---|
| `TestUTT7AdvisoryIntegrity` — **write-freedom arm** | every estate file walked and hashed before and after full derivation: estate digest identical — the derivation writes nothing | PASS |
| `TestUTT7AdvisoryIntegrity` — **purity arm** | two `AssessUnderstandingTension` invocations over the same estate produce identical assessment sets — the derivation changes nothing between runs | PASS |
| `TestUTT7AdvisoryIntegrity` — **visibility arm** | tension assessments are returned and disclosable (visibility influence holds) | PASS |
| `TestSynthesisTensionDisclosure` — **estate-writes footer** | the CLI surface asserts `estate writes: none` on every disclosure, including disclosed absence | PASS |
| `TestTIT21SelectionNeutrality` / `TestTIT22ConditioningNeutrality` | the standing TI-5A selection- and conditioning-neutrality guarantees remain green — no relationship-tension or formation regression | PASS |
| Full `internal/synthesis` suite (`TestTIT16CorpusInvariance`, `TestTIT17RelationshipInvariance`, `TestTIT19FormationIndependence`, …) | corpus, relationship and formation invariance untouched by the additive extension | PASS |

Corpus neutrality and governance neutrality are carried by the structural argument plus the write-freedom evidence: a derivation that provably writes nothing to the estate cannot modify corpus selection or governance state, and no governance consumer of tension exists in the codebase (governance tension is explicitly out of scope — excluded by the commission).

## 4. Regressions checked (AC-UT-13/15)

- `internal/synaptic` suite green (3.598s) — no Relationship Tension regression (AC-UT-13);
- `internal/iceberg` suite green — no Iceberg replay regression (AC-UT-14);
- `internal/tension` suite green — axis extension purely additive;
- `sdk` suite green 52/52 — no SDK regression;
- `cmd/lattice` suite green — TI-5A disclosure posture byte-preserved (AC-UT-15).

## 5. Finding / Evidence / Determination / Implication

- **Finding**: advisory integrity holds exactly as proven for Relationship Tension — tension is visible and nothing else moves.
- **Evidence**: the §3 battery, all PASS; the structural read-only signature of `AssessUnderstandingTension`; the regression sweep in §4.
- **Determination**: Visibility Influence YES; Decision Influence NO — for corpus selection, understanding selection, governance decisions and conditioning behaviour alike.
- **Implication**: the accepted Tension doctrine is extended to its final unrealised axis with zero doctrine amendment; all three derivation surfaces now share the same proven integrity posture.

## 6. Determination

Advisory integrity is preserved in full: Understanding Tension never changes corpus selection, never changes understanding selection, never changes governance decisions, never changes conditioning behaviour, and writes nothing to the estate. The assessment is accepted as evidenced.
