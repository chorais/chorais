# Scena Syntax

Scena declaration shape:
```chord
scena > MyScena@1.0.0 {
  providers { ... }

  stage Start {
    tool file_read(path: "input.txt", provider_id: "intrinsic.local")
    goto Next
  }

  stage Next {
    when inputs.flag -> Done
    on_error Done
  }

  stage Done {}

  run {
    chorus: MyChorus@1.0.0
  }

  metadata {
    example: "demo"
  }
}
```

Sections supported by grammar/spec:
- resources
- providers
- memory
- safety
- ingress
- allow
- deny
- registry
- run
- stage declarations
- uses
- metadata
- governance
- compatibility

Important strict slots:
- stage names (`Identifier`)
- invocation target (`Identifier`)
- run name (`Name` from `NameWithVersion`)

Path-like slots:
- references in value expressions
- some category/key surfaces that are explicitly reference-part chains
