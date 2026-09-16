"""Text Formatters for NatosEnvelope Types.

Provides human-readable text formatting for all envelope types.
Formatters are registered in TextFormatterRegistry for dispatch.
"""

import json
from typing import Any, Callable, Dict, Optional
from datetime import datetime


class TextFormatterRegistry:
    """Registry of text formatters for envelope types."""
    
    _formatters: Dict[str, Callable] = {}
    
    @classmethod
    def register(cls, envelope_type: str, formatter: Callable) -> None:
        """Register a formatter for an envelope type."""
        cls._formatters[envelope_type] = formatter
    
    @classmethod
    def get(cls, envelope_type: str) -> Callable:
        """Get formatter for envelope type (with default fallback)."""
        return cls._formatters.get(envelope_type, cls._default_formatter)
    
    @staticmethod
    def _default_formatter(envelope: Any) -> str:
        """Default formatter: JSON pretty-print."""
        if hasattr(envelope, 'to_dict'):
            return json.dumps(envelope.to_dict(), indent=2, sort_keys=True)
        return json.dumps(envelope, indent=2, sort_keys=True)


# ============================================================================
# FORMATTER IMPLEMENTATIONS (18 total)
# ============================================================================

def format_runtime_success(envelope: Any) -> str:
    """Format runtime.success envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    created_at = envelope.created_at if hasattr(envelope, 'created_at') else envelope.get('created_at', '')
    envelope_id = envelope.id if hasattr(envelope, 'id') else envelope.get('id', '')
    
    lines = [
        "✓ Execution Successful",
        f"  ID: {envelope_id[:16]}...",
        f"  Time: {created_at}",
    ]
    
    if isinstance(payload, dict) and payload.get('execution_time_ms'):
        lines.append(f"  Duration: {payload['execution_time_ms']}ms")
    
    if isinstance(payload, dict) and payload.get('result'):
        lines.append("  Result:")
        result_str = json.dumps(payload['result'], indent=4, sort_keys=True)
        for line in result_str.split('\n'):
            lines.append(f"    {line}")
    
    return "\n".join(lines)


def format_runtime_error(envelope: Any) -> str:
    """Format runtime.error envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    metadata = envelope.metadata if hasattr(envelope, 'metadata') else envelope.get('metadata', {})
    
    lines = [
        "✗ Execution Failed",
        f"  Error Type: {metadata.get('error_type', 'Unknown')}",
    ]
    
    if isinstance(payload, dict):
        error_message = payload.get('error_message', 'No message provided')
        lines.append(f"  Message: {error_message}")
        
        if payload.get('error_details'):
            lines.append("  Details:")
            for key, value in payload['error_details'].items():
                lines.append(f"    {key}: {value}")
    
    return "\n".join(lines)


def format_runtime_replay(envelope: Any) -> str:
    """Format runtime.replay envelope."""
    metadata = envelope.metadata if hasattr(envelope, 'metadata') else envelope.get('metadata', {})
    
    lines = [
        "🔄 Replay Result",
        f"  Original ID: {metadata.get('original_execution_id', 'Unknown')[:16]}...",
        f"  Replay ID: {metadata.get('execution_id', 'Unknown')[:16]}...",
    ]
    
    return "\n".join(lines)


def format_output_json(envelope: Any) -> str:
    """Format output.json envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = ["📄 JSON Output", ""]
    json_str = json.dumps(payload, indent=2, sort_keys=True) if isinstance(payload, dict) else str(payload)
    for line in json_str.split('\n'):
        lines.append(f"  {line}")
    
    return "\n".join(lines)


def format_output_text(envelope: Any) -> str:
    """Format output.text envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    text = payload.get('text', '') if isinstance(payload, dict) else str(payload)
    
    return f"📝 Text Output\n\n{text}"


