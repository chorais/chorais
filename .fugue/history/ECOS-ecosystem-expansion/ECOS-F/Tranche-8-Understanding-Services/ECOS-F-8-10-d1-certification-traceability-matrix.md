# ECOS-F:8:10 — D-1 Certification Traceability Matrix

> Work unit: **ECOS-F:8:10** — Certification Evidence Assembly.
> Commission: **AUTHORITY-ECOS-F-8-10-COMMISSION-01** (issued pursuant to
> AUTHORITY-ECOS-F-8-8-REVIEW-01 UUC-4; operating on the M-6 ACHIEVED
> determination of AUTHORITY-ECOS-F-8-9-REVIEW-01 AD-7). Deliverable: **D-1
> of ECOS-F:8:10** (commission §5 D-1). Date: 2026-11-27.
>
> **ASSEMBLY RECORD — NO NEW EVIDENCE, NO IMPLEMENTATION, NO DOCTRINE
> CHANGE.** This deliverable consumes the accepted Understanding estate
> (ECOS-F:8:0 .. ECOS-F:8:9), the accepted evidence corpora (E-1..E-5;
> EB-1..EB-8) and the certification floor (CP4-C1..CP4-C8) closed and
> governing, and maps every milestone M6-1..M6-10 to its supporting
> specifications, implementations, evidence, tests and **verified**
> repository references. Every repository reference below was verified by
> direct file reading in the `lattice` implementation repository on
> 2026-11-27; line citations are real. Register remains **Revision 14**;
> no CP-5 (accepted determination preserved); the thirteen standing pauses
> remain UNLIFTED. No certification is conferred by this artefact.

---

## 1. Purpose

The commission (§5 D-1) requires a comprehensive mapping from:

M6-1 .. M6-10

to:

Specifications · Implementations · Evidence · Tests · Repository References

serving commission objectives O-2 (full traceability across specifications,
implementations, evidence, milestones and certification claims) and O-5
(validation-ready certification estate), and acceptance criteria
AC-8-10-1..AC-8-10-3 directly, with AC-8-10-8 (repository-truth references
verified) discharged by the Verification Record (§4).

This matrix is assembly only. It creates no evidence, implements no
capability, performs no independent validation, and modifies no doctrine,
ADR, D-CON register or certification floor.

## 2. Method — sources consumed

| Source class | Consumed artefacts |
|---|---|
| Commission | `ECOS-F-8-10-commission-authority-act.md` (read fully; D-1 definition §5, AC-8-10-1..12 §6, restrictions §7) |
| Milestone definitions | `ECOS-F-8-1-d7-certification-mapping-matrix.md` §1 (M6-1..M6-10 verbatim, DI-B), §2 (CP4 floor contact), §3 (E-1..E-5 claim groups), §4 (evidence-integrity rules) |
| Replay-half evidence model | `ECOS-F-8-5-d7-m6-10-evidence-model.md` §3 (E-1..E-5 = DP-5-5-a..e), §5 (completion model — certification expressly withheld) |
| Engram-half evidence model | `ECOS-F-8-6-d7-b1-b5-evidence-model.md` §4 (EB-1..EB-8, union of AD-4 + DP-6-5 readings), §6 (completion model — certification expressly withheld) |
| Realised corpus | `ECOS-F-8-9-d8-evidence-production-package.md` (E-1..E-5, EB-1..EB-8 produced at behavioural demonstration grade; reproducibility digest), `ECOS-F-8-9-d10-m6-achievement-submission.md` (§5 milestone evidence pointers; §7 non-claims) |
| M-6 achievement record | `AUTHORITY-ECOS-F-8-9-REVIEW-01` (RF-2..RF-10 findings; AD-7 M-6 ACHIEVED; AD-9 UUC-4 OPEN; §5 closure-readiness) |
| Boundary disposition | `AUTHORITY-RC-8-6-1-DISPOSITION-01` (B-1..B-5 canonical; DP-6-5 rows are source mappings only) |
| Implementation repository | `lattice` — `internal/understanding/` (11 files, 2,743 lines), `cmd/understanding/main.go` (316 lines), `internal/registryseam/seam.go`, `internal/contract/gen/latticecontracts_gen.go` — every citation verified by direct reading, 2026-11-27 |
| Verification runs | `go build ./...`, `go vet ./...`, `go test ./internal/understanding/...`, `go run ./cmd/understanding -evidence-out /tmp/d1-evidence-check` — see §4 |

## 3. The Matrix

### 3.1 Master traceability table (M6-1 .. M6-10)

Milestone definitions consumed verbatim from :8:1 D-7 §1 (DI-B). Detailed
per-milestone tables follow in §3.2. Evidence corpus identifiers:
**E-1..E-5** (:8:5 D-7, replay half), **EB-1..EB-8** (:8:6 D-7, Engram
half); canonical boundary identifiers **B-1..B-5** per
AUTHORITY-RC-8-6-1-DISPOSITION-01.

