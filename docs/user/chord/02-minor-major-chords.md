# Minor vs Major Chord Files

Chord files can be written in different "styles" depending on your needs. **Minor chords** are simplified, minimal files that accomplish basic tasks. **Major chords** are comprehensive, feature-rich files that give you full control and flexibility.

Both styles ultimately accomplish the same goal—orchestrating execution—but take different approaches.

## Concept: Minor vs Major

- **Minor Chord**: Minimal, focused, straightforward. Declares only what's necessary. Good for simple tasks and learning.
- **Major Chord**: Full-featured, explicit, comprehensive. Declares all configuration options. Good for production systems and complex workflows.

## Example 1: Data Processing Workflow

### The Goal
Process a CSV file, validate its contents, transform it to JSON, and save the output.

### Minor Chord (Simple Version)

```chord
profile app@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Transform@1.0 {
  description: "Simple data transformation"
}

chorus > SimpleProcess@1.0 {
  assemblies {
    main Transform@1.0
  }
}
```

**Characteristics:**
- Single assembly
- No explicit routing
- No persona declarations
- No advanced configuration
- Relies on default execution behavior
- Uses 2-part version numbers (1.0 normalized to 1.0.0)

**When to use:**
- Prototyping
- Learning Chord
- Simple sequential tasks
- Testing core functionality

---

### Major Chord (Full Version)

```chord
profile DataProcessing@1.0.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
  metadata {
    domain: "data-engineering"
    environment: "production"
  }
}

persona > cognition DataEngineer@1.0.0 {
  description: "Handles data transformation and validation"
  metadata {
    expertise: "ETL"
    capability_level: "senior"
  }
}

persona > cognition DataQualityExpert@1.0.0 {
  description: "Validates data quality"
  metadata {
    expertise: "Data Quality"
    capability_level: "senior"
  }
}

assembly InputValidation@1.0.0 {
  description: "Validates input CSV format and content"
}

assembly DataTransformation@1.0.0 {
  description: "Transforms CSV data to JSON format"
}

assembly OutputValidation@1.0.0 {
  description: "Validates output JSON structure"
}

assembly Persistence@1.0.0 {
  description: "Saves output to storage"
}

chorus > CompleteProcess@1.0.0 {
  assemblies {
    validate_input InputValidation@1.0.0
    transform DataTransformation@1.0.0
    validate_output OutputValidation@1.0.0
    persist Persistence@1.0.0
  }
  
  routing {
    default: "validate_input"
    validate_input: { target: "transform" }
    transform: { target: "validate_output" }
    validate_output: { target: "persist" }
    fallback: "validate_input"  # Retry on failure
  }
  
  providers {
    llm: "gpt-4"
    storage: "s3"
    cache: "redis"
  }
  
  memory {
    enabled: true
    scope: "session"
    ttl: 3600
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
    timeout: "5m"
    stream: false
    retries: 3
  }
  
  uses {
    persona DataEngineer@1.0.0 as engineer
    persona DataQualityExpert@1.0.0 as validator
  }
  
  metadata {
    version: "1.0.0"
    owner: "data-team"
    sla: "99.9%"
    cost_center: "engineering"
  }
  
  governance {
    requires: "data-governance-policy@1.0"
    audit: true
  }
}

scena > ProductionDataProcessing@1.0.0 {
  resources {
    compute {
      cores: 8
      memory: "16Gi"
    }
    storage {
      size: "100Gi"
      type: "fast-ssd"
    }
  }
  
  stage ReadInput {
    tool read_csv(
      path: "${input.file_path}",
      encoding: "utf-8",
      provider_id: "s3"
    )
    goto ValidateInput
  }
  
  stage ValidateInput {
    tool validate_csv(
      content: "${prev.output}",
      schema: "${schema.csv}",
      provider_id: "intrinsic"
    )
    goto Transform when validation_passed
    goto ErrorHandler when validation_failed
  }
  
  stage Transform {
    tool csv_to_json(
      content: "${prev.output}",
      mapping: "${schema.field_mapping}",
      provider_id: "gpt-4"
    )
    goto ValidateOutput
  }
  
  stage ValidateOutput {
    tool validate_json(
      content: "${prev.output}",
      schema: "${schema.json}",
      provider_id: "intrinsic"
    )
    goto Persist when validation_passed
    goto ErrorHandler when validation_failed
  }
  
  stage Persist {
    tool write_json(
      content: "${prev.output}",
      path: "${output.destination}",
      provider_id: "s3"
    )
    goto Complete
  }
  
  stage ErrorHandler {
    tool log_error(
      message: "${prev.error}",
      context: "${execution.context}",
      provider_id: "logging"
    )
    goto Complete
  }
  
  stage Complete {
    output: "${prev.output}"
  }
  
  run {
    chorus: CompleteProcess@1.0.0
  }
  
  metadata {
    version: "1.0.0"
    sla: "99.9% uptime"
    cost_model: "per-invocation"
    compliance: ["GDPR", "SOC2"]
  }
  
  safety {
    mode: "strict"
    require_signatures: true
    encryption: "AES-256"
  }
  
  governance {
    audit_level: "full"
    retention: "90 days"
    privacy_level: "confidential"
  }
}
```

