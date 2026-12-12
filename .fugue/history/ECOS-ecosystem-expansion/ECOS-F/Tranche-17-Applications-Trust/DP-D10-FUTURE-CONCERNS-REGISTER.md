# DP-D10 — Future Concerns Register

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does every unresolved concern have an identified future owner, trigger and evidence requirement, filed under the established Fugue future-concerns mechanism at `chorais/.fugue/future/` (DPT-11), with no future concern treated as completed work?

## 2. Filing

Future concerns follow the existing registry conventions at `chorais/.fugue/future/ecos/` (model of record: `FUTURE-IPD-iceberg-concerns.md`). No new filing structure is invented. The concerns below are recorded here in full and are to be persisted under `chorais/.fugue/future/ecos/` as `FUTURE-DOC-wsg-documentation-concerns.md` upon Authority acceptance of this disposition, so that the future-concerns registry carries them the same way the Iceberg concerns were carried.

## 3. Register

| ID | Originating obligation | Finding | Evidence | Reason for deferral | Consumer | Required future decision / evidence |
|---|---|---|---|---|---|---|
| FUTURE-DOC-DP-1 | DP-1 | Generated lens/conditioning concept pages (lens, perspective-execution, lens-chain-execution, lrv, understanding-*) predate the LRV2/MPV dispositions (graph regenerated 2026-11-30; dispositions 2026-12-10) and carry none of the accepted evidence | Corpus grep: zero LRV2/MPV/perspective-set tokens; generation timestamp | Graph output is regeneration-only; hand edits prohibited | Documentation regeneration (graphify/docs-generate pipeline owner) | Regenerate the knowledge graph post-disposition; evidence: LRV2/MPV mentions present in regenerated pages |
| FUTURE-DOC-DP-2 | DP-2 | No conditioning concept node exists in the generated graph at all | Corpus grep: no conditioning concept page | Concept creation is graph-side content work, beyond documentation supplementation | Documentation regeneration owner | Create conditioning concept node with runtime anchors (`internal/lens/conditioning.go`); evidence: node exists and links from lens pages |
| FUTURE-DOC-DP-3 | DP-3 | The four-truth taxonomy (Current / Historical / Superseded / Retired) has no user-facing page; the operative rule now appears only inside corrected sentences | Corpus grep: zero taxonomy framing | New page creation is enrichment, not preservation; DP-3 satisfied by traceability + correction | Documentation owner (WS-G backlog or successor workstream) | Author a truth-taxonomy user page consistent with IPD-PD-10; evidence: page exists and links from evolution pages |
| FUTURE-DOC-DP-4 | DP-4 / systemic | The generated corpus (2,663 pages) predates the Implementation Register disposition, CCR rev 18, and the UT/Iceberg realisations; it systematically omits or conflicts with post-November doctrine | Generation timestamp vs disposition dates; DP-UC-04/05/13 | Regeneration is a pipeline act, not a hand edit | Documentation regeneration owner | Full graph regeneration after this disposition; evidence: zero known conflicts remain in regenerated output (re-run the DP-UC greps) |
| FUTURE-DOC-DP-5 | DP-5 | Iceberg preservation has one supplemented section on `recovery.html`; a dedicated user-facing preservation page is the natural next step | Recovery.html structure | One section is the honest floor for DP-5; a page is new content | Documentation owner | Author dedicated preservation page; evidence: page covers catalogue, triggers, rehydration, replay obligations |
| FUTURE-DOC-DP-6 | DP-5 / WS-S | Historical-access restrictions have no standing disclosure surface; pre-WS-S the restriction is "nothing granted" (fail-closed placeholders) | `internal/iceberg/hooks.go`; ISR-1..ISR-5 | The real access surface arrives with WS-S; documenting it now would describe an unrealised capability | WS-S (owner of hardening) with documentation support | Post-WS-S: disclose real historical access control; evidence: hooks replaced by real implementation with documented policy |
| FUTURE-DOC-DP-7 | DP-4 | `what-lattice-cannot-do.html` recovery-scope sentence (DP-UC-03) — accepted limits page vs accepted preservation-recovery model | Page text vs `internal/iceberg/*` | Requires Authority ruling on which accepted statement governs the page's scope | **Authority** | Rule on the page's recovery-scope wording; evidence: Authority disposition recording the ruling |
| FUTURE-DOC-DP-8 | DP-4 | Generated structural-absence exchange-exclusion wording + LD-3.1 citation error (DP-UC-05); trust.html Implemented badge (DP-UC-04) | DP-D9 rows | Generated pages + doctrine-adjacent framing | Authority + documentation regeneration owner | Rule on badge semantics and citation; regenerate; evidence: corrected generated pages |
| FUTURE-DOC-DP-9 | DP-4 | `implementation-register.md` missing exchange-plane row (DP-UC-06) | Register contents vs `internal/exchange/` realisation | Register is Authority-dispositioned; changes go through the register act + regen gate | **Authority** (register reconciliation act) | Add exchange row via applicable Authority act; evidence: row present, `go run ./cmd/registergen -verify` passes |
| FUTURE-DOC-DP-10 | DP-6 | WS-S "not started" prose staleness vs IPD-D10 routing (DP-UC-14); federation-pause vs Wave-2 wording reconciliation (DP-UC-15) | Review flags | Exact sentences to be confirmed at regeneration; both individually within accepted posture | Documentation regeneration owner | Reconcile wording at regeneration; evidence: consistent security-status prose corpus-wide |

## 4. Concern-hygiene checks

| Check | Result |
|---|---|
| Every concern has a named consumer | PASS (§3) |
| Every concern has a trigger/consumption condition | PASS (required future decision + evidence columns) |
| No concern treated as completed work | PASS — none of the above is claimed as discharged by this commission |
| Existing registry conventions used | PASS — mirror of the FUTURE-IPD model; no new structure |

## 5. DPT-11 assessment

**DPT-11 Future Concerns — PASS.** Ten concerns are registered with origin, finding, evidence, deferral reason, owner and evidence requirement. Three are Authority-routed (DP-7, DP-8, DP-9); the remainder are documentation-pipeline or WS-S-consumer items.

## 6. Determination

All residual concerns from the DP review are registered with owners and consumption conditions under the established Fugue mechanism. Nothing unresolved was silently dropped, and nothing routed was claimed complete.