| Milestone | Specification(s) | Implementation(s) | Evidence | Test(s) | Repository reference(s) (verified) |
|---|---|---|---|---|---|
| **M6-1** Class exists as executable capability | :8:1 D-1 record-class spec (five semantic blocks, absence guarantees); INV-8-1..8-6; SP-1/SP-2 | `identity.go` namespace/identity/checkIdentity; `artefact.go` Path (Admit/Retrieve/Exists); generated `gen.Understanding` (19 fields) | :8:9 D-1; :8:9 D-9 transcript (create/admit/inspect); :8:9 REVIEW RF-2, AD-7 | `TestAdmitRetrieveRoundTrip` L171; `TestAdmitHappyPathRealisesV1toV9` L196; `TestRetrieveAbsentIsET2` L684; `TestNewRefusesInvalidConstruction` L692 | `internal/understanding/identity.go` L13–80; `internal/understanding/artefact.go` L59–197; `internal/contract/gen/latticecontracts_gen.go` L94–114 |
| **M6-2** Understanding production is deterministic | :8:1 D-2 §R-C5 pinned-input carriage; INV-8-21/8-22; :8:5 D-7 E-1 (DP-5-5-a) | `replay.go` nine pinned-input keys + P-1..P-4; `admission.go` canonicalDigestInput/ComputeDigest/verifyDigests | **E-1** (digest-matched replay; CLI `digest match=true`); E-4 replay-mismatch path | `TestReplayHappyPathDigestMatch` L409; `TestEvidenceCorpusComplete` L597 (deterministic render) | `internal/understanding/replay.go` L69–110, L129–181; `internal/understanding/admission.go` L309–379; `cmd/understanding/main.go` L83–87, L127–134 |
| **M6-3** No understanding path grants authority | INV-8-16 (no governance effect); :8:1 D-2 §R-C6 zero-authority linkage; :8:1 D-4 conformant-by-absence Arbitrate; AD-4 B-2/B-3 | `boundary.go` IX-2 refusal + ConsumeAsInput (zero conferral); `admission.go` absence guarantees (V-5) | **EB-2** (governance scan clean); **EB-3** (zero authority flow); CLI `USE` line: authority conferred zero | `TestIXRefusalsCarryBVRealisations` L553; `TestBoundaryConsumeAsInputIsReadOnly` L494 | `internal/understanding/boundary.go` L10–29, L55–60, L102–106; `internal/understanding/admission.go` L194–219 |
| **M6-4** PR-1..PR-6 provenance + monotonicity | :8:1 D-3 carriage shape; :8:4 D-2 §2 (PR-1..PR-6 answerability); CR-5 AppendOnlyLineage; INV-8-7/8-9 | `provenance.go` six PR answerability checks + `AppendOnlyLineage` (extend-only, never rewrite) | **EB-7** (provenance boundary integrity); **E-4** unanswerable-provenance path (FF-9) | `TestAppendOnlyLineageExtendsNeverRewrites` L348; `TestAdmitF3ProducingEventUnanswerable` L214; `TestAdmitF2DomainUnanswerable` L222; `TestAdmitF2LineageUnanswerable` L230 | `internal/understanding/provenance.go` L18–100, L126–160 |
| **M6-5** Mapped admission surface + CR-9 deltas | :8:1 D-4 stage representation; :8:3 D-2 §3 (V-1..V-9 binding order); ECOS-CON-ADM-01; INV-8-11..8-14 | `admission.go` validatePosture (V-2..V-9, F-2..F-9, F-11); `artefact.go` Admit (Construct → Validate → certified pipeline → Coerce) | :8:9 D-2 (admission realisation); CR-9 delta register (:8:3 Δ1..Δ8 extended by :8:9 ΔR-1..ΔR-9); D-9 ADMIT transcript | F-family tests L206–303: F-1, F-2 (×2), F-3, F-4 (×3), F-5, F-6, F-7, F-9, F-11 | `internal/understanding/admission.go` L39–40, L48–98; `internal/understanding/artefact.go` L102–134 |
| **M6-6** Discovery candidate sets only; ADR-0156 prohibitions | INV-8-19 (no discovery expression persisted); INV-8-18/8-20 (typed, locator-free); :8:1 D-2 §1 determinism-of-intent | `admission.go` isDiscoveryExpression + checkReferences refusals; `resolve.go`/`boundary.go` refuse prohibited linkage at crossing | **EB-5** (typed-reference linkage); E-4 resolution-miss path | `TestAdmitF4DiscoveryExpressionReference` L256; `TestResolveReferenceTypedAndRefusesProhibitedForms` L323; `TestBoundaryLinkTypedReference` L506 | `internal/understanding/admission.go` L129–141, L161–172; `internal/understanding/resolve.go` L62–76; `internal/understanding/boundary.go` L112–123 |
| **M6-7** Resolution exclusively through the Registry Seam | :8:1 D-5 pathways; :8:7 D-1 seam-consumption baseline (RG-1, FF-4-only); ADR-0153 | `resolve.go` Resolver (seam-only; no second route, no cached resolution); seam pinned at Revision 14 | **E-2** (resolution-bearing trace corpus, `outcome_persisted: false`); CLI `RESOLVE` lines at revision 14 | `TestResolveClassDesignationsThroughSeam` L310; `TestResolveUnknownClassFailsTyped` L338 | `internal/understanding/resolve.go` L19–53, L99; `internal/registryseam/seam.go` L54–58 (RegisterRevision = 14), L187–192 (construction-refused drift); `cmd/understanding/main.go` L106–114 |
| **M6-8** Trust Layer-B only: evaluated at use, never cached, never propagated | INV-8-26..8-29; :8:7 D-2 §4 four-phase lifecycle (SP-6); ADR-0157; RP-5/RP-6 | `trust.go` EvaluateAtUse (five D-3 inputs; FF-10; stateless); `replay.go` P-3 replay-time re-evaluation, verdicts never replayed | **E-3** (trust-at-replay-use-point corpus, `trust_state_across_run: zero`); **EB-6** (trust boundary integrity) | `TestTrustEvaluateAtUsePermits` L372; `TestTrustMissingInputRefuses` L379; `TestTrustDenialConditionRefuses` L391; `TestFF9AsCause` L400; `TestReplayTrustRefusalIsFM4` L453 | `internal/understanding/trust.go` L9–20, L40–54, L74–110; `internal/understanding/replay.go` L152–162; `cmd/understanding/main.go` L118–122 |
| **M6-9** Provider equivalence preserved | INV-8-24 (provider-independent replay); ECOS-CON-ADM-01 §2A; CP4-C6; :8:9 D-7 provider framework (REAL-5; F9-FC6) | `provider.go` Producer/ProviderIdentity/Registry (framework only; onboarding out of scope); ComputeDigest is provider-independent (CP4-C6) | **E-5** (identical digests across provider rides — `filesystem-ride` = `replay-ride` = `e38956dac9b81ce1…` in the accepted :8:9 run) | `TestProviderRegistryRegisterLookupDuplicate` L571 | `internal/understanding/provider.go` L17–50, L62–77, L99–135; `internal/understanding/admission.go` L329–335 (provider-independence posture); `cmd/understanding/main.go` L289–293 |
| **M6-10** Deterministic Replay + Engram Boundaries demonstrated and certified | :8:5 D-7 §3 (E-1..E-5 = DP-5-5-a..e); :8:6 D-7 §4 (EB-1..EB-8, union); INV-8-15..8-25; R-1..R-6; B-1..B-5 | `replay.go` Replay P-1..P-4, FM-1..FM-5; `boundary.go` IX-1..IX-8 refusals carrying BV-1..BV-12, InteractionGate, EC-1..EC-4 routing; `evidence.go` all 13 builders | **Replay half: E-1..E-5 all five.** **Engram half: EB-1..EB-8 all eight.** 13-item corpus, reproducible | Replay family L409–492 (7 tests); boundary family L494–569 (5 tests); evidence family L597–681 (2 tests); `TestReplayResolvesReferencesThroughSeam` L478 | `internal/understanding/replay.go` L32–38, L83–182; `internal/understanding/boundary.go` L47–83, L89–195; `internal/understanding/evidence.go` L52–367; `cmd/understanding/main.go` L149–167 |

