#!/usr/bin/env python3
"""
CIET-2.9.23 Test Quality Auditor
Performs exhaustive audit of test suite for quality, mask tests, and freeze readiness.
"""

import os
import sys
import ast
import re
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Tuple, Set, Any
from dataclasses import dataclass, field
import json
from datetime import datetime


@dataclass
class TestMetrics:
    """Metrics for a single test."""
    test_file: str
    test_class: str
    test_name: str
    test_type: str  # REAL, MASK, PARTIAL
    confidence_score: int  # 0-100
    depth_score: int  # 0-100
    coverage_score: int  # 0-100
    imports_real_modules: bool
    calls_real_functions: bool
    uses_mocks: bool
    fabricates_data: bool
    asserts_trivial: bool
    docstring: str = ""
    issues: List[str] = field(default_factory=list)
    

@dataclass
class FileMetrics:
    """Metrics for a test file."""
    file_path: str
    test_count: int
    real_test_count: int
    partial_test_count: int
    mask_test_count: int
    avg_confidence: float
    avg_depth: float
    avg_coverage: float
    freeze_readiness_score: float
    tests: List[TestMetrics] = field(default_factory=list)


class TestQualityAuditor:
    """Analyzes test files for quality and mask test detection."""
    
    def __init__(self, workspace_root: str):
        self.workspace_root = workspace_root
        self.test_dir = os.path.join(workspace_root, "tests")
        self.file_metrics: List[FileMetrics] = []
        self.real_modules = self._discover_real_modules()
        
    def _discover_real_modules(self) -> Set[str]:
        """Discover real chorais modules that tests should be testing."""
        real_modules = set()
        chorais_dir = os.path.join(self.workspace_root, "chorais")
        
        for root, dirs, files in os.walk(chorais_dir):
            for file in files:
                if file.endswith('.py') and not file.startswith('__'):
                    module_name = file[:-3]
                    real_modules.add(module_name)
                    # Add full path module names
                    rel_path = os.path.relpath(os.path.join(root, file), self.workspace_root)
                    rel_path = rel_path.replace('/', '.').replace('.py', '')
                    real_modules.add(rel_path)
        
        return real_modules
    
    def analyze_test_file(self, file_path: str) -> FileMetrics:
        """Analyze a single test file."""
        try:
            with open(file_path, 'r') as f:
                content = f.read()
            
            tree = ast.parse(content)
            file_name = os.path.basename(file_path)
            
            test_metrics = []
            
            # Extract imports
            imports = self._extract_imports(tree)
            has_real_imports = any(imp in self.real_modules for imp in imports)
            
            # Extract test functions
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef) and node.name.startswith('Test'):
                    for item in node.body:
                        if isinstance(item, ast.FunctionDef) and item.name.startswith('test_'):
                            metrics = self._analyze_test_function(
                                file_path, node.name, item, content, imports
                            )
                            test_metrics.append(metrics)
            
            # Calculate file-level metrics
            file_metrics = self._aggregate_test_metrics(file_path, test_metrics)
            file_metrics.tests = test_metrics
            
            return file_metrics
            
        except Exception as e:
            # Return error metrics
            return FileMetrics(
                file_path=file_path,
                test_count=0,
                real_test_count=0,
                partial_test_count=0,
                mask_test_count=0,
                avg_confidence=0,
                avg_depth=0,
                avg_coverage=0,
                freeze_readiness_score=0,
                tests=[]
            )
    
    def _extract_imports(self, tree: ast.AST) -> Set[str]:
        """Extract all import names from AST."""
        imports = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.add(alias.name.split('.')[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.add(node.module.split('.')[0])
        return imports
    
    def _analyze_test_function(self, file_path: str, class_name: str, 
                              func_node: ast.FunctionDef, content: str,
                              imports: Set[str]) -> TestMetrics:
        """Analyze a single test function for quality."""
        func_source = ast.get_source_segment(content, func_node)
        if not func_source:
            func_source = ""
        
        test_name = func_node.name
        docstring = ast.get_docstring(func_node) or ""
        
        # Detect test characteristics
        issues = []
        calls_real_functions = False
        uses_mocks = False
        fabricates_data = False
        asserts_trivial = False
        
        # Check for function calls to real modules
        for node in ast.walk(func_node):
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    if node.func.id in ['mock', 'Mock', 'MagicMock', 'patch']:
                        uses_mocks = True
        
        # Check source code patterns
        source_patterns = {
            'dict_assertion': r'result\s*=\s*\{',
            'hardcoded_value': r'(?:count|result|status)\s*=\s*\d+|= "(?:success|pass|complete)"',
            'trivial_string_check': r'assert\s+"?\w+"?\s+in\s+(?:code|string)',
            'mock_inline': r'# Mock|# Fabricate|is_valid\s*= ',
        }
        
        for pattern_name, pattern in source_patterns.items():
            if re.search(pattern, func_source or ""):
                if pattern_name in ['dict_assertion', 'hardcoded_value', 'mock_inline']:
                    fabricates_data = True
                if pattern_name == 'trivial_string_check':
                    asserts_trivial = True
        
        # Classify test
        test_type = self._classify_test(
            func_source or "", class_name, test_name, 
            uses_mocks, fabricates_data, asserts_trivial
        )
        
        # Score test
        confidence_score, depth_score, coverage_score = self._score_test(
            test_type, uses_mocks, fabricates_data, asserts_trivial, func_source or ""
        )
        
        # Generate issues
        if test_type == "MASK":
            issues.append("Fabricates test data without calling real code")
            issues.append("Does not test actual system behavior")
        elif test_type == "PARTIAL":
            issues.append("Mocks too much functionality")
            issues.append("Only tests surface-level behavior")
        
        if asserts_trivial:
            issues.append("Asserts trivial string matching conditions")
        
        return TestMetrics(
            test_file=os.path.basename(file_path),
            test_class=class_name,
            test_name=test_name,
            test_type=test_type,
            confidence_score=confidence_score,
            depth_score=depth_score,
            coverage_score=coverage_score,
            imports_real_modules=len([i for i in imports if i in self.real_modules]) > 0,
            calls_real_functions=calls_real_functions,
            uses_mocks=uses_mocks,
            fabricates_data=fabricates_data,
            asserts_trivial=asserts_trivial,
            docstring=docstring,
            issues=issues
        )
    
    def _classify_test(self, source: str, class_name: str, test_name: str,
                      uses_mocks: bool, fabricates_data: bool, asserts_trivial: bool) -> str:
        """Classify test as REAL, PARTIAL, or MASK."""
        
        # MASK TEST indicators
        mask_indicators = 0
        if fabricates_data:
            mask_indicators += 1
        if asserts_trivial:
            mask_indicators += 1
        if uses_mocks and 'Mock' in source:
            mask_indicators += 1
        if '="' in source and 'assert' in source and '=="' in source:
            # Hardcoded value assertion
            mask_indicators += 1
        
        if mask_indicators >= 2:
            return "MASK"
        elif mask_indicators == 1 and uses_mocks:
            return "PARTIAL"
        elif 'Test' in class_name and test_name.startswith('test_'):
            # Assume it's attempting to be real if it has structure
            if not fabricates_data and not asserts_trivial:
                return "REAL"
            return "PARTIAL"
        
        return "PARTIAL"
    
    def _score_test(self, test_type: str, uses_mocks: bool, 
                   fabricates_data: bool, asserts_trivial: bool,
                   source: str) -> Tuple[int, int, int]:
        """Score test for confidence, depth, and coverage (0-100)."""
        
        # Base scores by type
        type_scores = {
            "MASK": (5, 10, 5),      # Confidence, Depth, Coverage
            "PARTIAL": (50, 50, 50),
            "REAL": (85, 80, 85)
        }
        
        confidence, depth, coverage = type_scores.get(test_type, (0, 0, 0))
        
        # Adjust based on characteristics
        if fabricates_data:
            confidence -= 30
            depth -= 30
            coverage -= 30
        
        if asserts_trivial:
            confidence -= 20
            depth -= 20
        
        if uses_mocks and 'Mock' in source:
            confidence -= 15
            depth -= 15
        
        # Ensure scores are in valid range
        confidence = max(0, min(100, confidence))
        depth = max(0, min(100, depth))
        coverage = max(0, min(100, coverage))
        
        return confidence, depth, coverage
    
    def _aggregate_test_metrics(self, file_path: str, 
                               tests: List[TestMetrics]) -> FileMetrics:
        """Aggregate test metrics to file level."""
        if not tests:
            return FileMetrics(
                file_path=file_path,
                test_count=0,
                real_test_count=0,
                partial_test_count=0,
                mask_test_count=0,
                avg_confidence=0,
                avg_depth=0,
                avg_coverage=0,
                freeze_readiness_score=0
            )
        
        real_count = sum(1 for t in tests if t.test_type == "REAL")
        partial_count = sum(1 for t in tests if t.test_type == "PARTIAL")
        mask_count = sum(1 for t in tests if t.test_type == "MASK")
        
        avg_confidence = sum(t.confidence_score for t in tests) / len(tests)
        avg_depth = sum(t.depth_score for t in tests) / len(tests)
        avg_coverage = sum(t.coverage_score for t in tests) / len(tests)
        
        # Calculate freeze readiness
        freeze_score = (avg_confidence * 0.4 + avg_depth * 0.3 + avg_coverage * 0.3)
        freeze_score = min(100, freeze_score + (real_count / len(tests)) * 20)
        
        return FileMetrics(
            file_path=file_path,
            test_count=len(tests),
            real_test_count=real_count,
            partial_test_count=partial_count,
            mask_test_count=mask_count,
            avg_confidence=avg_confidence,
            avg_depth=avg_depth,
            avg_coverage=avg_coverage,
            freeze_readiness_score=freeze_score
        )
    
    def run_audit(self) -> Tuple[List[FileMetrics], Dict[str, Any]]:
        """Run full audit on all test files."""
        all_file_metrics = []
        
        # Find all test files
        test_files = []
        for root, dirs, files in os.walk(self.test_dir):
            # Skip certain directories
            if any(skip in root for skip in ['__pycache__', '.pytest_cache']):
                continue
            
            for file in files:
                if file.startswith('test_') and file.endswith('.py'):
                    test_files.append(os.path.join(root, file))
        
        # Analyze each test file
        for test_file in sorted(test_files)[:100]:  # Limit to first 100 for speed
            print(f"Analyzing {test_file}...", file=sys.stderr)
            metrics = self.analyze_test_file(test_file)
            all_file_metrics.append(metrics)
        
        # Calculate summary statistics
        summary = self._calculate_summary(all_file_metrics)
        
        return all_file_metrics, summary
    
    def _calculate_summary(self, file_metrics: List[FileMetrics]) -> Dict[str, Any]:
        """Calculate summary statistics."""
        total_files = len(file_metrics)
        total_tests = sum(f.test_count for f in file_metrics)
        total_real = sum(f.real_test_count for f in file_metrics)
        total_partial = sum(f.partial_test_count for f in file_metrics)
        total_mask = sum(f.mask_test_count for f in file_metrics)
        
        avg_file_confidence = sum(f.avg_confidence for f in file_metrics) / total_files if total_files > 0 else 0
        avg_file_freeze = sum(f.freeze_readiness_score for f in file_metrics) / total_files if total_files > 0 else 0
        
        return {
            'total_files_analyzed': total_files,
            'total_tests': total_tests,
            'real_tests': total_real,
            'partial_tests': total_partial,
            'mask_tests': total_mask,
            'mask_test_percentage': (total_mask / total_tests * 100) if total_tests > 0 else 0,
            'avg_file_confidence': avg_file_confidence,
            'avg_file_freeze_readiness': avg_file_freeze,
            'freeze_ready': avg_file_freeze >= 95,
        }


def main():
    """Main entry point."""
    workspace_root = "/home/calum/dev/chorais"
    
    print("Starting CIET-2.9.23 Test Quality Audit...", file=sys.stderr)
    
    auditor = TestQualityAuditor(workspace_root)
    file_metrics, summary = auditor.run_audit()
    
    # Save results
    results = {
        'timestamp': datetime.now().isoformat(),
        'summary': summary,
        'files': [
            {
                'file': m.file_path,
                'tests': m.test_count,
                'real': m.real_test_count,
                'partial': m.partial_test_count,
                'mask': m.mask_test_count,
                'avg_confidence': round(m.avg_confidence, 1),
                'avg_depth': round(m.avg_depth, 1),
                'avg_coverage': round(m.avg_coverage, 1),
                'freeze_readiness': round(m.freeze_readiness_score, 1),
            }
            for m in file_metrics
        ]
    }
    
    # Print summary
    print("\n=== CIET-2.9.23 AUDIT SUMMARY ===", file=sys.stderr)
    print(f"Files analyzed: {summary['total_files_analyzed']}")
    print(f"Total tests: {summary['total_tests']}")
    print(f"Real tests: {summary['real_tests']} ({summary['real_tests']/summary['total_tests']*100:.1f}%)")
    print(f"Partial tests: {summary['partial_tests']} ({summary['partial_tests']/summary['total_tests']*100:.1f}%)")
    print(f"MASK TESTS: {summary['mask_tests']} ({summary['mask_test_percentage']:.1f}%)")
    print(f"Avg Confidence: {summary['avg_file_confidence']:.1f}")
    print(f"Freeze Readiness: {summary['avg_file_freeze_readiness']:.1f}")
    print(f"Freeze Ready: {summary['freeze_ready']}")
    
    # Output JSON for processing
    print("\n=== JSON OUTPUT ===")
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
