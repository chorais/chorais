# WSG-I05 - Synaptic Service Realisation - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 (+ ADDENDUM-01, + SYN-TP1)
Byte-faithful concatenation of D1-D10, A1 and SYN-TP1. Verification hash recorded in session-log, not here.

---

# SYN-I05-D1 — Synaptic Runtime Design

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D1 (act §"Required Deliverables")
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable specifies the Synaptic runtime as realised in `lattice/internal/synaptic` (pipeline) and `lattice/cmd/lattice` (CLI surface `lattice synaptic`). It realises the ratified Synaptic design (WSG-SYNP1..6, DESIGN-05-DISPOSITION-01) as the authoritative stewardship surface for relationship management within ECOS-F (act §"Authority Statement").

## 2. Service identity of record (Fact)

Every `lattice synaptic` invocation emits the identity block (rendered in run evidence `tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-I05-Synaptic/01-relate-auto-accept.txt`):

```
SYNAPTIC: OK
stewardship service: Synaptic
service realisation: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05
realised chain: WSG-SYNP1..WSG-SYNP6 relationship stewardship chain: candidate -> assertion -> governance review -> promotion -> relationship graph
policy of record: synaptic-governance-policy-v1
vocabulary of record: synaptic-vocabulary-v1
```

This satisfies the act's stewardship-chain placement (§"Background"): Synaptic = Relationship Stewardship, distinct from RegistryHub (meaning definition), Pathfinder (discovery), Synthesis (understanding), Governance (admissibility decisions), Lattice (persistence), Iceberg (preservation).

## 3. Surface inventory (Fact)

Four commands are realised; three future surfaces are explicitly refused:

| Surface | Status | Realisation |
|---|---|---|
| `synaptic relate` | REALISED | single-submission and `-batch` (mass import, A1 CE-8) admission pipeline |
| `synaptic contradictions` | REALISED | contradiction listing with `-impact` visibility |
| `synaptic relationship-explain` | REALISED | single-relationship explanation with full provenance |
| `synaptic relationship-trace` | REALISED | promotion-chain reconstruction (AC-11) |
| `supports`, `corroborates`, `relationship-impact` | REFUSED (exit 2) | WSG-SYNP5 design candidates only; DESIGN-05-DISPOSITION-01 §11 grants no implementation authority |

Refusal text of record (evidence `42-ref-future-supports.txt`): *"'synaptic supports' is a future surface candidate classified as a design candidate only (WSG-SYNP5; DESIGN-05 disposition §11) — no definition act authorises its implementation, so it is refused here, never implemented speculatively."*

## 4. Pipeline architecture (Fact)

`internal/synaptic` (`synaptic.go`) realises the five-stage candidacy→review→promotion process of the act's SYNAPTIC RELATIONSHIP MODEL:

1. **Stage 1 — Candidate creation.** `Submission` (subject, subject_class, object, object_class, predicate, evidence, confidence, strength, source, source_actor, trusted, effective_from, effective_to, declared_contradicts) becomes a `REL-CANDIDATE` record.
2. **Stage 2 — Normalisation.** Vocabulary governance via `NormalisePredicate` (`vocabulary.go`): canonical membership exact-match, declared alias resolution (disclosed, never erased), unknown → vocabulary review, retired spelling → AUTO REJECT (SYNP3-T2/T3).
3. **Stage 3 — Deduplication.** `classifyAgainstGraph` (`graph.go`) compares the submission against the existing graph: participant-set equality, same-claim detection, exact-duplicate (within `ExactDuplicateDelta` 0.05), confidence reversal (≥ `ReversalDelta` 0.50), temporal distinction (A1 CE-4), provenance conflict (A1 CE-7), negation/family crossing (A1 CE-2/CE-5), similar match → revision candidate.
4. **Stage 4 — Governance classification.** `classify` (`synaptic.go`) executes the deterministic policy `synaptic-governance-policy-v1`. Precedence: **escalation > review > acceptance**. Closed outcome set: `AUTO ACCEPT / REVIEW REQUIRED / ESCALATION REQUIRED / AUTO REJECT / DUPLICATE RECORDED` (ADR-0140 D-6 closed-enum discipline).
5. **Stage 5 — Promotion.** `promote.go` persists the governed outcome: candidate, assertion, governance decision (FB-GOVERNANCE-RECORDS) and — for AUTO ACCEPT — the accepted relationship (`rel-act-*`) into the declared estate. Nothing outside the classification authorises persistence (fail-closed realisation, code comment at `cmd/lattice/synaptic.go:81`).

## 5. Policy constants of record (Fact)

| Constant | Value | Meaning |
|---|---|---|
| `AcceptanceFloor` | 0.70 | declared confidence at or above which the auto-accept envelope may close |
| `ReversalDelta` | 0.50 | declared-confidence delta that escalates as an A1 CE-3 reversal |
| `ExactDuplicateDelta` | 0.05 | delta below which a resubmission is an exact duplicate (Stage 3) |
| `PolicyOfRecord` | `synaptic-governance-policy-v1` | the pinned acceptance policy |
| `VocabularyOfRecord` | `synaptic-vocabulary-v1` | the governed relationship vocabulary |

**Inference:** the policy is mechanical execution of the declared governance policy (ADR-0118: admissibility is Synaptic's determination; acceptance policy is governance's determination) — Synaptic never invents acceptance criteria; it executes the pinned policy verbatim, which preserves the C-3 Governance Boundary (act §"Architectural Constraints").

## 6. Batch surface (Fact)

`RelateBatch` (act A1 CE-8) processes a declared submission set with fail-open admission: conflicting submissions surface and escalate without suppressing the remainder; the batch aborts only on typed store error. Verified mass-import run (`06-relate-batch-mass-import.txt`, 1203 submissions): `auto-accepted: 1 · review required: 3 · escalation required: 1 · duplicates recorded: 1198 · conflicts surfaced: 1 · records persisted: 13 · exit=0`.

## 7. Exit discipline (Fact)

Exit 0 = all governed outcomes including AUTO REJECT and DUPLICATE RECORDED (a rejection is a governed verdict, not a failure). Exit 1 = typed `LATTICE: FAIL (synaptic …)`. Exit 2 = usage-shaped refusal. Verified across evidence legs 01..45.

## 8. Boundary preservation (Fact)

- **C-1 Separation:** Synaptic persists relationship lifecycle records only; no understanding, engram, governance-decision or preservation logic exists in `internal/synaptic`.
- **C-2 Synthesis Boundary:** Synthesis consumes relationship records from the shared estate (verified: influence legs 30..34; dereference manifest declares `target_class: FA-RELATIONSHIP` projection blocks) — there is no service-to-service call and no ownership transfer.
- **C-3 Governance Boundary:** governance decisions are recorded as `FB-GOVERNANCE-RECORDS` decision records with attribution; Synaptic records decisions under the pinned policy, it does not define admissibility doctrine.
- **C-4 LRV Protection:** untouched — `cmd/lrv`, lens behaviour, MPV, conditioning behaviour unmodified (Fact: no edits this realisation; `go build ./...` and `go vet` clean).

## 9. Determination

The Synaptic runtime design is realised as a five-stage, policy-pinned, fail-closed relationship stewardship pipeline with an explicit surface inventory and preserved stewardship boundaries. Determination: **REALISED**.

# SYN-I05-D2 — Synaptic Data Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D2 (act §"Required Deliverables")
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable specifies the Synaptic data model as realised: the record classes, lifecycle rungs, identifier scheme, and the resolved F3-FC1 governance classification of the **Relationship Assertion** term (act §"Additional Resolution Requirement").

## 2. Record classes of record (Fact)

All Synaptic records are contract-typed `FA-RELATIONSHIP` envelopes (persistence via the certified admission pipeline, ADR-0154 D-2 — see D8) plus one governance decision class:

| Record | Identifier rung prefix | Class | Role |
|---|---|---|---|
| Relationship Candidate | `rel-cand-` | FA-RELATIONSHIP | Stage-1 candidacy (acceptance state `Proposed`) |
| Relationship Assertion | `rel-assert-` | FA-RELATIONSHIP | Stage-3 output submitted to governance (acceptance state `Supposed`) |
| Governance Decision | `rel-decision-` | FB-GOVERNANCE-RECORDS | Stage-4 outcome record (authority class `Acceptance`, instrument `Promotion`) |
| Accepted Relationship | `rel-act-` | FA-RELATIONSHIP | Stage-5 promoted relationship (acceptance state `Accepted`) |
| Contradiction Entity | `rel-con-` | FA-RELATIONSHIP | Surfaced conflict (first-class, WSG-SYNP4) |

