# ECOS-F:9:0 — D-4: Boundary Review (Explicit Exclusions and Separation Requirements)

> Deliverable of ECOS-F:9:0 (commission §5 D-4; review only). Executor:
> Fugue agent · Date: 2026-11-27. Commission objective served: Q5, Q6
> (AC-9-0-6, AC-9-0-7).

## 1. Explicit exclusions

| # | Exclusion | Destination | Basis (locator) |
|---|---|---|---|
| EX-9-1 | Distributed runtime machinery; distributed discovery execution; federation runtime; mesh propagation | Future Distributed Runtime Programme | SI-1 (TRANCHE-REFORMULATION-01 §3.2 L79–81, L91–92); DA-FC-03/04; commission §6 ("Create distributed runtime machinery") |
| EX-9-2 | Platform surfaces (auth, secrets, operational exposure surfaces) | ECOS-F:10 | EX-3 (F:8 opening determination L210–246); BRIEF Track 2 F:10 watch item (L257) |
| EX-9-3 | Advanced repository operations | ECOS-F:11 | EX-4 (same locator) |
| EX-9-4 | Provider onboarding | ECOS-G | BC-5 lineage (F:8 session log §2); reformulation §3.1 |
| EX-9-5 | Registry Architecture modification; ADR amendment; D-CON amendment | Prohibited — Authority only | Commission §6; GC-1..GC-14 lineage; corpus ADR-0151..0159 + D-CON-1/2/3 frozen |
| EX-9-6 | Paused-capability opening | Prohibited — A1 required | Commission §6; thirteen pauses UNLIFTED (F:8 closure §7) |
| EX-9-7 | Trust persistence, trust propagation, scheduler-driven trust decisions, runtime-level trust caching | Prohibited | ECOS-CON-TRUST-01 lineage; :8:V-01 RF-4; reformulation §3.2 L89–92 |
| EX-9-8 | Understanding redefinition; Engram construction or governance by re-evaluation | Prohibited | Understanding Boundary Clause (F:8); B-1..B-5 canonical (AUTHORITY-RC-8-6-1-DISPOSITION-01); commission §2 ("shall not implement runtime capability") |
| EX-9-9 | Acceptance of FCQR-8-03 as scope | Prohibited — forward question only | FCQR-8-ECOS-F-8-FORWARDING.md L46–52 |

## 2. Separation requirements (derived from accepted doctrine)

These are **boundary requirements derived from prior recorded positions**
— proposed as candidate tranche obligations, ratifiable by Authority; no
new doctrine is created by this review.

- **SR-1 Re-evaluation never grants.** Extends the certified "Assessment
  Never Grants" doctrine (Tranche-7 closure record L115–117): RE-EVALUATE
  produces re-evaluation inputs and proposals; elevation, status change
  and determination remain sole authority acts of governance. Zero grant
  paths through any lifecycle surface (mirrors CP4-C4 discipline).
- **SR-2 Lifecycle surfaces traverse the certified path.** Stimulus,
  scheduling and projections consume the demonstrated governed execution
  path (reformulation §3.2 L77–79) — they do not rebuild persistence,
  admission or determination machinery.
- **SR-3 Trust is use-time only.** Every scheduling/triggering decision
  consumes trust at use time (Layer-B posture); no verdict is cached,
  persisted or propagated by any lifecycle mechanism (EX-9-7).
- **SR-4 Provenance monotonicity survives lifecycle events.** All
  lifecycle-produced records carry provenance under CR-5
  AppendOnlyLineage monotonicity (:8:9 RF-3); lifecycle events append,
  never rewrite.
- **SR-5 Boundary identifiers are canonical.** Any Engram-adjacent
  interaction in lifecycle design references B-1..B-5 (never DP-6-5 rows)
  per AUTHORITY-RC-8-6-1-DISPOSITION-01 CD-2.
- **SR-6 Single-node posture stands.** No F:9 surface assumes or creates
  distribution (SI-1); distributed designs route to the future programme.
- **SR-7 Doctrine contact discipline.** Boundary-approaching lifecycle
  proposals route to the Authority under D-CON-1 CR-3 and pause affected
  work; no automatic resolution (F:8 DECOR §3 posture, carried).

## 3. Q6 — active scope-aggregation risks

- **R-AGG-1 (BRIEF watch item, verbatim at L218–224):** "Risk of scope
  aggregation is high. Runtime concerns naturally attract adjacent
  responsibilities. Acceptance boundaries should therefore be explicit."
  F:9 "may become one of the largest implementation concentrations
  remaining in ECOS-F" (L216). **Mitigation:** SR-1..SR-7 + EX-9-1..9-9
  form the explicit acceptance-boundary set; D-6 recommends recording
  them as a tranche deliverable before realisation work units open.
- **R-AGG-2 (platform/operations drift):** runtime work naturally adjoins
  F:10 platform surfaces (auth/secrets — BRIEF L257 watch item) and F:11
  repository operations. **Mitigation:** EX-9-2/EX-9-3; FM-M2
  work-unit-by-work-unit commissioning.
- **R-AGG-3 (Understanding gravity):** lifecycle machinery touching
  Understanding state could drift into Engram construction/governance.
  **Mitigation:** EX-9-8; SR-5; B-1..B-5 and the Understanding Boundary
  Clause govern all interactions.
- **R-AGG-4 (distribution gravity):** scheduling/stimulus designs
  naturally suggest distribution. **Mitigation:** EX-9-1; SR-6.

## 4. Finding

**F-9-0-D4-1.** The exclusion set and separation requirements cover every
adjacent-responsibility attractor named by the commission (§5 D-4: runtime
expansion, scope aggregation, distributed execution, provider ownership)
and by the BRIEF watch item. No accepted determination is reopened by this
review; the boundary set is a candidate record awaiting Authority
ratification.

*End of D-4.*
