# FM-M5-APPLICATION-02 — Acceptance Validation Report (AP-D3)

> Record type: acceptance validation. Activity: FM-M5-APPLICATION-02.
> Validates AC-01 … AC-07 from the commission against the applied
> methodology. Each check is explicit and evidence-backed.

Status: COMPLETE — 7/7 PASS
Date: 2026-11-03

## AC-1 — Programme discovery becomes one-read — **PASS**

`.fugue/programmes/INDEX.md` answers, in a single read: what programmes
exist (5 tracked), which are OPEN · INTER-TRANCHE (ADR-GOV, FM-M5), which
are CLOSED · RETIRED (HITL-3, Strategic Review Programme), which are NOT
OPENED (ECOS), and that no programme is ACTIVE-TRANCHE or DORMANT — with
current-tranche, last-decision and authority locators per row. Structure:
single state-grouped file (determination recorded in AP-D1 §2).

## AC-2 — Active programmes identifiable immediately — **PASS**

The OPEN · ACTIVE-TRANCHE section exists and currently reads "_None. No
programme currently has an active tranche._" — consistent with both
programme markers (ADR-GOV and FM-M5 markers: Status: CLOSED). An active
programme would appear here with its tranche, sponsor attribution and
locator immediately at open.

## AC-3 — Dormant programmes identifiable immediately — **PASS**

The OPEN · DORMANT section exists and reads "_None. No programme carries a
live `programme-dormancy.md` marker._" — verified fresh: grep across
`.fugue/state/` finds zero dormancy markers. Dormancy semantics unchanged:
the marker in the programme's state domain remains the sole live dormancy
evidence; the registry row merely mirrors its discovery (C-02).

## AC-4 — Authority attribution visible — **PASS**

Every row cites the authority act with a locator: ADR-GOV →
ADR-GOV-T4-CLOSURE-01 (plus DG-04 in T4-D4); FM-M5 → M5-T1-CLOSURE-01;
HITL-3 → Tech Lead programme-close directive 2026-10-14 (working report +
archived authoritative record); ECOS → ECOS_READINESS_AUTHORITY_DECISION_RECORD
(2026-10-15). Ownership attribution is by act, not by person — the FM-M5
non-goal (no people-ownership structures) is preserved and recorded in
registry discipline R-6 and governance core §9.

## AC-5 — No programme relocated — **PASS**

No file under any `.fugue/state/<programme>/` domain was created, modified,
moved or deleted during application. Verified: domain listings identical
pre/post (adr-gov 8 entries, fm-m5 8 entries; directory mtimes unchanged).
The registry lives at `.fugue/programmes/` — a new sibling directory, not
inside any state domain. C-01 intact.

## AC-6 — No dormancy semantics altered — **PASS**

No dormancy rule, record type, template, entry condition (C1–C4),
transition, or marker-priority position was touched. Templates remain
byte-identical to M5-D2 §3.4 (no edit approached the template blocks).
The DORMANT → ACTIVE scan still finds only the same three multiline
negative assertions verified in APPLICATION-01 — no positive edge exists.
The registry records dormancy status by reference only (C-02, C-03).

## AC-7 — Skills consume programme registry — **PASS**

All four project-local skills amended and verified by grep
(`programmes/INDEX.md` present in each):

- `fugue-governance` v1.7 §9 — registry subsection (foundation amendment,
  applied first per A-1 discipline).
- `fugue-startup` v1.3 Phase 2 — registry consult; read-only; state-domain
  detail resolution unchanged.
- `fugue-tranche-open` v1.8 — Phase 1 read list + consult subsection;
  all transition preconditions still verified against the target
  programme's state domain; dormancy STOP gate untouched.
- `fugue-reconcile` v1.2 — Fundamental Rules #3 extended; never writes
  registry rows; proposes refresh on contradiction.

In every skill: registry absence changes nothing; observed state always
wins over a registry row; the registry never supersedes programme state
(C-04).

## Result

**AC-1 … AC-7: ALL PASS.** The registry surface is established, seeded
from verified state, consumed by all four skills, and carries zero
authority of its own.