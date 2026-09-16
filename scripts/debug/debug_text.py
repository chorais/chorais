#!/usr/bin/env python3
"""Check what text parallel qualifier captures."""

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
    
    # Find and print all parallel qualifiers
    def find_all_parallel(node, depth=0):
        if isinstance(node, ChordParser.ScenaParallelQualifierContext):
            print(f"\n{'  '*depth}=== PARALLEL QUALIFIER ===")
            print(f"{'  '*depth}getText(): '{node.getText()}'")
            print(f"{'  '*depth}start token: line {node.start.line}, col {node.start.column}")
            print(f"{'  '*depth}stop token: line {node.stop.line}, col {node.stop.column}")
            print(f"{'  '*depth}start.text: '{node.start.text}'")
            print(f"{'  '*depth}stop.text: '{node.stop.text}'")
            print(f"{'  '*depth}Children: {node.getChildCount()}")
            
            for i in range(node.getChildCount()):
                c = node.getChild(i)
                if hasattr(c, 'getText'):
                    print(f"{'  '*depth}  [{i}] {c.__class__.__name__}: '{c.getText()}'")
        
        if hasattr(node, 'children'):
            for child in node.children:
                if child:
                    find_all_parallel(child, depth+1)
        elif hasattr(node, 'getChild'):
            for i in range(node.getChildCount()):
                child = node.getChild(i)
                if child:
                    find_all_parallel(child, depth+1)
    
    find_all_parallel(tree)
    
finally:
    Path(temp_path).unlink()