**Characteristics:**
- Multiple personas with descriptions and metadata
- Multiple assemblies for each logical step
- Explicit routing configuration with fallbacks
- Provider configuration for different services
- Memory management with TTL and options
- Safety and execution constraints
- Detailed scena with stages and transitions
- Resource declarations
- Comprehensive metadata and governance

**When to use:**
- Production systems
- Complex workflows requiring reliability
- Workflows with explicit error handling
- Systems needing governance and audit trails
- Multi-team projects with clear responsibilities

---

## Example 2: Analysis and Reporting

### The Goal
Analyze sales data and generate an executive summary report.

### Minor Chord

```chord
profile report@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Analytics@1.0 {
  description: "Analyzes sales data"
}

chorus > ReportGeneration@1.0 {
  assemblies {
    main Analytics@1.0
  }
}
```

---

### Major Chord

```chord
profile SalesAnalytics@1.0.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

persona > cognition SalesAnalyst@1.0.0 {
  description: "Analyzes sales trends and metrics"
}

persona > cognition DataScientist@1.0.0 {
  description: "Builds predictive models"
}

persona > cognition ExecutiveReporter@1.0.0 {
  description: "Formats executive summaries"
}

assembly DataCollation@1.0.0 {
  description: "Collects sales data from sources"
}

assembly TrendAnalysis@1.0.0 {
  description: "Identifies sales trends"
}

assembly PredictiveModeling@1.0.0 {
  description: "Builds sales forecasts"
}

assembly ReportGeneration@1.0.0 {
  description: "Generates executive report"
}

chorus > SalesReportingPipeline@1.0.0 {
  assemblies {
    collate DataCollation@1.0.0
    analyze TrendAnalysis@1.0.0
    predict PredictiveModeling@1.0.0
    report ReportGeneration@1.0.0
  }
  
  routing {
    default: "collate"
    collate: { target: "analyze" }
    analyze: { target: "predict" }
    predict: { target: "report" }
  }
  
  providers {
    database: "snowflake"
    llm: "gpt-4"
    reporting: "tableau"
  }
  
  memory {
    enabled: true
    scope: "session"
    ttl: 86400  # 24 hours
  }
  
  uses {
    persona SalesAnalyst@1.0.0 as analyst
    persona DataScientist@1.0.0 as scientist
    persona ExecutiveReporter@1.0.0 as reporter
  }
  
  metadata {
    owner: "sales-operations"
    frequency: "daily"
    recipients: ["c-suite", "board"]
  }
}

scena > DailySalesReport@1.0.0 {
  stage FetchData {
    tool query_database(
      query: "SELECT * FROM sales WHERE date >= DATE_SUB(NOW(), INTERVAL 1 DAY)",
      provider_id: "snowflake"
    )
    goto ValidateData
  }
  
  stage ValidateData {
    tool validate_data(
      data: "${prev.output}",
      rules: "${validation.sales_rules}",
      provider_id: "intrinsic"
    )
    goto TrendAnalysis when quality_ok
    goto DataCleaning when quality_poor
  }
  
  stage DataCleaning {
    tool clean_data(
      data: "${prev.output}",
      provider_id: "gpt-4"
    )
    goto TrendAnalysis
  }
  
  stage TrendAnalysis {
    tool analyze_trends(
      data: "${prev.output}",
      metrics: ["revenue", "units", "margin"],
      provider_id: "gpt-4"
    )
    goto Forecasting
  }
  
  stage Forecasting {
    tool generate_forecast(
      historical_data: "${prev.output}",
      periods: 90,
      provider_id: "gpt-4"
    )
    goto ReportGeneration
  }
  
  stage ReportGeneration {
    tool format_report(
      trends: "${TrendAnalysis.output}",
      forecast: "${Forecasting.output}",
      style: "executive",
      provider_id: "gpt-4"
    )
    goto Export
  }
  
  stage Export {
    tool export_report(
      report: "${prev.output}",
      format: "pdf",
      destination: "s3://reports/daily/",
      provider_id: "s3"
    )
    goto Complete
  }
  
  stage Complete {
    output: "${prev.output}"
  }
  
  run {
    chorus: SalesReportingPipeline@1.0.0
  }
  
  metadata {
    schedule: "0 6 * * *"  # Every day at 6 AM
    recipients: ["cfo@company.com", "board@company.com"]
  }
}
```