### 3.2 Per-milestone detail

#### M6-1 — Understanding Artefact class exists as executable capability

| Dimension | Trace |
|---|---|
| Specification(s) | :8:1 D-1 record-class specification (five semantic blocks, absence guarantees, contract family); INV-8-1..INV-8-6; approved baseline :8:0 D-8 as ratified; consumed via :8:1 D-7 §1 row 1 |
| Implementation(s) | Fixed namespace `NamespaceUnderstanding = "ecos/understanding"` (INV-8-2); identity tuple `{namespace, name, version}` with canonical rendering (INV-8-3); V-1 admission policy `checkIdentity` (F-1, FF-8); persistence path `Path` (Admit/Retrieve/Exists, canonical envelope `{revision, type, object}`); generated contract type `gen.Understanding` (19 canonical fields) |
| Evidence | :8:9 D-1 (REAL-1 implementation record); :8:9 D-9 live transcript (create → persist/admit → inspect); :8:9 REVIEW RF-2 ("the Understanding Artefact now exists as executable capability"), AD-7 (M-6 ACHIEVED) |
| Test(s) | `TestAdmitRetrieveRoundTrip` (create/persist/retrieve round-trip, AC-8-9-1/2); `TestAdmitHappyPathRealisesV1toV9`; `TestRetrieveAbsentIsET2` (absence = explicit degradation); `TestNewRefusesInvalidConstruction` |
| Repository reference(s) (verified) | `internal/understanding/identity.go` L13–80; `internal/understanding/artefact.go` L59–197 (`Path` L65–68, `New` L74–82, `Admit` L102–134, `Retrieve` L141–147, `Exists` L151–153); `internal/contract/gen/latticecontracts_gen.go` L94–114 (`type Understanding struct`, 19 fields) |

#### M6-2 — Understanding production is deterministic

