#!/bin/bash
# examples/inheritance/README.md
# Examples of scena and assembly inheritance in Chord
#
# This directory contains example Chord programs demonstrating inheritance features.
# The examples show both current practices and future inheritance capabilities.

## Directory Contents

### Current Examples (Always Valid)

- **base_flow.chord** — Base scena that can be extended
  - Simple scena with metadata and stages
  - Can be used as parent in inheritance demonstrations
  
- **my_flow.chord** — Custom scena (future: extends base_flow)
  - Placeholder for derived scena
  - Shows the pattern of extending a base scena
  - Comments explain inheritance when syntax becomes available

## Running Examples

### Inspect a scena
```bash
chord inspect scena examples/inheritance/base_flow.chord
```

### Show scena metadata
```bash
chord inspect scena examples/inheritance/base_flow.chord --origins
```

### Future: When Inheritance Syntax Is Complete

Once the inheritance grammar is fully implemented, these examples can be updated to use the `extends` syntax:

```chord
scena > MyFlow@1.0 extends BaseFlow@1.0 {
  metadata:
    owner: "my-team"
  
  stages:
    Start: {
      type: "interact"
      prompt: "Welcome to MyFlow"
    }
}
```

Then you can use:

```bash
# Show where each element came from
chord inspect scena my_flow.chord --origins

# Show parent chain and merge report
chord inspect scena my_flow.chord --inheritance

# Show all inheritance information
chord inheritance scena my_flow.chord
```

## Related Documentation

- [User Guide: Inheritance Diagnostics](../../docs/user/chord/inheritance-diagnostics.md)
- [CLI Help: Inheritance Commands](../../docs/user/chord/cli-inheritance-help.md)
- [Batch H.3 Implementation](../../docs/implementation/batch-h3.md)
