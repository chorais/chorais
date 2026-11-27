# ECOS-F:8:9 D-3 — Provenance and Trust Realisation

> Work unit: **ECOS-F:8:9** — Understanding Realisation Activity.
> Commission: **AUTHORITY-ECOS-F-8-9-COMMISSION-01** (§5 D-3).
> Deliverable: **D-3** — Provenance and Trust Realisation
> (PR-1..PR-6 executable + Layer-B Trust Consumption; AC-8-9-5; AC-8-9-6).
> Date: 2026-11-27.
> Status: **IMPLEMENTED — FAIL-CLOSED, TEST-DEMONSTRATED.**

> **Discipline note.** This is an IMPLEMENTATION record — the first
> code-writing work unit of ECOS-F:8; it supersedes the zero-code posture
> of :8:2–:8:7, which was correct for those specification/integration
> commissions. The consumed corpus (SP, V, PR, CS, RP, FM, B, IP, IX, BV,
> INV) is consumed unchanged; Registry Revision 14 is preserved; no trust
> state is persisted anywhere; every failure is typed and fail closed.

## 1. What was realised

Executable implementation of the accepted provenance carriage model
(ECOS-F:8:4 D-1 §3, D-2 §2) and the accepted Layer-B trust consumption
lifecycle (ECOS-F:8:7 D-2 §4), inside `internal/understanding/provenance.go`
and `internal/understanding/trust.go`. The specification corpus is consumed
closed and governing: this realisation adds executable answerability checks
and the stateless evaluation function — it redefines nothing.

| Layer | Estate element | Role |
|---|---|---|
| Provenance floor | `internal/understanding/provenance.go` — six typed answerability checks | PR-1..PR-6 carriage floor at V-2/V-7/V-9 |
| Chain extension | `AppendOnlyLineage` (provenance.go L140) | CR-5 append-only monotonicity |
| Trust lifecycle | `internal/understanding/trust.go` — stateless four-phase lifecycle | Layer-B use-time evaluation, FF-10 refusal |

## 2. PR-1..PR-6 as executable answerability checks

Each element's question (:8:4 D-2 §2) is answered from the candidate as
received, or the candidate is refused. Answerability is a floor condition,
never a sufficiency condition (ADR-0157 D-5): a complete floor establishes
evaluability, never trust.

| Element | Question | Realisation | Failure class | Locator | Grade |
|---|---|---|---|---|---|
| PR-1 Authority Origin | "Who asserts this?" | `pr1AuthorityOrigin` — two answering surfaces required: the record's top-level `Authority` declaration and the provenance block's producing-event identifier (R-C4) | **FF-3** (authority origin unanswerable, per ADR-0157 D-8 and :8:4 D-4 §2 row 1) | `internal/understanding/provenance.go` L22–32 | DEMONSTRATED (`TestAdmitF3ProducingEventUnanswerable`, `understanding_test.go` L214) |
| PR-2 Authority Domain | "Which Domain stands behind the claim?" | `pr2AuthorityDomain` — domain designation by reference in the provenance block; never encoded in the namespace string | FF-9 | `internal/understanding/provenance.go` L38–44 | DEMONSTRATED (`TestAdmitF2DomainUnanswerable`, L222) |
| PR-3 Lineage | "How did the declaration reach its present state?" | `pr3Lineage` — R-C4 lineage references (`Supersedes`/`DerivedFrom`); partial lineage never lowers the floor (INV-8-9) | FF-9 | `internal/understanding/provenance.go` L51–57 | DEMONSTRATED (`TestAdmitF2LineageUnanswerable`, L230) |
| PR-4 Evidence | "What supports the claim?" | `pr4Evidence` — ≥1 R-C1 source-knowledge reference; zero source references is inadmissible (nothing describes nothing, :8:1 D-2 §R-C1) | FF-9 (V-7) | `internal/understanding/provenance.go` L64–70 | DEMONSTRATED (`TestAdmitF9ZeroSourceReferences`, L292) |
| PR-5 Delegation | "Is authority direct or delegated?" | `pr5Delegation` — direct-authority declaration in the provenance block is the valid answer (register PR-5 surface posture; RC-5 routed, not proceeded against) | FF-9 | `internal/understanding/provenance.go` L77–83 | DEMONSTRATED (happy-path admission, `TestAdmitHappyPathRealisesV1toV9`, L196) |
| PR-6 Integrity Context | "Can participants determine whether the declaration has changed?" | `pr6IntegrityContext` — presence posture: canonical production digest and canonical input digests (R-C5); the change-detectability requirement, never a mechanism (ADR-0157 D-4). Verifiability against the coerced record is `verifyDigests` at the Coerce posture | FF-9 (V-9) | `internal/understanding/provenance.go` L90–100; verifiability `internal/understanding/admission.go` L369–379 | DEMONSTRATED (`TestAdmitF11DigestUnverifiable`, L300) |

