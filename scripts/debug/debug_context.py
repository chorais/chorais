#!/usr/bin/env python3
"""Direct interrogation of parallel qualifier context."""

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
    
    # Find the scenaParallelQualifier and inspect it closely
    def inspect_parallel(node):
        if isinstance(node, ChordParser.ScenaParallelQualifierContext):
            print("\n=== PARALLEL QUALIFIER CONTEXT ===")
            print(f"Text: {node.getText()}")
            print(f"Rule index: {node.getRuleIndex()}")
            print(f"Child count: {node.getChildCount()}")
            
            print("\nChildren:")
            for i in range(node.getChildCount()):
                child = node.getChild(i)
                if hasattr(child, 'getText'):
                    print(f"  {i}: {child.__class__.__name__}: '{child.getText()}'")
                else:
                    print(f"  {i}: {child}")
            
            # Try to get scenaInvocationStmt directly
            print("\nscenaInvocationStmt() calls:")
            inv_stmts = node.scenaInvocationStmt()
            print(f"  Type: {type(inv_stmts)}")
            print(f"  Value: {inv_stmts}")
            
            # Check with getChild
            print("\ngetChild analysis:")
            for i in range(node.getChildCount()):
                child = node.getChild(i)
                if isinstance(child, ChordParser.ScenaInvocationStmtContext):
                    print(f"  Found ScenaInvocationStmtContext at index {i}: {child.getText()}")
        
        if hasattr(node, 'children'):
            for child in node.children:
                if child:
                    inspect_parallel(child)
        elif hasattr(node, 'getChild'):
            for i in range(node.getChildCount()):
                child = node.getChild(i)
                if child:
                    inspect_parallel(child)
    
    inspect_parallel(tree)
    
finally:
    Path(temp_path).unlink()
