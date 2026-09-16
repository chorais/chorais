# Choruses, Assemblies, and Clusters

Chord's hierarchical execution model uses three key concepts: **assemblies** (groups of operations), **choruses** (coordinated assemblies), and **clusters** (personas working together). Understanding these relationships is crucial for designing scalable workflows.

## Hierarchy Overview

```
Scena (Execution Plan)
└── Run Block
    └── Chorus (Coordination)
        ├── Assembly 1 (Logical Group)
        ├── Assembly 2
        └── Assembly 3
            └── Used by Cluster (Persona Coordination)
```

## Assemblies

An **assembly** is a named, versioned container for related operations. It represents a logical unit of work.

### Assembly Basics

```chord
assembly DataValidation@1.0 {
  description: "Validates data quality and format"
}

assembly Transformation@1.0 {
  description: "Transforms raw data into useful format"
}

assembly Persistence@1.0 {
  description: "Saves processed data to storage"
}
```

### Assembly Characteristics

- **Named and versioned** - `AssemblyName@Version`
- **Stateless** - Assemblies don't carry state between invocations
- **Composable** - Can be combined into choruses
- **Reusable** - Can be referenced by multiple choruses
- **Metadata** - Can include descriptions and custom metadata

### Assembly Configuration

Assemblies can include metadata and governance:

```chord
assembly HighValue@1.0 {
  description: "Critical business logic - requires audit"
  
  metadata {
    business_value: "high"
    compliance: "SOC2"
    owner: "platform-team"
    sla: "99.99%"
  }
  
  governance {
    audit_required: true
    requires_approval: true
    retention: "7 years"
  }
  
  identity {
    team: "platform"
    service: "processor"
  }
}
```

## Choruses

A **chorus** is a coordinator that brings multiple assemblies together into a cohesive execution unit. A chorus defines:
- Which assemblies participate
- How they route to each other
- What providers they use
- How to handle memory and state
- Safety constraints

### Chorus Basics

```chord
chorus > SimpleChorus@1.0 {
  assemblies {
    first FirstAssembly@1.0
    second SecondAssembly@1.0
  }
  routing {
    default: "first"
    first: { target: "second" }
  }
}
```

### Chorus Components

#### 1. Assemblies Block

Declares which assemblies are part of this chorus:

```chord
chorus > Pipeline@1.0 {
  assemblies {
    input InputAssembly@1.0
    process ProcessingAssembly@1.0
    output OutputAssembly@1.0
  }
}
```

#### 2. Routing Block

Defines how execution flows between assemblies:

```chord
chorus > Pipeline@1.0 {
  assemblies {
    step1 Assembly1@1.0
    step2 Assembly2@1.0
    step3 Assembly3@1.0
  }
  
  routing {
    default: "step1"           # Entry point
    step1: { target: "step2" } # Linear flow
    step2: { target: "step3" }
  }
}
```

#### 3. Providers Block

Specifies which providers (LLMs, databases, services) are available:

```chord
chorus > DataPipeline@1.0 {
  assemblies {
    main DataAssembly@1.0
  }
  
  providers {
    llm: "gpt-4"
    database: "postgres"
    cache: "redis"
    storage: "s3"
  }
}
```

#### 4. Memory Block

Configures state management:

```chord
chorus > StatefulPipeline@1.0 {
  assemblies {
    process DataProcess@1.0
  }
  
  memory {
    enabled: true
    scope: "session"
    ttl: 3600
    options {
      compression: true
      encryption: true
    }
  }
}
```

#### 5. Uses Block

Declares personas used within the chorus:

```chord
chorus > MultiPersonaChorus@1.0 {
  assemblies {
    main Work@1.0
  }
  
  uses {
    persona Analyst@1.0 as analyst
    persona Engineer@1.0 as engineer
    persona Reviewer@1.0 as reviewer
  }
}
```

#### 6. Execution Block

Sets execution parameters:

```chord
chorus > ReliablePipeline@1.0 {
  assemblies {
    work Work@1.0
  }
  
  execution {
    timeout: "5m"
    retries: 3
    stream: false
  }
}
```

### Complete Chorus Example

```chord
chorus > ComprehensiveChorus@1.0.0 {
  assemblies {
    intake DataIntake@1.0.0
    validate DataValidation@1.0.0
    transform Transform@1.0.0
    analyze Analysis@1.0.0
    export DataExport@1.0.0
  }
  
  routing {
    default: "intake"
    intake: { target: "validate" }
    validate: { target: "transform" }
    transform: { target: "analyze" }
    analyze: { target: "export" }
    fallback: "intake"  # Retry on failure
  }
  
  providers {
    llm: "gpt-4"
    database: "snowflake"
    cache: "redis"
    storage: "s3"
  }
  
  memory {
    enabled: true
    scope: "session"
    ttl: 7200  # 2 hours
    options {
      strict: false
      compression: true
    }
  }
  
  safety {
    mode: "strict"
    require_signatures: true
  }
  
  execution {
    timeout: "10m"
    retries: 3
    stream: false
  }
  
  uses {
    persona DataEngineer@1.0.0 as engineer
    persona DataScientist@1.0.0 as scientist
    persona Reviewer@1.0.0 as reviewer
  }
  
  metadata {
    version: "1.0.0"
    owner: "data-team"
    sla: "99.9%"
  }
}
```

## Clusters

A **cluster** is a grouping of personas that coordinate to perform work together. Unlike assemblies (which are logical units of operation) and choruses (which coordinate assemblies), clusters focus on **persona coordination**.

### Cluster Basics

