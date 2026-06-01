# Release v1.0 sutarti.engine.implementation.telemetry-governance

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.implementation.telemetry-governance
Theme: implementation
Semantic Name: engine.implementation.telemetry-governance
Status: Authoritative Draft (Implementation Complete)
Date: 2026-06-01
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Telemetry Contract
- Sutarti Telemetry Safety Contract
- Sutarti Telemetry Verification Contract
- Sutarti Telemetry Exporters Contract
- Sutarti Telemetry Dashboards Contract
- Sutarti Engine Distributed Contract
- Sutarti Engine Implementation Telemetry
- Sutarti Engine Implementation Telemetry-Exporters
- Sutarti Engine Implementation Telemetry-Dashboards
- Sutarti Engine Implementation Distributed-Service
- Sutarti Engine Implementation Local-Service
- Sutarti Engine Implementation Integration
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche implements deterministic telemetry governance for naming, schema, sampling, privacy/export, retention/rotation, correlation, runtime enforcement, and verification hooks.

This tranche implements:
- deterministic naming governance for log event types, metric names, metric label keys, and trace/span names
- deterministic schema governance for logs, metrics, traces, and correlation attributes
- deterministic sampling governance for always/never/rate policies
- deterministic privacy/export governance with redaction/drop enforcement
- deterministic retention/rotation governance and archive naming
- deterministic correlation governance for execution/envelope/sync mappings
- runtime governance enforcement integration in telemetry runtime
- governance verification hooks and deterministic governance errors
- Golden/Dark/Fastlane governance test suites

This tranche does not implement:
- random/time-based telemetry sampling
- private/non-exportable telemetry bypass paths
- nondeterministic rotation or archive naming

## 2. Naming Governance

Implemented in:
- sutarti/engine/telemetry/governance/naming.py

Behavior:
- validates canonical log event type naming (`^[a-z][a-z0-9_]*$`)
- validates canonical metric naming (`^sutarti_[a-z0-9_]+$`)
- validates canonical metric label key naming and rejects nondeterministic keys (`timestamp`, `nonce`, `random`, `uuid`)
- validates canonical span naming (`^[a-z][a-z0-9_.-]*$`)
- rejects dynamic/nondeterministic naming tokens and enforces canonical ordering for labels

## 3. Schema Governance

Implemented in:
- sutarti/engine/telemetry/governance/schema.py

Behavior:
- defines allowed log attributes
- defines allowed metric label keys
- defines allowed trace attributes
- defines allowed correlation attribute keys
- enforces type safety and canonical key ordering
- enforces visibility/export requirements for schema-compliant metadata

## 4. Sampling Governance

Implemented in:
- sutarti/engine/telemetry/governance/sampling.py

Behavior:
- supports deterministic `always`, `never`, and `rate` modes
- deterministic rate sampling uses canonical hash modulo evaluation
- rejects nondeterministic sampling hint keys (for example `random_seed`, `nonce`, `timestamp`)
- integrated into runtime governance enforcement path

## 5. Privacy and Export Governance

Implemented in:
- sutarti/engine/telemetry/governance/privacy.py

Behavior:
- defines exportable/private/redacted/dropped field policies
- enforces privacy/export visibility mode (`public` or `explicit_export`, exported=true)
- redacts sensitive values deterministically
- rejects private/non-exportable fields fail-closed
- used by runtime governance enforcement and dashboard governance checks

## 6. Retention and Rotation Governance

Implemented in:
- sutarti/engine/telemetry/governance/retention.py

Behavior:
- validates deterministic retention config (`rotate_every`, `retain_generations`)
- defines deterministic rotation filenames (`<kind>-<sequence>.jsonl|ndjson`)
- defines deterministic archive naming (`archive/<kind>-g####.tar`)
- rejects nondeterministic archive prefix/config values
- integrated into file exporter rotation naming path

## 7. Correlation Governance

Implemented in:
- sutarti/engine/telemetry/governance/correlation.py

Behavior:
- deterministic execution_id -> trace_id mapping
- deterministic envelope_id -> span_id mapping
- deterministic sync_message_id -> span_id mapping
- lineage-aware trace derivation input support
- deterministic conflict detection and fail-closed ambiguity rejection

## 8. Governance Enforcement

Implemented in:
- sutarti/engine/telemetry/governance/enforcement.py
- sutarti/engine/telemetry/runtime.py

Behavior:
- validates events through naming/schema/privacy/sampling/correlation governance before telemetry emission
- applies fail-closed policy on governance violations
- integrates enforcement for logs, metrics, and traces in telemetry runtime entrypoints
- preserves runtime non-intrusive behavior by capturing internal governance errors and returning `None`

## 9. Governance Verification Hooks

Implemented in:
- sutarti/engine/telemetry/governance/verification.py

Behavior:
- verifies log, metric, and trace governance compliance
- verifies correlation integrity mappings
- verifies retention rule validity
- emits deterministic governance verification failures (`E-SUT-TEL-GOV-VERIFY`)

## 10. Integrations

Updated in:
- sutarti/engine/telemetry/exporters/file_exporter.py
- sutarti/engine/telemetry/dashboards/governance.py
- sutarti/engine/telemetry/__init__.py
- sutarti/engine/telemetry/governance/__init__.py

Behavior:
- file exporter rotation naming uses retention governance rules
- dashboard governance invokes telemetry privacy governance scanning
- telemetry package exports governance primitives for runtime and tests

## 11. Golden/Dark/Fastlane Tests

Implemented tests:
- tests/golden/test_sutarti_telemetry_governance_golden.py
- tests/unit/test_sutarti_telemetry_governance_dark.py
- tests/fastlane/test_sutarti_telemetry_governance_fastlane.py

Golden coverage:
- deterministic naming/schema/sampling/privacy behavior
- deterministic correlation mapping behavior
- deterministic retention/rotation behavior
- deterministic runtime enforcement behavior
- deterministic verification hook behavior

Dark coverage:
- private/sensitive export attempts rejected
- nondeterministic names/labels rejected
- nondeterministic sampling inputs rejected
- invalid correlation mapping rejected
- invalid retention definitions rejected

Fastlane coverage:
- minimal governance determinism check
- minimal privacy enforcement check
- minimal naming/schema runtime check

## 12. Verification

Validation performed:
- `PYTHONPATH=/home/calum/dev/chorais pytest -q tests/golden/test_sutarti_telemetry_governance_golden.py tests/unit/test_sutarti_telemetry_governance_dark.py tests/fastlane/test_sutarti_telemetry_governance_fastlane.py`
- Result: 13 passed

## 13. Determinism and Safety Notes

- governance policies reject nondeterministic naming, labels, and sampling inputs fail-closed
- privacy governance enforces export safety and deterministic redaction
- retention naming is deterministic and sequence-based (no wall clock dependence)
- runtime governance enforcement preserves reproducibility and cross-instance equivalence