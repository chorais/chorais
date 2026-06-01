# Release v1.0 sutarti.engine.implementation.telemetry

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.implementation.telemetry
Theme: implementation
Semantic Name: engine.implementation.telemetry
Status: Authoritative Draft (Implementation Complete)
Date: 2026-06-01
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Engine Distributed Contract
- Sutarti Communication Contract
- Sutarti Engine Registry Contract Suite
- Sutarti Tool & Memory Substrate Contract
- Sutarti Execution Contract
- Sutarti Engine Safety Enforcement Contract
- Sutarti Engine Verification Contracts
- Sutarti Engine Golden/Dark/Fastlane Verification Suite
- Sutarti Engine Implementation Bootstrap
- Sutarti Engine Implementation Registry
- Sutarti Engine Implementation Communication
- Sutarti Engine Implementation Sync
- Sutarti Engine Implementation Substrate
- Sutarti Engine Implementation Execution
- Sutarti Engine Implementation Integration
- Sutarti Engine Implementation Local-Service
- Sutarti Engine Implementation Distributed-Service
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche implements deterministic telemetry as a contract-aligned subsystem integrated into engine runtime, local service, and distributed service.

This tranche implements:
- deterministic structured logging envelopes
- deterministic counters/gauges/histograms
- deterministic tracing and span lineage
- deterministic correlation id derivation from execution/envelope/sync ids
- OTLP-compatible telemetry export surfaces
- Prometheus/OpenMetrics-compatible exposition
- telemetry integration hooks in engine/local-service/distributed-service
- telemetry safety/privacy enforcement and fail-closed dropping behavior
- telemetry verification hooks for logs/metrics/traces/correlation
- Golden, Dark, and Fastlane telemetry tests

This tranche does not implement:
- wall-clock nondeterministic timestamps
- private telemetry payload export bypassing visibility/export contracts

## 2. Structured Logging

Implemented in:
- sutarti/engine/telemetry/logging.py
- sutarti/engine/telemetry/safety.py
- sutarti/engine/telemetry/verification.py

Behavior:
- emits deterministic structured log envelopes with canonical ordering
- includes deterministic fields:
  - log_id (canonical hash projection)
  - timestamp (stable projection from logical_time)
  - level/message/subsystem
  - correlation_ids (execution_id, envelope_id, trace_id, span_id, sync_message_id)
  - metadata (redacted and canonicalized)
- fail-closed on malformed log requests or unsupported levels/subsystems

## 3. Metrics

Implemented in:
- sutarti/engine/telemetry/metrics.py
- sutarti/engine/telemetry/safety.py
- sutarti/engine/telemetry/verification.py

Supported metric families:
- counters
- gauges
- histograms

Behavior:
- deterministic metric names and canonical label tuple ordering
- deterministic snapshots across instances
- rejects nondeterministic labels (`timestamp`, `nonce`, `random`, `uuid`)
- enforces privacy/export redaction for unsafe label keys/values

## 4. Tracing and Correlation

Implemented in:
- sutarti/engine/telemetry/tracing.py
- sutarti/engine/telemetry/correlation.py

Behavior:
- OpenTelemetry-compatible id shapes:
  - trace_id: 32 hex chars
  - span_id: 16 hex chars
- deterministic parent/child modeling and span digests
- deterministic mapping:
  - execution_id -> trace_id
  - envelope_id -> span_id
  - sync_message_id -> span_id
  - subsystem/operation/logical_time -> span fallback
- fail-closed correlation conflict detection for ambiguous or conflicting mappings

## 5. Export Surfaces

Implemented in:
- sutarti/engine/telemetry/exporters/otel_exporter.py
- sutarti/engine/telemetry/exporters/prometheus_exporter.py

OTEL behavior:
- maps internal logs/metrics/spans to OTLP-compatible payload structure
- preserves deterministic ids and attributes
- supports in-process export and pluggable external export callable
- fail-closed on invalid export config or malformed payload

Prometheus/OpenMetrics behavior:
- deterministic text exposition for counters/gauges/histograms
- sorted deterministic metric/label ordering
- supports `prometheus` and `openmetrics` modes
- fail-closed on unsupported exposition modes

## 6. Engine, Local-Service, and Distributed-Service Integration

Integrated in:
- sutarti/engine/runtime/engine.py
- sutarti/engine/local_service/service.py
- sutarti/engine/distributed_service/service.py

Integration behavior:
- emits telemetry for lifecycle transitions and route handling
- emits spans around core request handling and route operations
- increments deterministic metric counters for service/engine events
- exposes Prometheus/OpenMetrics snapshots:
  - local-service: `metrics_exposition(...)`
  - distributed-service: `metrics_exposition(..., allow_distributed=True)`
- distributed metrics exposition is fail-closed when disabled

## 7. Safety and Verification

Safety implemented in:
- sutarti/engine/telemetry/safety.py

Verification implemented in:
- sutarti/engine/telemetry/verification.py

Safety guarantees:
- identity and metadata shape enforcement
- privacy/export mode enforcement
- redaction of sensitive/private fields and values
- unsafe telemetry events are dropped fail-closed with deterministic errors

Verification guarantees:
- log envelope structure and level/subsystem validation
- metric name/label schema validation
- trace/span id and structure validation
- correlation id integrity validation

## 8. Package Exports

Implemented in:
- sutarti/engine/telemetry/__init__.py
- sutarti/engine/telemetry/exporters/__init__.py
- sutarti/engine/__init__.py

Behavior:
- telemetry runtime, core components, errors, and exporters are exported
- TelemetryRuntime is available at sutarti.engine package surface

## 9. Golden/Dark/Fastlane Tests

Implemented tests:
- tests/golden/test_sutarti_telemetry_golden.py
- tests/unit/test_sutarti_telemetry_dark.py
- tests/fastlane/test_sutarti_telemetry_fastlane.py

Golden coverage:
- deterministic structured logging for engine events
- deterministic counters/gauges/histograms
- deterministic traces and correlation ids
- deterministic OTEL and Prometheus export structures
- deterministic integration across engine/local/distributed telemetry hooks

Dark coverage:
- private/sensitive log attempts rejected
- malformed log structure rejected
- nondeterministic labels rejected
- malformed trace metadata rejected
- broken correlation chain conflicts rejected
- invalid OTEL/Prometheus export configuration rejected

Fastlane coverage:
- minimal log determinism check
- minimal metric determinism check
- minimal trace determinism + correlation check

## 10. Verification

Validation performed:
- static diagnostics on telemetry and integration files: clean
- telemetry Golden/Dark/Fastlane tests: 14 passed
- regression suites for integration/local/distributed after telemetry hooks: 57 passed

## 11. Determinism and Contract Notes

- telemetry ids are canonical-hash derived and reproducible across instances
- stable timestamp projection uses logical_time rooted to a fixed epoch projection
- telemetry runtime is fail-closed and non-intrusive: telemetry errors are captured internally and do not alter business-flow outcomes
- envelope-based span ids are deterministic per envelope id to preserve cross-call equivalence

## 12. Next Tranches

This telemetry tranche provides deterministic observability foundations for:
- governance-aware telemetry policy expansion
- richer distributed telemetry fan-out and collection
- persona and orchestration-level observability overlays
