"""Evidence script A — Items 3, 4, 5, 6, 2 (and substrate assertions feeding Item 7).

Run: .venv/bin/python .fugue/work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/scripts/evidence_a_substrate_and_runtime.py
(working directory: repo root). Read-only against the code tree.
"""

from __future__ import annotations

import sys
from types import SimpleNamespace

import chorais
from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.registry_errors import IngressRegistryError
from chorais.execution.ingress.runtime import IngressRuntime  # noqa: F401 (caller under verification)
from chorais.execution.governor.runtime import GovernorRuntime
from chorais.execution.governor.orchestration_runtime import GovernorOrchestrationRuntime
from chorais.governor.models import (
    ConcurrencyLimit,
    GovernorBackendCapabilities,
    GovernorDecision,
    GovernorEscalationError,
    GovernorRegistryError,
    RateLimit,
    TokenBudget,
    TokenUsage,
)
from chorais.governor.registry import (
    GovernorBackendNotFoundError,
    GovernorRegistry,
)
from chorais.governor.backend.interface import GovernorBackend
from chorais.ingress.models import IngressBackendCapabilities, IngressPipelineConfig
from chorais.ingress.registry import (
    IngressBackendNotFoundError,
    IngressRegistry,
)
from chorais.registry.base_registry import BaseCategoryRegistry
from chorais.registry_errors import IngressRegistryError as CanonicalIngressRegistryError

print(f"python: {sys.version.split()[0]}  package: {chorais.__file__}")

# ---------------------------------------------------------------------------
# Item 3 — registry creation (production construction pattern)
# ---------------------------------------------------------------------------
# Mirrors sutarti/cli/main.py:356-364 and sutarti/engine/runtime/engine.py:996-997.
from chorais.cluster.registry import ClusterRegistry
from chorais.memory.registry import MemoryRegistry
from chorais.persona.registry import PersonaRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry

hub = RuntimeRegistryHub(
    providers=ProviderRegistry(),
    memory=MemoryRegistry(),
    safety=SafetyRegistry(),
    ingress=IngressRegistry(),
    governors=GovernorRegistry(),
    personas=PersonaRegistry(),
    clusters=ClusterRegistry(),
)

print("\n[ITEM 3] registry creation")
print("hub type:", type(hub).__name__, "module:", type(hub).__module__)
print("hub.ingress type:", type(hub.ingress).__name__, "module:", type(hub.ingress).__module__)
print("hub.governors type:", type(hub.governors).__name__, "module:", type(hub.governors).__module__)
assert isinstance(hub, RuntimeRegistryHub)
assert isinstance(hub.ingress, IngressRegistry)
assert isinstance(hub.governors, GovernorRegistry)

# Reconciliation invariants (substrate proof shared with Item 7)
assert issubclass(IngressRegistry, BaseCategoryRegistry)
assert issubclass(GovernorRegistry, BaseCategoryRegistry)
neutralised = ("get_entry", "iter_entries", "get_metadata_extensions", "get_capabilities", "attach_diagnostic")
for attr in neutralised:
    assert getattr(IngressRegistry, attr) is None, attr
    assert getattr(GovernorRegistry, attr) is None, attr
assert hub.ingress._entries == {} and hub.governors._entries == {}, "dormant Base substrate must stay empty"
assert issubclass(IngressBackendNotFoundError, IngressRegistryError)
assert IngressRegistryError is CanonicalIngressRegistryError
assert issubclass(GovernorBackendNotFoundError, GovernorRegistryError)
print("neutralised Base accessors on both classes:", neutralised, "-> all None")
print("dormant Base _entries substrate:", "ingress", hub.ingress._entries, "| governors", hub.governors._entries)
print("typed errors: IngressBackendNotFoundError<IngressRegistryError>, GovernorBackendNotFoundError<GovernorRegistryError> OK")

# ---------------------------------------------------------------------------
# Item 4 — registry admission (verbatim register methods)
# ---------------------------------------------------------------------------

class EphemeralIngressBackend:
    """Minimal IngressBackend-conformant backend for admission evidence."""

    def capabilities(self) -> IngressBackendCapabilities:
        return IngressBackendCapabilities()

    def route(self, signal):  # pragma: no cover - not exercised here
        raise NotImplementedError

    def validate_signal(self, signal):
        return []

    def shutdown(self) -> None:
        pass


