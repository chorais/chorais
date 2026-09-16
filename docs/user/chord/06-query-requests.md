# Passing Queries and Requests to Personas

Personas need to receive requests and questions in order to act. Chord provides multiple ways to pass queries and dynamic input to personas throughout execution, enabling them to respond to different scenarios and user requests.

## Query Basics

A **query** is a string or structured request that provides context or a question for a persona to respond to. Queries are passed through the execution context and can be accessed by any persona at runtime.

## Passing Queries via CLI

The primary way to pass queries is through the `sutarti exec` command:

```bash
sutarti exec my-workflow.chord \
  --query "Analyze sales trends for Q4"
```

The query is made available to all personas and stages in the execution.

### Query Parameter Syntax

Basic query:
```bash
sutarti exec workflow.chord --query "What are the top products?"
```

Structured query with JSON:
```bash
sutarti exec workflow.chord \
  --query '{"type":"analysis","subject":"revenue","period":"2024-Q1"}'
```

Named scenario with query:
```bash
sutarti exec workflow.chord \
  --persona AnalyticsDept \
  --scenario quarterly_review \
  --query "Generate sales report for all regions"
```

## Accessing Queries in Scenas

Queries are accessible through the `${input.query}` variable:

```chord
scena > QueryAware@1.0 {
  stage ReceiveQuery {
    tool log(message: "Received query: ${input.query}")
    goto ProcessQuery
  }
  
  stage ProcessQuery {
    tool process(
      query: "${input.query}",
      context: {
        execution_id: "${execution.id}",
        timestamp: "${execution.timestamp}"
      }
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

## Routing Based on Query

Personas can route execution based on the query content:

### Query-Based Branching

```chord
scena > QueryRouter@1.0 {
  stage AnalyzeQuery {
    tool classify_query(query: "${input.query}")
    goto AnalysisBranch when query_type == "analysis"
    goto ReportBranch when query_type == "report"
    goto ActionBranch when query_type == "action"
  }
  
  stage AnalysisBranch {
    tool statistical_analysis(query: "${input.query}")
    goto FormatOutput
  }
  
  stage ReportBranch {
    tool generate_report(query: "${input.query}")
    goto FormatOutput
  }
  
  stage ActionBranch {
    tool execute_action(query: "${input.query}")
    goto FormatOutput
  }
  
  stage FormatOutput {
    output: "${prev.output}"
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

### Query Pattern Matching

```chord
scena > PatternMatcher@1.0 {
  stage CheckQueryPattern {
    # Pattern matching based on query content
    tool match_pattern(
      query: "${input.query}",
      patterns: {
        trend_analysis: "trend|forecast|projection",
        anomaly_detection: "anomaly|outlier|unusual",
        comparison: "compare|versus|vs|difference",
        aggregation: "total|sum|aggregate|group"
      }
    )
    goto HandleTrendAnalysis when pattern == "trend_analysis"
    goto HandleAnomalyDetection when pattern == "anomaly_detection"
    goto HandleComparison when pattern == "comparison"
    goto HandleAggregation when pattern == "aggregation"
  }
  
  stage HandleTrendAnalysis {
    tool analyze_trends(data: "${input.data}", query: "${input.query}")
  }
  
  stage HandleAnomalyDetection {
    tool detect_anomalies(data: "${input.data}", query: "${input.query}")
  }
  
  stage HandleComparison {
    tool compare_datasets(data: "${input.data}", query: "${input.query}")
  }
  
  stage HandleAggregation {
    tool aggregate_data(data: "${input.data}", query: "${input.query}")
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

## Persona-Specific Queries

Different personas can have different queries:

### Multiple Personas, One Query

```chord
persona > cognition SalesAnalyst@1.0 {
  description: "Analyzes sales data"
}

persona > cognition FinanceAnalyst@1.0 {
  description: "Analyzes financial data"
}

chorus > MultiPersonaQuery@1.0 {
  assemblies {
    analysis Analysis@1.0
  }
  
  uses {
    persona SalesAnalyst@1.0 as sales
    persona FinanceAnalyst@1.0 as finance
  }
}

scena > MultiPersonaExecution@1.0 {
  stage SalesAnalysis {
    tool analyze(
      query: "${input.query}",
      persona: "sales",
      context: { focus: "revenue", metrics: ["sales", "volume", "growth"] }
    )
    goto FinanceAnalysis
  }
  
  stage FinanceAnalysis {
    tool analyze(
      query: "${input.query}",
      persona: "finance",
      context: { focus: "profitability", metrics: ["margin", "cost", "roi"] }
    )
    goto CombineResults
  }
  
  stage CombineResults {
    tool combine_perspectives(
      sales_view: "${SalesAnalysis.output}",
      finance_view: "${FinanceAnalysis.output}",
      query: "${input.query}"
    )
  }
  
  run {
    chorus: MultiPersonaQuery@1.0
  }
}
```

Execution:
```bash
sutarti exec workflow.chord \
  --query "What is driving growth and profitability?"
```

Both personas receive the same query but interpret it through their own lens (sales vs. finance).

### Scenario-Specific Behavior

```chord
scena > ScenarioHandling@1.0 {
  stage IdentifyScenario {
    # Different personas for different scenarios
    tool identify_scenario(query: "${input.query}")
    goto CrisisResponse when scenario == "crisis"
    goto StrategicPlanning when scenario == "planning"
    goto OperationalReport when scenario == "routine"
  }
  
  stage CrisisResponse {
    tool urgent_analysis(
      query: "${input.query}",
      persona: "crisis_manager",
      priority: "critical"
    )
  }
  
  stage StrategicPlanning {
    tool strategic_analysis(
      query: "${input.query}",
      persona: "strategic_lead",
      horizon: "long_term"
    )
  }
  
  stage OperationalReport {
    tool standard_analysis(
      query: "${input.query}",
      persona: "analyst",
      scope: "operational"
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

## Query Context and Memory

Queries are often combined with memory to provide rich context:

```chord
chorus > QueryWithContext@1.0 {
  assemblies {
    processing Work@1.0
  }
  
  memory {
    enabled: true
    scope: "session"
    ttl: 3600
  }
}

scena > ContextualQuery@1.0 {
  stage StoreQueryContext {
    # Store the query and context in memory
    tool memory_set(
      key: "query:original",
      value: "${input.query}",
      metadata: {
        execution_id: "${execution.id}",
        timestamp: "${execution.timestamp}",
        user_id: "${input.user_id}"
      }
    )
    goto EnrichQueryContext
  }
  
  stage EnrichQueryContext {
    # Add context to the query
    tool enrich_context(
      query: "${input.query}",
      user_profile: "${memory.user.profile}",
      previous_queries: "${memory.query.history}"
    )
    goto StoreEnrichedContext
  }
  
  stage StoreEnrichedContext {
    tool memory_set(
      key: "query:enriched",
      value: "${prev.output}"
    )
    goto ProcessWithContext
  }
  
  stage ProcessWithContext {
    tool process(
      query: "${memory.query.enriched}",
      original_query: "${memory.query.original}"
    )
  }
  
  run {
    chorus: QueryWithContext@1.0
  }
}
```

## Structured Query Format

For complex queries, use structured JSON:

```bash
sutarti exec workflow.chord --query '{
  "type": "data_analysis",
  "subject": "customer_behavior",
  "filters": {
    "region": "north_america",
    "period": "2024-Q1",
    "segment": "premium"
  },
  "metrics": ["churn_rate", "ltv", "engagement"],
  "output_format": "summary"
}'
```

### Parsing Structured Queries

```chord
scena > StructuredQuery@1.0 {
  stage ParseQuery {
    tool parse_json(
      json: "${input.query}",
      schema: {
        type: "required|enum:analysis,report,action",
        subject: "required|string",
        filters: "optional|object",
        metrics: "optional|array",
        output_format: "optional|enum:summary,detailed,raw"
      }
    )
    goto ExtractDetails
  }
  
  stage ExtractDetails {
    tool extract(
      data: "${prev.output}",
      fields: ["subject", "filters", "metrics"]
    )
    goto FetchData
  }
  
  stage FetchData {
    tool query(
      sql: "SELECT * FROM data WHERE subject = ${prev.output.subject}",
      filters: "${prev.output.filters}",
      metrics: "${prev.output.metrics}"
    )
    goto FormatResponse
  }
  
  stage FormatResponse {
    tool format(
      data: "${prev.output}",
      format: "${ParseQuery.output.output_format}"
    )
  }
  
  run {
    chorus: MyChorus@1.0
  }
}
```

## Real-World Examples

### Example 1: Analyst Query

```bash
sutarti exec analytics.chord \
  --persona DataAnalyst \
  --query "What were our top 5 products by revenue in Q4 2023?"
```

```chord
scena > AnalystQuery@1.0 {
  stage Parse {
    tool parse_analyst_query(query: "${input.query}")
    goto FetchData
  }
  
  stage FetchData {
    tool query(
      sql: "SELECT product, SUM(revenue) as total_revenue FROM sales WHERE quarter = 'Q4' AND year = 2023 GROUP BY product ORDER BY total_revenue DESC LIMIT 5"
    )
    goto Format
  }
  
  stage Format {
    tool format_for_analyst(
      data: "${prev.output}",
      original_query: "${input.query}",
      output_style: "detailed"
    )
  }
  
  run {
    chorus: AnalyticsChorus@1.0
  }
}
```

### Example 2: Report Generation with Dynamic Scope

```bash
sutarti exec reporting.chord \
  --query '{
    "report_type": "monthly",
    "month": "March",
    "year": 2024,
    "departments": ["sales", "operations", "finance"]
  }'
```

```chord
scena > DynamicReport@1.0 {
  stage ParseReportRequest {
    tool parse_json(json: "${input.query}")
    goto GenerateSalesSection when "sales" in departments
  }
  
  stage GenerateSalesSection {
    tool generate_section(
      type: "sales",
      month: "${ParseReportRequest.output.month}",
      year: "${ParseReportRequest.output.year}"
    )
    goto GenerateOpsSection when "operations" in departments
  }
  
  stage GenerateOpsSection {
    tool generate_section(
      type: "operations",
      month: "${ParseReportRequest.output.month}",
      year: "${ParseReportRequest.output.year}"
    )
    goto GenerateFinanceSection when "finance" in departments
  }
  
  stage GenerateFinanceSection {
    tool generate_section(
      type: "finance",
      month: "${ParseReportRequest.output.month}",
      year: "${ParseReportRequest.output.year}"
    )
    goto CombineReport
  }
  
  stage CombineReport {
    tool combine_sections(
      sales: "${GenerateSalesSection.output}",
      operations: "${GenerateOpsSection.output}",
      finance: "${GenerateFinanceSection.output}",
      report_type: "${ParseReportRequest.output.report_type}"
    )
  }
  
  run {
    chorus: ReportingChorus@1.0
  }
}
```

### Example 3: Action Request

```bash
sutarti exec actions.chord \
  --persona ProcessManager \
  --query "Approve and execute all pending orders from VIP customers in Asia"
```

```chord
scena > ActionRequest@1.0 {
  stage ParseAction {
    tool parse_action_query(query: "${input.query}")
    goto IdentifyOrders
  }
  
  stage IdentifyOrders {
    tool query(
      sql: "SELECT * FROM orders WHERE status = 'pending' AND customer_tier = 'VIP' AND region = 'Asia'"
    )
    goto ApproveOrders
  }
  
  stage ApproveOrders {
    tool approve(
      orders: "${prev.output}",
      approval_reason: "${input.query}",
      persona: "ProcessManager"
    )
    goto ExecuteOrders when all_approved
  }
  
  stage ExecuteOrders {
    tool execute(
      orders: "${ApproveOrders.output}",
      confirmation: true
    )
  }
  
  run {
    chorus: ActionChorus@1.0
  }
}
```

## Best Practices

1. **Validate queries** - Always validate query input before processing
2. **Log queries** - Store queries for audit trail and context
3. **Handle empty queries** - Provide sensible defaults when no query is provided
4. **Use structured formats** - For complex queries, prefer JSON over free text
5. **Route based on query type** - Different queries need different processing
6. **Store with context** - Keep query history for debugging and analysis
7. **Respect scope** - Queries are visible to the entire execution
8. **Document expected queries** - Comment what queries your workflow expects

## Query Parameter Reference

| Parameter | Type | Example | Notes |
|-----------|------|---------|-------|
| `--query` | String | `"What is X?"` | Free-form or JSON |
| `--persona` | String | `"Analyst"` | Routes to specific persona |
| `--scenario` | String | `"analysis"` | Different behavior paths |
| `--output` | String | `"json"` | Output format preference |

## Query Execution Flow

```
User Command
    ↓
Parse CLI Arguments (--query "...") 
    ↓
Initialize Execution Context (${input.query})
    ↓
Start Scena Execution
    ↓
Stages access query via ${input.query}
    ↓
Route based on query content
    ↓
Personas respond to query
    ↓
Return results
```

## Next Steps

- [Getting Started](01-getting-started.md) - Back to fundamentals
- [Pipes, Filters, and Variables](04-pipes-filters-variables.md) - Data flow patterns
- [Memory Items and State](05-memory-state.md) - State management

## Complete Example: Interactive Persona with Query

```chord
profile Interactive@1.0.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

persona > cognition Assistant@1.0.0 {
  description: "Responds to user queries"
}

assembly Work@1.0.0 {
  description: "Processes user queries"
}

chorus > Interactive@1.0.0 {
  assemblies {
    main Work@1.0.0
  }
  
  memory {
    enabled: true
    scope: "session"
    ttl: 3600
  }
  
  uses {
    persona Assistant@1.0.0 as assistant
  }
}

scena > InteractiveFlow@1.0.0 {
  stage ReceiveQuery {
    tool log(
      level: "info",
      message: "Received query: ${input.query}",
      execution_id: "${execution.id}"
    )
    goto StoreQuery
  }
  
  stage StoreQuery {
    tool memory_set(
      key: "session:query",
      value: "${input.query}",
      metadata: {
        received_at: "${execution.timestamp}",
        execution_id: "${execution.id}"
      }
    )
    goto ProcessQuery
  }
  
  stage ProcessQuery {
    tool assistant_process(
      query: "${memory.session.query}",
      persona: "assistant",
      context: {
        execution_id: "${execution.id}",
        timestamp: "${execution.timestamp}"
      }
    )
    goto FormatResponse
  }
  
  stage FormatResponse {
    tool format_response(
      result: "${prev.output}",
      query: "${memory.session.query}",
      format: "json"
    )
  }
  
  run {
    chorus: Interactive@1.0.0
  }
}
```

Usage:
```bash
sutarti exec interactive.chord --query "How do I create a workflow?"
```
