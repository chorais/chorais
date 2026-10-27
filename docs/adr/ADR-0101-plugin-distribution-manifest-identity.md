# ADR-0101
# Plugin Distribution, Manifest & Identity

**Status:** Ratified  
**Date:** 2026-10-27  
**Category:** Architecture Foundation  
**Supersedes:** None  
**Depends On:** ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100  
**Blocks:** ADR-0102, ADR-0103, ADR-0104, ADR-0105, ADR-0106  
**Origin:** Plugin Architecture Authority Discussions Topic 1 + ECOS-E Preparatory Evidence Review

---

# 1. Status

Ratified.

Ratified by authority disposition AD-ADR-0101-RATIFICATION-01 (Authority Date: 2026-10-27).

Adopted into the architectural baseline. Binding architectural reference for future Plugin Architecture work. Successor ADRs shall consume ADR-0101 as foundational guidance.

---

# 2. Context

The current Chorais architecture contains:

```text
Discovery

Registry Objects

Providers

Memories

Scenas

Namespaces

Resolution
```

However the architecture lacks a formal substrate-level concept of:

```text
Plugin

Distribution

Manifest

Plugin Identity
```

The ecosystem currently discovers executable artefacts and registry entries but does not possess a first-class representation of the distributable unit from which those artefacts originate.

This creates ambiguity regarding:

```text
Identity

Versioning

Provenance

Replay

Trust

Deployment

Ownership
```

and makes it difficult to reason about:

```text
What was installed?

What created this registry object?

What version participated in execution?

How should upgrades be handled?

What should be frozen during replay?
```

A foundational architecture is therefore required.

---

# 3. Problem Statement

Current architecture implicitly treats registry entries as the primary unit of identity.

This is insufficient for:

```text
Versioned deployments

Provenance chains

Plugin-level trust

Capability declaration

Resource declaration

Atomic deployment

Replay freezing
```

In addition, existing discovery mechanisms may currently fabricate fallback identities in certain resolution paths.

While such behaviour may be operationally useful, it is not formally defined and cannot be relied upon as architectural behaviour.

The system requires a formal model describing:

```text
Plugin
↓
Distribution
↓
Manifest
↓
Registrations
↓
Registry Objects
```

and the identity relationships between them.

---

# 4. Decision

The architecture shall formally distinguish:

```text
Plugin

Distribution

Manifest

Registration

Registry Object
```

as separate concepts.

---

# 5. Core Model

## 5.1 Plugin

A Plugin is the distributable architectural unit.

A Plugin is not:

```text
A Provider

A Memory

A Registry Object

A Capability

A Resource
```

A Plugin may contain any combination of these things.

---

## 5.2 Distribution

A Distribution is the deployable form of a Plugin.

Examples may include:

```text
Package

Bundle

Wheel

Container

Future Delivery Format
```

This ADR intentionally does not mandate a deployment format.

---

## 5.3 Manifest

Each Distribution shall contain a Manifest.

The Manifest acts as the authoritative admission artefact for the Plugin.

The Manifest describes:

```text
Identity

Version

Metadata

Declarations

Registrations
```

The Manifest is authoritative.

Runtime-derived metadata is not authoritative.

Declaration content is reserved for future ADRs.

This ADR does not define declaration schemas.

---

## 5.4 Registrations

A Distribution may register:

```text
Providers

Memories

Scenas

Safety Components

Future Registry Objects
```

Registrations are derived from Manifest content.

---

## 5.5 Registry Objects

Registry Objects remain independently addressable entities.

They are not Plugins.

Not all Registry Objects derive from Plugins.

ADR-0101 defines the Plugin-originated path to the Registry.

The Registry is the primary destination for Plugin-originated registrations.

Plugin-originated Registry Objects derive from Plugin registrations.

Other Registry Object origins may exist outside the scope of this ADR.

Registry Objects are addressable and discoverable without an additional runtime lookup layer.

The RegistryHub continues to operate on Registry Objects.

This ADR consumes ADR-0097.

---

# 6. Identity Model

## 6.1 Plugin Identity

