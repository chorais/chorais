# P7 Archive — Distributed Execution Concepts

**Archive basis:** AD-P7-WP7-REVIEW-01 Ruling R-2 and AD-P7-PHASE4-COMPOSITE-01 §2/§3
(Stage 4A: "Archive creation for planner concepts, scheduler concepts,
stability-envelope-propagation concepts").

**Provenance:** Copies taken from the DEMO-ALIGNMENT / DEMO-AL:1 P7 Phase 4
cutover (2026-11-24) immediately before retirement of the D1 distributed
execution estate. Original paths are recorded below; the retiring estate is
fully recoverable from git history (AD-P7-REVIEW-01 Condition 4 provenance
trail).

**Status of concepts:** Recognised by authority as having future
architectural value. They are ARCHIVED FOR FUTURE REFERENCE, not authorised
for recovery as-is. The distributed execution endpoint estate itself is NOT
authorised for recovery (R-2): it carried synthetic success reporting
(`executed_without_routing`), body-declared authority patterns, and
duplicate governance pathways. Any future recovery must derive authority
from authenticated session state, not caller-supplied declaration
(AD-P7-REVIEW-01 D-C finding).

## Contents

| Archived file | Original path |
|---|---|
| `chorais/routing/distributed_planner.py` | `chorais/routing/distributed_planner.py` (original removed from tree 2026-11-24, Stage 4A completion) |
| `chorais/routing/distributed_scheduler.py` | `chorais/routing/distributed_scheduler.py` (original removed from tree 2026-11-24, Stage 4A completion) |
| `chorais/runtime/distributed_planner.py` | `chorais/runtime/distributed_planner.py` (original removed from tree 2026-11-24, Stage 4A completion) |
| `chorais/runtime/distributed_scheduler.py` | `chorais/runtime/distributed_scheduler.py` (original removed from tree 2026-11-24, Stage 4A completion) |
| `chorais/distributed/stability_envelope_propagation.py` | `chorais/distributed/stability_envelope_propagation.py` (original retired with the D1 estate) |

## Coupled tests

The tests exercising these concepts were archived with their estate
(estate-coupled test rule) on 2026-11-24:

| Archived test | Original path |
|---|---|
| `tests/unit/runtime/test_routing_planner_x27.py` | as archived, mirroring origin |
| `tests/unit/runtime/test_routing_scheduler_x27.py` | as archived, mirroring origin |

**Completion note:** an interim execution pass had created the archive
copies while leaving the four in-tree originals dormant. That interim
posture was completed during Stage 4A close-out: originals removed after
copy-identity verification (`diff` byte-identical), and the coupled tests
moved alongside their estate. Reinstatement is a file copy from the
mirrored paths recorded above.

**Residual recorded (not acted on):**
`chorais/runtime/distributed_routing_endpoints.py` — an unmounted orphan
APIRouter skin importing the archived runtime planner/scheduler — is not
named in the execution instrument and was left in place. Its import now
depends on archived modules; it is never imported by any live code or
collected test. Disposition candidate for DEMO-AL:4 intake or a successor
authority note; do not treat its presence as a capability claim.
