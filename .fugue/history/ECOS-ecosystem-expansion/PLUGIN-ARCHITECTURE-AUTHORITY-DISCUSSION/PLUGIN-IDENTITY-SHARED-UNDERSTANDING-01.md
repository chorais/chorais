# PLUGIN-IDENTITY-SHARED-UNDERSTANDING-01

Status: Shared Understanding Reached
 Discussion Area: Topic 1 - Plugin Identity
 Participants: Authority Discussion Session
 Purpose: Establish a shared architectural understanding prior to ADR commissioning and prior to codebase-alignment review.

## 1. Scope

This artefact captures the shared understanding derived during Topic 1 discussions.

It is:

Pre-ADR
Non-ratified
Authority-discussion output


It is intended to become an evidential input to:

- Codebase-alignment review
- ADR commissioning
- Plugin Architecture ADR drafting


It is not ADR text.
It is not a ratification act.

## 2. Core Determination
### 2.1 Plugin Definition

A plugin is understood as:

A deployable distribution unit.


A plugin is not:

A capability
A provider
An endpoint
A registry object
A deployment instance


A plugin contributes those things but is not identical to them.

## 3. Plugin Distribution Model

Current shared understanding:

Plugin Distribution
        ↓
Plugin Manifest
        ↓
Registrations
        ↓
Registry Objects


Examples of contributed registry objects may include:

Providers
Endpoints
Databases
Interpolators
Personas
Clusters
Tools
Other future registry objects


A single plugin distribution may contribute multiple registry objects across multiple registry categories.

## 4. Manifest Role

The manifest is the authoritative declaration of the plugin distribution.

The manifest is expected to define:

- Identity
- Version
- Namespace
- Registrations
- Dependencies
- Resources
- Configuration
- Metadata


The manifest acts as the authoritative admission artefact.

5. Registry Object Independence

Registry objects remain independently addressable.

Registry objects remain independently searchable.

Registry objects remain independently discoverable.

The plugin architecture does not introduce an additional runtime lookup layer.

Instead:

Plugin
    ↓
Contributes
    ↓
Registry Objects


and the RegistryHub continues to operate upon the resulting registry objects.

6. Plugin Admissibility

Shared understanding:

Plugin deployment is atomic.


Therefore:

All registrations admitted

OR

No registrations admitted


Partial deployment is considered undesirable.

The plugin functions as a deployment transaction boundary.

7. Plugin Metadata Hydration

Plugin-level metadata should be hydrated into admitted registry objects.

Purpose:

- Audit
- Trust
- Provenance
- Plugin-origin tracing
- Global deactivation
- Lifecycle inspection


This allows registry objects to carry sufficient origin information even after admission.

Current leaning:

Manifest used as authoritative
bootstrap artefact.

Hydrated metadata used for
runtime and audit purposes.

8. Plugin Identity

Plugin identity is understood as:

Distribution Identity

not:

Provider Identity
Registry Object Identity
Capability Identity


A plugin distribution owns a collection of registrations.
The registrations do not define the plugin identity.
The plugin identity survives changes to registrations.

Example:

Removing an endpoint
does not remove
the plugin.

9. Versioning
### 9.1 Version Is Identity

Shared understanding:
Version is part of identity.


Version is not merely metadata.

Example:

example.chorais.qdrant@2.0

is considered a fully-qualified plugin identity.

### 9.2 Latest Resolution

References such as:

example.chorais.qdrant

or

example.chorais.qdrant@latest


are shorthand references only.

These must resolve to a concrete version before execution.

Example:

example.chorais.qdrant

↓

example.chorais.qdrant@2.0

9.3 Freeze Behaviour

After resolution:

Resolved Version
        ↓
IR
        ↓
Trace
        ↓
Replay


The resolved version is frozen.

Future deployments do not alter existing traces.

Example:

example.chorais.qdrant@2.0


must remain:

example.chorais.qdrant@2.0


across replay and restart even if:

example.chorais.qdrant@3.0


later becomes available.

## 9.4 Relationship between plugin versions and registy objects

The version of a plugin registry shall be considered the defacto version of all registered objects created under that plugin

Example:

example.chorais.qdrant@2.0

