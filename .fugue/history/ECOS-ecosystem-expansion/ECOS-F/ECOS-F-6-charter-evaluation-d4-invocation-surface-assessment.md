# ECOS-F:6:C-01 Charter Evaluation — D-4
# Invocation Surface Assessment (CE-4) — Condition C-2

## Status

Inter-tranche evaluation deliverable, produced under the ECOS-F:6:C-01
Charter Evaluation commission. Read-only evaluation producing an
explicit authority **recommendation**; the Authority disposes the
disposition at the ECOS-F:6:C-01 Acceptance Determination and/or
ECOS-F:6 Charter Approval Determination. No self-disposition occurs.
Evidence-backed only.

---

## Condition C-2

The readiness review (D-8, condition C-2) required charter evaluation
to "affirmatively authorise and define the invocation-surface scope
(entry points, binaries, consumed surfaces) as commissioned scope — or
explicitly exclude it with a recorded destination — so that runtime
consumption design has an owned boundary."

## Inherited Facts

- **SI-1 / OBS-V01-A** (ECOS-F:5:V-01; closure-dispositioned as a
  successor-tranche implementation note): behaviours B-2..B-7, B-12
  and X-12 exist as executable runtime code, exercised by tests and
  the behavioural corpus runtime gate (class-complete), but their
  **production invocation surface is not wired** — `cmd/lattice`
  remains the declared placeholder and only B-1 has a CLI
  (`cmd/semantic-matrix`).
- The candidate draft scopes consumption "at runtime where authorised"
  but records **no authorisation** and no entry-point boundary —
  precisely the gap C-2 exists to close.
- M-4 requires "discoverable and queryable" (P-01 D-6 T3). Under the
  ECOS-F:5 behavioural-execution precedent (Behaviour = Code + Tests +
  Repository Truth), "queryable" must be an **observable runtime
  outcome**, not a test-only or corpus-only property. A discovery/
  query capability reachable only through test harnesses would repeat
  the OBS-V01-A posture for the new surfaces themselves.

## Options Considered

| Option | Description | Assessment |
|---|---|---|
| A — Full invocation wiring | Wire production invocation surfaces for all consumed behaviours (B-2..B-7, B-12, X-12) in ECOS-F:6 | REJECTED: absorbs the whole SI-1 gap, much of which is ECOS-F:7-facing (evolution-pipeline and mesh re-evaluation consumption, G-6-gated B-11); exceeds the B-8/B-9 mandate; contradicts RK-4 narrowing |
| B — No invocation surface | Exclude all invocation wiring; deliver discovery/query through tests and corpus only | REJECTED: leaves "discoverable and queryable" unobservable at runtime; defers the SI-1 accounting without owning it; M-4 would be achievable only in a weakened, non-runtime sense |
| C — Scoped minimal invocation surface | In scope: the discovery/query entry points **plus only those runtime consumption paths M-4 requires** (the consumed-behaviour paths discovery/query actually invoke). Explicitly NOT in scope: general invocation wiring for behaviours beyond what discovery/query consumes | **RECOMMENDED** |

## Recommendation (Option C)

```text
IN SCOPE (bounded):
  - The discovery and query runtime invocation surface — the entry
    points through which B-8 and B-9 execute at runtime, including
    the runtime consumption paths they require to deliver M-4
    (visibility-gated discovery, trust posture, semantic evaluation
    over realised records).
  - `cmd/lattice` is the declared placeholder (SI-1); its discovery/
    query portion may be realised under this scope. Any B-1 CLI
    precedent (cmd/semantic-matrix) is the established entry-point
    form.

EXPLICITLY NOT IN SCOPE (routed):
  - Production invocation wiring for behaviours beyond what discovery
    and query consume — B-2 residual (evolution-pipeline and mesh
    re-evaluation consumption) and B-11 → ECOS-F:7 (G-6-gated,
    NOT OPENED); B-10 → ECOS-F:8 (G-4-gated, NOT OPENED).
  - Platform-shape concerns (authentication PSU-004/PSU-001, external
    API packaging, deployment forms) → ECOS-F:10 and PSU-001-gated
    authority acts (see P-9 positioning, D-6).
  - The SI-1 remainder is thereby explicitly owned: the portion M-4
    requires is commissioned here; the remainder carries its recorded
    destinations unchanged.
```

## Rationale

1. **M-4 integrity.** "Discoverable and queryable" cannot be
   demonstrated purely through tests under the ratified ECOS-F
   executable-behaviour doctrine. Option C is the minimal surface
   that makes M4-1/M4-2 observable as runtime outcomes.
2. **SI-1 ownership.** C-2 exists because SI-1 must be accounted for
   "before designing runtime consumption". Option C accounts for it
   explicitly: the required subset is commissioned; the remainder is
   routed with destinations that already exist (ECOS-F:7, G-6).
3. **RK-4 narrowing.** The surface is bounded by the M-4 criteria
   themselves (M4-1..M4-3), not by an open-ended wiring mandate.
4. **Boundary preservation.** Entry points execute behaviour; they
   confer no governance authority (Engines Propose, Governance
   Decides; no grant paths).

## Authority Action Required

This evaluation recommends; it does not authorise. The Authority
disposes the disposition at the ECOS-F:6:C-01 Acceptance
Determination and/or the ECOS-F:6 Charter Approval Determination
(the ECOS-F:5 precedent shows approval acts disposing exactly such
recommendations as amendments). The redraft implements Option C as
the proposed scope, marked as subject to Authority disposal.

## CE-4 Output

```text
Condition C-2: DISPOSITION PROPOSED — scoped minimal invocation
surface in scope; remainder explicitly routed.
Matrix status updated in D-7 (DISPOSITION PROPOSED — authority
confirmation at Charter Approval Determination).
```

## End Of D-4
