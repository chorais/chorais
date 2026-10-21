# Tranche Closure Input Contract

Version: 1.0

## Purpose

This contract defines the minimum evidentiary package required for tranche closure.

Closure is the final governance interpretation activity.

Closure does not determine:

- what was implemented
- what was validated
- what was reconciled
- what was ratified

Those determinations must already exist.

Closure determines:

- what the tranche meant
- what changed
- what remains
- what future work inherits
- what historical record shall persist

Closure consumes evidence.

Closure does not create substitute evidence.

---

# Fundamental Rule

A tranche may only close when the complete history of:

- intent
- authority
- execution
- reconciliation
- ratification
- capability outcome

can be reconstructed from recorded evidence.

If any category cannot be reconstructed from evidence then closure is blocked.

No assumption may substitute for missing evidence.

---

# Required Inputs

Inputs are mandatory unless explicitly classified OPTIONAL.

The absence of a mandatory input blocks closure.

---

# Tier 1 — Authority Record

Required.

Closure must be able to determine:

- who authorised the tranche
- what authority existed
- what authority did not exist
- which pauses were lifted
- which pauses remained in force

Required records:

- active-tranche.md
- tranche-open-report.md
- DECOR.md
- session-log.md

Closure question:

"What authority enabled this tranche to exist?"

---

# Tier 2 — Intent Record

Required.

Closure must be able to determine:

- why the tranche was opened
- what concerns motivated it
- what outcomes were expected
- what success looked like

Required records:

- initial-decor.md
- tranche-decor.md
- DECOR.md
- charter references

Closure question:

"What problem was this tranche intended to solve?"

---

# Tier 3 — Lifecycle Record

Required.

Closure must be able to reconstruct the lifecycle.

Required records:

- work-unit records
- process reports
- session-log.md

Closure question:

"What actually happened?"

---

# Tier 4 — Outcome Record

Required.

Closure must be able to determine:

- what was delivered
- what was validated
- what was not delivered
- what was intentionally excluded

Required records:

- work-unit records
- validation corpus
- contractual deliverables
- programme records

Closure question:

"What changed?"

---

# Tier 5 — Reconciliation Record

Required.

Required records:

- reconciliation-report.md

Closure question:

"What conclusions survived reconciliation?"

Closure must never independently re-run reconciliation.

Closure consumes reconciliation findings as evidence.

---

# Tier 6 — Ratification Record

Required.

Required records:

- ratification-record.md

Closure question:

"What reconciliation findings were accepted by authority?"

Closure must never independently re-ratify.

---

# Tier 7 — Capability Record

Required.

Required records:

- BATCH_N_CAPABILITY_ASSESSMENT.md
  or equivalent tranche capability assessment

Closure question:

"What capability existed after the tranche that did not exist before?"

This record is mandatory.

Closure is prohibited when capability outcome remains unknown.

---

# Tier 8 — State Record

Required.

These artefacts are operational history and must be preserved.

Required records:

- startup-report.md
- initial-decor.md
- active-tranche.md
- tranche-decor.md
- tranche-map.md
- tranche-open-report.md
- tranche-reconcile-report.md

Closure consumes these records as state evidence.

Closure must preserve them.

Closure must never overwrite them.

Closure must never reinterpret them as errors simply because later evidence differs.

State records represent:

"What Fugue believed at the time."

That historical position is evidence.

---

# Tier 9 — Programme Record

Required.

Closure must be able to reconstruct the entire tranche from programme history.

Required records:

- session-log.md
- DECOR.md
- work-unit records
- process reports
- reconciliation-report.md
- ratification-record.md
- capability-assessment.md
- closure-record.md (generated during closure)

Closure question:

"Can the tranche be understood without consulting working state?"

---

# Required Closure Questions

Closure must answer every question below.

Failure to answer a question blocks closure.

## Intent

Why did this tranche exist?

## Authority

What authority made it possible?

## Execution

What work was performed?

## Validation

What evidence supports the work?

## Reconciliation

What findings survived reconciliation?

## Ratification

What findings were accepted?

## Capability

What capability changed?

## Strategic Outcome

Did the tranche advance the programme?

## Deferred Work

What remains intentionally incomplete?

## Future Work

What should successor tranches inherit?

---

# Capability Truth Rules

Closure must distinguish between:

## Planned

Capability described but not implemented.

## Implemented

Capability exists but has not been demonstrated.

## Demonstrated

Capability shown through evidence.

## Operational

Capability functions under real execution paths.

## Production Proven

Capability validated against production-facing execution.

Capabilities may not be silently promoted between categories.

Every capability claim must identify its category.

---

# Historical Preservation Rules

Closure must preserve:

- programme history
- state history
- authority history
- capability history

Raw evidence is never replaced by summary.

Summaries are interpretations.

Evidence remains authoritative.

---

# Closure Readiness Conditions

Closure may proceed only when:

- tranche is reconciled
- tranche is ratified
- capability assessment exists
- all mandatory inputs exist
- all closure questions can be answered
- successor inputs can be identified
- state evidence can be preserved

Otherwise:

CLOSURE BLOCKED

must be recorded.

---

# Closure Output Obligations

Closure must produce:

- closure-record.md
- successor-inputs.md
- state evidence archive

Closure must update:

- active-tranche.md
- tranche-map.md

Closure must preserve:

- all state artefacts
- all programme artefacts

Closure must never:

- modify reconciliation findings
- modify ratification findings
- promote methodology findings
- rewrite historical records
- infer missing evidence
- create implementation work

---

# Closure Success Definition

A tranche is ready for closure when an independent future reader can answer:

- Why was this tranche opened?
- What authority governed it?
- What work occurred?
- What capability changed?
- What capability did not change?
- What remains for future tranches?
- Why did those outcomes occur?

using only preserved evidence and closure outputs.

If that understanding cannot be achieved, closure is incomplete.
