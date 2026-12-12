# OSSD-D1 — Runtime Exposure Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

How should accepted ECOS runtime capabilities be exposed, consumed and operated? The realised capabilities (RegistryHub Phase-1, Pathfinder, Synthesis, Synaptic, Tension Primitive, Relationship Tension, Registry Resolve) presently exist as runtime components, Go packages, an SDK surface and CLI surfaces. No network listener exists anywhere in the runtime (verified: zero `net.Listen` / `http` / `rpc` in `internal/`, `cmd/`, `sdk/`).

This deliverable assesses the candidate runtime exposure models; the scored decision matrix is OSSD-D11. P3/P5 classification is OSSD-D4.

## 2. Runtime models assessed

### RM-A — CLI-Centric Runtime

Primary interaction: `cmd/lattice` commands, automation scripts, operator workflows. No service runtime. This is the posture the programme has actually exercised in every evidence programme to date (estates built through the governed CLI write plane; all RRV/RRT/PFR2/TIT batteries CLI-driven).

Observed surface of record: registry (create, update, remove, enumerate, search, query, resolve, validate, reconcile, export, audit, families), pathfinder (discover, traverse, explore, collections, relationships, explain, differential), synthesis (run, compare, explain, refresh, synthesise, condition — with `-tension` TI-5A advisory disclosure), synaptic (relate, contradictions, relationship-explain, relationship-trace, supports/corroborates/relationship-impact), operator (trace, verify, inspect, explain), plus topology, address, node, persist, provider, understand, lookup, validate, audit, diagnostics, doctor, status, export, import, fabric, capabilities.

### RM-B — SDK-Centric Runtime

Primary interaction: the Go SDK (`sdk.Session`: Open/Close/Revision/Capabilities/Persist/Dispatch/Query/Discover/ObjectQuery/Status/VerifyRecord/Enumerate/Lookup/Resolve/Trace/VerifyAddress/Inspect/Explain/ExchangeExport/ExchangeImport; `Registry` view: Enumerate/Search/Query/Resolve/ResolveRevision/ResolveLineage/Validate/Reconcile/Export/Audit; package-level `Understand`). CLI secondary. No Python SDK exists today — the commission's Python-SDK horizon is future work, not a realised surface.

The `Session` is process-local (`operator.Session` + `invocation.Runtime`): embedded, in-process library consumption. RM-B is therefore already partially realised as the embedded-library posture Chorais integration would consume.

### RM-C — Service-Oriented Runtime

Primary interaction: network-accessible Registry/Pathfinder/Synthesis/Synaptic services. Nothing in the runtime realises or scaffolds this. Service contracts would be P5 by definition (OSSD-D4) and are trust-sensitive (OSSD-D5).

### RM-D — Hybrid Runtime

CLI + SDK + services coexisting. The CLI and SDK already coexist with proven parity discipline (SDK↔CLI parity tests exist for registry resolve; SDK is the Session fabric). RM-D's service leg is the only unrealised component.

### RM-E — Alternative: Exchange-Mediated Offline Runtime

Discovered through analysis: the runtime already possesses an integration surface that is neither CLI, SDK nor service — the Exchange plane (`ExchangeExport`/`ExchangeImport`, `registry export`, `import`). Manifest-based record movement supports offline, air-gapped and batch integration without any listener. As a *primary* posture it is too narrow (no interactive query/resolve), but as a deployment posture it is real, realised and replayable.

## 3. Assessment summary (full scoring in OSSD-D11)

| Model | Disposition |
|---|---|
| RM-A CLI-centric | Sufficient for P3, insufficient as the sole long-term posture (Chorais/external consumption cannot script against CLI output contracts indefinitely) |
| RM-B SDK-centric | The correct *programmatic* posture for the current trust posture; already realised as the embedded model |
| RM-C Service-oriented | Premature as primary posture: trust-dependent (TR-3), AG-4-blocked, and no consumer of record requires it yet |
| RM-D Hybrid | Recommended target posture — but phased: CLI+SDK now, service legs only after WS-S |
| RM-E Exchange-mediated | Recognised as a realised deployment posture for offline/batch; not a primary interaction model |

## 4. Determinations

```text
OSSD-D1-A  The current realised posture is RM-D minus services: CLI + embedded SDK.
OSSD-D1-B  No network runtime is justified by any current consumer of record.
OSSD-D1-C  RM-C is deferred, not rejected absolutely — it is the post-WS-S
           completion of RM-D under trust fabric.
OSSD-D1-D  RM-E (exchange plane) is entered into the model set as a realised
           alternative deployment posture.
```

## 5. Traceability

```text
Finding:      Zero network listeners exist in the runtime of record.
Evidence:     grep sweep over internal/, cmd/, sdk/ (no net.Listen/http/rpc).
Determination: Service runtime is greenfield, not latent — realisation cost and risk are real.
Implication:  RM-C scoring must carry full new-surface complexity and trust cost (DM-12/13/14).

Finding:      CLI and SDK already coexist with parity discipline.
Evidence:     TestSDKRegistryResolveCLIParity; sdk/registry.go mirroring RegistryView.
Determination: RM-D's CLI+SDK legs are proven coexistence, not aspiration.
Implication:  RM-D is the recommended posture with services phased post-WS-S.
```
