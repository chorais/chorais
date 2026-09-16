"""
HITL-3 Batch G.1 — Testfile Inventory & Validation Harness

G.1.1 — Enumerate all testfiles, categorize, record parse/validation/lowering status
G.1.2 — Full lowering validation (Chord → AST → IR → EffectiveIR)
G.1.3 — Round-trip baseline validation

Surgical precision: Only read-only operations. No modifications to testfiles or parsers.

NOTE: For G.1, we focus on parse + ChordFileIR building. Full EffectiveIR validation
deferred to G.3+ when stage/transition/parallel/wait/aggregate semantics are mature.
"""

import json
import os
import sys
import traceback
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict

# Import Chord infrastructure
from chord.parser.ast import parse_chord_file
from chord.ir.builder import IRBuilder
from chord.ir.types import ChordFileIR
from chord.errors import ChordParseError, ChordIRError


@dataclass
class TestfileStatus:
    """Status record for a single testfile"""
    path: str
    rel_path: str
    category: str
    
    # Parse/AST status
    parse_ok: bool = False
    parse_error: Optional[str] = None
    ast: Optional[Dict[str, Any]] = None
    
    # IR (ChordFileIR) status
    ir_ok: bool = False
    ir_error: Optional[str] = None
    ir: Optional[ChordFileIR] = None
    
    # Declarations found in file
    declarations: Dict[str, List[str]] = None  # {type: [names]}
    
    def __post_init__(self):
        if self.declarations is None:
            self.declarations = {}
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict, excluding AST/IR objects"""
        return {
            'path': self.path,
            'rel_path': self.rel_path,
            'category': self.category,
            'parse_ok': self.parse_ok,
            'parse_error': self.parse_error[:100] if self.parse_error else None,
            'ir_ok': self.ir_ok,
            'ir_error': self.ir_error[:100] if self.ir_error else None,
            'declarations': self.declarations,
        }


class TestfileInventory:
    """Comprehensive testfile inventory and validation harness"""
    
    def __init__(self, test_root: str = "/home/calum/dev/chorais/tests"):
        self.test_root = Path(test_root)
        self.results: Dict[str, TestfileStatus] = {}
        self.category_map = self._build_category_map()
    
    def _build_category_map(self) -> Dict[str, str]:
        """Map directory patterns to categories"""
        return {
            "fixtures/minor": "unit",
            "fixtures/major": "unit",
            "fixtures/breakthrough": "regression",
            "fixtures/chorus": "regression",
            "fixtures/expansions": "unit",
            "fixtures/scena": "unit",
            "fixtures/mvp": "regression",
            "golden": "integration",
            "testdata": "examples",
        }
    
    def _categorize(self, rel_path: str) -> str:
        """Determine category based on path"""
        for pattern, category in self.category_map.items():
            if pattern in rel_path:
                if "invalid" in rel_path:
                    return f"{category}/invalid"
                return category
        return "uncategorized"
    
    def discover_testfiles(self) -> List[Path]:
        """Find all .chord files under tests/"""
        testfiles = sorted(self.test_root.glob("**/*.chord"))
        return testfiles
    
    def parse_testfile(self, filepath: Path) -> Tuple[bool, Optional[Dict[str, Any]], str]:
        """Parse a single testfile, return (success, ast, error_msg)"""
        try:
            ast = parse_chord_file(str(filepath))
            return (True, ast, "")
        except ChordParseError as e:
            return (False, None, f"ChordParseError: {str(e)}")
        except Exception as e:
            return (False, None, f"{type(e).__name__}: {str(e)}")
    
    def lower_to_ir(self, ast: Dict[str, Any]) -> Tuple[bool, Optional[ChordFileIR], str]:
        """Lower AST to ChordFileIR, return (success, ir, error_msg)"""
        try:
            builder = IRBuilder()
            ir = builder.build_file_ir(ast)
            return (True, ir, "")
        except ChordIRError as e:
            return (False, None, f"ChordIRError: {str(e)}")
        except Exception as e:
            return (False, None, f"{type(e).__name__}: {str(e)}")
    
    def extract_declarations(self, file_ir: ChordFileIR) -> Dict[str, List[str]]:
        """Extract declaration types and names from ChordFileIR"""
        decls = {}
        if file_ir.personas:
            decls['persona'] = [f"{ir.name}@{ir.version}" for ir in file_ir.personas.values()]
        if file_ir.clusters:
            decls['cluster'] = [f"{ir.name}@{ir.version}" for ir in file_ir.clusters.values()]
        if file_ir.assemblies:
            decls['assembly'] = [f"{ir.name}@{ir.version}" for ir in file_ir.assemblies.values()]
        if file_ir.choruses:
            decls['chorus'] = [f"{ir.name}@{ir.version}" for ir in file_ir.choruses.values()]
        if file_ir.scenas:
            decls['scena'] = [f"{ir.name}@{ir.version}" for ir in file_ir.scenas.values()]
        if file_ir.profiles:
            decls['profile'] = [f"{ir.name}@{ir.version}" for ir in file_ir.profiles.values()]
        if file_ir.postures:
            decls['posture'] = [f"{ir.name}@{ir.version}" for ir in file_ir.postures.values()]
        if file_ir.expansions:
            decls['expansion'] = [f"{ir.name}@{ir.version}" for ir in file_ir.expansions.values()]
        return decls
    

    
    def inventory_and_validate(self) -> Dict[str, TestfileStatus]:
        """Run full inventory and validation"""
        testfiles = self.discover_testfiles()
        print(f"Discovered {len(testfiles)} testfiles")
        
        for i, filepath in enumerate(testfiles):
            rel_path = str(filepath.relative_to(self.test_root))
            category = self._categorize(rel_path)
            
            print(f"[{i+1}/{len(testfiles)}] {rel_path:<60} ({category:<20})", end=" ")
            
            status = TestfileStatus(
                path=str(filepath),
                rel_path=rel_path,
                category=category,
            )
            
            # Stage 1: Parse to AST
            parse_ok, ast, parse_error = self.parse_testfile(filepath)
            status.parse_ok = parse_ok
            status.parse_error = parse_error if not parse_ok else None
            status.ast = ast
            print("✓ Parse" if parse_ok else f"✗ Parse", end=" ")
            
            if not parse_ok:
                self.results[rel_path] = status
                print()
                continue
            
            # Stage 2: Lower to ChordFileIR
            ir_ok, ir, ir_error = self.lower_to_ir(ast)
            status.ir_ok = ir_ok
            status.ir_error = ir_error if not ir_ok else None
            status.ir = ir
            
            if ir_ok:
                status.declarations = self.extract_declarations(ir)
            
            print("✓ IR" if ir_ok else f"✗ IR", end=" ")
            
            if not ir_ok:
                self.results[rel_path] = status
                print()
                continue
            
            # Declarations found
            decl_str = "; ".join(f"{k}:{len(v)}" for k, v in sorted(status.declarations.items()))
            print(f"({decl_str})" if decl_str else "(no declarations)")
            
            self.results[rel_path] = status
        
        return self.results
    
    def summary_stats(self) -> Dict[str, Any]:
        """Generate summary statistics"""
        total = len(self.results)
        parse_ok = sum(1 for s in self.results.values() if s.parse_ok)
        ir_ok = sum(1 for s in self.results.values() if s.ir_ok)
        
        by_category = {}
        for status in self.results.values():
            cat = status.category
            if cat not in by_category:
                by_category[cat] = {"total": 0, "parse_ok": 0, "ir_ok": 0}
            by_category[cat]["total"] += 1
            if status.parse_ok:
                by_category[cat]["parse_ok"] += 1
            if status.ir_ok:
                by_category[cat]["ir_ok"] += 1
        
        # Collect declaration statistics
        decl_stats = {}
        for status in self.results.values():
            for decl_type, decl_list in status.declarations.items():
                if decl_type not in decl_stats:
                    decl_stats[decl_type] = 0
                decl_stats[decl_type] += len(decl_list)
        
        return {
            "total_files": total,
            "parse_ok": parse_ok,
            "parse_fail": total - parse_ok,
            "ir_ok": ir_ok,
            "ir_fail": parse_ok - ir_ok,
            "by_category": by_category,
            "declarations_found": decl_stats,
        }


if __name__ == "__main__":
    inventory = TestfileInventory()
    results = inventory.inventory_and_validate()
    stats = inventory.summary_stats()
    
    print("\n" + "="*100)
    print("SUMMARY STATISTICS")
    print("="*100)
    print(json.dumps(stats, indent=2))
    
    print("\n" + "="*100)
    print("FAILED/INCOMPLETE FILES")
    print("="*100)
    failed_count = 0
    for rel_path, status in sorted(results.items()):
        if not (status.parse_ok and status.ir_ok):
            failed_count += 1
            print(f"\n{rel_path}")
            if status.parse_error:
                print(f"  Parse Error: {status.parse_error[:150]}")
            if status.ir_error:
                print(f"  IR Error: {status.ir_error[:150]}")
    
    if failed_count == 0:
        print("✓ All files parsed and built successfully!")
    
    # Export results as JSON for further analysis
    results_dict = {k: v.to_dict() for k, v in results.items()}
    with open("/tmp/batch_g1_inventory.json", "w") as f:
        json.dump(results_dict, f, indent=2)
    
    print(f"\nDetailed results saved to /tmp/batch_g1_inventory.json")
    print(f"Total files: {len(results)}")
    print(f"Parse OK: {sum(1 for s in results.values() if s.parse_ok)}")
    print(f"IR OK: {sum(1 for s in results.values() if s.ir_ok)}")

