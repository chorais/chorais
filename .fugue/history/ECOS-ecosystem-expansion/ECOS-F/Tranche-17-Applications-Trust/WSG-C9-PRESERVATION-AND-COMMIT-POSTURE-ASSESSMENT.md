# WSG-C9 — Preservation and Commit Posture Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — AWAITING AUTHORITY DISPOSITION

## 1. Purpose

This assessment reconciles accepted-but-uncommitted work, verifies preservation governance (G-11/G-12), and determines whether the current accepted state has a valid preservation anchor. It does not authorise any commit or tag.

## 2. Preservation Precedent

A single authorised preservation action exists of record: §46 (Ratification) executed a preservation commit and tag **`ecos-f17-foundation-preservation-baseline`** on **both estates** (lattice and chorais) under a G-11/G-12 override for that authorised action only, with disclosed exclusions (including `design-concerns/**` scratch material). P-1/P-3 were discharged at that point; P-2 (BC-5) remained outstanding.

All WS-G work after that baseline — including the Iceberg realisation, Understanding Tension realisation, DP documentation preservation, the §65 corrective execution, and this closure assessment itself — is **uncommitted**.

## 3. Uncommitted Inventory

### lattice estate
- Implementation-register corrective edits: trust concept → Partial (L116/L130/L218) and Exchange Plane entry (L238); register sha `ca0de42a…1a92b`
- Regenerated projection: `discovered-implementation-surfaces.json` (sha `929d32e1…7a5d`)
- Canonical discovery sources (both copies, byte-identical): `discovered-concepts.json` (sha `afa63885…82b0`), `discovered-reference-surfaces.json` (sha `ad3563c1…f50`)
- Post-baseline runtime code: Iceberg implementation (`internal/iceberg`), Understanding Tension code, exchange surfaces (`internal/exchange`, `cmd/lattice-exchange`, `sdk/exchange.go`)
- Untracked SDK additions from the P3-era window: `sdk/synaptic.go`, `sdk/pathfinder.go`
- Website generated-corpus diff (~2,984 regenerated pages) plus the AD-DP-1 hand-authored page change (`website/lattice/custom/what-lattice-cannot-do.html`, sha `898154a2…b077`)

### chorais estate
- Session-log §65 (and this assessment's forthcoming §66 and WSG-C1..C12 deliverables)
- `chorais/.fugue/future/ecos/FUTURE-DOC-wsg-documentation-concerns.md` (sha `89b1c024…b47`)
- Pending aggregate (WSG-CL01) regeneration

## 4. Preservation Posture Determination

| Requirement | Status |
|-------------|--------|
| Authority records reconciled | YES — session-log continuity §1–§65 verified |
| Deliverable statuses aligned | YES — WSG-C1 register; DP/UT/TI aggregates present |
| Aggregates verified | YES — per-commission ALL_DELIVERABLES aggregates exist; WSG-CL01 pending regeneration after this assessment |
| Evidence corpora preserved | PARTIALLY — preserved to the §46(b) baseline tag; post-baseline evidence exists in working tree only |
| Future concerns recorded | YES — FUTURE-DOC and FUTURE-IPD registers |
| Session-log continuity | YES — §1–§65; two §46 headings disclosed as historical quirk |
| G-11/G-12 observed | YES — no commit or tag executed by this assessment |

**The current accepted state does NOT have a valid preservation anchor beyond the §46(b) baseline.** Everything accepted since that tag is real and evidenced but uncommitted. Per commission §9, this is disclosed explicitly; this assessment neither commits nor tags.

## 5. Recommendation

1. A **future preservation act** should authorise a post-baseline preservation commit (and tag if the Authority elects) covering the inventories in §3, following the §46(b) precedent including its exclusions discipline.
2. Until that act executes, WS-G closure, if granted, should be recorded as closure **with pending preservation** — mirroring the §62 formulation: capability realisation complete, preservation pending authorised action.
3. The WSG-CL01 aggregate should be regenerated immediately after the Authority dispositions this assessment, so the aggregate captures the final deliverable state.

## 6. Determination

**WSG-G10 (Preservation Governance): CONDITIONAL.** No accepted work is incorrectly represented as preserved (WSG-N8 PASS). The sole condition is execution of a future preservation act to anchor the post-baseline accepted state. This condition is administrative, well-scoped, and expressly contemplated by Outcome B of the commission.
