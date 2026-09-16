================================================================================
CHORAIS ENVELOPE TAXONOMY & VERSIONING
================================================================================

Document Version: 1.0
Last Updated: 2026-09-09
Status: ACTIVE

This document describes the complete envelope taxonomy for Chorais, including:
- All envelope types and versions
- Fragment definitions
- Abyss object kinds
- Versioning and deprecation policies
- Determinism guarantees

================================================================================
1. ENVELOPE CATEGORIES
================================================================================

1.1 Output Envelopes (Execution Results)
───────────────────────────────────────

Profiling Envelopes:
├─ output.profiling@v1 (CURRENT)
│  ├─ Fragment: profile_execution_metrics
│  ├─ Fragment: function_call_times
│  ├─ Fragment: memory_usage_stats
│  └─ Introduced: 2026-01-01

Lineage Envelopes:
├─ output.lineage@v1 (CURRENT)
│  ├─ Fragment: lineage_graph
│  ├─ Fragment: data_dependencies
│  ├─ Fragment: transformation_steps
│  └─ Introduced: 2026-01-01

Cluster Envelopes:
├─ output.cluster@v1 (CURRENT)
│  ├─ Fragment: cluster_state
│  ├─ Fragment: ring_hash
│  ├─ Fragment: view_version
│  ├─ Fragment: node_positions
│  └─ Introduced: 2026-01-01

Presence Envelopes:
├─ output.presence@v1 (CURRENT)
│  ├─ Fragment: heartbeat
│  ├─ Fragment: node_status
│  ├─ Fragment: connectivity_matrix
│  └─ Introduced: 2026-01-01

Governance Envelopes:
├─ output.governance@v1 (CURRENT)
│  ├─ Fragment: policy_compliance
│  ├─ Fragment: slo_status
│  └─ Introduced: 2026-01-01

Dashboard Envelopes:
├─ output.dashboard@v1 (CURRENT)
│  ├─ Fragment: health_scores
│  ├─ Fragment: alerts
│  └─ Introduced: 2026-09-09

Drift Report Envelopes:
├─ output.drift_report@v1 (CURRENT)
│  ├─ Fragment: drift_issues
│  ├─ Fragment: affected_envelopes
│  └─ Introduced: 2026-09-09

Determinism Audit Envelopes:
├─ output.determinism_audit@v1 (CURRENT)
│  ├─ Fragment: audit_results
│  ├─ Fragment: mismatch_summary
│  └─ Introduced: 2026-09-09

Compliance Report Envelopes:
├─ output.compliance_report@v1 (CURRENT)
│  ├─ Fragment: compliance_scores
│  ├─ Fragment: violations
│  └─ Introduced: 2026-09-09

Governance Incident Envelopes:
├─ output.governance_incident@v1 (CURRENT)
│  ├─ Fragment: incident_details
│  ├─ Fragment: remediation_steps
│  └─ Introduced: 2026-09-09

Deprecation Warning Envelopes:
├─ output.deprecation_warning@v1 (CURRENT)
│  ├─ Fragment: deprecation_info
│  ├─ Fragment: migration_guide
│  └─ Introduced: 2026-09-09

Design Review Log Envelopes:
├─ output.design_review_log@v1 (CURRENT)
│  ├─ Fragment: review_summary
│  ├─ Fragment: decision_rationale
│  └─ Introduced: 2026-09-09

1.2 Message Envelopes (Events & Traces)
────────────────────────────────────

Event Messages:
├─ message.event@v1 (CURRENT)
│  ├─ Fragment: event_data
│  ├─ Fragment: timestamp
│  └─ Introduced: 2026-01-01

Trace Messages:
├─ message.trace@v1 (CURRENT)
│  ├─ Fragment: trace_entry
│  ├─ Fragment: trace_hash
│  └─ Introduced: 2026-01-01

1.3 Runtime Envelopes (Execution Control)
─────────────────────────────────────

Execution Envelopes:
├─ runtime.execution@v1 (CURRENT)
│  ├─ Fragment: execution_context
│  ├─ Fragment: execution_result
│  └─ Introduced: 2026-01-01

Error Envelopes:
├─ runtime.error@v1 (CURRENT)
│  ├─ Fragment: error_details
│  ├─ Fragment: error_context
│  └─ Introduced: 2026-01-01

