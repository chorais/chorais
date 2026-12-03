# ECOS-F-14-4-d3 — Platform Decision Matrix (F14-D4-D3)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D3.
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Method: `platform-decisions/` corpus (PSU-001..PSU-008) reconciled against
> the realised estate, with SM-14-D scenario corroboration.

## 1. Decision dispositions

| Decision | Subject | Disposition | Notes |
|---|---|---|---|
| PSU-001 | Lattice core platform contract | PARTIAL | Core record/registry/lifecycle estate delivered and operational (SM-14-D-1); convergence/transaction estate absent (IA-01 §4 superseded by WP-04 envelope) |
| PSU-002 | Storage/operability posture | PARTIAL | Filesystem/SQLite/Postgres providers operational with lifecycle CLI (F:14-3 gates); optimistic concurrency and transactions declared false on all providers (`supports_optimistic_concurrency: false` — SM-14-D-6 capabilities output) |
| PSU-004 | Identity, actor attribution and access control | **DIVERGED** | See §2. This is the single DIVERGED platform decision. |
| PSU-005 | Register/registry discipline | MATCHES | Register Revision 14 (RM-3) authoritative; 45 declared classes; REG-8/REG-17 scope discipline verified by topology validation and registry families output |
| PSU-006 | Discovery/read-path discipline | MATCHES (deferrals recorded) | Scoped Read-Path Enumeration enforced; content-free denials doctrine-conformant (SM-14-D-3/D-4); ratified scope set excludes FA-PERSPECTIVE/FA-LENS (recorded gap) |
| PSU-007 | Single-estate boundary | MATCHES | Absence machine-verified (AB-1..AB-7); NO-AUTHORITY for unrealised registry modes (SM-14-D-7 `plugins://`) |
| PSU-008 | Lifecycle/settlement | MATCHES (deferrals recorded) | Successor-only mutation for Supersedes classes; UPS-9 refusals elsewhere; replay never mints (ECOS-F:8 settlement posture) |

## 2. PSU-004 divergence — anonymous record mutation (the one DIVERGED row)

**Platform decision:** record mutation requires actor identity/attribution
(who changed what), with admin-plane authentication covering governance
actions.

**Realised posture (divergence):**

- `store.Persist(document []byte)` is bytes-only; `CreateRequest` carries no
  identity field. Every record mutation is anonymous at the storage seam.
- Engram Attribution/Provenance fields are placeholder maps at creation
  (`internal/operator/craft.go` L192-196 and L296-300); the CLI accepts no
  actor flag on any lifecycle command (SM-14-D-1..D-5 transcripts show none).
- Admin-plane authentication exists and is conformant
  (`internal/platform/authsecrets.go`, AUTH-1..AUTH-9) but covers only the 14
  admin actions — the record-mutation path is outside it.
- Differential visibility exists but is classification-driven, not
  role-driven (SM-14-D-7: Standard delivers, Mesh denies fail-closed; no role
  model, no permission model anywhere in the estate).
- Concurrent-mutation posture is declared-deferred by design (OP-7/OP-14;
  `SupportsOptimisticConcurrency: false` on all providers); this deferral is
  NOT part of the divergence.
- Successor-only mutation means there is no `UpdateRecord` for
  non-Supersedes classes (UPS-9 typed refusal — SM-14-D-5); this is doctrine-
  conformant, also not part of the divergence.

**Classification:** DIVERGED, not MISSING — the platform decision was made
and the implementation took a materially different posture without an
authority amendment.

**Assessment:** the divergence is latent under the current single-operator
estate but becomes material the moment Lattice is operated by more than one
actor or integrated into Chorais as a shared substrate (Chorais knowledge
publication is a named Domain-A integration goal). Routing: identity on the
record path is recorded as the leading candidate for the next implementation
tranche backlog, subject to Authority decision.

## 3. Deferred-by-design items (not divergences)

- Optimistic concurrency / Record Envelope concurrency semantics
  (OP-7/OP-14) — deferred by design across all providers.
- Core event generation, recovery adapters, service surface (no net/http in
  the codebase) — deferred; the CLI operator surface is the realised
  boundary.
- **OP register staleness:** three OP register cells are stale — OP-3 and
  OP-5 are realised in code but still marked deferred in the OP register.
  Documentation-only drift; recorded for register refresh at next authority
  action.

## 4. Bottom line

Seven of eight platform decisions match the realised direction (two with
recorded deferrals). One decision — PSU-004 identity/attribution — has
diverged and is the platform-decision-level root cause of the missing
role/identity findings across the other matrices.
