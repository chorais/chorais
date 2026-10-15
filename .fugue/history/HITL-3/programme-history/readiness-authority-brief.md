# Readiness Authority Brief — HITL-3 → ECOS Entry

**Date:** 2026-10-14
**For:** recorded authority (tech lead) — decision support for the unexercised ECOS Readiness Determination stage
**Standing:** This brief grants nothing, approves nothing, and performs no authority act. It is FM-29 Validation Activity 2 output (rehearsal).

## Readiness Result

**CONDITIONALLY_READY** — confidence 65 (MODERATE).

HITL-3 is ready to transition to ECOS Entry only if a defined set of outstanding conditions is subsequently satisfied. No material capability blocker exists: the capability floor is evidenced (governed cluster cognition end-to-end, deterministic and provider-route LLM-executing, evidence persisted and trace-hash-retrievable, installed deterministic reachability, provenance frozen), and the largest capability gap is routed by design into the ECOS entry-debt register — it is the successor's first work candidate, not a bar to entry.

## Critical Gaps (summary; full register: `readiness-gap-register.md`)

1. **G1 — capability:** operator-facing provider invocation from the installed CLI is NOT evidenced (recorded boundary; routed to the ECOS entry-debt register).
2. **G2 — governance:** the ECOS entry-debt register is recorded only as routing rows across closure records; not consolidated.
3. **G4 — governance:** successor identity TBD BY AUTHORITY; charter DRAFT / NOT APPROVED.
4. **T8/G6 — evidence:** the Batch P capability state is uncommitted (64 files / ~12,431 insertions; HEAD `b40c4439`).

## Outstanding Conditions (each must be satisfied before transition)

- C1 — the HITL-3 Completion Determination authority stage is exercised (a determination of record exists).
- C2 — this readiness assessment is accepted, or superseded, by the ECOS Readiness Determination authority act.
- C3 — the ECOS charter is approved and the successor identity is fixed.
- C4 — the ECOS entry-debt register is consolidated as a standalone artefact.
- C5 — the material-state disposition is recorded (commit, or a named variance).
- C6 — the absence of programme-open artefacts for the legacy programme is either accepted by recorded authority or remediated by a programme-open-equivalent record.

## Authority Decisions Required

**Accept:** (1) determination standing for the analysis artefact (or commission a formal programme-determine first); (2) routed-debt acceptance into the ECOS register — G1 items, R2/R3 with their recorded owners, register consolidation as a pre-entry task, methodology queue to the next baseline review; (3) capability boundaries as entry posture (DP-7 bound; suite-not-green ratified drift; CS5 Closed Not Exercised; ADR-RX-01 paused); (4) material-state variance — or remediate before entry.

**Waive:** nothing recommended for waiver; the standing pauses remain in force by their own terms.

**Defer:** successor identity/charter approval — sequenced after the two determination stages (P-R15 post-closure sequence).

## Recommended Next Step

Exercise the HITL-3 Completion Determination authority stage (C1). This rehearsal demonstrates that the readiness inputs exist and are consumable — but by design, no analysis (including FM-29 and this run) substitutes for the authority act (`HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` §B.1, L517).