class EphemeralGovernorBackend(GovernorBackend):
    """Minimal GovernorBackend-protocol-conformant backend."""

    def evaluate_token_budget(self, usage: TokenUsage, budget: TokenBudget) -> GovernorDecision:
        allowed = usage.total_tokens <= budget.max_total_tokens
        return GovernorDecision(is_allowed=allowed, reason="ephemeral-budget-check", token_usage=usage)

    def evaluate_concurrency(self, current_concurrency: int, limit: ConcurrencyLimit) -> GovernorDecision:
        return GovernorDecision(
            is_allowed=current_concurrency < limit.max_concurrent_requests,
            reason="ephemeral-concurrency-check",
            concurrency_count=current_concurrency,
        )

    def evaluate_rate_limit(self, current_count: int, limit: RateLimit) -> GovernorDecision:
        return GovernorDecision(
            is_allowed=current_count < limit.max_requests,
            reason="ephemeral-rate-check",
            rate_limit_count=current_count,
        )

    def capabilities(self) -> GovernorBackendCapabilities:
        return GovernorBackendCapabilities()


print("\n[ITEM 4] registry admission")
ingress = hub.ingress
ingress.register("ephemeral-ingress", EphemeralIngressBackend())          # verbatim register()
ingress.register_backend("ephemeral-ingress-alias", ingress.get("ephemeral-ingress"))
ingress.register_capabilities("ephemeral-ingress", IngressBackendCapabilities())
print("ingress registered via register()/register_backend()/register_capabilities():", ingress.list())
assert ingress._entries == {}, "Base registration machinery must not be invoked (dormant)"

governors = hub.governors
gov_backend = EphemeralGovernorBackend()
governors.register_backend("ephemeral-governor", gov_backend)             # verbatim register_backend() incl. conformance assert
governors.register("ephemeral-governor-alias", gov_backend)               # verbatim register() alias
print("governors registered via register_backend()/register() (conformance-asserted):", governors.list())
assert governors._entries == {}, "Base registration machinery must not be invoked (dormant)"

# Conformance guard is live on the dormant registry: non-conformant admission must fail.
try:
    governors.register_backend("nonconformant", object())
except Exception as exc:
    print("non-conformant governor admission rejected:", type(exc).__name__, "-", str(exc)[:100])
else:
    raise AssertionError("conformance guard did not fire")

# ---------------------------------------------------------------------------
# Item 5 — registry retrieval
# ---------------------------------------------------------------------------
print("\n[ITEM 5] registry retrieval")
resolved_ing = ingress.get("ephemeral-ingress")
print("ingress.get('ephemeral-ingress') ->", type(resolved_ing).__name__)
print("ingress.list() ->", ingress.list())
print("ingress.capabilities('ephemeral-ingress') ->", ingress.capabilities("ephemeral-ingress"))
assert resolved_ing is hub.ingress.get("ephemeral-ingress")

resolved_gov = governors.get("ephemeral-governor")
print("governors.get('ephemeral-governor') ->", type(resolved_gov).__name__)
print("governors.list() ->", governors.list())
print("governors.capabilities('ephemeral-governor') ->", governors.capabilities("ephemeral-governor"))

# Facade resolution through the hub (RuntimeRegistryHub.resolve_*_backend)
facade_ing = hub.resolve_ingress_backend("ephemeral-ingress")
facade_gov = hub.resolve_governor_backend("ephemeral-governor")
print("hub.resolve_ingress_backend('ephemeral-ingress') ->", type(facade_ing).__name__, "| identity == category registry get():", facade_ing is resolved_ing)
print("hub.resolve_governor_backend('ephemeral-governor') ->", type(facade_gov).__name__, "| identity == category registry get():", facade_gov is resolved_gov)
assert facade_ing is resolved_ing and facade_gov is resolved_gov

# Facade delegates to the category property, which delegates to get_registry
assert hub.ingress is hub.get_registry("ingress")
assert hub.governors is hub.get_registry("governors")
print("identity: hub.ingress is hub.get_registry('ingress') ->", hub.ingress is hub.get_registry("ingress"))
print("identity: hub.governors is hub.get_registry('governors') ->", hub.governors is hub.get_registry("governors"))

# ---------------------------------------------------------------------------
# Item 6 — runtime round-trip (register -> facade resolve -> invoke -> failure path)
# ---------------------------------------------------------------------------
print("\n[ITEM 6] runtime round-trip")
backend = hub.resolve_ingress_backend("ephemeral-ingress")
print("round-trip ingress: register -> facade resolve -> capabilities() ->", backend.capabilities())
gbackend = hub.resolve_governor_backend("ephemeral-governor")
usage = TokenUsage(input_tokens=10, output_tokens=5, total_tokens=15, provider_name="ephemeral")
budget = TokenBudget(max_total_tokens=100)
decision = gbackend.evaluate_token_budget(usage, budget)
print("round-trip governor: register -> facade resolve -> evaluate_token_budget ->", decision.is_allowed, repr(decision.reason))
assert decision.is_allowed is True

# Failure path via facade: typed errors preserved
try:
    hub.resolve_ingress_backend("missing-backend")
