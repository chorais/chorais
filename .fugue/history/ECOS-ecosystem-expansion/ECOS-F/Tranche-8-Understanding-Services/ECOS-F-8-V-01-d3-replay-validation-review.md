# ECOS-F:8:V-01 — D-3 Replay Validation Review

> Work unit: **ECOS-F:8:V-01** — Independent Validation.
> Commission: **AUTHORITY-ECOS-F-8-V-01-COMMISSION-01** (verbatim at this
> directory). Deliverable: **D-3** — Replay Validation Review
> (validation questions **VQ-3** and **VQ-8**). Date: **2026-11-27**.
> Status: **COMPLETE — NO BLOCKER; 4 MAJOR, 4 MINOR, 3 OBSERVATION
> challenges raised.**
>
> **INDEPENDENT VALIDATION record.** This review CHALLENGES the accepted
> replay certification claims; it does not confirm them. It is read-only
> over the repository: no implementation, doctrine, evidence or
> certification-policy change was made; no pause was lifted; no closure
> action was performed; nothing was written inside the lattice project.
> No certification is conferred here; final determination authority rests
> with D-6 (Validator Determination Package) and the Authority.

---

## 1. Questions answered

- **VQ-3** — Are replay obligations correctly implemented? (commission
  §3 VQ-3). Answered directly in §6 after the obligation-by-obligation
  verification of §4 and the challenges of §5.
- **VQ-8** — Do the four execution observations recorded during :8:9
  require corrective action? Answered per observation in §5.

## 2. Sources consumed

| Source | Consumed content |
|---|---|
| `ECOS-F-8-5-d1-deterministic-replay-specification.md` | RP-1..RP-6; replay inputs (pinned set); phases P-1..P-4; §7 prohibitions |
| `ECOS-F-8-5-d2-replay-identity-equivalence-model.md` | Fourfold replay identity; byte-identity surface; acceptable/unacceptable variance; comparison semantics |
| `ECOS-F-8-5-d6-replay-failure-catalogue.md` | FM-1..FM-5 typed fail-closed classes; precedence and exactly-once; fail-closed summary |
| `ECOS-F-8-5-d7-m6-10-evidence-model.md` | E-1..E-5 replay-half evidence definitions (DP-5-5-a..e); production requirements |
| `ECOS-F-8-9-d5-replay-realisation.md` | Accepted realisation record (RF-5) with code/test locators |
| `ECOS-F-8-9-execution-record.md` §6 | The four execution observations, verbatim |
| `ECOS-F-8-10-d3-replay-certification-package.md` | Assembled corpus claims; repository proofs; style exemplar |
| `AUTHORITY-ECOS-F-8-9-REVIEW-01.md` RF-5 | Replay realisation accepted; "no departure from the accepted replay doctrine" |
| Lattice implementation (read in full) | `internal/understanding/replay.go`, `trust.go`, `evidence.go`, `boundary.go`, `identity.go`, `provider.go`, `resolve.go`, `admission.go`, `provenance.go`; `internal/registryseam/seam.go`; `internal/understanding/understanding_test.go`; `cmd/understanding/main.go` |

## 3. Verification Record

All runs dated **2026-11-27**, executed from the lattice root
`/Users/calum.shaw-mackay/dev/lattice`. Read-only discipline: commands
were read-only or wrote to `/tmp` only; **no lattice file was created,
modified or deleted**.

| # | Verification | Command | Result |
|---|---|---|---|
| V-1 | Replay-relevant tests | `go test ./internal/understanding/... -run 'Replay\|FM\|Trust\|Resolve' -count=1 -v` | **13 PASS / 0 FAIL** (`ok … 0.259s`) |
| V-2 | Full understanding suite | `go test ./internal/understanding/... -count=1 -v` | **40 PASS / 0 FAIL** (`ok … 0.364s`) |
| V-3 | Static analysis | `go vet ./internal/understanding/... ./internal/registryseam/...` | **PASS** (no findings) |
| V-4 | CLI demonstration | `go run ./cmd/understanding -evidence-out /tmp/v01-d3-ev` | **exit 0; `UNDERSTANDING: PASS`; `REPLAY … digest match=true`; `EVIDENCE: 13 items (E-1..E-5, EB-1..EB-8)`; 13 `id:` rows in `evidence-package.yaml`; `digest_match: true` at package line 8** |