A Plugin possesses a Plugin Identity.

Plugin Identity originates at the Distribution level.

Registry Objects shall not define Plugin Identity.

Registry Objects inherit Plugin Identity.

Plugin Identity enters the resolution vocabulary through this ADR, consistent with ADR-0099.

The term "plugin" is used loosely elsewhere in the estate.

Such loose usage is distinct from the Plugin defined here.

---

## 6.2 Fully Qualified Identity

Plugin identity shall be represented as:

```text
name@version
```

Examples:

```text
qdrant@2.1.0

chorais-memory@5.0.2

workspace-tools@1.0.0
```

In fully qualified addressing, the namespace prefix appears:

```text
example.chorais.qdrant@2.0
```

The exact syntax may evolve but the architectural requirement remains:

```text
Version forms part of Identity.
```

---

## 6.3 Version Is Identity

Version is not metadata.

Version is part of identity.

Therefore:

```text
plugin@1.0.0

≠

plugin@2.0.0
```

Architecturally these are distinct identities.

Identity and compatibility are separate architectural concerns.

ADR-0101 defines identity.

ADR-0006 defines compatibility.

This ADR does not create or redefine compatibility behaviour.

---

## 6.4 Immutability

A realised Plugin Identity shall be immutable.

A Plugin shall never modify its identity after admission.

---

## 6.5 Identity Persistence

Plugin Identity survives changes to registrations.

Removing a registration does not remove the Plugin.

---

## 6.6 Shorthand Addressing

References such as:

```text
name

name@latest
```

are shorthand references only.

Shorthands are not identities.

Shorthands shall resolve to a concrete Plugin Identity before execution.

---

## 6.7 Deployment Version

A Plugin's version is its deployment version.

Plugin-contributed Registry Objects do not carry independent deployment versions.

---

# 7. Registry Object Identity

Registry Object Identity and Plugin Identity are separate concerns.

Conceptually:

```text
Plugin Identity
        +
Registration Identity
        ↓
Registry Object Identity
```

Registry Objects inherit Plugin Version from the admitted Plugin.

This composition applies to Plugin-originated Registry Objects.

---

## 7.1 Addressability

A Plugin-originated Registry Object is addressable as the composed form within its namespace family.

Example shape:

```text
example.chorais.qdrant.qdrant-db@2.0
```

This addressing does not affect versioning of other namespace families, such as stdlib and workspace.

---

# 8. Version Freezing

## 8.1 Freeze Boundary

Once selection and resolution occur:

```text
Plugin Identity

Plugin Version

Registry Object Identity
```

shall become frozen execution facts.

---

## 8.2 Replay

Replay shall operate against frozen identities.

Replay records must preserve:

```text
Plugin Identity

Plugin Version

Registry Object Identity
```

used during original execution.

Replay re-derivation treats the frozen Plugin Identity as a constraint against which re-derivation is validated.

This composes with the replay posture of ADR-0096 and the replay identity principle of ADR-0100.

---

# 9. Provenance

Plugin provenance becomes a first-class architectural concern.

Registry Objects shall preserve origin information describing:

```text
Distribution

Plugin Identity

Plugin Version
```

from which they originated.

Loss of plugin origin information is architecturally invalid.

Enforcement semantics for this requirement remain a future provenance, trust and integrity concern.

---

# 10. Manifest Hydration

Plugin metadata may be hydrated into runtime structures.

Examples include:

```text
Capabilities

Resources

Exposure Declarations

Publisher Information

Operational Metadata
```

Hydration mechanisms may vary.

Hydrated information remains derived from Manifest authority.

---

# 11. Namespace Relationship

This ADR adopts the existing namespace-family model.

Examples include:

```text
stdlib

plugins

workspace

scena
```

Namespace membership does not define Plugin Identity.

Namespace remains a separate concern.

A Plugin Manifest that does not declare a namespace fails admissibility.

Namespace authority and sub-namespace semantics are deferred to governance.

---

# 12. Deployment Model

## 12.1 Atomic Admission

Plugin admission shall be atomic.

Architecturally:

