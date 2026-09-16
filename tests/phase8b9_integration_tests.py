"""Phase 8B.9 Integration Tests — Comprehensive Coverage.

Tests all 5 Phase 8B.9 components:
1. Abyss backend storage
2. Governance analytics engine
3. Cognition engine integration
4. Mesh propagation with version tracking
5. Provider integration with version negotiation
"""

import pytest
import json
from pathlib import Path
from tempfile import TemporaryDirectory

# Test imports
from chorais.natos.abyss_backend_file import AbyssFileStore, get_abyss_file_store
from chorais.natos.abyss import AbyssObjectKind, ParsedAbyssRef, build_abyss_ref
from chorais.governance.analytics_engine import (
    ComplianceAuditor, DriftDetector, SLOMonitor, GovernanceInspector,
    ComplianceLevel, SLOMetric,
)
from cognition.execution_integration import (
    CognitionSemanticPipeline, CognitionTraceHandler, get_cognition_registry,
)
from chorais.execution.mesh_propagation import (
    MeshPropagationTracker, DistributedExecutionCoordinator,
    MeshNode, VersionRequirement, PropagationMode,
)
from chorais.providers.version_negotiation import (
    ProviderRegistry, ProviderCapabilities, ProviderVersion, ProviderType,
    VersionNegotiator, ProviderInvoker,
)


# ============================================================================
# ABYSS BACKEND STORAGE TESTS
# ============================================================================

class TestAbyssFileStore:
    """Test Abyss file-based backend storage."""
    
    @pytest.fixture
    def store(self):
        """Create temporary Abyss store."""
        with TemporaryDirectory() as tmpdir:
            store = AbyssFileStore(tmpdir)
            yield store
    
    def test_v1_put_and_get(self, store):
        """Test v1 backward-compatible put and get."""
        data = b"test object content"
        
        ref = store.put(
            execution_id="exec_123",
            object_id="obj_456",
            data=data,
            kind=AbyssObjectKind.JSON,
        )
        
        assert ref.execution_id == "exec_123"
        assert ref.object_id is not None
        
        # Retrieve
        obj = store.get(ref)
        assert obj.data == data
        assert obj.metadata.kind == AbyssObjectKind.JSON
    
    def test_v2_versioned_storage(self, store):
        """Test v2 versioned object storage."""
        data_v1 = b"version 1 content"
        
        uri = store.store_versioned(
            namespace="user",
            folder_path=["datasets", "2026"],
            object_type="schema",
            object_name="model_v1",
            version=1,
            data=data_v1,
            kind=AbyssObjectKind.JSON,
        )
        
        assert uri == "abyss://user/datasets/2026/schema/model_v1@v1"
        
        # Store version 2
        data_v2 = b"version 2 content"
        uri2 = store.store_versioned(
            namespace="user",
            folder_path=["datasets", "2026"],
            object_type="schema",
            object_name="model_v1",
            version=2,
            data=data_v2,
            kind=AbyssObjectKind.JSON,
        )
        
        assert uri2 == "abyss://user/datasets/2026/schema/model_v1@v2"
    
    def test_retrieve_versioned(self, store):
        """Test retrieving specific versions."""
        uri = store.store_versioned(
            namespace="user",
            folder_path=["test"],
            object_type="data",
            object_name="file",
            version=1,
            data=b"v1",
            kind=AbyssObjectKind.TEXT,
        )
        
        data, metadata = store.retrieve_versioned(
            namespace="user",
            folder_path=["test"],
            object_type="data",
            object_name="file",
            version=1,
        )
        
        assert data == b"v1"
        assert metadata.version == 1
    
    def test_list_versions(self, store):
        """Test listing object versions."""
        for v in range(1, 4):
            store.store_versioned(
                namespace="user",
                folder_path=["test"],
                object_type="data",
                object_name="versioned",
                version=v,
                data=f"v{v}".encode(),
                kind=AbyssObjectKind.TEXT,
            )
        
        versions = store.list_versions(
            namespace="user",
            folder_path=["test"],
            object_type="data",
            object_name="versioned",
        )
        
        assert versions == [1, 2, 3]


# ============================================================================
# GOVERNANCE ANALYTICS ENGINE TESTS
# ============================================================================