| Dimension | Trace |
|---|---|
| Specification(s) | :8:1 D-2 §R-C5 (pinned-input carriage); INV-8-21 (nine replay-required inputs pinned); INV-8-22 (canonical-digest comparison); :8:5 D-7 §3 E-1 (DP-5-5-a) |
| Implementation(s) | `pinnedInputKeys` — the nine R-2 pins (knowledge-state, perspective, lens-chain, reasoning-goal, strategy, provider, provider-version, model-version, context); `Replay` phases P-1 (pinning validation) → P-2 (re-execution) → P-3 (trust re-evaluation) → P-4 (comparison); `canonicalDigestInput` digest-input surface; `ComputeDigest` (SHA-256, deterministic rendering); `verifyDigests` (V-9 Coerce-posture verifiability) |
| Evidence | **E-1** — deterministic replay demonstration; builder refuses any non-digest-matched run (`a divergent run produces no valid evidence`, FM-2). Verified live 2026-11-27: CLI `REPLAY: … digest match=true` |
| Test(s) | `TestReplayHappyPathDigestMatch` (P-1..P-4 complete, INV-8-22 match); `TestEvidenceCorpusComplete` (renders the 13-item package twice, refuses byte divergence — AC-8-9-10 determinism) |
| Repository reference(s) (verified) | `internal/understanding/replay.go` L69–76 (pinnedInputKeys), L78–127 (P-1), L129–150 (P-2), L164–181 (P-4); `internal/understanding/admission.go` L309–327 (canonicalDigestInput), L336–362 (ComputeDigest), L369–379 (verifyDigests); `internal/understanding/evidence.go` L52–73 (ReplayEvidenceE1); `cmd/understanding/main.go` L83–87 (digest computed pre-admission), L127–134 (replay executed) |

#### M6-3 — No understanding path grants authority

| Dimension | Trace |
|---|---|
| Specification(s) | INV-8-16 (no governance effect); :8:1 D-2 §R-C6 (zero-authority linkage); :8:1 D-4 §2 (conformant-by-absence Arbitrate); AD-4 B-2/B-3 (designation ≠ grant; no governance authority); consumed via :8:1 D-7 §1 row 3 |
| Implementation(s) | `IX2Refused` (B-3/INV-8-16 refusal, BV-2); absence-guarantee scan V-5 (`checkAbsenceGuarantees` over `machineryMarkers`: engram/governance/lifecycle/trust/…); `ConsumeAsInput` returns the artefact unchanged — zero authority conferral; `Escalate` routes EC-1..EC-4 to D-CON-1 CR-3, never executing a crossing |
| Evidence | **EB-2** (no governance effect; governance scan clean; IX-2 refusal present); **EB-3** (consumable-without-conferral; `authority_flow_on_consumption: zero`); live transcript `USE: … authority conferred: zero` (2026-11-27) |
| Test(s) | `TestIXRefusalsCarryBVRealisations` (all IX-1..IX-8 refusals carry their BV realisations); `TestBoundaryConsumeAsInputIsReadOnly` |
| Repository reference(s) (verified) | `internal/understanding/boundary.go` L10–29 (B-1..B-5 header, canonical per AUTHORITY-RC-8-6-1-DISPOSITION-01), L53–60 (IX2/IX3 refusals), L94–106 (ConsumeAsInput), L166–185 (Escalate); `internal/understanding/admission.go` L186–219 (machineryMarkers, checkMustNotTravel, checkAbsenceGuarantees) |

#### M6-4 — PR-1..PR-6 provenance + monotonicity

| Dimension | Trace |
|---|---|
| Specification(s) | :8:1 D-3 (carriage shape); :8:4 D-2 §2 (PR-1..PR-6 answerability, F-2/F-3 typed failures); CR-5 (AppendOnlyLineage — read-only, extend-only); INV-8-7 (never rewrite), INV-8-9 (partial lineage never lowers the floor) |
| Implementation(s) | `pr1AuthorityOrigin` (FF-3), `pr2AuthorityDomain`, `pr3Lineage`, `pr4Evidence` (F-9, zero-source), `pr5Delegation`, `pr6IntegrityContext` (R-C5 presence) — all in binding order under `validatePosture`; `AppendOnlyLineage` (extend-only; duplicate extension = rewrite attempt, fails closed FF-9); `FF9` typed failure class |
| Evidence | **EB-7** (provenance boundary integrity: consumption read-only, extension append-only, unanswerable element FF-9 fail-closed, chain untouched by any crossing); **E-4** unanswerable-provenance path (`unanswerable-provenance` → FF-9, `fail_closed: true`) |
| Test(s) | `TestAppendOnlyLineageExtendsNeverRewrites`; `TestAdmitF3ProducingEventUnanswerable`; `TestAdmitF2DomainUnanswerable`; `TestAdmitF2LineageUnanswerable`; `TestAdmitF9ZeroSourceReferences` L292; `TestAdmitF11DigestUnverifiable` L300 |
| Repository reference(s) (verified) | `internal/understanding/provenance.go` L18–100 (the six PR answerability checks), L123–126 (FF9), L128–160 (AppendOnlyLineage) |

#### M6-5 — Mapped admission surface + CR-9 deltas