def format_output_profiling(envelope: Any) -> str:
    """Format output.profiling envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = ["📊 Performance Profile"]
    
    if isinstance(payload, dict):
        lines.append(f"  Total Time: {payload.get('total_time_ms', 0)}ms")
        lines.append(f"  Iterations: {payload.get('iterations', 1)}")
        lines.append("")
        lines.append("  Timing Breakdown:")
        
        timing_breakdown = payload.get('timing_breakdown', {})
        total_time = payload.get('total_time_ms', 1)
        for phase, time_ms in sorted(timing_breakdown.items()):
            percent = (time_ms / total_time * 100) if total_time > 0 else 0
            lines.append(f"    {phase:20} {time_ms:10.1f}ms ({percent:5.1f}%)")
        
        lines.append("")
        lines.append(f"  Memory Peak: {payload.get('memory_peak_bytes', 0) / (1024*1024):.1f}MB")
        lines.append(f"  Memory Avg:  {payload.get('memory_avg_bytes', 0) / (1024*1024):.1f}MB")
    
    return "\n".join(lines)


def format_output_governance(envelope: Any) -> str:
    """Format output.governance envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = ["🔐 Governance Check"]
    
    if isinstance(payload, dict):
        lines.append(f"  Enforcement Mode: {payload.get('enforcement_mode', 'unknown')}")
        lines.append(f"  Compliance Score: {payload.get('compliance_score', 0):.1%}")
        
        if payload.get('policies'):
            lines.append(f"  Policies: {len(payload['policies'])} defined")
        
        if payload.get('audit_log'):
            lines.append(f"  Audit Events: {len(payload['audit_log'])}")
    
    return "\n".join(lines)


def format_output_presence(envelope: Any) -> str:
    """Format output.presence envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = ["🌐 Mesh Presence"]
    
    if isinstance(payload, dict):
        nodes = payload.get('nodes', [])
        lines.append(f"  Nodes: {len(nodes)}")
        
        for node in nodes[:5]:  # Show first 5 nodes
            status_icon = '✓' if node.get('status') == 'healthy' else '✗'
            node_id = node.get('node_id', 'unknown')[:12]
            lines.append(f"    {status_icon} {node_id}")
        
        if len(nodes) > 5:
            lines.append(f"    ... and {len(nodes) - 5} more")
        
        lines.append(f"  Mesh Status: {payload.get('mesh_status', 'unknown')}")
    
    return "\n".join(lines)


def format_output_workspace(envelope: Any) -> str:
    """Format output.workspace envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = ["📦 Workspace"]
    
    if isinstance(payload, dict):
        lines.append(f"  Root: {payload.get('workspace_root', 'unknown')}")
        
        assets = payload.get('assets', [])
        lines.append(f"  Assets: {len(assets)}")
        
        for asset in assets[:3]:  # Show first 3 assets
            asset_type = asset.get('type', 'unknown')
            asset_path = asset.get('path', 'unknown')[-30:]  # Last 30 chars
            lines.append(f"    [{asset_type}] {asset_path}")
        
        if len(assets) > 3:
            lines.append(f"    ... and {len(assets) - 3} more")
    
    return "\n".join(lines)


def format_output_cluster(envelope: Any) -> str:
    """Format output.cluster envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = [f"🖥️  Cluster: {payload.get('cluster_id', 'unknown') if isinstance(payload, dict) else 'unknown'}"]
    
    if isinstance(payload, dict):
        nodes = payload.get('nodes', [])
        lines.append("  Nodes:")
        
        for node in nodes:
            status_icon = '✓' if node.get('status') == 'healthy' else '✗'
            node_id = node.get('node_id', 'unknown')[:15]
            cpu = node.get('cpu_percent', 0)
            memory = node.get('memory_percent', 0)
            lines.append(f"    {status_icon} {node_id:15} CPU: {cpu:5.1f}% MEM: {memory:5.1f}%")
    
    return "\n".join(lines)


def format_output_determinism(envelope: Any) -> str:
    """Format output.determinism_check envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = ["✓ Determinism Check"] if isinstance(payload, dict) and payload.get('check_status') == 'passed' else ["✗ Determinism Check"]
    
    if isinstance(payload, dict):
        lines.append(f"  Status: {payload.get('check_status', 'unknown').upper()}")
        lines.append(f"  Original Hash: {payload.get('original_trace_hash', 'unknown')[:16]}...")
        lines.append(f"  Replay Hash:   {payload.get('replay_trace_hash', 'unknown')[:16]}...")
        lines.append(f"  Match: {'YES' if payload.get('trace_hashes_match') else 'NO'}")
        lines.append(f"  Iterations: {payload.get('iterations_checked', 1)}")
        
        if payload.get('differences'):
            lines.append(f"  Differences: {len(payload['differences'])} found")
    
    return "\n".join(lines)


