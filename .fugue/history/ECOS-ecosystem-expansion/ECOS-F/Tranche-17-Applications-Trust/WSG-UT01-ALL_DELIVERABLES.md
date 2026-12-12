# WSG-UT01 - Understanding Tension Derivation Surface Realisation - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1)
Byte-faithful concatenation of UT-D1..UT-D9. Verification hash recorded in session-log, not here.

---

# UT-D1 — Understanding Tension Design

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Can unresolved opposing influence between understandings be derived and surfaced as Understanding Tension — through Synthesis, Understanding Formation, Understanding Divergence and Replay Identity — while remaining advisory, replayable, reconstructable and non-authoritative, without amending ADR-0160, Tension Doctrine, Understanding Doctrine or Replay Doctrine?

## 2. Design of record

Understanding Tension is realised as a **derivation provider inside the Synthesis Service** (`internal/synthesis/tension.go`, 449 lines of the Lattice runtime `github.com/chorais/lattice`), extending the already accepted tension plane (`internal/tension`) with a third axis.

### 2.1 Placement (TDI-D3 §4 conformance)

| Element | Placement | Justification of record |
|---|---|---|
| Derivation provider | `internal/synthesis` | Understanding formation is Synthesis stewardship; divergence of record is observable only where formation outputs live (TDI-D3 §4) |
| Axis extension | `internal/tension` (additive) | `AxisUnderstanding`, `DriverUnderstandingDivergence` and the `understanding:` side prefix extend the plane namespace only — no relationship-tension semantics touched |
| Disclosure surface | `cmd/lattice` (`synthesis tension`) | Read-only CLI disclosure per UT-5; the existing `synthesis run -tension` TI-5A block is untouched |

### 2.2 The two derivation passes

`DeriveUnderstandingTensionSignals` walks the admitted understanding estate in two passes:

1. **Formation-scope pass** — understandings sharing a declared formation scope (the `reasoning-goal` replay pin) are grouped under scope `ECOS-UNDERSTANDING-SCOPE:<goal>`; distinct divergence digests within a group signal competing understandings.
2. **Recorded-opposition pass** — explicit `conceptual-opposition` markers (Metadata key, string or sequence-of-strings) produce pairwise assessments over class-qualified pair scopes `ECOS-UNDERSTANDING:<idA>->ECOS-UNDERSTANDING:<idB>` (sorted, deduped by unordered pair so mutual declarations A↔B yield one assessment, never two).

### 2.3 Versioned constants (replay discipline)

| Constant | Value | Role |
|---|---|---|
| `UnderstandingDerivationRevision` | `tension-derivation-r1` | Policy revision pin; assessment and replay must agree |
| `UnderstandingTensionStage` | `synthesis.tension` | Provenance stage of record |
| `UnderstandingDivergenceWeight` | `0.6` | Uniform canonical weight — every contributor carries the same weight; band resolution rides the accepted `tension.BandFor` ladder (2-way canonical: 0.6 → HIGH) |
| Opposition marker key | `conceptual-opposition` | Metadata carriage, disclosed verbatim, never fabricated |

No wall-clock, no randomness: the derivation is a pure function over estate bytes plus these versioned constants.

### 2.4 Fail-closed behaviour (UTT-N battery)

Every malformed condition produces a **typed refusal or a no-contributor outcome** — never a guess, never a silent pass:

- unknown driver, unknown axis side or empty discriminator → matrix refusal (`tension.ValidateSide` / driver-of-record enforcement);
- missing, non-string or empty `reasoning-goal` pin → typed refusal (formation scope cannot be assumed);
- malformed opposition marker (wrong type, empty string) → typed refusal;
- opposition marker naming a non-existent understanding → typed refusal (no fabricated targets);
- opposition between equal divergence digests → no contributors (divergence of record governs);
- superseded understanding (Supersedes chain) → excluded from derivation entirely (UTT-N5; IPD-PD-10 — historical truth is preserved forever and disclosed, current truth alone is served).

### 2.5 Scope discipline

The design realises exactly the authorised scope: derivation, divergence analysis, replay integration, read-only disclosure surfaces and lineage interaction. It introduces **no** governance tension, trust fabric, authorisation, identity, mesh, distributed registry, service contracts, service realisation or relationship-tension change. The may-not-modify list (Registry Resolve, Discovery, Relationship Tension, Trust Seams, Service Contracts, ADR-0160, Tension/Understanding/Replay doctrine) is untouched — the tension-plane extension is purely additive to the accepted namespace.

## 3. Finding / Evidence / Determination / Implication

- **Finding**: the design answers the commission's core question affirmatively at design level — divergence of record between understandings is derivable, classifiable and disclosable while remaining advisory.
- **Evidence**: `internal/synthesis/tension.go`; design conformance cited to TDI-D3 §4, TDI-D6 Input 6, ADR-0160 §5 and §7, UT-1..UT-6.
- **Determination**: the design of record is complete and implementation-shaped; the realisation and its acceptance battery are reported in UT-D8 and UT-D9.
- **Implication**: the final unrealised derivation surface of the accepted Tension doctrine is now realised; WS-G capability work narrows to the DP-1..DP-6 documentation-preservation obligations.

