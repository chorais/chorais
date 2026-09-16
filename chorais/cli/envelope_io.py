"""
Envelope I/O utilities for saving/loading execution envelopes.

Provides deterministic I/O for trace envelopes used in debugging and replay.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Optional


class EnvelopeIO:
    """Utilities for deterministic envelope save/load."""
    
    @staticmethod
    def save_envelope(
        envelope: dict[str, Any],
        path: str | Path,
    ) -> None:
        """
        Save envelope to disk deterministically.
        
        Args:
            envelope: Envelope dictionary
            path: Output file path
            
        Raises:
            IOError: If write fails
        """
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        
        # Write with deterministic JSON (sorted keys)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(envelope, f, sort_keys=True, indent=2)
    
    @staticmethod
    def load_envelope(path: str | Path) -> dict[str, Any]:
        """
        Load envelope from disk.
        
        Args:
            path: Input file path
            
        Returns:
            Envelope dictionary
            
        Raises:
            IOError: If read fails
            json.JSONDecodeError: If JSON is invalid
        """
        path = Path(path)
        
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    @staticmethod
    def validate_envelope(envelope: dict[str, Any]) -> tuple[bool, Optional[str]]:
        """
        Validate envelope structure.
        
        Args:
            envelope: Envelope dictionary
            
        Returns:
            (is_valid, error_message)
        """
        if not isinstance(envelope, dict):
            return False, "Envelope must be a dictionary"
        
        # Basic structure checks
        if 'execution_id' not in envelope and 'trace' not in envelope:
            return False, "Envelope must have either 'execution_id' or 'trace'"
        
        # Check trace structure if present
        if 'trace' in envelope:
            trace = envelope['trace']
            if not isinstance(trace, list):
                return False, "Trace must be a list"
            
            for i, event in enumerate(trace):
                if not isinstance(event, dict):
                    return False, f"Trace event {i} must be a dictionary"
        
        return True, None
    
    @staticmethod
    def merge_envelopes(
        primary: dict[str, Any],
        secondary: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Merge two envelopes with primary taking precedence.
        
        Args:
            primary: Primary envelope
            secondary: Secondary envelope (fallback)
            
        Returns:
            Merged envelope
        """
        result = dict(secondary)
        result.update(primary)
        
        # Merge trace arrays
        if 'trace' in primary and 'trace' in secondary:
            # Combine and deduplicate by event ID if present
            all_events = list(secondary['trace']) + list(primary['trace'])
            
            # Remove duplicates while preserving order
            seen = set()
            unique_events = []
            for event in all_events:
                event_id = event.get('event_id', id(event))
                if event_id not in seen:
                    seen.add(event_id)
                    unique_events.append(event)
            
            result['trace'] = unique_events
        
        # Merge metadata
        if 'metadata' in primary and 'metadata' in secondary:
            merged_metadata = dict(secondary.get('metadata', {}))
            merged_metadata.update(primary.get('metadata', {}))
            result['metadata'] = merged_metadata
        
        return result
    
    @staticmethod
    def to_deterministic_json(
        envelope: dict[str, Any],
        indent: int = 2,
    ) -> str:
        """
        Serialize envelope to deterministic JSON string.
        
        Args:
            envelope: Envelope dictionary
            indent: JSON indentation (None for compact)
            
        Returns:
            Deterministic JSON string
        """
        return json.dumps(envelope, sort_keys=True, indent=indent)
    
    @staticmethod
    def from_json_string(json_str: str) -> dict[str, Any]:
        """
        Parse envelope from JSON string.
        
        Args:
            json_str: JSON string
            
        Returns:
            Envelope dictionary
            
        Raises:
            json.JSONDecodeError: If JSON is invalid
        """
        return json.loads(json_str)


class EnvelopeMetadata:
    """Envelope metadata utilities."""
    
    @staticmethod
    def extract_trace_hash(envelope: dict[str, Any]) -> Optional[str]:
        """Extract trace hash from envelope."""
        metadata = envelope.get('metadata', {})
        return metadata.get('trace_hash')
    
    @staticmethod
    def extract_execution_id(envelope: dict[str, Any]) -> Optional[str]:
        """Extract execution ID from envelope."""
        return envelope.get('execution_id')
    
    @staticmethod
    def extract_truncation_info(envelope: dict[str, Any]) -> Optional[dict]:
        """Extract truncation metadata from envelope."""
        metadata = envelope.get('metadata', {})
        return metadata.get('truncation')
    
    @staticmethod
    def has_error(envelope: dict[str, Any]) -> bool:
        """Check if envelope contains error information."""
        return bool(envelope.get('error') or envelope.get('errors'))
    
    @staticmethod
    def extract_errors(envelope: dict[str, Any]) -> list[dict[str, Any]]:
        """Extract error information from envelope."""
        errors = []
        
        if 'error' in envelope:
            errors.append({'error': envelope['error']})
        
        if 'errors' in envelope and isinstance(envelope['errors'], list):
            errors.extend(envelope['errors'])
        
        # Also check trace for error events
        if 'trace' in envelope:
            for event in envelope['trace']:
                if isinstance(event, dict) and event.get('event_type') == 'error':
                    errors.append(event)
        
        return errors
    
    @staticmethod
    def get_summary(envelope: dict[str, Any]) -> dict[str, Any]:
        """Get summary of envelope contents."""
        return {
            'execution_id': EnvelopeMetadata.extract_execution_id(envelope),
            'trace_hash': EnvelopeMetadata.extract_trace_hash(envelope),
            'trace_events': len(envelope.get('trace', [])),
            'has_error': EnvelopeMetadata.has_error(envelope),
            'error_count': len(EnvelopeMetadata.extract_errors(envelope)),
            'truncation': EnvelopeMetadata.extract_truncation_info(envelope),
            'metadata_keys': list(envelope.get('metadata', {}).keys()),
        }
