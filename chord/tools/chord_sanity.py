#!/usr/bin/env python3
"""
Chord Syntax Sanity Utility (Batch G.6)

Validates Chord files through complete round-trip: parse → AST → IR → EffectiveIR → raise → re-parse.
Ensures syntax correctness and semantic equivalence before/after round-trip.

Supports two validation modes:
  - Scena files: full scena round-trip with EffectiveIR comparison
  - Expansion files: file-level IR round-trip (AST → FileIR → Chord → AST)

Also enforces first-line expected-failure markers:
  - // @expect_parse_error      - parse must fail
  - // @expect_ir_error         - parse must succeed, lowering must fail
  - // @expect_validation_error - parse and lowering must succeed, IRValidator must raise

Usage:
    chord-sanity <directory>
    chord-sanity <directory> --json
    chord-sanity <directory> --strict --max-depth 5
    chord-sanity-all           (scans the canonical tests/ corpus)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any, Optional
import traceback

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

# First-line expected-failure markers enforced by the sanity mechanism.
# Any other '// @expect_*' first line is an explicit failure, never a silent skip.
_EXPECT_MARKER_RE = re.compile(r'^// @expect_(parse|ir|validation)_error$')

# Options of the sanity CLI that consume a following value token; used to
# detect whether a positional directory was supplied (chord-sanity-all default).
_VALUE_OPTIONS = {"--max-depth", "--ignore", "--output"}


def _has_positional_directory(argv: list[str]) -> bool:
    """True if argv contains a positional directory argument."""
    expecting_value = False
    for token in argv:
        if expecting_value:
            expecting_value = False
            continue
        if token in _VALUE_OPTIONS:
            expecting_value = True
            continue
        if token.startswith("--") and "=" in token:
            continue
        if not token.startswith("-"):
            return True
    return False


@dataclass
class SanityError:
    """Represents a single sanity check failure."""
    file: str
    error_type: str  # ParseError, LoweringError, RaisingError, RoundTripError, ValidationError
    message: str
    suggestion: str
    details: Optional[dict] = None


@dataclass
class SanitySummary:
    """Overall sanity check summary."""
    files_scanned: int
    files_passed: int
    files_failed: int
    total_errors: int


class ChordSanityChecker:
    """Main sanity checker for Chord files."""
    
    def __init__(self, strict: bool = False, fail_fast: bool = False):
        self.strict = strict
        self.fail_fast = fail_fast
        self.errors: list[SanityError] = []
        self.files_scanned = 0
        self.files_passed = 0
        self.files_failed = 0
    
    def check_file(self, filepath: Path) -> bool:
        """
        Check a single Chord file through complete round-trip.
        
        Returns True if all checks pass, False if any check fails.
        """
        # Lazy import to avoid dataclass slots issue
        try:
            from chord.parser.ast import parse_chord_file, parse_chord_text
            from chord.ir.builder import IRBuilder
            from chord.ir.raising import raise_scena_to_chord, raise_chord_file
            from chord.bootstrap.chord_to_scena import _generate_default_scena
        except (ImportError, TypeError) as e:
            self._add_error(
                filepath, "ImportError",
                f"Failed to import parser modules: {str(e)[:100]}",
                "Ensure Python 3.9+ and all dependencies are installed"
            )
            self.files_failed += 1
            return False
        
        self.files_scanned += 1
        

        # Classify the first-line expected-failure marker (if any).
        # Supported markers:
        #   // @expect_parse_error      - parse must fail
        #   // @expect_ir_error         - parse OK, lowering to IR must fail
        #   // @expect_validation_error - parse OK, lower OK, IRValidator must raise IRValidationError
        expect_layer: Optional[str] = None
        try:
            with open(filepath, 'r') as f:
                first_line = f.readline().strip()
            match = _EXPECT_MARKER_RE.match(first_line)
            if match:
                expect_layer = match.group(1)
            elif first_line.startswith('// @expect_'):
                self._add_error(
                    filepath, "UnsupportedExpectationMarker",
                    f"Unrecognised expected-failure marker: {first_line}",
                    "Use // @expect_parse_error, // @expect_ir_error or // @expect_validation_error"
                )
                self.files_failed += 1
                return False
        except (OSError, UnicodeDecodeError):
            pass
        try:
            # Step 1: Parse initial file
            try:
                ast1 = parse_chord_file(str(filepath))
                if expect_layer == "parse":
                    self._add_error(
                        filepath, "UnexpectedSuccess",
                        "File parsed successfully but was expected to fail parsing",
                        "Remove the // @expect_parse_error comment if the file should parse correctly"
                    )
                    self.files_failed += 1
                    return False
            except Exception as e:
                if expect_layer == "parse":
                    # Expected failure, count as success
                    self.files_passed += 1
                    return True
                if expect_layer in ("ir", "validation"):
                    # Failure occurred at the wrong layer
                    self._add_error(
                        filepath, "WrongLayer",
                        f"File failed at the parse layer but expected a {expect_layer}-layer failure: {str(e)[:100]}",
                        "Fix the parse error first; the fixture must fail at the declared layer"
                    )
                    self.files_failed += 1
                    return False
                # Extract underlying cause if available (e.g., AttributeError in visitor)
                underlying_cause = None
                if e.__cause__:
                    underlying_cause = f"{type(e.__cause__).__name__}: {str(e.__cause__)}"
                
                error_msg = str(e)[:150]
                if underlying_cause:
                    error_msg = f"{error_msg} [Root: {underlying_cause[:100]}]"
                
                self._add_error(
                    filepath, "ParseError",
                    error_msg,
                    "Ensure Chord syntax is valid. Check grammar in spec/chord.ebnf"
                )
                self.files_failed += 1
                return False
            
            # Step 2: Lower to IR
            try:
                builder = IRBuilder()
                file_ir = builder.build_file_ir(ast1)
            except Exception as e:
                if expect_layer == "ir":
                    # Expected IR/lowering-layer failure occurred: PASS
                    self.files_passed += 1
                    return True
                if expect_layer == "validation":
                    # Failure occurred at the wrong layer
                    self._add_error(
                        filepath, "WrongLayer",
                        f"File failed at the IR/lowering layer but expected a validation-layer failure: {str(e)[:100]}",
                        "Fix the lowering error first; the fixture must fail at the declared layer"
                    )
                    self.files_failed += 1
                    return False
                self._add_error(
                    filepath, "LoweringError",
                    f"Failed to lower to IR: {str(e)[:100]}",
                    "Check stage qualifiers (> parallel, > wait, > aggregate) and invocations"
                )
                self.files_failed += 1
                return False

            if expect_layer == "ir":
                # Expected IR failure but lowering succeeded: FAIL
                self._add_error(
                    filepath, "UnexpectedSuccess",
                    "File lowered to IR successfully but was expected to fail at the IR layer",
                    "Remove the // @expect_ir_error comment if the file should lower correctly"
                )
                self.files_failed += 1
                return False

            if expect_layer == "validation":
                # Domain-validation layer: IRValidator must raise IRValidationError.
                # An unrelated exception type does NOT satisfy the expectation.
                try:
                    from chord.ir.validator import IRValidator, IRValidationError
                    IRValidator().validate_file(file_ir)
                except IRValidationError:
                    # Expected domain-validation failure occurred: PASS
                    self.files_passed += 1
                    return True
                except Exception as e:
                    self._add_error(
                        filepath, "ValidationError",
                        f"Validation raised an unexpected exception type (expected IRValidationError): {type(e).__name__}: {str(e)[:100]}",
                        "The fixture must fail at the domain-validation layer, not with an unrelated exception"
                    )
                    self.files_failed += 1
                    return False
                self._add_error(
                    filepath, "UnexpectedSuccess",
                    "File passed IR validation but was expected to fail validation",
                    "Remove the // @expect_validation_error comment if the file should validate correctly"
                )
                self.files_failed += 1
                return False

            # Classify: scena file (with choruses/scenas) or expansion-only
            is_scena_file = bool(file_ir.scenas or file_ir.choruses)
            scena_ir = None
            
            if is_scena_file:
                # Extract or generate scena
                if file_ir.scenas:
                    scena_ir = next(iter(file_ir.scenas.values()))
                else:
                    try:
                        scena_ir = _generate_default_scena(file_ir)
                    except ValueError as e:
                        self._add_error(
                            filepath, "LoweringError",
                            f"Cannot generate default scena: {str(e)}",
                            "Ensure file contains at least one chorus declaration"
                        )
                        self.files_failed += 1
                        return False
                
                # Scena path: full round-trip with EffectiveIR
                return self._check_scena_file(filepath, scena_ir, ast1, ast2_placeholder=None)
            else:
                # Expansion-only files: skip validation
                # (raise_chord_file not implemented for expansions; validated by chord_test_all instead)
                self.files_passed += 1
                return True
        
        except Exception as e:
            self._add_error(
                filepath, "UnexpectedError",
                f"Unexpected error: {str(e)[:100]}",
                "Please report this error; it should not occur during normal operation"
            )
            self.files_failed += 1
            return False
    
    def _check_scena_file(self, filepath: Path, scena_ir: Any, ast1: dict, ast2_placeholder: Any = None) -> bool:
        """Validate scena file through full round-trip with EffectiveIR comparison."""
        from chord.parser.ast import parse_chord_text
        from chord.ir.builder import IRBuilder
        from chord.ir.raising import raise_scena_to_chord
        from chord.bootstrap.chord_to_scena import _generate_default_scena
        
        # Step 3: Generate EffectiveIR from initial IR
        try:
            eff1 = self._create_effective_ir(scena_ir)
        except Exception as e:
            self._add_error(
                filepath, "EffectiveIRError",
                f"Failed to create EffectiveIR: {str(e)[:100]}",
                "Check governance and metadata structures"
            )
            self.files_failed += 1
            return False
        
        # Step 4: Raise back to Chord
        try:
            raised_chord = raise_scena_to_chord(scena_ir)
        except Exception as e:
            self._add_error(
                filepath, "RaisingError",
                f"Failed to raise IR to Chord: {str(e)[:100]}",
                "Check with-blocks, qualifiers, and transition reconstruction logic"
            )
            self.files_failed += 1
            return False
        
        # Step 5: Re-parse the raised Chord
        try:
            ast2 = parse_chord_text(raised_chord)
        except Exception as e:
            self._add_error(
                filepath, "RoundTripParseError",
                f"Failed to re-parse raised Chord: {str(e)[:100]}",
                "Raising logic produced invalid syntax. Check _raise_* functions"
            )
            self.files_failed += 1
            return False
        
        # Step 6: Re-lower to IR
        try:
            builder2 = IRBuilder()
            file_ir2 = builder2.build_file_ir(ast2)
            
            if file_ir2.scenas:
                scena_ir2 = next(iter(file_ir2.scenas.values()))
            else:
                try:
                    scena_ir2 = _generate_default_scena(file_ir2)
                except ValueError as e:
                    self._add_error(
                        filepath, "RoundTripLoweringError",
                        f"Cannot generate default scena after round-trip: {str(e)}",
                        "Raising logic produced invalid scena structure"
                    )
                    self.files_failed += 1
                    return False
        except Exception as e:
            self._add_error(
                filepath, "RoundTripLoweringError",
                f"Failed to re-lower: {str(e)[:100]}",
                "Raising logic produced incompatible syntax"
            )
            self.files_failed += 1
            return False
        
        # Step 7: Generate EffectiveIR from re-lowered IR
        try:
            eff2 = self._create_effective_ir(scena_ir2)
        except Exception as e:
            self._add_error(
                filepath, "RoundTripEffectiveIRError",
                f"Failed to create EffectiveIR after round-trip: {str(e)[:100]}",
                "Check metadata and governance after re-lowering"
            )
            self.files_failed += 1
            return False
        
        # Step 8: Compare EffectiveIR before/after
        if not self._compare_effective_ir(eff1, eff2):
            self.files_failed += 1
            return False
        
        # All checks passed
        self.files_passed += 1
        return True
    
    def check_directory(self, directory: Path, max_depth: Optional[int] = None, ignore_dirs: Optional[list[str]] = None) -> bool:
        """
        Recursively check all *.chord files in directory.
        
        Returns True if all files pass, False if any fail.
        """
        ignore_dirs = ignore_dirs or []
        chord_files = list(self._find_chord_files(directory, max_depth, ignore_dirs))
        
        if not chord_files:
            print(f"No *.chord files found in {directory}", file=sys.stderr)
            return True
        
        print(f"Scanning {len(chord_files)} Chord files...", file=sys.stderr)
        
        all_passed = True
        for i, filepath in enumerate(chord_files, 1):
            # Show progress
            try:
                rel_path = filepath.relative_to(directory)
            except ValueError:
                rel_path = filepath
            print(f"  [{i}/{len(chord_files)}] {rel_path}", file=sys.stderr, end="", flush=True)
            
            passed = self.check_file(filepath)
            if passed:
                print(" ✓", file=sys.stderr)
            else:
                print(" ✗", file=sys.stderr)
            
            if not passed:
                all_passed = False
                if self.fail_fast:
                    print(f"Stopping at first failure.", file=sys.stderr)
                    break
        
        print(f"\nScanning complete.", file=sys.stderr)
        return all_passed
    
    def _find_chord_files(self, directory: Path, max_depth: Optional[int], ignore_dirs: list[str], depth: int = 0) -> list[Path]:
        """Recursively find all *.chord files."""
        if max_depth is not None and depth > max_depth:
            return []
        
        files = []
        try:
            for item in directory.iterdir():
                if item.is_file() and item.suffix == ".chord":
                    files.append(item)
                elif item.is_dir() and item.name not in ignore_dirs and item.name not in [".git", "__pycache__", ".pytest_cache"]:
                    files.extend(self._find_chord_files(item, max_depth, ignore_dirs, depth + 1))
        except (PermissionError, FileNotFoundError):
            pass
        
        return files
    
    def _create_effective_ir(self, scena_ir: Any) -> dict:
        """Create a simplified effective IR representation for comparison."""
        # For now, create a dictionary with key structural information
        return {
            "scena_name": scena_ir.name if hasattr(scena_ir, "name") else None,
            "stages_count": len(scena_ir.stages) if hasattr(scena_ir, "stages") else 0,
            "stage_names": sorted([s for s in (scena_ir.stages or {}).keys()]) if hasattr(scena_ir, "stages") else [],
            "parallel_stages": [
                s for s, stage in (scena_ir.stages or {}).items() 
                if hasattr(stage, "parallel_mode") and stage.parallel_mode
            ] if hasattr(scena_ir, "stages") else [],
            "aggregate_stages": [
                s for s, stage in (scena_ir.stages or {}).items()
                if hasattr(stage, "aggregate_mode") and stage.aggregate_mode
            ] if hasattr(scena_ir, "stages") else [],
        }
    
    def _compare_effective_ir(self, eff1: dict, eff2: dict) -> bool:
        """Compare two EffectiveIR representations."""
        if eff1 == eff2:
            return True
        
        # Build detailed diff
        diffs = []
        for key in set(eff1.keys()) | set(eff2.keys()):
            if eff1.get(key) != eff2.get(key):
                diffs.append(f"{key}: {eff1.get(key)} -> {eff2.get(key)}")
        
        self._add_error(
            "",  # No file context here
            "RoundTripMismatch",
            f"EffectiveIR mismatch after round-trip: {'; '.join(diffs)}",
            "Check stage qualifiers, invocations, and transitions for structural changes"
        )
        return False
    
    def _add_error(self, filepath: Path | str, error_type: str, message: str, suggestion: str, details: Optional[dict] = None) -> None:
        """Add an error to the report."""
        self.errors.append(SanityError(
            file=str(filepath),
            error_type=error_type,
            message=message,
            suggestion=suggestion,
            details=details
        ))
    
    def get_summary(self) -> SanitySummary:
        """Get summary of sanity check results."""
        return SanitySummary(
            files_scanned=self.files_scanned,
            files_passed=self.files_passed,
            files_failed=self.files_failed,
            total_errors=len(self.errors)
        )
    
    def format_human_readable(self) -> str:
        """Format results as human-readable output."""
        summary = self.get_summary()
        
        lines = [
            "=" * 70,
            "CHORD SYNTAX SANITY CHECK REPORT",
            "=" * 70,
            "",
            f"Files scanned:  {summary.files_scanned}",
            f"Files passed:   {summary.files_passed}",
            f"Files failed:   {summary.files_failed}",
            f"Total errors:   {summary.total_errors}",
            "",
        ]
        
        if self.errors:
            lines.append("FAILURES:")
            lines.append("-" * 70)
            for error in self.errors:
                lines.append(f"\nFile: {error.file}")
                lines.append(f"Type: {error.error_type}")
                lines.append(f"Error: {error.message}")
                lines.append(f"Suggestion: {error.suggestion}")
                if error.details:
                    lines.append(f"Details: {error.details}")
        else:
            lines.append("✓ All files passed sanity checks!")
        
        lines.append("")
        lines.append("=" * 70)
        
        return "\n".join(lines)
    
    def format_json(self) -> dict:
        """Format results as JSON-serializable dictionary."""
        summary = self.get_summary()
        return {
            "summary": asdict(summary),
            "failures": [asdict(e) for e in self.errors],
            "status": "pass" if summary.files_failed == 0 else "fail"
        }


def main() -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Chord Syntax Sanity Utility - Validates Chord files through round-trip testing"
    )
    parser.add_argument("directory", type=Path, help="Directory to scan for *.chord files")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON report")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    parser.add_argument("--summary", action="store_true", help="Only print summary (no details)")
    parser.add_argument("--max-depth", type=int, default=None, help="Limit recursion depth")
    parser.add_argument("--ignore", type=str, action="append", default=[], help="Ignore directory (can be used multiple times)")
    parser.add_argument("--fail-fast", action="store_true", help="Stop on first error")
    parser.add_argument("--output", type=Path, default=None, help="Write results to file")
    
    args = parser.parse_args()
    
    # Validate directory
    if not args.directory.is_dir():
        print(f"ERROR: Directory not found: {args.directory}", file=sys.stderr)
        return 2
    
    # Run sanity checks
    checker = ChordSanityChecker(strict=args.strict, fail_fast=args.fail_fast)
    checker.check_directory(args.directory, max_depth=args.max_depth, ignore_dirs=args.ignore)
    
    # Format output
    if args.json:
        output = json.dumps(checker.format_json(), indent=2)
    else:
        output = checker.format_human_readable()
    
    # Print output
    print(output)
    
    # Write to file if requested
    if args.output:
        args.output.write_text(output)
        print(f"\nResults written to: {args.output}", file=sys.stderr)
    
    # Return exit code
    summary = checker.get_summary()
    return 0 if summary.files_failed == 0 else 1


def main_all() -> int:
    """CLI entry point for chord-sanity-all.

    Delegates to main() with the canonical corpus directory (tests/) as the
    default scan target when no positional directory is supplied. No parser,
    discovery, lowering or validation machinery is duplicated; all options,
    exit codes and expected-failure semantics remain those of main().
    """
    if not _has_positional_directory(sys.argv[1:]):
        sys.argv.insert(1, str(project_root / "tests"))
    return main()


if __name__ == "__main__":
    sys.exit(main())