| Dimension | Trace |
|---|---|
| Specification(s) | :8:1 D-4 (stage representation); :8:3 D-2 §3 (V-1..V-9 binding order); ECOS-CON-ADM-01 (admission conformance; duplicate/collision ET-1); INV-8-11..8-14 (pipeline-only persistence; denials persist nothing) |
| Implementation(s) | `validatePosture` — V-2 carriage floor (F-2 FF-9 / F-3 FF-3), V-3 references (F-4 FF-8), V-4 must-not-travel (F-5 FF-9), V-5 absence guarantees (F-6 FF-8), V-6 lineage obligation, V-7 source completeness (F-9), V-9 integrity-context presence (F-11); `Path.Admit` — Construct → Validate → certified pipeline (contract conformance, arbitration F-7, Layer-A gate, consumed unchanged) → Coerce (V-8 round-trip F-10, V-9 digest verifiability) |
| Evidence | :8:9 D-2 (admission realisation record); CR-9 delta register — `ECOS-F-8-9-cr9-delta-register.md` ΔR-1..ΔR-9 extending the :8:3 Δ1..Δ8 register into realisation (register stays Revision 14, additive in-14); D-9 ADMIT transcript (V-1..V-9 traversed; F-7 live refusal witnessed) |
| Test(s) | Admission failure family: F-1 (L206), F-3 (L214), F-2 domain (L222), F-2 lineage (L230), F-4 untyped (L239), F-4 locator (L247), F-4 discovery expression (L256), F-5 (L264), F-6 (L272), F-7 duplicate (L280), F-9 (L292), F-11 (L300) |
| Repository reference(s) (verified) | `internal/understanding/admission.go` L39–40 (ff8/ff3), L42–98 (validatePosture, V-2..V-9 in order); `internal/understanding/artefact.go` L84–134 (Admit with stage commentary L88–101), L155–164 (persist), L381–391 (roundTrip, V-8) |

#### M6-6 — Discovery candidate sets only; ADR-0156 prohibitions

| Dimension | Trace |
|---|---|
| Specification(s) | INV-8-19 (no discovery expression persisted); INV-8-18 (typed L2 linkage only); INV-8-20 (no persisted locator / no cached resolution); :8:1 D-2 §1 (determinism-of-intent); ADR-0156 prohibitions consumed |
| Implementation(s) | `isDiscoveryExpression` (wildcard/filter/expansion forms never appear in persisted references); `checkReferences` refuses discovery-expression identifiers (L129–134) and persisted locators (L136–141); `Resolver.ResolveReference` refuses the same forms at the crossing (BV-6/IX-5); `InteractionGate.LinkTypedReference` refuses IX-5 |
| Evidence | **EB-5** (typed-reference linkage: `discovery_expression_persisted: false`; `persisted_locator: false`; `cached_resolution: false`); **E-4** resolution-miss path |
| Test(s) | `TestAdmitF4DiscoveryExpressionReference`; `TestAdmitF4LocatorCarryingReference` L247; `TestResolveReferenceTypedAndRefusesProhibitedForms`; `TestBoundaryLinkTypedReference` |
| Repository reference(s) (verified) | `internal/understanding/admission.go` L129–141 (refusals inside checkReferences), L161–172 (isDiscoveryExpression); `internal/understanding/resolve.go` L62–76 (ResolveReference; INV-8-19 refusal at L67–70); `internal/understanding/boundary.go` L108–123 (LinkTypedReference) |

#### M6-7 — Resolution exclusively through the Registry Seam

| Dimension | Trace |
|---|---|
| Specification(s) | :8:1 D-5 (resolution pathways); :8:7 D-1 (seam-consumption baseline: RG-1 exact, FF-4-only, no silent fallback, ambiguity cannot resolve — AC-8-7-3 by construction); ADR-0153; D-REAL-LAT-13 (certified) |
| Implementation(s) | `Resolver` over the constructed local seam — no alternative resolution source, no second route, no cached resolution state, no persisted locator; `Resolve` surfaces the seam's typed failures verbatim; `FF4Only` constant (FF-3 structurally unreachable; drift construction-refused); seam pinned at `RegisterRevision = 14` with construction-time drift refusal |
| Evidence | **E-2** (resolution-bearing trace corpus: resolution exercised at the pinned revision 14 through the seam, RG-1 and resolved class per trace, `outcome_persisted: false` throughout); live transcript `RESOLVE: ECOS-UNDERSTANDING -> … (RG-1 at revision 14)` and `RESOLVE: FA-ASSERTION -> … (RG-1 at revision 14)` (2026-11-27) |
| Test(s) | `TestResolveClassDesignationsThroughSeam`; `TestResolveReferenceTypedAndRefusesProhibitedForms`; `TestResolveUnknownClassFailsTyped` |
| Repository reference(s) (verified) | `internal/understanding/resolve.go` L11–35 (seam-only posture; NewResolver refuses nil seam), L37–53 (Resolve), L94–99 (FF4Only); `internal/registryseam/seam.go` L54–58 (`const RegisterRevision = 14`), L187–192 (construction fails closed on revision drift); `cmd/understanding/main.go` L63 (path constructed at `registryseam.RegisterRevision`), L106–114 (resolution loop) |

#### M6-8 — Trust Layer-B only: evaluated at use, never cached, never propagated

