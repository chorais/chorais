"""Scena Validation Framework package (X.5.1.0 / X.5.1.8).

Public surface:
    validate_scena()      — entry point (from .api)
    ValidationEngine      — engine class (from .engine)
    ValidationContext     — context class (from .context)
    ValidationPass        — pass protocol (from .passes)
    NoOpValidationPass    — no-op placeholder pass (from .passes)
"""

from chorais.scena.validation.api import validate_scena
from chorais.scena.validation.context import ValidationContext
from chorais.scena.validation.defaults import (
    apply_defaults,
    merge_defaults,
    resolve_missing_fields,
)
from chorais.scena.validation.engine import ValidationEngine
from chorais.scena.validation.errors import (
    attach_origin,
    error,
    error_for_field,
    error_for_invalid_enum,
    error_for_invalid_type,
    error_for_missing,
)
from chorais.scena.validation.passes import (
    DeterminismValidationPass,
    ErrorAggregationPass,
    MetadataValidationPass,
    NoOpValidationPass,
    OverlayExpansionPreValidationPass,
    StageValidationPass,
    TransitionValidationPass,
    VersionValidationPass,
    ValidationPass,
)
from chorais.scena.validation.paths import ast_path_for, path_join, semantic_path_for
from chorais.scena.validation.resolvers import (
    resolve_metadata_schema,
    resolve_schema,
    resolve_stage,
    resolve_transition,
)
from chorais.scena.validation.schemas import (
    validate_config_schema,
    validate_metadata_schema,
    validate_schema,
)
from chorais.scena.validation.utils import (
    is_boolean,
    is_dict,
    is_list_of,
    is_number,
    is_string,
    is_valid_identifier,
    sort_dict_by_key,
    sort_errors,
    sort_stages,
    sort_transitions,
)

__all__ = [
    # Core framework
    "validate_scena",
    "ValidationEngine",
    "ValidationContext",
    "ValidationPass",
    "NoOpValidationPass",
    "ErrorAggregationPass",
    "DeterminismValidationPass",
    "StageValidationPass",
    "TransitionValidationPass",
    "MetadataValidationPass",
    "OverlayExpansionPreValidationPass",
    "VersionValidationPass",
    # Error helpers
    "error",
    "error_for_field",
    "error_for_missing",
    "error_for_invalid_type",
    "error_for_invalid_enum",
    "attach_origin",
    # Schema validation
    "validate_schema",
    "validate_metadata_schema",
    "validate_config_schema",
    # Default resolution
    "apply_defaults",
    "merge_defaults",
    "resolve_missing_fields",
    # Reference resolvers
    "resolve_stage",
    "resolve_transition",
    "resolve_schema",
    "resolve_metadata_schema",
    # Path utilities
    "ast_path_for",
    "semantic_path_for",
    "path_join",
    # Type validators
    "is_string",
    "is_number",
    "is_boolean",
    "is_list_of",
    "is_dict",
    "is_valid_identifier",
    # Ordering helpers
    "sort_dict_by_key",
    "sort_errors",
    "sort_stages",
    "sort_transitions",
]
