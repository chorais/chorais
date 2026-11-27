# ECOS-F:8:9 D-6 — Boundary Realisation

> Work unit: **ECOS-F:8:9** — Understanding Realisation Activity
> (AUTHORITY-ECOS-F-8-9-COMMISSION-01 §5 D-6; acceptance criterion
> **AC-8-9-8**). Date: 2026-11-27.
> Status: **IMPLEMENTED — B-1..B-5, IP-1..IP-6, IX-1..IX-8, BV-1..BV-12
> REALISED FAIL-CLOSED.**
>
> **IMPLEMENTATION record** — the first code-writing work unit of
> ECOS-F:8; it supersedes the zero-code posture of :8:2–:8:7, which was
> correct for those specification/integration commissions. The accepted
> corpus is consumed closed and governing, unchanged (SP-1..SP-7,
> V-1..V-9, PR-1..PR-6, CS-1..CS-10, RP-1..RP-6, FM-1..FM-5, B-1..B-5,
> IP-1..IP-6, IX-1..IX-8, BV-1..BV-12, INV-8-1..INV-8-29). Register stays
> **Revision 14** (additive in-14 only); no ADR or D-CON register edit;
> Authority stays Text; no trust persistence anywhere. **B-1..B-5 are the
> sole canonical boundary identifiers** per
> AUTHORITY-RC-8-6-1-DISPOSITION-01 (AD-RC-1/AD-RC-2/AD-RC-4: DP-6-5 rows
> are source mappings into the canonical model). Fail-closed throughout;
> no authority-granting semantics.

## 1. What was realised

Executable implementation and demonstration of the Engram Boundary
(ECOS-F:8:6 D-1/D-2/D-6, consumed unchanged) in
`lattice/internal/understanding/boundary.go`, using the canonical
B-1..B-5 labels established by AUTHORITY-RC-8-6-1-DISPOSITION-01. The
file's governing header states the canonical adoption verbatim
(boundary.go L10–12):

> The Engram Boundary (ECOS-F:8:6 D-1/D-2/D-6, adopted as the governing
> boundary baseline; canonical identifiers B-1..B-5 per
> AUTHORITY-RC-8-6-1-DISPOSITION-01)

and the five canonical claims (boundary.go L14–22): B-1 the artefact
never constructs, stages or pre-stages Engram Construction or any Engram
Candidate; B-2 consumable by Engram Construction without conferring
authority — designation ≠ grant, consumption is not authorisation; B-3
exercises no governance authority; B-4 interaction crosses only through
typed references; B-5 boundary ambiguity routes to Authority review
under D-CON-1 CR-3.

## 2. The typed refusal surface (BoundaryRefusal)

| Element | Realisation | Locator |
|---|---|---|
| Refusal type | `BoundaryRefusal{IX, BV, Detail}` — the IX class, the BV realisation and the detail; refusals are conditions, never records; denials persist nothing (INV-8-13) | `boundary.go` L34–38 |
| Error surface | `Error()` renders `IX / BV: Detail` | `boundary.go` L41 |
| Refusal vocabulary | The IX refusal `var` block — one typed refusal per prohibited interaction class, each carrying its catalogue realisation | `boundary.go` L47–83 |
| Trust-carriage refusal surface | `TrustCrossingRefused` — the shared IX-4/BV-4 refusal constant, FF-10-classified where manifested as a refusal surface; lawful IP-4 posture stated ("the artefact is the evaluated subject, never the evaluator") | `boundary.go` L194–195 |

Fail-closed posture, verbatim (boundary.go L44–46): "The fail-closed
refusal stands at every stage of escalation (EC-1..EC-4); no refusal is
ever a warning, a degradation or a deferred condition."

## 3. IX → BV canonical mapping (as coded)

Read from the refusal `var` block (boundary.go L47–83) and confirmed by
test (`TestIXRefusalsCarryBVRealisations`, understanding_test.go
L553–567):

| Refusal | Locator | IX class | BV realisation | Canonical claim refused |
|---|---|---|---|---|
| `IX1Refused` | boundary.go L51–52 | IX-1 | **BV-1** | B-1 — Engram Construction staging machinery prohibited (INV-8-15); the record is inadmissible; the crossing never exists |
| `IX2Refused` | boundary.go L55–56 | IX-2 | **BV-2** | B-3 — governance-adjacent surfaces refuse typed; authority-granting semantics barred (C-4) |
| `IX3Refused` | boundary.go L59–60 | IX-3 | **BV-3** | B-2 — consumption does not confer authority; designation, resolution and provenance never authorise; escalates EC-2 |
| `IX4Refused` / `TrustCrossingRefused` | boundary.go L64–65; L194–195 | IX-4 | **BV-4** | trust carriage across the boundary is prohibited (INV-8-28; INV-8-8; ADR-0157 D-5 MUST-NOT-travel) |
| `IX5Refused` | boundary.go L68–69 | IX-5 | **BV-6** | B-4 — untyped or non-deterministic linkage never resolves (INV-8-18/8-19/8-20) |
| `IX6Refused` | boundary.go L72–73 | IX-6 | **BV-7** | resolution-side widening prohibited — no cached resolution state, no persisted seam outcome, no second resolution pathway (ADR-0153 D-7) |
| `IX7Refused` | boundary.go L77–78 | IX-7 | **BV-8** | replay-side conversion prohibited (INV-8-25; R-4); replay never converts a replayed artefact into an Engram |
| `IX8Refused` | boundary.go L81–82 | IX-8 | **BV-9** | lifecycle transmutation prohibited — consumption is an event, not an artefact lifecycle transition; the artefact is immutable under consumption |