class TestGovernanceAnalytics:
    """Test governance analytics engine."""
    
    def test_compliance_audit(self):
        """Test compliance auditing."""
        auditor = ComplianceAuditor()
        
        context = {
            "cli_info": {
                "flags": ["envelope_version", "namespace", "output_format", "no_color"]
            },
            "output": {
                "envelope_version": 1,
                "execution_id": "exec_123",
                "runtime_result": {"status": "success"},
            },
        }
        
        report = auditor.audit(context)
        
        assert report["overall_level"] == ComplianceLevel.COMPLIANT.value
        assert report["summary"]["compliant"] > 0
    
    def test_drift_detection(self):
        """Test drift detection."""
        detector = DriftDetector()
        
        baseline = {
            "field1": "value1",
            "field2": 100,
        }
        detector.set_baseline("default", baseline)
        
        current = {
            "field1": "value2",
            "field3": "new",
        }
        
        drift = detector.detect_drift(current)
        
        assert drift["severity"] in ["none", "low", "medium", "high"]
        assert len(drift["drifts"]) > 0
    
    def test_slo_monitoring(self):
        """Test SLO monitoring."""
        monitor = SLOMonitor()
        
        # Record measurements
        monitor.record_measurement(SLOMetric.EXECUTION_LATENCY, 1.5)
        monitor.record_measurement(SLOMetric.EXECUTION_LATENCY, 2.0)
        monitor.record_measurement(SLOMetric.EXECUTION_LATENCY, 1.8)
        
        check = monitor.check_slo(SLOMetric.EXECUTION_LATENCY)
        
        assert check["metric"] == SLOMetric.EXECUTION_LATENCY.value
        assert check["status"] in ["met", "violated"]
        assert "current_value" in check
    
    def test_governance_inspector(self):
        """Test unified governance inspector."""
        inspector = GovernanceInspector()
        
        context = {
            "cli_info": {
                "flags": ["envelope_version", "namespace", "output_format", "no_color"]
            },
            "output": {
                "envelope_version": 1,
                "execution_id": "exec_123",
                "runtime_result": {"status": "success"},
            },
        }
        
        report = inspector.inspect(context)
        
        assert "compliance" in report
        assert "drift" in report
        assert "slo" in report


# ============================================================================
# COGNITION ENGINE INTEGRATION TESTS
# ============================================================================

class TestCognitionIntegration:
    """Test cognition engine integration."""
    
    def test_semantic_pipeline_execution(self):
        """Test full semantic pipeline."""
        pipeline = CognitionSemanticPipeline()
        
        pipeline.initialize(
            envelope_version=2,
            execution_id="exec_123",
            namespace="test",
            cli_source="chorais.trace",
        )
        
        data = {
            "execution_id": "exec_123",
            "trace": [{"timestamp": "2026-09-10T00:00:00Z", "event": "start"}],
        }
        
        result = pipeline.execute(data)
        
        assert result["envelope_version"] == 2
        assert result["execution_id"] == "exec_123"
        assert result["namespace"] == "test"
        assert "runtime_result" in result
    
    def test_cognition_trace_handler(self):
        """Test cognition-enhanced trace handler."""
        handler = CognitionTraceHandler()
        
        result = handler.handle(
            trace_data={"events": []},
            envelope_version=1,
            namespace="default",
            execution_id="exec_123",
        )
        
        assert result["envelope_version"] == 1
        assert result["cli_source"] == "chorais.trace"
    
    def test_cognition_registry(self):
        """Test cognition integration registry."""
        registry = get_cognition_registry()
        
        handler = registry.get_handler("trace")
        assert handler is not None
        assert hasattr(handler, "handle")


# ============================================================================
# MESH PROPAGATION TESTS
# ============================================================================

class TestMeshPropagation:
    """Test mesh propagation with version tracking."""
    
    def test_node_registration(self):
        """Test node registration."""
        tracker = MeshPropagationTracker()
        
        node = MeshNode(
            node_id="node_1",
            node_type="producer",
            envelope_version=2,
            namespace="test",
            version_requirement=VersionRequirement(minimum=1, maximum=2, preferred=2),
        )
        
        tracker.register_node(node)
        
        assert tracker.nodes["node_1"] == node
    
    def test_edge_creation_with_negotiation(self):
        """Test edge creation with version negotiation."""
        tracker = MeshPropagationTracker()
        
        # Register nodes
        node1 = MeshNode(
            node_id="node_1",
            node_type="producer",
            envelope_version=2,
            namespace="test",
            version_requirement=VersionRequirement(minimum=1, maximum=2, preferred=2),
        )
        
        node2 = MeshNode(
            node_id="node_2",
            node_type="consumer",
            envelope_version=1,
            namespace="test",
            version_requirement=VersionRequirement(minimum=1, maximum=1, preferred=1),
        )
        
        tracker.register_node(node1)
        tracker.register_node(node2)
        
        # Create edge
        edge = tracker.create_edge(
            "node_1",
            "node_2",
            propagation_mode=PropagationMode.COMPATIBLE,
        )
        
        assert edge.source_id == "node_1"
        assert edge.target_id == "node_2"
        assert edge.negotiated_version in [1, 2]
    
    def test_mesh_consistency_verification(self):
        """Test mesh consistency verification."""
        tracker = MeshPropagationTracker()
        
        node = MeshNode(
            node_id="node_1",
            node_type="producer",
            envelope_version=2,
            namespace="test",
            version_requirement=VersionRequirement(minimum=1, maximum=2, preferred=2),
        )
        
        tracker.register_node(node)
        
        consistency = tracker.verify_consistency()
        
        assert "mesh_size" in consistency
        assert consistency["status"] in ["consistent", "inconsistent"]


