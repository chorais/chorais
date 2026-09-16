"""Provenance certification tests (CEIT-2.8.4.9).

Tests enriching provenance chains with certification metadata.
"""

import pytest
from datetime import datetime, timezone, timedelta
from chorais.runtime.provenance_certification import (
    CertificationProvenanceEntry,
    CertificationProvenanceChain,
    ProvenanceEnricher,
)


class TestCertificationProvenanceEntry:
    """Test certified provenance entry."""

    def test_create_entry(self):
        """Create provenance entry."""
        entry = CertificationProvenanceEntry(
            entry_id="entry_1",
            operation_id="op_123",
            timestamp=datetime.now(timezone.utc).isoformat(),
            operator_id="user_123",
            operation_type="READ",
            certificate_id="cert_456",
            certificate_issuer="backend",
        )

        assert entry.entry_id == "entry_1"
        assert entry.operator_id == "user_123"
        assert entry.certificate_id == "cert_456"

    def test_entry_immutability(self):
        """Test entry is frozen."""
        entry = CertificationProvenanceEntry(
            entry_id="entry_1",
            operation_id="op_123",
            timestamp=datetime.now(timezone.utc).isoformat(),
            operator_id="user_123",
            operation_type="READ",
        )

        with pytest.raises(Exception):  # FrozenInstanceError
            entry.entry_id = "modified"

    def test_entry_to_dict(self):
        """Test serializing entry to dict."""
        entry = CertificationProvenanceEntry(
            entry_id="entry_1",
            operation_id="op_123",
            timestamp=datetime.now(timezone.utc).isoformat(),
            operator_id="user_123",
            operation_type="READ",
            certificate_id="cert_456",
            governance_decision="APPROVED",
            governance_certified=True,
        )

        entry_dict = entry.to_dict()

        assert entry_dict["entry_id"] == "entry_1"
        assert entry_dict["certificate_id"] == "cert_456"
        assert entry_dict["governance_certified"] is True

    def test_compute_entry_hash_deterministic(self):
        """Test entry hash is deterministic."""
        now = datetime(2026, 1, 1, 0, 0, 0, tzinfo=timezone.utc).isoformat()

        entry1 = CertificationProvenanceEntry(
            entry_id="entry_1",
            operation_id="op_123",
            timestamp=now,
            operator_id="user_123",
            operation_type="READ",
            certificate_id="cert_456",
        )

        entry2 = CertificationProvenanceEntry(
            entry_id="entry_1",
            operation_id="op_123",
            timestamp=now,
            operator_id="user_123",
            operation_type="READ",
            certificate_id="cert_456",
        )

        hash1 = entry1.compute_hash()
        hash2 = entry2.compute_hash()

        assert hash1 == hash2
        assert len(hash1) == 64  # SHA-256 hex

    def test_with_hash(self):
        """Test creating entry with hash."""
        entry = CertificationProvenanceEntry(
            entry_id="entry_1",
            operation_id="op_123",
            timestamp=datetime.now(timezone.utc).isoformat(),
            operator_id="user_123",
            operation_type="READ",
        )

        with_hash = entry.with_hash()

        assert with_hash.entry_hash is not None
        assert len(with_hash.entry_hash) == 64
        assert with_hash.entry_hash == entry.compute_hash()

    def test_entry_chaining_with_previous_hash(self):
        """Test entry can chain with previous entry hash."""
        entry1 = CertificationProvenanceEntry(
            entry_id="entry_1",
            operation_id="op_1",
            timestamp=datetime.now(timezone.utc).isoformat(),
            operator_id="user_123",
            operation_type="READ",
        ).with_hash()

        entry2 = CertificationProvenanceEntry(
            entry_id="entry_2",
            operation_id="op_2",
            timestamp=datetime.now(timezone.utc).isoformat(),
            operator_id="user_123",
            operation_type="WRITE",
            previous_entry_hash=entry1.entry_hash,
        ).with_hash()

        assert entry2.previous_entry_hash == entry1.entry_hash


