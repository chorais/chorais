"""Phase 4 Phase E: CLI Integration Specification

This document specifies exactly how each of the 38 CLI handlers should be
modified to emit NatosEnvelope with correct types.

All handlers must:
1. Initialize CLIOutputWrapper at startup
2. Create appropriate NatosEnvelope for each command output
3. Respect --output flag for format selection
4. Support CHORAIS_OUTPUT_FORMAT environment variable
"""

# ============================================================================
# IMPORT ADDITIONS (Add to all CLI files)
# ============================================================================

# In chorais/cli/main.py:
from chorais.cli.cli_output_wrapper import (
    initialize_cli_output,
    get_cli_output,
    OutputFormat,
)
from chorais.natos import EnvelopeConverters, NatosEnvelopeType
from chorais.cli.text_formatters import TextFormatterRegistry

# In sutarti/cli/main.py (similar pattern):
from chorais.cli.cli_output_wrapper import initialize_cli_output, get_cli_output
from chorais.natos import EnvelopeConverters, NatosEnvelopeType
from sutarti.cli.text_formatters import TextFormatterRegistry  # Will be created

# In chord/cli.py:
from chorais.cli.cli_output_wrapper import initialize_cli_output, get_cli_output
from chorais.natos import EnvelopeConverters, NatosEnvelopeType
from chord.cli.text_formatters import TextFormatterRegistry  # Will be created

# In chorais/cli/cognition_integration.py:
from chorais.cli.cli_output_wrapper import initialize_cli_output, get_cli_output
from chorais.natos import EnvelopeConverters, NatosEnvelopeType
from chorais.cli.text_formatters import TextFormatterRegistry


# ============================================================================
# PARSER ADDITIONS (Add to all _build_parser() functions)
# ============================================================================

# All argument parsers should add:
parser.add_argument(
    "--output",
    choices=["text", "json", "yaml"],
    default=None,
    help="Output format (text/json/yaml). Overrides CHORAIS_OUTPUT_FORMAT env var.",
)


# ============================================================================
# MAIN FUNCTION INITIALIZATION (Add to all main() functions)
# ============================================================================

def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    raw_argv = list(argv) if argv is not None else sys.argv[1:]
    args = parser.parse_args(raw_argv)
    
    # NEW: Initialize CLI output wrapper (add this)
    cli_output = initialize_cli_output(
        cli_name="chorais",  # or "sutarti", "chord", "cognition"
        output_format=getattr(args, "output", None),
    )
    
    # ... rest of main function


# ============================================================================
# CHORAIS CLI (16 commands)
# ============================================================================

# 1. chorais run <file>
#    Current: Prints JSON result
#    Change to: Use EnvelopeConverters.output_runtime_success()
#    Envelope Type: OUTPUT_RUNTIME_STATUS or OUTPUT_JSON
#    If successful:
#       envelope = EnvelopeConverters.output_runtime_success(
#           execution_id=args.path,
#           execution_time_ms=elapsed_ms,
#           result=result_dict,
#       )
#    If error:
#       envelope = EnvelopeConverters.runtime_error(
#           execution_id=args.path,
#           error_type="ExecutionError",
#           error_message=str(e),
#           error_details={"traceback": traceback.format_exc()},
#       )
#    Output: Use cli_output.print_success() or cli_output.print_error()

# 2. chorais exec-scena <scena_file>
#    Current: Prints rendered payload
#    Change to: Use EnvelopeConverters.output_json()
#    Envelope Type: OUTPUT_JSON
#    envelope = EnvelopeConverters.output_json(
#       execution_id=execution_id,
#       output_data={"scena_payload": payload},
#    )

# 3. chorais debug <file> --cmd <command>
#    Current: Prints debug info
#    Change to: Use EnvelopeConverters.output_json()
#    Envelope Type: OUTPUT_JSON
#    Wrap debug output: output_data={"debug_info": debug_result}

# 4. chorais trace <file>
#    Current: Prints trace viewer output
#    Change to: Use EnvelopeConverters.output_lineage()
#    Envelope Type: OUTPUT_LINEAGE
#    envelope = EnvelopeConverters.output_lineage(
#       execution_id=execution_id,
#       lineage_graph=trace_graph,
#       depth=trace_depth,
#       critical_path=critical_path,
#    )

# 5. chorais profile <file>
#    Current: Prints profiling stats
#    Change to: Use EnvelopeConverters.output_profiling()
#    Envelope Type: OUTPUT_PROFILING
#    envelope = EnvelopeConverters.output_profiling(
#       execution_id=execution_id,
#       total_time_ms=total_ms,
#       iterations=iterations,
#       timing_breakdown=timing_dict,
#       memory_peak_bytes=peak_mem,
#       memory_avg_bytes=avg_mem,
#       callstack_hotspots=hotspots,
#       optimization_suggestions=suggestions,
#    )

