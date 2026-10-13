"""Chorus runtime surface executor — governed cluster cognition (Batch P C1).

Batch P P1 (C1 unfencing act; authority recorded at execution): the
ChorusExecutor surface fence (``UnsupportedRuntimeSurfaceError`` /
``runtime.surface.unsupported``) is removed under its own recorded authority
confirmation — P-R1 Batch P Commencement Authority (P1 scope: "C1 unfencing
act and surface-change evidence") operating under P-S1 (A1 successor-bounded
activation lift + A3.1 successor-bounded unfencing authority, expiring with
Batch P closure), the Batch P charter (§6.1), and DECOR-X.9.1.

The surface now performs real (deterministic, governed) cluster fan-out by
routing through the ONE shared delegation bridge (R8 —
``chorais.cli.cognition_integration.run_cognition_delegation``): D-8 identity
computation → NATOS request materialisation (D-2) →
``CognitionEngineRuntime.execute_delegation`` (the materialised Batch O O1
cluster route: member resolution through the single resolver path, the
authoritative orchestrator pipeline — fan-out, epistemic scoring, cluster
weights, consensus aggregation, cluster execution, governance evaluation —
O-R10: consensus precedes arbitration, the arbiter evaluation path stays
inert) → loud response dematerialisation. The surface adds no construction
path of its own.

Batch P P2 (authority: P-R3 commencement + P-R4 D1/D2; P-S2/A3.2;
DECOR-X.9.1; charter §6.2): ``execute`` now carries the optional host-owned
provider transport following the existing transport-carrying precedent (D2).
With no transport the deterministic route above is preserved byte-identically
(absence of transport preserves the deterministic path); with a transport and
provider routing the delegated cluster execution takes the provider-backed
governed route INSIDE the existing authoritative pipeline — the ONE shared
delegation bridge and the authoritative orchestrator pipeline with a
provider-mediated fan-out stage (D1: the pipeline is extended, never
replaced; governance, admissibility ceilings-before-fan-out, consensus,
cluster coordination and trace flow remain authoritative and centralised).
No CLI Mode B work is authorised (D2); no ECOS-routed work is absorbed
(D2/A3.5).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Mapping, Tuple


class ChorusExecutor:
    """Runtime surface executor for governed cluster cognition.

    ``execute`` performs one delegated cluster execution through the shared
    delegation core (R8); envelope-borne and authored governance carriage of
    the materialised cluster route apply as-is (the surface carries no
    governance of its own). Batch P P2 (P-R4 D2; P-R3/P-S2/A3.2;
    DECOR-X.9.1; charter §6.2): ``execute`` carries an optional provider
    transport following the existing transport-carrying precedent — absence
    preserves the deterministic path; presence enables the provider-backed
    governed route within the existing authoritative pipeline. Returns
    ``(response, response_envelope)`` exactly as the shared core does.
    """

    def execute(
        self,
        *,
        query: str,
        actor_reference: str,
        execution_id: str,
        provider: str = "",
        provider_transport: Any = None,
        trace_id: str | None = None,
        runtime_hub: Any = None,
        repo_root: Path | None = None,
    ) -> Tuple[Any, Mapping[str, Any]]:
        # Lazy import: the shared core imports runtime modules lazily too; the
        # surface stays import-light and cycle-free.
        from chorais.cli.cognition_integration import run_cognition_delegation

        return run_cognition_delegation(
            query=query,
            actor_reference=actor_reference,
            actor_type="cluster",
            provider=provider,
            execution_id=execution_id,
            trace_id=trace_id,
            runtime_hub=runtime_hub,
            repo_root=repo_root,
            provider_transport=provider_transport,
        )