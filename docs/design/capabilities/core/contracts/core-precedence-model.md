# Core Precedence Model — Design Specification (X.13.CORE)
version: 1.0-beta

## 1. Purpose
- Define precedence rules across stdlib, workspace, plugins, manual registrations.
- Define how protected_core interacts with precedence.

## 2. Precedence Layers
1. protected_core
2. static registrations
3. stdlib manifests
4. workspace manifests
5. plugin manifests
6. manual overrides (non-core only)

## 3. Discovery Precedence
- static vs dynamic mode
- how protected_core overrides both modes
- Discovery rule:
  - dynamic precedence can supersede static for non-core entries only.
  - protected_core conflicts are always rejected regardless of mode.

### 3.1 Manifest Interaction
- stdlib/workspace/plugin manifest ingestion may register candidates, but protected_core conflict candidates are rejected from effective runtime precedence outcomes.
- manifest schema validation failures remain fail-closed for admission.

## 4. Registry Precedence
- name-key overwrite rules
- protected_core overwrite prohibition
- Registry rule:
  - if incumbent entry is protected_core, replacement is rejected even when incoming layer is otherwise higher precedence.

## 5. Hub Precedence Enforcement
- enforcement of precedence_contract
- rejection of non-authoritative precedence
- Hub rule:
  - retrieval and resolution paths enforce authoritative precedence contracts; protected_core mismatches are hard-fail conditions.

## 6. Ordering and Dependencies
- X.13.CORE precedence model must freeze before X.13.CORE-IMPL begins.
- X.13.3 and later capability packs must conform to this precedence model.
- This document is design authority only and does not introduce runtime implementation changes.