| Dimension | Trace |
|---|---|
| Specification(s) | INV-8-26 (no trust storage), INV-8-27 (evaluation-only-at-use), INV-8-28 (zero propagation), INV-8-29 (Layer-A absence); :8:7 D-2 §4 four-phase lifecycle (SP-6: No Trust State → Resolution → Use-Time Evaluation → Trust Disposal); ADR-0157 (MUST-NOT-travel); RP-5/RP-6 (replay re-evaluates; verdicts never replayed) |
| Implementation(s) | `EvaluateAtUse` over the five D-3 inputs (Current Context, Policy, Access, Compatibility, Authority Trust); missing information defaults failure; denial conditions refuse FF-10; verdict is a condition, never a record — discarded at post-use; `V-4 must-not-travel` scan (`trustMarkers`) refuses trust content in any carriage surface; replay P-3 re-evaluates at the replay use point, verdict never carried in the report |
| Evidence | **E-3** (trust-at-replay-use-point corpus: `trust_evaluated_at_use: true`; `verdict_discarded_at_post_use: true`; `trust_state_across_run: zero`; `verdicts_replayed: false`); **EB-6** (trust boundary integrity: zero propagation, zero storage record and cache, use-time only, Layer-A absent); live transcript `TRUST: evaluated at use; permitted=true; verdict discarded at post-use` (2026-11-27) |
| Test(s) | `TestTrustEvaluateAtUsePermits`; `TestTrustMissingInputRefuses`; `TestTrustDenialConditionRefuses`; `TestFF9AsCause`; `TestReplayTrustRefusalIsFM4`; `TestAdmitF5MustNotTravel` L264 |
| Repository reference(s) (verified) | `internal/understanding/trust.go` L9–20 (stateless lifecycle header), L35–54 (Verdict condition-not-record; FF10; ErrTrustRefusal), L74–94 (EvaluateAtUse); `internal/understanding/admission.go` L174–206 (trustMarkers; checkMustNotTravel); `internal/understanding/replay.go` L152–162 (P-3); `internal/understanding/evidence.go` L115–139 (TrustEvidenceE3); `cmd/understanding/main.go` L118–122 |

#### M6-9 — Provider equivalence preserved

| Dimension | Trace |
|---|---|
| Specification(s) | INV-8-24 (provider-independent replay); ECOS-CON-ADM-01 §2A; CP4-C6 (provider and restart certification — re-demonstrated with the extension in place, :8:1 D-7 §2); :8:9 D-7 provider framework (REAL-5; disposes F9-FC6 within ECOS-F:8; onboarding out of scope per commission §4) |
| Implementation(s) | `Producer` interface (deterministic produce over pinned inputs; no fallback producer); `ProviderIdentity` (declared coordinates; incomplete identity cannot pin replay inputs — FM-1 posture); `Registry` (register/lookup/duplicate refusal, fail closed); `ComputeDigest` is provider-independent (CP4-C6 posture at L329–335); no provider semantics added anywhere in the class |
| Evidence | **E-5** (provider-independence: per-provider ride digests compared in sorted key order; identical digests across rides evidence independence). Accepted :8:9 run recorded `filesystem-ride` = `replay-ride` = `e38956dac9b81ce1…`; the verification run of 2026-11-27 reproduced the same carried digest (`INSPECT: … carried digest e38956dac9b81ce1…`) and the byte-identical evidence package |
| Test(s) | `TestProviderRegistryRegisterLookupDuplicate`; `TestReplayNoProducerIsFM1` L472 |
| Repository reference(s) (verified) | `internal/understanding/provider.go` L17–50 (ProviderIdentity; ProductionInput), L62–77 (Producer interface), L99–135 (Register/Lookup/Registered); `internal/understanding/admission.go` L329–335 (provider-independence posture comment on ComputeDigest); `cmd/understanding/main.go` L289–293 (E-5 rides assembled from the persisted carriage and the replay re-execution) |

#### M6-10 — Deterministic Replay + Engram Boundaries demonstrated and certified

