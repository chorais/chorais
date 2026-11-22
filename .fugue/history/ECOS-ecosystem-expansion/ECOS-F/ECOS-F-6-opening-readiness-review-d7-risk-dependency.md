# ECOS-F:6:R-01 Opening Readiness Review — D-7
# Risk & Dependency Assessment (RR-7)

## Status

Inter-tranche review deliverable, produced under the ECOS-F:6:R-01
Opening Readiness Review commission. Assessment only: no tranche
opened, no charter approved, no scope invented, no pause lifted. The
review does not create new scope; every item below is derived from
recorded programme artefacts and classified per the commission
(Blocker / Material Risk / Observation). Identifiers R-1..R-8 are
local to this deliverable and do not collide with the ECOS-F:5:5
observation register or the ECOS-F:5 successor-input items.

---

## Register

### R-1 — Enumeration dependency of query (B-9) — MATERIAL RISK

Recorded dependency: C-17 Query depends on C-09 enumeration (OP-3)
(P-01 D-2 dependency table). Recorded reality: OP-1..OP-5 (update,
delete, enumeration/query, indexing, pagination) are ABSENT
capabilities routed to operational work item O-1 → ECOS-F:11
Advanced Repository Capabilities — parallel option, NOT OPENED
(P-01 D-1 "[ABSENT]"; D-4 O-1 "None — un-paused"; D-6 T-P). No
reviewed record draws the boundary between a B-9 query surface and
the ECOS-F:11 enumeration capability.

*Consequence if unpositioned:* the ECOS-F:6 charter could either
silently absorb enumeration scope (contradicting the ratified O-1
routing and the review's no-scope-invention constraint) or leave B-9
with an unowned dependency.

*Required disposition:* an authority decision at charter evaluation —
scoped enumeration within the ECOS-F:6 mandate, an explicit dependency
re-route, or an ECOS-F:11 activation/sequencing decision. Not a
Blocker: it does not prevent readiness assessment; it is a
charter-definition work item with a recorded evidence trail.

### R-2 — Production invocation surface (SI-1) — MATERIAL RISK

The candidate scope consumes behaviours "at runtime where authorised",
but no production invocation surface exists (B-2..B-7, B-12, X-12
execute via tests and the corpus runtime gate; `cmd/lattice` is the
declared placeholder; only B-1 has a CLI — OBS-V01-A, SI-1). The
draft defers authorisation ("where authorised") without recording who
authorises what.

*Required disposition:* the charter evaluation must affirmatively
authorise and define the invocation-surface scope (which entry
points, which binaries, which consumption surfaces) rather than
silently inheriting it. Not a Blocker: the gap is recorded, fail-safe
(absence of wiring cannot grant authority) and consistent with the
ratified ECOS-F:5 posture.

### R-3 — M-4 / CP-3 not bound in the draft charter — MATERIAL RISK

The ratified roadmap defines ECOS-F:6's milestone (M-4 "discoverable
and queryable" — IA-04 conformance, discovery pipeline on realised
records) and certification point (CP-3 — discovery/query conformance
suite). The candidate draft charter states an exit condition but
never binds M-4 or CP-3, and defines no certification boundary
content. This replicates the ECOS-F:5 opening-review condition C-1
pattern (boundary had to be fixed at charter evaluation; CP-2 was
subsequently defined and achieved).

*Required disposition:* charter evaluation must bind M-4 and define
CP-3 (or record that none is required) before opening. Not a Blocker:
it is the established pattern for candidate charters at this stage.

### R-4 — Discovery scope risk (RK-4) — MATERIAL RISK (advisory mitigation)

The ratified roadmap records discovery/understanding as historically
the highest scope-risk areas and recommends that "ECOS-F:6/:8 charters
should enforce narrow acceptance boundaries" (RK-4). The ECOS-F:5
precedent — a chartered, bounded behaviour inventory with an explicit
exclusion list and EBR/FBR executable-behaviour posture — is the
available mitigation pattern.

*Required disposition:* advisory for charter evaluation; non-blocking.

### R-5 — Downstream gate scheduling (G-3/G-4) — OBSERVATION

Per RK-2, G-3 (record-status grant, ACA-08) and G-4 (ADR-C01/C02
reconciliation) should be discharged "at ECOS-F:5/6 execution at
latest" to avoid blocking T4/T5 mid-programme; ECOS-F:5 closed without
discharging them (E-14), making ECOS-F:6 execution the recorded latest
window. None gates B-8/B-9. The disposition plan belongs to the
Authority (P-CON-04). Non-blocking; recorded for charter-evaluation
visibility.

### R-6 — SD-1 / R-1 standing verification precondition — OBSERVATION

SD-1 (PostgreSQL standing regression directive) remains BINDING with
re-execution mandatory on any store-semantics change, and R-1 (a
reachable local PostgreSQL maintenance server is required for a
full-skip-free battery; `LATTICE_PG_BASE_DSN` override exists) carries
as a standing verification precondition (SI-3). If ECOS-F:6 execution
touches store semantics, SD-1 re-execution is mandatory, never
assumed. Non-blocking.

### R-7 — DI-4 direct-test rule — OBSERVATION

The DI-4 rule (OBS-V-01-F) is BINDING: direct tests become mandatory
whenever `internal/contract/gen` or `internal/store` are modified.
The trigger was never met in ECOS-F:5. Discovery/query behavioural
work could plausibly touch store internals; the rule must be carried
into any ECOS-F:6 commission as a design-input obligation, as it was
in every ECOS-F:5 commission. Non-blocking.

### R-8 — Draft charter status — OBSERVATION

The candidate charter is DRAFT and NOT APPROVED and may be amended or
replaced entirely at charter evaluation (its own status note; the
programme's prior two tranches both amended or redrafted their
candidate charters). ECOS-F:7 also holds M-3 as an entry dependency;
successor selection is the Authority's alone. Nothing in this review
presumes the draft's content survives. Non-blocking.

## Blockers

```text
NONE. No Blocker-classified item was identified. Every risk above is
either a charter-evaluation work item with a recorded evidence trail
(R-1..R-4) or a carried standing obligation (R-5..R-8).
```

## Dependencies Summary

```text
D-1  Invocation-surface authorisation (SI-1 / R-2) — needed before
     runtime consumption design.
D-2  Enumeration boundary decision (R-1) — needed for B-9 scope
     definition.
D-3  M-4/CP-3 binding (R-3) — needed before opening.
D-4  Successor-selection decision (R-8) — the Authority's; this
     review informs it for ECOS-F:6 only.
D-5  Gate disposition plan (R-5) — Authority scheduling; latest
     recorded window is ECOS-F:6 execution.
D-6  SD-1/R-1 and DI-4 carriage (R-6, R-7) — standing obligations for
     any ECOS-F:6 commission.
```

## Determination

```text
RR-7 Risks & Dependencies — IDENTIFIED AND CLASSIFIED
  0 Blockers; 4 Material Risks (R-1..R-4, each a charter-evaluation
  work item); 4 Observations (R-5..R-8, standing obligations and
  status notes). No scope invented; no disposition taken.
```

## End Of D-7