# 6. chorais registry inspect
#    Current: Prints registry entries
#    Change to: Use EnvelopeConverters.output_json()
#    Envelope Type: OUTPUT_JSON (or create new OUTPUT_REGISTRY_INSPECTION)
#    envelope = EnvelopeConverters.output_json(
#       execution_id="chorais-registry-inspect",
#       output_data=registry_data,
#    )

# 7. chorais governance check
#    Current: Prints governance compliance
#    Change to: Use EnvelopeConverters.output_governance()
#    Envelope Type: OUTPUT_GOVERNANCE
#    envelope = EnvelopeConverters.output_governance(
#       execution_id=execution_id,
#       policies=policies_list,
#       enforcement_mode=enforcement_mode,
#       audit_log=audit_events,
#       compliance_score=score,
#    )

# 8. chorais presence nodes
#    Current: Prints mesh nodes
#    Change to: Use EnvelopeConverters.output_presence()
#    Envelope Type: OUTPUT_PRESENCE
#    envelope = EnvelopeConverters.output_presence(
#       execution_id=execution_id,
#       nodes=nodes_list,
#       mesh_topology=topology_data,
#       mesh_status=status,
#    )

# 9. chorais workspace-list
#    Current: Prints workspace assets
#    Change to: Use EnvelopeConverters.output_workspace()
#    Envelope Type: OUTPUT_WORKSPACE
#    envelope = EnvelopeConverters.output_workspace(
#       execution_id="chorais-workspace-list",
#       workspace_root=args.workspace_root,
#       assets=assets_list,
#       manifests=manifests_dict,
#       overlays=overlays_list,
#    )

# 10. chorais workspace-validate
#     Current: Prints validation result
#     Change to: Use EnvelopeConverters.output_json()
#     Envelope Type: OUTPUT_JSON
#     Wrap: {"validation": result, "status": "ok"}

# 11. chorais workspace-overlays
#     Current: Prints overlays
#     Change to: Use EnvelopeConverters.output_workspace()
#     Envelope Type: OUTPUT_WORKSPACE (with overlays focused)
#     Wrap overlays in workspace envelope

# 12. chorais replay <execution_id>
#     Current: Prints replay result
#     Change to: Use EnvelopeConverters.runtime_replay()
#     Envelope Type: RUNTIME_REPLAY
#     envelope = EnvelopeConverters.runtime_replay(
#        execution_id=new_execution_id,
#        original_execution_id=args.execution_id,
#        replay_result=result,
#     )

# 13. chorais determinism check <execution_id>
#     Current: Prints determinism check result
#     Change to: Use EnvelopeConverters.output_determinism_check()
#     Envelope Type: OUTPUT_DETERMINISM_CHECK
#     envelope = EnvelopeConverters.output_determinism_check(
#        execution_id=execution_id,
#        check_status="passed" or "failed",
#        original_trace_hash=hash1,
#        replay_trace_hash=hash2,
#        trace_hashes_match=match_bool,
#        differences=diffs_list,
#        iterations_checked=iterations,
#     )

# 14. chorais lineage <execution_id>
#     Current: Prints lineage graph
#     Change to: Use EnvelopeConverters.output_lineage()
#     Envelope Type: OUTPUT_LINEAGE
#     envelope = EnvelopeConverters.output_lineage(
#        execution_id=execution_id,
#        lineage_graph=graph_dict,
#        depth=depth_int,
#        critical_path=path_list,
#     )

# 15. chorais cognition run <scena>
#     Current: Prints cognition result
#     Change to: Use EnvelopeConverters.output_json()
#     Envelope Type: OUTPUT_JSON (or OUTPUT_RUNTIME_STATUS)
#     Default output format for cognition: JSON (not text)

# 16. chorais errors list
#     Current: Prints error list
#     Change to: Use EnvelopeConverters.output_json()
#     Envelope Type: OUTPUT_JSON
#     Wrap: {"errors": error_list}


# ============================================================================
# SUTARTI CLI (12 commands)
# ============================================================================

# All Sutarti commands use similar pattern but with OUTPUT_RUNTIME_STATUS or cluster-specific types

# 1. sutarti start
#    Envelope: OUTPUT_RUNTIME_STATUS
#    Status: "running"

# 2. sutarti stop
#    Envelope: OUTPUT_RUNTIME_STATUS
#    Status: "stopped"

