# ECOS-F:10:3 — D-5 Operations & Observability Realisation (PS-7/PS-8)

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:3 · Deliverable: D-5
Executor: Fugue · Status: REALISED · Verified (build, vet, uncached tests, REGENERATION GATE PASS)

## 1. Scope

Realises the ratified Operations & Observability Specification (ECOS-F-10-2-d5) — surfaces PS-7 and PS-8, requirements OPS-1..OPS-15 and OBS-1..OBS-8 — in `lattice/internal/platform/operations.go`. This deliverable discharges specification obligation **SP-4 (Non-Assessment Marker)** as a record-format contract: every operational/telemetry record carries an explicit typed non-assessment marker as a mandatory format field; a record without the marker is malformed and refused at emission; consumption of a marked record as assessment input is a detectable Class-X violation. Cornerstone PB-4 (administrative access never invalidates governance) governs the surface.

## 2. Operations Realisation Map (PS-7)

| Requirement | Realised by | Posture |
|---|---|---|
| OPS-1 | `OperationalPlane` — the append-only operational record plane: audit records, operational events and findings accumulate; correction is by superseding record, never by mutation | record plane |
| OPS-2 | `OperationalPlane.HealthCheck` (A-12) — read-only liveness and seam responsiveness; never re-executes capability behaviour (F10-R-1 creep vector prohibited; DEP-8/X-8 invariant) | read-only |
| OPS-3 | `OperationalPlane` — no write path into any certified estate (OC-6/OB-1); configuration evidence-visibility is absent-by-default and never broadened (`estate.evidence.read.path` absence sentinel) | plane-bounded |
| OPS-4 | `OperationalPlane.RaiseFinding` (A-14, OP-OPS gated) + `FacetSplitFinding` — the only path when operation surfaces a condition requiring a governance response is a finding routed to Authority review (OB-4) | Authority-routed |
| OPS-5 | structurally enforced — no operator action creates a governance-equivalent record (OB-1); verified reflectively by `TestNoGovernanceMintage` | structural |
| OPS-6 | structurally enforced — no operational path produces an authority mutation (OB-2; PB-9/M8-11); verified reflectively by `TestZeroGrantStructural` | structural |
| OPS-7 | structurally enforced — standing-pause territory is invisible to the operator model (OB-6) | pause-invisible |
| OPS-8 | structurally enforced — no administrative backdoor (OB-5; PB-5/X-9) | no bypass |
| OPS-9 | `AppendAudit`/`AuditRecord` (O-1 class, OC-7) — who (authenticated role, not an identity — PB-3), what, when, under which configuration provenance record | audit records |
| OPS-10 | `AuditRecord`/`OperationalEvent`/`Finding` — all operational-plane (PB-8, PB-11); never merge into lineage, progression, certification or validation estates | separation |
| OPS-11 | `NonAssessmentMarker` mandatory on every record (SP-4) | marker contract |
| OPS-12 | `OperationalPlane` append-only posture — audit, events and findings accumulate; supersession not mutation | append-only |
| OPS-13 | `Finding` (A-14) — typed record naming condition class, observing action, affected surface; no governance content, no prescribed resolution | finding record |
| OPS-14 | structurally absent — no finding-resolution path on the plane; the routing chain (I-3) terminates at Authority review; no automation may consume, triage-away or resolve findings | no resolution path |
| OPS-15 | structurally enforced — findings never trigger re-evaluation, admissibility review, progression or any estate behaviour (X-6 flank); a finding is input to governance review, not to assessment (PB-11) | non-trigger |

## 3. Observability Realisation Map (PS-8)

| Requirement | Realised by | Posture |
|---|---|---|
| OBS-1 | `NonAssessmentMarker` = `"NON-ASSESSMENT:PB-11/X-6-OPERATIONAL-PLANE"` — typed, detectable, mandatory on every operational/telemetry record; `AppendAudit`/`EmitEvent`/`AppendFinding` refuse a markerless record at emission (`ClassMarkerAbsent`; fail-closed; PB-10) | SP-4 discharged |
| OBS-2 | marker constant + `EventString`/`AuditString` renderings — consumption of a marked record as assessment, evaluation or re-evaluation-triggering input is detectable rather than ambiguous (X-6; SP-4 verbatim obligation, AUTHORITY-ECOS-F-10-1-REVIEW-01 RD-4) | detectability |
| OBS-3 | record classes — audit (O-1), operational event (O-4), finding: three typed observability record classes with sealed formats | typed classes |
| OBS-4 | `OperationalPlane` boundary — records live exclusively in the plane; certification consumes certified extracts, never this plane (PB-11) | evidence boundary |
| OBS-5 | `OperationalPlane.ReadEvents` (A-13, OP-OPS gated) — operational visibility is authenticated and read-only | gated read |
| OBS-6 | refusal events — every typed refusal across all surfaces is emitted as an operational event; fail-closed outcomes are first-class visibility content | refusal visibility |
| OBS-7 | `EmitEvent` — what ran, what failed, what was refused, including typed refusals | event content |
| OBS-8 | structurally absent — no telemetry field can carry pause territory, governance content or assessment semantics (OB-6; PB-11) | non-scope structural |

## 4. Verification Evidence

- `TestNonAssessmentMarkerContract` — SP-4/OBS-1/OBS-2: a record lacking the marker is refused at emission with `ClassMarkerAbsent`; every realised record class renders the marker; marked consumption is detectable.
- `TestFindingsRouteToAuthorityOnly` — OPS-4/OB-4, OPS-13..OPS-15: findings append and expose to Authority review only; no resolution path exists; finding records carry no governance content and trigger nothing.
- `TestNoGovernanceMintage` — OPS-5/OB-1, PB-4: reflective scan confirms no governance-shaped methods exist on `OperationalPlane`/`Instance`.
- `TestZeroGrantStructural` — OPS-6/OB-2, PB-9/M8-11: reflective scan confirms no grant-shaped boolean fields exist across all platform types.
- Health-check posture exercised within the deployment chain corpus (OPS-2; A-12 read-only).
- All pass under uncached `go test ./...`; REGENERATION GATE PASS.

## 5. Boundary Preservation

The plane is the boundary PS-8 owns between operational records and certified evidence records (OBS-4/PB-11). Every record carries the SP-4 marker (OBS-1/OBS-2). No operator action, finding, event or audit record can mutate governance, capability, evidence, lineage or progression state (OPS-3..OPS-8, OPS-14, OPS-15; PB-4, PB-8, PB-9, PB-11).
