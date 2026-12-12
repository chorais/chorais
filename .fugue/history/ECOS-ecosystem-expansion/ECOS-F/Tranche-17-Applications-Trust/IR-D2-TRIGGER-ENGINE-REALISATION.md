# IR-D2 — Trigger Engine Realisation

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Has the archival trigger engine — T1..T6 evaluation and resolution under the accepted precedence hierarchy (IR-2; IPD-PD-3) — been realised deterministically, fail-closed and replayably?

## 2. Realisation of record

The trigger engine is realised in `internal/iceberg/trigger.go` (499 lines) as a **pure** resolution function: `ResolveTriggers(class Class, current PolicyLevel, set TriggerSet) (Resolution, error)` contains no wall clock, no randomness and no environment reads — the same input set against the same class and current posture always yields the same resolution (IRT-2, IRT-31, IRT-26).

### 2.1 The trigger vocabulary

`TriggerType` carries exactly the six accepted triggers, mapped to the ATP hierarchy of record: `T1ManualPreservation` (ATP-1), `T2GovernanceHold` (ATP-2), `T3Retirement` (ATP-3), `T4Supersession` (ATP-4), `T5Closure` (ATP-5), `T6PolicyRetention` (ATP-6), with the fixed precedence T1 > T2 > T3 > T4 > T5 > T6. `ParseTriggerType` is fail-closed: any string outside the vocabulary is a typed error — there is **no fallback classification** (IRT-29).

### 2.2 Instruction well-formedness (IRT-30)

An `Instruction` must carry: a non-empty ID; at least one direction; and **mandatory precedence metadata that exactly equals its trigger type's precedence**. An instruction with zero or mismatched precedence is refused as ill-formed before any evaluation — "Trigger set lacking precedence metadata → INVALID, fail closed" is enforced structurally, not by convention (IRT-30; `trigger_test.go TestIRT30MissingPrecedenceInformation`).

### 2.3 Direction vocabularies

Each trigger type admits exactly its lawful directions: T1 all nine preservation directions; T2 hold/release; T3 retire; T4 supersede; T5 archive; T6 expire. A direction outside its type's vocabulary is a typed refusal. This is what makes contradictory-duplicate cases *impossible to express lawfully* for T3/T4/T5/T6 (each has a single direction), confining genuine direction conflicts to T1 and T2 — where the engine still refuses them explicitly (T2 hold + release → INVALID; IRT-26).

### 2.4 Validation order (deterministic, fail closed)

`ResolveTriggers` evaluates in fixed order, each stage refusing before the next:

1. **Unknown type** → INVALID (IRT-29).
2. **Missing/incorrect precedence metadata** → INVALID (IRT-30).
3. **Empty directions** → INVALID.
4. **Direction vocabulary violation** → INVALID.
5. **Intra-instruction contradiction** → INVALID: T1 preserve-forever + not-preserved (IRT-28); T2 hold + release (IRT-26 variant).
6. **Dependency cycles** (`DependsOn`) → INVALID: circular or self-referential preservation instructions are refused, never unwound heuristically (IRT-27).
7. **Duplicate same-type instructions**: byte-identical duplicates deduplicate to a single instruction (IRT-26 determinism); conflicting duplicates → INVALID.
8. **Winner selection**: highest-precedence surviving trigger wins (IRT-21: T1..T6 all active → T1 wins; same input → same result).

### 2.5 Composition semantics

The winner composes with suppressed triggers, never silently discarding them:

- **T2 governance hold** ⇒ `Access = HELD`, policy level unchanged (hold is an access act, not a level act), and any T5/T6 in the same set is recorded as `Suppressed` (IRT-22, IRT-23: closure cannot override a hold — the archival action is suppressed, the hold remains effective).
- **T1 manual preservation** ⇒ all lower triggers recorded as `Overridden` (IRT-21 dominance).
- **T3 retirement / T4 supersession** ⇒ lifecycle transitions (RETIRED / SUPERSEDED) with a structural preservation floor: the posture cannot descend below PL-2 by composition (retirement deletes nothing — DEL-3; IPD-D3 §6 retired floor).
- **T6 expiry** ⇒ level resolution by class: Class F → PL-0 (the taxonomy floor, IPD-D3 §3); Class E → PL-2 archival-reference; **Classes A–D → typed refusal** (an authority act, ADR, determination or runtime record cannot be expired into non-preservation — only Class F can reach Not Preserved, per the accepted IPD-D1 taxonomy).
- **T2 hold + T3 retirement** compose without state collapse: lifecycle becomes Retired while access remains Held — both postures preserved simultaneously (IRT-24). **T2 hold + T4 supersession** likewise produce a single effective preservation state carrying both the superseded posture and the hold (IRT-25).

## 3. Doctrine conformance

- IPD-PD-3: precedence ATP-1 > ATP-2 > ATP-3 > ATP-4 > ATP-5 > ATP-6 is enforced, not documented.
- Addendum A1 IP-G9: every malformed, unknown, contradictory and ambiguous instruction scenario produces an explicit typed failure with **no silent action** — proven by the dedicated negative battery IRT-27..IRT-30 and the composition battery IRT-21..IRT-26.
- "Archival precedence shall be deterministic and replayable" (IPD-PD-3): purity plus mandatory precedence metadata makes resolution a pure function of recorded inputs (IRT-31).
- AG-4: no transport, no listeners; the engine is an in-process library function consumed by `Service.ApplyTriggers`.

## 4. Evidence

`internal/iceberg/trigger.go`; `internal/iceberg/policy.go` (composition into lawful transitions); tests `TestIRT2TriggerPrecedence`, `TestIRT3MalformedInstructionFailsClosed`, and the addendum battery `TestIRT21TriggerPrecedenceDominance` through `TestIRT32CatalogueCapturesTriggerResolutionLineage` in `trigger_test.go`. All passing; `go vet` clean.

## 5. Determination

The archival trigger engine is **REALISED**: T1..T6 resolve deterministically under the accepted precedence hierarchy; every ill-formed, contradictory, circular, unknown and ambiguous instruction is refused explicitly with no archival action; composition preserves rather than collapses concurrent postures; and resolution is a pure function of recorded inputs, making archival decisions replayable with zero variance. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.
