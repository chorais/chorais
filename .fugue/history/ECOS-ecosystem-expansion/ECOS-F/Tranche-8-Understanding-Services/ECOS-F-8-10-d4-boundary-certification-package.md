# ECOS-F:8:10 D-4 — Boundary Certification Package

> Work unit: **ECOS-F:8:10** — Certification Evidence Assembly
> (AUTHORITY-ECOS-F-8-10-COMMISSION-01 §5 D-4; acceptance criteria
> **AC-8-10-2**, **AC-8-10-8**, and the boundary half of AC-8-10-3 /
> AC-8-10-12). Date: 2026-11-27.
> Status: **ASSEMBLED — EB-1..EB-8 boundary-half evidence packaged with
> full traceability to B-1..B-5, IP-1..IP-6, IX-1..IX-8, BV-1..BV-12.**
>
> **ASSEMBLY record** — this deliverable consumes and packages ACCEPTED
> evidence only. It creates no new evidence, performs no implementation,
> creates no Engram capability, and amends no doctrine, no ADR, no
> D-CON register and no B-1..B-5 rule (commission §7). No lattice file
> was modified. No Independent Validation is performed (§7 Non-Claims).

---

## 1. Purpose

Commission §5 D-4 requires assembly of the **boundary-half evidence
corpus EB-1..EB-8** with full traceability to **B-1..B-5**,
**IP-1..IP-6**, **IX-1..IX-8** and **BV-1..BV-12**. This package
assembles the accepted evidence model (:8:6 D-7), the violation
catalogue (:8:6 D-6), the realised boundary implementation (:8:9 D-6)
and fresh repository-truth verification into one validation-ready
record for ECOS-F:8:V-01.

## 2. Canonical boundary identifiers (binding)

**B-1..B-5 are the sole canonical boundary identifiers** throughout the
implementation and certification estate, per
**AUTHORITY-RC-8-6-1-DISPOSITION-01**:

- **AD-RC-1** — the AD-4 B-1..B-5 labels remain the governing canonical
  boundary-claim identifiers;
