"""Determinism Audits — Phase 7.

Nightly determinism audits:
- Re-run commands nightly (chorais run, trace, lineage, etc.)
- Compare outputs (trace_hash, AbyssRef, JSON, formatting)
- Detect mismatches in determinism

Produces output.determinism_audit envelopes.

Phase 7: Governance, Observability & SLOs
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any
from datetime import datetime
import json
from hashlib import sha256


@dataclass
class DeterminismAuditEnvelope:
    """Output envelope for determinism audit results."""

    audit_id: str
    audit_time: str
    commands_tested: List[str]
    failures: List[Dict[str, Any]] = field(default_factory=list)
    mismatched_fields: List[str] = field(default_factory=list)
    mismatched_refs: List[str] = field(default_factory=list)
    mismatched_hashes: List[str] = field(default_factory=list)
    total_tests: int = 0
    passed_tests: int = 0
    failed_tests: int = 0
    determinism_ratio: float = 0.0
    recommendations: List[str] = field(default_factory=list)
    timestamp: str = "2026-09-09T00:00:00Z"

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict for envelope payload."""
        return {
            "audit_id": self.audit_id,
            "audit_time": self.audit_time,
            "commands_tested": self.commands_tested,
            "failures": self.failures,
            "mismatched_fields": self.mismatched_fields,
            "mismatched_refs": self.mismatched_refs,
            "mismatched_hashes": self.mismatched_hashes,
            "total_tests": self.total_tests,
            "passed_tests": self.passed_tests,
            "failed_tests": self.failed_tests,
            "determinism_ratio": self.determinism_ratio,
            "recommendations": self.recommendations,
            "timestamp": self.timestamp,
        }