```chord
cluster > cognition ReviewTeam@1.0 {
  description: "Multiple reviewers working together"
}

cluster > cognition ValidationCluster@1.0 {
  description: "Validators with different specializations"
}
```

### Cluster vs Persona vs Assembly

| Concept | Purpose | Scope | Coordination |
|---------|---------|-------|--------------|
| **Persona** | Individual agent/role | Single actor | None - acts independently |
| **Assembly** | Logical unit of operations | Group of operations | Implicit - executed sequentially |
| **Chorus** | Coordinates assemblies | Collection of assemblies | Explicit routing and sequencing |
| **Cluster** | Persona coordination | Group of personas | Consensus, arbitration, voting |

### Cluster with Configuration

```chord
cluster > cognition DecisionCluster@1.0.0 {
  description: "Multiple experts voting on decisions"
  
  metadata {
    size: 3
    consensus_model: "majority_vote"
    specializations: ["technical", "business", "compliance"]
  }
  
  governance {
    voting_required: true
    audit_level: "full"
  }
}
```

## Composition Patterns

### Pattern 1: Simple Sequential Assemblies

```chord
chorus > LinearChorus@1.0 {
  assemblies {
    step1 Assembly1@1.0
    step2 Assembly2@1.0
    step3 Assembly3@1.0
  }
  
  routing {
    default: "step1"
    step1: { target: "step2" }
    step2: { target: "step3" }
  }
}
```

### Pattern 2: Branching Paths

```chord
chorus > BranchingChorus@1.0 {
  assemblies {
    router Router@1.0
    path1 PathA@1.0
    path2 PathB@1.0
    merge Merge@1.0
  }
  
  routing {
    default: "router"
    router: { target: ["path1", "path2"] }  # Fan-out
    path1: { target: "merge" }
    path2: { target: "merge" }
  }
}
```

### Pattern 3: Error Handling with Fallback

```chord
chorus > ResilientChorus@1.0 {
  assemblies {
    primary Primary@1.0
    backup Backup@1.0
    recovery Recovery@1.0
  }
  
  routing {
    default: "primary"
    primary: { target: "primary" }      # Normal flow
    primary: { target: "backup" }       # On error, try backup
    backup: { target: "recovery" }      # If backup fails too
    fallback: "primary"                 # Retry orchestration
  }
}
```

### Pattern 4: Cluster Voting

```chord
cluster > VotingCluster@1.0 {
  description: "Consensus-based decision making"
}

chorus > ChorusWithClustering@1.0 {
  assemblies {
    gather Gather@1.0
    vote Vote@1.0
    execute Execute@1.0
  }
  
  routing {
    default: "gather"
    gather: { target: "vote" }
    vote: { target: "execute" }
  }
  
  uses {
    cluster VotingCluster@1.0 as decision_makers
  }
}
```

## Real-World Example: Data Science Pipeline

```chord
profile DataScience@1.0.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

# Assemblies represent logical stages
assembly FeatureEngineering@1.0.0 {
  description: "Creates and selects features"
}

assembly ModelTraining@1.0.0 {
  description: "Trains ML models"
}

assembly ModelValidation@1.0.0 {
  description: "Validates model performance"
}

assembly ModelDeployment@1.0.0 {
  description: "Deploys model to production"
}

# Personas represent different roles
persona > cognition DataEngineer@1.0.0 {
  description: "Feature engineering expert"
}

persona > cognition MLEngineer@1.0.0 {
  description: "Model development expert"
}

persona > cognition DataScientist@1.0.0 {
  description: "Statistical analysis expert"
}

# Cluster represents team coordination
cluster > cognition ModelReviewBoard@1.0.0 {
  description: "Reviews and approves models for production"
  metadata {
    voting_model: "unanimous"
    members: 3
  }
}

# Chorus orchestrates everything
chorus > MLPipeline@1.0.0 {
  assemblies {
    engineer FeatureEngineering@1.0.0
    train ModelTraining@1.0.0
    validate ModelValidation@1.0.0
    deploy ModelDeployment@1.0.0
  }
  
  routing {
    default: "engineer"
    engineer: { target: "train" }
    train: { target: "validate" }
    validate: { target: "deploy" }  when approval_granted
    validate: { target: "engineer" }  when improvements_needed
    fallback: "engineer"
  }
  
  providers {
    ml: "pytorch"
    database: "duckdb"
    experiment_tracking: "mlflow"
  }
  
  memory {
    enabled: true
    scope: "execution"
    ttl: 86400  # 24 hours
  }
  
  uses {
    persona DataEngineer@1.0.0 as engineer
    persona MLEngineer@1.0.0 as trainer
    persona DataScientist@1.0.0 as validator
    cluster ModelReviewBoard@1.0.0 as approvers
  }
}
```

## Best Practices

1. **Keep assemblies focused** - Each assembly should have a single responsibility
2. **Use explicit routing** - Make execution flow clear with routing configuration
3. **Name meaningfully** - Assembly names should describe what they do
4. **Version consistently** - Use semantic versioning (1.0.0) across all declarations
5. **Document metadata** - Add descriptions and metadata for clarity
6. **Handle errors explicitly** - Use fallback routing for resilience
7. **Reuse assemblies** - Define once, use in multiple choruses
8. **Use clusters for consensus** - When multiple personas must agree

## Next Steps

- [Pipes, Filters, and Variables](04-pipes-filters-variables.md) - Data flow patterns
- [Memory Items and State](05-memory-state.md) - State management
- [Passing Queries to Personas](06-query-requests.md) - Dynamic input
