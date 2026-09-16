================================================================================
CHORAIS ENVELOPE MIGRATION GUIDE
================================================================================

Document Version: 1.0
Last Updated: 2026-09-09
Status: ACTIVE

This document describes how to migrate between envelope versions.
Currently, all envelope types are v1.
This guide documents the process and planned v2 migrations.

================================================================================
1. MIGRATION PRINCIPLES
================================================================================

1.1 Backward Compatibility
───────────────────────────

All migrations follow these principles:
✓ Older versions remain supported during deprecation period
✓ New versions are optional (not forced)
✓ Clients can mix versions during transition
✓ No breaking changes during deprecation
✓ Full rollback possible for 12 months after new version release

1.2 Determinism During Migration
──────────────────────────────────

Critical rules:
✓ Version negotiation is deterministic
✓ Canonical JSON format maintained across versions
✓ Fragment ordering consistent
✓ AbyssRef paths stable
✓ Version selection reproducible

================================================================================
2. CURRENT STATE (v1)
================================================================================

All 13 envelope types are at v1 and CURRENT status:

Output Envelopes:
├─ output.profiling@v1 (CURRENT)
├─ output.lineage@v1 (CURRENT)
├─ output.cluster@v1 (CURRENT)
├─ output.presence@v1 (CURRENT)
├─ output.governance@v1 (CURRENT)
├─ output.dashboard@v1 (CURRENT)
├─ output.drift_report@v1 (CURRENT)
├─ output.determinism_audit@v1 (CURRENT)
├─ output.compliance_report@v1 (CURRENT)
├─ output.governance_incident@v1 (CURRENT)
├─ output.deprecation_warning@v1 (CURRENT)
└─ output.design_review_log@v1 (CURRENT)

Message Envelopes:
├─ message.event@v1 (CURRENT)
└─ message.trace@v1 (CURRENT)

Runtime Envelopes:
├─ runtime.execution@v1 (CURRENT)
└─ runtime.error@v1 (CURRENT)

================================================================================
3. PLANNED v2 MIGRATIONS
================================================================================

3.1 Phase 2.0 (Planned: Q4 2026)
──────────────────────────────

Envelopes scheduled for v2:
├─ output.profiling@v2
├─ output.lineage@v2
├─ output.cluster@v2
└─ output.presence@v2

Reasons for v2:
├─ Add additional fields without breaking v1
├─ Improve fragment structure
├─ Enhanced determinism guarantees
└─ Performance optimizations

3.2 Phase 2.1 (Planned: Q1 2027)
──────────────────────────────

Envelopes scheduled for v2:
├─ message.event@v2
├─ message.trace@v2
└─ runtime.execution@v2

================================================================================
4. GENERIC MIGRATION PROCEDURE
================================================================================

4.1 For SDK Users (Application Code)
─────────────────────────────────

STEP 1: Update SDK Version
```bash
pip install chorais==X.2.0  # or later version supporting v2
```

STEP 2: No Code Changes Required (Initially)
- v1 envelopes continue to work
- SDK returns v1 envelopes by default
- Migration is gradual

STEP 3: Opt Into v2 (When Ready)
```python
from chorais.sdk import envelopes

# Request v2 for specific envelope type
cluster = envelopes.get_cluster_envelope(version=2)

# Or set default version
envelopes.set_default_version("output.cluster", 2)
```

STEP 4: Update Fragment Access
- v1 fragments work as-is
- v2 may add new fragments
- Use `envelope.get_fragment("new_fragment_v2")` for new fields

STEP 5: Update Serialization
- Canonical JSON format maintained
- No changes to JSON format needed
- Version suffix handled automatically

STEP 6: Validation
```python
# Validate envelope is v2
assert envelope.version == 2

# Check determinism
assert envelope.is_canonical_json()

# Store in Abyss
abyss_ref = envelopes.store_in_abyss(envelope)
assert abyss_ref.contains_version(2)
```

4.2 For Distributed Mesh Nodes
───────────────────────────────

STEP 1: Update Node Software
```bash
docker pull chorais:X.2.0
docker-compose up -d  # Rolling update
```

STEP 2: Mesh Version Negotiation
- Old nodes (v1) continue working
- New nodes (v2) automatically negotiate
- Mixed-version clusters supported for 12 months

STEP 3: Monitor Version Distribution
```bash
chorais governance dashboard  # Shows envelope versions in mesh
```

STEP 4: Gradual Rollout
- Deploy new nodes in phases
- Monitor v1/v2 mix in cluster
- Once 100% upgraded, mark v1 as DEPRECATED_WARNING

4.3 For CLI Users
─────────────────

