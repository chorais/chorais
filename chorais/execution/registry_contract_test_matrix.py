"""Registry Contract Test Matrix (X.6.7).

Defines canonical, deterministic, governance-aligned test taxonomy,
fixtures, invariants, error semantics, coverage requirements,
and matrix mapping across X.6 contracts.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any, Mapping, Optional, Protocol

from chorais.runtime.replay_contract import canonical_hash as replay_canonical_hash
from chorais.runtime.replay_contract import canonical_json


class RegistryTestCategory(str, Enum):
    CONTRACT = "contract"
    INVARIANT = "invariant"
    ERROR_SEMANTIC = "error_semantic"
    GOVERNANCE = "governance"
    PROVENANCE = "provenance"
    VERSION_COMPATIBILITY = "version_compatibility"
    SECURITY_GATE = "security_gate"
    PRECEDENCE = "precedence"
    METADATA = "metadata"
    SHIM_LIFECYCLE = "shim_lifecycle"
    FEDERATION_READINESS = "federation_readiness"


@dataclass(frozen=True)
class RegistryTestInvariant:
    invariant_id: str
    description: str
    deterministic_requirement: str
    validator_key: str


@dataclass(frozen=True)
class RegistryTestError:
    error_code: str
    category: RegistryTestCategory
    description: str
    expected_exception_name: str


@dataclass(frozen=True)
class RegistryTestFixture:
    fixture_id: str
    description: str
    registry_entry: Mapping[str, Any] = field(default_factory=dict)
    provenance_metadata: Mapping[str, Any] = field(default_factory=dict)
    version_metadata: Mapping[str, Any] = field(default_factory=dict)
    security_metadata: Mapping[str, Any] = field(default_factory=dict)
    governance_metadata: Mapping[str, Any] = field(default_factory=dict)
    precedence_metadata: Mapping[str, Any] = field(default_factory=dict)
    shim_metadata: Mapping[str, Any] = field(default_factory=dict)
    federation_metadata: Mapping[str, Any] = field(default_factory=dict)
    deterministic_replay_safe: bool = True


@dataclass(frozen=True)
class RegistryTestCase:
    case_id: str
    contract_id: str
    categories: tuple[RegistryTestCategory, ...]
    required_invariants: tuple[str, ...] = field(default_factory=tuple)
    expected_errors: tuple[str, ...] = field(default_factory=tuple)
    fixture_refs: tuple[str, ...] = field(default_factory=tuple)
    replay_safe: bool = True


@dataclass(frozen=True)
class RegistryTestMatrix:
    matrix_id: str
    taxonomy: tuple[RegistryTestCategory, ...]
    fixtures: tuple[RegistryTestFixture, ...]
    invariants: tuple[RegistryTestInvariant, ...]
    errors: tuple[RegistryTestError, ...]
    contract_to_cases: Mapping[str, tuple[RegistryTestCase, ...]]
    minimum_coverage: Mapping[str, float]
    extension_points: tuple[str, ...] = field(default_factory=tuple)
    legacy_migration_boundaries: tuple[str, ...] = field(default_factory=tuple)
    schema_version: str = "1.0.0"

    def canonical_payload(self) -> dict[str, Any]:
        return _normalize(asdict(self))

    def canonical_serialization(self) -> str:
        return canonical_json(self.canonical_payload())

    def canonical_hash(self) -> str:
        return replay_canonical_hash(self.canonical_payload())


class RegistryTestMatrixError(Exception):
    error_code: str = "REGISTRY_TEST_MATRIX_ERROR"

    def __init__(self, message: str, *, details: Optional[dict[str, Any]] = None):
        self.message = message
        self.details = details or {}
        super().__init__(message)


class RegistryTestProvenanceError(RegistryTestMatrixError):
    error_code = "REGISTRY_TEST_PROVENANCE_ERROR"


class RegistryTestCompatibilityError(RegistryTestMatrixError):
    error_code = "REGISTRY_TEST_COMPATIBILITY_ERROR"


class RegistryTestSecurityError(RegistryTestMatrixError):
    error_code = "REGISTRY_TEST_SECURITY_ERROR"


class RegistryTestPrecedenceError(RegistryTestMatrixError):
    error_code = "REGISTRY_TEST_PRECEDENCE_ERROR"


class RegistryTestMetadataError(RegistryTestMatrixError):
    error_code = "REGISTRY_TEST_METADATA_ERROR"


class RegistryTestShimError(RegistryTestMatrixError):
    error_code = "REGISTRY_TEST_SHIM_ERROR"


class RegistryTestGovernanceError(RegistryTestMatrixError):
    error_code = "REGISTRY_TEST_GOVERNANCE_ERROR"


class RegistryTestExecutor(Protocol):
    def execute_test_case(self, case: RegistryTestCase, fixture: RegistryTestFixture) -> tuple[bool, list[str]]:
        ...


class RegistryTestValidator(Protocol):
    def validate_test_case(self, case: RegistryTestCase) -> tuple[bool, list[str]]:
        ...


class RegistryTestFixtureGenerator(Protocol):
    def generate_fixtures(self) -> tuple[RegistryTestFixture, ...]:
        ...


class RegistryTestInvariantValidator(Protocol):
    def validate_invariant(self, invariant: RegistryTestInvariant, case: RegistryTestCase) -> tuple[bool, Optional[str]]:
        ...


class RegistryTestErrorValidator(Protocol):
    def validate_error_semantics(self, error: RegistryTestError, case: RegistryTestCase) -> tuple[bool, Optional[str]]:
        ...


class RegistryTestMatrixEvaluator(Protocol):
    def evaluate_matrix(self, matrix: RegistryTestMatrix) -> tuple[bool, list[str]]:
        ...


def build_default_registry_test_matrix() -> RegistryTestMatrix:
    taxonomy = tuple(category for category in RegistryTestCategory)
    invariants = (
        RegistryTestInvariant(
            invariant_id="deterministic_replay",
            description="Equivalent inputs produce equivalent test outcomes.",
            deterministic_requirement="stable-outcome",
            validator_key="replay_equivalence",
        ),
        RegistryTestInvariant(
            invariant_id="deterministic_serialization",
            description="Canonical serialization is stable for equivalent payloads.",
            deterministic_requirement="stable-json",
            validator_key="canonical_serialization",
        ),
        RegistryTestInvariant(
            invariant_id="deterministic_precedence",
            description="Precedence resolution remains stable under replay.",
            deterministic_requirement="stable-precedence",
            validator_key="precedence_resolution",
        ),
        RegistryTestInvariant(
            invariant_id="deterministic_provenance",
            description="Provenance chains are stable and replay-safe.",
            deterministic_requirement="stable-provenance",
            validator_key="provenance_chain",
        ),
        RegistryTestInvariant(
            invariant_id="deterministic_compatibility",
            description="Compatibility evaluation outcomes are stable.",
            deterministic_requirement="stable-compatibility",
            validator_key="compatibility_evaluation",
        ),
        RegistryTestInvariant(
            invariant_id="deterministic_security_verification",
            description="Security gate verification outcomes are stable.",
            deterministic_requirement="stable-security",
            validator_key="security_gate",
        ),
        RegistryTestInvariant(
            invariant_id="deterministic_metadata_merging",
            description="Governance metadata merge outcomes are stable.",
            deterministic_requirement="stable-metadata-merge",
            validator_key="metadata_merge",
        ),
    )
    errors = (
        RegistryTestError(
            error_code="provenance_error",
            category=RegistryTestCategory.PROVENANCE,
            description="Provenance contract violation in test execution.",
            expected_exception_name="RegistryTestProvenanceError",
        ),
        RegistryTestError(
            error_code="compatibility_error",
            category=RegistryTestCategory.VERSION_COMPATIBILITY,
            description="Version compatibility contract violation in test execution.",
            expected_exception_name="RegistryTestCompatibilityError",
        ),
        RegistryTestError(
            error_code="security_error",
            category=RegistryTestCategory.SECURITY_GATE,
            description="Security gate contract violation in test execution.",
            expected_exception_name="RegistryTestSecurityError",
        ),
        RegistryTestError(
            error_code="precedence_error",
            category=RegistryTestCategory.PRECEDENCE,
            description="Precedence contract violation in test execution.",
            expected_exception_name="RegistryTestPrecedenceError",
        ),
        RegistryTestError(
            error_code="metadata_error",
            category=RegistryTestCategory.METADATA,
            description="Metadata contract violation in test execution.",
            expected_exception_name="RegistryTestMetadataError",
        ),
        RegistryTestError(
            error_code="shim_error",
            category=RegistryTestCategory.SHIM_LIFECYCLE,
            description="Shim contract violation in test execution.",
            expected_exception_name="RegistryTestShimError",
        ),
        RegistryTestError(
            error_code="governance_error",
            category=RegistryTestCategory.GOVERNANCE,
            description="Governance contract violation in test execution.",
            expected_exception_name="RegistryTestGovernanceError",
        ),
    )
    fixtures = (
        RegistryTestFixture(
            fixture_id="fixture-canonical-registry-entry",
            description="Canonical registry entry with all metadata pillars attached.",
            registry_entry={"entry_id": "entry-canonical", "category": "provider"},
            provenance_metadata={"chain_id": "chain-1", "trusted": True},
            version_metadata={"version": "1.0.0", "compatibility": "forward"},
            security_metadata={"signed": True, "tamper_status": "clean"},
            governance_metadata={"envelope": "raise-aligned@1.0"},
            precedence_metadata={"source_rank": 1, "overlay_rank": 1},
            shim_metadata={"stage": "active_compatibility"},
            federation_metadata={"source_model": "local-authoritative"},
        ),
    )

    contract_to_cases: dict[str, tuple[RegistryTestCase, ...]] = {
        "X.6.0": (
            RegistryTestCase(
                case_id="x60-contract-schema",
                contract_id="X.6.0",
                categories=(RegistryTestCategory.CONTRACT, RegistryTestCategory.INVARIANT),
                required_invariants=("deterministic_replay", "deterministic_serialization"),
                fixture_refs=("fixture-canonical-registry-entry",),
            ),
        ),
        "X.6.1": (
            RegistryTestCase(
                case_id="x61-provenance-governance-errors",
                contract_id="X.6.1",
                categories=(
                    RegistryTestCategory.PROVENANCE,
                    RegistryTestCategory.GOVERNANCE,
                    RegistryTestCategory.ERROR_SEMANTIC,
                ),
                required_invariants=("deterministic_provenance", "deterministic_replay"),
                expected_errors=("provenance_error", "governance_error"),
                fixture_refs=("fixture-canonical-registry-entry",),
            ),
        ),
        "X.6.2": (
            RegistryTestCase(
                case_id="x62-compatibility-deprecation-governance",
                contract_id="X.6.2",
                categories=(
                    RegistryTestCategory.VERSION_COMPATIBILITY,
                    RegistryTestCategory.GOVERNANCE,
                    RegistryTestCategory.ERROR_SEMANTIC,
                ),
                required_invariants=("deterministic_compatibility",),
                expected_errors=("compatibility_error",),
                fixture_refs=("fixture-canonical-registry-entry",),
            ),
        ),
        "X.6.3": (
            RegistryTestCase(
                case_id="x63-security-provenance-compatibility",
                contract_id="X.6.3",
                categories=(
                    RegistryTestCategory.SECURITY_GATE,
                    RegistryTestCategory.PROVENANCE,
                    RegistryTestCategory.VERSION_COMPATIBILITY,
                ),
                required_invariants=("deterministic_security_verification",),
                expected_errors=("security_error",),
                fixture_refs=("fixture-canonical-registry-entry",),
            ),
        ),
        "X.6.4": (
            RegistryTestCase(
                case_id="x64-precedence-overlay-governance",
                contract_id="X.6.4",
                categories=(RegistryTestCategory.PRECEDENCE, RegistryTestCategory.GOVERNANCE),
                required_invariants=("deterministic_precedence",),
                expected_errors=("precedence_error",),
                fixture_refs=("fixture-canonical-registry-entry",),
            ),
        ),
        "X.6.5": (
            RegistryTestCase(
                case_id="x65-metadata-governance-provenance",
                contract_id="X.6.5",
                categories=(
                    RegistryTestCategory.METADATA,
                    RegistryTestCategory.GOVERNANCE,
                    RegistryTestCategory.PROVENANCE,
                ),
                required_invariants=("deterministic_metadata_merging",),
                expected_errors=("metadata_error",),
                fixture_refs=("fixture-canonical-registry-entry",),
            ),
        ),
        "X.6.6": (
            RegistryTestCase(
                case_id="x66-shim-governance-precedence",
                contract_id="X.6.6",
                categories=(
                    RegistryTestCategory.SHIM_LIFECYCLE,
                    RegistryTestCategory.GOVERNANCE,
                    RegistryTestCategory.PRECEDENCE,
                ),
                required_invariants=("deterministic_replay", "deterministic_precedence"),
                expected_errors=("shim_error",),
                fixture_refs=("fixture-canonical-registry-entry",),
            ),
        ),
    }

    return RegistryTestMatrix(
        matrix_id="x67-canonical-registry-test-matrix",
        taxonomy=taxonomy,
        fixtures=fixtures,
        invariants=invariants,
        errors=errors,
        contract_to_cases=contract_to_cases,
        minimum_coverage={
            "loader": 0.9,
            "admission": 0.9,
            "runtime_registry_hub": 0.9,
            "governance_metadata": 0.9,
            "effective_ir_lowering": 0.85,
            "scena_construction": 0.85,
        },
        extension_points=(
            "federation",
            "distributed_trust",
            "multi_tenant_overlays",
            "remote_registry_sync",
        ),
        legacy_migration_boundaries=(
            "legacy_loader_registry_tests",
            "legacy_governance_registry_tests",
            "legacy_registry_shim_tests",
        ),
    )


def validate_registry_test_matrix_contract(matrix: RegistryTestMatrix) -> tuple[bool, list[str]]:
    """Validate X.6.7 registry test matrix contract invariants."""

    violations: list[str] = []

    if not _looks_like_semver(matrix.schema_version):
        violations.append("schema_version must be semantic version")

    if not matrix.taxonomy:
        violations.append("taxonomy must not be empty")

    if not matrix.fixtures:
        violations.append("fixtures must not be empty")

    fixture_ids = {fixture.fixture_id for fixture in matrix.fixtures}
    if len(fixture_ids) != len(matrix.fixtures):
        violations.append("fixture identifiers must be unique")

    invariant_ids = {invariant.invariant_id for invariant in matrix.invariants}
    if len(invariant_ids) != len(matrix.invariants):
        violations.append("invariant identifiers must be unique")

    error_codes = {error.error_code for error in matrix.errors}
    if len(error_codes) != len(matrix.errors):
        violations.append("error codes must be unique")

    for contract_id, cases in matrix.contract_to_cases.items():
        if not cases:
            violations.append(f"{contract_id} must define at least one test case")
            continue
        case_ids: set[str] = set()
        for case in cases:
            if case.case_id in case_ids:
                violations.append(f"{contract_id} contains duplicate case_id: {case.case_id}")
            case_ids.add(case.case_id)

            if not case.categories:
                violations.append(f"{case.case_id} must include at least one category")
            if not case.fixture_refs:
                violations.append(f"{case.case_id} must reference at least one fixture")
            if not case.replay_safe:
                violations.append(f"{case.case_id} must be replay_safe")

            for ref in case.fixture_refs:
                if ref not in fixture_ids:
                    violations.append(f"{case.case_id} references unknown fixture: {ref}")
            for invariant_id in case.required_invariants:
                if invariant_id not in invariant_ids:
                    violations.append(f"{case.case_id} references unknown invariant: {invariant_id}")
            for error_code in case.expected_errors:
                if error_code not in error_codes:
                    violations.append(f"{case.case_id} references unknown error code: {error_code}")

    required_coverage_surfaces = {
        "loader",
        "admission",
        "runtime_registry_hub",
        "governance_metadata",
        "effective_ir_lowering",
        "scena_construction",
    }
    missing_surfaces = required_coverage_surfaces - set(matrix.minimum_coverage.keys())
    if missing_surfaces:
        violations.append(f"minimum_coverage missing required surfaces: {sorted(missing_surfaces)}")

    for surface, coverage in matrix.minimum_coverage.items():
        if coverage < 0.0 or coverage > 1.0:
            violations.append(f"minimum coverage for {surface} must be between 0.0 and 1.0")

    required_extension_points = {
        "federation",
        "distributed_trust",
        "multi_tenant_overlays",
        "remote_registry_sync",
    }
    missing_extension_points = required_extension_points - set(matrix.extension_points)
    if missing_extension_points:
        violations.append(
            "extension_points missing required entries: "
            f"{sorted(missing_extension_points)}"
        )

    return (len(violations) == 0, violations)


def _normalize(value: Any) -> Any:
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, Mapping):
        return {str(k): _normalize(v) for k, v in sorted(value.items(), key=lambda item: str(item[0]))}
    if isinstance(value, (list, tuple, set, frozenset)):
        return [_normalize(item) for item in value]
    return value


def _looks_like_semver(value: str) -> bool:
    parts = value.split(".")
    return len(parts) == 3 and all(part.isdigit() for part in parts)
