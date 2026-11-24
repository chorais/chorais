# AL3-WP3 — Stream D: MeshPropagation Disposition

**Work Package:** AL3-WP-3 Capability Completion
**Stream:** D — MeshPropagation Disposition
**Authority Basis:** AD-AL3-SCCD-01 §6 Stream D
**Controls Applied:** DA-P1 Truthfulness; AL3-P6 (no deletion); AL3-P12 (capability ledger); AL3-P14 (completion over retrenchment)

---

# 1. Subject

```text
sutarti/mesh/clustering.py
```

Classes:

```text
MeshMembershipEvent   (L30)
PropagationVector     (L41)
MeshMembership        (L53)
MeshPropagation       (L158)
MeshSynchronizer      (L373)
```

Module size: 421 lines. Package `sutarti/mesh/__init__.py` exports nothing.

Note: this disposition concerns the `sutarti.mesh.clustering.MeshPropagation` estate only.
The separate, live `chorais/execution/mesh_propagation.py::MeshPropagationTracker`
estate is a different component with active test coverage
(`tests/unit/test_hitl_3_batch_m_s5_retirement_integration.py:192-215`) and is
NOT part of this residual.

---

# 2. Evidence Gathered

## E-1 — Zero production consumers

A full-repository search for importers of `sutarti.mesh` / `mesh.clustering`:

```text
sutarti/            → no importer outside mesh/clustering.py itself
sutarti/runtime/    → no reference (core.py does not import clustering)
sutarti/web/        → no reference
chord/  chorais/    → no reference
archive/            → unrelated (archived chorais.simulator estate)
tests/              → single consumer: tests/unit/test_hitl_1_batch_d.py:32-34
```

`sutarti/runtime/core.py` contains no reference to `MeshMembership`,
`MeshPropagation` or `MeshSynchronizer` (verified by grep, zero hits).

## E-2 — The propagation pathway is an explicit stub

`sutarti/mesh/clustering.py:219-221`:

```python
# In real implementation, would send to peers via HTTP
# For now, just return status
```

`propagate_registry_update` (L186-227) returns:

```python
{"status": "propagated", "nodes_targeted": ..., "propagation_id": ...}
```

while sending nothing to any peer.

## E-3 — Capability already exists through a different, live pathway

Registry propagation and convergence are performed by the live distributed
registry estate:

```text
sutarti/registry/distributed.py        (content-hash convergence; WP-2 corrected at L126, L253, L275)
POST /api/registry/export|merge        (ROUTE_PERMISSIONS CONFIGURE; sutarti/web/authorisation.py:130-133)
GET  /api/registry/distributed         (READ; consumed by sutarti/cli/client.py:91)
```

The AL4-WP-2 assessment (AD-AL4-WP2-REVIEW-01 R-4) ratified:

```text
SutartiRuntime = Topology Authority
```

A competing mesh-propagation wiring would duplicate the governed registry
pathway and risk introducing a second topology authority (R-3 violation risk).

## E-4 — Historical context

The residual was recorded — deliberately not edited — during AL3-WP-2
(AL3-WP2-CAPABILITY-LEDGER.md), pending exactly this disposition.

---

# 3. Options Assessment

## Option WIRE — REJECTED (for this work package)

Wiring as-is would put a stub that reports `"status": "propagated"` into the
live path while sending nothing — fabricated propagation evidence, violating
DA-P1 and AL4-WP2 MP-6 (Unknown is preferred over invention).

Wiring properly requires a real peer transport (HTTP peer send, delivery
confirmation, conflict semantics) — new distributed execution capability.
That belongs to the future `sutarti.cluster` dedicated commission identified
in AD-AL4-WP2-REVIEW-01 R-7, not to a limited capability-completion package.

## Option ARCHIVE — REJECTED (for this work package)

Archive would require withdrawing the sole test consumer
(`tests/unit/test_hitl_1_batch_d.py` mesh classes) and producing a P7/P13
record for zero capability change.

Unlike the WP-2 archived estates (unmounted routes and dormant surfaces with
demonstration exposure), `MeshPropagation` is an inert library class never
imported by production code. It presents no route, no surface, no
demonstration risk, and no authorisation risk. Archiving adds churn without
removing any exposure.

## Option RETAIN — ADOPTED

Retain the estate in the active tree as a documented dormant design input.

---

# 4. Disposition

```text
DISPOSITION = RETAIN

Classification: DORMANT DESIGN INPUT
Status:         unwired; zero production consumers; zero exposure risk
Owner:          future sutarti.cluster dedicated commission (per R-7)
```

Rationale:

1. Truthfulness — wiring the stub would fabricate propagation evidence (E-2).
2. Authority — real transport completion is successor-scope distributed
   capability work (E-2, R-7), and unauthorised wiring risks competing with
   the ratified SutartiRuntime topology authority (E-3, R-3).
3. Proportionality — archiving an inert, unimported class yields no
   truthfulness, alignment or capability improvement (E-1).
4. Preservation — in-place retention keeps the design vocabulary (causality
   vectors, deterministic merge semantics, membership callbacks) discoverable
   at zero recovery cost for the future commission.

The existing duplicate-registry capability (E-3) remains the authoritative
propagation pathway.

---

# 5. Capability Ledger Entry (Stream D)

```text
Capability Before:  MeshPropagation estate dormant, unwired, unrecorded as a formal disposition
Capability After:   MeshPropagation estate dormant, unwired, formally dispositioned RETAIN with recorded rationale
Net Change:         UNCHANGED
```

No code was modified. No deletion occurred. No archive action required
AL3-P7/P13 processing (no archive performed).

---

# 6. Successor Note

If the future `sutarti.cluster` commission proceeds, `MeshPropagation` and
`MeshSynchronizer` (deterministic ordering, consistency verification) are
design inputs. The first wiring precondition is a real peer transport that
replaces the L219-221 stub — until then the estate must remain unwired.
