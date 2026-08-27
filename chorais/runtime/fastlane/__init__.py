"""Fastlane Runtime Optimisation (CEIT-2.8.4.10).

Implements hot execution paths for:
- Hot routing (cached RoutePlan + RouteGraph snapshots)
- Hot schema validation (pre-validated schema snapshots)
- Hot envelope processing (pre-serialized deterministic envelope)
- Hot certification (pre-validated certificate chain)
- Hot plugin metadata (TTL-cached plugin manifests)
- Hot provenance (pre-computed provenance chain entries)

All Fastlane paths maintain:
- Deterministic behavior (reproducible results)
- Security guarantees (RBAC, certification, provenance)
- Replayability (audit-safe execution)
"""

from .routing import (
    FastlaneRoutingCache,
    get_fastlane_routing_cache,
    reset_fastlane_routing_cache,
)
from .schema import (
    FastlaneSchemaCache,
    get_fastlane_schema_cache,
    reset_fastlane_schema_cache,
)
from .envelope import (
    FastlaneEnvelopeCache,
    get_fastlane_envelope_cache,
    reset_fastlane_envelope_cache,
)
from .certification import (
    FastlaneCertificationCache,
    get_fastlane_certification_cache,
    reset_fastlane_certification_cache,
)
from .plugin_metadata import (
    FastlanePluginMetadataCache,
    get_fastlane_plugin_metadata_cache,
    reset_fastlane_plugin_metadata_cache,
)
from .provenance import (
    FastlaneProvenanceCache,
    get_fastlane_provenance_cache,
    reset_fastlane_provenance_cache,
)

__all__ = [
    "FastlaneRoutingCache",
    "get_fastlane_routing_cache",
    "reset_fastlane_routing_cache",
    "FastlaneSchemaCache",
    "get_fastlane_schema_cache",
    "reset_fastlane_schema_cache",
    "FastlaneEnvelopeCache",
    "get_fastlane_envelope_cache",
    "reset_fastlane_envelope_cache",
    "FastlaneCertificationCache",
    "get_fastlane_certification_cache",
    "reset_fastlane_certification_cache",
    "FastlanePluginMetadataCache",
    "get_fastlane_plugin_metadata_cache",
    "reset_fastlane_plugin_metadata_cache",
    "FastlaneProvenanceCache",
    "get_fastlane_provenance_cache",
    "reset_fastlane_provenance_cache",
]