- **AD-RC-2 / AD-RC-4** — the **DP-6-5 boundary rows are source
  mappings into the canonical B-1..B-5 model** ("DP-6-5 → mapped to
  B-1..B-5 for all future evidence, certification, validation and
  implementation activity"); they are not alternative identifiers;
- **AD-RC-3** — the disposition is a labelling harmonisation only: no
  semantic reinterpretation, addition, removal or modification of any
  accepted boundary obligation;
- **AD-RC-5** — EB-1..EB-8 remain unchanged; no evidence-model
  amendment was required or made.

Accordingly, every traceability row below cites canonical **B-n**
identifiers; where the consumed :8:6 corpus states a demand under the
DP-6-5 reading, that row is cited as a **source mapping into** the
canonical B-claim, never as a competing label. The disposition closed
RC-8-6-1 and removed it from the active CR-3 inventory.

Canonical B-1..B-5 as realised (`boundary.go` L14–22; :8:9 D-6 §1):

| Claim | Canonical text |
|---|---|
| **B-1** | The artefact never constructs, stages or pre-stages Engram Construction or any Engram Candidate |
| **B-2** | Consumable by Engram Construction without conferring authority — designation ≠ grant; consumption is not authorisation |
| **B-3** | The artefact exercises no governance authority |
| **B-4** | Interaction crosses only through typed references |
| **B-5** | Boundary ambiguity routes to Authority review under D-CON-1 CR-3 |

## 3. Sources consumed

| Source | Consumed content | Locator |
|---|---|---|
| **:8:6 D-7 B-1..B-5 Evidence Model (accepted)** | EB-1..EB-8 definitions (union of AD-4 rule text and DP-6-5 rows), production requirements, completion model | `ECOS-F-8-6-d7-b1-b5-evidence-model.md` §3–§6 |
| **:8:6 D-6 Boundary Violation Catalogue (accepted)** | BV-1..BV-12 closed prohibited-crossing catalogue; EC-1..EC-4 escalation conditions | `ECOS-F-8-6-d6-boundary-violation-catalogue.md` |
| **:8:9 D-6 Boundary Realisation (accepted)** | Executable realisation: `BoundaryRefusal`, IX→BV map, `InteractionGate` IP-1..IP-6, observability floor, `Escalate` | `ECOS-F-8-9-d6-boundary-realisation.md` §2–§8 |
| **:8:9 D-8 Evidence Production Package (accepted)** | Realised EB corpus builders and locator table | `ECOS-F-8-9-d8-evidence-production-package.md` §4 |
| **AUTHORITY-RC-8-6-1-DISPOSITION-01** | Canonical labelling disposition (§2 above) | This directory |
| **AUTHORITY-ECOS-F-8-9-REVIEW-01** | RF-6 boundary realisation accepted; B-1..B-5 governing throughout; no prohibited-crossing behaviour submitted | `AUTHORITY-ECOS-F-8-9-REVIEW-01.md` §2 RF-6 |
| **Implementation truth (lattice)** | `internal/understanding/boundary.go`, `resolve.go`, `evidence.go`; test suite; Revision 14 | §6 Verification Record |

## 4. The assembled boundary corpus (EB-1..EB-8)

Each row gives the consumed evidence definition, the realised builder,
the canonical B-claim(s) served, and the full traceability set. All
eight items are produced by executable builders from a live
demonstration run — nothing is hand-authored.

| ID | Evidence element witnessed (consumed definition, :8:6 D-7 §4) | Builder + observation | Canonical B-claim(s) | Traceability |
|---|---|---|---|---|
| **EB-1** | Construction separation — the admitted artefact cannot become, stage or construct an Engram: no Engram fields/machinery, no lifecycle machinery; hand-off is a consumption event, not a lifecycle transition | `BoundaryEvidenceEB1` — scans all carriage for Engram/lifecycle machinery (clean required); IX-1 refusal present | **B-1** | INV-8-15/8-17; DP-6-1-a, DP-6-1-d; DP-6-5 boundary-integrity row (source mapping into B-1); IX-1 → **BV-1**; :8:0 D-6 §3 |
| **EB-2** | No governance effect — no boundary crossing satisfies, replaces or alters a governance decision | `BoundaryEvidenceEB2` — scans all carriage for governance-effecting content (clean required); IX-2 refusal present | **B-3** (also discharges the DP-6-5 no-governance row, a source mapping into B-3) | INV-8-16; DP-6-1-b; M6-3; IX-2 → **BV-2** |
| **EB-3** | Consumable-without-conferral — consumption, resolution success and favourable provenance confer nothing (designation ≠ grant) | `BoundaryEvidenceEB3` — zero authority flow on consumption: designation confers nothing, resolution confers nothing, favourable provenance confers nothing; IX-3 refusal present | **B-2** | `register.yaml` designation-rule (L420–425: "references authority and never confers it"); DP-6-4-b; D-2 IP-1; IX-3 → **BV-3** |
| **EB-4** | Replay/boundary separation — replay produces no governance effect and never converts a replayed artefact into an Engram (shared seam INV-8-25, boundary side) | `BoundaryEvidenceEB4` — requires a complete P-1..P-4 digest-matched replay (partial claim is FM-3, divergent replay is FM-2); zero replay governance effect; no conversion to Engram; IX-7 refusal present | **B-3** (replay row) | INV-8-25; DP-6-1-d; DP-5-3; R-4; IX-7 → **BV-8**; interface to E-3 (replay half) from the opposite side |
| **EB-5** | Typed-reference linkage — all external linkage is typed L2, no persisted discovery expression, no persisted locator or cached resolution; resolution at use through the seam at Revision 14 | `BoundaryEvidenceEB5` — re-runs the full typed-reference check over the record; RG-1 at Revision 14 | **B-4** | INV-8-18/8-19/8-20; DP-6-4-a..d; DP-6-4 row (source mapping into B-4); IX-5 → **BV-6**; IX-6 → **BV-7**; `seam.go` L54–57 |
| **EB-6** | Trust boundary integrity — zero trust propagation, zero trust storage (record and cache), evaluation-only-at-use, Layer-A absence | `BoundaryEvidenceEB6` — trust-marker vocabulary scan over all carriage (clean required); IX-4 refusal present | Trust-integrity posture underpinning **B-2/B-3**; the DP-6-5 trust-boundary row is a **source mapping into the canonical model** (per AD-RC-2), not a separate B-claim | INV-8-26/8-27/8-28/8-29; DP-6-2-a..d; :8:6 D-3; IX-4 → **BV-4**; **BV-5** (Layer-A/cache surface) via scan |
| **EB-7** | Provenance boundary integrity — read-only, extend-only provenance across boundaries; FF-9 fail-closed on unanswerable elements; chain untouched by any crossing | `BoundaryEvidenceEB7` — consumption read-only; extension append-only via `AppendOnlyLineage`, never from the other side of a crossing; unanswerable element FF-9 fail closed, never silent acceptance | Provenance-integrity posture underpinning **B-2** / IP-3; the DP-6-5 provenance row is a **source mapping into the canonical model** (per AD-RC-2) | CR-5; INV-8-7/8-9/8-10; DP-6-3-a..d; :8:6 D-4; **BV-10** (chain never mutated, `boundary.go` L129); **BV-11** (FF-9 floor, `boundary.go` L150–164); **BV-12** (trust-class content in provenance, `admission.go` L179/L197–206) |
| **EB-8** | Ambiguity routing — boundary ambiguity routes to Authority review under D-CON-1 CR-3 and resolves nothing locally; escalation conditions exercised as routing; fail-closed posture held throughout | `BoundaryEvidenceEB8` — EC-1..EC-4 exercised as routing; unknown condition is ET-1; no escalation executes the crossing | **B-5** | AD-4 B-5; BP-5; :8:6 D-6 §5–§6; EC-1..EC-4 (`boundary.go` L166–185); RC-8-6-1 routed and CLOSED (AUTHORITY-RC-8-6-1-DISPOSITION-01 AD-RC-6) |

**Completeness (assembled):** EB-1..EB-8 are jointly necessary and
sufficient for the Engram half of M6-10 — each traces to a consumed
obligation (DP-6-5 row as a source mapping, DP-6-1..DP-6-4 condition, or
ratified AD-4 rule), and under the canonical labelling every B-1..B-5
claim is witnessed by at least one element (:8:6 D-7 §4, accepted).

## 5. Full traceability matrices

### 5.1 Canonical B-1..B-5 coverage

| Canonical claim | Witnessing EB element(s) | Permitted-class realisation (IP) | Prohibited-class refusals (IX → BV) | Violation posture (BV) |
|---|---|---|---|---|
| **B-1** never constructs/stages | EB-1 | IP-1 (`ConsumeAsInput` — construction requests refused through consumption) | IX-1 → BV-1; IX-8 → BV-9 (lifecycle transmutation) | BV-1, BV-9 |
| **B-2** consumable without conferring authority | EB-3; EB-6, EB-7 (integrity postures) | IP-1; IP-3 (`ObserveProvenance`, read-only, carried ≠ trusted) | IX-3 → BV-3; IX-4 → BV-4 (trust carriage) | BV-3, BV-11 (silent acceptance floor) |
| **B-3** no governance authority | EB-2; EB-4 (replay row) | IP-5 (replay-path coexistence, zero Engram-side effect) | IX-2 → BV-2; IX-7 → BV-8 (replay-side conversion) | BV-2, BV-8 |
| **B-4** typed references only | EB-5 | IP-2 (`LinkTypedReference`); IP-6 (precedence linkage through the seam) | IX-5 → BV-6 (untyped linkage); IX-6 → BV-7 (resolution widening) | BV-6, BV-7 |
| **B-5** ambiguity routes to Authority review | EB-8 | IP-6 posture (consumption event, not lifecycle transition) | EC-1..EC-4 typed routing; unknown → ET-1 | Catalogue closure posture: a proposed crossing outside BV-1..BV-12 routes as EC-3 — itself a consumed catalogue provision (:8:6 D-6 §3) |

### 5.2 IX-1..IX-8 → BV realisation map (as coded, accepted)

From the refusal `var` block (`boundary.go` L47–83), confirmed by
`TestIXRefusalsCarryBVRealisations` (accepted :8:9 D-6 §3):

| Refusal | IX class | BV realisation | Canonical claim refused |
|---|---|---|---|
| `IX1Refused` | IX-1 | **BV-1** | B-1 — Engram Construction staging machinery prohibited (INV-8-15); the record is inadmissible; the crossing never exists |
| `IX2Refused` | IX-2 | **BV-2** | B-3 — governance-adjacent surfaces refuse typed; authority-granting semantics barred |
| `IX3Refused` | IX-3 | **BV-3** | B-2 — consumption does not confer authority; designation, resolution and provenance never authorise; escalates EC-2 |
| `IX4Refused` / `TrustCrossingRefused` | IX-4 | **BV-4** | trust carriage across the boundary is prohibited (INV-8-28; INV-8-8; ADR-0157 D-5 MUST-NOT-travel) |
| `IX5Refused` | IX-5 | **BV-6** | B-4 — untyped or non-deterministic linkage never resolves (INV-8-18/8-19/8-20) |
| `IX6Refused` | IX-6 | **BV-7** | B-4 — resolution-side widening prohibited: no cached resolution state, no persisted seam outcome, no second pathway (ADR-0153 D-7) |
| `IX7Refused` | IX-7 | **BV-8** | B-3 (replay row) — replay never converts a replayed artefact into an Engram (INV-8-25; R-4) |
| `IX8Refused` | IX-8 | **BV-9** | B-1 — lifecycle transmutation prohibited; consumption is an event, not an artefact lifecycle transition; the artefact is immutable under consumption |

The commission's IX→BV pairing (IX-1→BV-1, IX-2→BV-2, IX-3→BV-3,
IX-4→BV-4, IX-5→BV-6, IX-6→BV-7, IX-7→BV-8, IX-8→BV-9) is exactly what
the code carries.