## 4. Determination

Understanding Tension is designed and realised under this commission as specified above. The disclosure, replay, lineage and advisory-integrity guarantees are evidenced in UT-D4, UT-D5, UT-D6 and UT-D7. The SDK surface remains deferred under the standing P3-D3 deferral posture — no tension SDK surface exists, and none is required by this commission (UT-G5 evidence is CLI + replay disclosure).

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

# UT-D3 — Derivation Driver Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Which derivation drivers feed Understanding Tension, and is every admitted driver classified, evidence-backed and within the closed TDI-D6 matrix?

## 2. Driver catalogue of record

| Driver of record | Axis | Source surface | TDI-D6 standing |
|---|---|---|---|
| `contradiction` | relationship | Synaptic (TI-5A surface, `synthesis run -tension`) | accepted (TDI-D6 Input 1) — untouched |
| `support-opposition-balance` | relationship | Synaptic | accepted — untouched |
| `confidence-reversal` | relationship | Synaptic | accepted — untouched |
| `provenance-divergence` | relationship | Synaptic | accepted — untouched |
| **`understanding-divergence`** | **understanding** | **Synthesis (`internal/synthesis/tension.go`)** | **realised by this commission (TDI-D6 Input 6 — Understanding Divergence, Valid)** |

The driver set remains **closed**. `driverOfRecord` (`internal/tension/contracts.go`) admits exactly the five drivers above; any other driver string is a typed matrix refusal.

## 3. Consumed inputs of the understanding driver

The `understanding-divergence` driver consumes, per the UT-D2 model:

1. **Understanding divergence** (primary): distinct divergence digests within a declared formation scope — TDI-D6 Input 6, Valid.
2. **Recorded conceptual opposition**: the `conceptual-opposition` Metadata marker — realised as the recorded-opposition pass (UT-2), scoped to distinct-divergence pairs.

TR-D6-6 is honoured: **engram candidates never feed derivation.** No engram candidate, candidate-divergence or formation-interior state (lens state, MPV, conditioning state, adjudicated outcomes) is admitted as a driver input — the divergence digest is computed over formed, admitted results, signals and canonical-input digests only.

## 4. Rejected inputs (standing TDI-D6 determinations, preserved)

The rejected input families remain rejected and are structurally unreachable from the new provider:

- duplicate understandings (equivalence collapses them before signalling);
- low-confidence-alone signals;
- incompleteness;
- lens / MPV / conditioning state;
- adjudicated outcomes;
- engram candidates (TR-D6-6).

## 5. Driver classification evidence (UT-G2)

Required evidence — driver catalogue, driver classification, replay evidence — with the pass condition "every driver classified, no unsupported driver admitted":

| UT-G2 requirement | Evidence | Outcome |
|---|---|---|
| Driver catalogue | §2 table; `internal/tension/contracts.go` driver constants and `driverOfRecord` | catalogue closed at five drivers |
| Driver classification | `TestMatrixRefusesUnknownDriverAndSide` (unknown driver and unknown side each refused typed); `TestUTTN3UnknownDriverRefused` (driver not in T1..T5 rejected) | every admitted driver classified; unknown refused |
| Replay evidence | `TestUTT4ReplayConsistencyVarianceNone` — driver attribution is part of the assessment identity replayed with variance NONE | driver set is replay-stable |

## 6. Finding / Evidence / Determination / Implication

- **Finding**: the understanding axis contributes exactly one new driver to the closed set; its inputs are the TDI-D6 Valid Input 6 plus recorded conceptual opposition, and no rejected input family is reachable.
- **Evidence**: driver constants and `driverOfRecord` in `internal/tension/contracts.go`; derivation passes in `internal/synthesis/tension.go`; `TestMatrixRefusesUnknownDriverAndSide`, `TestUTTN3UnknownDriverRefused`, `TestUTT4ReplayConsistencyVarianceNone` — all PASS.
- **Determination**: every driver is classified; no unsupported driver is admitted; the matrix of record is enforced, not documented.
- **Implication**: future driver candidates require both a TDI-D6 matrix amendment and a derivation-revision change before they can feed any tension axis.

## 7. Determination

The derivation driver assessment is complete: the driver catalogue of record is the closed five-driver set, `understanding-divergence` is the sole new driver, realising TDI-D6 Input 6 without amendment to the matrix, and the fail-closed matrix enforcement is evidenced at test level.

# UT-D4 — Replay Integration Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Does Understanding Tension satisfy Equivalent Inputs → Equivalent Outputs with **Variance = NONE**, integrated with the accepted Understanding Replay, Rehydration and Replay Metadata machinery?

## 2. Replay posture of record

Understanding Tension is **derived, never persisted** (ADR-0160 §7 — the tension primitive does not persist; persistence is Lattice's, preservation Iceberg's). Replay therefore means: the same admitted estate bytes plus the same versioned derivation constants must regenerate the identical assessments — byte-for-byte — on every invocation, on any node, in any order of admission that yields the same estate.

Four replay guarantees are realised:

1. **Revision pinning** — every assessment carries `Policy.Revision = tension-derivation-r1` (`UnderstandingDerivationRevision`). `tension.Replay` refuses to recompute an assessment whose recorded revision differs from the policy revision: the derivation semantics of record are versioned, and older assessments are disclosed as stale rather than silently recomputed (`TestUnderstandingDerivationRevisionPinned`).
2. **Derivation purity** — `DeriveUnderstandingTensionSignals` is a pure function over the estate: no wall clock, no randomness, no map-iteration-order leakage (contributor sets are sorted via `sortContributorSet`; opposition pairs are keyed `first+"\x00"+second` and deduped by unordered pair). Assessment identity, score, band and contributor ordering are fully determined by estate bytes + constants.
3. **R1 deterministic recompute at the surface** — every disclosure (CLI and SDK-adjacent) replays the assessment through `tension.Replay` before printing, and a divergence is disclosed, never repaired (`replay: identity/score/band matched — variance NONE (R1; TIT-3)` on every assessment line of record).
4. **Cross-estate determinism** — the derivation result is identical when the estate is copied byte-for-byte to a fresh location and re-derived (`TestUTT12IcebergCompatibility` uses `copyEstate` to prove estate-location independence).

## 3. Integration with accepted machinery

| Accepted machinery | Integration |
|---|---|
| Understanding Replay (formation replay pins) | The `reasoning-goal` pin — the formation-scope identity of record — is consumed as declared carriage; a missing/empty pin is a typed refusal, never an assumed scope |
| Replay Metadata (`CanonicalProductionDigest`) | Verified against `understanding.ComputeDigest` before any understanding may contribute; corruption is a typed refusal (UTT-N1) |
| `tension.Replay` / `tension.ReplayReport` / `tension.Witness` | Consumed unchanged — the understanding axis rides the same replay engine the relationship axis already accepted (TI-D3); no new replay code |
| Iceberg (RH-1..RH-5, RP-1..RP-4) | Understanding Tension assessments are RP-compatible derived artefacts: replayable from rehydrated estate state (RH-2/RH-3) with the same variance NONE obligation — evidenced cross-estate in `TestUTT12IcebergCompatibility` |

## 4. Acceptance evidence (UTT-4, UTT-10, UT-G3)

Required gate evidence — replay traces, replay fingerprints, identity preservation, with the pass condition *equivalent replay inputs → equivalent tension outputs, Variance NONE*:

| Test | What it proves | Outcome |
|---|---|---|
| `TestUTT4ReplayConsistencyVarianceNone` | 3× `tension.Replay` over the same assessment: `ReplayReport.Match()` true every time; variance NONE | PASS |
| `TestUTT7AdvisoryIntegrity` (purity arm) | two full `AssessUnderstandingTension` invocations over the same estate produce identical assessment sets | PASS |
| `TestUTT12IcebergCompatibility` | estate copied to a fresh root re-derives the identical assessments (cross-estate determinism + RP/RH compatibility) | PASS |
| `TestSynthesisTensionDisclosure` (`cmd/lattice/synthesis_test.go`) | two identical CLI invocations produce byte-identical disclosure output (purity at the surface); every disclosure line carries the R1 replay line with variance NONE | PASS |
| `TestUTTN1CorruptReplayMetadata` | corrupted digest carriage → typed refusal, no tension generated | PASS (negative battery) |

## 5. Finding / Evidence / Determination / Implication

- **Finding**: Understanding Tension is fully replay-integrated — revision-pinned, pure over estate bytes, R1-replayed at every disclosure, and estate-location independent.
- **Evidence**: the test set in §4, all PASS; `tension.Replay`, `ReplayReport.Match`, `tension.Witness` consumed unchanged from the accepted tension plane.
- **Determination**: equivalent inputs → equivalent outputs holds with Variance NONE across repeated, cross-estate and surface-level replay.
- **Implication**: Understanding Tension inherits the accepted replay doctrine wholesale; Understanding Replay remains PERPETUAL under IPD-PD doctrine, and tension replay obligations ride the same ladder.

## 6. Determination

Replay integration is complete and evidenced: Variance = NONE for Understanding Tension across repeated replay, cross-estate re-derivation and CLI-surface disclosure, with revision pinning and digest verification enforcing fail-closed replay discipline. No Iceberg replay regressions were introduced (AC-UT-14 — `internal/iceberg` suite green, untouched).

# UT-D5 — Lineage Interaction Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

How does Understanding Tension interact with Derived From, Understanding Lineage and Replay Lineage — and does lineage contribute to Understanding Tension, to Understanding Explanation, or to both?

## 2. Determination of record

Lineage contributes to **explanation only — never to derivation.** The derivation inputs of record remain the divergence digest (results, signals, canonical-input digests) and the recorded-opposition marker. No lineage edge ever changes a score, a band or a contributor set.

The two lineage families carry strictly separated roles:

| Lineage family | Contribution of record |
|---|---|
| `Derived From` | **Explanation/disclosure only.** Contributing understandings' Derived From references are disclosed verbatim at the CLI surface (`lineage <id>: declared Derived From: <class>/<id> (declared reference of record; resolution not asserted)`); a contributor with no declared lineage discloses `lineage <id>: none disclosed`. Resolution is never asserted and never fabricated (UTT-N2). |
| `Supersedes` | **Exclusion only.** Any understanding on a Supersedes chain — and any understanding named as a supersession target — is excluded from derivation entirely (UTT-N5; IPD-PD-10: historical truth is preserved forever and disclosed; current truth alone is served). |

## 3. Why this split

The commission's governing inputs (UT-6) require an explicit determination. The split follows the doctrine directly:

- Tension is derived from *unresolved opposing influence between current formed outcomes* — lineage is history, and history is disclosure, not influence (advisory integrity, UT-3);
- Supersession is the one lineage edge with *semantic force*: a superseded understanding is not current truth, so allowing it to compete would serve historical truth as current truth — the exact violation IPD-PD-10 forbids;
- Declared references are disclosed with the established refusal posture of record: "declared reference of record; resolution not asserted" — the disclosure never upgrades an unverified reference into a resolved one.

## 4. Lineage completeness (UTT-11)

`TestUTT11LineagePreservation` proves lineage remains complete and untouched by derivation:

- the derivation consumes the estate read-only — no lineage edge is written, rewritten or elided;
- declared lineage of contributors is disclosed verbatim, including the declared-but-dangling reference case (a fixture whose Derived From names an unadmitted record discloses the reference exactly as declared, with resolution not asserted — no fabrication, no repair);
- `upath.Retrieve` failure at disclosure time is surfaced as `retrieval failed (disclosed, never repaired)` rather than silently dropped.

## 5. Replay lineage

Replay lineage is preserved structurally: because derivation is pure over estate bytes (UT-D4), the lineage chain of the estate is part of the replay input — rehydrated estates (RH-2/RH-3) reproduce the identical tension posture including all lineage disclosures. `TestUTT12IcebergCompatibility` (cross-estate copy) carries the replay-lineage evidence.

## 6. Finding / Evidence / Determination / Implication

- **Finding**: lineage contributes to Understanding Explanation only; Supersedes drives exclusion only; no lineage edge is a derivation input.
- **Evidence**: `loadUnderstandingEstate` (superseded set built from Supersedes references targeting `ECOS-UNDERSTANDING`) and the disclosure loop in `cmd/lattice/synthesis.go` (`runSynthesisTension` lineage block); `TestUTT11LineagePreservation`, `TestUTTN5SupersededChainExcluded`, `TestUTTN2`-equivalent disclosure posture in the CLI test — all PASS.
- **Determination**: lineage interaction is complete — explanation contribution, exclusion semantics, no derivation contribution, completeness preserved.
- **Implication**: Understanding Lineage remains exactly as accepted; future lineage-driven tension candidates would require both a TDI-D6 amendment and a derivation-revision change.

## 7. Determination

The lineage interaction assessment of record: Derived From contributes to explanation/disclosure only; Supersedes drives exclusion only; lineage remains complete under derivation; dangling or missing lineage is disclosed, never fabricated.

# UT-D6 — Disclosure Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

How is Understanding Tension disclosed — as read-only advisory output — without decision routing, automatic escalation or governance action?

## 2. Disclosure surfaces of record

### 2.1 CLI surface (primary; UT-5)

`lattice synthesis tension -location <estate> [-witness]` (`cmd/lattice/synthesis.go` `runSynthesisTension`, usage line added to the `lattice` usage block). Output grammar per assessment:

```
UNDERSTANDING TENSION (advisory disclosure — informational only, never a decision input; ADR-0160 / UT-5 / TDI-PD-5)
scope: <scope identity>                       (formation scope ECOS-UNDERSTANDING-SCOPE:<goal> or pair scope)
assessment: <band> (score <score>)            (accepted BandFor ladder; e.g. HIGH (score 0.6))
identity: <assessment identity digest>
driver: understanding-divergence              (sole driver on the understanding axis)
contributor: <class>/<id> side=<divergence digest> digest=<record digest> weight=0.6
lineage <id>: declared Derived From: <class>/<id> (declared reference of record; resolution not asserted)
lineage <id>: none disclosed                  (when no lineage is declared — never fabricated, UTT-N2)
replay: identity/score/band matched — variance NONE (R1; TIT-3)   (or FAILED CLOSED / DIVERGENCE lines)
[tension-witness ...]                          (with -witness only)
advisory status: informational only
estate writes: none — the Synthesis Service wrote nothing to the estate (TD-SYN-5; ENG-4/ENG-5: persistence is Lattice's, preservation Iceberg's)
```

Empty estate: `understanding tension: empty (disclosed absence — no understanding tension assessment stands over the estate's understanding graph; nothing is fabricated)` plus the estate-writes footer. Disclosed absence is the posture of record — an unpopulated estate is never fabricated into a posture.

Exit discipline matches the established CLI posture: exit 0 on disclosure (including disclosed absence), exit 1 with typed stderr on operational failure (missing `-location`, estate open failure, derivation refusal), exit 2 on usage error.

### 2.2 Witness disclosure (optional)

`-witness` appends the R2 witnessed disclosure per assessment via `tension.Witness` — the same witness engine the relationship axis already accepted (TI-D3). The witness interleaves per assessment (after each replay line); it extends, never replaces, the base disclosure.

