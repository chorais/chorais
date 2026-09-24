"""Runtime Diagnostics Layer for Batch I Phase I.4.

Captures, structures, and exposes all runtime-level diagnostic information:
- Hydration logs (I.1: providers, persona, safety, resources, transitions)
- Validation logs (I.3: pass/fail/warning/error per category)
- Envelope logs (I.2: identity, determinism, lineage, governance)
- Replay logs (I.2: ephemeral object regeneration, verification)

RuntimeDiagnosticsBundle is immutable (frozen dataclass) and deterministic.
"""

from dataclasses import dataclass, field
from typing import Any, Optional, Dict, List
import json
import time


@dataclass(frozen=True)
class DiagnosticLogEntry:
    """Immutable diagnostic log entry."""
    
    timestamp: float
    log_step: str  # e.g., "provider_hydration", "persona_validation"
    object_name: str
    object_id: str
    status: str  # "start", "progress", "complete", "warning", "error"
    message: str
    details: dict = field(default_factory=dict)
    provenance: dict = field(default_factory=dict)
    ordering_index: int = 0


@dataclass(frozen=True)
class DiagnosticEvent:
    """Immutable diagnostic event."""
    
    event_type: str  # HYDRATION_PROVIDER_EVENT, VALIDATION_DETERMINISM_EVENT, etc.
    timestamp: float
    step_name: str
    resolved_object: str  # name/id of resolved object
    status: str  # "success", "warning", "error"
    message: str
    provenance: dict = field(default_factory=dict)
    ordering_index: int = 0


@dataclass(frozen=True)
class RuntimeDiagnosticsBundle:
    """Immutable runtime diagnostics bundle."""
    
    # === Identity ===
    scena_name: str
    scena_version: str
    envelope_id: str
    envelope_mode: str  # "new" | "replay"
    
    # === Hydration Diagnostics (from Phase I.1) ===
    provider_hydration_log: tuple = field(default_factory=tuple)
    persona_hydration_log: tuple = field(default_factory=tuple)
    safety_hydration_log: tuple = field(default_factory=tuple)
    resource_hydration_log: tuple = field(default_factory=tuple)
    transition_hydration_log: tuple = field(default_factory=tuple)
    
    # === Validation Diagnostics (from Phase I.3) ===
    provider_validation_log: tuple = field(default_factory=tuple)
    persona_validation_log: tuple = field(default_factory=tuple)
    safety_validation_log: tuple = field(default_factory=tuple)
    resource_validation_log: tuple = field(default_factory=tuple)
    transition_validation_log: tuple = field(default_factory=tuple)
    determinism_validation_log: tuple = field(default_factory=tuple)
    governance_validation_log: tuple = field(default_factory=tuple)
    
    # === Envelope Diagnostics (from Phase I.2) ===
    identity_hydration_log: tuple = field(default_factory=tuple)
    determinism_hydration_log: tuple = field(default_factory=tuple)
    lineage_hydration_log: tuple = field(default_factory=tuple)
    governance_hydration_log: tuple = field(default_factory=tuple)
    envelope_diagnostics_log: tuple = field(default_factory=tuple)
    
    # === Replay Diagnostics (if envelope_mode = "replay") ===
    replay_identity_reconstruction_log: tuple = field(default_factory=tuple)
    replay_determinism_reconstruction_log: tuple = field(default_factory=tuple)
    replay_lineage_reconstruction_log: tuple = field(default_factory=tuple)
    replay_governance_reconstruction_log: tuple = field(default_factory=tuple)
    replay_ephemeral_hydration_log: tuple = field(default_factory=tuple)
    
    # === Diagnostic Events ===
    hydration_events: tuple = field(default_factory=tuple)
    validation_events: tuple = field(default_factory=tuple)
    envelope_events: tuple = field(default_factory=tuple)
    replay_events: tuple = field(default_factory=tuple)
    
    # === Provenance ===
    origins: dict = field(default_factory=dict)
    conflicts: tuple = field(default_factory=tuple)
    inheritance_traces: tuple = field(default_factory=tuple)