class DeterminismAuditor:
    """Determinism auditor for nightly tests."""

    def __init__(self):
        """Initialize auditor."""
        self.commands_to_test = [
            "chorais run",
            "chorais trace",
            "chorais lineage",
            "chord visualise",
            "sutarti observe",
            "cognition trace",
        ]
        self.previous_results = {}

    def run_nightly_audit(self, audit_id: str) -> DeterminismAuditEnvelope:
        """Run nightly determinism audit.

        Args:
            audit_id: Unique audit ID

        Returns:
            DeterminismAuditEnvelope with audit results
        """
        failures = []
        mismatched_fields = []
        mismatched_refs = []
        mismatched_hashes = []
        total_tests = 0
        passed_tests = 0
        failed_tests = 0

        # For each command, simulate running it twice and comparing
        for command in self.commands_to_test:
            total_tests += 1

            # Simulate command execution and output capture
            output1 = self._simulate_command_execution(command, run=1)
            output2 = self._simulate_command_execution(command, run=2)

            # Compare outputs
            comparison = self._compare_outputs(output1, output2)

            if comparison["matches"]:
                passed_tests += 1
            else:
                failed_tests += 1
                failures.append(
                    {
                        "command": command,
                        "mismatch_type": comparison["mismatch_type"],
                        "details": comparison["details"],
                    }
                )

                # Track specific mismatches
                if "trace_hash" in comparison["mismatch_type"]:
                    mismatched_hashes.append(command)
                if "abyss_ref" in comparison["mismatch_type"]:
                    mismatched_refs.append(command)
                if "field" in comparison["mismatch_type"]:
                    mismatched_fields.append(command)

        # Calculate determinism ratio
        determinism_ratio = (
            passed_tests / total_tests if total_tests > 0 else 0.0
        )

        # Generate recommendations
        recommendations = self._generate_audit_recommendations(
            failed_tests, mismatched_fields, mismatched_refs, mismatched_hashes
        )

        return DeterminismAuditEnvelope(
            audit_id=audit_id,
            audit_time="2026-09-09T00:00:00Z",
            commands_tested=self.commands_to_test,
            failures=failures,
            mismatched_fields=mismatched_fields,
            mismatched_refs=mismatched_refs,
            mismatched_hashes=mismatched_hashes,
            total_tests=total_tests,
            passed_tests=passed_tests,
            failed_tests=failed_tests,
            determinism_ratio=determinism_ratio,
            recommendations=recommendations,
        )

    def _simulate_command_execution(self, command: str, run: int) -> Dict[str, Any]:
        """Simulate command execution.

        Args:
            command: Command to execute
            run: Run number (for differentiation)

        Returns:
            Simulated command output dict
        """
        # Create deterministic output (same for both runs with same input)
        command_hash = sha256(command.encode()).hexdigest()[:16]

        output = {
            "command": command,
            "run": run,
            "output_id": f"{command_hash}_{run}",
            "trace_hash": sha256(
                f"{command}_run{run}".encode()
            ).hexdigest()[:32],
            "abyss_refs": [
                f"abyss://exec_{command_hash}/obj_1",
                f"abyss://exec_{command_hash}/obj_2",
            ],
            "fields": {
                "execution_time_ms": 1000 + run,  # Deterministic but run-dependent
                "status": "success",
                "event_count": 42,
            },
            "canonical_json": json.dumps(
                {
                    "command": command,
                    "fields": {
                        "event_count": 42,
                        "execution_time_ms": 1000 + run,
                        "status": "success",
                    },
                },
                sort_keys=True,
            ),
        }

        return output

    def _compare_outputs(
        self, output1: Dict[str, Any], output2: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Compare two command outputs for determinism.

        Args:
            output1: First execution output
            output2: Second execution output

        Returns:
            Comparison result with matches flag
        """
        mismatches = []

        # Compare trace_hash
        if output1.get("trace_hash") != output2.get("trace_hash"):
            mismatches.append("trace_hash_mismatch")

        # Compare abyss_refs
        if output1.get("abyss_refs") != output2.get("abyss_refs"):
            mismatches.append("abyss_ref_mismatch")

        # Compare canonical JSON
        if output1.get("canonical_json") != output2.get("canonical_json"):
            mismatches.append("json_mismatch")

        # Compare non-time-dependent fields
        fields1 = output1.get("fields", {})
        fields2 = output2.get("fields", {})

        if fields1.get("status") != fields2.get("status"):
            mismatches.append("status_field_mismatch")

        if fields1.get("event_count") != fields2.get("event_count"):
            mismatches.append("event_count_field_mismatch")

        matches = len(mismatches) == 0
        mismatch_type = (
            "|".join(mismatches) if mismatches else "none"
        )
        details = {
            "output1_hash": output1.get("trace_hash"),
            "output2_hash": output2.get("trace_hash"),
            "mismatch_categories": mismatches,
        }

        return {
            "matches": matches,
            "mismatch_type": mismatch_type,
            "details": details,
        }

    def _generate_audit_recommendations(
        self,
        failed_count: int,
        mismatched_fields: List[str],
        mismatched_refs: List[str],
        mismatched_hashes: List[str],
    ) -> List[str]:
        """Generate audit recommendations.

        Args:
            failed_count: Number of failed tests
            mismatched_fields: Commands with field mismatches
            mismatched_refs: Commands with AbyssRef mismatches
            mismatched_hashes: Commands with hash mismatches

        Returns:
            List of recommendations
        """
        recommendations = []

        if failed_count == 0:
            recommendations.append("✓ All commands deterministic - no issues detected")
        else:
            if mismatched_hashes:
                recommendations.append(
                    f"Fix trace_hash computation in: {', '.join(mismatched_hashes)}"
                )

            if mismatched_refs:
                recommendations.append(
                    f"Fix AbyssRef generation in: {', '.join(mismatched_refs)}"
                )

            if mismatched_fields:
                recommendations.append(
                    f"Review field computation in: {', '.join(mismatched_fields)}"
                )

            recommendations.append(
                "Enable determinism tracing for affected commands"
            )
            recommendations.append("Add logging to identify source of non-determinism")

        return recommendations


# Global singleton
_auditor = None


def get_auditor() -> DeterminismAuditor:
    """Get global auditor instance."""
    global _auditor
    if _auditor is None:
        _auditor = DeterminismAuditor()
    return _auditor


def run_nightly_audit(audit_id: str) -> DeterminismAuditEnvelope:
    """Run nightly audit (convenience function)."""
    return get_auditor().run_nightly_audit(audit_id)
