"""RCE-18: Conditional resume path (OPTIONAL semantics) exercised.

The conditional resume path is the restart-from-stasis branch where permission
drift is detected (ceilings/epochs changed) but the execution remains
admissible, so the scena may resume rather than being hard-stopped.

This is required for concurrency ceiling re-evaluation in Batch J.1.
"""

from __future__ import annotations

import unittest

from tests.runtime_validation.fixtures.runtime_governance_x588 import (
    base_context,
    base_effective_ir,
    base_rge,
    fixed_identity,
)
from chorais.runtime.admissibility import RuntimeAdmissibilityEngine


class TestRestartConditionalResumeX5910(unittest.TestCase):
    def _engine_and_result(self, *, permissions_epoch: int, previous_permissions_epoch: int):
        effective = base_effective_ir()
        rge = base_rge()
        context = base_context()
        context.permissions_epoch = permissions_epoch
        engine = RuntimeAdmissibilityEngine()
        result = engine.restart_from_stasis(
            effective_ir_governance=effective,
            rge=rge,
            runtime_context=context,
            identity=fixed_identity(),
            previous_permissions_epoch=previous_permissions_epoch,
            previous_workspace_governance_epoch=1,
            previous_provider_capability_epoch=1,
            previous_scena_override_epoch=1,
        )
        return engine, result

    def test_conditional_resume_when_drift_but_still_admissible(self) -> None:
        """Drift detected (epoch changed) but execution remains admissible -> resume."""
        engine, result = self._engine_and_result(
            permissions_epoch=2,
            previous_permissions_epoch=1,
        )
        self.assertTrue(result.allowed)
        self.assertFalse(
            any(r.code == "RESTART_AUTHORIZATION_LEVEL_CHANGED" for r in result.reasons)
        )
        # The permission-drift event must be recorded on the audit trail.
        record = engine.last_audit_record
        assert record is not None
        event_types = [e.event_type for e in record.events]
        self.assertIn("permission_drift_detected", event_types)
        self.assertIn("restart_triggered", event_types)

    def test_no_drift_no_resume_event(self) -> None:
        """No epoch change -> no permission-drift event, still admissible."""
        engine, result = self._engine_and_result(
            permissions_epoch=1,
            previous_permissions_epoch=1,
        )
        self.assertTrue(result.allowed)
        record = engine.last_audit_record
        assert record is not None
        event_types = [e.event_type for e in record.events]
        self.assertNotIn("permission_drift_detected", event_types)

    def test_drift_with_violation_denies_resume(self) -> None:
        """Drift detected AND execution no longer admissible -> hard stop."""
        effective = base_effective_ir()
        rge = base_rge()
        context = base_context()
        context.permissions_epoch = 2
        context.selected_provider = "provider.unsafe"  # violates provider capability
        engine = RuntimeAdmissibilityEngine()
        result = engine.restart_from_stasis(
            effective_ir_governance=effective,
            rge=rge,
            runtime_context=context,
            identity=fixed_identity(),
            previous_permissions_epoch=1,
            previous_workspace_governance_epoch=1,
            previous_provider_capability_epoch=1,
            previous_scena_override_epoch=1,
        )
        self.assertFalse(result.allowed)
        self.assertTrue(
            any(r.code == "RESTART_AUTHORIZATION_LEVEL_CHANGED" for r in result.reasons)
        )


if __name__ == "__main__":
    unittest.main()
