# ECOS-E:8C — Governance Surface Report

**Work Unit:** ECOS-E:8C — Memory Composition & Sharing Model
**Deliverable:** Governance Surface Report (GOV-1…GOV-5)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: ADR-0107…0111 (normative); ADR-0108 governance-first
contract; Family A governance enforcer precedent (`memory_governance.py`
L61–127: allowlist/denylist, per-scope operation permissions,
sensitive-data blocking, retention-flag requirement, per-stage rate
limits, redaction); FC-004 governance vocabulary (Reject/Warn/Ignore,
consumed-or-disclosed); chorus memory profile (declared, explicit-only
propagation — `orchestration_surface.py` L8335–8396).

---

## Principle

**Governance follows the same grammar the platform already uses:
declared policy, enforced before state change, observable after.** The
space layer extends the proven per-scope governance model (ADR-0108) to
per-space governance; no new governance paradigm is introduced.

## Surface matrix (GOV-1…GOV-5)

| Surface | Governance | Declaration required? | Enforcement point |
|---|---|---|---|
| **Read** (GOV-1) | Explicit — per-space read policy; grant required for any non-owned space; denied reads fail with governance errors (Reject posture), never silently | Yes — visibility/grants | Space-layer governance check before substrate read |
| **Write** (GOV-2) | Explicit — per-space write policy; write grant required for non-owned spaces; sensitive-data blocking, rate limits, and redaction carry over from the scope model | Yes — grants | Preflight before promotion/substrate write |
| **Share** (GOV-3) | Owner-only, declaration-time. Sharing cannot occur implicitly or at runtime; a grant is itself a governed, recorded declaration act | Yes — sharing block | Declaration validation (admission of the grant surface) |
| **Compose** (GOV-4) | Declaration-time authoring; operation-time enforcement — a composition executes only against member spaces the principal can access; ungranted members fail governance per-space | Yes — composition block | Per-space check during fan-out |
| **Delegate** (GOV-5) | Owner-only, declaration-time (delegated-write grants); revocation by declaration revision; ownership itself is never delegated | Yes — grant act | Declaration validation |
| **Observe** | Own-operation observation implicit (existing provenance/trace surfaces — `memory_provenance`, trace events, admission metadata); cross-space observation (reading another space's operational metadata/content listing) requires an `observe` grant | Implicit for own ops; declared for cross-space | Existing provenance surfaces; new space-observation surface recommended |

## Explicit vs implicit determination (C-7)

- **Explicit (declaration required):** share, compose, delegate — these
  construct topology and must never arise as side effects. Read/write
  on non-owned spaces: explicit grants.
- **Governed but not declaration-bearing:** read/write on owned spaces
  (existing scope policy governs; no new declaration needed beyond the
  space's existence); own-operation observation (existing provenance).
- **Implicit — permitted only for:** observation of one's own
  operations. Nothing else. This mirrors the FC-004 consumed-or-
  disclosed discipline: whatever a memory surface does, it either was
  declared or is disclosed.

## Error semantics

Governance failures use the accepted vocabulary: **Reject** for
ungranted cross-space access, denied operations, sensitive-data blocks
(pre-existing precedent); **Warn** for undeclared references that
resolve but are unusual (e.g. composition referencing a space that
exists but is not granted — resolve-then-deny per the Visibility
Model). **Ignore** is permitted only under consumed-or-disclosed
disclosure. **Filtered** remains Reserved (FC-004) — not implemented,
not relied upon.

## Relationship to ratified contracts

- Execution Memory governance is unchanged: scopes remain governed by
  the ADR-0108 contract; the space layer adds no scope, no vocabulary
  extension (ADR-0108 Risks deliberately defer vocabulary extension).
- Providers gain no governance duties: enforcement lives in the
  platform (governance layer + future boundary implementation), never
  in provider protocols (ADR-0109 invalid concerns).
- The boundary implements what governance decides (ADR-0110
  non-responsibilities preserved).

## Disposition

| Acceptance | Outcome |
|---|---|
| GOV-1 Read governance assessed | Explicit, per-space, grant-gated, Reject-on-deny |
| GOV-2 Write governance assessed | Explicit, preflight, scope-model controls carried over |
| GOV-3 Share governance assessed | Owner-only, declaration-time, runtime sharing prohibited |
| GOV-4 Compose governance assessed | Declaration-time authoring, per-space operation-time enforcement |
| GOV-5 Ownership governance assessed | Owner-only share/delegate; no ownership transfer |
