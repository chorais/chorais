"""
Chord File Loader for CEIT‑2.8.1.

Loads and parses chord files, producing raw chord structures.
Integrates with CLI color/no-color output.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional

from chord.parser.ast import parse_chord_text
from chord.errors import ChordParseError


@dataclass(frozen=True, slots=True)
class ChordLoadResult:
    """Result of chord file loading."""
    
    source: str
    """Raw chord source."""
    
    filename: Optional[str] = None
    """Original filename."""
    
    encoding: str = "utf-8"
    """File encoding used."""


class ChordLoader:
    """Loader for Chord files."""
    
    def __init__(self, encoding: str = "utf-8"):
        """
        Initialize chord loader.
        
        Args:
            encoding: File encoding (default: utf-8)
        """
        self.encoding = encoding
    
    def load_file(self, path: str) -> ChordLoadResult:
        """
        Load chord file.
        
        Args:
            path: Path to chord file
            
        Returns:
            Chord load result with source and filename
            
        Raises:
            FileNotFoundError: If file does not exist
            IOError: If file cannot be read
        """
        file_path = Path(path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"Chord file not found: {path}")
        
        try:
            source = file_path.read_text(encoding=self.encoding)
        except UnicodeDecodeError as exc:
            raise IOError(f"Cannot decode file with encoding {self.encoding}: {path}") from exc
        except OSError as exc:
            raise IOError(f"Cannot read file: {path}") from exc
        
        return ChordLoadResult(
            source=source,
            filename=file_path.name,
            encoding=self.encoding,
        )
    
    def load_source(
        self,
        source: str,
        filename: Optional[str] = None,
    ) -> ChordLoadResult:
        """
        Load chord from source string.
        
        Args:
            source: Chord source code
            filename: Optional filename for error reporting
            
        Returns:
            Chord load result
        """
        return ChordLoadResult(
            source=source,
            filename=filename,
            encoding=self.encoding,
        )
    
    def parse_chord_ast(
        self,
        load_result: ChordLoadResult,
    ) -> Any:
        """
        Parse chord AST from load result.
        
        Args:
            load_result: Result from load_file() or load_source()
            
        Returns:
            Chord AST dictionary
            
        Raises:
            ChordParseError: If parsing fails
        """
        try:
            # Use parse_chord_text since we already have the source
            ast = parse_chord_text(
                load_result.source,
                filename=load_result.filename,
            )
            return ast
        except ChordParseError:
            raise
        except Exception as exc:
            raise ChordParseError(
                str(exc),
                filename=load_result.filename,
                underlying=exc,
            ) from exc