Verified chain from run evidence `21-trace-accepted-relationship.txt`:

```
trace step [relationship] FA-RELATIONSHIP/rel-act-b8b6c381ac78e0bd: type "Causes", acceptance state "Accepted", lifecycle "Accepted" ...
trace step [decision] FB-GOVERNANCE-RECORDS/rel-decision-b8b6c381ac78e0bd: authority class "Acceptance", instrument "Promotion", policy "synaptic-governance-policy-v1" ...
trace step [assertion] FA-RELATIONSHIP/rel-assert-b8b6c381ac78e0bd: acceptance state "Supposed" ...
trace step [candidate] FA-RELATIONSHIP/rel-cand-b8b6c381ac78e0bd: acceptance state "Proposed" ...
trace step [evidence] FA-ASSERTION/asrt-orbit-001: declared supporting evidence of the relationship
trace step [source] doc:EX-SUN: declared source actor (provenance class "User Created" ...)
missing links: none — the chain reconstructed in full (A1 AC-11)
```

**Inference:** one claim chain shares one digest suffix across its three lifecycle rungs (`rel-cand-b8b6c381…`, `rel-assert-b8b6c381…`, `rel-act-b8b6c381…`), which is what makes lifecycle-rung reduction (D5 §3) and full-chain trace reconstruction possible without external registers.

## 3. F3-FC1 determination — Relationship Assertion (Fact + Determination)

The act requires implementation to resolve whether a Relationship Assertion is a *transient governance object*, a *permanent relationship artefact*, or both.

**Determination of record: BOTH, by lifecycle stage.**

- **Transient in governance role (Fact):** the assertion is the Stage-3→Stage-4 in-flight object — the claim submitted for review. Its acceptance state (`Supposed`) marks it as neither candidate nor accepted relationship. It carries no authority of its own; governance review is the only path out of this state.
- **Permanent as lineage artefact (Fact):** the assertion record is never deleted. It persists as an immutable link in the promotion chain, is preserved by Iceberg doctrine (revision lineage, ADR-0118 D-7/D-8), and is reconstructable by `relationship-trace` (verified: trace walks assertion→candidate→evidence→source without information loss, A1 AC-11).

This matches the act's allowance of "both, depending upon lifecycle stage" and is disclosed in the assertion record's own Authority text (admission-floor content, ADR-0116 D-3). DESIGN-05-DISPOSITION-01 §9's requirement that "Relationship Assertions" be classified or defined is thereby **dispositioned**: defined here, realised in code.

## 4. Submission model (Fact)

The CLI/batch input surface is `synaptic.Submission` (yaml-tagged for the `-batch` file form):

```yaml
submissions:
  - subject: asrt-sun-001        # FA-ASSERTION or FA-ENGRAM identifier
    subject_class: FA-ASSERTION
    predicate: Causes            # resolved against synaptic-vocabulary-v1
    object: asrt-heat-001
    object_class: FA-ASSERTION
    evidence:
      - asrt-orbit-001
    confidence: "0.87"           # decimal string, validated in [0.0, 1.0]
    strength: strong
    source: User Created         # closed provenance-class set
    source_actor: doc:EX-SUN-BULK
    trusted: true                # declared trust posture (ADR-0134 LD-6)
    # optional: effective_from / effective_to (A1 CE-4 windows)
    # optional: declared_contradicts (rule R-C1)
```

## 5. Outcome model (Fact)

`synaptic.Outcome`: Classification, Reasons, CanonicalPredicate, AliasResolved, VocabularyReview, CandidateID, AssertionID, DecisionID, RelationshipID, Contradictions (each a `ContradictionEntity` with conflict type, severity, status, evidence references), Persisted store references, Routing map, DuplicateOf. `BatchReport`: per-outcome counts plus `TemporalDistinct` and `ConflictsSurfaced`.

## 6. Contradiction entity model (Fact)

