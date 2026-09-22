import re
from pathlib import Path

files_to_update = [
    "chord/ir/validator.py",
    "chord/test_runner/effective_ir_adapter.py",
    "chord/test_runner/cli.py",
    "chord/test_runner/diagnostics/explain.py",
    "chord/tools/chord_sanity.py",
    "chord/emitter/common.py",
    "chord/bootstrap/run_chord.py",
    "chord/bootstrap/chord_to_scena.py",
    "chord/ir/audit_consistency.py",
    "chord/ir/raising.py",
    "chord/cli_helpers/linting.py",
    "chord/stdlib/import_graph.py",
    "chord/stdlib/loader.py",
    "chord/pipeline_v2/assembly_lowering.py"
]

for file in files_to_update:
    p = Path(file)
    if not p.exists():
        continue
    content = p.read_text()
    
    # Simple replacements
    content = content.replace("file_ir.scenas.values()", "[s for sl in file_ir.scenas.values() for s in sl]")
    
    if "validator.py" in file:
        content = content.replace("for key, scena_ir in file_ir.scenas.items():", "for key, sl in file_ir.scenas.items():\n            for scena_ir in sl:")
        content = content.replace("file.scenas[{key}].resources", "file.scenas[{key}].resources") # too hard to do properly with string replacement
    
    # For .items() we might just need to update it to unpack the list.
    
    p.write_text(content)