The commission's IX→BV pairing (IX-1→BV-1, IX-2→BV-2, IX-3→BV-3,
IX-4→BV-4, IX-5→BV-6, IX-6→BV-7, IX-7→BV-8, IX-8→BV-9) is exactly what
the code carries.

## 4. BV-1..BV-12 as a closed prohibited-crossing catalogue posture

The eight IX refusals above realise BV-1..BV-4 and BV-6..BV-9. The
remaining catalogue entries are realised at their earliest applicable
layer, exactly once — no new failure class, per :8:6 D-6 §4:

| Violation | Realisation surface | Locator |
|---|---|---|
| BV-5 (Layer-A trust surface / trust stored on record or cache) | Refused on `TrustCrossingRefused` ("Layer-A trust surfaces on the artefact and trust stored on the record or any cache are refused typed (BV-5; INV-8-29/8-26)") and scanned by the EB-6 trust-marker carriage scan | `boundary.go` L191; `evidence.go` L318 (`scanAllCarriage(a, trustMarkers)`) |
| BV-6 (untyped linkage) | Also refused at the seam-crossing resolution point — untyped, discovery-expression and locator-bearing forms never resolve | `resolve.go` L62–75 |
| BV-7 (resolution widening) | FF-4-only seam resolution; no cached state, no second pathway (the resolver adds none) | `resolve.go` L11–17 |
| BV-10 (provenance chain mutation across the crossing) | The observation point returns a copy and never mutates the chain ("the chain is never mutated across the crossing (BV-10; CR-5; INV-8-7)"); extension is append-only | `boundary.go` L129; `understanding_test.go` L348–358 (`TestAppendOnlyLineageExtendsNeverRewrites`) |
| BV-11 (floor lowering / silent acceptance of an unanswerable element) | FF-9 fail closed at the observation point — never silently accepted (INV-8-9) | `boundary.go` L150–164 |
| BV-12 (trust-class content in provenance) | Trust-marker vocabulary scanned over every carriage surface at admission (must-not-travel) | `admission.go` L179 (`trustMarkers`), L197–206 (`checkMustNotTravel`) |

Catalogue closure is a posture, not an extension: no crossing outside
BV-1..BV-12 exists under the consumed law, and a proposed crossing that
appears to fall outside the catalogue routes as EC-3 (below) — itself a
consumed catalogue provision (:8:6 D-6 §3 closure claim, consumed
unchanged).

## 5. InteractionGate — IP-1..IP-6 realisation map

`InteractionGate` (boundary.go L89) is the stateless boundary-preservation
gate ("preservation is a property of the interaction, not a record",
L87–88). Realisation of the permitted interaction classes (:8:6 D-2 §4,
consumed unchanged):

| Class | Permitted interaction | Realisation | Locator |
|---|---|---|---|
| IP-1 | Input consumption | `ConsumeAsInput` — read-only consumption over the admitted record: the artefact is returned as received, consumption never mutates the artefact (IX-8 posture; INV-8-6) and confers no authority (B-2); any request to construct, stage or authorise through consumption is refused typed (IX-1/IX-3) | `boundary.go` L94–106 |
| IP-2 | Typed reference linkage | `LinkTypedReference` — the only lawful crossing linkage is a typed L2 reference over an L1 identity, deterministic in intent and locator-free; untyped, discovery-expression or locator linkage refused typed (BV-6; IX-5) | `boundary.go` L108–123 |
| IP-3 | Read-only provenance visibility | `ObserveProvenance` — returns a copy of the PR-1..PR-6 carriage for evaluability at the consuming context's own use point; carried ≠ trusted; the observation floor is enforced (below) | `boundary.go` L125–144 |
| IP-4 | Trust evaluation on the consuming side | Layer-B use-time evaluation — the artefact is the evaluated subject, never the evaluator; zero trust state crosses; verdict discarded at post-use | `trust.go` L56–94 (`EvaluateAtUse`); posture stated at `boundary.go` L191–193 |
| IP-5 | Replay-path coexistence | Replay re-produces the artefact with zero Engram-side effect; replay evidence enters through admission if persisted | `replay.go` L78–182 (`Replay`); INV-8-25 consumed unchanged |
| IP-6 | Precedence linkage in the historical chain | Typed declarative linkage through the seam only — the designation form resolves exactly, no lifecycle coupling | `resolve.go` L78–84 (`ResolveIdentity`); consumption event, not lifecycle transition (B-5 posture of :8:0 D-6, consumed) |

