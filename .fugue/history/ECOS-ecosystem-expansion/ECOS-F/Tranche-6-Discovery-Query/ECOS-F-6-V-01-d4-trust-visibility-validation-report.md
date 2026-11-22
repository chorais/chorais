# ECOS-F:6:V-01 D-4 — Trust & Visibility Doctrine Validation Report

Work unit ECOS-F:6:V-01. Deliverable D-4: adversarial challenge to
**Trust Never Cached** (ADR-0134 D-4) and **Visibility Evaluated At
Access** (ADR-0133 D-3) (VV-4; AC-4). The review attempted to prove
that caching exists and that stale decisions are reachable. Status:
Submitted for Authority Acceptance Determination (no self-acceptance).

## 1. Cache-surface hunt (static)

- **Executor-state census**: the query and discovery `Executor` structs
  hold only register-derived static configuration — `classScheme`,
  `classFields` (query); `scopeSet`, `scopeClasses`, typed-target and
  enum resolutions (discovery) — plus the behaviour runtime and
  semantic engine handles. **No field is capable of storing an
  evaluation outcome.**
- **Source grep**: `grep -i cache` across `internal/query`,
  `internal/discovery`, `internal/invocation`, `internal/store`
  (production code) returns only doctrine doc-comments stating that
  nothing is cached. No cache structure, no memo map, no
  evaluation-result field exists.

## 2. Staleness probe (dynamic, executed this review)

Executed against the filesystem chain root through the production CLI,
fresh process per invocation:

| State | `query from: FB-TRUST-POSTURE-RECORD as: count` |
|---|---|
| Record absent | `enumerated: 0`, `count: 0`, `denied: 0` |
| Record present (restored byte-identically) | `enumerated: 1`, `denied: 1`, `count: 0` |
| Re-run identical state | byte-identical output |

Enumeration and gating track store state **per access**: a decision
made while the record was absent did not survive the record's return.
Visibility outcomes bind to the access event; nothing was reused.

## 3. Trust live evaluation (dynamic)

Live probes against the seeded posture record
(`fb-trust-posture-record-001`, FB-TRUST-POSTURE-RECORD):

- `where: trust=None` → count 1 (the posture record itself);
- `where: trust=Moderate` → count 0 (the posture does not resolve
  Moderate at use — resolution is proposal-detected per call).

Trust is evaluated through the behaviour runtime's ASSESS surface on
every execution; positive resolution is detected exclusively through
the `TRUST-USE-DECISION` proposal outcome, divergent postures fail
closed to None, and the resolution is computed per call and never
stored (consistent with determinations 6:3-F-5 and OBS-6:3-C).

## 4. Denial uniformity

The denied posture record is counted (`denied: 1`) without identity or
content disclosure in the outcome — content-free denial per ADR-0133
D-9. Every CLI outcome embeds the doctrine discipline blocks
(`discipline: VIS-EVAL-AT-ACCESS (ADR-0133 D-3)`,
`discipline: TR-EVAL-AT-USE (ADR-0134 D-4)`), and the runtime source
carries both markers.

## 5. Determination

No cache-based authority path exists; no stale decision is reachable.
Determinations VD-1 (doctrine component), VD-4 (Governance Preserved —
jointly with D-5) are carried in D-7/D-8.
