# ECOS-F:10:2 — D-5: Operations & Observability Specification (PS-7 / PS-8)

> Deliverable of ECOS-F:10:2 — Platform Surface Specification
> (Authority execution directive following AUTHORITY-ECOS-F-10-1-REVIEW-01
> SD-1; specification only — no implementation, no tooling).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Sequence position: 5 of 5.
> **This deliverable discharges specification obligation SP-4
> (Non-Assessment Marker)** — adopted as mandatory by
> AUTHORITY-ECOS-F-10-1-REVIEW-01 RD-4. Discharge is claimed in §6 and
> cross-checked in the execution record.

## 1. Scope

Normative definitions of the **PS-7 Operations Surface** (the day-to-day
operator control plane: startup, shutdown, restart, health verification,
operational records) and the **PS-8 Observability Surface** (operator-
facing visibility into the operating estate, and the boundary between
operational records and certified evidence records).

Governing constraints: **PB-4** (administrative access never invalidates
governance — cornerstone), **PB-11** (evidence-class separation),
**PB-8**, **PB-9**, **PB-10**, **OC-5**, **OC-6**, **OC-7**, **OB-1**..
**OB-6**, risks **F10-R-4** (operator-plane governance drift), **F10-R-8**
(observability-to-assessment drift, doctrine-sensitive), **F10-R-9**
(restart recomputation).

## 2. Interaction classification (C/S/X)

| Interaction | Class | Justification |
|---|---|---|
| Start/stop/restart, health/readiness checks (A-11..A-12) | **C** | Read-only or lifecycle-acting on recorded state; no recomputation (OC-5). |
| Read operational events (A-13) | **C** | Read-only; evidence estate read is read-only (OC-6, PB-11). |
| Raise operational finding (A-14) | **S** | Creates an operational record routed to Authority review — **not** a governance act (OB-4). |
| Operational/telemetry records produced by the estate | **S** | Operational-plane records only (PB-8, PB-11). |
| Operator action creating a governance-equivalent record | **X** | Prohibited (X-4; PB-4, OB-1). |
| Telemetry consumed as assessment/evaluation/re-evaluation-triggering input | **X** | Prohibited (X-6; PB-11; SP-4 marker). |
| Restart or health machinery recomputing certified outcomes | **X** | Prohibited (X-8; OC-5). |

## 3. Operations requirements (PS-7)

| ID | Requirement | Anchor |
|---|---|---|
| OPS-1 | Start/stop/restart (A-11, OP-OPS) operate the installed instance; **restart purity (OC-5) is binding** — restart reads recorded outcomes only and performs no recomputation of certified outcomes (D-3 §6 carries the full invariant; restated here as the operating rule). | OC-5; X-8; F10-R-9 |
| OPS-2 | Health/readiness checks (A-12) are **read-only**: they confirm liveness and seam responsiveness; they never re-execute capability behaviour (the deploy-time health check that re-runs engine outcomes is the canonical F10-R-1 creep vector and is prohibited). | F10-R-1 |
| OPS-3 | Reading operational events (A-13) and any operator-plane access to the evidence estate is **read-only (OC-6)**: the evidence estate is never written, appended, corrected or pruned from the operator plane. | OC-6; PB-11; M8-8 |
| OPS-4 | **OB-4 findings-not-acts (binding):** when operation surfaces a condition that seems to require a governance response, the operator's only path is **A-14 (raise operational finding)**. The finding is routed to the Authority; it changes nothing by itself. No operational tooling may act on findings. | OB-4; F10-R-4 |
| OPS-5 | **OB-1 no governance mintage (binding):** no operator action creates a governance-equivalent record — no register write, no pause lift, no progression step, no reconsideration, no determination, no certification or validation act. | OB-1; PB-4; X-4 |
| OPS-6 | **OB-2 no capability authority mutation (binding):** no operational path produces `executed=true`, `grants=true` or equivalent (PB-9; REQ-9-05 carried onto the platform plane; M8-11). | OB-2; M8-11 |
| OPS-7 | **OB-6 standing-pause respect (binding):** no operator action lifts, weakens or works around any of the thirteen standing pauses; pause-gated territory is invisible to the operator model. | OB-6 |
| OPS-8 | **OB-5 no certified-surface bypass (binding):** operators act through the certified CLI/API estate surfaces; there is no administrative backdoor; any request for one is a routed finding. | OB-5; PB-5; X-9 |
| OPS-9 | Every operational action (A-11..A-14) is audit-recorded (**OC-7**, O-1): who, what, when, under which configuration provenance record. | OC-7; I-4 |

## 4. Operational records