STEP 1: Update CLI
```bash
pip install --upgrade chorais-cli
chorais --version  # Verify X.2.0+
```

STEP 2: Use v2 in Commands
```bash
# Request v2 output
chorais run --envelope-version=2 --env-type=cluster

# Or use version flag
chorais governance dashboard --version=2
```

STEP 3: Check Compatibility
```bash
chorais governance slo-check  # Shows v1/v2 compatibility
```

STEP 4: Migrate Stored Artifacts
```bash
# CLI provides migration tool
chorais envelopes migrate v1-to-v2 \
  --envelope-type=cluster \
  --source-dir=/path/to/v1/artifacts \
  --target-dir=/path/to/v2/artifacts
```

================================================================================
5. SPECIFIC MIGRATION: output.profiling@v1 → output.profiling@v2
================================================================================

5.1 Changes in v2
──────────────────

NEW FIELDS ADDED:
├─ profile_memory_details (Fragment)
│  └─ Breaks down heap/stack/external memory
├─ profile_cpu_details (Fragment)
│  └─ Adds CPU cache misses, context switches
└─ profile_timestamp_precision
   └─ Microsecond precision (vs millisecond in v1)

FIELDS KEPT FROM v1:
├─ profile_execution_metrics ✓
└─ function_call_times ✓

5.2 Migration Steps (SDK)
──────────────────────────

```python
from chorais.sdk import envelopes
from chorais.sdk.envelopes import ProfileEnvelope

# v1: Load existing envelope
profile_v1 = envelopes.load_profile_envelope("abyss://node/v1/profile/p123")

# Migrate to v2
profile_v2 = envelopes.migrate_profile(profile_v1, target_version=2)

# Verify migration
assert profile_v2.version == 2
assert profile_v2.has_fragment("profile_execution_metrics")
assert profile_v2.has_fragment("profile_memory_details")

# New v2 fields populated automatically
memory_details = profile_v2.get_fragment("profile_memory_details")
assert memory_details is not None

# Store in Abyss with v2 reference
abyss_ref = envelopes.store_in_abyss(profile_v2)
assert "v2" in str(abyss_ref)
```

5.3 Determinism Considerations
──────────────────────────────

When migrating v1 → v2:
✓ Fragment ordering must change (new fragments added alphabetically)
✓ AbyssRef path changes (v1 → v2)
✓ Canonical JSON representation changes
✓ Validation: Re-audit determinism after migration

Verification:
```python
# Before migration
hash_v1 = profile_v1.compute_content_hash()

# Migrate
profile_v2 = envelopes.migrate_profile(profile_v1, target_version=2)

# After migration (hash will change due to version)
hash_v2 = profile_v2.compute_content_hash()
assert hash_v1 != hash_v2  # Expected: version changed

# But content should be consistent
assert profile_v2.get_fragment("profile_execution_metrics") == \
       profile_v1.get_fragment("profile_execution_metrics")
```

5.4 CLI Migration for Profiling
───────────────────────────────

```bash
# Run command and capture v1 profile
chorais run task.py > /tmp/profile_v1.json

# Convert to v2
chorais envelopes migrate v1-to-v2 \
  --envelope-type=profiling \
  --source=/tmp/profile_v1.json \
  --target=/tmp/profile_v2.json

# Verify v2
chorais envelopes validate /tmp/profile_v2.json --version=2
```

================================================================================
6. SPECIFIC MIGRATION: message.event@v1 → message.event@v2
================================================================================

6.1 Changes in v2
──────────────────

NEW FIELDS ADDED:
├─ event_source_version (str)
│  └─ Tracks source of event (CLI, SDK, distributed mesh)
├─ event_correlation_id (str)
│  └─ Links events across trace
├─ event_trace_context (Dict)
│  └─ Embedded trace context
└─ event_determinism_hash (str)
   └─ Hash for determinism verification

FIELDS KEPT FROM v1:
├─ event_data ✓
├─ timestamp ✓
└─ event_type ✓

6.2 Migration Steps (Distributed Mesh)
────────────────────────────────────

```python
from chorais.distributed.mesh import EventBroadcaster

# Old code (v1)
broadcaster = EventBroadcaster()
broadcaster.broadcast_event(event_data)

# New code (v2) - automatic version negotiation
broadcaster.broadcast_event(event_data, version=2)

# Or use negotiation
selected_version = broadcaster.negotiate_version(
    requested_version=2,
    consumer_versions=[1, 2]
)
```

6.3 Abyss Migration for Events
──────────────────────────────

Events stored in Abyss:
- v1: `/abyss/traces/v1/{trace_id}`
- v2: `/abyss/traces/v2/{trace_id}`