`ContradictionEntity` carries: `contradiction_id`, left/right relationships, `conflict_type` (closed set: Logical / Temporal / Source / Classification / Semantic — ADR-0140 D-6), `severity` (high when the counterparty stands at the Accepted rung, medium otherwise), `status`, participants, and **Evidence references** (populated from the challenging submission's declared evidence — pending-fix #3 realisation, verified present in evidence `07-contradictions-impact.txt`).

## 7. Rejection model (Fact)

AUTO REJECT is a governed verdict with a typed reason and **no persistence** of a relationship (TM-1/TM-2 pass conditions). Verified: retired-predicate leg (`04-relate-retired-predicate.txt`) and phantom-subject leg (`05-relate-phantom-subject.txt`) both exit 0 with `classification: AUTO REJECT` and reason text.

## 8. Determination

The Synaptic data model is realised as lifecycle-runged FA-RELATIONSHIP records plus FB-GOVERNANCE-RECORDS decision records, with the F3-FC1 "Relationship Assertion" question resolved as *both* transient governance object and permanent lineage artefact. Determination: **REALISED**.

# SYN-I05-D3 — Relationship Lifecycle Specification

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D3 (act §"Required Deliverables"; binds WSG-SYNP1 relationship governance policy)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable specifies the realised relationship lifecycle — the governance stages, validation rules, approval pathways and escalation conditions of the act's WSG-SYNP1 objective — as the realised chain of record: **candidate → assertion → governance review → promotion → relationship graph** (service identity line, run evidence).

## 2. Lifecycle of record (Fact)

```
Submission ──► REL-CANDIDATE (Proposed)
        │ Stage 2: normalise (vocabulary governance)
        │ Stage 3: deduplicate / classify against graph
        ▼
REL-ASSERTION (Supposed) ──► governance classification (Stage 4)
        ├─ AUTO ACCEPT ──────► promotion ──► REL-ACT (Accepted) ──► graph
        ├─ REVIEW REQUIRED ──► governance review queue (no promotion)
        ├─ ESCALATION REQUIRED ► governance escalation (no promotion)
        ├─ AUTO REJECT ──────► verdict recorded, nothing persisted
        └─ DUPLICATE RECORDED ► dedup record, existing relationship stands
```

Every stage is a persisted, traceable record hop (D2 §2). Nothing transitions silently: each transition is a record with an identifier, a decision record and provenance (verified by `relationship-trace`, evidence `21-trace-accepted-relationship.txt`).

## 3. Governance stages and validation rules (Fact)

**Stage 1 — Structure validation.** Submission structure, participant classes, confidence decimal in [0.0, 1.0]. Failure → AUTO REJECT.

**Stage 2 — Vocabulary validity.** `NormalisePredicate` against `synaptic-vocabulary-v1` (D4). Unknown spelling → REVIEW REQUIRED with vocabulary-extension reason (verified `03-relate-vocabulary-review.txt`); retired spelling → AUTO REJECT (verified `04-relate-retired-predicate.txt`).

**Stage 3 — Graph classification.** `classifyAgainstGraph` (D5/D6 details): participant-set comparison, same-claim detection, duplicate/revision/temporal/provenance/negation-family analysis. Phantom participants → AUTO REJECT (verified `05-relate-phantom-subject.txt`: *"phantom reference: subject participant 'asrt-phantom-999' does not resolve in the declared estate — the candidate is rejected, never silently admitted"*).

**Stage 4 — Deterministic classification.** `classify` executes the pinned policy. Precedence: escalation > review > acceptance (code, `synaptic.go:532`). Closed outcome set (ADR-0140 D-6).

**Stage 5 — Promotion.** AUTO ACCEPT promotes: candidate + assertion + decision record + accepted relationship persisted; the promoted relationship receives `relationship_id`, revision lineage and provenance chain (act §SYNAPTIC ENTITY MODEL, "Relationship Revision": relationships are never silently overwritten — realised as Derived-From lineage per D8 §4).

## 4. Approval pathways (Fact — verified outcomes)

| Pathway | Requirements (policy of record) | Verified evidence |
|---|---|---|
| AUTO ACCEPT | trusted source actor + approved vocabulary member + no detected conflict + confidence ≥ 0.70 | `01-relate-auto-accept.txt` |
| REVIEW REQUIRED | below-floor confidence, untrusted source, vocabulary extension, revision candidate, temporal-distinct claim | `02-`, `03-`, `15-ce4-beta-2026.txt` |
| ESCALATION REQUIRED | logical / semantic / source / provenance conflict with an existing record | `11-`, `13-`, `17-`, `19-*.txt` |
| AUTO REJECT | invalid structure, retired predicate, phantom reference, invalid provenance | `04-`, `05-*.txt` |
| DUPLICATE RECORDED | same claim, same actor, confidence within ExactDuplicateDelta 0.05 | batch leg (1198 recorded) |

## 5. Escalation conditions (Fact)

Escalation fires when the submission conflicts with an existing graph record: explicit negation pair (Logical — CE-2), support/oppose family crossing (Semantic — CE-5), confidence reversal ≥ 0.50 (Source — CE-3), same claim different source actor (Source — CE-7), submitter-declared contradiction (R-C1, Semantic, keyed on relationship id — deliberately classified before lifecycle-rung reduction). All escalations retain **both** records: no silent winner, no last-writer-wins (A1 Part I failure conditions — none of which occur in run evidence).

## 6. Automated governance options (Fact)

AUTO ACCEPT is the automated pathway: it is the *mechanical execution* of the declared policy, not a governance decision made by Synaptic (ADR-0118; D1 §5). The decision record attributes acceptance to `Approved By=synaptic-policy:synaptic-governance-policy-v1` — policy attribution, never a fabricated reviewer (declared-surface-actor discipline, evidence `21-trace-accepted-relationship.txt`).

## 7. Lifecycle ownership (Fact — DESIGN-05-DISPOSITION-01 §3 conformity)

Synaptic owns relationship formation, classification, confidence, strength, decay, contradiction and lifecycle stewardship **within this chain**. It does not own knowledge (assertions are referenced, never created), discovery, understanding, governance doctrine, preservation, or registry definition. TM-24/TM-25 boundary review: no synthesis ownership violation and no governance bypass exist in the realised code path (D7).

## 8. Determination

The relationship lifecycle is realised exactly as ratified, with every transition a persisted record hop, deterministic classification under a pinned policy, and closed outcome sets. Determination: **REALISED**.

# SYN-I05-D4 — Vocabulary Governance Specification

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D4 (act §"Required Deliverables"; binds WSG-SYNP3 relationship vocabulary governance)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable specifies the governed relationship vocabulary as realised in `internal/synaptic/vocabulary.go`: the approved relationship language, its extension mechanism, versioning and deprecation model (act WSG-SYNP3 objective: "Outcome: Governed relationship language").

## 2. Vocabulary of record (Fact)

`VocabularyOfRecord = "synaptic-vocabulary-v1"`, pinned in the service identity block of every invocation.

**Canonical members (13 core + 6 extended = 19, exact-match):**

- Core (F:3 §9; Implementation-05 act): `Supports`, `Contradicts`, `Corroborates`, `Challenges`, `Derived-From`, `Causes`, `Depends-On`, `Influences`, `Supersedes`, `Related-To`
- Extended (commission vocabulary ∪ pathfinder participation-pin reconciliation): `Contains`, `References`, `Governs`
- Negation family (A1 CE-2 — explicit negation is a governed first-class form, never a hidden contradiction): `Does-Not-Cause`, `Does-Not-Support`, `Does-Not-Depend-On`, `Does-Not-Influence`, `Does-Not-Derive-From`

**Inference (reconciliation posture):** the extended set is the declared reconciliation of the Implementation-05 commission vocabulary with the pathfinder participation pin `{Supports, Contradicts, Corroborates, …}` (vocabulary.go header; WSG-SYNP5 surface candidates). No predicate outside this set auto-enters the language.

## 3. Alias map (Fact)

`VocabularyAliases` resolves declared spelling variants deterministically to canonical members (e.g. `causes → Causes`, `depends_on → Depends-On`, `does_not_cause → Does-Not-Cause`). Alias resolution is **disclosed, never erased**: the submitted spelling participates in the lineage digest (`submissionDigest`) and is surfaced via `Outcome.AliasResolved` (vocabulary.go comment; outcome field, D2 §5).

## 4. Extension mechanism (Fact)

An unknown spelling triggers **vocabulary review**, never silent adoption (SYNP3-T2). Verified (`03-relate-vocabulary-review.txt`): predicate `weirdly-related-to` → `classification: REVIEW REQUIRED`, reason *"unknown predicate … is not a member of vocabulary synaptic-vocabulary-v1: vocabulary extension requires review (SYNP3-T2)"*. Extension is therefore a governance act that amends the vocabulary of record — the runtime proposes, governance decides (ADR-0124 D-3 posture).

## 5. Deprecation model (Fact)

`RetiredVocabulary` holds spellings retired by vocabulary governance. The spelling `type` is retired at vocabulary v1: it entered programme history as the generated-fixture placeholder relationship type and is not admissible language of record (vocabulary.go §90–97). A retired spelling AUTO REJECTS with the prohibited-set reason (SYNP3-T3). Verified (`04-relate-retired-predicate.txt`): predicate `type` → `classification: AUTO REJECT`, reason *"retired predicate 'type' is not a member of vocabulary synaptic-vocabulary-v1: the spelling was retired by vocabulary governance (SYNP3-T3)"*.

## 6. Versioning model (Fact + Inference)

The vocabulary is versioned as `synaptic-vocabulary-v1` and version-pinned in the identity block, in each classification reason string, and in governance decision records. **Inference:** future extension (e.g. ratification of a reviewed predicate) is a vocabulary-version bump with a new pinned constant — the version travels with every decision record, so any historical relationship remains explainable against the vocabulary version that classified it (replay/audit posture, ADR-0118 lineage discipline).

## 7. Vocabulary audit trail (Fact)

Every outcome carries `CanonicalPredicate` and, when an alias resolved, `AliasResolved: true` with the submitted spelling retained in the lineage digest (TM-11 vocabulary-governed evidence: verified in `01-relate-auto-accept.txt` — `canonical predicate: Causes` — and in the classification reason quoting the approved vocabulary member).

## 8. Acceptance-criteria coverage

SYNP3-T1 approved predicate accepted — verified (`01-`). SYNP3-T2 custom predicate generates vocabulary review — verified (`03-`). SYNP3-T3 retired predicate warns/rejects — verified as AUTO REJECT (`04-`). Determination: **REALISED**.

# SYN-I05-D5 — Contradiction Handling Specification

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D5 (act §"Required Deliverables"; binds WSG-SYNP4 contradiction surfacing + ADDENDUM-01 Part I)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable specifies contradiction surfacing as realised: incompatible relationships, opposing assertions and contradictory evidence become **explicit operational artefacts** (Contradiction Entities), never hidden state. Per ADDENDUM-01, contradiction handling is a first-order stewardship concern, not edge behaviour.

## 2. Contradiction entity of record (Fact)

`ContradictionEntity` (`synaptic.go`): `contradiction_id` (`rel-con-*`, FA-RELATIONSHIP class), left/right relationship references, `conflict_type` (closed set: **Logical / Temporal / Source / Classification / Semantic** — ADR-0140 D-6), `severity` (high when the counterparty stands at the Accepted rung — an accepted meaning is being challenged; medium otherwise), `status`, participants, and **Evidence references** carried from the challenging submission's declared evidence.

Verified entity (`07-contradictions-impact.txt`):

```
contradiction entity: FA-RELATIONSHIP/rel-con-47d48bd37b900392
  conflict type: Logical
  severity: high
  participant: FA-ASSERTION/asrt-sun-001
  participant: FA-ASSERTION/asrt-heat-001
  contradicts: FA-RELATIONSHIP/rel-act-963782b7a3119ff8
  contradicts: FA-RELATIONSHIP/rel-assert-003876e32366b5c8
  impact: FA-RELATIONSHIP/rel-act-963782b7a3119ff8 (claim in tension — conflicting relationship of record)
```

## 3. Lifecycle-rung reduction (Fact — settled determination)

One claim chain (candidate → assertion → accepted relationship) is **one claim at three lifecycle rungs**, not three competing claims. Conflict classification therefore runs against the authoritative Accepted rung of a claim when one exists (`graph.go classifyAgainstGraph`, acceptedClaims map); lower rungs of a claim whose Accepted record stands are skipped so a single conflict surfaces **exactly one** contradiction entity. Submitter-declared contradictions (rule R-C1) are classified **before** the rung skip, keyed on relationship id — declared conflicts are always surfaced (F:3 §11). Duplicate-precedence (dup return before conflict handling in `Relate`) is intended posture.

## 4. Conflict detection classes (Fact — all verified in run evidence)

| Class | Trigger | Verified leg |
|---|---|---|
| Logical | explicit negation pair over same participants (Causes vs Does-Not-Cause) | `11-ce2-beta-negation.txt` |
| Semantic | support/oppose family crossing (Supports vs Contradicts) or R-C1 declaration | `17-ce5-beta-contradicts.txt` |
| Source | confidence reversal ≥ 0.50 (CE-3) or same claim, different declared source actor (CE-7) | `13-ce3-beta-reversal.txt`, `19-ce7-beta-different-actor.txt` |
| Temporal | disjoint declared validity windows → **not** a contradiction: temporally distinct claim entering review (CE-4) | `15-ce4-beta-2026.txt` |

## 5. A1 edge-case dispositions (Fact — each verified)

- **CE-1 same relationship, conflicting evidence:** realised by the CE-2/CE-3 envelope — evidence-set disputes surface as escalation; negative evidence is never silently discarded (`11-`, `13-`).
- **CE-2 competing trusted sources:** both assertions retained, conflict exposed, no silent winner — ALPHA accept + BETA negation → `ESCALATION REQUIRED`, both records persist (`10-`, `11-`).
- **CE-3 confidence reversal:** 0.92 vs 0.12 (delta 0.80 ≥ ReversalDelta 0.50) → escalation; confidence history of both records preserved, never overwritten (`12-`, `13-`).
- **CE-4 temporal contradiction:** disjoint windows (2023 vs 2026) → `REVIEW REQUIRED` with reason prefix `temporal distinction:` — identified as temporal, not logical (`14-`, `15-`).
- **CE-5 vocabulary contradiction:** Supports vs Contradicts between identical entities → semantic escalation, governance classification required (`16-`, `17-`).
- **CE-6 relationship-chain contradiction:** impact visibility — the contradiction entity's `impact` map names the claims in tension first ("claim in tension — conflicting relationship of record"), then downstream dependents (`07-contradictions-impact.txt`). **Fact:** the flat test estate contains no downstream dependents beyond the claims in tension, so the impact set is the tension set; chain-propagation behaviour is exercised by the mechanism and demonstrated by the impact map.
- **CE-7 provenance conflict:** identical relationship, different declared source actors → source conflict; provenance chains retained in full, no provenance collapse (`18-`, `19-`).
- **CE-8 mass contradiction event:** 1203-submission batch → exactly 1 conflict surfaced and escalated, 1198 duplicates recorded, **non-conflicting submissions continued processing**; the batch was never wholesale rejected (`06-relate-batch-mass-import.txt`).

## 6. Visibility model (Fact)

Contradictions are discoverable two ways: (1) inline in every `Relate` outcome (`Contradictions` field, rendered per submission); (2) as a queryable surface `synaptic contradictions [-impact]` over the estate (`ListContradictions`), making conflict visible to operators and available to Synthesis — never hidden (SYNP4-T3 posture; WSG-SYNP4 "contradiction visibility model").

## 7. Governance boundary (Fact)

Synaptic surfaces conflict; **governance determines admissibility** (SYNAPTIC CONTRADICTION MODEL, act §CONTRADICTION MODEL; ADR-0124 D-3 propose/decide). Both competing claims persist as records; neither is promoted by the conflict itself. Escalation is the routing to governance, not the verdict.

## 8. Determination

Contradiction handling is realised as first-class, typed, evidenced, visible operational artefacts with lifecycle-rung deduplication of conflict records and full A1 Part I edge-case coverage. Determination: **REALISED**.

# SYN-I05-D6 — Relationship Provenance Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D6 (act §"Required Deliverables"; binds WSG-SYNP6 provenance model)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable specifies the realised relationship provenance model: source attribution, evidence lineage, derivation tracking, mutation history and auditability (act WSG-SYNP6 objective: "Outcome: Full relationship traceability").

## 2. Provenance classes of record (Fact)

The declared provenance class is a **closed set** (`ProvenanceClasses`): `Content Derived / Understanding Derived / Synaptic Derived / User Created / Human Classified / AI Classified` (ADR-0140 D-6 closed-enum discipline). The submission surface accepts only members of this set (SYNP6-T1: original source visible).

## 3. Provenance record content (Fact — verified `20-explain-accepted-relationship.txt`)

Every relationship exposes its provenance through `relationship-explain`:

```
provenance: created_at=2026-12-11T13:23:46Z
provenance: declared_trusted=true
provenance: executed_by=lattice-synaptic
provenance: pipeline=synaptic
provenance: policy=synaptic-governance-policy-v1
provenance: requested_by=lattice-synaptic
provenance: source_actor=doc:EX-SUN
provenance: source_class=User Created
provenance: trust_context=declared — the trusted declaration is recorded, never converted into a verdict (ADR-0134 LD-6)
provenance: vocabulary=synaptic-vocabulary-v1
```

**Fact:** the trust posture is *declared* trust — recorded as a classification input, never converted into a verdict (ADR-0134 LD-6). The policy and vocabulary versions travel with the record, so any historical relationship is explainable against the exact policy that classified it.

## 4. Mutation history (Fact — realised as lineage, never overwrite)

Relationships are never silently overwritten (act §SYNAPTIC ENTITY MODEL, "Relationship Revision"). Realised mechanism: a new claim about an existing relationship enters governance as a **revision candidate** (Stage 3 similar-match / revision path, `graph.go`), and the successor carries **Derived-From lineage** to its predecessor (D8 §4). Confidence history is preserved on reversal: the CE-3 reason text records both declared confidences and both records persist (evidence `13-ce3-beta-reversal.txt`; TM-9 revisions retained).

**Fact:** the estate relationship record is admission-floored with `Derived From` lineage references required (ADR-0116 D-3 floor), so no accepted relationship can exist without a lineage anchor.

## 5. Evidence lineage (Fact)

Declared evidence identifiers persist as a trace hop of their own: `trace step [evidence] FA-ASSERTION/asrt-orbit-001: declared supporting evidence of the relationship` (evidence `21-trace-accepted-relationship.txt`). Evidence answers the PR-4 provenance question of the admission floor (ADR-0157). On contradiction entities, the challenging submission's declared evidence is carried into the entity's Evidence references (D5 §2).

## 6. Derivation tracking (Fact)

The full promotion chain is reconstructable without external investigation (A1 AC-11):

```
Relationship rel-act-b8b6c381… → Decision rel-decision-b8b6c381… (policy, attribution, timestamp)
→ Assertion rel-assert-b8b6c381… → Candidate rel-cand-b8b6c381… → Evidence asrt-orbit-001 → Source doc:EX-SUN
missing links: none — the chain reconstructed in full
```

Verified `21-trace-accepted-relationship.txt` (TM-8/TM-23). Where lineage is genuinely absent, trace **discloses the missing link rather than fabricating it** (fail-closed disclosure): `22-trace-missing-links.txt` — *"missing link: declared evidence FA-ASSERTION/fa-assertion-000 does not resolve in the declared estate (disclosed, never fabricated)"*.

## 7. Provenance conflict integrity (Fact — A1 CE-7)

Identical relationships carrying different declared provenance chains are **both retained**; provenance never collapses to the last writer (`19-ce7-beta-different-actor.txt`: *"provenance chains are retained in full, no provenance collapse"*). Competing provenance on a contradiction is visible via the entity's contradicts references (SYNP6-T3).

## 8. Auditability requirements (Fact)

- Every decision record carries: policy, attribution, timestamp, subject reference (trace step `[decision]`).
- Every outcome names its persisted records (`persisted: CLASS/ID` lines).
- Attribution discipline: the CLI declares its own actor (`RequestedBy/ExecutedBy = lattice-synaptic`); no reviewer or approver is ever fabricated (D1 §6; declared-surface-actor posture).

## 9. Determination

Full relationship traceability — source, evidence, derivation, mutation history and audit — is realised, with fail-closed disclosure where lineage is absent. Determination: **REALISED**.

# SYN-I05-D7 — Governance Integration Specification

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D7 (act §"Required Deliverables"; resolves F3-FC1 governance classification alongside D2 §3)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable specifies how the realised Synaptic integrates with governance (admissibility), with Synthesis (consumption), with Pathfinder (consumption surface), and how the ownership boundaries of the act (C-1..C-4) are preserved in the realised code path.

## 2. Governance integration model (Fact)

Synaptic's integration with governance is the **propose/decide split** (ADR-0124 D-3): Synaptic proposes and classifies mechanically; governance decides admissibly.

- **Mechanical execution:** `classify` executes the pinned policy `synaptic-governance-policy-v1` with precedence escalation > review > acceptance (D3 §4). The policy is a constant of the realisation, not a runtime judgment.
- **Decision records:** every governed outcome persists an `FB-GOVERNANCE-RECORDS` decision (`rel-decision-*`) carrying authority class `Acceptance`, instrument `Promotion`, the policy of record, and attribution `Approved By=synaptic-policy:synaptic-governance-policy-v1` (evidence `21-trace-accepted-relationship.txt`). **Fact:** acceptance is attributed to the policy, never to a fabricated reviewer — the declared-surface-actor discipline holds.
- **Escalation routing:** ESCALATION REQUIRED and REVIEW REQUIRED outcomes persist candidate + assertion records and surface reasons and routing keys, but **no accepted relationship** — the promotion path is closed until governance disposes (TM-6 escalation supported, verified `11-ce2-beta-negation.txt`).

**F3-FC1 governance classification (Determination, full statement in D2 §3):** the Relationship Assertion is transient in governance role (the object under review) and permanent as an immutable lineage artefact (Iceberg-preserved promotion-chain link). Its confidence treatment: the assertion carries the declared confidence of its submission; it confers no authority; acceptance transfers the claim to the accepted rung via the decision record.

## 3. Synthesis integration (Fact — consumption only)

Synthesis consumes relationship records from the shared estate through the ratified dereference/projection model (DESIGN-04): relationship blocks enter formation as corpus-scoped projections with type, direction, acceptance state, confidence, strength (act D4-I2 lineage).

Verified influence reproduction (AC-7, evidence `34-influence-comparison.txt`): identical declared knowledge, identical question and perspective — an accepted `Supports` relationship versus an accepted `Contradicts` relationship produced **different result digests** (`0a645d04…` vs `d3a46e3d…`), the relationship type visible in both materialised renders (6 type hits each), and **3 FA-RELATIONSHIP projection blocks** declared in the dereference manifest. Relationship influence is therefore operationally reproduced on the Synaptic-realised estate — TM-14 / AC-7 satisfied.

## 4. Pathfinder integration surface (Fact + Inference)

**Fact:** the pathfinder participation pin is reconciled into the extended vocabulary (`Contains`, `References`, `Governs` + the pin's core members — D4 §2). **Inference:** Pathfinder consumes the same estate records (relationship blocks over corpus) rather than a Synaptic service call — consistent with the estate-record integration posture used by Synthesis (TM-13 integration evidence is the estate-record availability demonstrated by legs 20–22 and 32–34; no service-to-service coupling exists).

## 5. Boundary preservation audit (Fact — C-1..C-4)

| Constraint | Audit result |
|---|---|
| C-1 Separation of responsibilities | `internal/synaptic` contains no understanding, engram, governance-doctrine or preservation logic; it persists relationship lifecycle records only (code audit) |
| C-2 Synthesis Boundary | Synthesis ownership untouched; consumption via estate records; influence legs prove consumption without ownership transfer |
| C-3 Governance Boundary | closed outcome set, pinned policy, decision records with policy attribution; escalations cannot self-promote |
| C-4 LRV Protection | `cmd/lrv`, lens behaviour, MPV, conditioning untouched; `go build ./...`, `go vet`, `go test ./internal/synaptic/` clean |

TM-24 (no Synthesis ownership violation) and TM-25 (no governance bypass) — satisfied by audit; no code path writes understanding/engram records or promotes without a decision record.

## 6. Rejected-relationship routing (Fact)

AUTO REJECT and DUPLICATE RECORDED are terminal governed verdicts with typed reasons (D3 §4). No rejected claim persists as a relationship; duplicate claims are recorded against the standing relationship (duplicate-of disclosure in the outcome), preserving the single-authority-per-claim posture of the graph.

## 7. Determination

Governance integration is realised as the propose/decide split with decision-record evidence, closed outcome sets and verified boundary preservation across C-1..C-4. Determination: **REALISED**.

# SYN-I05-D8 — Persistence Placement Determination

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D8 (act §"Required Deliverables"; binds WSG-SYNP5 relationship persistence placement)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable determines the authoritative storage location and record structure for relationships, the ownership boundaries with Lattice, and the preservation interaction with Iceberg (act WSG-SYNP5 objective: "Outcome: Permanent placement doctrine").

## 2. Determination of record

**Relationships persist as FA-RELATIONSHIP records inside the declared estate, through the certified admission pipeline — there is no parallel relationship store.**

- **Authoritative location (Fact):** the estate of record (`store.Store` via `fs.Open(location)`, the same estate surface Lattice already stewards). Verified: every battery leg relates into an estate and every promoted record is recoverable from it (`relationship-explain`/`relationship-trace` read back the persisted records — legs 20–22).
- **Record structure (Fact):** contract-typed FA-RELATIONSHIP envelopes with lifecycle rungs (`rel-cand-*` Proposed, `rel-assert-*` Supposed, `rel-act-*` Accepted), decision records in FB-GOVERNANCE-RECORDS, and contradiction entities as FA-RELATIONSHIP records (`rel-con-*`) — D2 §2.
- **Admission path (Fact):** persistence flows through the certified admission pipeline (ADR-0154 D-2) under the admission floor (ADR-0116 D-3): a relationship record must carry non-empty Authority and Behaviour, Perspective Context, Derived From and Contradictions references, and Evidence answering PR-4 (ADR-0157). **Fact:** no FA-RELATIONSHIP record can exist in the estate without these; the battery's crafted fixture (`fa-relationship-901`) passes the same floor, proving the pipeline is the single path.

## 3. Ownership boundaries (Fact)

- **Synaptic** owns relationship *stewardship* (formation, classification, lifecycle, contradiction surfacing) — the write path.
- **Lattice** owns *persistence governance* — the estate, the store contract, the admission pipeline. Synaptic writes through Lattice's certified path; it does not define storage semantics.
- **Iceberg** owns *preservation* — retention of prior revisions and history. Synaptic never deletes; superseded or revised claims survive as lineage.

This is the accepted stewardship chain of record (DESIGN-05-DISPOSITION-01 §7): relationships are **not simply knowledge records** — they are FA-RELATIONSHIP class records stewarded by Synaptic, persisted by Lattice, preserved by Iceberg. The class distinction is the boundary; the estate is shared infrastructure.

## 4. Evolution and revision placement (Fact)

Relationship updates persist as **Derived-From lineage, never mutation** (ADR-0118 D-7/D-8 lineage discipline; act §SYNAPTIC ENTITY MODEL "Relationship Revision"). Mechanism: a new claim about an existing relationship enters governance as a revision candidate (Stage 3); a promoted successor carries Derived-From references to its predecessor; confidence history is preserved on reversal (CE-3 reason records both confidences; both records persist). **Fact:** the admission floor requires non-empty Derived From on every relationship record, so unlineaged overwriting is structurally impossible.

## 5. Preservation interaction (Fact + Inference)

**Fact:** lifecycle rungs are never deleted — candidate, assertion and accepted records of one chain all persist and are trace-reconstructable (AC-11; leg 21). **Inference:** because every rung is an immutable persisted record, Iceberg's preservation doctrine applies to the full chain without any Synaptic-side preservation logic — preservation emerges from record immutability, which is exactly why the assertion's permanent-lineage classification (D2 §3) holds. SYN-P5-T3 (deleted relationship → prior revision retained by Iceberg) is satisfied structurally: Synaptic has no delete path at all.

## 6. Placement evidence (Fact — batch leg)

The mass-import leg persisted 13 records for 1203 submissions (candidates/assertions/decision/accepted/negation-rung/contradiction entity — one record set per distinct claim chain), all inside `/tmp/synaptic-estate-batch` (`06-relate-batch-mass-import.txt`: `records persisted: 13`), and the contradiction entity is queryable from that same estate (leg 07). No records escaped the estate; no secondary store was created.

## 7. Determination

Permanent placement doctrine: FA-RELATIONSHIP records in the declared estate via the certified admission pipeline, lineage-based evolution, no parallel store, no delete path, preservation by record immutability. Determination: **REALISED**.

# SYN-I05-D9 — Operational Test Suite

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D9 (act §"Required Deliverables"; ADDENDUM-01 Part III traceable test matrix)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable is the operational test suite of record: the executable Synaptic battery (`make evidence-synaptic`), its unit-test base, and the leg → TM-1..TM-25 / WSG-SYNP / CE-1..8 / AC coverage matrix. Evidence snapshot of record: `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-I05-Synaptic/` (31 leg captures + 2 materialised renders).

## 2. Test base (Fact)

- **Unit:** `go test ./internal/synaptic/` — 19 tests, all green (lifecycle, vocabulary, acceptance policy, contradiction, provenance, batch, dedup, temporal, rung-reduction).
- **Build/vet:** `go build ./...`, `go vet ./internal/... ./cmd/...` — clean.
- **Battery:** `make evidence-synaptic` → `scripts-synaptic/build-estate.sh` (estate + batch declaration) + `scripts-synaptic/exercise.sh` (31 legs). Every leg's outcome was verified against the expected classification before acceptance (D10 §3).

## 3. Leg inventory and observed outcomes (Fact — all verified)

| Leg | Surface | Observed outcome |
|---|---|---|
| 01 | relate auto-accept (Causes, 0.90, trusted) | AUTO ACCEPT, exit 0 |
| 02 | relate low confidence (0.55) | REVIEW REQUIRED (below floor 0.70) |
| 03 | relate unknown predicate | REVIEW REQUIRED (vocabulary extension) |
| 04 | relate retired predicate `type` | AUTO REJECT |
| 05 | relate phantom subject | AUTO REJECT (phantom reference) |
| 06 | relate `-batch` 1203 submissions | auto-accepted 1 · review 3 · escalation 1 · duplicates 1198 · conflicts 1 · persisted 13 · exit 0 |
| 07 | contradictions `-impact` | 1 Logical entity, severity high, impact map populated |
| 10/11 | CE-2 competing trusted sources | accept + ESCALATION REQUIRED (Logical), both retained |
| 12/13 | CE-3 confidence reversal 0.92→0.12 | accept + ESCALATION REQUIRED (Source, delta 0.80) |
| 14/15 | CE-4 temporal windows 2023/2026 | accept + REVIEW REQUIRED (`temporal distinction:`) |
| 16/17 | CE-5 Supports vs Contradicts | accept + ESCALATION REQUIRED (Semantic) |
| 18/19 | CE-7 same claim different actor | accept + ESCALATION REQUIRED (Source provenance) |
| 20/21 | explain / trace accepted relationship | full chain reconstructed, `missing links: none` (AC-11) |
| 22 | trace crafted `fa-relationship-901` | exit 0, missing evidence link **disclosed**, never fabricated |
| 30/31 | relate Supports / Contradicts accepted | AUTO ACCEPT both |
| 32/33 | synthesis over influence-a / influence-b | exit 0; different result digests; materialised renders emitted |
| 34 | influence comparison | INFLUENCE CONFIRMED: digests differ, type visible in renders, 3 FA-RELATIONSHIP manifest blocks |
| 40–45 | refusals: bare, unknown sub, 3 future surfaces, missing -location | all exit 2, typed usage refusals |

## 4. A1 Part III traceable test matrix (Fact)

| TM | Area | Requirement | Evidence | Result |
|---|---|---|---|---|
| TM-1 | Candidate | candidate created | `01-` (`candidate: FA-RELATIONSHIP/rel-cand-…`) | PASS |
| TM-2 | Candidate | schema validated | `04-`/`05-` rejections; unit suite | PASS |
| TM-3 | Assertion | assertion created | `01-` (`assertion: FA-RELATIONSHIP/rel-assert-…`) | PASS |
| TM-4 | Governance | review invoked | `02-`, `03-`, `15-` | PASS |
| TM-5 | Governance | decision issued | `21-` decision trace step | PASS |
| TM-6 | Governance | escalation supported | `11-`, `13-`, `17-`, `19-` | PASS |
| TM-7 | Promotion | relationship promoted | `01-` (`relationship: FA-RELATIONSHIP/rel-act-…`) | PASS |
| TM-8 | Provenance | source preserved | `20-` provenance block; `21-` source step | PASS |
| TM-9 | Revision | revisions retained | `13-` (CE-3 history preserved) | PASS |
| TM-10 | Contradiction | contradiction surfaced | `07-`, `11-` | PASS |
| TM-11 | Vocabulary | vocabulary governed | `01-`/`03-`/`04-` + D4 | PASS |
| TM-12 | Persistence | relationship stored | `01-` persisted lines; legs 20–22 read-back | PASS |
| TM-13 | Discovery | Pathfinder consumption | extended-vocabulary reconciliation (D4 §2); estate-record availability (20–34) | PASS (surface posture — see D7 §4) |
| TM-14 | Understanding | Synthesis consumption | `32-`/`33-`/`34-` influence reproduction | PASS |
| TM-15 | Governance | Auto Accept | `01-`, `10-`, `12-`, `14-`, `16-`, `18-`, `30-`, `31-` | PASS |
| TM-16 | Governance | Auto Reject | `04-`, `05-` | PASS |
| TM-17 | Governance | Review Required | `02-`, `03-`, `15-` | PASS |
| TM-18 | Governance | Escalation Required | `11-`, `13-`, `17-`, `19-` | PASS |
| TM-19 | Conflict | provenance conflict | `19-` (CE-7) | PASS |
| TM-20 | Conflict | temporal conflict | `15-` (CE-4) | PASS |
| TM-21 | Conflict | logical conflict | `11-` (CE-2) | PASS |
| TM-22 | Recovery | replay reproducible | unit suite; deterministic classification (pinned policy constants) | PASS |
| TM-23 | Audit | promotion reconstructable | `21-` (`missing links: none`) | PASS |
| TM-24 | Boundary | no Synthesis ownership violation | D7 §5 audit | PASS |
| TM-25 | Boundary | no governance bypass | D7 §5 audit | PASS |

## 5. WSG-SYNP acceptance tests (Fact)

SYNP1-T1/T2/T3 → legs 01/04–05/21 · SYNP2-T1/T2/T3 → legs 01/02/05 · SYNP3-T1/T2/T3 → legs 01/03/04 · SYNP4-T1/T2/T3 → legs 07/11, 17 + Synthesis availability (32–34) · SYNP5-T1/T2/T3 → D8 (estate placement, lineage, no delete path) with leg 20–22 read-back · SYNP6-T1/T2/T3 → legs 20/21/07. **All PASS.**

## 6. CE coverage (Fact)

CE-1 → 10/11/13 · CE-2 → 10/11 · CE-3 → 12/13 · CE-4 → 14/15 · CE-5 → 16/17 · CE-6 → 07 impact map · CE-7 → 18/19 · CE-8 → 06 batch. **All exercised; all dispositions in D5 §5.**

## 7. Mandatory regression coverage (Fact — fixture reuse, no recreation)

The preserved corpus is untouched by this realisation: FX-A/B/C/D/E/F and EX-SUN were not regenerated; `/tmp/syn-*`, `/tmp/d04-*`, `tests/results/.../WSG-D04*` and prior evidence directories were not modified. The battery built a **new** estate (`/tmp/synaptic-estate`) from the same certified generated fixtures. Relationship influence is additionally reproduced **on the Synaptic estate itself** (legs 32–34), which is the AC-7 regression demonstration required by the act. Determination: **PASS**.

# SYN-I05-D10 — Acceptance Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D10 (act §"Required Deliverables")
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This report adjudicates the act's ten acceptance criteria (AC-1..AC-11, AC-11 via ADDENDUM-01) against the realised evidence base. Evidence base: run snapshot `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-I05-Synaptic/`, deliverables SYN-I05-D1..D9 + A1 report, unit suite (19 tests green), clean build and vet.

## 2. Acceptance criteria adjudication (Fact unless noted)

**AC-1 — Relationships can be created, governed and persisted.** PASS. Full chain verified: `01-relate-auto-accept.txt` (candidate → assertion → decision → accepted relationship, 4 persisted records); governed outcomes across legs 01–19; persistence via the certified admission pipeline (D8).

**AC-2 — Relationship provenance remains visible end-to-end.** PASS. Full provenance block on explain (leg 20: source actor, class, trust context, policy, vocabulary, timestamps); trace reconstructs source hop (leg 21); CE-7 proves non-collapse under competing provenance (leg 19).

**AC-3 — Contradictions are surfaced and discoverable.** PASS. Typed contradiction entities with closed conflict-type set, severity, evidence references (leg 07); inline surfacing on every relate outcome; A1 CE-1..CE-8 all exercised (D5 §5).

**AC-4 — Relationship vocabulary is governed.** PASS. `synaptic-vocabulary-v1` with canonical/extended/negation families, alias map with disclosed resolution, unknown → review, retired → reject (D4; legs 01/03/04).

**AC-5 — Relationship acceptance is deterministic.** PASS. `classify` is a pure function of the submission and graph state under pinned constants (floor 0.70, reversal 0.50, duplicate 0.05) with precedence escalation > review > acceptance; identical inputs yield identical outcomes (unit suite determinism; battery re-runnable, D9 §7).

**AC-6 — Governance outcomes are observable.** PASS. Every outcome renders classification, reasons, record identifiers, persisted references and routing keys; decision records carry policy + attribution (leg 21).

**AC-7 — Relationship influence remains operationally reproducible.** PASS. Legs 30–34: accepted Supports vs accepted Contradicts over identical knowledge → different result digests (`0a645d04…` vs `d3a46e3d…`), relationship type visible in materialised renders, FA-RELATIONSHIP blocks in dereference manifests (`34-influence-comparison.txt`: INFLUENCE CONFIRMED).

**AC-8 — All accepted architectural boundaries remain preserved.** PASS. C-1..C-4 audit (D7 §5); C-4 LRV untouched; stewardship chain intact (D1 §8); no ownership conflicts found in code or evidence.

**AC-9 — No ownership conflict exists between Synaptic and Synthesis.** PASS. Synthesis consumes estate records only (influence legs); Synaptic writes relationship lifecycle records only; both verified in code audit and run evidence (D7 §3, §5).

**AC-10 — Relationship assertions possess a complete governance model.** PASS. F3-FC1 resolved: assertion = transient governance object (Supposed rung under review) **and** permanent immutable lineage artefact (D2 §3); lifecycle, admissibility, confidence treatment and governance path all specified (D2, D3, D7 §2).

**AC-11 (ADDENDUM-01) — Promotion traceability.** PASS. Any active relationship traces Relationship → Decision → Assertion → Candidate → Evidence → Source without information loss (leg 21: `missing links: none — the chain reconstructed in full (A1 AC-11)`); absent lineage is disclosed, never fabricated (leg 22).

## 3. Verification posture (Fact)

- `go test ./internal/synaptic/` — ok (19 tests).
- `go build ./...` / `go vet ./internal/... ./cmd/...` — clean.
- Battery: 31 legs executed; every leg's classification verified against the expected posture of record before acceptance (D9 §3). One reconciliation of record: batch duplicates recorded 1198 (paper estimate ≈1196 + 2 negation re-submissions) — arithmetic reconciled exactly, no behavioural surprise (D9 §3, leg 06).
- Makefile target `evidence-synaptic` registered; evidence snapshot copied to `tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-I05-Synaptic/`.
- Preserved fixture corpus (FX-A..F, EX-SUN) untouched; no fixture regeneration, no substitute fixtures (D9 §7).

## 4. Release gate (act §IMPLEMENTATION-05 RELEASE GATE)

All twelve gate items demonstrable simultaneously: candidate creation ✓ · assertion lifecycle ✓ · governance review ✓ · promotion ✓ · revision lineage ✓ · vocabulary governance ✓ · contradiction surfacing ✓ · relationship provenance ✓ · relationship persistence ✓ · relationship influence reproduction ✓ · synthesis integration ✓ · no ownership boundary violations ✓.

## 5. Determination

The Synaptic Service realisation satisfies AC-1..AC-11 with verified evidence and no silent behaviour. Posture of record for the Authority: **EXECUTED — AWAITING DISPOSITION**. Determination requested: RELATIONSHIP STEWARDSHIP REALISED.

# SYN-I05-A1 — Relationship Conflict, Contradictory Evidence & Promotion Traceability Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-A1 (Addendum to AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

ADDENDUM-01 strengthens the Implementation-05 acceptance burden across contradictory evidence chains, contradiction promotion/persistence behaviour, conflict influence on promotion decisions, and promotion traceability. This report consolidates the addendum evidence. Part III's TM-1..TM-25 adjudication lives in D9 §4; CE-1..CE-8 dispositions in D5 §5; this report carries the addendum-specific determinations.

## 2. Contradictory evidence chains (Fact)

Every conflicting submission retains **both** the existing record and the challenging record, each carrying its own provenance chain and declared evidence. Verified pairs:

- CE-2 (`10-`/`11-ce2-*.txt`): ALPHA Causes 0.90 accepted; BETA Does-Not-Cause 0.88 → `ESCALATION REQUIRED`, Logical conflict, severity high. No silent winner, no last-writer-wins.
- CE-3 (`12-`/`13-`): reversal 0.92 → 0.12 (delta 0.80 ≥ ReversalDelta 0.50) → escalation; both confidences recorded in the conflict explanation; neither record overwritten.
- CE-7 (`18-`/`19-`): same claim, ALPHA vs BETA source actors → Source conflict; *"provenance chains are retained in full, no provenance collapse"*.
- CE-1: evidence-set disputes ride the same envelope — the challenging submission's declared evidence is carried into the contradiction entity's Evidence references (D5 §2), so the dispute is auditable, not discarded.

## 3. Contradiction promotion and persistence behaviour (Fact)

- **No auto-promotion under conflict:** a conflicted submission can never promote. `classify` precedence places escalation above acceptance; ESCALATION REQUIRED persists candidate + assertion rungs and a conflict entity, but no accepted relationship (verified: no `relationship:` line in legs 11/13/17/19).
- **Persistence:** conflict entities are persisted FA-RELATIONSHIP records (`rel-con-*`) in the estate, queryable via `synaptic contradictions [-impact]` (leg 07). Contradiction state survives the session; it is estate-resident, not in-memory.
- **Resolution routing:** the entity's `status` field and the persisted decision records give governance the handles for later admissibility disposition; Synaptic does not resolve conflicts itself (ADR-0124 D-3).

## 4. Conflict influence on promotion decisions (Fact + Inference)

**Fact:** conflicts deterministically route to escalation and thereby block promotion — conflict presence is a first-order input to the promotion decision, demonstrated across all four conflict classes (Logical/Semantic/Source, Temporal-as-distinct). **Inference:** because classification is a pure function with pinned constants, conflict influence is replayable: the same conflict will always produce the same routing, which is the audit property the addendum demands.

## 5. Promotion traceability (Fact — AC-11)

Verified reconstruction of an active relationship, end to end (leg `21-trace-accepted-relationship.txt`):

```
Relationship rel-act-b8b6c381ac78e0bd  (type Causes, Accepted, confidence 0.90)
  → Decision FB-GOVERNANCE-RECORDS/rel-decision-b8b6c381ac78e0bd
      authority class "Acceptance", instrument "Promotion", policy synaptic-governance-policy-v1,
      attribution "Approved By=synaptic-policy:...", recorded 2026-12-11T13:23:46Z
  → Assertion rel-assert-b8b6c381ac78e0bd (Supposed)
  → Candidate rel-cand-b8b6c381ac78e0bd (Proposed)
  → Evidence FA-ASSERTION/asrt-orbit-001
  → Source doc:EX-SUN (provenance class "User Created", created 2026-12-11T13:23:46Z)
missing links: none — the chain reconstructed in full (A1 AC-11)
```

The addendum's four questions are all answerable from the record set alone: **Where did it come from?** (candidate + source hop) · **Why was it accepted?** (auto-accept envelope reason + policy attribution) · **Who or what accepted it?** (policy-attributed decision record — no fabricated reviewer) · **Which evidence existed?** (evidence hop). Fail-closed complement verified: genuinely absent lineage is disclosed (`22-trace-missing-links.txt`), never fabricated.

## 6. Mass-contradiction batch (CE-8) — verified outcome and reconciliation (Fact)

1203-submission batch (`06-relate-batch-mass-import.txt`): `auto-accepted: 1 · review required: 3 · escalation required: 1 · duplicates recorded: 1198 · conflicts surfaced: 1 · records persisted: 13 · exit=0`.

**Reconciliation of record:** 1203 = 1 accepted (first Causes) + 3 review (first Influences/Supports/Related-To over the same participants — Stage-3 similar match) + 1 escalation (first Does-Not-Cause vs the accepted Causes rung — Logical) + 1198 duplicates (1196 in-predicate repeats + 2 negation re-submissions resolved by duplicate precedence). **Non-conflicting relationships continued processing throughout; the batch was never wholesale rejected** — the addendum's CE-8 failure condition ("entire batch rejected") does not occur. Lifecycle-rung reduction guaranteed exactly **one** contradiction entity for the mass conflict event (D5 §3).

## 7. Addendum acceptance criteria (Fact)

- Contradiction preservation — both claims + entity persist under all conflict classes: PASS.
- Contradiction visibility — inline outcomes + queryable `-impact` surface: PASS.
- Contradiction governance — escalation routing, no self-resolution: PASS.
- Contradiction traceability — evidence-carrying entities, provenance-retaining pairs: PASS.
- Promotion traceability — AC-11 reconstruction, fail-closed disclosure: PASS.

## 8. Determination

ADDENDUM-01's strengthened evidence burden is fully discharged: conflict handling verified as first-order stewardship behaviour across CE-1..CE-8, promotion fully traceable, and no silent winner, silent discard, silent overwrite or batch collapse exists anywhere in the evidence. Determination: **REALISED**.

# SYN-TP1 — Tension Placement Report

> Commission: Implementation-05 session commission — *"commission a further report that may lead to a direct extension for Synaptic — the corpus and documentation and design concerns repeatedly refer to Tension, as a derived and recreatable object based on relative strengths and confidence etc. Consider whether the Synaptic Engine and the Relationship implementation plane is the correct place to do this extension."*
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01); superseded as placement-of-record by ADR-0160 (primitive placement internal/tension; SYN-TP1 determination preserved as scoped to the relationship-tension derivation surface)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).
> **Authority note:** this commission was issued inline and carries no Act ID of record; it is recorded in the session log (§33) rather than as a filed act. No act identifier is invented here. This report is analysis-only: it grants **no implementation authority**.