| Dimension | Trace |
|---|---|
| Specification(s) | Replay half: :8:5 D-7 §3 (E-1..E-5 = DP-5-5-a..e); replay obligations RP-1..RP-6; replay phases P-1..P-4; failure model FM-1..FM-5; INV-8-21/8-22/8-23/8-25. Engram half: :8:6 D-7 §4 (EB-1..EB-8, union of AD-4 + DP-6-5 readings); B-1..B-5 (canonical per AUTHORITY-RC-8-6-1-DISPOSITION-01); IP-1..IP-6; IX-1..IX-8; BV-1..BV-12; EC-1..EC-4; INV-8-15/8-16/8-17/8-18/8-25 |
| Implementation(s) | `Replay` (P-1..P-4; FM-1..FM-5 typed refusals; E-1 produced on completion; no partial claim — FM-3); `BoundaryRefusal` IX-1..IX-8 each carrying its BV realisation; `InteractionGate` (ConsumeAsInput IP-1; LinkTypedReference IP-2; ObserveProvenance IP-3 with BV-11 FF-9 floor observability; Escalate EC-1..EC-4 routing); the 13 evidence builders (E-1..E-5, EB-1..EB-8) and the CLI that assembles the corpus from a live run |
| Evidence | **Replay half: E-1..E-5 all five produced** (:8:9 D-8 §3; D-9 §3.3). **Engram half: EB-1..EB-8 all eight produced** (:8:9 D-8 §4; D-9 §3.3). The corpora are distinct obligations assembled separately (:8:5 D-7 §6; :8:6 D-7 §6); the shared seam is INV-8-25 — E-3 and EB-4 witness it from opposite sides, neither redefining it. 13-item corpus, byte-identical across runs (accepted :8:9 SHA-256 `c853e692…`; reproduced 2026-11-27, §4) |
| Test(s) | Replay family: `TestReplayHappyPathDigestMatch` L409, `TestReplayUnpinableInputIsFM1` L432, `TestReplayNoPinsIsFM1` L439, `TestReplayProvenanceIncompletenessIsFM5` L446, `TestReplayTrustRefusalIsFM4` L453, `TestReplayMismatchIsFM2` L461, `TestReplayNoProducerIsFM1` L472, `TestReplayResolvesReferencesThroughSeam` L478. Boundary family: `TestBoundaryConsumeAsInputIsReadOnly` L494, `TestBoundaryLinkTypedReference` L506, `TestBoundaryObserveProvenance` L520, `TestBoundaryEscalationRouting` L539, `TestIXRefusalsCarryBVRealisations` L553. Evidence family: `TestEvidenceCorpusComplete` L597 (all 13 IDs; deterministic render), `TestEvidenceBuildersRefuseInvalidInputs` L658 |
| Repository reference(s) (verified) | `internal/understanding/replay.go` L32–38 (FM-1..FM-5), L83–182 (Replay P-1..P-4); `internal/understanding/boundary.go` L47–83 (IX-1..IX-8 refusals), L89–164 (InteractionGate), L166–185 (Escalate); `internal/understanding/evidence.go` L52–202 (E-1..E-5 builders), L204–367 (EB-1..EB-8 builders); `cmd/understanding/main.go` L149–167 (evidence assembly; `EVIDENCE: 13 items (E-1..E-5, EB-1..EB-8)`), L245–316 (evidencePackage assembly order) |

### 3.3 Evidence-grade honesty statement