except IngressRegistryError as exc:
    print("ingress failure path: hub.resolve_ingress_backend('missing-backend') raised",
          type(exc).__module__ + "." + type(exc).__name__, "-", exc)
    assert isinstance(exc, IngressBackendNotFoundError)
else:
    raise AssertionError("expected IngressBackendNotFoundError")

try:
    hub.resolve_governor_backend("missing-backend")
except GovernorRegistryError as exc:
    print("governor failure path: hub.resolve_governor_backend('missing-backend') raised",
          type(exc).__module__ + "." + type(exc).__name__, "-", exc)
    assert isinstance(exc, GovernorBackendNotFoundError)
else:
    raise AssertionError("expected GovernorBackendNotFoundError")

# Duck-typed fallback branch (registry surface without the facade)
class LegacySurface:
    def __init__(self) -> None:
        self.ingress = ingress
        self.governors = governors

legacy = LegacySurface()
assert getattr(legacy, "resolve_ingress_backend", None) is None
print("duck-typed fallback (no facade): legacy.ingress.get('ephemeral-ingress') ->",
      type(legacy.ingress.get("ephemeral-ingress")).__name__)

# ---------------------------------------------------------------------------
# Item 2 — execution-path verification through the real runtime callers
# ---------------------------------------------------------------------------
print("\n[ITEM 2] execution-path verification (real runtime callers)")
ctx = SimpleNamespace(registry=hub, scena_name="EphemeralScena")

# (a) IngressRoutingRuntime facade branch idiom (chorais/execution/ingress/routing_runtime.py:188-192)
resolver = getattr(ctx.registry, "resolve_ingress_backend", None)
assert callable(resolver)
backend_via_caller = resolver("ephemeral-ingress")
print("(a) IngressRoutingRuntime resolution idiom (facade branch) ->", type(backend_via_caller).__name__)

# (b) IngressRuntime._resolve_backend_from_registry (chorais/execution/ingress/runtime.py:146-151)
ir = IngressRuntime()
cfg = IngressPipelineConfig(pipeline_name="ephemeral", backend_name="ephemeral-ingress")
got = ir._resolve_backend_from_registry(ctx, cfg)
print("(b) IngressRuntime._resolve_backend_from_registry ->", type(got).__name__)
assert got is resolved_ing

# (c) GovernorRuntime._resolve_backend_from_registry (chorais/execution/governor/runtime.py:223-226)
gr = GovernorRuntime()
gov_cfg = SimpleNamespace(backend_name="ephemeral-governor")
got_gov = gr._resolve_backend_from_registry(ctx, gov_cfg)
print("(c) GovernorRuntime._resolve_backend_from_registry ->", type(got_gov).__name__)
assert got_gov is resolved_gov

# (d) GovernorOrchestrationRuntime._resolve_backend_from_registry (orchestration_runtime.py:124-127)
gor = GovernorOrchestrationRuntime()
got_gov2 = gor._resolve_backend_from_registry(ctx, {"backend_name": "ephemeral-governor"})
print("(d) GovernorOrchestrationRuntime._resolve_backend_from_registry ->", type(got_gov2).__name__)
assert got_gov2 is resolved_gov

# (e) typed-error behaviour preserved through caller paths (unknown name)
try:
    ir._resolve_backend_from_registry(ctx, IngressPipelineConfig(pipeline_name="ephemeral", backend_name="missing"))
except Exception as exc:
    print("(e) IngressRuntime unknown-name failure ->", type(exc).__module__ + "." + type(exc).__name__,
          "| isinstance(IngressRegistryError):", isinstance(exc, IngressRegistryError),
          "| __cause__:", type(exc.__cause__).__name__ if exc.__cause__ else None)
else:
    raise AssertionError("expected typed ingress resolution failure")

try:
    gr._resolve_backend_from_registry(ctx, SimpleNamespace(backend_name="missing"))
except Exception as exc:
    print("(e) GovernorRuntime unknown-name failure ->", type(exc).__module__ + "." + type(exc).__name__,
          "| isinstance(GovernorEscalationError):", isinstance(exc, GovernorEscalationError),
          "| __cause__:", type(exc.__cause__).__name__ if exc.__cause__ else None)
else:
    raise AssertionError("expected GovernorEscalationError")

try:
    gor._resolve_backend_from_registry(ctx, {"backend_name": "missing"})
except Exception as exc:
    print("(e) GovernorOrchestrationRuntime unknown-name failure ->", type(exc).__module__ + "." + type(exc).__name__,
          "| isinstance(GovernorEscalationError):", isinstance(exc, GovernorEscalationError),
          "| __cause__:", type(exc.__cause__).__name__ if exc.__cause__ else None)
else:
    raise AssertionError("expected GovernorEscalationError")

print("\nSCRIPT A: ALL ASSERTIONS PASSED")
