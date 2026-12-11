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
