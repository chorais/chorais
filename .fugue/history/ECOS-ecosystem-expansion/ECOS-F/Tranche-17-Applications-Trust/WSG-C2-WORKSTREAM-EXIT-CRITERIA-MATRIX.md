# WSG-C2 — Workstream Exit Criteria Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — AWAITING AUTHORITY DISPOSITION

## 1. Purpose

This matrix assesses WS-G against the exit criteria (WSG-X1..X12) established by the Closure Assessment commission and against the WS-G charter acceptance theme. It distinguishes **capability completion** from **workstream closure**: capability completion is accepted; closure remains an Authority decision.

## 2. Charter Acceptance Theme

The WS-G charter (AUTHORITY-ECOS-F-16-WS-G-CHARTER-01) requires that the user, developer and operator be able to **Import, Query, Replay, Recover, Inspect and Govern** without losing lineage, replayability, governance, or explainability.

Assessment against realised capabilities:

| Charter action | Realised evidence |
|----------------|-------------------|
| Import | Governed Exchange Plane (RM-E sanctioned channel, §48); transfer manifests, verification and fail-closed behaviour (DP-4 corpus); SDK import surfaces (96/96 exposed, §11) |
| Query | RegistryHub Phase-1 + Registry Resolve (§44–§45); Pathfinder discovery (§16–§18); Synthesis understanding formation with Minimum Useful Context (§27) |
| Replay | Registry replay, Understanding Two-Tier Replay R1/R2 (§27–§29), Tension replay `tension.Replay`/`tension.Witness` (TIT battery), Iceberg RP-1..4 (Registry/Understanding PERPETUAL) |
| Recover | Iceberg preservation, rehydration, reconstruction, governed restoration (§57–§60, IRT-1..32); retired chains cannot be restored (AD-DP-1-AC2) |
| Inspect | P3 operator surfaces (Zero Silent Gaps, §56); `lattice synthesis tension` disclosure (UT disposition §8); lineage and provenance disclosure |
| Govern | Governance resolution + relationship governance via Synaptic (synaptic-governance-policy-v1); fail-closed posture; advisory tension explicitly non-governance |

Lineage, replayability, governance and explainability are preserved across all six actions. The charter theme is satisfied by realised evidence.

## 3. Exit Criteria Matrix

| ID | Criterion | Evidence | Determination |
|----|-----------|----------|---------------|
| WSG-X1 | Capability Completion | WSG-C1: all 13 register rows verified; every commission has an accepted receipt | PASS |
| WSG-X2 | Operator Usability | P3 acceptance (§56, Zero Silent Gaps); CLI surfaces (`synthesis run -tension`, `lattice synthesis tension`) protected and extended; no unresolved mandatory surface gap | PASS |
| WSG-X3 | SDK and Contract Integrity | SDK-SEAM 96/96 surfaces with Intentional Exposure (§11); SDK realisation 41 tests, P1..P5 READY (§12/§15); SCD contract catalogue S-1..S-9; no unsupported capability or cross-runtime consumption claim | PASS |
| WSG-X4 | Replay Preservation | Registry replay, Understanding replay metadata + rehydration, Tension replay variance NONE, Iceberg RP-1..4 and RH-1..5 — see WSG-C4 | PASS |
| WSG-X5 | Governance Preservation | §43 rescoping moved Governance Stewardship + Governance Tension to WS-S; no WS-G code absorbs trust or governance responsibilities (WSG-C5 code-change review) | PASS |
| WSG-X6 | Documentation Preservation | DP-1..6 ACCEPTED · COMPLETE under §64 receipt with scope qualification; corrections AD-DP-1..4 executed §65 | PASS (with recorded scope qualification) |
| WSG-X7 | Historical and Lineage Integrity | F3-FC1 closed (Assertion = Transient Object / Permanent Lineage Artefact); Supersession prevents historical competition (UT-PD-3); Iceberg historical reconstruction (IR-D5) — see WSG-C4 | PASS |
| WSG-X8 | Reference Runtime Protection | No LRV modification performed by any WS-G execution; CF-LRV2-1..3 remain routed to future LRV2 scope (WSG-C7); DPT-8 PASS | PASS |
| WSG-X9 | Presence Versus Influence | CF-PFR-2 disposition (Discovery Influence NOT ESTABLISHED, §42) is the structural precedent; Understanding Tension advisory integrity visibility YES / decision NO (UT-PD-2/UT disposition §5); Presence ≠ Influence standing constraint preserved | PASS |
| WSG-X10 | Carry-Forward Reconciliation | WSG-C7 classifies every carry-forward and future concern; no item unclassified | PASS |
| WSG-X11 | Tranche Boundary Compliance | §43 RESCOPING + TRANCHE-BOUNDARY-DISPOSITION-01; ISR-1..5 and Governance Tension → WS-S (ECOS-F:18); DR-1..10 and mesh → WS-I; no silent transfer (WSG-C5) | PASS |
| WSG-X12 | Preservation and Commit Governance | Work since the `ecos-f17-foundation-preservation-baseline` tag (§46 Ratification) is uncommitted and is explicitly **not** claimed as preserved; pending-preservation posture assessed in WSG-C9 | CONDITIONAL — preservation anchor pending |

## 4. Determination

Eleven of twelve exit criteria PASS on evidence. WSG-X12 is CONDITIONAL: the accepted state has a valid historical anchor (the §46(b) baseline tag on both estates) but post-baseline work awaits an authorised preservation action. This matches the commission's Outcome B provision: capability and documentation work are complete; an explicitly identified preservation condition remains.

**WSG-G2 (Workstream Exit Criteria): CONDITIONALLY READY** — no capability or documentation failure exists; the sole outstanding condition is preservation governance, which the commission's Outcome B expressly contemplates.
