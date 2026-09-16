#!/usr/bin/env python3
"""Debug AST qualifier extraction - detailed parse tree inspection."""

from chord.parser.ast import parse_chord_file
from chord.parser.generated.ChordLexer import ChordLexer
from chord.parser.generated.ChordParser import ChordParser
from antlr4 import CommonTokenStream, InputStream
from pathlib import Path
import json
import tempfile

chord_source = """
scena > TestDebug@1.0 {
  stage A > parallel {
    tool X
  }
  entry_stage: A
}
"""

with tempfile.NamedTemporaryFile(mode='w', suffix='.chord', delete=False) as f:
    f.write(chord_source)
    temp_path = f.name

try:
    print(f"Parsing chord file: {temp_path}")
    ast = parse_chord_file(temp_path)
    print(f"AST type: {ast.get('type')}")
    
    declarations = ast.get('declarations', [])
    for decl in declarations:
        if isinstance(decl, tuple) and decl[0] == 'scena':
            scena_obj = decl[1]
            if hasattr(scena_obj, 'stages'):
                for stage in scena_obj.stages:
                    stage_dict = stage.to_dict() if hasattr(stage, 'to_dict') else stage
                    print(f"\nStage '{stage_dict['name']}':")
                    print(f"  Has qualifier: {'qualifier' in stage_dict}")
                    if 'qualifier' in stage_dict:
                        qual = stage_dict['qualifier']
                        print(f"  Qualifier type: {qual.get('type')}")
                        print(f"  Qualifier invocations: {qual.get('invocations', [])}")
                    print(f"  Stage body invocations: {stage_dict.get('invocations', [])}")
    
    # Now also parse with raw parser to inspect parse tree
    print("\n\n--- RAW PARSE TREE INSPECTION ---\n")
    with open(temp_path, 'r') as f:
        source = f.read()
    
    lexer = ChordLexer(InputStream(source))
    stream = CommonTokenStream(lexer)
    parser = ChordParser(stream)
    tree = parser.chordFile()
    
    # Walk the parse tree to find scenaStageDecl nodes
    def find_stages(node):
        if isinstance(node, ChordParser.ScenaStageDeclContext):
            print(f"\nFound ScenaStageDeclContext: {node}")
            print(f"  IDENTIFIER: {node.IDENTIFIER().getText()}")
            
            qualifier = node.scenaStageQualifier()
            if qualifier:
                print(f"  Has scenaStageQualifier: {qualifier}")
                parallel_qual = qualifier.scenaParallelQualifier()
                if parallel_qual:
                    print(f"  Has scenaParallelQualifier: {parallel_qual}")
                    invocation_stmts = parallel_qual.scenaInvocationStmt()
                    if invocation_stmts:
                        print(f"  Invocation statements type: {type(invocation_stmts)}")
                        # Check if it's a list or single item
                        if isinstance(invocation_stmts, list):
                            print(f"  Number of invocation statements: {len(invocation_stmts)}")
                            for inv in invocation_stmts:
                                print(f"    - Invocation: {inv.getText()}")
                        else:
                            print(f"  Single invocation statement: {invocation_stmts.getText()}")
                    else:
                        print(f"  No invocation statements found in parallel block")
        
        # Recurse
        if hasattr(node, 'children'):
            for child in node.children:
                find_stages(child)
        elif hasattr(node, 'getChild'):
            for i in range(node.getChildCount()):
                find_stages(node.getChild(i))
    
    find_stages(tree)
    
finally:
    Path(temp_path).unlink()



