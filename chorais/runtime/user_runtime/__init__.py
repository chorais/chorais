"""
User-facing runtime presentation layer for Chorais.

Provides modular, pluggable, read-only presentation layer shared by CLI and Web UI.
"""

from .formatting import (
    ColorTag,
    IconTag,
    FormattedText,
    TextFormatter,
    Table,
)
from .summary import (
    ExecutionSummary,
    ValidationSummary,
    SummaryGenerator,
)
from .structured_output import (
    OutputFormat,
    StructuredOutput,
    StructuredOutputGenerator,
)
from .story_mode import (
    ExecutionStep,
    StoryModeGenerator,
)
from .error_reporting import (
    SubstrateContext,
    StructuredError,
    ErrorReporter,
)
from .artifacts import (
    DeterminismArtifact,
    ReplayArtifact,
    GovernanceArtifact,
    ProvenanceArtifact,
    RoutingArtifact,
    RegistryArtifact,
    ExecutionArtifacts,
    ArtifactCollector,
)
from .operator_views import (
    OperatorView,
    OperatorViewGenerator,
)
from .background_status import (
    BackgroundExecutionStatus,
    BackgroundStatusManager,
)
from .plugins.base import (
    UserRuntimePlugin,
    DashboardPlugin,
)
from .plugins.registry import (
    PluginRegistry,
    get_global_registry,
)

__all__ = [
    # Formatting
    "ColorTag",
    "IconTag",
    "FormattedText",
    "TextFormatter",
    "Table",
    # Summary
    "ExecutionSummary",
    "ValidationSummary",
    "SummaryGenerator",
    # Structured Output
    "OutputFormat",
    "StructuredOutput",
    "StructuredOutputGenerator",
    # Story Mode
    "ExecutionStep",
    "StoryModeGenerator",
    # Error Reporting
    "SubstrateContext",
    "StructuredError",
    "ErrorReporter",
    # Artifacts
    "DeterminismArtifact",
    "ReplayArtifact",
    "GovernanceArtifact",
    "ProvenanceArtifact",
    "RoutingArtifact",
    "RegistryArtifact",
    "ExecutionArtifacts",
    "ArtifactCollector",
    # Operator Views
    "OperatorView",
    "OperatorViewGenerator",
    # Background Status
    "BackgroundExecutionStatus",
    "BackgroundStatusManager",
    # Plugins
    "UserRuntimePlugin",
    "DashboardPlugin",
    "PluginRegistry",
    "get_global_registry",
]
