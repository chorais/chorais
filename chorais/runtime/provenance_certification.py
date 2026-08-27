"""Provenance chain enrichment with certification metadata (CEIT-2.8.4.9).

Extends provenance chains to include certificate and integrity metadata.
"""

import hashlib
import json
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional
from datetime import datetime, timezone


@dataclass(frozen=True)
class CertificationProvenanceEntry:
    """Single provenance entry enriched with certification."""

    # Base provenance fields
    entry_id: str
    operation_id: str
    timestamp: str  # ISO format UTC
    operator_id: str
    operation_type: str
    
    # Certificate binding
    certificate_id: Optional[str] = None
    certificate_issuer: Optional[str] = None
    certificate_signature: Optional[str] = None
    
    # Integrity metadata
    entry_hash: Optional[str] = None  # SHA-256 of entry
    previous_entry_hash: Optional[str] = None  # Hash of previous entry (chain link)
    
    # Governance metadata
    governance_decision: Optional[str] = None
    governance_certified: bool = False
    
    def to_dict(self, include_hash: bool = True) -> Dict:
        """Serialize to dict."""
        data = {
            "entry_id": self.entry_id,
            "operation_id": self.operation_id,
            "timestamp": self.timestamp,
            "operator_id": self.operator_id,
            "operation_type": self.operation_type,
            "certificate_id": self.certificate_id,
            "certificate_issuer": self.certificate_issuer,
            "certificate_signature": self.certificate_signature,
            "previous_entry_hash": self.previous_entry_hash,
            "governance_decision": self.governance_decision,
            "governance_certified": self.governance_certified,
        }
        
        if include_hash:
            data["entry_hash"] = self.entry_hash
        
        return data

    def compute_hash(self) -> str:
        """Compute deterministic SHA-256 hash of entry."""
        entry_dict = self.to_dict(include_hash=False)
        entry_json = json.dumps(entry_dict, sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(entry_json.encode()).hexdigest()

    def with_hash(self) -> "CertificationProvenanceEntry":
        """Return copy with computed hash."""
        entry_hash = self.compute_hash()
        return CertificationProvenanceEntry(
            entry_id=self.entry_id,
            operation_id=self.operation_id,
            timestamp=self.timestamp,
            operator_id=self.operator_id,
            operation_type=self.operation_type,
            certificate_id=self.certificate_id,
            certificate_issuer=self.certificate_issuer,
            certificate_signature=self.certificate_signature,
            entry_hash=entry_hash,
            previous_entry_hash=self.previous_entry_hash,
            governance_decision=self.governance_decision,
            governance_certified=self.governance_certified,
        )


@dataclass(frozen=True)
class CertificationProvenanceChain:
    """Complete provenance chain enriched with certification."""

    chain_id: str
    subsystem: str  # backend, presence, distributed
    entries: List[CertificationProvenanceEntry] = field(default_factory=list)
    chain_hash: Optional[str] = None  # Hash of entire chain
    created_at: Optional[str] = None
    
    # Chain certification
    chain_certificate_id: Optional[str] = None
    chain_signature: Optional[str] = None
    
    # Metadata
    entry_count: int = 0
    
    def to_dict(self, include_hash: bool = True) -> Dict:
        """Serialize to dict."""
        data = {
            "chain_id": self.chain_id,
            "subsystem": self.subsystem,
            "entries": [entry.to_dict(include_hash=True) for entry in self.entries],
            "created_at": self.created_at,
            "chain_certificate_id": self.chain_certificate_id,
            "chain_signature": self.chain_signature,
            "entry_count": self.entry_count,
        }
        
        if include_hash:
            data["chain_hash"] = self.chain_hash
        
        return data

    def compute_chain_hash(self) -> str:
        """Compute deterministic hash of entire chain."""
        chain_dict = self.to_dict(include_hash=False)
        chain_json = json.dumps(chain_dict, sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(chain_json.encode()).hexdigest()

    def with_chain_hash(self) -> "CertificationProvenanceChain":
        """Return copy with computed chain hash."""
        chain_hash = self.compute_chain_hash()
        return CertificationProvenanceChain(
            chain_id=self.chain_id,
            subsystem=self.subsystem,
            entries=self.entries,
            chain_hash=chain_hash,
            created_at=self.created_at,
            chain_certificate_id=self.chain_certificate_id,
            chain_signature=self.chain_signature,
            entry_count=self.entry_count,
        )

    def verify_chain_integrity(self) -> bool:
        """Verify chain integrity by checking sequential hashes."""
        for i in range(1, len(self.entries)):
            current = self.entries[i]
            previous = self.entries[i - 1]
            
            # Current entry should link to previous entry hash
            if current.previous_entry_hash != previous.entry_hash:
                return False
            
            # Verify current entry hash
            if current.entry_hash != current.compute_hash():
                return False
        
        return True


class ProvenanceEnricher:
    """Enriches provenance chains with certification metadata."""

    @staticmethod
    def create_certified_entry(
        entry_id: str,
        operation_id: str,
        operator_id: str,
        operation_type: str,
        certificate_id: Optional[str] = None,
        certificate_issuer: Optional[str] = None,
        certificate_signature: Optional[str] = None,
        governance_decision: Optional[str] = None,
        previous_entry_hash: Optional[str] = None,
    ) -> CertificationProvenanceEntry:
        """Create certified provenance entry."""
        entry = CertificationProvenanceEntry(
            entry_id=entry_id,
            operation_id=operation_id,
            timestamp=datetime.now(timezone.utc).isoformat(),
            operator_id=operator_id,
            operation_type=operation_type,
            certificate_id=certificate_id,
            certificate_issuer=certificate_issuer,
            certificate_signature=certificate_signature,
            previous_entry_hash=previous_entry_hash,
            governance_decision=governance_decision,
        )
        
        return entry.with_hash()

    @staticmethod
    def create_certified_chain(
        chain_id: str,
        subsystem: str,
        entries: Optional[List[CertificationProvenanceEntry]] = None,
        chain_certificate_id: Optional[str] = None,
    ) -> CertificationProvenanceChain:
        """Create certified provenance chain."""
        entries_list = entries or []
        chain = CertificationProvenanceChain(
            chain_id=chain_id,
            subsystem=subsystem,
            entries=entries_list,
            created_at=datetime.now(timezone.utc).isoformat(),
            chain_certificate_id=chain_certificate_id,
            entry_count=len(entries_list),
        )
        
        return chain.with_chain_hash()

    @staticmethod
    def append_entry_to_chain(
        chain: CertificationProvenanceChain,
        entry: CertificationProvenanceEntry,
        chain_certificate_id: Optional[str] = None,
    ) -> CertificationProvenanceChain:
        """Append entry to chain, maintaining hash chain."""
        # Update entry to link to last entry in chain
        last_entry = chain.entries[-1] if chain.entries else None
        previous_hash = last_entry.entry_hash if last_entry else None
        
        updated_entry = CertificationProvenanceEntry(
            entry_id=entry.entry_id,
            operation_id=entry.operation_id,
            timestamp=entry.timestamp,
            operator_id=entry.operator_id,
            operation_type=entry.operation_type,
            certificate_id=entry.certificate_id,
            certificate_issuer=entry.certificate_issuer,
            certificate_signature=entry.certificate_signature,
            entry_hash=None,  # Will be recomputed
            previous_entry_hash=previous_hash,
            governance_decision=entry.governance_decision,
            governance_certified=entry.governance_certified,
        )
        
        # Recompute hash with the new previous_entry_hash
        updated_entry = updated_entry.with_hash()
        
        # Create new chain with updated entries
        new_entries = list(chain.entries) + [updated_entry]
        new_chain = CertificationProvenanceChain(
            chain_id=chain.chain_id,
            subsystem=chain.subsystem,
            entries=new_entries,
            created_at=chain.created_at,
            chain_certificate_id=chain_certificate_id or chain.chain_certificate_id,
            entry_count=len(new_entries),
        )
        
        return new_chain.with_chain_hash()

    @staticmethod
    def verify_chain_integrity(chain: CertificationProvenanceChain) -> bool:
        """Verify entire chain integrity."""
        return chain.verify_chain_integrity()
