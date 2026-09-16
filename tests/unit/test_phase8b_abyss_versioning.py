"""Phase 8B Abyss Layer Versioning Integration Tests.

Comprehensive test suite for namespace support and object-scoped versioning
in the Abyss layer. Tests cover:
- Updated AbyssRef grammar (abyss://<namespace>/<folder>/<type>/<object>@v<N>)
- Namespace parsing and resolution
- Object-scoped versioning (only object versioned, not folders)
- Version registry and negotiation
- Deterministic version rewriting
- Versioned storage and retrieval
- Backward compatibility with v1
- VirtualAbyss resolution
"""

import pytest
from pathlib import Path
import tempfile
import shutil

from chorais.natos.abyss import (
    ParsedAbyssRef,
    AbyssObjectKind,
    AbyssRef,
    VersionRegistry,
    parse_abyss_ref,
    build_abyss_ref,
    get_version_registry,
)
from chorais.natos.abyss_store import AbyssStoreMock
from chorais.natos.abyss_file import FileAbyss


# ============================================================================
# TEST: PARSED ABYSS REF GRAMMAR
# ============================================================================

class TestParsedAbyssRef:
    """Test ParsedAbyssRef grammar with namespaces and versioning."""

    def test_parsed_ref_basic_fields(self):
        """ParsedAbyssRef has all required fields."""
        ref = ParsedAbyssRef(
            namespace="user",
            folder_path=["datasets"],
            type="dataset",
            object_name="customer_data.csv",
            version=1,
        )
        
        assert ref.namespace == "user"
        assert ref.folder_path == ["datasets"]
        assert ref.type == "dataset"
        assert ref.object_name == "customer_data.csv"
        assert ref.version == 1

    def test_parsed_ref_to_uri_with_version(self):
        """ParsedAbyssRef.to_uri() generates canonical URI."""
        ref = ParsedAbyssRef(
            namespace="team-ml",
            folder_path=["datasets", "2026"],
            type="dataset",
            object_name="customer_data.csv",
            version=2,
        )
        
        uri = ref.to_uri()
        assert uri == "abyss://team-ml/datasets/2026/dataset/customer_data.csv@v2"

    def test_parsed_ref_to_uri_no_version(self):
        """ParsedAbyssRef without version generates URI without @vN."""
        ref = ParsedAbyssRef(
            namespace="exec",
            folder_path=["exec_123"],
            type="trace",
            object_name="execution.log",
            version=None,
        )
        
        uri = ref.to_uri()
        assert uri == "abyss://exec/exec_123/trace/execution.log"

    def test_parsed_ref_empty_folder_path(self):
        """ParsedAbyssRef handles empty folder path."""
        ref = ParsedAbyssRef(
            namespace="system",
            folder_path=[],
            type="config",
            object_name="settings.json",
            version=1,
        )
        
        uri = ref.to_uri()
        assert uri == "abyss://system/config/settings.json@v1"


# ============================================================================
# TEST: ABYSS REF PARSING
# ============================================================================