### 5.1 The observability floor (IP-3 → BV-11 posture / FF-9)

`validatePostureFloorObservability` (boundary.go L150–164) enforces that
required provenance remains answerable when observed across the boundary:
an unanswerable PR-1 authority origin, PR-3 lineage or PR-6 integrity
context is **FF-9, typed, loud, fail closed — never silently accepted**
(INV-8-9). This is the BV-11 posture at the observation point and the
FF-9 floor of :8:4, consumed unchanged. The same floor check is reused by
replay at P-1 (replay.go L100–103, FM-5 posture), so the boundary and
replay paths enforce one floor, not two.

## 6. Escalate — EC-1..EC-4 routed under D-CON-1 CR-3

`Escalate` (boundary.go L166–185) realises the escalation conditions of
:8:6 D-6 §5 as typed routing conditions under D-CON-1 CR-3 (B-5; BP-5).
Verbatim discipline (L168–171): "Escalation never executes the prohibited
crossing: the fail-closed refusal stands at every stage of escalation.
The returned condition records the route; it persists nothing and
disposes nothing locally (CR-3 routing resolves nothing locally — it
places disposition with the Authority)."

| Condition | Routing text (coded) | Locator |
|---|---|---|
| EC-1 | violation observed in an accepted baseline; affected status suspended for the concern pending Authority disposition (B-5) | `boundary.go` L174–175 |
| EC-2 | violation attempt implies an authority-flow claim (BV-3); only the Authority can dispose of an authority claim | `boundary.go` L176–177 |
| EC-3 | proposed mechanism falls outside the closed BV-1..BV-12 catalogue; constitutional question, never resolved by local invention | `boundary.go` L178–179 |
| EC-4 | same violation class recurs across distinct accepted consumers; systemic, not local — CR-3 with recurrence evidence | `boundary.go` L180–181 |
| unknown | ET-1 typed refusal — no unclassified escalation exists | `boundary.go` L182–184 |

No escalation path grants authority, mutates the artefact, or executes
the crossing it describes.

## 7. Behavioural demonstration (test evidence)

| Demonstration | Test | Locator |
|---|---|---|
| IP-1 read-only consumption — the artefact is unchanged under consumption (identity and carried digest equal; IX-8 posture) | `TestBoundaryConsumeAsInputIsReadOnly` | `understanding_test.go` L494–504 |
| IP-2 typed-only linkage — typed linkage accepted; locator linkage and discovery-expression linkage refused (IX-5) | `TestBoundaryLinkTypedReference` | `understanding_test.go` L506–518 |
| IP-3 provenance observation — carriage read read-only; unanswerable floor at the observation point is FF-9, never silently accepted (BV-11) | `TestBoundaryObserveProvenance` | `understanding_test.go` L520–537 |
| EC-1..EC-4 — every escalation produces a routing condition naming CR-3; unknown condition is ET-1 | `TestBoundaryEscalationRouting` | `understanding_test.go` L539–551 |
| IX→BV map — every IX refusal carries its coded BV realisation; refusal surfaces well-formed; `TrustCrossingRefused` carries IX-4 | `TestIXRefusalsCarryBVRealisations` | `understanding_test.go` L553–567 |
| BV-6/IX-5 at the resolution side — untyped and discovery-expression linkage never resolves | `TestResolveReferenceTypedAndRefusesProhibitedForms` | `understanding_test.go` L323–336 |

Package test suite: `go test ./internal/understanding/` → `ok`
(run 2026-11-27).

## 8. Posture claims

- **Fail-closed throughout**: every refusal is typed, loud and terminal;
  no refusal degrades, retries or defers (boundary.go L44–46).
- **No authority-granting semantics**: consumption, resolution, provenance
  and observation confer nothing (IX-3 refusal text, boundary.go L60;
  B-2 designation ≠ grant).
- **Conditions, never records**: refusals and escalations persist nothing
  (INV-8-13); the gate holds no state (boundary.go L87–88).
- **No doctrine altered**: B-1..B-5, IP-1..IP-6, IX-1..IX-8, BV-1..BV-12,
  EC-1..EC-4 are consumed from the accepted :8:6 corpus verbatim; the
  canonical-labelling adoption is AUTHORITY-RC-8-6-1-DISPOSITION-01's act,
  not this implementation's.

## 9. Explicit non-claims

- No boundary certification is claimed: certification finality remains
  reserved to ECOS-F:8:V-01 independent validation and Authority
  acceptance (:8:6 D-7 §6 completion model, consumed).
- No Engram capability, persistence or governance mechanism is created;
  all Engram-side realisation remains reserved (:8:6 D-1 §5; commission
  §7 of AUTHORITY-ECOS-F-8-9-COMMISSION-01).
- No new failure class is introduced; every realisation is a member of
  the accepted class set.
- Behavioural evidence for the boundary (EB-1..EB-8) is delivered under
  D-8 (`ECOS-F-8-9-d8-evidence-production-package.md`); assembly remains
  a :8:8 successor obligation.

*End of D-6.*