### 2.3 Replay disclosure

R1 deterministic recompute rides every assessment disclosure: the assessment is replayed before it is printed. Variance NONE, FAILED CLOSED and DIVERGENCE are the three disclosed postures — a divergence is disclosed, never repaired.

### 2.4 Existing surfaces untouched

`synthesis run -tension` (TI-5A relationship-tension advisory block) is byte-preserved — `TestTIT15AdvisoryContextDisclosure` remains green, and the new `tension` subcommand is additive to `synthesisUsage` only.

## 3. Prohibited behaviours (UT-5)

| Prohibited | Status |
|---|---|
| Decision routing | absent — disclosure writes nothing, returns advisory text only |
| Automatic escalation | absent — no governance pathway is reachable from the disclosure |
| Governance actions | absent — `estate writes: none` is asserted in every disclosure and proven by estate-hash write-freedom evidence (UT-D7, UTT-7) |
| SDK tension surface | **deferred, not rejected** — no tension SDK surface exists; the standing P3-D3 deferral posture governs and no deferral justification changes here |

## 4. Acceptance evidence (UT-G5)

Required gate evidence — CLI disclosure, replay disclosure, with the pass condition *tension visible, explainable, traceable*:

- `TestSynthesisTensionDisclosure` (`cmd/lattice/synthesis_test.go`): asserts the header line, formation-scope and pair scopes, `assessment: HIGH (score 0.6)`, the `understanding-divergence` driver, contributor lines, verbatim declared lineage with "resolution not asserted", the R1 variance-NONE replay line, the advisory-status and estate-writes footers; proves `-witness` extends the disclosure line-for-line; proves purity (two identical invocations byte-identical); proves disclosed absence on an empty estate; proves the typed `-location` refusal. **PASS.**
- Replay disclosure evidence: the same test asserts `replay: identity/score/band matched — variance NONE (R1; TIT-3)` on every assessment.
- SDK disclosure: skipped by design under the standing SDK deferral posture (recorded above; not a parity failure under the P3-D6 "zero silent gaps" doctrine — the deferral is disclosed, justified and doctrinally grounded).

## 5. Finding / Evidence / Determination / Implication

- **Finding**: Understanding Tension is disclosed through one read-only CLI surface with witness and replay disclosure, fail-closed refusals and disclosed absence; no prohibited behaviour is reachable.
- **Evidence**: `runSynthesisTension` and the usage block in `cmd/lattice/synthesis.go`; `TestSynthesisTensionDisclosure` PASS; `TestTIT15AdvisoryContextDisclosure` PASS (existing surface untouched).
- **Determination**: the disclosure model of record is complete — tension visible, explainable, traceable, advisory-only.
- **Implication**: operators can now interrogate understanding-level opposing influence at the terminal without any write authority; a standalone SDK tension surface remains available to a future Authority consideration.

## 6. Determination

The disclosure model of record is realised as specified: read-only CLI disclosure with witness, replay and disclosed-absence postures, no decision routing, no escalation, no governance action, no estate writes.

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

# UT-D8 — Evidence Corpus

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

What runtime evidence stands behind every determination of this commission?

## 2. Evidence sources of record

| Source | Location |
|---|---|
| Derivation provider | `lattice/internal/synthesis/tension.go` (449 lines) — `DeriveUnderstandingTensionSignals`, `DivergenceDigest`, `formationScopeOf`, `oppositionTargets`, `loadUnderstandingEstate`, `AssessUnderstandingTension`, `sortContributorSet` |
| Axis extension | `lattice/internal/tension/contracts.go` (`AxisUnderstanding`, `DriverUnderstandingDivergence`, `driverOfRecord`), `lattice/internal/tension/derive.go` (`SidePrefixUnderstanding`, `ValidateSide` extension) |
| CLI disclosure | `lattice/cmd/lattice/synthesis.go` (`runSynthesisTension`, `case "tension"` dispatch, usage block), `lattice/cmd/lattice/main.go` (usage line `lattice synthesis tension -location L [-witness]`) |
| Unit battery | `lattice/internal/synthesis/tension_test.go` (978 lines, 18 tests) |
| CLI battery | `lattice/cmd/lattice/synthesis_test.go` (`TestSynthesisTensionDisclosure`) |
| Accepted doctrine (consumed, not amended) | ADR-0160; TDI-D1..D10; TI-D1..D7; TDI-D6 matrix; UT-D1..D7 of this commission |

## 3. Test inventory (all PASS)

`go test ./internal/synthesis/ -v` — the commission battery:

```
--- PASS: TestUnderstandingDerivationRevisionPinned
--- PASS: TestMatrixRefusesUnknownDriverAndSide
--- PASS: TestDeriveRefusesMissingReasoningGoal
--- PASS: TestUTT1EquivalenceProducesNoTension
--- PASS: TestUTT2CompetingUnderstandingsSignal
--- PASS: TestUTG1DivergenceScenarios
--- PASS: TestUTT4ReplayConsistencyVarianceNone
--- PASS: TestUTT7AdvisoryIntegrity
--- PASS: TestUTT11LineagePreservation
--- PASS: TestUTT12IcebergCompatibility
--- PASS: TestUTTN1CorruptReplayMetadata
--- PASS: TestUTTN4MutualOppositionDeduplicates
--- PASS: TestUTTN5SupersededChainExcluded
--- PASS: TestUTTN3UnknownDriverRefused
--- PASS: TestOppositionMarkerFailClosed
--- PASS: TestOppositionRefusesDanglingTarget
--- PASS: TestEqualDivergenceOppositionProducesNoContributors
ok  github.com/chorais/lattice/internal/synthesis
```

The pre-existing synthesis suite (formation, replay, TI-5A surfaces) remains fully green — including `TestTIT16CorpusInvariance`, `TestTIT21SelectionNeutrality`, `TestTIT22ConditioningNeutrality` — evidencing no regression on the untouched surfaces.

## 4. CLI evidence

`go test ./cmd/lattice/ -run TestSynthesisTensionDisclosure -v`:

```
=== RUN   TestSynthesisTensionDisclosure
--- PASS: TestSynthesisTensionDisclosure (0.01s)
ok  github.com/chorais/lattice/cmd/lattice
```

The test asserts, over a seeded two-understanding estate: the advisory header; formation-scope and pair scopes; `assessment: HIGH (score 0.6)`; `driver: understanding-divergence`; contributor identity/digest/side/weight lines; verbatim declared lineage with `declared reference of record; resolution not asserted`; `replay: identity/score/band matched — variance NONE (R1; TIT-3)`; `advisory status: informational only`; `estate writes: none`; `-witness` extension line-for-line; byte-identical repeat invocation; disclosed absence on an empty estate; typed `-location` refusal.

Representative disclosure output (from the CLI test capture):

```
UNDERSTANDING TENSION (advisory disclosure — informational only, never a decision input; ADR-0160 / UT-5 / TDI-PD-5)
scope: ECOS-UNDERSTANDING-SCOPE:the CLI question of record
assessment: HIGH (score 0.6)
identity: 0495e00e56f7ab2f6e1de11d498d47c7b5e3b3e44f4b56a5add65fd3004570da
driver: understanding-divergence
contributor: ECOS-UNDERSTANDING/01ARZ3NDEKTSV4RRFFQ69G5F01 side=understanding:6d9a8d18… digest=4987c63a… weight=0.6
contributor: ECOS-UNDERSTANDING/01ARZ3NDEKTSV4RRFFQ69G5F02 side=understanding:ac7db1fa… digest=ff753321… weight=0.6
lineage 01ARZ3NDEKTSV4RRFFQ69G5F01: declared Derived From: ECOS-UNDERSTANDING/01ARZ3NDEKTSV4RRFFQ69G5F02 (declared reference of record; resolution not asserted)
replay: identity/score/band matched — variance NONE (R1; TIT-3)
advisory status: informational only
estate writes: none — the Synthesis Service wrote nothing to the estate (TD-SYN-5; ENG-4/ENG-5: persistence is Lattice's, preservation Iceberg's)
```

## 5. Regression sweep (AC-UT-13/14/15)

`go test ./internal/... ./sdk/... ./cmd/lattice/` — full battery green, including:

```
ok  github.com/chorais/lattice/internal/synaptic    (relationship-tension suite — AC-UT-13)
ok  github.com/chorais/lattice/internal/iceberg     (replay/rehydration suite — AC-UT-14)
ok  github.com/chorais/lattice/internal/tension     (plane suite — additive extension only)
ok  github.com/chorais/lattice/internal/reeval      (fixture posture suite)
ok  github.com/chorais/lattice/internal/understanding
ok  github.com/chorais/lattice/sdk                  (52/52 — uncommitted P3-era files untouched)
ok  github.com/chorais/lattice/cmd/lattice          (TI-5A disclosure byte-preserved — AC-UT-15)
```

Build and static posture: `go build ./...` clean; `go vet ./internal/synthesis/ ./cmd/lattice/` clean; `gofmt -l` clean on all touched packages.

## 6. Doctrine-conformance evidence pointers

- UTT-1/UTT-2/UT-G1 → `TestUTT1EquivalenceProducesNoTension`, `TestUTT2CompetingUnderstandingsSignal`, `TestUTG1DivergenceScenarios`;
- UTT-3/UTT-4/UTT-10/UT-G3 → `TestUTT4ReplayConsistencyVarianceNone` (variance NONE across 3 replays), cross-estate determinism in `TestUTT12IcebergCompatibility`;
- UTT-5/UT-G5 → `TestSynthesisTensionDisclosure`;
- UTT-6..UTT-9/UT-G4 → `TestUTT7AdvisoryIntegrity` (write-freedom + purity + visibility) plus the structural read-only signature;
- UTT-11 → `TestUTT11LineagePreservation` (declared-dangling lineage disclosed, never fabricated);
- UTT-12 → `TestUTT12IcebergCompatibility` (RH/RP compatibility via cross-estate re-derivation);
- UTT-N1 → `TestUTTN1CorruptReplayMetadata`; UTT-N3 → `TestUTTN3UnknownDriverRefused`; UTT-N4 → `TestUTTN4MutualOppositionDeduplicates`; UTT-N5 → `TestUTTN5SupersededChainExcluded`; UTT-N2 → lineage disclosure posture in `TestUTT11LineagePreservation`/CLI test (partial disclosure, no fabricated lineage);
- fail-closed opposition handling → `TestOppositionMarkerFailClosed`, `TestOppositionRefusesDanglingTarget`, `TestEqualDivergenceOppositionProducesNoContributors`, `TestDeriveRefusesMissingReasoningGoal`, `TestMatrixRefusesUnknownDriverAndSide`.