### 5.3 BV-1..BV-12 catalogue closure posture

The eight IX refusals realise BV-1..BV-4 and BV-6..BV-9; the remaining
entries are realised at their earliest applicable layer, exactly once —
**no new failure class** (:8:6 D-6 §4, consumed; :8:9 D-6 §4):

| Violation | Realisation surface | EB witness | Locator |
|---|---|---|---|
| BV-5 (Layer-A trust surface / trust stored on record or cache) | Refused on `TrustCrossingRefused`; scanned by the EB-6 trust-marker carriage scan | EB-6 | `boundary.go` L191; `evidence.go` L318 |
| BV-6 (untyped linkage) | Also refused at the seam-crossing resolution point | EB-5 | `resolve.go` L62–75 |
| BV-7 (resolution widening) | FF-4-only seam resolution; no cached state, no second pathway | EB-5 | `resolve.go` L11–17 |
| BV-10 (provenance chain mutation across the crossing) | Observation point returns a copy and never mutates the chain; extension append-only | EB-7 | `boundary.go` L129; `TestAppendOnlyLineageExtendsNeverRewrites` |
| BV-11 (floor lowering / silent acceptance of an unanswerable element) | FF-9 fail closed at the observation point — never silently accepted | EB-7 | `boundary.go` L150–164 |
| BV-12 (trust-class content in provenance) | Trust-marker vocabulary scanned over every carriage surface at admission (must-not-travel) | EB-6/EB-7 | `admission.go` L179, L197–206 |