Migration tool:
```bash
chorais abyss migrate-object-kind \
  --from=trace@v1 \
  --to=trace@v2 \
  --source-prefix=/abyss/traces/v1 \
  --target-prefix=/abyss/traces/v2
```

================================================================================
7. FALLBACK & ROLLBACK
================================================================================

7.1 If Migration Fails
───────────────────────

Option 1: Revert to v1
```bash
# Downgrade
pip install chorais==X.1.5

# Existing v1 envelopes continue to work
# New v2 code will fail (expected)
```

Option 2: Mixed Mode
```python
# Use both v1 and v2 in same application
profile_v1 = envelopes.load_envelope("abyss://node/v1/profile/p123")
profile_v2 = envelopes.load_envelope("abyss://node/v2/profile/p456")

# Both work independently
assert profile_v1.version == 1
assert profile_v2.version == 2
```

7.2 If v2 Causes Issues in Production
─────────────────────────────────────

Immediate Actions:
1. Set default version back to 1
```python
envelopes.set_default_version("output.profiling", 1)
```

2. Halt new v2 generation
```bash
chorais governance strict-mode  # Disables v2 generation
```

3. Contact support for guidance

4. Revert to previous release
```bash
docker pull chorais:X.1.5
docker-compose up -d
```

================================================================================
8. TESTING MIGRATIONS
================================================================================

8.1 Unit Test Template
───────────────────────

```python
import pytest
from chorais.sdk import envelopes

@pytest.mark.parametrize("version", [1, 2])
def test_envelope_round_trip(version):
    """Test envelope can round-trip with version."""
    original = envelopes.create_cluster_envelope(version=version)
    
    # Serialize
    json_str = original.to_canonical_json()
    
    # Deserialize
    restored = envelopes.from_canonical_json(json_str, version=version)
    
    # Verify
    assert restored.version == version
    assert restored == original
```

8.2 Integration Test Template
──────────────────────────────

```python
def test_v1_to_v2_migration():
    """Test migration from v1 to v2."""
    # Create v1
    v1_envelope = envelopes.create_cluster_envelope(version=1)
    v1_json = v1_envelope.to_canonical_json()
    
    # Migrate to v2
    v2_envelope = envelopes.migrate_cluster(v1_envelope, target_version=2)
    v2_json = v2_envelope.to_canonical_json()
    
    # Verify structure changed
    assert v1_json != v2_json
    
    # Verify backward compat
    v1_fragments = v1_envelope.get_fragment_names()
    v2_fragments = v2_envelope.get_fragment_names()
    assert all(f in v2_fragments for f in v1_fragments)
    
    # Verify determinism
    assert v2_envelope.is_canonical_json()
```

================================================================================
9. TIMELINE & DEPRECATION SCHEDULE
================================================================================

Current (2026-09-09):
├─ All v1 envelopes: ACTIVE
└─ v2 preparation phase

Planned Q4 2026:
├─ v2 envelopes released
├─ v1 marked: DEPRECATED_WARNING
├─ Migration guides published
└─ Support period begins (12 months)

Planned Q4 2027:
├─ v1 marked: DEPRECATED_HARD (strict mode blocks)
├─ New projects required to use v2
└─ v1 code updated in 3 months

Planned Q4 2028:
├─ v1 marked: REMOVED
├─ All v1 support ended
└─ Abyss v1 storage archived

================================================================================
10. TROUBLESHOOTING
================================================================================

Q: "No available versions for output.profiling"
A: Check version registry initialization:
   ```python
   from chorais.distributed.schema.envelope_versioning import initialize_envelope_versions
   initialize_envelope_versions()
   ```

Q: "Version negotiation failed"
A: Ensure both sides support requested version:
   ```python
   available = envelopes.get_available_versions("output.cluster")
   print(f"Available: {available}")
   ```

Q: "Determinism hash mismatch after migration"
A: Check fragment order (must be alphabetical):
   ```python
   frags = envelope.get_fragments_sorted()
   assert frags == sorted(frags, key=lambda x: x['name'])
   ```

Q: "Can't load v2 envelope with v1 code"
A: Upgrade SDK first, then try again:
   ```bash
   pip install --upgrade chorais
   ```

================================================================================
11. SUPPORT & ESCALATION
================================================================================

For migration questions:
├─ Documentation: docs/envelopes/migration.md (this file)
├─ FAQ: docs/envelopes/faq.md
├─ Issues: https://github.com/chorais/chorais/issues
└─ Slack: #envelope-versioning

For production issues:
├─ Page on-call: chorais-oncall@company.com
├─ Severity 1: Post #chorais-incidents
└─ Severity 2-3: File issue with [ENV_VERSION] tag

================================================================================
END OF DOCUMENT
================================================================================
