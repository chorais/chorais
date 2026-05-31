# X.8 Scena Registry Storage Architecture Diagram
Status: Implemented
References: ADR-0058, ADR-0059, X.8 scena creation and ingestion

This document is not duplicated lifecycle semantics; lifecycle state remains governed by ADR-0058.

## Overview

ScenaRegistry stores HOT-tier `RegistryEntry` objects and coordinates WARM/COLD persistence paths without redefining lifecycle rules.

```mermaid
flowchart TD
    RuntimeCreate[Runtime create_scena] --> Parse
    WorkspaceLoad[Workspace scena manifest loader] --> Parse
    StdlibLoad[Stdlib scena manifest loader] --> Parse
    PluginLoad[Plugin scena entry-point loader] --> Parse

    Parse --> Validate[Validate structure + metadata_extensions]
    Validate --> Gov[Governance evaluator]
    Validate --> Sec[Security evaluator]
    Validate --> Prec[Precedence evaluator]

    Gov --> Attach[Attach metadata_extensions]
    Sec --> Attach
    Prec --> Attach

    Attach --> RegistryEntry[RegistryEntry]
    RegistryEntry --> Hot[ScenaRegistry HOT tier]
    Hot --> Warm[WARM tier]
    Warm --> Cold[COLD tier]
    Hot --> Replay[Replay sealing]
```

## Canonical Terms

- ScenaRegistry
- RegistryEntry
- ScenaStoredArtifact
- HOT Tier
- WARM Tier
- COLD Tier
- promote_scena
- Runtime create_scena API
- Workspace scena manifest loader
- Stdlib scena manifest loader
- Plugin scena entry-point loader
- Governance evaluator
- Security evaluator
- Precedence evaluator
- Replay sealing

## Notes

- Lifecycle semantics are defined by ADR-0058.
- Retention windows are defined by ADR-0059.
- The storage diagram is replay-safe and deterministic.
- Diagnostic domains use X7Cxx and X76xx references in the surrounding spec set.
