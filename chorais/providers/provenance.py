"""
Provider Provenance Engine — CEIT-2.8.6
Handles provider provenance chain management, event recording, signature verification,
and chain replay.
"""

from datetime import datetime, timezone
from typing import Dict, List, Optional, Tuple
import uuid
import hmac
import hashlib
import json

from chorais.providers.provenance_models import (
    ProviderProvenanceEvent, ProviderProvenanceSignature, ProviderProvenanceChainEntry,
    ProviderProvenanceChain, ProviderProvenanceReplayRecord, ProviderProvenanceSummary,
)


class ProviderProvenanceEngine:
    """Engine for provider provenance management."""
    
    def __init__(self):
        """Initialize provenance engine."""
        self.chains: Dict[str, ProviderProvenanceChain] = {}
        self.events: Dict[str, List[ProviderProvenanceEvent]] = {}
        self.signatures: Dict[str, List[ProviderProvenanceSignature]] = {}
        self.replays: Dict[str, List[ProviderProvenanceReplayRecord]] = {}
    
    def create_chain(self, provider_id: str) -> ProviderProvenanceChain:
        """Create new provenance chain for provider."""
        chain_id = f"chain_{uuid.uuid4().hex[:12]}"
        genesis_id = f"entry_{uuid.uuid4().hex[:12]}"
        now = datetime.now(timezone.utc).isoformat() + "Z"
        
        # Create genesis entry
        genesis_event = ProviderProvenanceEvent(
            event_id=f"event_{uuid.uuid4().hex[:12]}",
            provider_id=provider_id,
            event_type="chain_genesis",
            timestamp_utc=now,
            actor="system",
            action_type="chain_creation",
            details={"chain_id": chain_id},
            result_status="success",
        )
        
        genesis_sig = ProviderProvenanceSignature(
            signature_id=f"sig_{uuid.uuid4().hex[:12]}",
            event_id=genesis_event.event_id,
            signer="system",
            signature_algorithm="HMAC-SHA256",
            signature_value=hmac.new(
                b"chorais-prov-key",
                genesis_event.to_json().encode(),
                hashlib.sha256
            ).hexdigest(),
            public_key_id=f"key_{uuid.uuid4().hex[:8]}",
            signed_at=now,
        )
        
        genesis_entry = ProviderProvenanceChainEntry(
            entry_id=genesis_id,
            provider_id=provider_id,
            event=genesis_event,
            signature=genesis_sig,
            previous_entry_id=None,
            chain_index=0,
        )
        
        chain = ProviderProvenanceChain(
            chain_id=chain_id,
            provider_id=provider_id,
            entries=[genesis_entry],
            genesis_entry_id=genesis_id,
            current_head_id=genesis_id,
            chain_length=1,
            created_at=now,
            last_updated=now,
            integrity_status="intact",
        )
        
        self.chains[chain_id] = chain
        self.events[provider_id] = [genesis_event]
        self.signatures[genesis_event.event_id] = [genesis_sig]
        
        return chain
    
    def record_event(
        self,
        provider_id: str,
        event_type: str,
        action_type: str,
        actor: str,
        details: Dict[str, str],
    ) -> ProviderProvenanceChainEntry:
        """Record provenance event for provider."""
        # Find or create chain
        chain = None
        for c in self.chains.values():
            if c.provider_id == provider_id:
                chain = c
                break
        
        if not chain:
            chain = self.create_chain(provider_id)
        
        now = datetime.now(timezone.utc).isoformat() + "Z"
        event_id = f"event_{uuid.uuid4().hex[:12]}"
        
        # Create event
        event = ProviderProvenanceEvent(
            event_id=event_id,
            provider_id=provider_id,
            event_type=event_type,
            timestamp_utc=now,
            actor=actor,
            action_type=action_type,
            details=details,
            result_status="success",
        )
        
        # Create signature
        sig_id = f"sig_{uuid.uuid4().hex[:12]}"
        signature = ProviderProvenanceSignature(
            signature_id=sig_id,
            event_id=event_id,
            signer=actor,
            signature_algorithm="HMAC-SHA256",
            signature_value=hmac.new(
                b"chorais-prov-key",
                event.to_json().encode(),
                hashlib.sha256
            ).hexdigest(),
            public_key_id=f"key_{uuid.uuid4().hex[:8]}",
            signed_at=now,
        )
        
        # Create chain entry
        entry_id = f"entry_{uuid.uuid4().hex[:12]}"
        entry = ProviderProvenanceChainEntry(
            entry_id=entry_id,
            provider_id=provider_id,
            event=event,
            signature=signature,
            previous_entry_id=chain.current_head_id,
            chain_index=chain.chain_length,
        )
        
        # Update chain
        updated_chain = ProviderProvenanceChain(
            chain_id=chain.chain_id,
            provider_id=chain.provider_id,
            entries=chain.entries + [entry],
            genesis_entry_id=chain.genesis_entry_id,
            current_head_id=entry_id,
            chain_length=chain.chain_length + 1,
            created_at=chain.created_at,
            last_updated=now,
            integrity_status="intact",
        )
        
        self.chains[chain.chain_id] = updated_chain
        
        if provider_id not in self.events:
            self.events[provider_id] = []
        self.events[provider_id].append(event)
        
        if event_id not in self.signatures:
            self.signatures[event_id] = []
        self.signatures[event_id].append(signature)
        
        return entry
    
    def verify_signature(self, event_id: str, signature_value: str) -> bool:
        """Verify provenance signature."""
        for event_list in self.events.values():
            for event in event_list:
                if event.event_id == event_id:
                    expected_sig = hmac.new(
                        b"chorais-prov-key",
                        event.to_json().encode(),
                        hashlib.sha256
                    ).hexdigest()
                    return signature_value == expected_sig
        return False
    
    def verify_chain_integrity(self, chain_id: str) -> Tuple[bool, str]:
        """Verify integrity of provider provenance chain."""
        if chain_id not in self.chains:
            return False, "Chain not found"
        
        chain = self.chains[chain_id]
        verified_count = 0
        
        for entry in chain.entries:
            if self.verify_signature(entry.event.event_id, entry.signature.signature_value):
                verified_count += 1
        
        integrity_percentage = (verified_count / len(chain.entries)) * 100 if chain.entries else 0
        
        if integrity_percentage == 100:
            return True, "Chain integrity verified"
        elif integrity_percentage >= 80:
            return True, f"Chain integrity verified ({integrity_percentage:.1f}%)"
        else:
            return False, f"Chain integrity compromised ({integrity_percentage:.1f}%)"
    
    def replay_chain(
        self,
        provider_id: str,
        start_index: int = 0,
        end_index: Optional[int] = None,
    ) -> ProviderProvenanceReplayRecord:
        """Replay provenance chain."""
        # Find chain
        chain = None
        for c in self.chains.values():
            if c.provider_id == provider_id:
                chain = c
                break
        
        if not chain:
            return None
        
        if end_index is None:
            end_index = chain.chain_length - 1
        
        events_replayed = end_index - start_index + 1
        
        # Verify all entries in range
        verified = 0
        for i in range(start_index, min(end_index + 1, chain.chain_length)):
            if i < len(chain.entries):
                entry = chain.entries[i]
                if self.verify_signature(entry.event.event_id, entry.signature.signature_value):
                    verified += 1
        
        verification_passed = verified == events_replayed
        replay_status = "success" if verification_passed else "partial_success"
        
        replay_id = f"replay_{uuid.uuid4().hex[:12]}"
        now = datetime.now(timezone.utc).isoformat() + "Z"
        
        replay = ProviderProvenanceReplayRecord(
            replay_id=replay_id,
            provider_id=provider_id,
            chain_id=chain.chain_id,
            replay_start_index=start_index,
            replay_end_index=end_index,
            events_replayed=events_replayed,
            replay_status=replay_status,
            verification_passed=verification_passed,
            replayed_at=now,
        )
        
        if provider_id not in self.replays:
            self.replays[provider_id] = []
        self.replays[provider_id].append(replay)
        
        return replay
    
    def get_provider_summary(self, provider_id: str) -> Optional[ProviderProvenanceSummary]:
        """Get provenance summary for provider."""
        if provider_id not in self.events:
            return None
        
        events = self.events[provider_id]
        
        # Find chain
        chain = None
        for c in self.chains.values():
            if c.provider_id == provider_id:
                chain = c
                break
        
        if not chain:
            return None
        
        # Verify signatures
        verified_count = sum(
            1 for entry in chain.entries
            if self.verify_signature(entry.event.event_id, entry.signature.signature_value)
        )
        
        integrity_score = (verified_count / len(chain.entries) * 100) if chain.entries else 0
        
        chain_integrity = "intact" if integrity_score == 100 else ("compromised" if integrity_score < 80 else "unknown")
        
        last_event_timestamp = events[-1].timestamp_utc if events else chain.created_at
        
        return ProviderProvenanceSummary(
            provider_id=provider_id,
            total_events=len(events),
            chain_length=chain.chain_length,
            integrity_score=integrity_score,
            last_event_timestamp=last_event_timestamp,
            verified_events_count=verified_count,
            unverified_events_count=len(chain.entries) - verified_count,
            chain_integrity=chain_integrity,
        )


from typing import Tuple

# Global singleton
_provenance_engine: Optional[ProviderProvenanceEngine] = None

def get_provenance_engine() -> ProviderProvenanceEngine:
    """Get global provenance engine."""
    global _provenance_engine
    if _provenance_engine is None:
        _provenance_engine = ProviderProvenanceEngine()
    return _provenance_engine
