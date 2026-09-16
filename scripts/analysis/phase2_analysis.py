#!/usr/bin/env python3
"""Phase 2 Low-Confidence Test Analysis & Remediation Plan.

Identifies all tests with freeze_readiness < 70 and generates remediation strategies.
"""

import json
import os
import ast
from pathlib import Path
from typing import List, Dict, Any

def analyze_low_confidence_tests():
    """Analyze all low-confidence tests and generate remediation plan."""
    
    # Read audit results
    audit_file = "/tmp/audit_results.txt"
    with open(audit_file) as f:
        # Skip to JSON content
        lines = f.readlines()
        for i, line in enumerate(lines):
            if line.strip().startswith('{"summary"'):
                json_content = ''.join(lines[i:])
                break
    
    try:
        audit_data = json.loads(json_content)
    except:
        print("Error parsing audit results")
        return
    
    # Filter for low-confidence tests
    low_conf_tests = [f for f in audit_data.get('files', []) if f['freeze_readiness'] < 70]
    
    print(f"Low-Confidence Tests (<70): {len(low_conf_tests)}\n")
    print("=" * 80)
    
    remediation_plan = []
    
    for test_file in sorted(low_conf_tests, key=lambda x: x['freeze_readiness']):
        file_path = test_file['file']
        score = test_file['freeze_readiness']
        real_count = test_file.get('real', 0)
        partial_count = test_file.get('partial', 0)
        mask_count = test_file.get('mask', 0)
        total = test_file.get('tests', 0)
        
        # Skip non-existent files or utility files
        if not os.path.exists(file_path) or not os.path.isfile(file_path):
            print(f"\n[SKIP] {Path(file_path).name}: {score:.1f} (file not found)")
            continue
        
        # Check if it's actually a test file
        with open(file_path) as f:
            content = f.read()
            has_test_class = 'class Test' in content
            has_test_func = 'def test_' in content
        
        if not (has_test_class or has_test_func):
            print(f"\n[SKIP] {Path(file_path).name}: {score:.1f} (not a test file)")
            continue
        
        print(f"\n[REMEDIATE] {Path(file_path).name}: {score:.1f}")
        print(f"  Tests: {total} ({real_count} real, {partial_count} partial, {mask_count} mask)")
        print(f"  Real Test Ratio: {real_count}/{total} ({100*real_count/total if total else 0:.1f}%)")
        print(f"  Issue: {'High mock usage' if partial_count > total*0.5 else 'Trivial/shallow tests'}")
        
        remediation_plan.append({
            'file': file_path,
            'score': score,
            'real': real_count,
            'total': total,
            'issue': 'High mock usage' if partial_count > total*0.5 else 'Trivial/shallow tests'
        })
    
    print("\n" + "=" * 80)
    print(f"\nREMEDIATION PLAN SUMMARY")
    print(f"Total tests to remediate: {len(remediation_plan)}")
    
    if remediation_plan:
        print("\nPriority order (lowest score first):")
        for item in sorted(remediation_plan, key=lambda x: x['score']):
            print(f"  1. {Path(item['file']).name} ({item['score']:.1f}) - {item['issue']}")
    
    return remediation_plan

if __name__ == '__main__':
    analyze_low_confidence_tests()