def format_output_lineage(envelope: Any) -> str:
    """Format output.lineage envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = ["📊 Execution Lineage"]
    
    if isinstance(payload, dict):
        graph = payload.get('lineage_graph', {})
        nodes = graph.get('nodes', [])
        edges = graph.get('edges', [])
        critical_path = payload.get('critical_path', [])
        
        lines.append(f"  Depth: {payload.get('depth', 0)}")
        lines.append(f"  Nodes: {len(nodes)}")
        lines.append(f"  Edges: {len(edges)}")
        lines.append(f"  Critical Path: {len(critical_path)} steps")
    
    return "\n".join(lines)


def format_output_test_results(envelope: Any) -> str:
    """Format output.test_results envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = ["🧪 Test Results"]
    
    if isinstance(payload, dict):
        lines.append(f"  Suite: {payload.get('test_suite', 'unknown')}")
        lines.append("")
        
        total = payload.get('total', 0)
        passed = payload.get('passed', 0)
        failed = payload.get('failed', 0)
        skipped = payload.get('skipped', 0)
        
        pass_pct = (passed / total * 100) if total > 0 else 0
        lines.append(f"  Total:   {total:5}")
        lines.append(f"  Passed:  {passed:5} ({pass_pct:5.1f}%) {'✓' * (passed // 5)}")
        lines.append(f"  Failed:  {failed:5} {'✗' * (failed // 5 + 1)}")
        lines.append(f"  Skipped: {skipped:5}")
        
        coverage = payload.get('coverage', {})
        if coverage:
            lines.append("")
            lines.append("  Coverage:")
            for key, value in sorted(coverage.items()):
                lines.append(f"    {key}: {value:.1f}%")
    
    return "\n".join(lines)


def format_output_diagram(envelope: Any) -> str:
    """Format output.diagram envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = ["📐 Diagram"]
    
    if isinstance(payload, dict):
        lines.append(f"  Type: {payload.get('diagram_type', 'unknown')}")
        lines.append(f"  Format: {payload.get('format', 'unknown')}")
        
        content = payload.get('content', '')
        content_len = len(content) if content else 0
        lines.append(f"  Size: {content_len} bytes")
        
        metadata = payload.get('metadata', {})
        if metadata:
            lines.append(f"  Nodes: {metadata.get('node_count', '?')}")
            lines.append(f"  Edges: {metadata.get('edge_count', '?')}")
    
    return "\n".join(lines)


def format_output_status(envelope: Any) -> str:
    """Format output.runtime_status envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = ["⚙️  Runtime Status"]
    
    if isinstance(payload, dict):
        status_icon = '🟢' if payload.get('status') == 'running' else ('🟡' if payload.get('status') == 'degraded' else '🔴')
        lines.append(f"  {status_icon} Status: {payload.get('status', 'unknown').upper()}")
        
        uptime = payload.get('uptime_seconds', 0)
        uptime_str = f"{uptime // 3600}h {(uptime % 3600) // 60}m" if uptime >= 60 else f"{uptime}s"
        lines.append(f"  Uptime: {uptime_str}")
        
        lines.append(f"  Connections: {payload.get('connections', 0)}")
        
        mem_used = payload.get('memory_used_bytes', 0) / (1024*1024)
        mem_max = payload.get('memory_max_bytes', 0) / (1024*1024)
        mem_pct = (mem_used / mem_max * 100) if mem_max > 0 else 0
        lines.append(f"  Memory: {mem_used:.1f}MB / {mem_max:.1f}MB ({mem_pct:.1f}%)")
        
        lines.append(f"  CPU: {payload.get('cpu_percent', 0):.1f}%")
        
        if payload.get('request_count') is not None:
            lines.append(f"  Requests: {payload.get('request_count', 0)}")
    
    return "\n".join(lines)


