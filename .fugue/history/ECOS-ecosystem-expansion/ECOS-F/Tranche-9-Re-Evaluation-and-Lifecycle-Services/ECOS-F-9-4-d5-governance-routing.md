# ECOS-F:9:4 — D-5: Governance Routing Integration

> Deliverable of ECOS-F:9:4 (commission §4 D-5). Executor: Fugue agent ·
> Date: 2026-11-27. Commission objectives served: §3 (AC-9-4-5, AC-9-4-11,
> AC-9-4-12; REQ-9-04 and REQ-9-05 demonstrably enforced).
>
> **Status: REALISATION CANDIDATE** — executable, committed, gated; not
> ratified.

## 0. Position in the estate

D-5 realises the governance routing of :9:2-D-3 and the zero-grant
architecture of REQ-9-05 (the authoritative specification realisation
of SR-1): every outcome is routed to the certified governance path as
descriptive data, and no outcome grants, determines, authorises or
enacts anything.

## 1. The routing payload (REQ-9-04; INV-9-5)

Every outcome record carries a `Governance Routing Record` — a
data-only payload with:

- `destination` — `certified-governance-path` (the certified governance
  path destination; every payload names it, no outcome is emitted
  without routing data),
- `grants: false`, `executes: false`, `executed: false` — top-level
  posture keys,
- `kind` — the routing kind for the outcome class,
- `proposal` / `routing` — the descriptive content generated for
  governance consumption (targeted record, successor, review surface,
  condition, or outcome carriage; the routing act descriptor).

Routing kinds: `proposal` (RO-1), `record` (RO-2/RO-3),
`lifecycle-review` (RO-4), `failure-report` (RO-5). Payload keys are
deliberately clean of the trust/machinery marker vocabulary (the scans
are key-based; the payload keys never collide).

## 2. Routing content per outcome

| Outcome | proposal content | routing act |
|---|---|---|
| RO-1 | `targeted` (the trigger), `successor`, `rationale` | governance review of the detected successor |
| RO-2/RO-3 | `outcome` (the class) | governance consumption of the re-evaluation record |
| RO-4 | `review` (the scope review element verbatim), `rationale` | governance review of the review-due surface |
| RO-5 | `condition` (the rationale), `code` (the deficiency code) | governance review of the fail-closed condition |

## 3. Zero grant paths (REQ-9-05; SR-1; INV-9-6)

The generator never executes governance, never mutates governance
state and never enacts reconsideration (INV-9-5, INV-9-6; reconsideration
remains exclusively a governance act — AUTHORITY-ECOS-F-9-2-REVIEW-01
AD-8). Structural guarantees:

- **No grant path exists** — no field, outcome, output or method of the
  class grants, determines, authorises, enacts reconsideration or
  mutates governance, determination, lifecycle or authority state; the
  class generates routing data only.
- **No reconsideration path exists** — no RE-EVALUATE output directly
  enacts reconsideration; the lineage Assessment-Never-Grants →
  Re-Evaluation-Never-Grants → Governance-Determines is preserved
  structurally.
- **No authority mutation path exists** — the FB-GOVERNANCE-RECORDS
  enumeration is unchanged by evaluation (T-GOLD-3, T-INT-3: zero
  governance records persisted across evaluation, duplicate evaluation
  and refusal runs).

## 4. Verification anchors

- **T-GOLD-3** — the governance-safety corpus: the zero-grant evidence
  builder (EV-9-X-4) verifies the closed outcome space and the
  certified destination for every executed outcome and reports 0 grant
  paths, 0 reconsideration paths, 0 authority mutation paths; the
  routing record's `grants`/`executes`/`executed` are all false; the FB
  enumeration is unchanged across a duplicate evaluation.
- **T-INT-3** — the governance-routing corpus: proposal generation
  (RO-1), lifecycle-review generation (RO-4) and record consumption
  generation — all without governance execution; zero governance
  records persisted.
- **T-DARK-4** — the SR-1 violation posture: attempted grant-shaped
  behaviour is refused; the zero-grant evidence is produced from
  executed behaviour only.

## 5. Finding

**F-9-4-D5-1.** Governance routing is fully integrated and REQ-9-05 is
demonstrably enforced: every outcome carries routing data naming the
certified governance path, the engine executes no governance act, and
the zero-grant posture is witnessed from executable behaviour
(AC-9-4-5, AC-9-4-11, AC-9-4-12).
