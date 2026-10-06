"""
Contract Evolution Guard (CEG 1.0) — contract governance package (MP-5 fix).

Re-exports the CEG 1.0 contract-governance surface:

    - ``contract_version``:             ContractVersion, ContractVersionParser,
      ContractVersionValidator, ContractVersionEnforcer
    - ``contract_diff``:                FieldDiff, ContractDiff,
      ContractDiffEngine, ContractDiffAnalyzer
    - ``contract_compatibility``:       ContractCompatibilityMatrix,
      ContractCompatibilityValidator
    - ``contract_evolution_guard``:     ContractEvolutionGuard,
      ContractFreezeEnforcer, ContractEvolutionValidator
    - ``contract_runtime_integration``: ContractVersionLogEntry,
      ContractDiffLogEntry, ContractEvolutionViolationEntry,
      ContractVersionLog, ContractDiffLog, ContractEvolutionViolationLog,
      ContractEvolutionExecutor

The package ``__init__`` was previously empty (MP-5 finding: cognition
packages omitted from packaging discovery). Population is additive
(M.4.4 S1; approved tech lead, 2026-09-29): direct submodule imports remain
fully supported and are the form used by the existing consumer suite.
"""

from cognition.contracts.contract_compatibility import (
    ContractCompatibilityMatrix,
    ContractCompatibilityValidator,
)
from cognition.contracts.contract_diff import (
    ContractDiff,
    ContractDiffAnalyzer,
    ContractDiffEngine,
    FieldDiff,
)
from cognition.contracts.contract_evolution_guard import (
    ContractEvolutionGuard,
    ContractEvolutionValidator,
    ContractFreezeEnforcer,
)
from cognition.contracts.contract_runtime_integration import (
    ContractDiffLog,
    ContractDiffLogEntry,
    ContractEvolutionExecutor,
    ContractEvolutionViolationEntry,
    ContractEvolutionViolationLog,
    ContractVersionLog,
    ContractVersionLogEntry,
)
from cognition.contracts.contract_version import (
    ContractVersion,
    ContractVersionEnforcer,
    ContractVersionParser,
    ContractVersionValidator,
)

__all__ = [
    "ContractCompatibilityMatrix",
    "ContractCompatibilityValidator",
    "ContractDiff",
    "ContractDiffAnalyzer",
    "ContractDiffEngine",
    "ContractDiffLog",
    "ContractDiffLogEntry",
    "ContractEvolutionExecutor",
    "ContractEvolutionGuard",
    "ContractEvolutionValidator",
    "ContractEvolutionViolationEntry",
    "ContractEvolutionViolationLog",
    "ContractFreezeEnforcer",
    "ContractVersion",
    "ContractVersionEnforcer",
    "ContractVersionLog",
    "ContractVersionLogEntry",
    "ContractVersionParser",
    "ContractVersionValidator",
    "FieldDiff",
]