# 3. sutarti exec <task>
#    Envelope: OUTPUT_JSON or OUTPUT_RUNTIME_STATUS
#    Depends on task result

# 4. sutarti registry <command>
#    Envelope: OUTPUT_JSON (registry data)

# 5. sutarti cluster <command>
#    Envelope: OUTPUT_CLUSTER
#    envelope = EnvelopeConverters.output_cluster(
#       execution_id=execution_id,
#       cluster_id=cluster_id,
#       nodes=nodes_list,
#       mesh_state=mesh_dict,
#       load_distribution=load_dict,
#    )

# 6-7. sutarti observe / sutarti stream
#    Envelope: MESSAGE_EVENT (streaming, JSON-Lines format)
#    For each event:
#       envelope = EnvelopeConverters.message_event(
#          execution_id=stream_id,
#          event_type=event_type,
#          event_data=event_dict,
#          sequence_number=seq,
#       )
#    Output: print(envelope.to_json())  # One per line

# 8. sutarti health
#    Envelope: OUTPUT_RUNTIME_STATUS
#    Status: "running" or "degraded"

# 9. sutarti status
#    Envelope: OUTPUT_RUNTIME_STATUS
#    Full status info

# 10. sutarti errors list
#     Envelope: OUTPUT_JSON (error list)

# 11-12. sutarti cluster-nodes / sutarti mesh-state
#     Envelope: OUTPUT_CLUSTER or OUTPUT_JSON
#     Cluster/mesh info


# ============================================================================
# CHORD CLI (5 commands)
# ============================================================================

# 1. chord run <file>
#    Envelope: OUTPUT_JSON or OUTPUT_RUNTIME_STATUS
#    Result of chord execution

# 2. chord test <directory>
#    Envelope: OUTPUT_TEST_RESULTS
#    envelope = EnvelopeConverters.output_test_results(
#       execution_id=test_run_id,
#       test_suite=suite_name,
#       total=total,
#       passed=passed,
#       failed=failed,
#       skipped=skipped,
#       errors=error_list,
#       coverage=coverage_dict,
#    )

# 3. chord visualise <file>
#    Envelope: OUTPUT_DIAGRAM
#    envelope = EnvelopeConverters.output_diagram(
#       execution_id=execution_id,
#       diagram_type="chord_ast" or similar,
#       format="svg" or "png",
#       content=diagram_content,
#       metadata={"nodes": count, "edges": count},
#    )

# 4. chord explain <file>
#    Envelope: LANGUAGE_EXPLAIN (from existing converters)
#    envelope = EnvelopeConverters.language_explain(
#       execution_id=execution_id,
#       target=args.file,
#       explanation=explanation_text,
#    )

# 5. chord inspect <file>
#    Envelope: OUTPUT_JSON (IR dump or inspection result)
#    envelope = EnvelopeConverters.output_json(
#       execution_id=execution_id,
#       output_data=inspection_result,
#    )


# ============================================================================
# COGNITION CLI (5 commands)
# ============================================================================

# Cognition CLI has DEFAULT output format: JSON (not text)
# This is enforced by setting output_format default to JSON in wrapper init

# 1. cognition run <scena>
#    Envelope: OUTPUT_JSON (default for cognition)
#    Result of cognition execution

# 2. cognition explain <query>
#    Envelope: LANGUAGE_EXPLAIN
#    Cognition explanation

# 3. cognition inspect <id>
#    Envelope: OUTPUT_JSON
#    Inspection details

# 4. cognition trace <execution_id>
#    Envelope: OUTPUT_LINEAGE
#    Execution trace

# 5. cognition replay <execution_id>
#    Envelope: RUNTIME_REPLAY
#    Replay result


# ============================================================================
# PATTERN FOR ALL HANDLERS
# ============================================================================

# BEFORE (Current pattern):
# def main(argv):
#     args = parser.parse_args(argv)
#     result = do_work(args)
#     print(json.dumps(result, indent=2))
#     return 0

# AFTER (With NatosEnvelope):
# def main(argv):
#     args = parser.parse_args(argv)
#     cli_output = initialize_cli_output("chorais", getattr(args, "output", None))
#     
#     try:
#         result = do_work(args)
#         
#         # Create appropriate envelope (examples shown above)
#         envelope = EnvelopeConverters.output_json(
#             execution_id="command-execution",
#             output_data=result,
#         )
#         
#         # Print envelope in correct format
#         cli_output.print_success(
#             data=envelope.payload,
#             envelope_type=envelope.envelope_type,
#             execution_id="command-execution",
#         )
#         return 0
#     except Exception as e:
#         # Handle error
#         cli_output.print_error(
#             error_type="CommandError",
#             error_message=str(e),
#             error_details={"exception": type(e).__name__},
#         )
#         return 1


