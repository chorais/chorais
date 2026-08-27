from importlib import import_module

__all__ = [
    "ChorusGlobalContextCanonical",
    "ChorusGlobalContextSemantics",
    "ChorusGlobalContextValidationResult",
    "ChorusGovernanceEnforcementCanonical",
    "ChorusGovernanceEnforcementSemantics",
    "ChorusGovernanceEnforcementValidationResult",
    "ChorusMemoryIsolationPropagationCanonical",
    "ChorusMemoryIsolationPropagationSemantics",
    "ChorusMemoryIsolationPropagationValidationResult",
    "ChorusProviderInvocationCanonical",
    "ChorusProviderInvocationSemantics",
    "ChorusProviderInvocationValidationResult",
    "ChorusSafetyPostureCanonical",
    "ChorusSafetyPostureSemantics",
    "ChorusSafetyPostureValidationResult",
    "ChorusTransitionCanonical",
    "ChorusTransitionSemantics",
    "ChorusTransitionValidationResult",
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
