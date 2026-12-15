# H1 D4 — ADR Allocation and Precedent Report (Addendum WS3-D-H1)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H1)
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01
Classification: INVESTIGATION AND RECORDS ONLY — NO RECOVERY IMPLEMENTATION AUTHORISED

## 1. Allocation evidence

| Item | Evidence |
|---|---|
| Highest accepted corpus ADR | **ADR-0160** — `docs/adr/ADR-0160-tension-primitive.md` is the highest-numbered accepted entry in `docs/adr/` (directory listing verified 2026-12-15) |
| Highest candidate number | **CAND-0161** — `CAND-0161-registry-conformance-pathways-conformance-model.md` (+ `-lattice-pathway.md`, `-chorais-pathway.md`) is the highest-numbered candidate in `.fugue/work/adr-candidates/` |
| Allocated number | **0162** — next free under highest-existing-number discipline per CM-1 (`.fugue/work/adr-candidates/README.md`, Naming — CM-1 section): allocation is performed by reading `docs/adr/` for the highest existing number and reserving at draft time so promotion is a move + status change, never a rename |
| Allocated candidate | `.fugue/work/adr-candidates/CAND-0162-execution-suspension-checkpointing-rehydration-recovery.md` (Status: CANDIDATE / PROPOSED ONLY; provenance block per CM-5/DA-3) |
| **Stale README note** | The candidates README inline note "(next free = **0109**; ADR-0106 is the highest corpus entry…)" in the Naming — CM-1 section (~line 46) is **STALE**. The corpus has advanced to ADR-0160 and candidates to CAND-0161. Allocation here follows the README's own governing rule — highest-existing-number discipline — not the stale inline number. No README edit was made (outside this commission's write scope; flagged for any future README maintenance act) |
| No duplicate ADR created | One candidate only (CAND-0162). **No file was written to `docs/adr/`** — satisfies H1-AC-02 (no corpus write, no adoption claim) |

## 2. Precedent report

### 2.1 CAND-0113 / ADR-0113 — memory lifecycle (closest precedent)

`CAND-0113-memory-lifecycle-persistence-recovery-model.md` is **RATIFIED (2026-11-06)**
and promoted to `docs/adr/ADR-0113-memory-lifecycle-persistence-recovery-model.md`.

- **Scope:** the *memory* lifecycle — ten principles including lifecycle taxonomy (P1),
  Persistent Execution Memory / Execution Snapshots / Hibernation persisting *through*
  Provider Memory (P2), **Replay = deterministic reconstruction by selection — never
  private-state resume / checkpoint resurrection / execution continuation (P3)**,
  Provider Memory as sole recovery source with boundary-owned recovery requiring
  attribution + governance validation + valid space + reachable substrate (P4),
  retention (P5), revocation/deletion/expiration (P6), deletion-fact provenance (P7),
  policy/mechanics split (P8), continuity classes (P9), dual identity allocation (P10).
  Its non-goals explicitly exclude implementing snapshot/replay/recovery machinery.
- **Relationship to CAND-0162:** **complementary, not superseding.** ADR-0113 governs
  memory surfaces; it does not address execution-level loop suspension, `RuntimeState`
  checkpointing, deferred-participant journals, or tool-invocation dedup. CAND-0162
  must **honour P3 and P4**: checkpoint persistence routes through the memory boundary
  (`chorais/memory/boundary.py`, the existing realisation — doctrine L24–26; continuity
  classes L208–218); restored state re-enters only via governance-checked paths; no
  checkpoint resurrection of memory state is permitted under any recovery option.

### 2.2 CAND-0144 — preservation, snapshot, backup and recovery

`CAND-0144-preservation-snapshot-backup-and-recovery.md` (+ quality-review sibling)
exists in `.fugue/work/adr-candidates/`. Its scope is memory/knowledge **preservation**
(snapshot/backup semantics), not execution-state suspension. Distinguished from
CAND-0162 by subject (memory preservation vs execution-state recovery); both must
compose without competing. No conflict identified from filename-level review; a full
composition check is a ratification-phase obligation (recorded in H1-D8).

### 2.3 ED-15 — federation proof boundaries (related, NOT a duplicate)

`EVIDENCE-DISPOSITION-CATALOGUE` record **ED-15 — "Carry heterogeneous federation proof
boundaries"** in `.fugue/future/future-concern-register.md` (~line 406; Concern ID
ED-15, Current Status: "heterogeneous governed outcomes/recovery Unsupported") is
**federation-scoped**: it concerns joint received-IR execution across federation seams
and heterogeneous governed outcomes, from the ECOS evidence-disposition lineage. It is
**related but not equivalent** to RC-WS3D-1: ED-15 addresses whether federation
participation can carry governed outcome/recovery evidence across estates; RC-WS3D-1
addresses intra-runtime execution suspension/checkpoint/rehydration of the canonical
Chorais runtime. Cited as related; no supersession, no merge, no duplicate identifier
claimed.

### 2.4 Other adjacent candidates (filename-level, no overlap conflict)

`CAND-0107` (memory-layer-separation), `CAND-0108` (execution-memory-contract),
`CAND-0109` (provider-memory-contract), `CAND-0110` (memory-boundary-layer),
`CAND-0111` (identity-carriage-model — identity carriage adjacent to REC-AD-04),
`CAND-0112` (memory-space-topology), `CAND-0114` (memory-provider-capability-model).
None covers runtime-loop execution state.

## 3. Allocation integrity checks

1. **Number uniqueness:** 0162 is unused in `docs/adr/` and `.fugue/work/adr-candidates/` (verified by directory listing, 2026-12-15).
2. **CM-1 discipline applied:** allocated from highest-existing-number evidence, not the stale inline README number.
3. **CM-5 provenance block:** present in CAND-0162 header (Origin: authority-act; Source Refs: this commission + addendum; Disposition Authority: external).
4. **H1-AC-02:** no duplicate ADR created; `docs/adr/` untouched; CAND-0162 status remains CANDIDATE / PROPOSED ONLY.
5. **Authoritative concern record:** RC-WS3D-1 (H1-D6) references CAND-0162 by path; register entry R-24 added additively (MVP-RESIDUAL-CONCERNS-REGISTER-01).

---

*Allocation and precedent report only. CAND-0162 is a candidate awaiting quality
review, strategic assessment, readiness determination and external disposition.
Nothing herein ratifies, adopts or implements.*