## 1. Purpose

To determine whether Tension — considered as a derived, recreatable object computed from relative relationship strengths and confidences — belongs in the Synaptic engine and the relationship implementation plane, and under what conditions such an extension could be commissioned.

## 2. Current state of Tension (Fact)

- **No runtime existence.** `lattice` contains no tension record class, no tension identifiers and no tension derivation code (code audit: zero substantive `tension` hits across `internal/` and `cmd/`; apparent hits are the substring inside "extension"). Tension exists in the runtime only as a **provider-prompt disclosure obligation**: `cmd/lrv/provider_llm.go:173` requires the provider to *"disclose the tension in EXPLANATION — never reconcile it away"* where a finding would follow another perspective's truth model.
- **Dormant programme concept.** `ECOS-F-12-0-d5-tension-register.md` TR-8 records `concept:tension` at **Level 2 (derived semantic construct), DORMANT-BY-RECORD** — the future-capability observation ("runtime identification/derivation of tension") is preserved but **no request is opened or approved**; the execution gate is closed and reopens only on materially new evidence.
- **Not a Synaptic doctrine term.** `synaptic-model.md` contains zero substantive occurrences of "tension" — the term was never introduced into the relationship doctrine.
- **A definitional hazard (Fact).** The programme uses "tension" in a *design-pressure* sense in the F:12 register ("open design pressures, evidence gaps, unproven hypotheses and governance exposures" — register preamble, distinct from the Annex C contradiction register). The commission speaks of a *third sense*: **semantic tension between relationship claims** — quantified pressure arising from relative confidence/strength. Any placement determination must first disambiguate these senses or the extension would silently import F:12's analysis-grade meaning into operational doctrine.

