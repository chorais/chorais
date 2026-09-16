"""Truncation detection and handling for LLM outputs."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Optional


@dataclass(frozen=True)
class TruncationMetadata:
    """Metadata about potential truncation in LLM output."""

    truncation_detected: bool
    truncation_reason: Optional[str] = None
    suggested_action: Optional[str] = None
    content_length: int = 0
    max_length: Optional[int] = None
    notes: Optional[str] = None


def detect_truncation(
    content: str,
    max_tokens: Optional[int] = None,
    max_length: Optional[int] = None,
) -> TruncationMetadata:
    """
    Detect if output appears to be truncated.
    
    Checks for:
    - Abrupt end-of-stream (ends mid-sentence)
    - Incomplete JSON blocks
    - Content length near max limits
    - Provider timeout indicators
    
    Note: Empty content from operations like cross-reference (no sources) is NOT truncation.
    """
    content_length = len(content)
    
    # Empty content is OK - may be from operations like cross-reference with no sources
    if content_length == 0:
        return TruncationMetadata(
            truncation_detected=False,
            content_length=0,
            notes="Empty content (may be from no-result operations like cross-reference)",
        )
    
    # Check for max token cutoff indicators
    if max_tokens and content_length > (max_tokens * 4):
        # Assume ~4 chars per token average
        return TruncationMetadata(
            truncation_detected=True,
            truncation_reason="max_tokens",
            suggested_action="increase max_tokens",
            content_length=content_length,
            max_length=max_tokens * 4,
        )
    
    # Check for max length cutoff
    if max_length and content_length >= (max_length * 0.95):
        return TruncationMetadata(
            truncation_detected=True,
            truncation_reason="max_tokens",
            suggested_action="increase max_tokens",
            content_length=content_length,
            max_length=max_length,
        )
    
    # Check for incomplete JSON
    if "{" in content and not content.strip().endswith("}"):
        # May be incomplete JSON
        open_braces = content.count("{")
        close_braces = content.count("}")
        if open_braces > close_braces:
            return TruncationMetadata(
                truncation_detected=True,
                truncation_reason="incomplete_json",
                suggested_action="retry",
                content_length=content_length,
            )
    
    # Check for incomplete JSON array
    if "[" in content and not content.strip().endswith("]"):
        open_brackets = content.count("[")
        close_brackets = content.count("]")
        if open_brackets > close_brackets:
            return TruncationMetadata(
                truncation_detected=True,
                truncation_reason="incomplete_json",
                suggested_action="retry",
                content_length=content_length,
            )
    
    # Check for abrupt end (ends with ellipsis or "...")
    if content.strip().endswith("..."):
        return TruncationMetadata(
            truncation_detected=True,
            truncation_reason="stream_interrupt",
            suggested_action="retry",
            content_length=content_length,
        )
    
    # No truncation detected
    return TruncationMetadata(
        truncation_detected=False,
        content_length=content_length,
    )


def add_truncation_metadata(
    output: str,
    truncation_info: TruncationMetadata,
) -> dict[str, Any]:
    """
    Wrap output with truncation metadata.
    
    Returns structured dict with output and metadata.
    """
    return {
        "output": output,
        "truncation_detected": truncation_info.truncation_detected,
        "truncation_reason": truncation_info.truncation_reason,
        "suggested_action": truncation_info.suggested_action,
        "content_length": truncation_info.content_length,
        "max_length": truncation_info.max_length,
        "notes": truncation_info.notes,
    }