Catalogue closure is a posture, not an extension: no crossing outside
BV-1..BV-12 exists under the consumed law, and a proposed crossing that
appears to fall outside the catalogue routes as EC-3 — itself a
consumed catalogue provision (:8:6 D-6 §3, consumed unchanged).

### 5.4 IP-1..IP-6 permitted-class realisation (accepted :8:9 D-6 §5)

`InteractionGate` (`boundary.go` L89) is the stateless boundary-
preservation gate: "preservation is a property of the interaction, not
a record" (L87–88).

| Class | Permitted interaction | Realisation | Locator |
|---|---|---|---|
| IP-1 | Input consumption | `ConsumeAsInput` — read-only; the artefact is returned as received; consumption never mutates (IX-8 posture; INV-8-6) and confers no authority (B-2) | `boundary.go` L94–106 |
| IP-2 | Typed reference linkage | `LinkTypedReference` — typed L2 over L1, deterministic in intent, locator-free; untyped/discovery-expression/locator linkage refused typed (BV-6; IX-5) | `boundary.go` L108–123 |
| IP-3 | Read-only provenance visibility | `ObserveProvenance` — returns a copy of the PR-1..PR-6 carriage; carried ≠ trusted; observability floor enforced (unanswerable PR-1/PR-3/PR-6 is FF-9, fail closed — the BV-11 posture) | `boundary.go` L125–144; L150–164 |
| IP-4 | Trust evaluation on the consuming side | Layer-B use-time evaluation — the artefact is the evaluated subject, never the evaluator; zero trust state crosses; verdict discarded at post-use | `trust.go` L56–94; posture at `boundary.go` L191–193 |
| IP-5 | Replay-path coexistence | Replay re-produces the artefact with zero Engram-side effect; replay evidence enters through admission if persisted (INV-8-25) | `replay.go` L78–182 |
| IP-6 | Precedence linkage in the historical chain | Typed declarative linkage through the seam only; consumption event, not lifecycle transition | `resolve.go` L78–84 |