contains three registrations
qdrant-db - a database
qdrant-embeddings - a provider
qdrant-admin - an endpoint descriptor

Each of these would be addressable through the RegistryHub via the following:

example.chorais.qdrant.qdrant-db@2.0
example.chorais.qdrant.qdrant-embeddings@2.0
example.chorais.qdrant.qdrant-admin@2.0

As such for any object loaded via the plugin system, the Registry Object Identity for those objects consists of:
Plugin Identity
+
Registration Identity
+
Inherited Plugin Version

This does not affect versioning of other namespace families such as 'stdlib','workspace' etc

## 9.5 Plugin version as Deployment Version
The plugin version constitutes the authoritative deployment version.

Plugin-contributed registry objects do not carry independent deployment
versions separate from the parent plugin distribution.

10. Namespace Model
10.1 Namespace Requirement

Every plugin distribution must deploy into a namespace.

Missing namespace:

Admissibility Failure

10.2 Namespace Families

Current leaning:

stdlib

plugins

workspace


remain namespace families.

Plugin distributions belong within:

plugins


unless otherwise governed by the platform.

10.3 Plugin Namespace

Example:

example.chorais.qdrant


represents a plugin distribution identity.

Namespace and plugin identity are related but are not the same concept.

11. Namespace Authority

Shared understanding:

Namespace authority is distinct from plugin identity.

Example:

example.chorais


may represent an authority domain.

While:

example.chorais.qdrant


represents a plugin distribution.

11.1 Future Governance

Namespace governance is recognised as a future concern.

Expected future concerns include:

Ownership

Delegation

Signing

Trust

Certification

Inheritance

Authority Chains


Current understanding is that these concerns should primarily be addressed through future GOV work rather than fully solved by the Plugin ADR.

11.2 Sub-Namespaces

Current leaning:

A namespace owner may declare sub-namespaces.

Examples:

example.chorais.storage

example.chorais.providers

example.chorais.personas


These may exist as organisational subdivisions.

Whether deeper namespace governance is later applied remains a GOV concern.

12. Plugin-Origin Provenance

Shared understanding:

Plugin-of-origin is not merely convenience metadata.

It is considered an architectural fact.

The platform should be capable of determining:

Which plugin distribution
caused a registry object
to exist.


and

Which plugin distribution
participated in execution.

12.1 Audit Requirement

Historical investigation should be able to answer:

Who ran this?

What executed?

Which plugin distribution participated?

Which plugin version participated?


with sufficient fidelity for replay, audit and investigation.

13. Alias Support

Discussion identified a likely future need for compatibility aliases.

Illustrative example:

providers:
  qdrant_vectors:
    aliases:
      - qdrant_embeddings


No architectural position is adopted at this stage.

The concept remains a future ADR consideration.

14. Rejected Positions

The discussion implicitly rejects the following positions.

R1
Plugin
=
Provider


Rejected.

R2
Plugin
=
Registry Object


Rejected.

R3
Version
=
Metadata Only


Rejected.

R4
Deployment Unit
=
Identity


Current leaning rejects this position.

Deployment concerns appear separate from identity concerns.

R5
Partial Plugin Deployment


Rejected.

15. Open Questions

The following remain intentionally unresolved.

OQ-1

Should Plugin become:

ADR-0100 Category Extension

or

a dedicated successor ADR
(e.g. ADR-0101)?


Current leaning:

Dedicated successor ADR may be justified
given scope and blast radius.

OQ-2

Namespace Authority Model:

Ownership

Delegation

Inheritance

Trust Propagation

Certification Chains


remain future GOV concerns.

OQ-3

Exact plugin-origin propagation behaviour within provenance chains.

Topic 4 is expected to revisit this.

16. Outcome

Shared understanding reached.

Current assessment:

Plugin
=
Deployable Distribution Unit

Manifest
=
Authoritative Admission Artefact

Version
=
Part Of Identity

Registry Objects
=
Independent Runtime Objects

Plugin-Origin
=
Architectural Fact

Namespace Governance
=
Future GOV Concern


Status: COMPLETE
 Ready for: Topic 2 - Capability Vocabulary & Dependencies