def format_language_explain(envelope: Any) -> str:
    """Format language.explain envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    metadata = envelope.metadata if hasattr(envelope, 'metadata') else envelope.get('metadata', {})
    
    lines = ["💡 Explanation"]
    lines.append(f"  Target: {metadata.get('target', 'unknown')}")
    lines.append("")
    
    if isinstance(payload, dict):
        explanation = payload.get('explanation', '')
        lines.append(explanation)
    
    return "\n".join(lines)


def format_language_trace(envelope: Any) -> str:
    """Format language.trace envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = ["🔍 Execution Trace"]
    
    if isinstance(payload, dict):
        events = payload.get('events', [])
        lines.append(f"  Events: {len(events)}")
        
        for event in events[:5]:  # Show first 5 events
            event_type = event.get('type', 'unknown') if isinstance(event, dict) else 'unknown'
            lines.append(f"    • {event_type}")
        
        if len(events) > 5:
            lines.append(f"    ... and {len(events) - 5} more")
    
    return "\n".join(lines)


def format_language_ir_dump(envelope: Any) -> str:
    """Format language.ir_dump envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = ["🔧 Intermediate Representation"]
    
    if isinstance(payload, dict):
        json_str = json.dumps(payload, indent=2, sort_keys=True)
        for i, line in enumerate(json_str.split('\n')[:10]):  # First 10 lines
            lines.append(f"  {line}")
        
        total_lines = len(json_str.split('\n'))
        if total_lines > 10:
            lines.append(f"  ... ({total_lines - 10} more lines)")
    
    return "\n".join(lines)


def format_registry_inspection(envelope: Any) -> str:
    """Format registry.inspection envelope."""
    payload = envelope.payload if hasattr(envelope, 'payload') else envelope.get('payload', {})
    
    lines = ["📋 Registry Inspection"]
    
    if isinstance(payload, dict):
        # Count different types of registry entries
        personas = payload.get('personas', [])
        providers = payload.get('providers', [])
        profiles = payload.get('profiles', [])
        
        lines.append(f"  Personas: {len(personas)}")
        lines.append(f"  Providers: {len(providers)}")
        lines.append(f"  Profiles: {len(profiles)}")
    
    return "\n".join(lines)


# ============================================================================
# FORMATTER REGISTRATION
# ============================================================================

TextFormatterRegistry.register("runtime.success", format_runtime_success)
TextFormatterRegistry.register("runtime.error", format_runtime_error)
TextFormatterRegistry.register("runtime.replay", format_runtime_replay)
TextFormatterRegistry.register("output.json", format_output_json)
TextFormatterRegistry.register("output.text", format_output_text)
TextFormatterRegistry.register("output.profiling", format_output_profiling)
TextFormatterRegistry.register("output.governance", format_output_governance)
TextFormatterRegistry.register("output.presence", format_output_presence)
TextFormatterRegistry.register("output.workspace", format_output_workspace)
TextFormatterRegistry.register("output.cluster", format_output_cluster)
TextFormatterRegistry.register("output.determinism_check", format_output_determinism)
TextFormatterRegistry.register("output.lineage", format_output_lineage)
TextFormatterRegistry.register("output.test_results", format_output_test_results)
TextFormatterRegistry.register("output.diagram", format_output_diagram)
TextFormatterRegistry.register("output.runtime_status", format_output_status)
TextFormatterRegistry.register("language.explain", format_language_explain)
TextFormatterRegistry.register("language.trace", format_language_trace)
TextFormatterRegistry.register("language.ir_dump", format_language_ir_dump)
TextFormatterRegistry.register("registry.inspection", format_registry_inspection)
