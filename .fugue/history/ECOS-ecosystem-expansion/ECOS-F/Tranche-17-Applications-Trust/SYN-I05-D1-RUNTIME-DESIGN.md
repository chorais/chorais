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