Element-answerability is keyed off the provenance block through
`nonEmptyProvenanceElement` (`internal/understanding/provenance.go`
L106–121): a non-empty scalar, non-empty nested map or non-empty sequence
answers; absence, emptiness or nil does not. No ambiguity default open —
where answerability is unclear, the element is unanswerable (:8:4 D-4 §4).

## 3. CR-5 — append-only lineage

`AppendOnlyLineage` (`internal/understanding/provenance.go` L140–160) is
the sole extension mechanism offered by the package:

- **Append-only extension.** It returns a NEW chain containing the base
  elements plus the extensions — it never mutates, reorders or deletes
  existing elements (:8:4 D-2 §3; INV-8-7).
- **Duplicate-extension refusal, fail closed.** An extension over an
  element key that already carries content is refused as a rewrite attempt
  in disguise — typed ET-1, class FF-9 ("CR-5 append-only violation ...
  chains extend only, never rewrite", L153–157).
- **Monotonicity preserved.** The base chain passed in is never altered;
  the extended chain persists only through the admission pipeline as a new
  record's baseline chain — extension is a construction-time act on a
  successor candidate, never a record mutation (L136–139).

Test evidence: `TestAppendOnlyLineageExtendsNeverRewrites`
(`understanding_test.go` L348–368) — extension succeeds without mutating
the base chain (L357–359), and a duplicate extension is refused with
violation rule FF-9 (L361–367).

## 4. FF-9 — unanswerable-provenance fail-closed behaviour

`FF9` (`internal/understanding/provenance.go` L126) carries the consumed
typed class verbatim: "Where the floor cannot be met, the condition is
FF-9 — Typed Failure, Fail Closed" (ADR-0157 D-5; :8:4 D-4 §1). At the
admission posture (V-2/V-7/V-9, :8:3 D-2), PR-2/PR-3/PR-4/PR-5/PR-6
unanswerable are FF-9 and PR-1 unanswerable is FF-3 (:8:4 D-4 §2); every
denial persists nothing (INV-8-13). PR-6 unanswerable at replay-time
observation is FF-9 through the observation-floor check
`validatePostureFloorObservability` (`internal/understanding/boundary.go`
L150–164), reused by replay P-1 (see D-5).

## 5. Layer-B trust consumption — the stateless four-phase lifecycle

`trust.go` realises the consumed lifecycle (:8:7 D-2 §4; SP-6; ADR-0157
D-3) as a stateless function:

```
No Trust State → Resolution → Use-Time Evaluation → Trust Disposal
```

(`internal/understanding/trust.go` L9–20). There is no trust state to
hold between phases: evaluation is a function of (use context, D-3 inputs)
→ condition, computed fresh at every use point (:8:7 D-2 §4).

| Lifecycle element | Realisation | Locator |
|---|---|---|
| Five D-3 evaluation inputs | `EvaluationInputs` — Current Context, Policy, Access, Compatibility, Authority Trust; belonging to the consuming context's use point, never sourced from the artefact, never persisted | `internal/understanding/trust.go` L27–33 |
| Verdict | `Verdict{Permitted, RefusalReason}` — a condition, never a record; returned to the caller's use frame and discarded at post-use | `internal/understanding/trust.go` L40–45 |
| Typed refusal class | `FF10 = "FF-10"` — "trust evaluation returns refusal" (ADR-0157 D-8) | `internal/understanding/trust.go` L49 |
| Typed refusal surface | `ErrTrustRefusal` — fail closed: the use does not proceed, nothing is recorded, no fallback evaluation exists | `internal/understanding/trust.go` L54 |
| Use-time evaluation | `EvaluateAtUse` — permits only when every input answers and no input carries a denial condition | `internal/understanding/trust.go` L74–94 |
| Missing input → refusal | An absent or empty input is a refusal cause, never an implicit permit (missing information defaults failure) | `internal/understanding/trust.go` L85–88 |
| Denial vocabulary | `denialCondition` — the realised vocabulary: key `decision` valued `"refused"`, or boolean key `refused` carrying `true` → `"decision: refused"` / `"refused: true"` | `internal/understanding/trust.go` L98–110 |
| FF-9-as-cause | `FF9AsCause` — where required provenance is unanswerable at the evaluation point, the evaluation cannot proceed: FF-9 is the cause, classified once at the provenance layer, and the trust evaluation fails closed (LB-6; :8:7 D-2 §7) | `internal/understanding/trust.go` L119–122 |

Test evidence: `TestTrustEvaluateAtUsePermits` (L372–377 — complete
denial-free inputs permit); `TestTrustMissingInputRefuses` (L379–389 —
a nil D-3 input yields `ErrTrustRefusal`, fail closed);
`TestTrustDenialConditionRefuses` (L391–398 — a `decision: refused`
denial condition in Authority Trust refuses); `TestFF9AsCause`
(L400–405 — the FF-9-as-cause surface carries violation rule FF-9).

## 6. Trust/provenance separation — no trust state anywhere

| Prohibition | Realisation | Evidence |
|---|---|---|
| No trust value enters provenance | Provenance carries exactly the PR-1..PR-6 floor elements plus admission-validated reference classes (D-1 of this work unit); `AppendOnlyLineage` is the only extension path and accepts provenance-class content only — no append path exists for a trust verdict (CR-5; ADR-0157 D-5) | `internal/understanding/provenance.go` L140–160; `internal/understanding/admission.go` L179–185 (`trustMarkers` must-not-travel scan, V-4, F-5) |
| No trust state persisted anywhere | Confirmed by package inspection: the only persistence call in `internal/understanding` is the admission path's `p.store.Persist` (`internal/understanding/artefact.go` L160) persisting the artefact envelope — `trust.go` and `replay.go` perform no writes, hold no caches and construct no stores. `EvaluateAtUse` returns a value and discards it (L68–73) | grep of the package for persistence/cache surfaces: none outside `artefact.go` L155–164 |
| No trust value travels with the artefact | The generated contract type carries no trust field (`internal/contract/gen/latticecontracts_gen.go` L94–114 — 19 canonical fields, zero trust surfaces; INV-8-26) | contract, generated |
| Carried provenance ≠ trusted provenance | The carriage floor establishes evaluability only: `EvaluateAtUse` never reads the artefact's provenance as trust (L69–70) and a complete floor can still result in refusal | `internal/understanding/trust.go` L56–73 |

## 7. Binding constraints honoured

- Registry Revision 14 preserved (additive in-14 only); no ADR or D-CON
  register edited; the settled corpus (SP/V/PR/CS/RP/FM/B/IP/IX/BV/INV)
  consumed unchanged.
- Authority stays Text on this class — no Layer-A surface exists on the
  record (INV-8-29); Layer-A remains admission-side
  (`internal/understanding/artefact.go` L96, consumed inside the provider).
- All failures typed, fail closed, conditions-never-records (FR-CAN-1;
  no new failure classes — FF-9/FF-3/FF-10 only).
- No runtime, lifecycle, scheduling, stimulus, projection or RE-EVALUATE
  machinery (EX-2/EX-3/EX-4).

## 8. Explicit non-claims

This record does not claim: trust evaluation at any point other than use;
any trust verdict cached, persisted, propagated or written into provenance;
any weakening of the carriage floor; any new failure class; any serialisation
format adoption (ADR-0157 D-11 posture); any delegated policy regime inside
`EvaluateAtUse` (policy content is a consuming-side concern — the
realisation evaluates the lifecycle posture, trust.go L71–73).

**Success condition (commission §5 D-3):** Understanding Artefacts carry
PR-1..PR-6 answerably (AC-8-9-5) and Layer-B Trust Consumption functions
per SP-6/FF-10 (AC-8-9-6) — implemented and test-demonstrated; final
certification and validation remain with ECOS-F:8:V-01 and the Authority
disposition.

*End of D-3.*