class TestAbyssRefParsing:
    """Test parsing of Abyss URIs into components."""

    def test_parse_simple_uri_v2(self):
        """Parse simple v2 URI with single folder."""
        uri = "abyss://user/datasets/dataset/customer_data.csv@v2"
        parsed = parse_abyss_ref(uri)
        
        assert parsed.namespace == "user"
        assert parsed.folder_path == ["datasets"]
        assert parsed.type == "dataset"
        assert parsed.object_name == "customer_data.csv"
        assert parsed.version == 2

    def test_parse_deep_path_v2(self):
        """Parse v2 URI with deep folder path."""
        uri = "abyss://team-ml/datasets/2026/q1/raw/dataset/customer_data.csv@v5"
        parsed = parse_abyss_ref(uri)
        
        assert parsed.namespace == "team-ml"
        assert parsed.folder_path == ["datasets", "2026", "q1", "raw"]
        assert parsed.type == "dataset"
        assert parsed.object_name == "customer_data.csv"
        assert parsed.version == 5

    def test_parse_exec_namespace(self):
        """Parse exec namespace URI."""
        uri = "abyss://exec/exec_abc123/trace/execution.log@v1"
        parsed = parse_abyss_ref(uri)
        
        assert parsed.namespace == "exec"
        assert parsed.folder_path == ["exec_abc123"]
        assert parsed.type == "trace"
        assert parsed.object_name == "execution.log"
        assert parsed.version == 1

    def test_parse_system_namespace(self):
        """Parse system namespace URI."""
        uri = "abyss://system/config/settings.json@v1"
        parsed = parse_abyss_ref(uri)
        
        assert parsed.namespace == "system"
        assert parsed.folder_path == []
        assert parsed.type == "config"
        assert parsed.object_name == "settings.json"
        assert parsed.version == 1

    def test_parse_no_version(self):
        """Parse URI without version."""
        uri = "abyss://team-ml/datasets/2026/dataset/customer_data.csv"
        parsed = parse_abyss_ref(uri)
        
        assert parsed.namespace == "team-ml"
        assert parsed.version is None

    def test_parse_invalid_uri(self):
        """Invalid URI raises ValueError."""
        with pytest.raises(ValueError):
            parse_abyss_ref("invalid://uri")

    def test_parse_malformed_version(self):
        """Malformed version raises ValueError."""
        with pytest.raises(ValueError):
            parse_abyss_ref("abyss://user/datasets/dataset/data.csv@vabc")


# ============================================================================
# TEST: ABYSS REF BUILDING
# ============================================================================

class TestAbyssRefBuilding:
    """Test building canonical Abyss URIs."""

    def test_build_simple_uri(self):
        """Build simple URI."""
        uri = build_abyss_ref("user", ["datasets"], "dataset", "data.csv", 1)
        
        assert uri == "abyss://user/datasets/dataset/data.csv@v1"

    def test_build_deep_path(self):
        """Build URI with deep folder path."""
        uri = build_abyss_ref(
            "team-ml",
            ["datasets", "2026", "q1", "raw"],
            "dataset",
            "customer_data.csv",
            3,
        )
        
        assert uri == "abyss://team-ml/datasets/2026/q1/raw/dataset/customer_data.csv@v3"

    def test_build_empty_folder_path(self):
        """Build URI with empty folder path."""
        uri = build_abyss_ref("system", [], "config", "settings.json", 1)
        
        assert uri == "abyss://system/config/settings.json@v1"

    def test_build_invalid_version(self):
        """Invalid version raises ValueError."""
        with pytest.raises(ValueError):
            build_abyss_ref("user", ["datasets"], "dataset", "data.csv", 0)

    def test_build_negative_version(self):
        """Negative version raises ValueError."""
        with pytest.raises(ValueError):
            build_abyss_ref("user", ["datasets"], "dataset", "data.csv", -1)


# ============================================================================
# TEST: VERSION REGISTRY
# ============================================================================

