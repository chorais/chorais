# Pipes, Filters, and Variables

Chord supports powerful data flow patterns through **pipes** (data passing), **filters** (data transformation), and **variables** (references to data). These enable you to move and transform data through your execution pipeline.

## Variables: Referencing Data

Variables in Chord allow you to reference data from previous stages, input parameters, and execution context.

### Variable Types

#### 1. Previous Stage Output

Reference the output from the previous stage:

```chord
scena > MyScena@1.0 {
  stage ReadData {
    tool read_file(path: "input.txt")
    goto ProcessData
  }
  
  stage ProcessData {
    tool transform(data: "${prev.output}")
    goto SaveData
  }
  
  stage SaveData {
    tool write_file(content: "${prev.output}", path: "output.txt")
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

**Available variables in a stage:**
- `${prev.output}` - Output from the previous stage
- `${prev.error}` - Error from the previous stage (if any)
- `${prev.status}` - Status of the previous stage

#### 2. Named Stage References

Reference output from specific named stages:

```chord
scena > MultiStageScena@1.0 {
  stage ExtractUsers {
    tool query(sql: "SELECT * FROM users")
    goto ExtractOrders
  }
  
  stage ExtractOrders {
    tool query(sql: "SELECT * FROM orders")
    goto Join
  }
  
  stage Join {
    tool join_data(
      users: "${ExtractUsers.output}",
      orders: "${ExtractOrders.output}",
      on: "user_id"
    )
    goto Aggregate
  }
  
  stage Aggregate {
    tool aggregate(
      data: "${prev.output}",
      by: ["user_id", "month"]
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

#### 3. Input Parameters

Reference input passed when executing:

```chord
scena > ParameterizedScena@1.0 {
  stage ProcessInput {
    tool validate(
      data: "${input.data}",
      schema: "${input.schema}"
    )
    goto Transform
  }
  
  stage Transform {
    tool transform(
      data: "${prev.output}",
      mode: "${input.mode}"  # Passed via --query or API
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

#### 4. Context Variables

Access execution context:

```chord
scena > ContextScena@1.0 {
  stage ProcessWithContext {
    tool process(
      data: "${prev.output}",
      execution_id: "${execution.id}",
      node_id: "${execution.node_id}",
      timestamp: "${execution.timestamp}"
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

#### 5. Configuration Variables

Access configuration from the chorus:

```chord
chorus > ConfiguredChorus@1.0 {
  assemblies {
    main Work@1.0
  }
  
  providers {
    llm: "gpt-4"
    database: "postgres"
  }
  
  memory {
    ttl: 3600
  }
}

scena > ConfigScena@1.0 {
  stage UseConfig {
    tool process(
      llm_provider: "${config.providers.llm}",
      memory_ttl: "${config.memory.ttl}",
      database: "${config.providers.database}"
    )
  }
  
  run {
    chorus: ConfiguredChorus@1.0
  }
}
```

### Variable Interpolation

Variables are interpolated (replaced) with actual values at runtime:

```chord
scena > InterpolationScena@1.0 {
  stage ComplexInterpolation {
    tool complex_operation(
      # Simple variable
      input: "${prev.output}",
      
      # Nested access
      user_name: "${input.user.name}",
      
      # Multiple variables
      summary: "Processing ${execution.id} from ${input.source}",
      
      # Conditional-like patterns (via tool logic)
      config: {
        mode: "${input.mode}",
        timeout: "5m"
      }
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

## Pipes: Data Flow Through Stages

A **pipe** is the mechanism by which data flows from one stage to the next. Pipes are implicit in sequential stage execution but can be made explicit through routing.

### Simple Pipe (Sequential)

```chord
scena > SimplePipe@1.0 {
  stage Step1 {
    tool extract(source: "database")
    goto Step2
  }
  
  stage Step2 {
    tool transform(data: "${prev.output}")
    goto Step3
  }
  
  stage Step3 {
    tool load(data: "${prev.output}", destination: "warehouse")
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

**Data flow:** `Step1 output` → `Step2` → `Step2 output` → `Step3` → `Step3 output`

### Branching Pipes (Fan-Out)

```chord
scena > BranchingPipe@1.0 {
  stage ReadData {
    tool read(source: "file")
    goto Analysis when data_type == "numeric"
    goto Categorization when data_type == "text"
  }
  
  stage Analysis {
    tool statistical_analysis(data: "${prev.output}")
    goto Merge
  }
  
  stage Categorization {
    tool categorize(data: "${prev.output}")
    goto Merge
  }
  
  stage Merge {
    tool combine_results(
      analysis: "${Analysis.output}",
      categories: "${Categorization.output}"
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

**Data flow:**
```
ReadData
  ├─→ Analysis ─┐
  │             ├─→ Merge
  └─→ Categorization ─┘
```

### Conditional Pipes

```chord
scena > ConditionalPipe@1.0 {
  stage ValidateInput {
    tool validate(data: "${input}")
    goto ProcessValid when validation_passed
    goto ErrorHandling when validation_failed
  }
  
  stage ProcessValid {
    tool process(data: "${prev.output}")
    goto Output
  }
  
  stage ErrorHandling {
    tool log_error(error: "${prev.error}")
    goto Retry
  }
  
  stage Retry {
    tool retry_operation(data: "${input}")
    goto ProcessValid when retry_successful
    goto Failure when retry_failed
  }
  
  stage Failure {
    output: "${prev.error}"
  }
  
  stage Output {
    output: "${prev.output}"
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

## Filters: Transforming Data

A **filter** is a tool invocation that transforms data passing through a pipe. Filters don't create new data; they transform existing data.

### Common Filter Patterns

#### 1. Selection Filter

Select specific fields or records:

```chord
scena > SelectionFilter@1.0 {
  stage ExtractData {
    tool query(sql: "SELECT * FROM customers")
    goto FilterFields
  }
  
  stage FilterFields {
    # Filter: select only relevant fields
    tool select_fields(
      data: "${prev.output}",
      fields: ["id", "name", "email", "status"]
    )
    goto FilterRecords
  }
  
  stage FilterRecords {
    # Filter: select only active customers
    tool filter_records(
      data: "${prev.output}",
      condition: "status == 'active' && last_purchase < 90_days"
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

#### 2. Transformation Filter

Transform data format or structure:

```chord
scena > TransformationFilter@1.0 {
  stage ReadCSV {
    tool read_csv(path: "data.csv")
    goto TransformToJSON
  }
  
  stage TransformToJSON {
    # Filter: transform CSV to JSON
    tool csv_to_json(
      data: "${prev.output}",
      include_headers: true
    )
    goto EnrichData
  }
  
  stage EnrichData {
    # Filter: add computed fields
    tool enrich(
      data: "${prev.output}",
      add_fields: {
        full_name: "concat(first_name, ' ', last_name)",
        age: "current_year - birth_year"
      }
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

#### 3. Aggregation Filter

Aggregate and summarize data:

```chord
scena > AggregationFilter@1.0 {
  stage ExtractTransactions {
    tool query(sql: "SELECT * FROM transactions")
    goto GroupByCategory
  }
  
  stage GroupByCategory {
    # Filter: group and aggregate
    tool aggregate(
      data: "${prev.output}",
      group_by: ["category", "date"],
      aggregations: {
        total_amount: "sum(amount)",
        transaction_count: "count(*)",
        average_amount: "avg(amount)"
      }
    )
    goto FilterByThreshold
  }
  
  stage FilterByThreshold {
    # Filter: remove insignificant groups
    tool filter_records(
      data: "${prev.output}",
      condition: "total_amount > 1000"
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

#### 4. Validation Filter

Validate and clean data:

```chord
scena > ValidationFilter@1.0 {
  stage ReadRawData {
    tool read(source: "external_api")
    goto ValidateFormat
  }
  
  stage ValidateFormat {
    # Filter: validate data format
    tool validate(
      data: "${prev.output}",
      schema: {
        id: "required|integer",
        email: "required|email",
        age: "integer|min:0|max:150",
        status: "enum:active,inactive,pending"
      }
    )
    goto CleanData when validation_passed
    goto ReportErrors when validation_failed
  }
  
  stage CleanData {
    # Filter: remove nulls, trim strings, normalize
    tool clean(
      data: "${prev.output}",
      remove_nulls: true,
      trim_strings: true,
      normalize: ["email", "phone"]
    )
  }
  
  stage ReportErrors {
    tool report(
      errors: "${prev.error}",
      severity: "warning"
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

#### 5. Joining Filter

Combine data from multiple sources:

```chord
scena > JoiningFilter@1.0 {
  stage FetchUsers {
    tool query(sql: "SELECT id, name FROM users")
    goto FetchOrders
  }
  
  stage FetchOrders {
    tool query(sql: "SELECT user_id, order_id, amount FROM orders")
    goto JoinData
  }
  
  stage JoinData {
    # Filter: join two data sources
    tool join(
      left: "${FetchUsers.output}",
      right: "${FetchOrders.output}",
      on: ["id", "user_id"],
      type: "inner"
    )
    goto GroupResults
  }
  
  stage GroupResults {
    # Filter: aggregate joined data
    tool aggregate(
      data: "${prev.output}",
      group_by: "name",
      aggregations: {
        order_count: "count(*)",
        total_spent: "sum(amount)"
      }
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

## Complete Data Pipeline Example

```chord
profile DataPipeline@1.0.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Processing@1.0.0 {
  description: "Handles data processing"
}

chorus > FullPipeline@1.0.0 {
  assemblies {
    main Processing@1.0.0
  }
  
  providers {
    database: "postgres"
    llm: "gpt-4"
  }
  
  memory {
    enabled: true
    scope: "session"
  }
}

scena > CompleteDataFlow@1.0.0 {
  stage Extract {
    # Read data from source
    tool query(
      sql: "SELECT customer_id, order_date, total_amount, status FROM orders",
      provider_id: "database"
    )
    goto ValidateAndClean
  }
  
  stage ValidateAndClean {
    # Filter 1: Validate format
    tool validate(
      data: "${prev.output}",
      schema: {
        customer_id: "required|integer",
        order_date: "required|date",
        total_amount: "required|decimal",
        status: "enum:pending,completed,cancelled"
      },
      provider_id: "intrinsic"
    )
    goto CleanNulls when validation_ok
    goto ErrorLog when validation_fails
  }
  
  stage CleanNulls {
    # Filter 2: Remove nulls and standardize
    tool clean(
      data: "${prev.output}",
      remove_nulls: true,
      normalize_dates: "ISO8601",
      provider_id: "intrinsic"
    )
    goto EnrichData
  }
  
  stage EnrichData {
    # Filter 3: Add computed fields
    tool enrich(
      data: "${prev.output}",
      add_fields: {
        year: "extract_year(order_date)",
        month: "extract_month(order_date)",
        customer_lifetime_value: "${memory.customer_ltv}",
        status_category: "categorize(status)"
      },
      provider_id: "llm"
    )
    goto FilterByThreshold
  }
  
  stage FilterByThreshold {
    # Filter 4: Filter significant orders
    tool filter_records(
      data: "${prev.output}",
      condition: "total_amount > 100 AND status IN ['completed', 'pending']",
      provider_id: "intrinsic"
    )
    goto AggregateByMonth
  }
  
  stage AggregateByMonth {
    # Filter 5: Aggregate and summarize
    tool aggregate(
      data: "${prev.output}",
      group_by: ["year", "month", "status_category"],
      aggregations: {
        order_count: "count(*)",
        total_revenue: "sum(total_amount)",
        average_order_value: "avg(total_amount)",
        customer_count: "distinct_count(customer_id)"
      },
      provider_id: "database"
    )
    goto SortResults
  }
  
  stage SortResults {
    # Filter 6: Order results
    tool sort(
      data: "${prev.output}",
      by: [
        { field: "year", order: "desc" },
        { field: "month", order: "desc" },
        { field: "total_revenue", order: "desc" }
      ],
      provider_id: "intrinsic"
    )
    goto SaveResults
  }
  
  stage SaveResults {
    # Load processed data
    tool write_data(
      data: "${prev.output}",
      destination: "analytics_warehouse",
      format: "parquet",
      provider_id: "database"
    )
    goto Complete
  }
  
  stage ErrorLog {
    # Error handling
    tool log_error(
      error: "${prev.error}",
      stage: "ValidateAndClean",
      execution_id: "${execution.id}",
      provider_id: "logging"
    )
    goto Complete
  }
  
  stage Complete {
    output: "${prev.output}"
  }
  
  run {
    chorus: FullPipeline@1.0.0
  }
}
```

## Best Practices

1. **Name variables clearly** - Use descriptive names like `${FetchUsers.output}` instead of numeric indices
2. **Chain filters logically** - Order filters so each builds on the previous one
3. **Validate early** - Put validation filters early in the pipeline to catch errors
4. **Use conditional routing** - Branch pipes based on data properties
5. **Document transformations** - Add comments explaining each filter's purpose
6. **Test data flow** - Verify that variables are correctly passed through stages
7. **Handle null/empty data** - Always consider what happens with edge cases

## Next Steps

- [Memory Items and State](05-memory-state.md) - Store and retrieve state
- [Passing Queries to Personas](06-query-requests.md) - Dynamic execution context
