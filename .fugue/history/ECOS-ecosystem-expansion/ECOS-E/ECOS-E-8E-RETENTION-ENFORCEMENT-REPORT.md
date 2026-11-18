# ECOS-E:8E — Retention Enforcement Report

Tranche: ECOS-E:8E — Area E8E-7 (Retention Enforcement) — LIF-2, LIF-3
Status: Advisory — awaiting authority closure
Normative authority: ADR-0113 Principles 5/6/8; ADR-0112 (space retention classes); PF-MEM-003

## 1. Current state (evidence)

- **`retention_hint` is declared and validated, then dropped.** Node write
  policy resolution validates `retention_hint ∈ {short, medium, long}`
  (default `"medium"`) and `write_visibility ∈ {local, global}`
  (`chorais/runtime/scena_invocation.py` L752–771, contradiction check
  L812–818) — but no code consumes either value downstream (repo-wide grep:
  all other hits are tests). This is the E:8C/E:8D "declared but
  storage-inert" finding, confirmed exact.
- **No retention machinery in the memory subsystem:** zero retention/TTL/
  expire/evict hits under `chorais/memory/`; the only trimming is the
  `max_entries` buffer truncation (`memory/runtime.py` L113, L154–155).
- **Governance retention gate exists on Family A:** writes must carry a
  `retention` key when `memory_retention_requires_flag` is set
  (`runtime/memory_governance.py` L96–98 → `runtime.policy.
  memory_retention_violation`) — a write-time shape check, not a lifecycle
  policy.
- **A scena-level retention governance extension already exists:**
  `retention_policy: {allow_archive, allow_purge}` in scena metadata
  (`chorais/execution/discovery.py` L3143–3147), gated by governance
  evaluators X7G40 (archive block) / X7G41 (purge block)
  (`execution/evaluators/governance.py` L226–249), defaulting
  `{allow_archive: False, allow_purge: False}` (`execution/hub.py`
  L1139–1143). Default-deny lifecycle governance is already wired.
- TTL exists elsewhere in the platform (fastlane caches, route plans) but
  never in memory — consistent with PF-MEM-003 (no ambient TTL semantics).

## 2. Determinations

**How owner policies are evaluated (LIF-2):**

1. **Retention authority resolution (boundary):** at promotion, the boundary
   resolves effective retention for a record in order: record-level
   `retention_hint` (validated at policy resolution) → space owner's
   declared retention class (ADR-0113 Principle 5 per-space classes: S-1
   long, S-2/S-3 lifecycle-anchored, S-4 explicit-only, S-5 long/permanent)
   → default Persistent. Write permission never implies retention authority;
   overrides are permitted only within owner-declared bounds.
2. **Evaluation points (semantics — boundary-owned, C-5):** promotion
   (initial classification), restore (re-validation against current policy),
   and operation-time expiry checks. The boundary stamps the resolved class
   and expiry reference into `metadata["chorais.retention"]`.
3. **Governance reuse:** the existing X7G40/X7G41 `allow_archive` /
   `allow_purge` gates become the authority gates for archive routing and
   reclamation actions — no new governance mechanism is required; the
   boundary consults the same extension surface.

**How lifecycle transitions are triggered:**

- **Lazy evaluation (primary):** at `restore()` and at retrieval filtering,
  the boundary checks `chorais.retention` against policy maturity
  (Expired/Archive-due/Purge-due per ADR-0113 Principle 6 — expiration is
  policy maturation, not physical destruction). No background sweeper is
  required for correctness; expired records are excluded from visibility
  semantically at the boundary.
- **Explicit transitions:** archive and purge are boundary-initiated
  operations gated by X7G40/X7G41, executed through the deletion/archive
  mechanics of the target backend (Deletion Capability report).

**How `retention_hint` is realised (Consume-As-Carrier, confirmed):**

- The hint stops being dropped: `_resolve_write_policy`
  (`scena_invocation.py` L752–771) passes the validated hint into the
  promotion payload; the boundary stamps it as
  `metadata["chorais.retention_hint"]` and maps it to the resolved class
  (`short`/`medium`/`long` → owner-bounded expiry windows).
- `write_visibility` (declared alongside the hint) is routed to the
  namespace/grant enforcement work (Namespace Enforcement report) — the
  E:8C-dispositioned storage-inert surface gains its consumer.

**Expiry mechanics (LIF-3 — provider-owned, C-6):**

| Backend | Mechanic |
|---|---|
| Redis | Native TTL on the entry key (`EXPIRE {prefix}:entry:{id}`) set from the stamped expiry — TTL as mechanism, never semantic model (ADR-0113 Principle 8). |
| SQLite | Expiry timestamp in metadata; purge queries compare `timestamp`/metadata against policy maturity (no schema change required — `memory_entries.metadata_json` already carries arbitrary metadata). |
| Qdrant | Payload-carried expiry; filtered purge by payload condition. |
| InMemory / FAISS | In-process expiry check at read; purge-on-check. |

Archive routing: archive-class records move to the declared archive
substrate/partition via the boundary (persist-then-delete at source), with
the deletion-fact ledger recording the source removal (provenance strategy
in the Deletion Capability report).

## 3. Compliance

- Semantics (retention meaning, expiry meaning) boundary-owned; mechanics
  (TTL, purge, physical removal) provider-owned (C-5/C-6; PF-MEM-003).
- Owner-declared retention: policy resolution consumes owner surfaces
  (space classes, X7G40/X7G41); writers cannot self-authorise longer
  retention than owner bounds.