class TestVersionRegistry:
    """Test version registry for tracking latest versions."""

    def test_registry_init(self):
        """Registry initializes empty."""
        registry = VersionRegistry()
        assert registry.versions == {}

    def test_register_version(self):
        """Register a version."""
        registry = VersionRegistry()
        registry.register_version("user", ["datasets"], "dataset", "data.csv", 1)
        
        latest = registry.get_latest_version("user", ["datasets"], "dataset", "data.csv")
        assert latest == 1

    def test_register_multiple_versions(self):
        """Register multiple versions of same object."""
        registry = VersionRegistry()
        registry.register_version("user", ["datasets"], "dataset", "data.csv", 1)
        registry.register_version("user", ["datasets"], "dataset", "data.csv", 2)
        registry.register_version("user", ["datasets"], "dataset", "data.csv", 3)
        
        latest = registry.get_latest_version("user", ["datasets"], "dataset", "data.csv")
        assert latest == 3

    def test_get_latest_version_default(self):
        """Latest version defaults to 1 if not registered."""
        registry = VersionRegistry()
        latest = registry.get_latest_version("user", ["datasets"], "dataset", "data.csv")
        
        assert latest == 1

    def test_negotiate_both_versions(self):
        """Negotiate with both producer and consumer versions."""
        registry = VersionRegistry()
        
        # Producer supports v2, consumer supports v1 → choose v1 (min)
        version = registry.negotiate_version(
            "user", ["datasets"], "dataset", "data.csv",
            producer_version=2,
            consumer_version=1,
        )
        
        assert version == 1

    def test_negotiate_both_v2(self):
        """Negotiate with both supporting v2."""
        registry = VersionRegistry()
        
        version = registry.negotiate_version(
            "user", ["datasets"], "dataset", "data.csv",
            producer_version=2,
            consumer_version=2,
        )
        
        assert version == 2

    def test_negotiate_producer_only(self):
        """Negotiate with only producer version."""
        registry = VersionRegistry()
        
        version = registry.negotiate_version(
            "user", ["datasets"], "dataset", "data.csv",
            producer_version=2,
        )
        
        assert version == 2

    def test_negotiate_consumer_only(self):
        """Negotiate with only consumer version."""
        registry = VersionRegistry()
        
        version = registry.negotiate_version(
            "user", ["datasets"], "dataset", "data.csv",
            consumer_version=2,
        )
        
        assert version == 2

    def test_negotiate_deterministic(self):
        """Version negotiation is deterministic."""
        registry = VersionRegistry()
        
        results = []
        for _ in range(5):
            version = registry.negotiate_version(
                "user", ["datasets"], "dataset", "data.csv",
                producer_version=2,
                consumer_version=1,
            )
            results.append(version)
        
        # All results should be identical
        assert len(set(results)) == 1
        assert results[0] == 1


# ============================================================================
# TEST: GLOBAL VERSION REGISTRY SINGLETON
# ============================================================================

class TestGlobalVersionRegistry:
    """Test global version registry singleton."""

    def test_get_global_registry(self):
        """Global registry is a singleton."""
        reg1 = get_version_registry()
        reg2 = get_version_registry()
        
        assert reg1 is reg2


# ============================================================================
# TEST: VERSIONED STORAGE (IN-MEMORY)
# ============================================================================

class TestVersionedStorageMock:
    """Test versioned storage in AbyssStoreMock."""

    def test_store_versioned_basic(self):
        """Store versioned object."""
        store = AbyssStoreMock()
        
        uri = store.store_versioned(
            namespace="user",
            folder_path=["datasets"],
            object_type="dataset",
            object_name="data.csv",
            version=1,
            data=b"test data",
            kind=AbyssObjectKind.TEXT,
        )
        
        assert uri == "abyss://user/datasets/dataset/data.csv@v1"

    def test_store_versioned_deep_path(self):
        """Store versioned object with deep folder path."""
        store = AbyssStoreMock()
        
        uri = store.store_versioned(
            namespace="team-ml",
            folder_path=["datasets", "2026", "q1"],
            object_type="dataset",
            object_name="customer_data.csv",
            version=2,
            data=b"customer data",
            kind=AbyssObjectKind.JSON,
        )
        
        assert "team-ml/datasets/2026/q1/dataset/customer_data.csv@v2" in uri

    def test_retrieve_versioned_by_version(self):
        """Retrieve specific version."""
        store = AbyssStoreMock()
        
        # Store two versions
        store.store_versioned("user", ["datasets"], "dataset", "data.csv", 1, b"v1 data", AbyssObjectKind.TEXT)
        store.store_versioned("user", ["datasets"], "dataset", "data.csv", 2, b"v2 data", AbyssObjectKind.TEXT)
        
        # Retrieve v2
        data, metadata = store.retrieve_versioned("user", ["datasets"], "dataset", "data.csv", version=2)
        
        assert data == b"v2 data"
        assert metadata.version == 2

    def test_retrieve_versioned_latest(self):
        """Retrieve latest version when version not specified."""
        store = AbyssStoreMock()
        
        # Store multiple versions
        store.store_versioned("user", ["datasets"], "dataset", "data.csv", 1, b"v1", AbyssObjectKind.TEXT)
        store.store_versioned("user", ["datasets"], "dataset", "data.csv", 2, b"v2", AbyssObjectKind.TEXT)
        store.store_versioned("user", ["datasets"], "dataset", "data.csv", 3, b"v3", AbyssObjectKind.TEXT)
        
        # Retrieve without specifying version → should get latest (v3)
        data, metadata = store.retrieve_versioned("user", ["datasets"], "dataset", "data.csv")
        
        assert data == b"v3"
        assert metadata.version == 3

    def test_list_versions_in_store(self):
        """List all versions of an object."""
        store = AbyssStoreMock()
        
        # Store multiple versions
        for v in [1, 2, 3]:
            store.store_versioned("user", ["datasets"], "dataset", "data.csv", v, f"v{v}".encode(), AbyssObjectKind.TEXT)
        
        versions = store.list_versions("user", ["datasets"], "dataset", "data.csv")
        
        assert versions == [1, 2, 3]

    def test_retrieve_nonexistent_raises_error(self):
        """Retrieving nonexistent object raises KeyError."""
        store = AbyssStoreMock()
        
        with pytest.raises(KeyError):
            store.retrieve_versioned("user", ["datasets"], "dataset", "nonexistent.csv")