**Test functions verified (the 13 in V-1, all PASS):**
`TestReplayHappyPathDigestMatch`, `TestReplayUnpinableInputIsFM1`,
`TestReplayNoPinsIsFM1`, `TestReplayProvenanceIncompletenessIsFM5`,
`TestReplayTrustRefusalIsFM4`, `TestReplayMismatchIsFM2`,
`TestReplayNoProducerIsFM1`, `TestReplayResolvesReferencesThroughSeam`,
`TestTrustEvaluateAtUsePermits`, `TestTrustMissingInputRefuses`,
`TestTrustDenialConditionRefuses`,
`TestResolveClassDesignationsThroughSeam`,
`TestResolveReferenceTypedAndRefusesProhibitedForms`,
`TestResolveUnknownClassFailsTyped` (13 counted: 7 Replay, 3 Trust,
3 Resolve). Supporting suite tests also read and relied on:
`TestEvidenceCorpusComplete`, `TestEvidenceBuildersRefuseInvalidInputs`,
`TestBoundaryObserveProvenance`, `TestFF9AsCause`.

## 4. VQ-3 — obligation-by-obligation verification

### 4.1 RP-1..RP-6 against `replay.go`

| Obligation | Realised code path (verified by read) | Real test relied on | Verdict |
|---|---|---|---|
| **RP-1** replay reproduces the artefact; never mints | `Replay` P-2 re-execution L129–150; re-produced record digest-computed L145–150; `ReplayReport.Identity` L44–46 with identity from the replayed value | `TestReplayHappyPathDigestMatch` L409–430 (digest match, 4 phases, identity reproduced) | **Implemented** |
| **RP-2** replay reproduces provenance, never rewrites | `reproduced := a` with only the three descriptive sequences replaced L139–144 — the admitted baseline chain is carried unchanged (CR-5; DP-5-4-e) | `TestReplayHappyPathDigestMatch` (digest equivalence includes provenance carriage in the digest input, `admission.go` L324–356) | **Implemented** (see CH-4 on comparison scope) |
| **RP-3** replay reproduces references, never re-mints | reference carriage re-carried via `a.SourceKnowledge/Evidence/Supersedes/DerivedFrom/UnderstandingReferences/BoundaryReferences` group L115–125; no re-minting path exists | `TestReplayResolvesReferencesThroughSeam` L478–490 | **Implemented** |
| **RP-4** replay reuses Registry Seam resolution requirements | P-1 loop calls `resolver.ResolveReference(ref)` per reference L115–125 through `Resolver` → `seam.Resolve` (`resolve.go` L45–76); no cached resolution, no locator, FF-4-only (`seam.go` L108–113) | `TestReplayResolvesReferencesThroughSeam` (resolvable carriage completes; unresolvable carriage → FM-1) | **Implemented conditionally** — resolver is optional (CH-1, MAJOR) |
| **RP-5** replay re-executes Layer-B trust at the replay use point | P-3 `EvaluateAtUse(useInputs)` L152–162; refusal typed FF-10 (`trust.go` L49, L54) wrapped as FM-4 | `TestReplayHappyPathDigestMatch` (RP-5 marker true); `TestReplayTrustRefusalIsFM4` L453–459 | **Implemented** |
| **RP-6** trust verdicts never replayed | no verdict is read anywhere in `Replay`; the fresh verdict is discarded at L157 (value unused); `ReplayReport` L43–67 carries **no verdict field** — only the boolean fact `TrustReevaluatedAtReplayUsePoint` L59–63 | structural (no field to test); behaviour via `TestReplayTrustRefusalIsFM4`; verdict-free rendering exercised in `TestEvidenceCorpusComplete` | **Implemented — confirmed verdict-free** |

### 4.2 The nine R-2 pinned inputs

`pinnedInputKeys` (`replay.go` L73–76) carries exactly the nine :8:0 D-7
keys: knowledge-state, perspective, lens-chain, reasoning-goal, strategy,
provider, provider-version, model-version, context. P-1 refuses FM-1 if
any is absent from the replay-pin carriage (L105–110; never approximated
or substituted); `readPins` L186–236 enforces non-empty scalars and a
sequence-of-non-empty-scalars lens chain, typed FM-1. Tests:
`TestReplayUnpinableInputIsFM1` (deleted pin), `TestReplayNoPinsIsFM1`
(absent pins). **Implemented.**

### 4.3 P-1..P-4 phases

