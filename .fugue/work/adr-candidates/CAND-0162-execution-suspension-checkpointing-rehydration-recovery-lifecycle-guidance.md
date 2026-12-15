# ADR Lifecycle Guidance Record — CAND-0162

**Skill:** adr-lifecycle (Layer 8) · **Date:** 2026-12-15 · **Executor:** Zed
**Produced under:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01 + ADDENDUM ADR-0162-GOVERNANCE-01 (§2 mandatory skill invocation)
**Nature:** Advisory guidance only. This skill does not change state, promote artefacts or record dispositions; the promotion itself is the external authority act recorded in the ratification disposition and executed by the Executor through the CM-2/CM-4 mechanism.

## Current Lifecycle State

**CANDIDATE (post-review, authority disposition received)** — on receipt of AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01, the candidate stands at the CANDIDATE→ACCEPTED boundary: the authority disposition has been issued but the promotion act had not yet been executed at the time this guidance was produced.

## Evidence Supporting State

| Evidence | Locator |
|---|---|
| Candidate exists in `.fugue/work/adr-candidates/` with `Status: CANDIDATE / PROPOSED ONLY` | `CAND-0162-execution-suspension-checkpointing-rehydration-recovery.md` header |
| Quality review complete (READY FOR RATIFICATION recommended) | `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/ADR-D1..D10` |
| External authority disposition RATIFY WITH CONDITIONS, D-1..D-7 determined, promotion to `docs/adr/ADR-0162` authorised | `AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01` §2, §16, §13 |
| Governance addendum: established ADR skills and lifecycle mandatory | `ADDENDUM ADR-0162-GOVERNANCE-01` §2–§4 |

## Promotion Guidance

Promotion is advisable and **authority-authorised**, subject to the CM-2/CM-4 procedure:

1. Promote as `docs/adr/ADR-0162-execution-suspension-checkpointing-rehydration-recovery.md` with the rich corpus header; `Provenance:` collapses into the `Origin:` field plus the disposition-act reference (DA-5).
2. No supersession applies (no `Supersedes:` claim in the candidate header; no superseded corpus ADR; no back-pointer write required under CM-4).
3. `docs/adr/` is approval-gated (Governance Core §9); the approval is the ratification disposition §13 itself ("authorises controlled promotion … to `docs/adr/ADR-0162`").
4. Per established practice (CAND-0155 precedent): on ACCEPTED, the candidate's main file **leaves** `.fugue/work/adr-candidates/`; sidecar/analysis artefacts are retained. The candidate's review and revision history remains traceable through: the promoted ADR's `Origin:` provenance, the retained review deliverables (ADR-D1..D10 incl. the ADR-D9 in-place revision record), and git history of the original candidate.
5. Conditions/exclusions (disposition §§4–12: D-1..D-7 determinations, §11 REC-P1..P8 principles, §12 additional mandatory controls) must be incorporated into the accepted ADR text; ratification grants no implementation permission (disposition §13 mandatory distinction).

**Numbering note (reported per GOVERNANCE-01 §3):** the corpus index states new ADRs "continue from the highest ratified number" (highest ratified = ADR-0160; ADR-0161 is unallocated; CAND-0161 remains SUBMITTED/unratified). The parent disposition explicitly names **ADR-0162** as the ratification target ("Ratification target: ADR-0162"; §13; §17 "Accepted ADR: ADR-0162"). Under the AD-NR-2/AD-NR-3 precedent (authority allocation supersedes continue-from-highest guidance; "architectural dependency governs, not numerical order"), the Authority's explicit naming functions as an identifier allocation for ADR-0162. Executor follows the disposition and promotes as **ADR-0162**; **ADR-0161 remains unallocated and available** for CAND-0161's eventual ratification. Discrepancy reported here; no conflict resolved through assumed authority.

## Revision Guidance

No re-drafting required. The ADR-D9 in-place revisions (2026-12-15) were incorporated before the quality review classified the candidate READY FOR RATIFICATION; the authority disposition adopts the candidate's architecture with explicit conditions rather than revision demands.

## Supersession Relationships

None. The candidate header carries no `Supersedes:` claim. ADR-0113 is consumed (P2/P3/P4/P9), not superseded. CAND-0144 is an independent watch-item; ED-15 is related-but-not-equivalent and explicitly not absorbed (disposition §10).

## Related ADRs

- **ADR-0113** (memory lifecycle, persistence and recovery model) — binding doctrine consumed: recovery facilities persist through Provider Memory; execution-private identities; governance revalidation; P9 derivation.
- **ADR-0110** (memory boundary layer) — the boundary realisation checkpoint access routes through.
- CAND-0144 (promotion target ADR-0137) — Tier-4 runtime-state watch-item.
- ED-15 — federation proof-boundary concern; TOC-ECOS-01 binding.

## Next Suggested Actions (advisory)

1. Execute the CM-2/CM-4 promotion act as authorised (done in this cycle by the Executor under the disposition).
2. Reconcile the ADR index in `docs/adr/README.md` (additive row + numbering note).
3. Update register R-24 · RC-WS3D-1 additively (destination ADOPTED; status OPEN, DEFERRED TO RUNTIME RESILIENCE COMMISSIONING). **No FCQR row is created by the Executor**: per H1-D6 §4 and the FCQR change rules, an FCQR row is created by the authority act that *establishes* the destination programme — the disposition adopts the destination but explicitly does not open or commission the successor tranche (disposition §9). Promotion to FCQR therefore remains pending the commissioning act.
4. Leave recovery implementation unopened; any implementation requires a separate Runtime Resilience commission (REC-G1..G12 as its acceptance family).