# ============================================================================
# STREAMING OUTPUT SPECIAL CASE (observe, stream commands)
# ============================================================================

# For streaming/observe commands that produce multiple outputs:
# Output format: JSON-Lines (one envelope per line)

# WRONG (what NOT to do):
# for event in event_stream:
#     print(json.dumps(event))  # Loses determinism info

# CORRECT (what to do):
# for i, event in enumerate(event_stream):
#     envelope = EnvelopeConverters.message_event(
#         execution_id=stream_id,
#         event_type=event.type,
#         event_data=event.to_dict(),
#         sequence_number=i,
#     )
#     # Print exactly once per line (JSON-Lines format)
#     print(envelope.to_json())

# This guarantees:
# - Each line is a valid envelope
# - Determinism info preserved (trace_hash, id)
# - Sequential ordering preserved
# - Can be parsed one envelope per line


# ============================================================================
# TESTING EACH HANDLER
# ============================================================================

# For each handler, test:
# 1. --output text: Verify text formatter is used
# 2. --output json: Verify JSON output has sorted keys
# 3. --output yaml: Verify YAML output
# 4. CHORAIS_OUTPUT_FORMAT env var: Verify precedence
# 5. No format flag: Verify default for CLI (text for most, json for cognition)
# 6. Envelope determinism: Same input → same trace_hash
# 7. Large output: Verify Abyss storage if > threshold
# 8. Error handling: Verify error envelope created correctly
# 9. Fragments: Verify metadata fragments added
# 10. Streaming: For observe/stream, verify JSON-Lines format


# ============================================================================
# VALIDATION CHECKLIST
# ============================================================================

# [ ] All 16 Chorais handlers updated
# [ ] All 12 Sutarti handlers updated
# [ ] All 5 Chord handlers updated
# [ ] All 5 Cognition handlers updated
# [ ] All 38 handlers have --output flag
# [ ] All 38 handlers initialize CLIOutputWrapper
# [ ] All handlers use appropriate EnvelopeConverters
# [ ] All handlers support CHORAIS_OUTPUT_FORMAT
# [ ] All handlers use TextFormatterRegistry for text output
# [ ] All JSON output has sorted keys (determinism)
# [ ] All streaming commands use JSON-Lines format
# [ ] All error handling creates error envelopes
# [ ] All large outputs properly stored in Abyss
# [ ] 100+ tests covering all handlers
# [ ] All tests verify envelope determinism
# [ ] All tests verify correct envelope types
# [ ] All tests verify format selection works
# [ ] Full regression suite passes
"""


# Quick Reference: Envelope Type Mapping
# Command Type → Envelope Type Mapping
# =======================================

COMMAND_ENVELOPE_MAP = {
    # Chorais
    "chorais.run": "output.runtime_status",  # or output.json on error
    "chorais.exec_scena": "output.json",
    "chorais.debug": "output.json",
    "chorais.trace": "output.lineage",
    "chorais.profile": "output.profiling",
    "chorais.registry.inspect": "output.json",
    "chorais.governance.check": "output.governance",
    "chorais.presence.nodes": "output.presence",
    "chorais.workspace.list": "output.workspace",
    "chorais.workspace.validate": "output.json",
    "chorais.workspace.overlays": "output.workspace",
    "chorais.replay": "runtime.replay",
    "chorais.determinism.check": "output.determinism_check",
    "chorais.lineage": "output.lineage",
    "chorais.cognition.run": "output.json",  # cognition default format
    "chorais.errors.list": "output.json",
    
    # Sutarti
    "sutarti.start": "output.runtime_status",
    "sutarti.stop": "output.runtime_status",
    "sutarti.exec": "output.json",
    "sutarti.registry": "output.json",
    "sutarti.cluster": "output.cluster",
    "sutarti.observe": "message.event",  # streaming
    "sutarti.stream": "message.event",   # streaming
    "sutarti.health": "output.runtime_status",
    "sutarti.status": "output.runtime_status",
    "sutarti.errors": "output.json",
    "sutarti.cluster.nodes": "output.cluster",
    "sutarti.mesh.state": "output.cluster",
    
    # Chord
    "chord.run": "output.json",
    "chord.test": "output.test_results",
    "chord.visualise": "output.diagram",
    "chord.explain": "language.explain",
    "chord.inspect": "output.json",
    
    # Cognition
    "cognition.run": "output.json",
    "cognition.explain": "language.explain",
    "cognition.inspect": "output.json",
    "cognition.trace": "output.lineage",
    "cognition.replay": "runtime.replay",
}