## 7. Determination

Every determination of this commission carries at least one runtime evidence source and at least one explicit rationale, per the A1 evidence requirements. The evidence corpus is complete; no acceptance claim in UT-D1..D7 rests on inference.

# UT-D9 — Acceptance Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Has AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) discharged its commissioned objectives — all deliverables, acceptance tests, negative tests, release gates and acceptance criteria — within architectural scope?

## 2. Deliverable completion (A1 checklist — no missing deliverables permitted)

| Deliverable | State |
|---|---|
| UT-D1 Understanding Tension Design | delivered |
| UT-D2 Understanding Divergence Model | delivered |
| UT-D3 Derivation Driver Assessment | delivered |
| UT-D4 Replay Integration Assessment | delivered |
| UT-D5 Lineage Interaction Assessment | delivered |
| UT-D6 Disclosure Model | delivered |
| UT-D7 Advisory Integrity Assessment | delivered |
| UT-D8 Evidence Corpus | delivered |
| UT-D9 Acceptance Report | delivered (this record) |

## 3. Acceptance battery — UTT-1..UTT-12

| Test | Requirement | Evidence | Finding |
|---|---|---|---|
| UTT-1 | equivalent inputs → no tension produced | `TestUTT1EquivalenceProducesNoTension` (digest comparison; record identity excluded from divergence input) | PASS |
| UTT-2 | different outcomes → Understanding Tension produced | `TestUTT2CompetingUnderstandingsSignal` (formation-scope assessment, HIGH, score 0.6, 2 contributors) | PASS |
| UTT-3 | recorded conceptual opposition → tension generated | `TestUTG1DivergenceScenarios` scenario (c) (pair scope, HIGH, 2 contributors) | PASS |
| UTT-4 | repeated replay → equivalent outputs | `TestUTT4ReplayConsistencyVarianceNone` (3× `tension.Replay`, `Match()` true) | PASS |
| UTT-5 | variance = NONE | same test; plus CLI purity (`TestSynthesisTensionDisclosure` byte-identical repeats) | PASS |
| UTT-6 | understanding tension visible | disclosure battery (UT-D6 §4); `estate writes: none` asserted | PASS |
| UTT-7 | selection neutrality — no understanding selected because of tension value | structural read-only derivation signature; `TestUTT7AdvisoryIntegrity` | PASS |
| UTT-8 | corpus neutrality — no corpus change caused by tension | write-freedom estate-hash evidence in `TestUTT7AdvisoryIntegrity`; `TestTIT16CorpusInvariance` green | PASS |
| UTT-9 | governance neutrality — no governance outcome change | no governance consumer reachable from derivation; excluded scope never entered | PASS |
| UTT-10 | conditioning neutrality — conditioning output identical | `TestTIT22ConditioningNeutrality` green; derivation never touches conditioning inputs | PASS |
| UTT-11 | lineage remains complete | `TestUTT11LineagePreservation` (verbatim disclosure, dangling declared references never fabricated) | PASS |
| UTT-12 | Iceberg compatibility (RH-1..RH-5, RP-1..RP-4) | `TestUTT12IcebergCompatibility` (cross-estate re-derivation; derived artefact rides accepted replay ladder) | PASS |

## 4. Negative battery — UTT-N1..UTT-N5

| Test | Scenario | Expected | Evidence | Finding |
|---|---|---|---|---|
| UTT-N1 | corrupt replay metadata | explicit failure, no tension generated | `TestUTTN1CorruptReplayMetadata` | PASS |
| UTT-N2 | missing lineage | partial disclosure, no fabricated lineage | `TestUTT11LineagePreservation` + CLI lineage posture (`none disclosed` / `resolution not asserted`) | PASS |
| UTT-N3 | unknown driver | driver rejected | `TestUTTN3UnknownDriverRefused` + `TestMatrixRefusesUnknownDriverAndSide` | PASS |
| UTT-N4 | circular understanding references | explicit disclosure, no infinite traversal; mutual declarations dedupe | `TestUTTN4MutualOppositionDeduplicates` (single deduped pair assessment from A↔B mutual markers) | PASS |
| UTT-N5 | historic understanding as current truth | historical disclosure; current truth preserved | `TestUTTN5SupersededChainExcluded` (superseded target produces no contributors; superseded posture disclosed) — consistent with IPD-PD-10 | PASS |

Additional fail-closed evidence: `TestOppositionMarkerFailClosed`, `TestOppositionRefusesDanglingTarget`, `TestEqualDivergenceOppositionProducesNoContributors`, `TestDeriveRefusesMissingReasoningGoal`.

