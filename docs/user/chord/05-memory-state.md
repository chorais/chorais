# Memory Items and State Management

Chord workflows often need to maintain state across stages and invocations. The **memory system** provides this capability, allowing you to store, retrieve, and manage data throughout the execution lifecycle.

## Memory Basics

Memory in Chord allows you to:
- **Store data** across stages without passing through pipes
- **Share state** between multiple assemblies and personas
- **Cache results** to avoid recomputation
- **Maintain session state** for multi-step workflows
- **Provide context** to personas and clusters

## Enabling Memory

Memory is configured at the chorus level:

```chord
chorus > StatefulChorus@1.0 {
  assemblies {
    work Work@1.0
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

### Memory Configuration Options

#### enabled
Boolean - Whether memory is active:
```chord
memory {
  enabled: true  # or false
}
```

#### scope
String - Lifetime of memory:
- `session` - Cleared after execution completes
- `persistent` - Survives across invocations
- `cluster` - Shared across distributed nodes
- `execution` - Specific to this execution instance

```chord
memory {
  scope: "session"
}
```

#### ttl (Time To Live)
Integer - Seconds before entries expire:
```chord
memory {
  ttl: 3600  # 1 hour
}
```

When ttl elapses, entries are automatically deleted.

#### options
Map - Additional memory behaviors:

```chord
memory {
  options {
    compression: true        # Compress stored values
    encryption: true         # Encrypt at rest
    strict: false           # Strict type checking
    fallback: "default"     # Fallback for missing keys
  }
}
```

## Storing Data

Store data in memory from a stage:

### Using Memory in Tools

```chord
scena > MemoryStorage@1.0 {
  stage FetchUser {
    tool query(sql: "SELECT * FROM users WHERE id = ${input.user_id}")
    goto StoreUser
  }
  
  stage StoreUser {
    # Store result in memory
    tool memory_set(
      key: "current_user",
      value: "${prev.output}",
      ttl: 3600
    )
    goto ProcessUser
  }
  
  stage ProcessUser {
    # Retrieve from memory
    tool memory_get(
      key: "current_user",
      default: {}
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

### Memory Naming Convention

Use hierarchical keys for organization:

```chord
stage StoreMultiple {
  tool memory_set(key: "user:${user_id}:profile", value: "${profile}")
  tool memory_set(key: "user:${user_id}:preferences", value: "${prefs}")
  tool memory_set(key: "session:metadata", value: "${metadata}")
  tool memory_set(key: "cache:queries:recent", value: "${queries}")
}
```

## Retrieving Data

Retrieve data from memory:

```chord
stage UseStoredData {
  tool process(
    user_profile: "${memory.user.profile}",
    user_prefs: "${memory.user.preferences}",
    session_meta: "${memory.session.metadata}"
  )
}
```

### Memory Variable Syntax

```chord
${memory.KEY}                    # Get simple value
${memory.KEY | default_value}    # With default
${memory.namespace.KEY}          # Nested key
${memory.KEY | type:string}      # With type validation
```

## Common Memory Patterns

### Pattern 1: Caching Expensive Computations

```chord
scena > CachingPattern@1.0 {
  stage CheckCache {
    tool memory_get(key: "computation:result")
    goto ProcessCached when cache_hit
    goto ComputeExpensive when cache_miss
  }
  
  stage ComputeExpensive {
    tool expensive_operation(input: "${input.data}")
    goto CacheResult
  }
  
  stage CacheResult {
    tool memory_set(
      key: "computation:result",
      value: "${prev.output}",
      ttl: 7200  # Cache for 2 hours
    )
    goto Return
  }
  
  stage ProcessCached {
    output: "${prev.output}"
  }
  
  stage Return {
    output: "${prev.output}"
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

### Pattern 2: Session State Accumulation

```chord
scena > SessionState@1.0 {
  stage InitializeSession {
    tool memory_set(
      key: "session:state",
      value: {
        step: 0,
        results: [],
        errors: []
      },
      ttl: 86400  # 24 hours
    )
    goto Step1
  }
  
  stage Step1 {
    tool process(data: "${input.data_step1}")
    goto UpdateState1
  }
  
  stage UpdateState1 {
    # Get current state and update
    tool memory_update(
      key: "session:state",
      updates: {
        step: 1,
        results: "append(${prev.output})"
      }
    )
    goto Step2
  }
  
  stage Step2 {
    tool process(data: "${input.data_step2}")
    goto UpdateState2
  }
  
  stage UpdateState2 {
    # Get current state and update
    tool memory_update(
      key: "session:state",
      updates: {
        step: 2,
        results: "append(${prev.output})"
      }
    )
    goto CompleteSession
  }
  
  stage CompleteSession {
    # Get final state
    tool memory_get(key: "session:state")
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

### Pattern 3: Cross-Stage Context

```chord
scena > ContextPassing@1.0 {
  stage SetContext {
    tool memory_set(
      key: "execution:context",
      value: {
        user_id: "${input.user_id}",
        tenant_id: "${input.tenant_id}",
        request_id: "${execution.id}",
        started_at: "${execution.timestamp}",
        user_role: "${input.user_role}",
        permissions: "${input.permissions}"
      }
    )
    goto ProcessWithContext
  }
  
  stage ProcessWithContext {
    tool authorize(
      user_id: "${memory.execution.context.user_id}",
      action: "process",
      permissions: "${memory.execution.context.permissions}"
    )
    goto ProcessData when authorized
    goto Forbidden when not_authorized
  }
  
  stage ProcessData {
    tool process(
      data: "${input.data}",
      user_id: "${memory.execution.context.user_id}",
      tenant_id: "${memory.execution.context.tenant_id}"
    )
  }
  
  stage Forbidden {
    output: { error: "Unauthorized", request_id: "${memory.execution.context.request_id}" }
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

### Pattern 4: Multi-Persona State Sharing

```chord
persona > cognition Analyzer@1.0 {
  description: "Analyzes data"
}

persona > cognition Reviewer@1.0 {
  description: "Reviews analysis"
}

chorus > MultiPersonaWithMemory@1.0 {
  assemblies {
    analyze Analysis@1.0
    review Review@1.0
  }
  
  memory {
    enabled: true
    scope: "session"
    ttl: 7200
  }
  
  uses {
    persona Analyzer@1.0 as analyzer
    persona Reviewer@1.0 as reviewer
  }
}

scena > ReviewWorkflow@1.0 {
  stage Analyze {
    tool analyze_data(
      data: "${input.data}",
      persona: "analyzer"
    )
    goto StoreAnalysis
  }
  
  stage StoreAnalysis {
    tool memory_set(
      key: "analysis:result",
      value: "${prev.output}",
      metadata: {
        analyzer: "analyzer",
        timestamp: "${execution.timestamp}"
      }
    )
    goto Review
  }
  
  stage Review {
    tool review_analysis(
      analysis: "${memory.analysis.result}",
      persona: "reviewer"
    )
    goto StoreReview
  }
  
  stage StoreReview {
    tool memory_set(
      key: "review:result",
      value: "${prev.output}",
      metadata: {
        reviewer: "reviewer",
        timestamp: "${execution.timestamp}"
      }
    )
    goto Complete
  }
  
  stage Complete {
    output: {
      analysis: "${memory.analysis.result}",
      review: "${memory.review.result}"
    }
  }
  
  run {
    chorus: MultiPersonaWithMemory@1.0
  }
}
```

### Pattern 5: Error Recovery with Memory

```chord
scena > ErrorRecovery@1.0 {
  stage InitializeRetry {
    tool memory_set(
      key: "retry:attempts",
      value: 0,
      ttl: 600
    )
    tool memory_set(
      key: "retry:errors",
      value: [],
      ttl: 600
    )
    goto AttemptOperation
  }
  
  stage AttemptOperation {
    tool unreliable_operation(data: "${input.data}")
    goto Success when operation_succeeded
    goto RecordError when operation_failed
  }
  
  stage RecordError {
    tool memory_update(
      key: "retry:attempts",
      updates: "increment(1)"
    )
    tool memory_update(
      key: "retry:errors",
      updates: "append(${prev.error})"
    )
    goto CheckRetryCount
  }
  
  stage CheckRetryCount {
    tool condition(
      check: "${memory.retry.attempts} < 3",
      if_true: "AttemptOperation",
      if_false: "FailureHandling"
    )
  }
  
  stage FailureHandling {
    tool log_failure(
      attempts: "${memory.retry.attempts}",
      errors: "${memory.retry.errors}",
      data: "${input.data}"
    )
  }
  
  stage Success {
    output: ${prev.output}
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

## Memory Operations Reference

### memory_set
Store a value:
```chord
tool memory_set(
  key: "namespace:subkey",
  value: ${data},
  ttl: 3600,
  metadata: { owner: "analyzer" }
)
```

### memory_get
Retrieve a value:
```chord
tool memory_get(
  key: "namespace:subkey",
  default: {}
)
```

### memory_update
Update existing value:
```chord
tool memory_update(
  key: "namespace:state",
  updates: {
    step: "increment(1)",
    results: "append(${new_result})"
  }
)
```

### memory_delete
Remove a value:
```chord
tool memory_delete(key: "namespace:old_data")
```

### memory_exists
Check if key exists:
```chord
tool memory_exists(key: "namespace:data")
```

### memory_clear_all
Clear all memory:
```chord
tool memory_clear_all()
```

## Memory Scope Reference

| Scope | Lifetime | Use Case |
|-------|----------|----------|
| `session` | Single execution | Single workflow run |
| `persistent` | Across executions | User session across runs |
| `cluster` | All cluster nodes | Distributed state |
| `execution` | This execution | Specific to this instance |

## Best Practices

1. **Use hierarchical keys** - `namespace:category:item` for organization
2. **Set appropriate TTL** - Don't let data linger indefinitely
3. **Validate retrieved data** - Always handle missing keys gracefully
4. **Document memory usage** - Comment what data is stored and why
5. **Avoid large objects** - Memory is for coordination, not for large data
6. **Clean up explicitly** - Delete memory when no longer needed
7. **Use metadata** - Track who stored what and when
8. **Plan for failures** - Memory retrieval can fail; have fallbacks

## Complete Memory Example

```chord
profile MemorySystem@1.0.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly DataProcessing@1.0.0 {
  description: "Processes data with memory"
}

chorus > MemoryOrchestration@1.0.0 {
  assemblies {
    main DataProcessing@1.0.0
  }
  
  memory {
    enabled: true
    scope: "session"
    ttl: 7200
    options {
      compression: true
      encryption: true
    }
  }
}

scena > CompleteMemoryWorkflow@1.0.0 {
  stage Initialize {
    tool memory_set(
      key: "workflow:config",
      value: {
        version: "1.0.0",
        started_at: "${execution.timestamp}",
        user_id: "${input.user_id}"
      }
    )
    goto ExtractData
  }
  
  stage ExtractData {
    tool query(sql: "SELECT * FROM source_data")
    goto CacheData
  }
  
  stage CacheData {
    tool memory_set(
      key: "data:raw",
      value: "${prev.output}",
      ttl: 3600
    )
    goto ProcessData
  }
  
  stage ProcessData {
    tool transform(data: "${memory.data.raw}")
    goto CacheProcessed
  }
  
  stage CacheProcessed {
    tool memory_set(
      key: "data:processed",
      value: "${prev.output}"
    )
    goto ValidateQuality
  }
  
  stage ValidateQuality {
    tool validate(
      data: "${memory.data.processed}",
      rules: "${memory.workflow.config}"
    )
    goto SaveResults when quality_ok
    goto QualityIssues when quality_poor
  }
  
  stage SaveResults {
    tool save(
      data: "${memory.data.processed}",
      destination: "warehouse"
    )
    goto Cleanup
  }
  
  stage QualityIssues {
    tool log_issue(
      data: "${memory.data.processed}",
      config: "${memory.workflow.config}",
      error: "${prev.error}"
    )
  }
  
  stage Cleanup {
    tool memory_clear_all()
    output: "Workflow completed"
  }
  
  run {
    chorus: MemoryOrchestration@1.0.0
  }
}
```

## Next Steps

- [Passing Queries to Personas](06-query-requests.md) - Dynamic input and context
- [Getting Started](01-getting-started.md) - Back to fundamentals