================================================================================
2. FRAGMENT CATALOG
================================================================================

Profile Fragments:
├─ profile_execution_metrics
│  ├─ Type: Dict
│  ├─ Fields: {"latency_ms": float, "throughput": int}
│  └─ Required: Yes
├─ function_call_times
│  ├─ Type: List[Dict]
│  ├─ Fields: [{"function": str, "time_ms": float}]
│  └─ Required: No

Lineage Fragments:
├─ lineage_graph
│  ├─ Type: Dict
│  ├─ Fields: {"nodes": List, "edges": List}
│  └─ Required: Yes
├─ data_dependencies
│  ├─ Type: Dict
│  ├─ Fields: {"sources": List, "targets": List}
│  └─ Required: No

Cluster Fragments:
├─ cluster_state
│  ├─ Type: Dict
│  ├─ Fields: {"nodes": int, "ready": int}
│  └─ Required: Yes
├─ ring_hash
│  ├─ Type: str
│  ├─ Format: Hex string
│  └─ Required: Yes
├─ view_version
│  ├─ Type: int
│  ├─ Monotonic: Yes
│  └─ Required: Yes

Governance Fragments:
├─ policy_compliance
│  ├─ Type: float (0-100)
│  ├─ Range: [0, 100]
│  └─ Required: Yes
├─ slo_status
│  ├─ Type: Dict
│  ├─ Fields: {"passed": int, "failed": int}
│  └─ Required: Yes

Health Fragments:
├─ health_scores
│  ├─ Type: Dict
│  ├─ Fields: {"overall": float, "component": Dict}
│  └─ Required: Yes
├─ alerts
│  ├─ Type: List[Dict]
│  ├─ Fields: [{"severity": str, "message": str}]
│  └─ Required: No

================================================================================
3. ABYSS OBJECT KINDS
================================================================================

Diagram Object Kinds:
├─ diagram@v1 (CURRENT)
│  ├─ Path: /abyss/diagrams/v1/{diagram_id}
│  ├─ Content-Type: application/json
│  └─ Introduced: 2026-01-01

Trace Object Kinds:
├─ trace@v1 (CURRENT)
│  ├─ Path: /abyss/traces/v1/{trace_id}
│  ├─ Content-Type: application/jsonl
│  └─ Introduced: 2026-01-01

Profile Object Kinds:
├─ profile@v1 (CURRENT)
│  ├─ Path: /abyss/profiles/v1/{profile_id}
│  ├─ Content-Type: application/json
│  └─ Introduced: 2026-01-01

Lineage Object Kinds:
├─ lineage@v1 (CURRENT)
│  ├─ Path: /abyss/lineage/v1/{lineage_id}
│  ├─ Content-Type: application/json
│  └─ Introduced: 2026-01-01

================================================================================
4. VERSION NEGOTIATION RULES
================================================================================

Version Selection (Deterministic):
┌─────────────────────────────────────────────────────────────────────────┐
│ IF requested_version is specified AND available                         │
│    THEN use requested_version                                          │
│ ELSE IF default_version is available                                   │
│    THEN use default_version                                            │
│ ELSE                                                                    │
│    THEN use max(available_versions)                                   │
└─────────────────────────────────────────────────────────────────────────┘

Producer-Consumer Negotiation (Deterministic):
┌─────────────────────────────────────────────────────────────────────────┐
│ IF both producer_version AND consumer_version specified                │
│    THEN use min(producer_version, consumer_version)  [compatibility]   │
│ ELSE IF producer_version specified                                     │
│    THEN use producer_version                                           │
│ ELSE IF consumer_version specified                                     │
│    THEN use consumer_version                                           │
│ ELSE                                                                    │
│    THEN use default_version                                            │
└─────────────────────────────────────────────────────────────────────────┘

================================================================================
5. DETERMINISM GUARANTEES
================================================================================

5.1 Canonical JSON Rules
────────────────────────

All envelope payloads MUST be serializable to canonical JSON format:
✓ Keys sorted alphabetically
✓ No trailing whitespace
✓ No comments
✓ Strings escaped consistently
✓ Numbers without leading zeros
✓ No undefined or null values (except explicitly allowed)

Example:
  {"z": 1, "a": 2}  ✗ (keys not sorted)
  {"a": 2, "z": 1}  ✓ (keys sorted)

5.2 Fragment Ordering Rules
────────────────────────────