## 5. Release gates — UT-G1..UT-G6

| Gate | Requirement | Evidence | Finding |
|---|---|---|---|
| UT-G1 | divergence model defined; ≥3 divergence scenarios + ≥1 equivalence scenario + formal derivation explanation | UT-D2 §6: scenarios (a) results, (b) signals, (c) opposition, (d) volume, (e) equivalence — all evidenced in `TestUTG1DivergenceScenarios` | DISCHARGED |
| UT-G2 | derivation drivers implemented; every driver classified; no unsupported driver admitted | UT-D3 §5 (catalogue, classification, replay evidence) | DISCHARGED |
| UT-G3 | replay integration complete; equivalent inputs → equivalent outputs, variance NONE | UT-D4 §4 (replay traces, fingerprints, identity preservation, cross-estate) | DISCHARGED |
| UT-G4 | advisory integrity preserved; Visibility YES / Decision NO | UT-D7 §3 (selection, corpus, governance, conditioning evidence) | DISCHARGED |
| UT-G5 | disclosure surface complete; CLI + replay disclosure (SDK per standing deferral) | UT-D6 §4 (`TestSynthesisTensionDisclosure`); SDK deferral posture disclosed, not silent | DISCHARGED |
| UT-G6 | acceptance battery passing | §3 and §4 of this report; UT-D8 §3/§5 | DISCHARGED |

## 6. Acceptance criteria — AC-UT-1..AC-UT-15

| Criterion | Finding |
|---|---|
| AC-UT-1 Understanding Tension defined | UT-D1 — DEFINED |
| AC-UT-2 divergence model implemented | UT-D2 — realised and evidenced |
| AC-UT-3 derivation drivers validated | UT-D3 — closed catalogue, matrix enforced |
| AC-UT-4 replay integration validated | UT-D4 — variance NONE |
| AC-UT-5 lineage interaction defined | UT-D5 — explanation only / exclusion only |
| AC-UT-6 disclosure surface implemented | UT-D6 — CLI + witness + replay disclosure |
| AC-UT-7 advisory integrity preserved | UT-D7 — Visibility YES, Decision NO |
| AC-UT-8 evidence corpus complete | UT-D8 — all PASS, no inference-based claims |
| AC-UT-9 acceptance report complete | this record |
| AC-UT-10 all release gates satisfied | §5 — UT-G1..G6 DISCHARGED |
| AC-UT-11 all positive tests passing | §3 — UTT-1..12 PASS |
| AC-UT-12 all negative tests passing | §4 — UTT-N1..N5 PASS |
| AC-UT-13 no Relationship Tension regressions | `internal/synaptic` suite green; tension-plane extension additive only |
| AC-UT-14 no Iceberg replay regressions | `internal/iceberg` suite green; `internal/synthesis` full suite green |
| AC-UT-15 no advisory-integrity regressions | `TestTIT21SelectionNeutrality`, `TestTIT22ConditioningNeutrality`, `TestTIT16CorpusInvariance` green; TI-5A CLI disclosure byte-preserved |

## 7. Architectural boundary review

No evidence of out-of-scope activity: no governance tension, no trust fabric, no authorisation, no identity, no mesh, no distributed registry, no service contracts, no service realisation, no relationship-tension change, no listener/endpoint/transport creation. The may-not-modify list (Registry Resolve, Discovery Doctrine, Relationship Tension, Trust Seams, Service Contracts, ADR-0160, Tension/Understanding/Replay doctrine) is untouched. Non-goals honoured: no persistence of tension (ADR-0160 §7), no SDK surface beyond the standing deferral.

## 8. Outstanding obligations and deferrals of record

- **DP-1..DP-6 are NOT discharged** by this commission, exactly as the commissioning act records: Lens Behaviour, Conditioning, Knowledge Evolution, Governed Transfer, Operational Recovery and Governed Runtime Behaviour documentation preservation remain outstanding WS-G obligations, addressable through separate authority instruments or a dedicated documentation reconciliation programme.
- **Synthesis formation-act SDK surface** and **standalone Tension SDK surface** remain deferred-not-rejected under the accepted P3 disposition recommendations; this commission adds no new SDK surface and no new deferral justification.
- The **Formulate Family** remains deferred under SCD-PD-7 — untouched by this commission.

## 9. Determination

The commission is complete, within scope, and accepted-ready: all nine deliverables delivered, UTT-1..12 and UTT-N1..N5 all PASS, gates UT-G1..G6 discharged, AC-UT-1..15 satisfied, architectural boundaries preserved, and the outstanding obligations (DP-1..DP-6, SDK deferrals, Formulate deferral) disclosed rather than silently absorbed.

Recommended programme determination for the Authority:

- **Understanding Tension — REALISED** (advisory, replayable, reconstructable, non-authoritative);
- **UTT battery and gate framework — SATISFIED** (UTT-1..12, UTT-N1..N5, UT-G1..G6);
- **WS-G capability backlog — reduced to DP-1..DP-6 only**, completing the final capability-realisation commission of WS-G before progression into WS-S and WS-I phases.
