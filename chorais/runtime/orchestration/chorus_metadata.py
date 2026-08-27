from importlib import import_module

__all__ = [
    "ChorusAnnotationCanonical",
    "ChorusAnnotationSemantics",
    "ChorusAnnotationValidationResult",
    "ChorusContextCanonical",
    "ChorusContextSemantics",
    "ChorusContextValidationResult",
    "ChorusExpansionCanonical",
    "ChorusExpansionSemantics",
    "ChorusExpansionValidationResult",
    "ChorusGovernanceCanonical",
    "ChorusGovernanceSemantics",
    "ChorusGovernanceValidationResult",
    "ChorusMetadataCanonical",
    "ChorusMetadataSemantics",
    "ChorusMetadataValidationResult",
    "ChorusScenaLoweringCanonical",
    "ChorusScenaLoweringSemantics",
    "ChorusScenaLoweringValidationResult",
    "ChorusSchedulingCanonical",
    "ChorusSchedulingSemantics",
    "ChorusSchedulingValidationResult",
]


def __getattr__(name: str):
    if name not in __all__:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    module = import_module("chorais.runtime.orchestration_surface_compatibility")
    value = getattr(module, name)
    globals()[name] = value
    return value


def __dir__():
    return sorted(list(globals().keys()) + __all__)
