# WSG-PF5 — Discovery Influence Review

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (§7 Discovery Plane Assessment, §10 WSG-PF5) · ADDENDUM-01 (§6 PF-I1/PF-I2) · ADDENDUM-02 (§6 PF-DI1/DI2, §7 PF-RI1/RI2)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / test run / accepted record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~87%). Accepted LRV2 findings are treated as authoritative and are not reopened; this review resolves their destination, not their verdicts.

## 1. Lineage of record — the SR-2 findings

**Fact (accepted record):** the findings this review addresses originate in the LRV2 Coverage
Enrichment programme, disposition `AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-02-DISPOSITION-01`
(and its ADDENDUM-01). The accepted finding was, verbatim in substance:

> The Lens Pattern exists, but only twice.

The two instances identified were:

| Instance | Structure | Execution | Influence |
|---|---|---|---|
| Discovery / Pathfinder Runtime | ✓ | ✓ Executed | **Uncertain** |
| Relationship Behaviour | ✓ | ✓ Executed | **Uncertain** |

**Fact (accepted register):** both were recorded in the LRV2 register of record
(`.fugue/work/tranche-candidates/ECOS-F-16/LRV2/SA-D3-structurally-only-capability-register.md`)
with the pattern **Structure ✓ / Execution ✓ / Influence ?**, citing source evidence:

- **SA-D3 SO-1:** "discovery is proven to *execute*, not proven to *influence understanding*".
- **SA-D3 SO-2:** "relationships are recorded and carried, influence-on-formation unproven".

**Fact (accepted constraint):** the disposition explicitly recorded that these findings
**"shall not be silently promoted to SR-1"** — i.e. no influence claim may be accepted without
differential evidence.

**Fact (routing superseded):** the Tranche-17 DECOR routed CF-LRV2-1 (Discovery Influence
Differential) and CF-LRV2-2 (Relationship Influence Differential) to future LRV2 work. This
commission (SERVICE-REALISATION-02, ADDENDUM-01 §6, ADDENDUM-02 §6–7) explicitly supersedes that
routing for these two items: they are now **first-class Pathfinder acceptance gates** (PF-I1,
PF-I2), resolution destinationed to Pathfinder realisation.

**Terminology note (Fact):** "SR-2" is used in the accepted records with two distinct senses — the
RegistryHub scaling question 2 and the LRV2 capability register classification. Throughout this
deliverable, **SR-2 means the LRV2 classification**: *Structurally realised, operationally
executed, influence uncertain*. The surrounding PF-I1/PF-I2 wording of the commission proves this
sense is intended.

## 2. PF-I1 — Discovery Influence classification

Commission question (ADDENDUM-01 §6): *Does discovery merely locate knowledge, or does discovery
influence understanding?*

### 2.1 Structural evidence — PRESENT

**Fact:** discovery is structurally coupled into the downstream understanding formation path:

- **B-8 discovery executor** (`internal/discovery`) with a closed request key set
  (`request` / `scope.classes` / `materialisation`) — exercised this session.
- **DM-1 discovery chain** (`internal/addressing/chain.go`): six stages — GOVERNANCE-FILTER →
  COLLECTION-FILTER → DISCOVERY → RANKED-CANDIDATES → **DESIGNATION-HANDOFF** →
  REFERENCE-RESOLUTION — with checked monotonic narrowing. The DESIGNATION-HANDOFF stage is the
  structural seam through which discovery output feeds candidate designation downstream: discovery
  output is not a terminal artefact, it is an input to formation.
- **SDK `Session.Discover`** (`sdk/executors.go`) with byte-identical `Rendered` trace and CLI/SDK
  parity tests passing (`TestSDKDiscoverCLIParity`, `TestSDKDiscoverCollectionNarrowing`).

**Inference:** structurally, discovery *can* influence understanding — the handoff seam exists and
the chain contract guarantees that what reaches designation has passed governance and collection
filtering. The pipeline is wired for influence.

### 2.2 Operational evidence — PRESENT

**Fact:** discovery is proven to execute, deterministically, at operational grade:

- `internal/discovery/corpus_test.go`: 28 fixtures, B-8 executed on filesystem, SQLite and
  PostgreSQL, byte-determinism and non-mutation checks — all green at session time.
- Session exercise against a throwaway estate (`/tmp/pf-exercise`): zero-result discovery returned
  a persisted, round-trip-verified record with empty-set ordering digest; DM-1 chain trace captured
  in full (WSG-PF3 §1).

### 2.3 Demonstrated influence — **NOT ESTABLISHED**

**Fact:** no accepted evidence demonstrates that *enabling* discovery changes *outcomes* of
understanding formation relative to *disabling* it. The accepted LRV2 register records exactly
this: SO-1 — execution proven, influence-on-formation unproven. No test, exercise or accepted
record in the programme compares understanding quality, candidate formation or governance
visibility with discovery enabled versus disabled.

**Determination (PF-I1):**

| Evidence class | Status |
|---|---|
| Structural | **PRESENT** |
| Operational | **PRESENT** |
| Demonstrated Influence | **NOT ESTABLISHED** |

**Verdict: SR-2 maintained.** Discovery remains *executed but influence-unproven*. It is not
promoted to SR-1, and it is not demoted: the structural and operational legs are real.

## 3. PF-I2 — Relationship Influence classification

Commission question (ADDENDUM-01 §6): *Do relationships merely connect knowledge, or do
relationships shape understanding?*

### 3.1 Structural evidence — PRESENT

**Fact:** relationships are structurally first-class:

- **FA-RELATIONSHIP** contract class with `Type` as a `VocabularyReference` (not a closed enum) —
  `internal/contract/gen/latticecontracts_gen.go` L1072–1082.
- Relationship aggregate carries **Incoming/Outgoing Relationship References**.
- **Relationship acceptance ladder** exists in `internal/behaviour/relationship.go`.
- **Strategy vocabulary** realised in understanding: `{"Supports","Contradicts"}`
  (`cmd/lattice/understand.go` L229); **lens vocabulary** realised in the reference runtime:
  `{supports, contradicts, corroborates, challenges, derived-from}` (`cmd/lrv/main.go` L1646).

**Fact (vocabulary asymmetry):** `Corroborates`, `Derives`, `Challenges` (title-case) are absent
from Go code vocabularies; `derived-from` appears only as lens vocabulary. The participation
vocabulary for traversal is therefore **not yet ratified as a closed set** — recorded as a
realisation requirement (WSG-PF3 §4), never to be invented by Pathfinder.

**Inference:** structurally, relationships *can* shape understanding — the understanding strategy
vocabulary consumes relationship types as inputs to reasoning, and the acceptance ladder gates what
relationships may participate.

### 3.2 Operational evidence — PRESENT

**Fact:** relationship records are created, certified, queried and carried through the operational
runtime (FA-RELATIONSHIP is in the SDK `DefaultDiscoveryScope`; relationship records round-trip
through all three storage providers per corpus behaviour).

### 3.3 Demonstrated influence — **NOT ESTABLISHED**

**Fact:** no accepted evidence demonstrates that *relationship-aware* formation produces
*different* understanding than *relationship-blind* formation. SO-2 records exactly this: recorded
and carried, influence-on-formation unproven. No differential scenario exists in the accepted
evidence base.

**Determination (PF-I2):**

| Evidence class | Status |
|---|---|
| Structural | **PRESENT** |
| Operational | **PRESENT** |
| Demonstrated Influence | **NOT ESTABLISHED** |

**Verdict: SR-2 maintained.** Relationship behaviour remains *executed but influence-unproven*.

## 4. Differential scenarios — definitions of record

The commission (ADDENDUM-02 §6–7) requires the differential scenarios to be defined now and
executed at realisation. They are defined here as acceptance gates.

### 4.1 PF-DI1 / PF-DI2 — Discovery Influence Differential (resolves CF-LRV2-1)

| Scenario | Configuration |
|---|---|
| **PF-DI1** — Discovery Disabled | Identical formation workload with discovery contribution suppressed; formation proceeds from non-discovered inputs. |
| **PF-DI2** — Discovery Enabled | Identical formation workload with the DM-1 discovery chain feeding the designation handoff. |