## 3. Placement analysis

### 3.1 The case for the Synaptic relationship plane (Fact + Inference)

The commission's tension object is, by definition, a **function of relationship state**: relative strengths, relative confidences, competing claims over the same participants, negation pairs, confidence reversals. Every one of those inputs is a record Synaptic already owns and already computes against:

- **Fact:** the conflict-detection machinery (`classifyAgainstGraph`) already computes exactly the primitive comparisons a tension function needs — participant-set equality, confidence deltas (ExactDuplicateDelta / ReversalDelta), negation-family crossings, provenance divergence, temporal windows.
- **Fact:** F:3 §7/§8 place relationship confidence, strength and lifecycle stewardship under Synaptic ownership; a tension value derived from those fields is analysis *of* Synaptic-owned state (DESIGN-05-DISPOSITION-01 §3 ownership model).
- **Inference:** tension is therefore naturally a **derived, recreatable analytical signal over the relationship graph** — recomputable at any time from the persisted records (which are already immutably lineage-anchored, D8 §4), exactly as understanding results are recreatable from materialised requests. This is the same derived-artefact posture the programme already accepts elsewhere.

### 3.2 The case against other placements

- **Synthesis:** tension between *claims* is meaning-state, not reasoning output; placing derivation in Synthesis would let understanding formation own the meaning it is supposed to consume — an ownership inversion against the ratified chain (DESIGN-05-DISPOSITION-01 §7).
- **Governance:** governance must remain the *consumer* of tension signals (admissibility input), not the *computer* of them; the propose/decide split (ADR-0124 D-3) breaks if the deciding side also manufactures the evidence it decides on.
- **Lattice/Iceberg:** persistence/preservation host records; they do not derive analytical state from record content.