| Phase | Verified behaviour | Locator | Test |
|---|---|---|---|
| P-1 pinning validation | pins present → FM-1; digests present → FM-1; observability floor → FM-5; nine keys present → FM-1; pin shapes via `readPins` → FM-1; reference carriage re-resolved → FM-1 | `replay.go` L86–127 | `TestReplayUnpinableInputIsFM1`, `TestReplayNoPinsIsFM1`, `TestReplayProvenanceIncompletenessIsFM5`, `TestReplayResolvesReferencesThroughSeam` |
| P-2 re-execution | nil producer → FM-1 ("no implicit provider"); production failure → FM-1 ("no fallback producer"); digest computed | `replay.go` L129–150 | `TestReplayNoProducerIsFM1`; happy path |
| P-3 replay-time trust evaluation | `EvaluateAtUse` re-evaluated; nil/empty D-3 inputs refuse (missing information defaults failure — `trust.go` L85–92), so trust cannot be skipped by passing empty inputs; refusal → FM-4 | `replay.go` L152–162 | `TestReplayTrustRefusalIsFM4`; `TestTrustMissingInputRefuses` |
| P-4 comparison and evidence | carried vs recomputed digest; mismatch → FM-2 (never retried, degraded or repaired); match → exactly one E-1 item appended after completion | `replay.go` L164–181 | `TestReplayMismatchIsFM2`; `TestReplayHappyPathDigestMatch` |

**Implemented** — subject to CH-4 (comparison scope) and CH-5 (P-1 floor
subset).

### 4.4 FM-1..FM-5 typed fail-closed handling

| Class | Realised refusal path (verified) | Named test relied on | Verdict |
|---|---|---|---|
| FM-1 replay refusal | absent/empty pins L92–95; absent digests L96–99; unpinable key L105–110; malformed pin (`readPins` L186–236); unresolvable reference L115–125; nil producer L132–134; production failure L135–138 | `TestReplayUnpinableInputIsFM1`, `TestReplayNoPinsIsFM1`, `TestReplayNoProducerIsFM1`, `TestReplayResolvesReferencesThroughSeam` (L485–489) | **Implemented** |
| FM-2 replay mismatch | digest divergence L169–174 — typed ET-1, no retry/degrade/repair; posture var `ErrReplayNeverRepaired` L238–242 | `TestReplayMismatchIsFM2` L461–470 | **Implemented** |
| FM-3 replay incompleteness | structural: every failure path returns before P-4; evidence appended only after P-4 completes L176–180 | **No named test** — failure-path tests assert the typed error but never assert the empty evidence list / incomplete phases (CH-7) | **Implemented structurally; untested directly** |
| FM-4 trust-evaluation divergence | trust refusal at the replay use point → typed ET-1 class FM-4 L157–160; no verdict persisted or propagated | `TestReplayTrustRefusalIsFM4` L453–459 | **Implemented** (see Obs 4 determination) |
| FM-5 provenance incompleteness | unanswerable carriage floor at P-1 → typed ET-1 class FM-5 L100–103 via `validatePostureFloorObservability` (`boundary.go` L150–164); chain never rewritten | `TestReplayProvenanceIncompletenessIsFM5` L446–451 — **deletes `Authority` (PR-1), not domain**, as recorded | **Implemented** (see CH-5 on floor subset) |

All five classes are typed ET-1, loud, fail-closed and recorded nowhere —
the Conditions-Not-Records posture holds at the replay layer.

### 4.5 Verdict-free replay reporting and RP-6

`ReplayReport` (`replay.go` L43–67) was read field-by-field: identity,
phases completed, pinned inputs, carried/recomputed digests, digest-match
boolean, the RP-5 boolean fact, and the E-1 evidence item. **No trust
verdict, grant, interpretation or acceptance decision exists on the
report or in any E-item payload.** The E-1/E-3 payloads
(`evidence.go` L60–72, L127–138) carry posture facts only. **Confirmed.**

### 4.6 Known code facts re-verified (regression check)

| Known fact | Re-verification |
|---|---|
| `carriageSurfaces(a)[0]` is Provenance-only; EB builders use `scanAllCarriage` | **Holds.** `carriageSurfaces` (`admission.go` L224–238) lists `{"Provenance", a.Provenance}` first; EB-1 (L214), EB-2 (L234) and EB-6 (L319) scan via `scanAllCarriage` (L255–262) over the whole carriage |
| The FM-5 replay test deletes `Authority`, not domain | **Holds.** `TestReplayProvenanceIncompletenessIsFM5` L448: `a.Authority = ""` |
| FF-3 structurally unreachable; FF-4 only reachable resolution class | **Holds.** `seam.go` L108–113 (consumed determination) and L190–193 (revision drift refused at construction, never surfacing as a resolution verdict) |

### 4.7 E-1..E-5 replay-half builders vs :8:5 D-7 §3