Per commission instruction ("where a milestone rests on
accepted-preparatory vs behaviourally-demonstrated evidence, say which"):

- **Specification layer** (SP-1..SP-7; V-1..V-9; PR-1..PR-6; CS-1..CS-10;
  RP-1..RP-6; FM-1..FM-5; B-1..B-5; IP-1..IP-6; IX-1..IX-8; BV-1..BV-12;
  INV-8-1..INV-8-29): **accepted specification grade** (:8:1..:8:7, each
  COMPLETE · ACCEPTED per AUTHORITY-ECOS-F-8-9-REVIEW-01 §4).
- **Implementation and evidence layer** (M6-1..M6-10 realisations; E-1..E-5;
  EB-1..EB-8): **behaviourally demonstrated grade, accepted** —
  AUTHORITY-ECOS-F-8-9-REVIEW-01 RF-8 accepts the production of E-1..E-5 and
  EB-1..EB-8 and finds reproducible evidence generation demonstrated. The
  AP-6 caveat is honoured: no demonstration-grade machinery is claimed as
  certified capability (:8:9 D-8 §7).
- **M6-10 specifically**: demonstrated **yes**; **certified NO** — final
  M6-10 certification is expressly withheld to the Authority (:8:5 D-7 §5;
  :8:6 D-7 §6 completion models; :8:9 D-10 §5 row M6-10).
- No milestone in M6-1..M6-10 rests solely on accepted-preparatory
  (specification-only) evidence: every milestone has a populated
  implementation, evidence and test trace in §3.1/§3.2, verified against
  repository truth on 2026-11-27.

## 4. Verification Record

All commands run in the `lattice` implementation repository on
**2026-11-27**. No repository file was written or modified; the evidence
regeneration wrote only to a temporary directory outside the repository.

| Command | Result |
|---|---|
| `go build ./...` | **PASS** — clean build, no diagnostics |
| `go vet ./...` | **PASS** — no findings |
| `go test ./internal/understanding/...` | **PASS** — `ok github.com/chorais/lattice/internal/understanding 0.587s` (40 tests, `understanding_test.go`, 706 lines) |
| `go run ./cmd/understanding -evidence-out /tmp/d1-evidence-check` | **PASS** — `UNDERSTANDING: PASS`; live lifecycle ADMIT/INSPECT/RESOLVE/TRUST/REPLAY/USE all succeeded; `RESOLVE … (RG-1 at revision 14)`; `REPLAY … digest match=true`; `EVIDENCE: 13 items (E-1..E-5, EB-1..EB-8)`; output `/tmp/d1-evidence-check/evidence-package.yaml` exists (6,196 bytes) |
| Reproducibility cross-check | SHA-256 of the regenerated evidence package: `c853e69250984a1469df5ef2d691cf150b8d649bbca3e0ce59fd363164df8a26` — **byte-identical** to the digest recorded in :8:9 D-8 §6 (verified reproducibility, REAL-3/AC-8-9-10). Regenerating evidence to a temp directory is verification, not new evidence |
| File inventory | `internal/understanding/` contains exactly the 11 claimed files; `wc -l`: admission.go 443, artefact.go 197, boundary.go 195, evidence.go 367, identity.go 80, provenance.go 161, provider.go 135, replay.go 242, resolve.go 104, trust.go 122, understanding_test.go 706; `cmd/understanding/main.go` 316 |
| Repository-truth spot checks | `internal/registryseam/seam.go` L58: `const RegisterRevision = 14` (register pinned at Revision 14; construction refuses drift, L187–192). `internal/contract/gen/latticecontracts_gen.go` L94–114: generated `Understanding` type, 19 fields |

Every repository reference in §3 was verified by direct file reading on
2026-11-27 (AC-8-10-8). Where the prior :8:9 deliverables cited line ranges
(e.g. `evidence.go` builder ranges, `admission.go` L129–135 and L329–335,
`understanding_test.go` L597–656), those citations were re-verified and
found accurate.

## 5. Traceability completeness vs AC-8-10-1..AC-8-10-3

| Criterion | Disposition | Evidence |
|---|---|---|
| **AC-8-10-1** — All E-1..E-5 evidence assembled | **TRACED — complete** | E-1 → M6-2/M6-10 (§3.2 M6-2); E-2 → M6-7/M6-10 (§3.2 M6-7); E-3 → M6-8/M6-10 (§3.2 M6-8); E-4 → M6-2/M6-4/M6-6/M6-10 (failure-path corpus, `evidence.go` L145–173, instantiated `main.go` L277–284); E-5 → M6-9/M6-10 (§3.2 M6-9). All five rest on accepted, reproduced, repository-verified evidence (:8:9 D-8 §3; :8:9 REVIEW RF-8) |
| **AC-8-10-2** — All EB-1..EB-8 evidence assembled | **TRACED — complete** | EB-1 → M6-1/M6-10 (construction separation, `evidence.go` L212–227); EB-2 → M6-3 (no governance effect, L232–245); EB-3 → M6-3 (consumable-without-conferral, L251–264); EB-4 → M6-10 (replay/boundary separation via shared seam INV-8-25, L269–289); EB-5 → M6-6/M6-7 (typed-reference linkage, L295–311); EB-6 → M6-8 (trust boundary integrity, L317–333); EB-7 → M6-4 (provenance boundary integrity, L338–350); EB-8 → M6-10 (ambiguity routing, L356–367). All eight rest on accepted, repository-verified evidence (:8:9 D-8 §4; :8:9 REVIEW RF-8) |
| **AC-8-10-3** — Every M6-1..M6-10 claim supported by traceable evidence | **TRACED — complete** | §3.1 maps all ten milestones to specifications, implementations, evidence, tests and verified repository references; §3.2 details each. No milestone lacks a populated row in any column. No certification gap was identified in assembly (AC-8-10-6 observation: none found at this grade; residual gaps are for :8:V-01 to test, not for this matrix to assert away) |

Supporting criteria touched by this deliverable: AC-8-10-4 (M-6 achievement
traceability — AD-7 of AUTHORITY-ECOS-F-8-9-REVIEW-01 with the §3.1 estate),
AC-8-10-5 and O-3 (CP4-C1..CP4-C8 floor contact rows consumed from :8:1
D-7 §2 and re-demonstrated per :8:9 D-10 §5), AC-8-10-8 (repository-truth
references verified — §4), AC-8-10-9/AC-8-10-10 (no implementation, no
doctrine change — this deliverable writes one file and modifies nothing).

## 6. Non-Claims

- **Final certification of M6-1..M6-10 remains an Authority act.** This
  matrix assembles and traces accepted evidence; it certifies nothing.
  Milestone certification, CP-4 extension finality and any closure posture
  are reserved to the Programme Authority.
- **Independent Validation is ECOS-F:8:V-01 and was NOT performed here.**
  The commission (§2, §7) expressly forbids validation work in ECOS-F:8:10;
  AUTHORITY-ECOS-F-8-9-REVIEW-01 AD-10 records :8:V-01 as unavailable until
  certification assembly completes. Nothing in ECOS-F:8 is Validated. The
  verification runs in §4 are repository-truth proofs, not independent
  validation.
- **Evidence grade is behavioural demonstration, accepted — not certified
  grade** (AP-6; :8:9 D-8 §7; §3.3 above). No demonstration-grade machinery
  is claimed as certified capability.
- **No new evidence was created.** The temp-directory regeneration
  (`/tmp/d1-evidence-check/`) is a verification act reproducing the accepted
  corpus byte-identically; nothing was written into the `lattice` repository
  or into this programme's evidence estate by this work unit.
- **No doctrine, architecture, ADR, D-CON, certification-floor or boundary
  definition was modified or determined.** The accepted corpus is consumed
  closed and governing. Register remains **Revision 14**. The accepted
  determination **no CP-5** is preserved. CP4-C1..CP4-C8 remain the governing
  floor. **B-1..B-5** are the sole canonical boundary identifiers
  (AUTHORITY-RC-8-6-1-DISPOSITION-01); DP-6-5 rows are source mappings only.
- The thirteen standing pauses remain **UNLIFTED**.

*End of D-1.*

**ECOS-F-8-10-d1-certification-traceability-matrix.md — D-1 of ECOS-F:8:10
(Certification Evidence Assembly), authored under
AUTHORITY-ECOS-F-8-10-COMMISSION-01, dated 2026-11-27.**