---

## Comparison Table

| Aspect | Minor Chord | Major Chord |
|--------|------------|------------|
| **Complexity** | Low | High |
| **Personas** | Optional | Explicit |
| **Assemblies** | Single or few | Many, fine-grained |
| **Routing** | Default/implicit | Explicit with fallbacks |
| **Error Handling** | Basic | Comprehensive |
| **Memory** | Not configured | Fully configured |
| **Metadata** | Minimal | Comprehensive |
| **Governance** | None | Full audit trail |
| **Use Case** | Learning, prototyping | Production systems |
| **Maintenance** | Low | High |
| **Scalability** | Limited | High |
| **Team Collaboration** | Single person | Multi-team |

---

## Migration: From Minor to Major

When scaling from a minor to major chord:

1. **Break down assemblies** - Split large assemblies into smaller, focused ones
2. **Define personas** - Explicitly define who/what performs each step
3. **Add routing rules** - Make execution flow explicit with routing configuration
4. **Implement error handling** - Add error handling stages and fallbacks
5. **Enable memory** - Configure memory for state management
6. **Document metadata** - Add comprehensive metadata for traceability
7. **Add governance** - Implement audit and compliance requirements
8. **Optimize resources** - Declare resource needs explicitly

---

## When to Use Each Style

### Use Minor Chord When:
- Learning the language
- Prototyping ideas
- Building proof-of-concepts
- Simple, one-off tasks
- Solo development
- Internal tools with low criticality

### Use Major Chord When:
- Building production systems
- Requiring reliability and error handling
- Multi-team projects
- Regulated industries (finance, healthcare)
- Complex workflows
- Long-running operations
- Mission-critical systems

---

## Key Takeaways

- **Both minor and major chords express the same execution intent** - the difference is in comprehensiveness
- **Start with minor, evolve to major** - as your needs grow
- **Choose the style that matches your project's requirements**
- **Major chords are more verbose but offer better control** and visibility
- **Minor chords are concise but rely on defaults** and implicit behavior

Next: [Choruses, Assemblies, and Clusters](03-choruses-assemblies-clusters.md)