# ============================================================================
# PROVIDER INTEGRATION TESTS
# ============================================================================

class TestProviderIntegration:
    """Test provider integration with version negotiation."""
    
    def test_version_negotiation(self):
        """Test provider version negotiation."""
        negotiator = VersionNegotiator()
        
        producer = ProviderCapabilities(
            provider_id="producer_1",
            provider_type=ProviderType.INFERENCE,
            version=ProviderVersion(major=1, minor=0, patch=0, features=["v1_feature"]),
            envelope_versions_supported=[1, 2],
        )
        
        consumer = ProviderCapabilities(
            provider_id="consumer_1",
            provider_type=ProviderType.ANALYTICS,
            version=ProviderVersion(major=1, minor=0, patch=0, features=["v1_feature"]),
            envelope_versions_supported=[1],
        )
        
        result = negotiator.negotiate(producer, consumer)
        
        assert result["agreed_envelope_version"] == 1
        assert result["status"] in [
            CompatibilityStatus.COMPATIBLE.value,
            CompatibilityStatus.DEGRADED.value,
        ]
    
    def test_provider_registry(self):
        """Test provider registry."""
        registry = ProviderRegistry()
        
        caps = ProviderCapabilities(
            provider_id="provider_1",
            provider_type=ProviderType.INFERENCE,
            version=ProviderVersion(major=1, minor=0, patch=0),
            features=["feature_1", "feature_2"],
        )
        
        registry.register_provider(caps)
        
        retrieved = registry.get_provider("provider_1")
        assert retrieved == caps
    
    def test_provider_invoker(self):
        """Test provider invoker with version negotiation."""
        registry = ProviderRegistry()
        
        # Register providers
        producer = ProviderCapabilities(
            provider_id="producer_1",
            provider_type=ProviderType.INFERENCE,
            version=ProviderVersion(major=1, minor=0, patch=0),
            envelope_versions_supported=[1, 2],
        )
        
        consumer = ProviderCapabilities(
            provider_id="consumer_1",
            provider_type=ProviderType.ANALYTICS,
            version=ProviderVersion(major=1, minor=0, patch=0),
            envelope_versions_supported=[1, 2],
        )
        
        registry.register_provider(producer)
        registry.register_provider(consumer)
        
        invoker = ProviderInvoker(registry)
        
        result = invoker.invoke(
            producer_id="producer_1",
            consumer_id="consumer_1",
            operation="test_op",
            data={"test": "data"},
            envelope_version=1,
        )
        
        assert result["status"] == "success"
        assert "invocation" in result


# ============================================================================
# INTEGRATION TESTS
# ============================================================================

class TestPhase8B9Integration:
    """Test integration of all Phase 8B.9 components."""
    
    def test_end_to_end_workflow(self):
        """Test complete Phase 8B.9 workflow."""
        # 1. Store data in Abyss
        with TemporaryDirectory() as tmpdir:
            store = AbyssFileStore(tmpdir)
            
            ref = store.store_versioned(
                namespace="integration_test",
                folder_path=["test"],
                object_type="workflow",
                object_name="end_to_end",
                version=1,
                data=b"test workflow data",
                kind=AbyssObjectKind.JSON,
            )
        
        # 2. Run compliance audit
        auditor = ComplianceAuditor()
        context = {"cli_info": {"flags": ["envelope_version", "namespace", "output_format", "no_color"]}}
        report = auditor.audit(context)
        
        # 3. Run cognition pipeline
        pipeline = CognitionSemanticPipeline()
        pipeline.initialize(1, "exec_123", "integration_test", "chorais.trace")
        inference = pipeline.execute({"data": "test"})
        
        # 4. Create mesh nodes
        tracker = MeshPropagationTracker()
        node = MeshNode(
            node_id="integration_node",
            node_type="producer",
            envelope_version=1,
            namespace="integration_test",
            version_requirement=VersionRequirement(minimum=1, maximum=2, preferred=1),
        )
        tracker.register_node(node)
        
        # 5. Register providers
        registry = ProviderRegistry()
        provider = ProviderCapabilities(
            provider_id="integration_provider",
            provider_type=ProviderType.INFERENCE,
            version=ProviderVersion(major=1, minor=0, patch=0),
        )
        registry.register_provider(provider)
        
        # Verify all components worked
        assert report["overall_level"] == ComplianceLevel.COMPLIANT.value
        assert inference["envelope_version"] == 1
        assert tracker.nodes["integration_node"] is not None
        assert registry.get_provider("integration_provider") is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
