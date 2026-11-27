# ECOS-F:8:V-01 D-4 — Boundary Validation Review

> Work unit: **ECOS-F:8:V-01** — Independent Validation
> (AUTHORITY-ECOS-F-8-V-01-COMMISSION-01 §4 D-4; validation question
> **VQ-4**). Date: **2026-11-27**.
> Status: **COMPLETE — NO EXECUTED BOUNDARY LEAK FOUND; 4 MAJOR, 2 MINOR,
> 4 OBSERVATION CHALLENGES ROUTED.**
>
> **VALIDATION record** — produced by an independent validator under
> AUTHORITY-ECOS-F-8-V-01-COMMISSION-01. READ-ONLY on the repository: no
> implementation, doctrine, evidence or certification-policy modification;
> no pause lifted; no closure action performed; no lattice file touched.
> This review CHALLENGES the accepted boundary claims; it confers no
> certification. Final determination authority rests with D-6/Authority
> (§8 Non-Claims). All findings route through established review
> mechanisms (commission §6).

---

## 1. Purpose

Commission §4 D-4 requires an independent assessment of whether the
Engram-boundary obligations are **correctly implemented**. This review
verifies the realised boundary machinery in
`lattice/internal/understanding/` (boundary.go, admission.go,
provenance.go, trust.go, resolve.go, replay.go, evidence.go) against the
accepted obligations, and conducts an **adversarial sweep** for boundary
leaks the accepted records may have missed. Canonical identifiers are
**B-1..B-5** per AUTHORITY-RC-8-6-1-DISPOSITION-01 (AD-RC-1/AD-RC-2/
AD-RC-4); DP-6-5 rows are source mappings only.

## 2. Sources consumed

| Source | Consumed content | Locator |
|---|---|---|
| AUTHORITY-ECOS-F-8-V-01-COMMISSION-01 | Commission scope, VQ-4, restrictions | This directory |
| :8:6 D-2 Interaction Model (accepted) | IP-1..IP-6 permitted; IX-1..IX-8 prohibited; closure properties | `ECOS-F-8-6-d2-understanding-engram-interaction-model.md` §4–§5 |
| :8:6 D-6 Boundary Violation Catalogue (accepted) | BV-1..BV-12; EC-1..EC-4; CC-1..CC-4 | `ECOS-F-8-6-d6-boundary-violation-catalogue.md` §3, §5, §6 |
| :8:6 D-7 B-1..B-5 Evidence Model (accepted) | EB-1..EB-8 definitions; production requirements §5 | `ECOS-F-8-6-d7-b1-b5-evidence-model.md` §4–§5 |
| :8:9 D-6 Boundary Realisation (accepted) | Realisation claims under challenge | `ECOS-F-8-9-d6-boundary-realisation.md` §2–§8 |
| AUTHORITY-RC-8-6-1-DISPOSITION-01 | Canonical B-1..B-5 labelling | This directory |
| AUTHORITY-ECOS-F-8-9-REVIEW-01 | RF-6 boundary realisation accepted | §2 RF-6 |
| :8:10 D-4 Boundary Certification Package (accepted) | Claims under challenge | `ECOS-F-8-10-d4-boundary-certification-package.md` §4–§5 |
| Implementation truth (lattice) | `boundary.go`, `admission.go`, `provenance.go`, `trust.go`, `resolve.go`, `replay.go`, `evidence.go`, `understanding_test.go`; `contract/gen/latticecontracts_gen.go`; `authoritytrust/gate.go` | Read in full |

## 3. Verification Record

| Run | Command (lattice root) | Result | Date |
|---|---|---|---|
| VR-1 | `go test ./internal/understanding/... -run 'Boundary|EB|IX|BV|Gate|Escalate' -count=1 -v` | **5 run, 5 PASS, 0 FAIL** (`ok ... 0.224s`) — note: the realised EB test names do not match this regex; the EB corpus tests are `TestEvidenceCorpusComplete` / `TestEvidenceBuildersRefuseInvalidInputs` | 2026-11-27 |
| VR-2 | `go test ./internal/understanding/... -count=1 -v` (full package) | **40 run, 40 PASS, 0 FAIL** (`ok ... 0.345s`) | 2026-11-27 |