class RuntimeDiagnosticsError(Exception):
    """Base diagnostics error."""
    pass


class DiagnosticsCollectionError(RuntimeDiagnosticsError):
    """Error during diagnostics collection."""
    pass


class DiagnosticEventError(RuntimeDiagnosticsError):
    """Error during diagnostic event construction."""
    pass


class RuntimeDiagnosticsCollector:
    """Collects diagnostic logs and events from all runtime phases."""
    
    @staticmethod
    def collect(
        runtime_scena: Any,
        execution_envelope: Any,
        validation_report: Any,
        hub: Optional[Any] = None,
        timestamp: Optional[float] = None
    ) -> RuntimeDiagnosticsBundle:
        """Collect diagnostics from all runtime phases.
        
        Args:
            runtime_scena: RuntimeScena from Phase I.1
            execution_envelope: ExecutionEnvelope from Phase I.2
            validation_report: RuntimeValidationReport from Phase I.3
            hub: Optional hub for replay context
            timestamp: Optional timestamp override (for testing)
        
        Returns:
            RuntimeDiagnosticsBundle (immutable, deterministic)
        
        Raises:
            DiagnosticsCollectionError if collection fails
        """
        
        try:
            timestamp = timestamp or time.time()
            envelope_mode = getattr(execution_envelope, 'execution_mode', 'new')
            
            if envelope_mode == 'replay':
                return RuntimeDiagnosticsCollector._collect_replay(
                    runtime_scena,
                    execution_envelope,
                    validation_report,
                    hub,
                    timestamp
                )
            else:
                return RuntimeDiagnosticsCollector._collect_new(
                    runtime_scena,
                    execution_envelope,
                    validation_report,
                    timestamp
                )
        
        except Exception as e:
            raise DiagnosticsCollectionError(f"Failed to collect diagnostics: {e}") from e
    
    @staticmethod
    def _collect_new(
        runtime_scena: Any,
        execution_envelope: Any,
        validation_report: Any,
        timestamp: float
    ) -> RuntimeDiagnosticsBundle:
        """Collect diagnostics for new execution."""
        
        # === IDENTITY ===
        scena_name = getattr(runtime_scena, 'scena_name', '')
        scena_version = getattr(runtime_scena, 'scena_version', '')
        envelope_id = getattr(execution_envelope, 'envelope_id', '')
        
        # === HYDRATION DIAGNOSTICS (from RuntimeScena) ===
        hydration_logs = getattr(runtime_scena, 'hydration_logs', {})
        
        provider_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            RuntimeDiagnosticsCollector._filter_by_step(hydration_logs, 'provider')
        )
        persona_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            RuntimeDiagnosticsCollector._filter_by_step(hydration_logs, 'persona')
        )
        safety_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            RuntimeDiagnosticsCollector._filter_by_step(hydration_logs, 'safety')
        )
        resource_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            RuntimeDiagnosticsCollector._filter_by_step(hydration_logs, 'resource')
        )
        transition_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            RuntimeDiagnosticsCollector._filter_by_step(hydration_logs, 'transition')
        )
        
        # === VALIDATION DIAGNOSTICS (from RuntimeValidationReport) ===
        has_validation_logs = hasattr(validation_report, 'validation_logs')
        validation_logs_dict = getattr(validation_report, 'validation_logs', {})
        
        provider_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('provider', ())
            if has_validation_logs
            else getattr(validation_report, 'provider_validation_log', ())
        )
        persona_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('persona', ())
            if has_validation_logs
            else getattr(validation_report, 'persona_validation_log', ())
        )
        safety_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('safety', ())
            if has_validation_logs
            else getattr(validation_report, 'safety_validation_log', ())
        )
        resource_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('resource', ())
            if has_validation_logs
            else getattr(validation_report, 'resource_validation_log', ())
        )
        transition_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('transition', ())
            if has_validation_logs
            else getattr(validation_report, 'transition_validation_log', ())
        )
        determinism_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('determinism', ())
            if has_validation_logs
            else getattr(validation_report, 'determinism_validation_log', ())
        )
        governance_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('governance', ())
            if has_validation_logs
            else getattr(validation_report, 'governance_validation_log', ())
        )
        
        # === ENVELOPE DIAGNOSTICS (from ExecutionEnvelope) ===
        envelope_logs = getattr(execution_envelope, 'envelope_hydration_logs', {})
        
        identity_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            RuntimeDiagnosticsCollector._filter_by_step(envelope_logs, 'identity')
        )
        determinism_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            RuntimeDiagnosticsCollector._filter_by_step(envelope_logs, 'determinism')
        )
        lineage_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            RuntimeDiagnosticsCollector._filter_by_step(envelope_logs, 'lineage')
        )
        governance_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            RuntimeDiagnosticsCollector._filter_by_step(envelope_logs, 'governance')
        )
        envelope_diagnostics_log = RuntimeDiagnosticsCollector._extract_log(
            RuntimeDiagnosticsCollector._filter_by_step(envelope_logs, 'diagnostics')
        )
        
        # === EMIT DIAGNOSTIC EVENTS ===
        hydration_events = RuntimeDiagnosticsCollector._emit_hydration_events(
            provider_hydration_log,
            persona_hydration_log,
            safety_hydration_log,
            resource_hydration_log,
            transition_hydration_log
        )
        
        validation_events = RuntimeDiagnosticsCollector._emit_validation_events(
            provider_validation_log,
            persona_validation_log,
            safety_validation_log,
            resource_validation_log,
            transition_validation_log,
            determinism_validation_log,
            governance_validation_log
        )
        
        envelope_events = RuntimeDiagnosticsCollector._emit_envelope_events(
            identity_hydration_log,
            determinism_hydration_log,
            lineage_hydration_log,
            governance_hydration_log,
            envelope_diagnostics_log
        )
        
        # === PROVENANCE ===
        origins = getattr(runtime_scena, 'origins', {})
        conflicts = getattr(runtime_scena, 'conflicts', ())
        inheritance_traces = getattr(runtime_scena, 'inheritance_traces', ())
        
        return RuntimeDiagnosticsBundle(
            scena_name=scena_name,
            scena_version=scena_version,
            envelope_id=envelope_id,
            envelope_mode='new',
            provider_hydration_log=provider_hydration_log,
            persona_hydration_log=persona_hydration_log,
            safety_hydration_log=safety_hydration_log,
            resource_hydration_log=resource_hydration_log,
            transition_hydration_log=transition_hydration_log,
            provider_validation_log=provider_validation_log,
            persona_validation_log=persona_validation_log,
            safety_validation_log=safety_validation_log,
            resource_validation_log=resource_validation_log,
            transition_validation_log=transition_validation_log,
            determinism_validation_log=determinism_validation_log,
            governance_validation_log=governance_validation_log,
            identity_hydration_log=identity_hydration_log,
            determinism_hydration_log=determinism_hydration_log,
            lineage_hydration_log=lineage_hydration_log,
            governance_hydration_log=governance_hydration_log,
            envelope_diagnostics_log=envelope_diagnostics_log,
            hydration_events=hydration_events,
            validation_events=validation_events,
            envelope_events=envelope_events,
            replay_events=tuple(),  # Empty for new execution
            origins=origins,
            conflicts=conflicts,
            inheritance_traces=inheritance_traces
        )
    
    @staticmethod
    def _collect_replay(
        runtime_scena: Any,
        execution_envelope: Any,
        validation_report: Any,
        hub: Optional[Any],
        timestamp: float
    ) -> RuntimeDiagnosticsBundle:
        """Collect diagnostics for replay execution.
        
        Reuse hydration/envelope diagnostics from lineage.
        Regenerate ephemeral objects and re-validate.
        """
        
        # === IDENTITY (reuse from lineage) ===
        scena_name = getattr(runtime_scena, 'scena_name', '')
        scena_version = getattr(runtime_scena, 'scena_version', '')
        envelope_id = getattr(execution_envelope, 'envelope_id', '')
        
        # === REUSE HYDRATION DIAGNOSTICS FROM LINEAGE ===
        # Prefer envelope-carried hydration logs (mock/lineage form); fall back
        # to the re-hydrated RuntimeScena logs filtered by step.
        hydration_logs = getattr(runtime_scena, 'hydration_logs', ())
        provider_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            getattr(execution_envelope, 'provider_hydration_log', None)
            or RuntimeDiagnosticsCollector._filter_by_step(hydration_logs, 'provider')
        )
        persona_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            getattr(execution_envelope, 'persona_hydration_log', None)
            or RuntimeDiagnosticsCollector._filter_by_step(hydration_logs, 'persona')
        )
        safety_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            getattr(execution_envelope, 'safety_hydration_log', None)
            or RuntimeDiagnosticsCollector._filter_by_step(hydration_logs, 'safety')
        )
        resource_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            getattr(execution_envelope, 'resource_hydration_log', None)
            or RuntimeDiagnosticsCollector._filter_by_step(hydration_logs, 'resource')
        )
        transition_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            getattr(execution_envelope, 'transition_hydration_log', None)
            or RuntimeDiagnosticsCollector._filter_by_step(hydration_logs, 'transition')
        )
        
        # === REUSE ENVELOPE DIAGNOSTICS FROM LINEAGE ===
        envelope_logs = getattr(execution_envelope, 'envelope_hydration_logs', ())
        identity_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            getattr(execution_envelope, 'identity_hydration_log', None)
            or RuntimeDiagnosticsCollector._filter_by_step(envelope_logs, 'identity')
        )
        determinism_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            getattr(execution_envelope, 'determinism_hydration_log', None)
            or RuntimeDiagnosticsCollector._filter_by_step(envelope_logs, 'determinism')
        )
        lineage_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            getattr(execution_envelope, 'lineage_hydration_log', None)
            or RuntimeDiagnosticsCollector._filter_by_step(envelope_logs, 'lineage')
        )
        governance_hydration_log = RuntimeDiagnosticsCollector._extract_log(
            getattr(execution_envelope, 'governance_hydration_log', None)
            or RuntimeDiagnosticsCollector._filter_by_step(envelope_logs, 'governance')
        )
        envelope_diagnostics_log = RuntimeDiagnosticsCollector._extract_log(
            getattr(execution_envelope, 'envelope_diagnostics_log', None)
            or RuntimeDiagnosticsCollector._filter_by_step(envelope_logs, 'diagnostics')
        )
        
        # === FRESH VALIDATION DIAGNOSTICS (re-validate) ===
        has_validation_logs = hasattr(validation_report, 'validation_logs')
        validation_logs_dict = getattr(validation_report, 'validation_logs', {})
        
        provider_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('provider', ())
            if has_validation_logs
            else getattr(validation_report, 'provider_validation_log', ())
        )
        persona_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('persona', ())
            if has_validation_logs
            else getattr(validation_report, 'persona_validation_log', ())
        )
        safety_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('safety', ())
            if has_validation_logs
            else getattr(validation_report, 'safety_validation_log', ())
        )
        resource_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('resource', ())
            if has_validation_logs
            else getattr(validation_report, 'resource_validation_log', ())
        )
        transition_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('transition', ())
            if has_validation_logs
            else getattr(validation_report, 'transition_validation_log', ())
        )
        determinism_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('determinism', ())
            if has_validation_logs
            else getattr(validation_report, 'determinism_validation_log', ())
        )
        governance_validation_log = RuntimeDiagnosticsCollector._extract_log(
            validation_logs_dict.get('governance', ())
            if has_validation_logs
            else getattr(validation_report, 'governance_validation_log', ())
        )
        
        # === REPLAY DIAGNOSTICS ===
        replay_identity_reconstruction_log = RuntimeDiagnosticsCollector._emit_replay_reconstruction_log(
            'identity', identity_hydration_log, timestamp
        )
        replay_determinism_reconstruction_log = RuntimeDiagnosticsCollector._emit_replay_reconstruction_log(
            'determinism', determinism_hydration_log, timestamp
        )
        replay_lineage_reconstruction_log = RuntimeDiagnosticsCollector._emit_replay_reconstruction_log(
            'lineage', lineage_hydration_log, timestamp
        )
        replay_governance_reconstruction_log = RuntimeDiagnosticsCollector._emit_replay_reconstruction_log(
            'governance', governance_hydration_log, timestamp
        )
        
        # Ephemeral hydration (placeholder)
        ephemeral_log_entry = DiagnosticLogEntry(
            timestamp=timestamp,
            log_step='replay_ephemeral_hydration',
            object_name='runtime',
            object_id='replay_ephemeral',
            status='complete',
            message='Ephemeral runtime objects regenerated during replay',
            details={},
            provenance={},
            ordering_index=0
        )
        replay_ephemeral_hydration_log = (ephemeral_log_entry,)
        
        # === EMIT DIAGNOSTIC EVENTS ===
        hydration_events = RuntimeDiagnosticsCollector._emit_hydration_events(
            provider_hydration_log,
            persona_hydration_log,
            safety_hydration_log,
            resource_hydration_log,
            transition_hydration_log
        )
        
        validation_events = RuntimeDiagnosticsCollector._emit_validation_events(
            provider_validation_log,
            persona_validation_log,
            safety_validation_log,
            resource_validation_log,
            transition_validation_log,
            determinism_validation_log,
            governance_validation_log
        )
        
        envelope_events = RuntimeDiagnosticsCollector._emit_envelope_events(
            identity_hydration_log,
            determinism_hydration_log,
            lineage_hydration_log,
            governance_hydration_log,
            envelope_diagnostics_log
        )
        
        replay_events = RuntimeDiagnosticsCollector._emit_replay_events(
            replay_identity_reconstruction_log,
            replay_determinism_reconstruction_log,
            replay_lineage_reconstruction_log,
            replay_governance_reconstruction_log,
            replay_ephemeral_hydration_log
        )
        
        # === PROVENANCE (reuse) ===
        origins = getattr(runtime_scena, 'origins', {})
        conflicts = getattr(runtime_scena, 'conflicts', ())
        inheritance_traces = getattr(runtime_scena, 'inheritance_traces', ())
        
        return RuntimeDiagnosticsBundle(
            scena_name=scena_name,
            scena_version=scena_version,
            envelope_id=envelope_id,
            envelope_mode='replay',
            provider_hydration_log=provider_hydration_log,
            persona_hydration_log=persona_hydration_log,
            safety_hydration_log=safety_hydration_log,
            resource_hydration_log=resource_hydration_log,
            transition_hydration_log=transition_hydration_log,
            provider_validation_log=provider_validation_log,
            persona_validation_log=persona_validation_log,
            safety_validation_log=safety_validation_log,
            resource_validation_log=resource_validation_log,
            transition_validation_log=transition_validation_log,
            determinism_validation_log=determinism_validation_log,
            governance_validation_log=governance_validation_log,
            identity_hydration_log=identity_hydration_log,
            determinism_hydration_log=determinism_hydration_log,
            lineage_hydration_log=lineage_hydration_log,
            governance_hydration_log=governance_hydration_log,
            envelope_diagnostics_log=envelope_diagnostics_log,
            replay_identity_reconstruction_log=replay_identity_reconstruction_log,
            replay_determinism_reconstruction_log=replay_determinism_reconstruction_log,
            replay_lineage_reconstruction_log=replay_lineage_reconstruction_log,
            replay_governance_reconstruction_log=replay_governance_reconstruction_log,
            replay_ephemeral_hydration_log=replay_ephemeral_hydration_log,
            hydration_events=hydration_events,
            validation_events=validation_events,
            envelope_events=envelope_events,
            replay_events=replay_events,
            origins=origins,
            conflicts=conflicts,
            inheritance_traces=inheritance_traces
        )
    
    @staticmethod
    def _extract_log(log_entries: Any) -> tuple:
        """Convert log entries to DiagnosticLogEntry tuples.

        Handles the real I.1/I.2/I.3 entry types (HydrationLogEntry,
        EnvelopeHydrationLogEntry, ValidationLogEntry), DiagnosticLogEntry,
        plain tuples, and dicts.
        """
        results = []
        for i, entry in enumerate(log_entries or ()):
            if isinstance(entry, DiagnosticLogEntry):
                results.append(entry)
            elif isinstance(entry, tuple) and len(entry) >= 6:
                # Handle tuple format: (timestamp, step, object_name, object_id, message, provenance, ...)
                timestamp, step, object_name, object_id, message, provenance = entry[:6]
                log_entry = DiagnosticLogEntry(
                    timestamp=timestamp,
                    log_step=step,
                    object_name=object_name,
                    object_id=object_id,
                    status='complete',
                    message=message,
                    details={},
                    provenance=provenance,
                    ordering_index=i
                )
                results.append(log_entry)
            elif isinstance(entry, dict):
                results.append(
                    DiagnosticLogEntry(
                        timestamp=entry.get('timestamp', ''),
                        log_step=entry.get('log_step', entry.get('step', '')),
                        object_name=entry.get('object_name', entry.get('resolved_object', '')),
                        object_id=entry.get('object_id', ''),
                        status=entry.get('status', 'complete'),
                        message=entry.get('message', entry.get('details', '')),
                        details=entry.get('details', {}) if isinstance(entry.get('details', {}), dict) else {},
                        provenance=entry.get('provenance', {}),
                        ordering_index=entry.get('ordering_index', i),
                    )
                )
            else:
                # Real I.1/I.2/I.3 entry objects (HydrationLogEntry,
                # EnvelopeHydrationLogEntry, ValidationLogEntry).
                results.append(
                    DiagnosticLogEntry(
                        timestamp=getattr(entry, 'timestamp', ''),
                        log_step=getattr(entry, 'step', getattr(entry, 'validation_step', '')),
                        object_name=getattr(entry, 'resolved_object', getattr(entry, 'object_name', '')),
                        object_id=getattr(entry, 'object_id', ''),
                        status=getattr(entry, 'result', 'complete'),
                        message=getattr(entry, 'message', getattr(entry, 'details', '')),
                        details={},
                        provenance=getattr(entry, 'provenance', ''),
                        ordering_index=getattr(entry, 'ordering_index', i),
                    )
                )
        return tuple(results)

    @staticmethod
    def _filter_by_step(entries: Any, step: str) -> tuple:
        """Filter a tuple of real log entries by their ``step`` attribute.

        Falls back to the full tuple when entries are not step-tagged (e.g. a
        pre-grouped dict or mock).
        """
        if isinstance(entries, dict):
            # Support both 'provider' and 'provider_log' key forms.
            if step in entries:
                return entries.get(step, ())
            return entries.get(f"{step}_log", ())
        if not entries:
            return ()
        first = entries[0]
        if not hasattr(first, 'step') and not hasattr(first, 'validation_step'):
            return tuple(entries)
        return tuple(e for e in entries if getattr(e, 'step', None) == step)
    
    @staticmethod
    def _emit_hydration_events(
        provider_log: tuple,
        persona_log: tuple,
        safety_log: tuple,
        resource_log: tuple,
        transition_log: tuple
    ) -> tuple:
        """Emit hydration diagnostic events."""
        events = []
        index = 0
        
        for entry in provider_log:
            event = DiagnosticEvent(
                event_type='HYDRATION_PROVIDER_EVENT',
                timestamp=entry.timestamp,
                step_name='provider_hydration',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in persona_log:
            event = DiagnosticEvent(
                event_type='HYDRATION_PERSONA_EVENT',
                timestamp=entry.timestamp,
                step_name='persona_hydration',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in safety_log:
            event = DiagnosticEvent(
                event_type='HYDRATION_SAFETY_EVENT',
                timestamp=entry.timestamp,
                step_name='safety_hydration',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in resource_log:
            event = DiagnosticEvent(
                event_type='HYDRATION_RESOURCE_EVENT',
                timestamp=entry.timestamp,
                step_name='resource_hydration',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in transition_log:
            event = DiagnosticEvent(
                event_type='HYDRATION_TRANSITION_EVENT',
                timestamp=entry.timestamp,
                step_name='transition_hydration',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        return tuple(events)
    
    @staticmethod
    def _emit_validation_events(
        provider_log: tuple,
        persona_log: tuple,
        safety_log: tuple,
        resource_log: tuple,
        transition_log: tuple,
        determinism_log: tuple,
        governance_log: tuple
    ) -> tuple:
        """Emit validation diagnostic events."""
        events = []
        index = 0
        
        for entry in provider_log:
            event = DiagnosticEvent(
                event_type='VALIDATION_PROVIDER_EVENT',
                timestamp=entry.timestamp,
                step_name='provider_validation',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in persona_log:
            event = DiagnosticEvent(
                event_type='VALIDATION_PERSONA_EVENT',
                timestamp=entry.timestamp,
                step_name='persona_validation',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in safety_log:
            event = DiagnosticEvent(
                event_type='VALIDATION_SAFETY_EVENT',
                timestamp=entry.timestamp,
                step_name='safety_validation',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in resource_log:
            event = DiagnosticEvent(
                event_type='VALIDATION_RESOURCE_EVENT',
                timestamp=entry.timestamp,
                step_name='resource_validation',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in transition_log:
            event = DiagnosticEvent(
                event_type='VALIDATION_TRANSITION_EVENT',
                timestamp=entry.timestamp,
                step_name='transition_validation',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in determinism_log:
            event = DiagnosticEvent(
                event_type='VALIDATION_DETERMINISM_EVENT',
                timestamp=entry.timestamp,
                step_name='determinism_validation',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in governance_log:
            event = DiagnosticEvent(
                event_type='VALIDATION_GOVERNANCE_EVENT',
                timestamp=entry.timestamp,
                step_name='governance_validation',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        return tuple(events)
    
    @staticmethod
    def _emit_envelope_events(
        identity_log: tuple,
        determinism_log: tuple,
        lineage_log: tuple,
        governance_log: tuple,
        diagnostics_log: tuple
    ) -> tuple:
        """Emit envelope diagnostic events."""
        events = []
        index = 0
        
        for entry in identity_log:
            event = DiagnosticEvent(
                event_type='ENVELOPE_IDENTITY_EVENT',
                timestamp=entry.timestamp,
                step_name='identity_hydration',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in determinism_log:
            event = DiagnosticEvent(
                event_type='ENVELOPE_DETERMINISM_EVENT',
                timestamp=entry.timestamp,
                step_name='determinism_hydration',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in lineage_log:
            event = DiagnosticEvent(
                event_type='ENVELOPE_LINEAGE_EVENT',
                timestamp=entry.timestamp,
                step_name='lineage_hydration',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in governance_log:
            event = DiagnosticEvent(
                event_type='ENVELOPE_GOVERNANCE_EVENT',
                timestamp=entry.timestamp,
                step_name='governance_hydration',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in diagnostics_log:
            event = DiagnosticEvent(
                event_type='ENVELOPE_DIAGNOSTIC_EVENT',
                timestamp=entry.timestamp,
                step_name='envelope_diagnostics',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        return tuple(events)
    
    @staticmethod
    def _emit_replay_events(
        identity_log: tuple,
        determinism_log: tuple,
        lineage_log: tuple,
        governance_log: tuple,
        ephemeral_log: tuple
    ) -> tuple:
        """Emit replay diagnostic events."""
        events = []
        index = 0
        
        for entry in identity_log:
            event = DiagnosticEvent(
                event_type='REPLAY_IDENTITY_EVENT',
                timestamp=entry.timestamp,
                step_name='replay_identity_reconstruction',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in determinism_log:
            event = DiagnosticEvent(
                event_type='REPLAY_DETERMINISM_EVENT',
                timestamp=entry.timestamp,
                step_name='replay_determinism_reconstruction',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in lineage_log:
            event = DiagnosticEvent(
                event_type='REPLAY_LINEAGE_EVENT',
                timestamp=entry.timestamp,
                step_name='replay_lineage_reconstruction',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in governance_log:
            event = DiagnosticEvent(
                event_type='REPLAY_GOVERNANCE_EVENT',
                timestamp=entry.timestamp,
                step_name='replay_governance_reconstruction',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        for entry in ephemeral_log:
            event = DiagnosticEvent(
                event_type='REPLAY_EPHEMERAL_HYDRATION_EVENT',
                timestamp=entry.timestamp,
                step_name='replay_ephemeral_hydration',
                resolved_object=entry.object_id,
                status='success' if entry.status == 'complete' else 'error',
                message=entry.message,
                provenance=entry.provenance,
                ordering_index=index
            )
            events.append(event)
            index += 1
        
        return tuple(events)
    
    @staticmethod
    def _emit_replay_reconstruction_log(
        category: str,
        original_log: tuple,
        timestamp: float
    ) -> tuple:
        """Emit replay reconstruction log (reuse from lineage)."""
        if not original_log:
            log_entry = DiagnosticLogEntry(
                timestamp=timestamp,
                log_step=f'replay_{category}_reconstruction',
                object_name='envelope',
                object_id=f'envelope_{category}',
                status='complete',
                message=f'{category.capitalize()} metadata reused from lineage',
                details={'reused': True},
                provenance={},
                ordering_index=0
            )
            return (log_entry,)
        
        # Return original log entries as-is (reused)
        return original_log


# ============================================================================
# Backward Compatibility: Error Capture/Format (from old diagnostics module)
# ============================================================================

def _diagnostics_context_value(context: Any, key: str) -> Any:
    """Read a field from a diagnostics context (Mapping or attribute object)."""
    if context is None:
        return None
    if isinstance(context, dict):
        return context.get(key)
    return getattr(context, key, None)


def capture_error(exception: Exception, context: Any = None) -> dict:
    """Capture exception info for diagnostics.

    Rich engine contract (2-arg form used by ExecutionEngine):
    - ``error_type`` (mirrored to legacy ``exception_type``): class name
    - ``message``: str(exception)
    - ``context_snapshot``: the exception's own context snapshot, if present
    - ``persona_id`` / ``provider_metadata`` / ``logs``: projected from the
      execution context when provided
    - ``traceback``: legacy capture contract retained

    Deterministic: contains no wall-clock fields.
    """
    import traceback
    diagnostics: Dict[str, Any] = {
        "error_type": type(exception).__name__,
        "exception_type": type(exception).__name__,
        "message": str(exception),
        "traceback": traceback.format_exc(),
    }
    snapshot = getattr(exception, "context_snapshot", None)
    if isinstance(snapshot, dict) and snapshot:
        diagnostics["context_snapshot"] = dict(snapshot)
    if context is not None:
        metadata = _diagnostics_context_value(context, "metadata")
        if isinstance(metadata, dict):
            persona_id = metadata.get("persona_id")
            if persona_id is not None:
                diagnostics["persona_id"] = persona_id
        provider_info = _diagnostics_context_value(context, "provider_info")
        if isinstance(provider_info, dict):
            diagnostics["provider_metadata"] = dict(provider_info)
        logs = _diagnostics_context_value(context, "logs")
        if isinstance(logs, (list, tuple)):
            diagnostics["logs"] = list(logs)
    return diagnostics


def format_error(error_info: Any) -> str:
    """Format captured error info for display (deterministic).

    Exception-object form (engine contract): deterministic JSON payload with
    ``error_type``/``message`` and no traceback by default.
    Dict form (legacy): ``"Type: message"`` text.
    """
    if isinstance(error_info, dict):
        return f"{error_info.get('exception_type', 'Unknown')}: {error_info.get('message', 'No message')}"
    payload: Dict[str, Any] = {
        "error_type": type(error_info).__name__,
        "message": str(error_info),
    }
    snapshot = getattr(error_info, "context_snapshot", None)
    if isinstance(snapshot, dict) and snapshot:
        payload["context_snapshot"] = dict(snapshot)
    return json.dumps(payload, sort_keys=True, separators=(",", ":"))
