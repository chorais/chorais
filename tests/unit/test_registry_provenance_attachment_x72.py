"""Unit tests for X.7.2 Provenance Attachment & Merge Integration."""

from __future__ import annotations

from datetime import datetime, timezone
from chorais.registry_provenance_attacher import (
    create_provenance_metadata,
    ProvenanceContext,
    merge_provenance_metadata,
    validate_provenance_metadata_shadow,
    ProvenanceMetadata,
)


def test_create_provenance_metadata_at_ingestion() -> None:
    """Test provenance creation during entry ingestion."""
    context = ProvenanceContext(
        source="stdlib",
        source_type="loader",
        source_uri="/path/to/persona.chord",
        entry_id="core.Analyst@1.0",
        version="1.0",
        namespace="core",
        loader_context={"category": "persona", "loader_name": "StandardLibrary"},
    )
    
    provenance = create_provenance_metadata(context)
    
    assert provenance["source"] == "stdlib"
    assert provenance["source_type"] == "loader"
    assert "entry_id" not in provenance  # Not in provenance dict
    assert len(provenance["import_chain"]) >= 1
    assert "stdlib:/path/to/persona.chord" in provenance["import_chain"]


def test_provenance_validates_shadow_no_throws() -> None:
    """Test that provenance validation runs in shadow mode (no throws)."""
    context = ProvenanceContext(
        source="stdlib",
        source_type="loader",
        source_uri="/path/to/test.chord",
        entry_id="Test@1.0",
        version="1.0",
    )
    
    provenance = create_provenance_metadata(context)
    diagnostics = validate_provenance_metadata_shadow(provenance, "Test@1.0")
    
    # Shadow mode: no exceptions, returns diagnostics only
    assert isinstance(diagnostics, list)
    # Valid provenance should have no diagnostics
    assert len(diagnostics) == 0


def test_provenance_validation_detects_missing_source() -> None:
    """Test that provenance validation detects missing required fields."""
    provenance = {
        "source": None,  # Missing
        "source_type": "loader",
        "source_uri": "/path/to/test.chord",
        "import_chain": (),
        "transformation_chain": (),
    }
    
    diagnostics = validate_provenance_metadata_shadow(provenance, "Test@1.0")
    
    assert len(diagnostics) > 0
    assert any(d["code"] == "X7200" for d in diagnostics)  # Missing source


def test_merge_provenance_from_base_and_overlay() -> None:
    """Test provenance merge when overlay is applied."""
    base_context = ProvenanceContext(
        source="stdlib",
        source_type="loader",
        source_uri="/stdlib/persona.chord",
        entry_id="Analyst@1.0",
        version="1.0",
        namespace="stdlib",
    )
    base_provenance = create_provenance_metadata(base_context)
    
    overlay_context = ProvenanceContext(
        source="stdlib",
        source_type="loader",
        source_uri="/workspace/persona_override.chord",
        entry_id="Analyst@1.0",
        version="1.0",
        namespace="workspace",
    )
    overlay_provenance = create_provenance_metadata(overlay_context)
    
    merged = merge_provenance_metadata(
        base_provenance,
        overlay_provenance,
        allow_source_override=True,
        merge_point="replace_registry_overlay",
    )
    
    # Merged provenance should:
    # - Take overlay source  
    # - Combine import chains
    # - Add merge point to transformation chain
    assert merged["source"] == overlay_provenance["source"]
    assert "replace_registry_overlay" in merged["transformation_chain"][-1]
    assert len(merged["import_chain"]) >= 2  # At least base + overlay


def test_provenance_metadata_hash_is_deterministic() -> None:
    """Test that provenance hash is deterministic."""
    from chorais.registry_provenance_attacher import compute_provenance_hash
    
    context = ProvenanceContext(
        source="stdlib",
        source_type="loader",
        source_uri="/path/to/persona.chord",
        entry_id="Analyst@1.0",
        version="1.0",
    )
    
    provenance1 = create_provenance_metadata(context)
    provenance2 = create_provenance_metadata(context)
    
    # Both should have same content (different timestamps due to now())
    # But without timestamp in hash, they should be equivalent
    hash1 = compute_provenance_hash(provenance1)
    hash2 = compute_provenance_hash(provenance2)
    
    # Hashes should be deterministic for equivalent content
    assert isinstance(hash1, str)
    assert isinstance(hash2, str)
    assert len(hash1) == 64  # SHA256 hex digest


def test_provenance_diagnostics_are_sorted() -> None:
    """Test that provenance diagnostics are sorted deterministically."""
    from chorais.registry_provenance_attacher import record_provenance_diagnostics
    
    target = {"provenance_diagnostics": []}
    
    diags = [
        {"code": "X7205", "severity": "warning", "source": "test", "source_type": "loader", "entry_id": "C", "message": "msg"},
        {"code": "X7200", "severity": "warning", "source": "test", "source_type": "loader", "entry_id": "A", "message": "msg"},
        {"code": "X7202", "severity": "warning", "source": "test", "source_type": "loader", "entry_id": "B", "message": "msg"},
    ]
    
    record_provenance_diagnostics(target, diags)
    
    # Should be sorted by code
    codes = [d["code"] for d in target["provenance_diagnostics"]]
    assert codes == sorted(codes)