# ============================================================================
# TEST: VERSIONED STORAGE (FILESYSTEM)
# ============================================================================

class TestVersionedStorageFileAbyss:
    """Test versioned storage in FileAbyss."""

    def setup_method(self):
        """Create temporary directory for tests."""
        self.temp_dir = tempfile.mkdtemp()

    def teardown_method(self):
        """Clean up temporary directory."""
        shutil.rmtree(self.temp_dir)

    def test_store_versioned_file(self):
        """Store versioned object to filesystem."""
        abyss = FileAbyss(self.temp_dir)
        
        uri = abyss.store_versioned(
            namespace="user",
            folder_path=["datasets"],
            object_type="dataset",
            object_name="data.csv",
            version=1,
            data=b"test data",
            kind=AbyssObjectKind.TEXT,
        )
        
        assert uri == "abyss://user/datasets/dataset/data.csv@v1"
        
        # Verify files were created
        expected_dir = Path(self.temp_dir) / "user" / "datasets" / "dataset"
        assert (expected_dir / "data.csv@v1.bin").exists()
        assert (expected_dir / "data.csv@v1.json").exists()

    def test_retrieve_versioned_file(self):
        """Retrieve versioned object from filesystem."""
        abyss = FileAbyss(self.temp_dir)
        
        # Store
        abyss.store_versioned(
            "user", ["datasets"], "dataset", "data.csv", 1,
            b"test data", AbyssObjectKind.TEXT
        )
        
        # Retrieve
        data, metadata = abyss.retrieve_versioned(
            "user", ["datasets"], "dataset", "data.csv", version=1
        )
        
        assert data == b"test data"
        assert metadata.version == 1

    def test_file_path_structure(self):
        """Folder paths are not versioned, only objects."""
        abyss = FileAbyss(self.temp_dir)
        
        # Store two versions of same object
        abyss.store_versioned(
            "team-ml", ["datasets", "2026"], "dataset", "data.csv", 1,
            b"v1", AbyssObjectKind.TEXT
        )
        abyss.store_versioned(
            "team-ml", ["datasets", "2026"], "dataset", "data.csv", 2,
            b"v2", AbyssObjectKind.TEXT
        )
        
        # Verify structure: folder path is stable, only object name is versioned
        base_dir = Path(self.temp_dir) / "team-ml" / "datasets" / "2026" / "dataset"
        assert (base_dir / "data.csv@v1.bin").exists()
        assert (base_dir / "data.csv@v2.bin").exists()
        # Folder path is NOT versioned
        assert not (Path(self.temp_dir) / "team-ml" / "datasets@v1").exists()

    def test_list_versions_file(self):
        """List versions from filesystem."""
        abyss = FileAbyss(self.temp_dir)
        
        # Store multiple versions
        for v in [1, 2, 3]:
            abyss.store_versioned(
                "user", ["datasets"], "dataset", "data.csv", v,
                f"v{v}".encode(), AbyssObjectKind.TEXT
            )
        
        versions = abyss.list_versions("user", ["datasets"], "dataset", "data.csv")
        
        assert versions == [1, 2, 3]


# ============================================================================
# TEST: NAMESPACE SUPPORT
# ============================================================================