| ID | D-7 requires the builder to witness | Realised builder (verified) | Assessment |
|---|---|---|---|
| **E-1** deterministic replay demonstration (INV-8-22; DP-5-5-a) | byte-identical artefact by canonical-digest comparison | `ReplayEvidenceE1` (`evidence.go` L56–73): refuses a non-matching report (typed ET-1, FM-2 posture — demonstrated by `TestEvidenceBuildersRefuseInvalidInputs` L661–663); carries identity, both digests, `digest_match`, phases | **Conformant**, bounded by CH-4 (the comparison's four-surface scope) |
| **E-2** resolution-bearing trace corpus (INV-8-20; DP-5-5-b) | replay paths exercise resolution-bearing references at the pinned revision 14 through the seam; nothing persisted | `ResolutionEvidenceE2` (L79–104): requires ≥1 trace; carries per-trace class/regime/**revision**; stamps `outcome_persisted: false` and `pinned_revision: 14` (hardcoded, L98) | **Conformant at demonstration grade**; traces are caller-supplied (live seam outcomes in the CLI, `main.go` L260–273; hand-built in-test) and are not coupled to replay's own P-1 loop, which discards outcomes (CH-8) |
| **E-3** trust-at-replay-use-point corpus (INV-8-25/26/27; DP-5-5-c) | trust evaluated at replay-time use points, verdicts discarded, zero trust state | `TrustEvidenceE3` (L120–139): refuses 0 use points and a surviving-verdict assertion (FM-4 posture); payload is posture facts only, no verdict | **Conformant**; use-point count and discard flag are caller-asserted (`TrustEvidenceE3(1, true)` at `main.go` L274) — structural discard is real in `EvaluateAtUse`/`Replay` (CH-8) |
| **E-4** failure-path evidence (INV-8-23; DP-5-5-d) | the typed fail-closed paths demonstrated: unpinable → typed refusal; resolution miss → FF-4; Layer-B refusal → FF-10; unanswerable provenance → FF-9; mismatch → fail closed | `FailureEvidenceE4` (L145–167): requires ≥1 observation; stamps `fail_closed`/`nothing_persisted`/`condition_not_record` unconditionally | **Vocabulary conformant** (exactly the five required paths at `main.go` L277–285); the paths are **declared, not executed**, at corpus-build time — the genuine demonstrations live in the test suite (CH-6). The :8:10 D-3 claim that the five paths are "instantiated at … `understanding_test.go` L621–624" is **inaccurate**: the test instantiates only two of five |
| **E-5** provider-independence evidence (INV-8-24; DP-5-5-e) | replay outcomes shown independent of **which provider persistence rides on** | `ProviderEvidenceE5` (L179–202): requires ≥2 rides; identical digests across the map → `identical_digests: true` | **Materially weaker than the consumed definition**: the CLI's two "rides" (`main.go` L286–294) are the persisted carriage digest and the replay re-execution digest — both on the **same single fs provider**. No provider is varied anywhere in the estate (provider onboarding excluded by commission restriction). E-5 as realised witnesses E-1's result a second time, not INV-8-24's provider dimension (CH-3, MAJOR) |

## 5. VQ-8 — the four :8:9 execution observations

### Observation 1 — Revision-14 conformance is structural (seam construction pinning, `seam.go` L190–193)

**Independent determination: CORRECT; corrective action NOT REQUIRED.**
Verified: `seam.New` refuses any register source whose revision is not
the pinned `RegisterRevision = 14` (`seam.go` L54–57, L186–193); the
constructed seam is immutable and every resolution consults the pinned
revision (`seam.go` L161–166); drift between the register declaration
and generated contract data is refused at construction (L207–221); FF-3
is structurally unreachable (L108–113). Per-call re-assertion would add
nothing: the construction refusal is fail-closed and earlier than any
resolution. Structural conformance at construction is the stronger
posture, and it is the posture the consumed doctrine describes.

### Observation 2 — Replay P-1 floor check reuses the observability floor; full admission floor enforced at admission

**Independent determination: behaviour as described CONFIRMED, and
defensible for admitted artefacts — but the gap against :8:5 D-1 §6 P-1
is real. Corrective action: RECOMMENDED (tracked as CH-5).**
Verified: replay's P-1 floor check (`replay.go` L100–103) delegates to
`validatePostureFloorObservability` (`boundary.go` L150–164), which
answers only PR-1 (Authority), PR-3 (lineage) and PR-6 (production
digest). The full admission floor additionally answers PR-2 (domain),
PR-4 (evidence/source references) and PR-5 (authority-posture)
(`provenance.go`); replay performs **no** check on those three, and
`Replay` accepts an arbitrary `gen.Understanding` value with no
admission linkage. For the intended posture (replay of an admitted
artefact, as the CLI does at `main.go` L92/L99/L129) the full floor is
guaranteed upstream and the R-2 nine-key checks cover the
replay-required input set — the observation's reasoning holds. But the
consumed P-1 definition is "PR-1..PR-6 floor", and the realised check is
a strict subset for any caller that does not honour the admitted-input
discipline. Fail-closed direction is preserved for everything the
digest comparison can see (a mutated record trips FM-2 when the
persisted record is supplied); the residual exposure is an unadmitted,
PR-2/PR-5-unanswerable value replaying to a self-consistent digest
match. Extension of the P-1 check to the full floor (or an explicit
admitted-input precondition) is low-cost and closes CH-5.

### Observation 3 — Replay re-resolution occurs when a resolver is supplied; callers must supply it

**Independent determination: behaviour as described CONFIRMED, and the
fail-closed property holds only on the supplied path — the unsupplied
path is fail-OPEN with respect to RP-4. Corrective action: RECOMMENDED
(tracked as CH-1).** Verified: the re-resolution loop runs only under
`if resolver != nil` (`replay.go` L115–125); with a nil resolver, an
artefact whose entire reference carriage could not resolve at Revision
14 completes replay and may report `digest match=true` with zero seam
exercise — RP-4 silently unexercised, with no report field recording
whether resolution occurred. When a resolver **is** supplied, the
fail-closed behaviour is exactly as consumed: any resolution failure is
a typed FM-1 (FF-4 posture), demonstrated by
`TestReplayResolvesReferencesThroughSeam` L484–489. The CLI always
supplies the resolver (`main.go` L129), so the demonstration estate is
conformant; the API boundary is not. Recommendation: require a non-nil
resolver whenever the reference carriage is non-empty, or record a
`ResolutionExercised` fact on the report so the RP-4 posture is
evidenced rather than assumed.

### Observation 4 — A lawful FF-10 trust refusal at the replay use point classifies as FM-4 (flagged for this validation's confirmation)

**DEFINITE ANSWER: the mapping is CONFIRMED CORRECT. Corrective action:
NOT REQUIRED.** Reasoning, independently derived from :8:5 D-6:

1. **Ownership precedence** (D-6 §2) owns the condition at the
   **trust layer** — the earliest applicable layer — and classifies it
   **exactly once**. The trust layer's typed class for the condition is
   FF-10 (`trust.go` L47–54); the replay-side typed condition wrapping
   it is FM-4 (`replay.go` L157–160), a "replay-side typed condition,
   owned by, and classified through, the consumed layer model" (D-6 §2).
   FF-10 is preserved verbatim inside the FM-4 condition detail, and the
   E-4 corpus records `layer-b-refusal → FF-10` separately — the
   classification is once per layer, not duplicated.
2. **FM-4 is the only replay class the catalogue places at the trust
   layer.** FM-1's named causes (D-6 §3) enumerate unpinable inputs,
   revision mismatch, resolution failure and unpinned ambient input — a
   trust refusal is none of these. FM-3 is a determinism-pathway /
   evidence-completeness condition, not a trust-layer condition; reading
   a lawful refusal as FM-3 would misplace ownership.
3. **The defensible reading of FM-4's definition holds.** "The replay
   run departs from the stateless Layer-B lifecycle obligations at
   replay-time use points — … an evaluation skipped or short-circuited"
   (D-6 §3 FM-4): a use-time lifecycle that ends in refusal has not
   completed the lifecycle to an Exercise Permitted outcome; the
   realisation's phrasing "did not complete the use-time lifecycle" is
   accurate to the realised lifecycle (`trust.go` L74–94).
4. **Fail-closed is fully preserved**: the run yields no valid
   determinism evidence, no partial claim, and no verdict is persisted
   or propagated — demonstrated by `TestReplayTrustRefusalIsFM4`.

Interpretive tension disclosed, not resolved away: D-6 §3 FM-4's
*named causes* enumerate lifecycle **process divergence**
(RT-1..RT-5 / RE-1..RE-7 violations), and a **lawful** refusal is not
literally a process divergence — the catalogue does not name the lawful-refusal
case explicitly. The mapping is therefore an interpretive extension of
FM-4, as the observation itself states. This validator confirms the
extension as **consistent with :8:5 D-6** and with the exactly-once,
earliest-layer ownership law, and records that no alternative class in
the closed five-class set fits better. No doctrine amendment is needed;
no corrective action is required. Should the Authority prefer the
strict-letter reading, the only candidate reinterpretation is FM-3 —
this validator assesses that as weaker (see point 2).

## 6. Challenges

Numbered, severity-rated, each with a corrective-action disposition.
No BLOCKER-level challenge was found.

| ID | Severity | Challenge | Evidence | Corrective-action disposition |
|---|---|---|---|---|
| **CH-1** | **MAJOR** | **RP-4 is fail-open at the API boundary: the replay re-resolution loop runs only `if resolver != nil` (`replay.go` L115–125). A caller supplying a nil resolver can obtain a completed, digest-matching replay with zero Registry Seam exercise — the consumed P-2 obligation ("every resolution-bearing use point re-resolves through the Registry Seam", :8:5 D-1 §6) is silently unexercised, and no report field records whether resolution occurred.** The RP-4 happy-path test (`TestReplayHappyPathDigestMatch` L411) itself exercises the nil-resolver path. | `replay.go` L115–125; :8:9 execution record obs 3; `TestReplayHappyPathDigestMatch` | **RECOMMENDED** — require a non-nil resolver when the reference carriage is non-empty, or surface a resolution-exercised fact on `ReplayReport`; add a test asserting the exercised posture |
| **CH-2** | **MAJOR** | **Canonical input digests are presence-checked only, never verified.** :8:5 D-2 §2 consumes PR-6's canonical input digests as "the change-detectability requirement", and :8:5 D-1 §6 P-1 requires verifying "canonical digests"; the realisation checks only that the map is non-empty (`replay.go` L96–99; `provenance.go` `pr6IntegrityContext` L91–100). Nothing anywhere binds pin values to the carried input digests: the fixture's `"sha256:"+repeat("aa",32)` and the CLI's `"sha256:register-baseline-14-demonstration"` are not digests of the pinned values, and no code path would notice. Input-drift change detection currently depends entirely on P-4 producer-output divergence (i.e. on producer input-sensitivity). Partial mitigation: `ReplayPins` and `CanonicalInputDigests` are folded into the production digest input (`admission.go` L324–356), so as-carried tampering trips FM-2 when the persisted record is supplied. | `replay.go` L96–99; `provenance.go` L91–100; `admission.go` L324–356; fixtures at `understanding_test.go` L101–103 and `main.go` L211–213 | **RECOMMENDED** — verify pin carriage against the canonical input digests at P-1, or record in the realisation doctrine that input digests are carried-as-assertion at this grade |
| **CH-3** | **MAJOR** | **E-5 does not demonstrate provider independence in the consumed sense.** :8:5 D-7 §3 E-5 requires "Replay outcomes shown independent of which provider persistence rides on" (INV-8-24; M6-9 continuity). The realised CLI rides (`main.go` L286–294) are the persisted-carriage digest vs the replay re-execution digest — both on the same single fs provider; no provider is ever varied. `ProviderEvidenceE5` (`evidence.go` L179–202) accepts any ≥2-entry map and stamps `identical_digests` — in `TestEvidenceCorpusComplete` L625 both entries are the **same digest literal**, so the in-test E-5 is trivially true. As realised, E-5 re-witnesses E-1's outcome rather than the INV-8-24 provider dimension. Mitigation present in doctrine: provider independence is realised at the `Producer` interface level (`provider.go` L62–77: the framework consumes the interface, never provider-specific machinery), and provider onboarding is excluded by commission restriction, so a genuine second-provider ride is not currently constructible. | `main.go` L286–294; `evidence.go` L179–202; `provider.go` L62–77; `understanding_test.go` L625 | **DEFER TO AUTHORITY** — the corrective action (a genuine two-provider-ride demonstration) collides with the no-provider-onboarding restriction; the Authority should either accept the interface-level independence reading of E-5 or re-scope the element |
| **CH-4** | **MAJOR** | **The P-4 comparison is self-referential over the caller-supplied value, so the four-surface byte identity of :8:5 D-2 §4 is witnessed only under caller discipline.** `reproduced := a` (`replay.go` L139) copies the caller's value and replaces only the three descriptive sequences; the carried-vs-recomputed digest comparison (L169–174) can therefore diverge **only** through producer output. Divergence on the provenance-chain-structure, identity-semantics and reference-set surfaces (:8:5 D-2 §7 items 2–4) is structurally invisible to the comparison, because both sides derive from the same value. :8:5 D-1 §6 P-4 requires comparison "against the original production's **persisted record**" — the API never retrieves one. The CLI satisfies the obligation (`main.go` L99 retrieve → L129 replay), so the demonstration is conformant; `TestReplayHappyPathDigestMatch` replays a never-admitted in-memory value. A caller supplying a mutated value with a recomputed digest obtains `digest match=true`. | `replay.go` L139–150, L169–174; `main.go` L99, L129; `understanding_test.go` L409–430 | **RECOMMENDED** — narrow the replay entry point to an admitted/retrieved record (or add a store-retrieval test and document the caller obligation) so the INV-8-22 comparison is anchored to a persisted original, per :8:5 D-1 §6 P-4 |
| **CH-5** | **MINOR** | P-1 floor check is a subset of the consumed "PR-1..PR-6 floor" (:8:5 D-1 §6 P-1): PR-2 (domain), PR-4 (evidence/source references) and PR-5 (authority-posture) are unchecked at replay (`boundary.go` L150–164 covers PR-1/PR-3/PR-6 only). Full floor enforced at admission; exposure limited to unadmitted values (see CH-4). | `replay.go` L100–103; `boundary.go` L150–164; `provenance.go` | **RECOMMENDED** — extend the P-1 check to the full floor, or record the admitted-input precondition in the realisation record (closes :8:9 obs 2's residual) |
| **CH-6** | **MINOR** | E-4 failure-path observations are **declared, not executed**, at corpus-build time: the CLI lists five literal `FailurePathObservation` values (`main.go` L277–285) and the builder stamps `fail_closed`/`nothing_persisted`/`condition_not_record: true` unconditionally (`evidence.go` L145–167). The genuine demonstrations exist only in the test suite. Additionally, the accepted :8:10 D-3 §3 states the five required paths are "instantiated at `main.go` L277–284 **and** `understanding_test.go` L621–624", but the test instantiates **only two** of the five paths (unpinable-input → FM-1; replay-mismatch → FM-2, L621–624) — the accepted package's repository-truth citation is inaccurate for the test side. | `main.go` L277–285; `evidence.go` L145–167; `understanding_test.go` L621–624; :8:10 D-3 §3 E-4 row | **RECOMMENDED** — correct the :8:10 D-3 citation through the established review mechanism, and extend `TestEvidenceCorpusComplete` to instantiate all five paths |
| **CH-7** | **MINOR** | **FM-3 (no partial claim) has no direct named test.** Every replay failure-path test asserts only the typed class; none asserts that `report.Evidence` is empty or that `PhasesCompleted` stops before P-4 — the consumed "no partial determinism claim" posture (:8:5 D-6 §3 FM-3, §5) is structural only (`replay.go` L176–180: evidence appended solely after P-4 completes). | `replay.go` L79–80, L126–181; failure-path tests L432–490 | **RECOMMENDED** — add assertions of empty evidence / incomplete phases to the existing failure-path tests (zero production risk) |
| **CH-8** | **MINOR** | Evidence builders are assertion-stamping surfaces: E-2 traces are caller-supplied structs (hand-built in `TestEvidenceCorpusComplete` L616–619) and are **not coupled to replay's own P-1 resolution loop**, which discards outcomes and produces no trace; `ResolutionEvidenceE2` hardcodes `pinned_revision: 14` (`evidence.go` L98) regardless of the per-trace `Revision` field; E-3's use-point count and discard flag are caller-asserted literals (`TrustEvidenceE3(1, true)` at `main.go` L274 and in-test). The CLI's E-2 traces are genuine live seam outcomes (L260–273), so the demonstration estate conforms; the builders themselves cannot distinguish asserted from observed. | `evidence.go` L79–104, L120–139; `main.go` L260–274; `understanding_test.go` L616–620 | **RECOMMENDED** (low priority) — derive E-2 traces from the replay run's own resolution outcomes, or record the assertion-grade posture of the builders in the evidence doctrine |
| **CH-9** | **OBSERVATION** | The nine R-2 inputs ride a dedicated `ReplayPins` map rather than literally within PR-3/PR-4 elements, while :8:5 D-1 §5 / DP-5-2-a phrase the requirement as "carried as provenance (PR-3 Lineage / PR-4 Evidence) or as a canonical digest" and :8:5 D-1 §5 states the historical pinning model "is realised through that carriage, **not alongside it**". The accepted realisation (:8:9 D-5 §3) and RF-5 ratify `ReplayPins` as the provenance carriage; `ReplayPins` is a scanned admission carriage surface and is digest-bound (`admission.go` L224–238, L324–356). Interpretive consistency point; this validator raises it and does not resolve it. | :8:5 D-1 §5; `replay.go` L69–76; `admission.go` | **DEFER TO AUTHORITY** (interpretive) |
| **CH-10** | **OBSERVATION** | :8:5 D-1 §6 P-3 says Layer B "re-evaluates from its D-3 inputs **reconstructed in the replay context**"; the realisation passes the caller-supplied `useInputs` verbatim to `EvaluateAtUse` (`replay.go` L157). This is **consistent** with :8:7 D-2 §4 doctrine (the D-3 inputs belong to the consuming context's use point and are never sourced from the artefact — there is nothing to reconstruct from pins), and empty/nil inputs fail closed to FM-4 (`trust.go` L85–92), so trust cannot be skipped. No corrective action. | `replay.go` L152–162; `trust.go` L22–33, L74–94 | **NOT REQUIRED** |
| **CH-11** | **OBSERVATION** | Within the FM-4 wrapper the FF-10 class is carried only as free text in the condition detail (`replay.go` L157–160), not as a structured field; the structured FF-10 classification survives solely via the E-4 `layer-b-refusal → FF-10` row. Exactly-once classification is preserved in substance (see Obs 4). Cosmetic; no corrective action. | `replay.go` L157–160; `evidence.go` L169–173; `main.go` L277–285 | **NOT REQUIRED** |

### Challenge summary

**0 BLOCKER · 4 MAJOR (CH-1..CH-4) · 4 MINOR (CH-5..CH-8) ·
3 OBSERVATION (CH-9..CH-11).** All four MAJOR challenges are
API-boundary / evidence-scope gaps whose demonstration-estate behaviour
is conformant; none was found to overturn an accepted demonstration, and
none reveals a trust-state leak, an untyped failure, a repair path, or
any other fail-closed violation.

## 7. Direct answer to VQ-3

**Are replay obligations correctly implemented? YES — within the
realised scope, with challenges.** Every accepted obligation maps to a
real code path in `internal/understanding/replay.go` (RP-1..RP-6 §4.1;
nine R-2 pins §4.2; P-1..P-4 §4.3; FM-1..FM-5 §4.4) and — with one
exception — to a real, passing, named test: FM-3 is implemented
structurally but has no direct named test (CH-7). Verdict-free replay
reporting and RP-6 are confirmed structurally (`ReplayReport` carries no
verdict field) and behaviourally; replay never reuses a trust verdict
anywhere in the realised surface. The E-1..E-5 builders exist, refuse
invalid inputs, and produce deterministic, reproducible items; E-1
through E-4 are conformant at demonstration grade, while **E-5 as
realised does not vary a provider and therefore witnesses the consumed
INV-8-24 provider dimension only via the interface-level independence
posture (CH-3, MAJOR)**. Execution on 2026-11-27: replay-relevant tests
**13 PASS / 0 FAIL**, full suite **40 PASS / 0 FAIL**, vet clean, and
the CLI demonstration reproduced **`REPLAY digest match=true`** with the
13-item package. **No BLOCKER-level challenge exists** (VQ-7, replay
half): no fail-closed violation, no trust replay, no repair path, no
revision drift was found. The four MAJOR challenges (CH-1..CH-4) are
caller-discipline and evidence-scope gaps that should be dispositioned —
by corrective action or by explicit Authority acceptance of the
disclosed posture — before the replay certification claim is treated as
closure-grade. Final determination authority rests with D-6 and the
Authority.

## 8. Non-Claims

- **No certification is conferred here.** This review challenges; it
  does not certify. The PASS/PASS-WITH-OBSERVATIONS/FAIL recommendation
  is issued through D-6 (Validator Determination Package), and final
  determination authority rests with the Authority.
- **Nothing was modified.** No lattice file was created, modified or
  deleted; all commands were read-only or wrote to `/tmp` only
  (`/tmp/v01-d3-ev`). The thirteen standing pauses remain UNLIFTED; no
  closure action was performed.
- **No doctrine was re-determined.** RP-1..RP-6, R-1..R-6, P-1..P-4,
  FM-1..FM-5, DP-5-1..DP-5-5, INV-8-21..8-28 and the fourfold identity
  model were consumed verbatim from the accepted :8:5/:8:7 corpus;
  nothing was reinterpreted into new semantics. Observation 4's mapping
  is *confirmed* as consistent, not redefined.
- **No new evidence was created.** The regenerated `/tmp` evidence
  package is a verification artefact, not evidence production; the
  accepted corpus was consumed closed and governing, unchanged.
- **Replay-half scope only.** This review does not assess the boundary
  half (EB-1..EB-8), CP4-C1..CP4-C8, M-6 achievement, ΔR-8, or any
  non-replay certification claim; those belong to the other V-01
  deliverables.

*End of D-3.*