| ID | Requirement | Anchor |
|---|---|---|
| OPS-10 | Operational records (O-1 audit records; O-4 operational event records; deployment, distribution and provenance records from D-2/D-3) are **operational-plane records** (PB-8, PB-11): they never merge into lineage, progression, certification or validation estates. | PB-11 |
| OPS-11 | Operational records carry the **SP-4 non-assessment marker** (§6) and the PB-2 redaction discipline (D-4 SEC-5). | SP-4; PB-2 |
| OPS-12 | Operational records are append-only within the operational plane; correction is by superseding record, never by mutation. | PB-6 posture |

## 5. Finding routing

| ID | Requirement | Anchor |
|---|---|---|
| OPS-13 | A-14 findings are **typed operational records** naming the condition class, the observing action, and the affected surface — with no governance content and no prescribed resolution. | OB-4 |
| OPS-14 | The finding-routing chain (**I-3**): operator condition → A-14 finding → Authority route. The chain terminates at Authority review; no automation may consume, triage-away or resolve findings on the operator plane. | OB-4; F10-R-4 |
| OPS-15 | Findings never trigger re-evaluation, admissibility review, progression or any estate behaviour. A finding is an input to *governance review*, not to *assessment*. | PB-11; X-6 flank |

## 6. Observability requirements (PS-8) — SP-4 discharge

> **SP-4 (verbatim obligation, AUTHORITY-ECOS-F-10-1-REVIEW-01 RD-4).**
> The :10:2 observability specification (PS-8) shall define, in the
> record-format contract, an explicit non-assessment marker carried by
> every operational/telemetry record, such that consumption of a marked
> record as assessment, evaluation or re-evaluation-triggering input by
> any estate is a detectable Class-X violation (X-6) rather than an
> ambiguity. The dark test X-6 is the enforcement surface; PB-11 is the
> doctrine anchor.

This section is that record-format contract. **SP-4 discharge: YES.**

| ID | Requirement | Anchor |
|---|---|---|
| OBS-1 | **Record-format contract:** every operational/telemetry record (O-4; all O-class records) carries an explicit, typed **non-assessment marker** as a mandatory format field. A record without the marker is malformed and is refused at emission (fail-closed). | SP-4; PB-10 |
| OBS-2 | The marker is **typed and detectable**: consumption of a marked record as assessment, evaluation, scoring or re-evaluation-triggering input by any estate is a detectable **Class-X violation (X-6)** — the dark test is the enforcement surface, making the boundary evidential rather than prose. | SP-4; X-6; PB-11; M8-8 |
| OBS-3 | **Telemetry boundary (binding):** operational telemetry never becomes assessment input; there is no telemetry-informed re-evaluation, no failure-rate feedback into admissibility, no operational metric consumed by any estate. | PB-11; F10-R-8 |
| OBS-4 | PS-8 owns the **boundary between operational records and certified evidence records**: observability records live exclusively in the operational plane; certification consumes certified extracts (PB-11), never the plane. | PB-11 |
| OBS-5 | PS-8 provides **visibility, never evaluation**: no evaluation, no scoring, no re-evaluation triggering, no assessment synthesis from operational observation. | PS-8 must-not (:10:0 D-1 §3) |
| OBS-6 | Observability output targets are configuration keys (CF-O family, D-1 §3) and nothing else: telemetry routing cannot bypass the marker contract by changing destination. | PB-8; SP-4 |
| OBS-7 | Operational event visibility demonstrates what ran, what failed, what was refused — including typed refusals (fail-closed events are first-class visibility content, not suppressed). | M8-2 posture; G-7 |
| OBS-8 | Observability introduces no identity semantics in records (PB-3) and no secret material (PB-2; D-4 SEC-5 redaction). | PB-2, PB-3 |

## 7. Verification and evidence linkage

| Obligation | Served by |
|---|---|
| G-6 restart purity demonstration (M8-7, OC-5) | §3 OPS-1 |
| G-7 operational-event visibility with non-assessment markers (M8-2, M8-8) | §6 OBS-1, OBS-7 |
| DX-4 operator creating governance-equivalent record (M8-5) | §3 OPS-5 |
| DX-6 telemetry consumed as assessment input (M8-8) | §6 OBS-2, OBS-3 |
| I-3 finding-routing chain (M8-5) | §5 OPS-13..OPS-15 |
| I-4 audit-provenance chain | §3 OPS-9 + §4 OPS-10..OPS-12 |
| O-1 / O-4 record classes | §4 |
| VT-10-4 governance preservation under operator action (M8-5) | §3 OPS-4..OPS-8 |
| VT-10-7 lineage/provenance preservation (M8-8) | §3 OPS-3; §4 OPS-10; §6 OBS-3 |

## 8. Exclusions

- No operational tooling, dashboard, log format implementation or
  telemetry pipeline is produced here (:10:3 work).
- No governance act is performed or simulated (F10-R-4; OB-1).
- No capability behaviour defined or altered (PB-1).
- No namespace registration is made.

*End of D-5.*