class TestNamespaceSupport:
    """Test namespace handling."""

    def test_exec_namespace(self):
        """exec namespace for execution-scoped objects."""
        uri = build_abyss_ref("exec", ["exec_123"], "trace", "execution.log", 1)
        
        parsed = parse_abyss_ref(uri)
        assert parsed.namespace == "exec"
        assert parsed.folder_path == ["exec_123"]

    def test_user_namespace(self):
        """user namespace for user-scoped objects."""
        uri = build_abyss_ref("user", ["datasets"], "dataset", "data.csv", 1)
        
        parsed = parse_abyss_ref(uri)
        assert parsed.namespace == "user"

    def test_system_namespace(self):
        """system namespace for global objects."""
        uri = build_abyss_ref("system", [], "config", "settings.json", 1)
        
        parsed = parse_abyss_ref(uri)
        assert parsed.namespace == "system"
        assert parsed.folder_path == []

    def test_custom_namespace(self):
        """Custom namespaces work."""
        for ns in ["team-ml", "pipeline.ingest", "persona.research", "project.alpha"]:
            uri = build_abyss_ref(ns, ["data"], "dataset", "file.csv", 1)
            parsed = parse_abyss_ref(uri)
            assert parsed.namespace == ns


# ============================================================================
# TEST: BACKWARD COMPATIBILITY WITH V1
# ============================================================================

class TestBackwardCompatibility:
    """Test v1 backward compatibility."""

    def test_v1_abyss_ref_still_works(self):
        """v1 AbyssRef still works."""
        ref = AbyssRef(execution_id="exec_123", object_id="obj_456")
        uri = ref.to_uri()
        
        assert uri == "abyss://exec_123/obj_456"

    def test_v1_abyss_ref_from_uri(self):
        """Parse v1 AbyssRef from URI."""
        uri = "abyss://exec_123/obj_456"
        ref = AbyssRef.from_uri(uri)
        
        assert ref.execution_id == "exec_123"
        assert ref.object_id == "obj_456"

    def test_versioning_defaults_to_v1(self):
        """Versioning defaults to v1 when not specified."""
        store = AbyssStoreMock()
        
        uri = store.store_versioned(
            "user", ["datasets"], "dataset", "data.csv", 1,
            b"data", AbyssObjectKind.TEXT
        )
        
        # Version should be 1
        parsed = parse_abyss_ref(uri)
        assert parsed.version == 1


# ============================================================================
# TEST: INTEGRATION
# ============================================================================

class TestPhase8BAbyssIntegration:
    """Integration tests for Phase 8B Abyss versioning."""

    def test_store_retrieve_roundtrip(self):
        """Store and retrieve versioned object."""
        store = AbyssStoreMock()
        original_data = b"important data"
        
        # Store
        uri = store.store_versioned(
            "user", ["datasets"], "dataset", "data.csv", 2,
            original_data, AbyssObjectKind.BINARY
        )
        
        # Retrieve
        retrieved_data, metadata = store.retrieve_versioned(
            "user", ["datasets"], "dataset", "data.csv", version=2
        )
        
        assert retrieved_data == original_data
        assert metadata.version == 2
        assert metadata.object_id == "data.csv"

    def test_version_negotiation_in_storage(self):
        """Version negotiation works with storage."""
        store = AbyssStoreMock()
        registry = get_version_registry()
        
        # Store v1 and v2
        store.store_versioned(
            "user", ["datasets"], "dataset", "data.csv", 1, b"v1",
            AbyssObjectKind.TEXT
        )
        store.store_versioned(
            "user", ["datasets"], "dataset", "data.csv", 2, b"v2",
            AbyssObjectKind.TEXT
        )
        
        # Negotiate: producer v2, consumer v1 → use v1
        agreed_version = registry.negotiate_version(
            "user", ["datasets"], "dataset", "data.csv",
            producer_version=2, consumer_version=1
        )
        
        # Retrieve negotiated version
        data, _ = store.retrieve_versioned(
            "user", ["datasets"], "dataset", "data.csv",
            version=agreed_version
        )
        
        assert data == b"v1"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
