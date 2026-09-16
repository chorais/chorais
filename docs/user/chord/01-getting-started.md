# Getting Started with Chord Files

Chord is a declarative language for defining and executing distributed execution workflows in Chorais. This guide covers the basics of creating and executing your first Chord file.

## What is a Chord File?

A Chord file (`.chord`) is a text file that defines:
- **Personas**: Agents or roles that can perform tasks
- **Assemblies**: Groups of related operations
- **Choruses**: Collections of assemblies that work together
- **Scenas**: Execution plans that orchestrate choruses through stages

Chord files are then compiled into Scena IR (Intermediate Representation) and executed by the Chorais runtime.

## File Structure

A typical Chord file follows this structure:

```chord
# Profile and posture configuration
profile myapp@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

# Define personas (agents)
persona > cognition Analyst@1.0 {
  description: "Analyzes data"
}

# Define assemblies (groups of operations)
assembly DataProcessor@1.0 {
  description: "Processes raw data"
}

# Define a chorus (coordination of assemblies)
chorus > MainSuite@1.0 {
  assemblies {
    processor DataProcessor@1.0
  }
}

# Define a scena (execution plan)
scena > MainScena@1.0 {
  run {
    chorus: MainSuite@1.0
  }
}
```

## Minimal Chord File

Here's the smallest valid Chord file:

```chord
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {
  description: "main assembly"
}

chorus > MainChorus@1.0 {
  assemblies {
    main Main@1.0
  }
}
```

This file defines:
- A profile with compatibility information
- A single assembly
- A chorus that uses that assembly

The runtime will create a default scena if one isn't explicitly declared (via automatic default scena generation for backward compatibility).

## Version Naming Convention

All declarations use semantic versioning: `Name@Version`

**Examples:**
- `Analyst@1.0` (2-part version, normalized to 1.0.0)
- `DataProcessor@1.0.0` (3-part version)
- `MainSuite@2.1.0-beta` (prerelease version)

Both 2-part (`1.0`) and 3-part (`1.0.0`) versions are supported and can be used interchangeably.

## Creating Your First Chord File

### Step 1: Define a Persona

A persona is an agent that can perform tasks. Define it at the top level:

```chord
persona > cognition DataAnalyst@1.0 {
  description: "Analyzes business data"
}

persona > cognition DataEngineer@1.0 {
  description: "Processes and transforms data"
}
```

### Step 2: Define Assemblies

Assemblies group related operations:

```chord
assembly DataValidation@1.0 {
  description: "Validates data quality"
}

assembly DataTransformation@1.0 {
  description: "Transforms raw data into useful format"
}
```

### Step 3: Define a Chorus

A chorus coordinates assemblies and specifies execution configuration:

```chord
chorus > DataPipeline@1.0 {
  assemblies {
    validate DataValidation@1.0
    transform DataTransformation@1.0
  }
  
  routing {
    default: "validate"
    validate: { target: "transform" }
  }
  
  providers {
    llm: "openai"
    database: "postgres"
  }
  
  uses {
    persona DataAnalyst@1.0 as analyst
    persona DataEngineer@1.0 as engineer
  }
}
```

### Step 4: Define a Scena (Execution Plan)

A scena defines the stages and transitions for execution:

```chord
scena > DataPipelineExecution@1.0 {
  stage Input {
    tool read_file(path: "data.json", provider: "filesystem")
    goto Validate
  }
  
  stage Validate {
    tool validate_json(input: "${prev.output}", provider: "intrinsic")
    goto Transform
  }
  
  stage Transform {
    tool transform_data(data: "${prev.output}", provider: "llm")
    goto Output
  }
  
  stage Output {
    tool write_file(content: "${prev.output}", path: "output.json", provider: "filesystem")
  }
  
  run {
    chorus: DataPipeline@1.0
  }
}
```

## Executing a Chord File

### Using Sutarti CLI

Once you have a Chord file, execute it with `sutarti exec`:

```bash
# Basic execution
sutarti exec my-workflow.chord

# With a specific persona context
sutarti exec my-workflow.chord --persona DataAnalyst

# With a query/input
sutarti exec my-workflow.chord --query "Process data from 2024-01-01"

# With a scenario
sutarti exec my-workflow.chord --scenario production

# Output as JSON
sutarti exec my-workflow.chord --output json
```

### Execution Flow

1. **Parse**: Chord source → Chord AST (Abstract Syntax Tree)
2. **Compile**: Chord AST → File IR (Intermediate Representation)
3. **Resolve**: File IR → Scena Effective IR (with registry resolution)
4. **Convert**: Effective IR → Scena AST
5. **Validate**: Scena AST → Validated Scena
6. **Expand**: Validated Scena → Expanded Scena (with macro expansion)
7. **Canonicalize**: Expanded Scena → Canonical Scena (deterministic form)
8. **Execute**: Runtime executes the canonical scena

### Return Value

Execution returns a structured result:

```json
{
  "status": "completed",
  "exec_id": "exec-abc123",
  "node_id": "sutarti-default",
  "start_time": "2026-08-26T10:30:45Z",
  "end_time": "2026-08-26T10:30:52Z",
  "output": {
    "accumulated_outputs": {},
    "trace": [...],
    "observability_report": {...}
  }
}
```

## Common Patterns

### Pattern 1: Simple Sequential Pipeline

```chord
chorus > SequentialPipeline@1.0 {
  assemblies {
    step1 FirstAssembly@1.0
    step2 SecondAssembly@1.0
    step3 ThirdAssembly@1.0
  }
  routing {
    default: "step1"
    step1: { target: "step2" }
    step2: { target: "step3" }
  }
}
```

### Pattern 2: Fan-Out/Fan-In

```chord
chorus > ParallelPipeline@1.0 {
  assemblies {
    main MainAssembly@1.0
    branch1 BranchAssembly@1.0
    branch2 BranchAssembly@1.0
    merge MergeAssembly@1.0
  }
  routing {
    default: "main"
    main: { target: ["branch1", "branch2"] }
    branch1: { target: "merge" }
    branch2: { target: "merge" }
  }
}
```

### Pattern 3: Conditional Logic

```chord
scena > ConditionalScena@1.0 {
  stage CheckInput {
    tool validate(input: "${input}")
    goto Process when validation_passed
    goto Error when validation_failed
  }
  
  stage Process {
    tool process_data(data: "${prev.output}")
    goto Complete
  }
  
  stage Error {
    tool log_error(message: "${prev.error}")
  }
  
  stage Complete {}
  
  run {
    chorus: MyChorus@1.0
  }
}
```

## Next Steps

- [Minor vs Major Chord Files](02-minor-major-chords.md) - Learn different approaches to the same problem
- [Choruses, Assemblies, and Clusters](03-choruses-assemblies-clusters.md) - Understand hierarchical organization
- [Pipes, Filters, and Variables](04-pipes-filters-variables.md) - Master data flow patterns
- [Memory Items and State](05-memory-state.md) - Manage persistent state
- [Passing Queries to Personas](06-query-requests.md) - Execute with dynamic input
