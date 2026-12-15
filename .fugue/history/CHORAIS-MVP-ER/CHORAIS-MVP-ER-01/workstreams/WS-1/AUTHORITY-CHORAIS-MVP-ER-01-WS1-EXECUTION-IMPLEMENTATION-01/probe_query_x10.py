"""Read-only probe: why does full.chord ProcessInput error at runtime (post-3a/4a)?"""

import sys

sys.path.insert(0, ".")

from chord.bootstrap.run_chord import run_chord_file

result = run_chord_file("tests/fixtures/chorus/full.chord", query="Test query")
print("status:", result.status)
errors = getattr(result, "canonical_errors", None) or []
for err in errors:
    print("ERROR:", err)
last = (result.accumulated_outputs or {}).get("__last_error__")
print("LAST:", last)
