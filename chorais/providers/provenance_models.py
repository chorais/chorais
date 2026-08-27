"""
Provider Provenance Models — CEIT-2.8.6
Frozen dataclasses for provider provenance chain, events, signatures,
and replay functionality.
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Dict, List, Optional
import json


@dataclass(frozen=True)
class ProviderProvenanceEvent:
    """Provenance event for provider action."""
    event_id: str
    provider_id: str
    event_type: str  # invocation, configuration_change, certification_update, etc.
    timestamp_utc: str
    actor: str  # User/system that triggered the event
    action_type: str
    details: Dict[str, str]
    result_status: str  # success, failure, partial
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        return json.dumps(asdict(self), sort_keys=True)


@dataclass(frozen=True)
class ProviderProvenanceSignature:
    """Cryptographic signature for provenance event."""
    signature_id: str
    event_id: str
    signer: str
    signature_algorithm: str  # HMAC-SHA256, RSA-SHA256
    signature_value: str
    public_key_id: str
    signed_at: str
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        return json.dumps(asdict(self), sort_keys=True)


@dataclass(frozen=True)
class ProviderProvenanceChainEntry:
    """Single entry in provider provenance chain."""
    entry_id: str
    provider_id: str
    event: ProviderProvenanceEvent
    signature: ProviderProvenanceSignature
    previous_entry_id: Optional[str]  # Hash reference to previous entry (None for genesis)
    chain_index: int
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        data = {
            'entry_id': self.entry_id,
            'provider_id': self.provider_id,
            'event': json.loads(self.event.to_json()),
            'signature': json.loads(self.signature.to_json()),
            'previous_entry_id': self.previous_entry_id,
            'chain_index': self.chain_index,
        }
        return json.dumps(data, sort_keys=True)


@dataclass(frozen=True)
class ProviderProvenanceChain:
    """Complete provenance chain for provider."""
    chain_id: str
    provider_id: str
    entries: List[ProviderProvenanceChainEntry]
    genesis_entry_id: str
    current_head_id: str
    chain_length: int
    created_at: str
    last_updated: str
    integrity_status: str  # intact, compromised, partial
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        data = {
            'chain_id': self.chain_id,
            'provider_id': self.provider_id,
            'entries': [json.loads(e.to_json()) for e in self.entries],
            'genesis_entry_id': self.genesis_entry_id,
            'current_head_id': self.current_head_id,
            'chain_length': self.chain_length,
            'created_at': self.created_at,
            'last_updated': self.last_updated,
            'integrity_status': self.integrity_status,
        }
        return json.dumps(data, sort_keys=True)


@dataclass(frozen=True)
class ProviderProvenanceReplayRecord:
    """Record of provenance chain replay."""
    replay_id: str
    provider_id: str
    chain_id: str
    replay_start_index: int
    replay_end_index: int
    events_replayed: int
    replay_status: str  # success, partial_success, failure
    verification_passed: bool
    replayed_at: str
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        return json.dumps(asdict(self), sort_keys=True)


@dataclass(frozen=True)
class ProviderProvenanceSummary:
    """Summary of provider provenance."""
    provider_id: str
    total_events: int
    chain_length: int
    integrity_score: float  # 0-100%, percentage of valid signatures
    last_event_timestamp: str
    verified_events_count: int
    unverified_events_count: int
    chain_integrity: str  # intact, compromised, unknown
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        return json.dumps(asdict(self), sort_keys=True)
