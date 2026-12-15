# ADR-D9 — Revision Record: In-Place Revisions to CAND-0162

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Target:** `.fugue/work/adr-candidates/CAND-0162-execution-suspension-checkpointing-rehydration-recovery.md`
**Classification:** Revision provenance record. Substance of the candidate unchanged; status unchanged (CANDIDATE / PROPOSED ONLY).

All revisions were applied in place per commission §13/§3 (candidate may be revised in place but stays PROPOSED; never enters `docs/adr/`). A dated quality-review revision note was added to the candidate above its status footer recording this provenance.

## Revision 1 — §3 ADR-0113 bullet (rewritten)

- **Before:** cited only ADR-0113 P3 and P4; P2 (the pre-authorising provision) and P9 (derivation rule) absent; CAND-0144 described with incorrect status; ED-15 caveat absent.
- **After:** consumes the verbatim ratified text of **P2** — Execution Memory facilities persist through Provider Memory and SHALL NOT become Provider Memory (AP-10; C-5); execution-private namespaces key on execution-unique identity outside L-2 shared-space names; restored state re-enters through governance re-validation — plus the P3 rehydration-routes-via-P2-path clarification, P4 (boundary mechanism, kept) and **P9** (continuity classes derived, never assigned by fiat). Adds the scope note that no ratified ADR governs execution-suspension semantics themselves.
- **Why:** P2 pre-authorises the kind of facility the candidate proposes; omitting it left the candidate's authority basis incomplete against the ratified corpus.

## Revision 2 — §3 adjacent-candidates bullet (rewritten)

- **CAND-0144 status corrected** from implied "PROPOSED" to **Candidate/Draft** (readiness determination READY, 2026-11-12; promotion target ADR-0137; authority external). Tier-4 watch-item added: runtime state classified "transient … never authoritative" — recovery supersedes that tiering only by explicit Authority act.
- **ED-15 caveat added:** related but not equivalent; Mandatory Opening Constraint TOC-ECOS-01 noted; CAND-0162 claims to consume or resolve nothing of ED-15.

## Revision 3 — §13 REC-AD-03 (enriched)

- Adds the P2 facility mechanism: checkpoints persist THROUGH Provider Memory as an Execution Memory facility in an execution-private namespace keyed on execution-unique identity, never becoming Provider Memory records; continuity class derived per P9, not declared.
- Adds the concrete substrate recommendation: the **durable opt-in backend (SQLite-class, realised in WS3-D3)** — in-memory storage cannot satisfy cross-restart recovery; recovery availability is therefore conditional on the composition's storage selection (stated, not hidden).

## Revision 4 — §13 REC-AD-04 (corrected)

- Clarifies that `play_id` is a per-replay construct (`from_existing(is_replay=True)`) and that **recovery lineage is distinct from replay**: recommended mechanism is recovered runs inheriting `execution_id` lineage via `from_existing()` with a fresh `run_id`, lineage evidenced by explicit recovery events — NOT by extending `play_id` semantics. Authority choice preserved between recovery-event attribution and any `play_id` extension (extension not recommended).

## Revision 5 — dated revision note above the status footer

- Records the revision provenance (this document), the spot-verification of all runtime-evidence file:line claims against source, and that substance and status are unchanged.

## What was NOT changed

- §5 option set and the Authority-preference framing (preference, not adoption) — untouched.
- §4 REC-P1..P8 safety principles — untouched.
- §14 REC-01..14 matrix — untouched (re-expressed as REC-G1..G12 in ADR-D7).
- §15 destination and §16 ratification requirements — untouched.
- **Status: CANDIDATE / PROPOSED ONLY** — unchanged in every revision.

**Posture:** no write to `docs/adr/`; no recovery implementation; no ratification represented.