Test functions the validator relied on (all read, all executed in VR-2):
`TestBoundaryConsumeAsInputIsReadOnly`, `TestBoundaryLinkTypedReference`,
`TestBoundaryObserveProvenance`, `TestBoundaryEscalationRouting`,
`TestIXRefusalsCarryBVRealisations`,
`TestResolveReferenceTypedAndRefusesProhibitedForms`,
`TestAppendOnlyLineageExtendsNeverRewrites`, `TestAdmitF5MustNotTravel`,
`TestAdmitF6AbsenceGuarantee`, `TestAdmitF4UntypedReference`,
`TestAdmitF4LocatorCarryingReference`,
`TestAdmitF4DiscoveryExpressionReference`, `TestTrustEvaluateAtUsePermits`,
`TestTrustMissingInputRefuses`, `TestTrustDenialConditionRefuses`,
`TestFF9AsCause`, the `TestReplay*` suite (FM-1/FM-2/FM-4/FM-5 paths,
`TestReplayResolvesReferencesThroughSeam`), `TestEvidenceCorpusComplete`,
`TestEvidenceBuildersRefuseInvalidInputs`.

**Known code fact verified intact:** the EB builders (`evidence.go` L213,
L233, L318) use `scanAllCarriage` (whole-carriage scan) — they do **not**
use `carriageSurfaces(a)[0]` (Provenance-only). The prior fix remains in
place.

## 4. Realisation verification

### 4.1 IX→BV coded map (complete — confirmed)

The refusal `var` block (`boundary.go` L47–83) carries exactly the
commission pairing, confirmed by `TestIXRefusalsCarryBVRealisations`:
IX-1→BV-1, IX-2→BV-2, IX-3→BV-3, IX-4→BV-4 (`IX4Refused` and
`TrustCrossingRefused`), IX-5→BV-6, IX-6→BV-7, IX-7→BV-8, IX-8→BV-9.
**The map is complete and correctly coded.** However, see CH-1: six of
the eight constants (plus `TrustCrossingRefused`) are never returned by
any runtime code path.

### 4.2 BV-5/BV-10/BV-11/BV-12 realisation surfaces (present — confirmed, with CH-2/CH-3 caveats)

| Violation | Realisation surface | Verified locator |
|---|---|---|
| BV-5 (Layer-A surface / trust on record or cache) | `TrustCrossingRefused` text (boundary.go L187–195); EB-6 trust-marker scan over all carriage (`evidence.go` L318, `scanAllCarriage(a, trustMarkers)`) | Present; key-only limitation → CH-2 |
| BV-10 (chain never mutated across the crossing) | `ObserveProvenance` returns a map copy (boundary.go L133–144); `AppendOnlyLineage` never mutates the base chain and refuses duplicate-key extension (provenance.go L140–160); replay P-2 carries the baseline chain unchanged (replay.go L139–144) | Present at map level; shallow-copy aliasing → CH-3 |
| BV-11 (FF-9 floor) | `validatePostureFloorObservability` (boundary.go L150–164): PR-1/PR-3/PR-6 unanswerable at the observation point → FF-9 typed, loud; reused by replay P-1 (replay.go L100–103) | Present; one boundary is enforced, not two |
| BV-12 (trust-class content in provenance) | `checkMustNotTravel` over every carriage surface at admission (admission.go L197–206, `trustMarkers` L179–184) | Present; key-only limitation → CH-2 |

### 4.3 InteractionGate — IP-1..IP-6 (realised as claimed, with CH-3 caveat)

`ConsumeAsInput` (IP-1, L102–106), `LinkTypedReference` (IP-2, L112–123),
`ObserveProvenance` (IP-3, L133–144), `EvaluateAtUse` (IP-4, trust.go
L74–94), `Replay` (IP-5, replay.go L83–182), typed designation resolution
(IP-6, resolve.go L78–84). The gate is stateless (L89). The permitted
classes consume read-only and confer nothing — subject to the shallow-copy
challenge CH-3 for IP-1/IP-3.

### 4.4 Escalate — EC-1..EC-4 (routing text correct; two challenges)

`Escalate` (boundary.go L172–185) produces routing conditions naming
D-CON-1 CR-3 for EC-1..EC-4 and ET-1 for an unknown condition. It executes
nothing, grants nothing, mutates nothing — the CR-3 "resolves nothing
locally" discipline holds. Challenges: CH-5 (conditions are untyped
`errors.New`, not typed conditions), CH-6 (no runtime caller; routing is
caller-opt-in with no ambiguity detector).

## 5. Adversarial sweep (method and result per probe)