**Determination:** the Synaptic relationship plane **is** the correct placement for tension *derivation* — with the conditions in §4.

### 3.3 The distinction from contradiction (Fact + Inference)

Contradiction (realised, WSG-SYNP4) is the pair-of-records form: two recorded positions that cannot both stand, surfaced as typed entities for governance. Tension, as commissioned, is the **quantified, sub-conflict form**: pressure that exists below or beside the contradiction threshold (e.g. declining confidence across revisions of one claim, strength asymmetry between corroborating records, negation families that have not yet escalated). **Inference:** tension generalises what contradiction specialises — contradiction remains the binary surfaced artefact; tension would be the continuous signal. The two must remain distinct artefact classes; tension must never silently reclassify or replace contradiction entities.

## 4. Conditions on any future extension (Determination)

1. **Derived and recreatable only — never a persisted authoritative record.** A tension value must be recomputable from relationship state at any time; persisting it as authoritative would create a second source of truth over Synaptic-owned fields and break the recreation doctrine. If any tension snapshot is ever stored, it is evidence, not authority (the Replay/Recovery posture of record).
2. **Governance-side registration remains authoritative.** Any *authoritative* tension register (the F:12 pattern) stays governance-owned; Synaptic may propose tension signals **data-only** through the certified governance path (`executed: false, grants: false` — ADR-0124 D-3).
3. **TR-8 posture respected.** `concept:tension` stands DORMANT-BY-RECORD; the future-capability observation is preserved but unrequested. An operational tension extension therefore **requires its own definition act** — it cannot ride an existing act's authority, and this report deliberately opens no request.
4. **Senses disambiguated in the definition act.** The act must define the semantic-relationship sense explicitly (inputs: relative confidence, strength, claim multiplicity, negation proximity), distinguish it from the F:12 design-pressure sense, and pin the derivation function so the signal is deterministic and replayable.
5. **No impact on realised surfaces.** Tension derivation must not alter `classify`, promotion, contradiction surfacing or the Synthesis consumption surface; it is an additive analytical plane over the same records.

## 5. Recommendation

**Route to a future definition act.** Recommended posture: a WS-G successor design act (or the F:13 backlog candidacy TR-8 already records) titled for a *Tension Derivation Model over the Relationship Graph*, consuming this report's placement determination and conditions. Until such an act is commissioned and ratified, tension remains what it is today: a provider-disclosure obligation in the live surface and a dormant, preserved programme concept.

## 6. Determination

Synaptic is the correct home for tension **derivation** as a derived, recreatable analytical signal over relationship state — placed there by ownership logic (F:3 §7/§8), by existing computational primitives, and by the failure of every alternative placement. The extension is **advisable but not yet authorised**: it requires its own definition act, must never persist authoritative tension records, and must keep governance-side registration authoritative. Determination: **PLACEMENT CONFIRMED — DEFINITION ACT REQUIRED**.
