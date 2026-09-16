#!/usr/bin/env python3
"""Detailed parse tree inspection for parallel qualifier."""

from chord.parser.generated.ChordLexer import ChordLexer
from chord.parser.generated.ChordParser import ChordParser
from antlr4 import CommonTokenStream, InputStream
from pathlib import Path
import tempfile

chord_source = """
scena > TestDebug@1.0 {
  stage A > parallel { tool X }
  entry_stage: A
}
"""

with tempfile.NamedTemporaryFile(mode='w', suffix='.chord', delete=False) as f:
    f.write(chord_source)
    temp_path = f.name

try:
    with open(temp_path, 'r') as f:
        source = f.read()
    
    lexer = ChordLexer(InputStream(source))
    stream = CommonTokenStream(lexer)
    parser = ChordParser(stream)
    tree = parser.chordFile()
    
    # Walk the parse tree with detailed output
    def print_tree(node, indent=0):
        prefix = "  " * indent
        class_name = node.__class__.__name__
        
        if hasattr(node, 'getText'):
            text = node.getText()[:30]  # Limit to 30 chars
            print(f"{prefix}{class_name}: {text}")
        else:
            print(f"{prefix}{class_name}")
        
        if hasattr(node, 'children'):
            for child in node.children:
                if child is not None:
                    print_tree(child, indent + 1)
        elif hasattr(node, 'getChild'):
            for i in range(node.getChildCount()):
                child = node.getChild(i)
                if child is not None:
                    print_tree(child, indent + 1)
    
    # Find the scenaParallelQualifier
    def find_parallel_qualifier(node):
        if isinstance(node, ChordParser.ScenaParallelQualifierContext):
            print("\n=== FOUND PARALLEL QUALIFIER ===\n")
            print_tree(node)
            print("\n=== PARALLEL QUALIFIER ANALYSIS ===")
            
            # Check for scenaInvocationStmt nodes
            def count_invocations(n):
                count = 0
                if isinstance(n, ChordParser.ScenaInvocationStmtContext):
                    count = 1
                    print(f"Found invocation: {n.getText()}")
                
                if hasattr(n, 'children'):
                    for child in n.children:
                        if child:
                            count += count_invocations(child)
                elif hasattr(n, 'getChild'):
                    for i in range(n.getChildCount()):
                        child = n.getChild(i)
                        if child:
                            count += count_invocations(child)
                return count
            
            inv_count = count_invocations(node)
            print(f"Total invocations found: {inv_count}")
        
        if hasattr(node, 'children'):
            for child in node.children:
                if child:
                    find_parallel_qualifier(child)
        elif hasattr(node, 'getChild'):
            for i in range(node.getChildCount()):
                child = node.getChild(i)
                if child:
                    find_parallel_qualifier(child)
    
    find_parallel_qualifier(tree)
    
finally:
    Path(temp_path).unlink()