**Probe (a) — Engram/lifecycle/governance semantics in the understanding package.**
Method: full-text regex sweep over `lattice/internal/understanding/*.go`
for `engram|lifecycle|governance|schedule|stimulus|projection|re-evaluate|reevaluate`
(case-insensitive), followed by manual reading of every hit.
Result: every hit is (i) scan vocabulary inside the enforcement markers
themselves (`machineryMarkers`, admission.go L189–192 — legitimate),
(ii) documentation comments, or (iii) the refusal constants. **No
machinery, no schedule, no projection, no stimulus, no re-evaluation
implementation exists.** No B-1/B-3 semantic leak found.

**Probe (b) — authority-granting surface (designation ≠ grant).**
Method: read of `resolve.go` in full (the only authority-adjacent
surface), the admission pipeline (`artefact.go` Admit), `provenance.go`
pr5Delegation, and the generated contract (`gen.Understanding`).
Result: resolution returns seam outcomes (facts about designation); no
API grants, elevates or authorises; `pr5Delegation` requires an
authority-posture *declaration* in provenance, it grants nothing. The
class structurally lacks any grant surface. **Confirmed: no
authority-granting surface exists.**

**Probe (c) — trust never persists/propagates; Layer-A absent.**
Method: read `trust.go` in full (stateless evaluation; `Verdict` returned
to the caller's frame and discarded; no cache field exists); grep the
package for `cache|persist|store.Put|Save`; read
`authoritytrust/gate.go` and the generated `AuthorityClaimClasses`
mechanism.
Result: zero trust state exists anywhere in the package; the replay P-3
evaluation's verdict is discarded (RP-6); the only persistence is the
certified admission pipeline (permitted; records persist through
admission, not the boundary). Layer-A: the pipeline does execute
`authoritytrust.AdmitGate` at persist, but the Understanding class is
**outside claim scope** — its `Authority` field is `string`, not the
declared `StructuredRecord` claim surface, so the gate accepts it
unexamined by construction. **Confirmed, and strengthened: Layer-A
absence holds mechanically, not only by assertion.**

**Probe (d) — provenance crossing events never modify chains.**
Method: read `boundary.go` ObserveProvenance, `provenance.go`
AppendOnlyLineage, `replay.go` P-2; read
`TestAppendOnlyLineageExtendsNeverRewrites`.
Result: the boundary-side observation returns a map copy; extension is a
new map, append-only, duplicate-key refusal typed; replay carries the
baseline chain unchanged. **Confirmed at the map level**, with the
memory-level aliasing caveat CH-3.

**Probe (e) — boundary ambiguity routes to CR-3, never resolved locally.**
Method: read `Escalate`, `resolve.go` (`AmbiguityNote`, `FF4Only`),
grep for all `Escalate` call sites.
Result: the routing function resolves nothing locally; resolution
ambiguity is structurally eliminated at seam construction (duplicate
schemes refused); FF-4 is the only reachable resolution failure. **But**
`Escalate` is invoked by **no runtime code path** — only tests call it,
and no surface detects an EC-3 ("outside catalogue") condition. B-5
routing is caller-opt-in, not enforced → CH-6.

**Adversarial construction probes (beyond the five commissioned).**
The validator additionally constructed evasion cases by reading the scan
machinery: (i) a trust verdict carried as a **value** under an innocuous
key (e.g. `"notes": "trust verdict: denied"`) passes `checkMustNotTravel`
and every EB scan — the scans are key-vocabulary-only (admission.go L174–
178 states it; the accepted realisation record does not) → CH-2;
(ii) the same evasion applies to `checkAbsenceGuarantees`, i.e. Engram
staging machinery described in values under innocuous keys → CH-2;
(iii) a consuming context mutating a nested map obtained from
`ObserveProvenance`'s view or the consumed artefact mutates the admitted
record in memory → CH-3.

## 6. Challenges

| ID | Severity | Challenge | Corrective-action disposition |
|---|---|---|---|
| **CH-1** | **MAJOR** | The typed IX/BV refusal surfaces are largely inert. `IX1Refused`, `IX2Refused`, `IX3Refused`, `IX6Refused`, `IX7Refused`, `IX8Refused` and `TrustCrossingRefused` are **never returned by any runtime code path** (verified by exhaustive grep: the only runtime return is `IX5Refused` via `LinkTypedReference`). Enforcement for those classes runs through admission scans whose typed failures (FF-8/FF-9, V-4/V-5) carry **no IX/BV identification**; only BV-6 (`resolve.go` L64–74) and BV-11 (boundary.go L150–164) surface boundary identifiers at runtime. Consequently the EB observations `"ix1_refusal_present"`, `"ix2_refusal_present"`, `"ix3_refusal_present"`, `"ix7_refusal_present"`, `"ix4_refusal_present"` (`evidence.go` L224, L242, L261, L286, L330) are **tautological** — they embed constant text, they do not witness a refusal occurring. The structural prohibitions hold (no Engram fields exist on `gen.Understanding`), but the certification claim of a typed boundary refusal surface per class is documentation-backed, not behaviour-backed, for six of eight classes. | ROUTED — D-CON-1 CR-3 / review mechanism. Options for disposition: (a) wire each IX refusal into its earliest-applicable realisation surface, or (b) restate the realisation as structural-absence + admission-scan posture and correct the EB `*_refusal_present` observations to honest labels. Validator performed no code change (read-only commission). |
| **CH-2** | **MAJOR** | The must-not-travel (BV-12), absence-guarantee (BV-1/BV-9) and trust-carriage (BV-5) scans are **key-vocabulary-only**; `scanKeys` inspects keys, never values (admission.go L264–290; the code comments acknowledge it: "never inspects values semantically beyond the marker set"). Trust-class content or Engram staging machinery carried as a **value** under an innocuous key evades admission, EB-1/EB-2/EB-6, and therefore BV-1, BV-5, BV-9 and BV-12 as realised. The accepted realisation record (:8:9 D-6 §4) claims these violations realised by the scans **without recording the key-only limitation**. The fail-closed posture is thereby weaker than the accepted records assert. | ROUTED — review mechanism. Corrective options: value-level marker scan, digest-anchored carriage normalisation, or an explicit recorded limitation with scope analysis. Not correctable by this validator. |
| **CH-3** | **MAJOR** | The read-only realisation is **shallow**. `ObserveProvenance` copies the top-level map but its values alias the record's nested structures (admission carriage contains nested `map[string]any` / `[]any` — see `nonEmptyProvenanceElement`, provenance.go L106–121); `ConsumeAsInput` returns the record struct whose nested maps alias the admitted record. A consuming context that mutates nested content **mutates the admitted record in memory**, contradicting IP-3's "the returned view is a copy", the IP-1 immutability posture, and the BV-10 "chain is never mutated across the crossing" claim at the memory level. `TestBoundaryConsumeAsInputIsReadOnly` and `TestBoundaryObserveProvenance` assert only top-level fields (Id, digest, a scalar key) and cannot detect this. | ROUTED — review mechanism. Corrective options: deep-copy the observation view and consumed carriage, or document the in-memory aliasing scope explicitly as a limitation with caller-discipline requirements. |
| **CH-4** | **MAJOR** | Three of the eight EB builders are **unconditional constants that observe nothing**: `BoundaryEvidenceEB3`, `BoundaryEvidenceEB7`, `BoundaryEvidenceEB8` (`evidence.go` L251–264, L338–350, L356–367) take no input and perform no check. EB-8's observation asserts "escalation conditions exercised as routing" yet the builder exercises nothing (the behavioural exercise lives only in `TestBoundaryEscalationRouting`); EB-3 asserts "zero authority flow on consumption" without exercising any consumption event, although :8:6 D-7 §5 item 4 requires "at least one genuine consumption event with zero authority flow **witnessed** (EB-3)"; EB-7 asserts append-only/read-only posture without exercising it. The :8:10 D-4 §4 claim "All eight items are produced by executable builders from a live demonstration run — **nothing is hand-authored**" overstates: three observations are hand-authored constant strings embedded in the live run's package. | ROUTED — review mechanism. Corrective options: convert EB-3/EB-7/EB-8 into exercising builders (consume via `ConsumeAsInput`, extend via `AppendOnlyLineage`, route via `Escalate`) or restate :8:10 D-4 §4's authorship claim. |
| **CH-5** | MINOR | EC-1..EC-4 escalation conditions are untyped `errors.New` strings (boundary.go L174–181), not typed conditions; only the unknown condition is ET-1-typed. The accepted record's "typed routing conditions" phrasing is realised as typed only for the error case. | ROUTED — review mechanism; low materiality since routing text is correct and nothing executes locally. |
| **CH-6** | MINOR | No runtime path invokes `Escalate` and no surface detects ambiguity or an EC-3 (outside-catalogue) condition; B-5's "ambiguity routes to Authority review" is realised as an opt-in API plus process doctrine, not an enforced route. | ROUTED — review mechanism; consistent with CR-3 being a governance act, but the accepted records should not imply automatic routing. |
| **CH-7** | OBSERVATION | The BV-11/PR-3 floor treats zero lineage (`len(Supersedes)==0 && len(DerivedFrom)==0`) as unanswerable — identical in admission (`pr3Lineage`, provenance.go L51–57), observation (boundary.go L155–158) and replay (FM-5, replay.go L100–103). Consistent across all three surfaces, but the class therefore admits **no genesis/root record** at all. The accepted corpus does not record this consequence. | ROUTED for Authority awareness; no action required by this validator. |
| **CH-8** | OBSERVATION | `BoundaryReferences` permits typed targets to `FA-ENGRAM` and `knowledgeClasses` includes `FA-ENGRAM` (admission.go L117, L157): the artefact may carry outbound typed references to Engram-side records and cite Engram records as source knowledge. This is the consumed R-C6 outbound-declarative-linkage posture and is not a leak, but the asymmetry (artefact → Engram typed linkage) deserves explicit Authority awareness. | ROUTED for awareness; consumed posture, unchanged. |
| **CH-9** | OBSERVATION | The replay-half and EB-4 evidence builders accept a caller-supplied `ReplayReport`; nothing binds the report to a live replay execution. A fabricated report (`DigestMatch: true`, four phases) yields valid-looking E-1/EB-4 evidence. Evidence-integrity rests on caller discipline, not on builder-verified provenance of the report. | ROUTED; the corpus discipline (:8:6 D-7 §5) is the compensating control. |
| **CH-10** | OBSERVATION | The admission pipeline executes `authoritytrust.AdmitGate` (Layer-A) at persist; for this class the gate is a structural pass-through (out of claim scope — `Authority` is `string`, not `StructuredRecord`). Verified mechanically rather than asserted; recorded so the "Layer-A absent" claim is read accurately (absent *on the class*, not absent *from the pipeline*). | ROUTED for awareness; consistent with the accepted records. |

## 7. VQ-4 — Are boundary obligations correctly implemented?

**Answer: yes at the level of executed behaviour — no prohibited crossing
is executable in the realised machinery — but the accepted certification
claims overstate the realised enforcement and evidence surfaces in four
material respects (CH-1..CH-4).**

Verified as claimed: the B-1..B-5 canonical claims are carried in the
implementation header and honoured structurally (`gen.Understanding` has
no Engram, trust, governance or lifecycle fields); the IX→BV coded map is
complete and exactly as commissioned (IX-1..IX-8 → BV-1..BV-4, BV-6..BV-9,
confirmed by `TestIXRefusalsCarryBVRealisations`); BV-5, BV-10, BV-11 and
BV-12 have real realisation surfaces; IP-1..IP-6 are realised; EC-1..EC-4
route to D-CON-1 CR-3 and execute nothing; trust is stateless and
Layer-A is mechanically absent on the class; provenance is read-only at
the boundary and append-only from the record side; all boundary-relevant
tests pass (40/40, 2026-11-27).

Not as claimed: six of eight IX refusal surfaces are inert constants whose
identifiers never appear on a runtime failure (CH-1); the scan machinery
that carries BV-1/BV-5/BV-9/BV-12 is key-only and value-evasible, a
limitation absent from the accepted records (CH-2); the read-only
realisation is shallow at the memory level (CH-3); three EB builders are
constants presented as live-run observations (CH-4).

Consequently the prohibition **behaviour** survives independent scrutiny;
the prohibition **narrative** (typed refusal surfaces per class, whole-
value carriage integrity, fully behavioural EB corpus) does not, in four
MAJOR respects. These are certification-record deficiencies, not executed
boundary leaks. VQ-7 implications (blocker-level findings) are for the
D-6 determination: this validator rates no challenge as BLOCKER — no
prohibited crossing was found executable — but CH-1..CH-4 are MAJOR and
must be dispositioned before the boundary certification claims are relied
on at closure.

## 8. Non-Claims

- **No certification is conferred, confirmed, renewed or strengthened by
  this review.** This is a challenge record, not an acceptance act.
- The validator performed no implementation, doctrine, evidence or
  certification-policy modification; no pause was lifted; no closure
  action was taken; no lattice file was written (commands were read-only
  test executions only).
- No challenge herein disposes any concern; every disposition route named
  above places the matter with the Authority / established review
  mechanisms (commission §6).
- Final determination authority over VQ-4, VQ-7 and ECOS-F:8 closure
  readiness rests with D-6/Authority.
- This review does not amend B-1..B-5, IP-1..IP-6, IX-1..IX-8,
  BV-1..BV-12, EC-1..EC-4, EB-1..EB-8 or any accepted record.

*End of D-4.*