```text
Admitted

or

Not Admitted
```

Partial admission is not considered a valid architecture state.

---

## 12.2 Registration Consistency

A Plugin's registrations shall enter the registry as a coherent set.

Partial registration states are considered admission failures.

---

## 12.3 Admission Mechanics

Admission mechanics remain owned by future resolution and admission architecture.

Placement of admission machinery shall respect ADR-0097, under which the RegistryHub does not host registration.

---

# 13. Resolution & Fabrication

## 13.1 Resolution

Resolution attempts to obtain a valid Registry Object.

Resolution success is not guaranteed.

---

## 13.2 Architectural Position

This ADR does not mandate:

```text
Resolve

or

Fail
```

as the only outcomes.

Resolution behaviour shall be defined by future pipeline architecture.

---

## 13.3 Future Consideration

Future ADRs may formally define:

```text
Resolved

Fabricated

Deferred

Failed
```

as distinct resolution outcomes.

This ADR records no preference between them.

---

## 13.4 Constraint

Fabricated registry-object identities must not become architecturally indistinguishable from resolved identities.

Any future fabrication model must remain explicitly identifiable.

---

# 14. Alias Posture

Aliases remain a future concern.

This ADR neither adopts nor rejects aliasing.

Future ADRs may define:

```text
Registry Aliases

Plugin Aliases

Migration Aliases
```

if necessary.

---

# 15. Consequences

## Positive

Establishes:

```text
Plugin Identity

Version Ownership

Replay Stability

Provenance Foundations

Capability Ownership

Resource Ownership
```

Provides a clear architectural substrate for future ADRs.

---

## Negative

Introduces:

```text
Manifest Requirements

Identity Management

Version Management

Admission Requirements
```

and may require migration of existing registration flows.

---

## Neutral

Does not define:

```text
Capabilities

Resources

Selection

Query Language

Candidate Sets

Trust Evaluation
```

These remain future ADR concerns.

Web and editor plugin systems remain separate concerns.

This ADR establishes shared vocabulary only, with no shared runtime.

---

# 16. Rejected Alternatives

## RA-1

Plugin equals Provider.

Rejected.

Providers are registrations.

Plugins are distributions.

---

## RA-2

Plugin equals Registry Object.

Rejected.

Registry Objects derive from Plugin registrations.

---

## RA-3

Version is metadata only.

Rejected.

Version forms part of identity.

---

## RA-4

Partial Plugin admission.

Rejected.

Admission must be atomic.

---

## RA-5

Registry Objects define Plugin Identity.

Rejected.

Plugin Identity originates at Distribution level.

---

## RA-6

Deployment Unit is Identity.

Rejected.

Identity belongs to the Distribution artefact.

Deployment is an act upon it.

---

# 17. Open Questions

## OQ-1

Should Plugin become a first-class ADR-0100 identity category?

Deferred.

---

## OQ-2

Publisher identity model.

Deferred.

---

## OQ-3

Alias architecture.

Deferred.

---

## OQ-4

Manifest schema structure.

Deferred.

---

## OQ-5

Resolution fabrication policies.

Deferred to ADR-0104.

---

# 18. Outcome

Chorais adopts:

```text
Plugin
    ↓
Distribution
    ↓
Manifest
    ↓
Registrations
    ↓
Registry Objects
```

as the foundational plugin architecture model.

Plugin Identity originates at the Distribution layer.

Version forms part of identity.

Plugin provenance becomes an architectural fact.

Registry Objects inherit Plugin Identity and Version through registration.

This ADR establishes the identity substrate upon which future Plugin Architecture ADRs are built.

---

**Filed:** Plugin Architecture Programme (ADR-A — Plugin Distribution, Manifest & Identity), 2026-10-27; entered as Draft. Status Ratified — AD-ADR-0101-RATIFICATION-01, 2026-10-27. Ratified following draft review (PASS WITH AMENDMENTS; A-1…A-15 applied), amendment validation, and final validation (PASS); added to the architectural baseline. ADR-0102–ADR-0106 shall consume ADR-0101 as foundational guidance.