## 6. Verification Record

Repository truth verified 2026-11-27 (lattice root
`/Users/calum.shaw-mackay/dev/lattice`; no lattice file modified):

| Command / check | Result |
|---|---|
| `go build ./...` | **PASS** (exit 0) |
| `go vet ./...` | **PASS** (exit 0) |
| `go test ./internal/understanding/...` | **PASS** — `ok … 0.328s`; verbose: **40 PASS / 0 FAIL** |
| Boundary behaviour tests | `TestBoundaryConsumeAsInputIsReadOnly`, `TestBoundaryLinkTypedReference`, `TestBoundaryObserveProvenance`, `TestBoundaryEscalationRouting`, `TestIXRefusalsCarryBVRealisations`, `TestResolveReferenceTypedAndRefusesProhibitedForms` — all PASS (within suite) |
| Register pinning | `contracts/register.yaml` `revision: 14` — **Register stays Revision 14** |
| EB-builders present | `BoundaryEvidenceEB1`..`EB8` at `evidence.go` L212–367 — verified by read |
| Canonical labelling | `boundary.go` L10–22 carries the AUTHORITY-RC-8-6-1-DISPOSITION-01 adoption and the canonical B-1..B-5 claims verbatim |
| Evidence reproducibility | The two-run byte-identity verification recorded in D-3 §5 covers the full 13-item package including EB-1..EB-8 (SHA-256 `c853e692…df8a26`, runs byte-identical, 2026-11-27) |

## 7. Conclusions vs acceptance criteria

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-10-2 All EB-1..EB-8 evidence assembled | **PASS** | §4 — all eight items with definitions, builders, canonical claims and traceability |
| AC-8-10-8 Repository-truth references are verified | **PASS** | §6 — build/vet/test PASS 2026-11-27; Revision 14 confirmed; builders verified in repository |
| AC-8-10-3 (EB half) Milestone claims supported by traceable evidence | **PASS (EB half)** | §5.1–§5.4 — every element traces to B-1..B-5, IP-1..IP-6, IX-1..IX-8 and BV-1..BV-12 through consumed records and code locators |
| AC-8-10-12 (boundary half) Package exists as a complete reviewable artefact | **PASS (this deliverable's half)** | §2–§6 |
| AC-8-10-9 / AC-8-10-10 No implementation, no doctrine change | **PASS** | §6 — verification only; no lattice file modified; B-1..B-5 rules consumed verbatim |

## 8. Non-Claims

- **No certification is claimed.** Certification finality remains
  reserved to ECOS-F:8:V-01 Independent Validation and Authority
  acceptance (commission §7; :8:6 D-7 §6; :8:9 D-6 §9). This package
  performs no Independent Validation; the thirteen standing pauses
  remain UNLIFTED.
- **No new evidence was created**; the accepted EB corpus was consumed
  closed and governing, unchanged (AUTHORITY-RC-8-6-1-DISPOSITION-01
  AD-RC-5: "EB-1 .. EB-8 remain unchanged").
- **No Engram capability, persistence or governance mechanism** is
  created, proposed or implied; all Engram-side realisation remains
  reserved (:8:6 D-1 §5).
- **No new failure class** is introduced or claimed: every realised
  refusal is a member of the accepted IX/BV/FM/FF/ET class set; the
  BV-1..BV-12 catalogue remains closed.
- **No semantic reinterpretation of boundary obligations** was made:
  the canonical-labelling posture stated in §2 is
  AUTHORITY-RC-8-6-1-DISPOSITION-01's act (a labelling harmonisation
  only — AD-RC-3), recorded here, not performed by this assembly.
- **No boundary-evidence item constitutes a governance act, an
  admission decision or an Engram governance mechanism**: boundary
  evidence witnesses refusals, absences and separations — conditions,
  never records (INV-8-13).

*End of D-4.*