**Comparison dimensions (per commission):**

| Dimension | Question |
|---|---|
| Understanding Quality | Does the formed understanding differ in accepted-quality terms? |
| Candidate Formation | Do the candidate sets entering designation differ? |
| Governance Visibility | Does governance see, and can it audit, what discovery contributed? |

**Executability requirement (Fact + Inference):** PF-DI1/DI2 cannot be executed against the
current realised surface set. The B-8 request key set is closed (`request`/`scope.classes`/
`materialisation`) — there is **no goal input, no text search, no filter dimensions** with which to
construct a meaningful differential workload, and no suppression switch is defined anywhere in the
runtime. Goal-oriented discovery and the filter dimensions (F-1..F-7) must be realised first.
**Inference:** the differential requires realisation of the Pathfinder command model of record
(WSG-PF2) before it can produce evidence.

### 4.2 PF-RI1 / PF-RI2 — Relationship Influence Differential (resolves CF-LRV2-2)

| Scenario | Configuration |
|---|---|
| **PF-RI1** — Relationship Blind | Formation/traversal workload executed with relationship knowledge excluded. |
| **PF-RI2** — Relationship Aware | Identical workload executed with relationship knowledge participating (traversal, strategy vocabulary, lens vocabulary). |

**Comparison dimensions (per commission):**

| Dimension | Question |
|---|---|
| Discovery | Do discovery results differ? |
| Traversal | Do traversal paths and dead-ends differ? |
| Understanding | Does the formed understanding differ? |

**Executability requirement (Fact + Inference):** PF-RI1/RI2 cannot be executed against current
surfaces either: **no traversal mechanism exists** in the operational runtime (only collection-
parent cycle walking and the fidelity walk; traversal exists as lens vocabulary only — WSG-PF3
§2), and no relationship-blind execution mode is defined. Relationship traversal must be realised
first; the blind-mode comparison must then be constructed as a governed scenario, not a code hack.

## 5. Non-promotion clause

**Determination of record (binding on this deliverable and all downstream work):**

1. **No influence verdict is fabricated.** PF-I1 and PF-I2 are classified exactly as the accepted
   LRV2 record classified them: Structure ✓ / Execution ✓ / Influence ?. Nothing in this review
   promotes either finding to SR-1, in keeping with the accepted prohibition on silent promotion.
2. **The differential is the acceptance gate.** CF-LRV2-1 and CF-LRV2-2 remain **ACTIVE** carry-
   forward items. Their resolution destination is hereby recorded as **Pathfinder realisation**:
   they may only close when PF-DI1/DI2 and PF-RI1/RI2 have been executed and their comparison
   dimensions assessed under governance.
3. **Pathfinder realisation inherits both items as mandatory exit gates**, alongside the command
   realisation register of WSG-PF7. A Pathfinder determination of COMPLETE · ACCEPTED at
   realisation time requires these differentials executed or explicitly re-destinationed by
   Authority act.
4. **Absence of influence evidence is itself recorded evidence.** The exercised zero-result and
   refusal behaviours (WSG-PF3 §6) demonstrate that discovery already explains its *presence* and
   *absence*; what remains unproven is its *effect*.

## 6. Summary of record

| Item | Structural | Operational | Demonstrated Influence | Verdict |
|---|---|---|---|---|
| PF-I1 Discovery Influence | PRESENT | PRESENT | **NOT ESTABLISHED** | SR-2 maintained |
| PF-I2 Relationship Influence | PRESENT | PRESENT | **NOT ESTABLISHED** | SR-2 maintained |

| Carry-forward | Status | Destination |
|---|---|---|
| CF-LRV2-1 Discovery Influence Differential | ACTIVE | Pathfinder realisation (PF-DI1/DI2) |
| CF-LRV2-2 Relationship Influence Differential | ACTIVE | Pathfinder realisation (PF-RI1/RI2) |

**Posture:** Determination complete at definition level. Execution of the differential scenarios
is a realisation-phase acceptance gate, not a gap in this review: this review was commissioned to
*classify* influence, and the classification of record is that influence is not yet established —
with the exact scenarios that would establish it now defined, gated and destinationed.