class TestCertificationProvenanceChain:
    """Test certified provenance chain."""

    def test_create_chain(self):
        """Create provenance chain."""
        chain = CertificationProvenanceChain(
            chain_id="chain_1",
            subsystem="backend",
            created_at=datetime.now(timezone.utc).isoformat(),
        )

        assert chain.chain_id == "chain_1"
        assert chain.subsystem == "backend"
        assert len(chain.entries) == 0

    def test_chain_to_dict(self):
        """Test serializing chain to dict."""
        entry = CertificationProvenanceEntry(
            entry_id="entry_1",
            operation_id="op_123",
            timestamp=datetime.now(timezone.utc).isoformat(),
            operator_id="user_123",
            operation_type="READ",
        ).with_hash()

        chain = CertificationProvenanceChain(
            chain_id="chain_1",
            subsystem="backend",
            entries=[entry],
            entry_count=1,
        )

        chain_dict = chain.to_dict()

        assert chain_dict["chain_id"] == "chain_1"
        assert len(chain_dict["entries"]) == 1
        assert chain_dict["entry_count"] == 1

    def test_compute_chain_hash_deterministic(self):
        """Test chain hash is deterministic."""
        now = datetime(2026, 1, 1, 0, 0, 0, tzinfo=timezone.utc).isoformat()

        entry = CertificationProvenanceEntry(
            entry_id="entry_1",
            operation_id="op_123",
            timestamp=now,
            operator_id="user_123",
            operation_type="READ",
        ).with_hash()

        chain1 = CertificationProvenanceChain(
            chain_id="chain_1",
            subsystem="backend",
            entries=[entry],
            created_at=now,
            entry_count=1,
        )

        chain2 = CertificationProvenanceChain(
            chain_id="chain_1",
            subsystem="backend",
            entries=[entry],
            created_at=now,
            entry_count=1,
        )

        hash1 = chain1.compute_chain_hash()
        hash2 = chain2.compute_chain_hash()

        assert hash1 == hash2
        assert len(hash1) == 64

    def test_with_chain_hash(self):
        """Test creating chain with hash."""
        entry = CertificationProvenanceEntry(
            entry_id="entry_1",
            operation_id="op_123",
            timestamp=datetime.now(timezone.utc).isoformat(),
            operator_id="user_123",
            operation_type="READ",
        ).with_hash()

        chain = CertificationProvenanceChain(
            chain_id="chain_1",
            subsystem="backend",
            entries=[entry],
            entry_count=1,
        )

        with_hash = chain.with_chain_hash()

        assert with_hash.chain_hash is not None
        assert len(with_hash.chain_hash) == 64

    def test_verify_chain_integrity_valid(self):
        """Test verifying valid chain integrity."""
        entry1 = CertificationProvenanceEntry(
            entry_id="entry_1",
            operation_id="op_1",
            timestamp=datetime.now(timezone.utc).isoformat(),
            operator_id="user_123",
            operation_type="READ",
        ).with_hash()

        entry2 = CertificationProvenanceEntry(
            entry_id="entry_2",
            operation_id="op_2",
            timestamp=datetime.now(timezone.utc).isoformat(),
            operator_id="user_123",
            operation_type="WRITE",
            previous_entry_hash=entry1.entry_hash,
        ).with_hash()

        chain = CertificationProvenanceChain(
            chain_id="chain_1",
            subsystem="backend",
            entries=[entry1, entry2],
            entry_count=2,
        )

        assert chain.verify_chain_integrity() is True

    def test_verify_chain_integrity_broken_link(self):
        """Test chain integrity fails with broken hash link."""
        entry1 = CertificationProvenanceEntry(
            entry_id="entry_1",
            operation_id="op_1",
            timestamp=datetime.now(timezone.utc).isoformat(),
            operator_id="user_123",
            operation_type="READ",
        ).with_hash()

        entry2 = CertificationProvenanceEntry(
            entry_id="entry_2",
            operation_id="op_2",
            timestamp=datetime.now(timezone.utc).isoformat(),
            operator_id="user_123",
            operation_type="WRITE",
            previous_entry_hash="wrong_hash_123",  # Broken link
        ).with_hash()

        chain = CertificationProvenanceChain(
            chain_id="chain_1",
            subsystem="backend",
            entries=[entry1, entry2],
            entry_count=2,
        )

        assert chain.verify_chain_integrity() is False


class TestProvenanceEnricher:
    """Test provenance enricher."""

    def test_create_certified_entry(self):
        """Test creating certified entry via enricher."""
        entry = ProvenanceEnricher.create_certified_entry(
            entry_id="entry_1",
            operation_id="op_123",
            operator_id="user_123",
            operation_type="READ",
            certificate_id="cert_456",
            governance_decision="APPROVED",
        )

        assert entry.entry_id == "entry_1"
        assert entry.entry_hash is not None
        assert entry.certificate_id == "cert_456"
        assert entry.governance_decision == "APPROVED"

    def test_create_certified_chain(self):
        """Test creating certified chain via enricher."""
        entry = ProvenanceEnricher.create_certified_entry(
            entry_id="entry_1",
            operation_id="op_123",
            operator_id="user_123",
            operation_type="READ",
        )

        chain = ProvenanceEnricher.create_certified_chain(
            chain_id="chain_1",
            subsystem="backend",
            entries=[entry],
            chain_certificate_id="chain_cert_123",
        )

        assert chain.chain_id == "chain_1"
        assert chain.chain_hash is not None
        assert len(chain.entries) == 1
        assert chain.chain_certificate_id == "chain_cert_123"

    def test_append_entry_to_chain(self):
        """Test appending entry to chain."""
        entry1 = ProvenanceEnricher.create_certified_entry(
            entry_id="entry_1",
            operation_id="op_1",
            operator_id="user_123",
            operation_type="READ",
        )

        chain = ProvenanceEnricher.create_certified_chain(
            chain_id="chain_1",
            subsystem="backend",
            entries=[entry1],
        )

        entry2 = ProvenanceEnricher.create_certified_entry(
            entry_id="entry_2",
            operation_id="op_2",
            operator_id="user_123",
            operation_type="WRITE",
        )

        updated_chain = ProvenanceEnricher.append_entry_to_chain(chain, entry2)

        assert len(updated_chain.entries) == 2
        assert updated_chain.entries[1].previous_entry_hash == entry1.entry_hash
        assert updated_chain.verify_chain_integrity() is True

    def test_verify_chain_integrity_via_enricher(self):
        """Test verifying chain integrity via enricher."""
        entry1 = ProvenanceEnricher.create_certified_entry(
            entry_id="entry_1",
            operation_id="op_1",
            operator_id="user_123",
            operation_type="READ",
        )

        chain = ProvenanceEnricher.create_certified_chain(
            chain_id="chain_1",
            subsystem="backend",
            entries=[entry1],
        )

        entry2 = ProvenanceEnricher.create_certified_entry(
            entry_id="entry_2",
            operation_id="op_2",
            operator_id="user_123",
            operation_type="WRITE",
        )

        updated_chain = ProvenanceEnricher.append_entry_to_chain(chain, entry2)

        assert ProvenanceEnricher.verify_chain_integrity(updated_chain) is True