Fragment order in envelopes MUST be deterministic:
✓ Fragments ordered by name (alphabetically)
✓ Fragment contents ordered deterministically
✓ Lists maintain stable order

5.3 AbyssRef Format Rules
──────────────────────────

AbyssRef URIs MUST follow format:
  abyss://{node_id}/v{version}/{object_kind}/{object_id}

Example:
  abyss://node_001/v1/diagram/d12345
  abyss://node_002/v1/trace/t67890

5.4 Version Immutability
────────────────────────

✓ Version numbers never change
✓ Once a version is published, it cannot be modified
✓ Corrections require new version
✓ Version selection must be deterministic

================================================================================
6. DEPRECATION POLICY
================================================================================

6.1 Deprecation Lifecycle
──────────────────────────

Stages:
1. ACTIVE
   - Envelope actively used and supported
   - No warnings

2. DEPRECATED_WARNING
   - Envelope still functional
   - Warning on every use
   - Migration guide provided
   - Removal planned in 6-12 months

3. DEPRECATED_SOFT
   - Envelope still functional
   - Strong discouragement
   - Migration guide available
   - Removal planned in 1-3 months

4. DEPRECATED_HARD
   - Envelope still functional
   - Blocked in strict mode (--governance-mode=strict)
   - Migration mandatory for new code
   - Removal imminent

5. REMOVED
   - Envelope no longer available
   - All uses must migrate
   - No recovery possible

6.2 Migration Paths
────────────────────

Current migration paths (v1 → v2):
├─ output.profiling@v1 → output.profiling@v2 (planned for v2.1)
├─ output.lineage@v1 → output.lineage@v2 (planned for v2.1)
├─ message.event@v1 → message.event@v2 (planned for v2.2)
└─ (more v2 migrations planned for future releases)

================================================================================
7. DESIGN REVIEW WORKFLOW
================================================================================

Envelope Proposal Process:

Step 1: Submit Proposal
└─ Fill envelope proposal template
   ├─ Envelope type name
   ├─ Version number
   ├─ Fragment definitions
   ├─ Converter specification
   ├─ Determinism rules
   └─ Impact analysis

Step 2: Assign Reviewers
└─ 3-5 reviewers assigned
   ├─ Architecture team
   ├─ Governance team
   ├─ SDK team
   └─ Runtime team

Step 3: Review Period
└─ 5-10 business days
   ├─ Reviewers examine proposal
   ├─ Comments and concerns raised
   ├─ Questions answered
   └─ Proposals refined

Step 4: Decision
└─ Three outcomes:
   ├─ APPROVED (no conditions)
   ├─ APPROVED_WITH_CONDITIONS (conditions must be met)
   └─ REJECTED (design issues, resubmit if addressed)

Step 5: Implementation
└─ Once approved, implement in all layers:
   ├─ SDK/envelopes.py
   ├─ Abyss storage
   ├─ Converters
   ├─ Formatters
   ├─ CLI output
   └─ Governance rules

================================================================================
8. IMPLEMENTATION CHECKLIST (NEW ENVELOPE TYPE)
================================================================================

For each new envelope type, ensure:

□ Envelope type name follows pattern (category.name@vN)
□ Fragment definitions documented
□ Converter implemented for all supported versions
□ Formatter implemented (text, JSON, YAML)
□ Abyss storage policy defined
□ Determinism rules documented
□ SLO definitions added
□ Governance checks implemented
□ CLI output formatting added
□ SDK hydration implemented
□ Migration guide written
□ Test suite created (unit + integration)
□ Design review approved
□ Documentation updated
□ Changelog entry added

================================================================================
9. QUICK REFERENCE
================================================================================

Current Envelope Count: 13 types, all v1

Active Envelope Types:
  Output:   11 (profiling, lineage, cluster, presence, governance, dashboard,
               drift_report, determinism_audit, compliance_report,
               governance_incident, deprecation_warning, design_review_log)
  Message:   2 (event, trace)
  Runtime:   2 (execution, error)

Fragment Count: 30+ defined

Abyss Object Kinds: 4 (diagram, trace, profile, lineage)

Default Version: 1 (for all envelope types)

Deprecation Status:
  Active:      13 envelope types
  Deprecated:  0 envelope types
  Removed:     0 envelope types

================================================================================
END OF DOCUMENT
================================================================================
