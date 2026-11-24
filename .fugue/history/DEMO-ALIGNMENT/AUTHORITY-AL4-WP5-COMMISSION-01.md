# COMMISSIONING ACT
## AL4-WP-5-COMMISSION-01
### Performance Evidence Surface

**Programme:** DEMO-ALIGNMENT

**Tranche:** DEMO-AL:4 Capability Alignment

**Work Package:** AL4-WP-5

**Authority Basis:**
- AD-P7-WP7-REVIEW-01 R-5
- AD-AL4-WP2-REVIEW-01
- AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01
- DA-P1 Truthfulness

**Status:** COMMISSIONED

---

# 1. Purpose

AL4-WP-5 exists to recover a truthful performance capability.

Performance shall be derived from evidence.

Performance shall not be derived from simulation.

Performance shall not be derived from mocked metrics.

The purpose is to establish an inspectable evidence-based performance
surface suitable for demonstration.

---

# 2. Authority Direction

The assessment chain already established:

```text
Telemetry
    ✓

Fabric
    ✓

Provenance
    ✓
```

Performance recovery shall build on those surfaces.

No new synthetic metric source is authorised.

---

# 3. Authoritative Inputs

Authorised:

- runtime observability records;
- execution evidence;
- trace artefacts;
- persisted runtime records;
- real execution activity;
- registry convergence state;
- telemetry summaries.

Not authorised:

- simulator metrics;
- caller-submitted metrics;
- archived mesh performance endpoints;
- mock performance results;
- fabricated latency values;
- fabricated throughput values.

---

# 4. Work Streams

## WP5-A
Performance Source Inventory

Identify all runtime-derived performance evidence sources.

Output:

```text
AL4-WP5-INVENTORY.md
```

---

## WP5-B
Performance Model

Define:

- metric origin;
- derivation method;
- unknown-state behaviour;
- evidence chain.

Output:

```text
AL4-WP5-DESIGN.md
```

---

## WP5-C
Performance Surface

Implement governed read-only presentation.

---

## WP5-D
Evidence Validation

Demonstrate traceability:

```text
Metric
    ↓
Evidence
    ↓
Runtime Source
```

---

# 5. Acceptance Criteria

## AL4-PERF-AC-1

All displayed metrics derive from runtime evidence.

## AL4-PERF-AC-2

No simulator metrics are present.

## AL4-PERF-AC-3

No mocked data is presented.

## AL4-PERF-AC-4

Unknown remains available.

## AL4-PERF-AC-5

Every metric is traceable.

## AL4-PERF-AC-6

Route is READ-governed.

## AL4-PERF-AC-7

WS-1, WS-3, P6, DPI and AL4 invariants continue to pass.

## AL4-PERF-AC-8

Performance claims do not exceed evidence.

---

# 6. Housekeeping Track

A parallel housekeeping stream is authorised.

This stream exists solely to remove known residuals.

No new capability may be introduced.

---

## HK-1
Distributed Routing Residual

Review:

```text
chorais/runtime/distributed_routing_endpoints.py
```

Expected outcome:

- retire; or
- archive;

with provenance preserved.

No recovery authorised.

---

## HK-2
Dormant Stability Surfaces

Review:

```text
presence/src/routes/stability/*
```

Expected outcome:

- remove;
- archive;
- route to future recovery;

as appropriate.

No synthetic backend authorised.

---

## HK-3
Residual Inventory

Produce a reconciled list of remaining deferred capability surfaces.

---

# 7. Deliverables

```text
AL4-WP5-INVENTORY.md
AL4-WP5-DESIGN.md
AL4-WP5-EVIDENCE.md
AL4-WP5-ACCEPTANCE.md
AL4-WP5-COMPLETION.md

AL4-HOUSEKEEPING.md
```

---

# 8. FM-M7 Completion

If:

AL4-PERF-AC-1 through AC-8 pass,

and

housekeeping recommendations are dispositioned,

and

no exception trigger fires,

then:

```text
AL4-WP-5 = COMPLETE
```

may be recorded under delegated authority.

---

**DETERMINATION:** COMMISSIONED

**WORK PACKAGE:** OPEN

**PARALLEL TRACK:** AUTHORISED

**NEXT AUTHORITY EVENT:**
AL4-WP-5 Completion Bundle

---
END OF ACT