class TestProvenanceCertificationIntegration:
    """Test end-to-end provenance certification."""

    def test_multi_entry_chain_with_governance(self):
        """Test building multi-entry chain with governance."""
        # Start with first entry
        entry1 = ProvenanceEnricher.create_certified_entry(
            entry_id="entry_0",
            operation_id="op_0",
            operator_id="user_123",
            operation_type="READ",
            certificate_id="cert_0",
            governance_decision="APPROVED",
        )

        chain = ProvenanceEnricher.create_certified_chain(
            chain_id="chain_1",
            subsystem="backend",
            entries=[entry1],
            chain_certificate_id="chain_cert_root",
        )

        # Append second entry
        entry2 = ProvenanceEnricher.create_certified_entry(
            entry_id="entry_1",
            operation_id="op_1",
            operator_id="user_123",
            operation_type="WRITE",
            certificate_id="cert_1",
            governance_decision="CONDITIONAL",
        )
        chain = ProvenanceEnricher.append_entry_to_chain(chain, entry2)

        # Append third entry
        entry3 = ProvenanceEnricher.create_certified_entry(
            entry_id="entry_2",
            operation_id="op_2",
            operator_id="user_123",
            operation_type="DELETE",
            certificate_id="cert_2",
            governance_decision="APPROVED",
        )
        chain = ProvenanceEnricher.append_entry_to_chain(chain, entry3)

        assert len(chain.entries) == 3
        assert chain.verify_chain_integrity() is True
        assert chain.entries[0].governance_decision == "APPROVED"
        assert chain.entries[1].governance_decision == "CONDITIONAL"
        assert chain.entries[2].governance_decision == "APPROVED"

    def test_cross_subsystem_provenance_chain(self):
        """Test provenance chain spanning multiple subsystems."""
        # Backend entry
        backend_entry = ProvenanceEnricher.create_certified_entry(
            entry_id="entry_backend_1",
            operation_id="op_1",
            operator_id="user_123",
            operation_type="READ",
            certificate_id="cert_backend",
        )

        backend_chain = ProvenanceEnricher.create_certified_chain(
            chain_id="chain_backend",
            subsystem="backend",
            entries=[backend_entry],
        )

        # Distributed entry linking to backend
        dist_entry = ProvenanceEnricher.create_certified_entry(
            entry_id="entry_dist_1",
            operation_id="op_1",
            operator_id="system",
            operation_type="ROUTE",
            certificate_id="cert_dist",
            previous_entry_hash=backend_entry.entry_hash,
        )

        dist_chain = ProvenanceEnricher.create_certified_chain(
            chain_id="chain_dist",
            subsystem="distributed",
            entries=[dist_entry],
        )

        # Presence entry linking to distributed
        presence_entry = ProvenanceEnricher.create_certified_entry(
            entry_id="entry_presence_1",
            operation_id="op_1",
            operator_id="user_123",
            operation_type="NOTIFY",
            certificate_id="cert_presence",
            previous_entry_hash=dist_entry.entry_hash,
        )

        presence_chain = ProvenanceEnricher.create_certified_chain(
            chain_id="chain_presence",
            subsystem="presence",
            entries=[presence_entry],
        )

        # All chains should be independently valid
        assert backend_chain.verify_chain_integrity() is True
        assert dist_chain.verify_chain_integrity() is True
        assert presence_chain.verify_chain_integrity() is True

        # Cross-links maintained
        assert dist_entry.previous_entry_hash == backend_entry.entry_hash
        assert presence_entry.previous_entry_hash == dist_entry.entry_hash
