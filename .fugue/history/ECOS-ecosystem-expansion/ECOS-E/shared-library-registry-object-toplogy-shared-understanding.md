# Shared Understanding
## Standard Library Registry Object Topology
Status:
Shared Understanding

Programme:
ECOS

Intended Consumers:
ECOS-E
ECOS-F
ECOS-G
ECOS-H
ECOS-I

Authority:
Programme Shared Understanding

Purpose:
Directory Topology

Discovery Topology

Registry Object Organisation

Distribution Topology

Not:
Architecture Ratification

Not:
Governance Policy

Not:
ADR

# Purpose

This document establishes the working topology for registry objects distributed as part of Chorais.

It defines:

How registry object families
are organised.

How discovery is expected
to occur.

How future families should
be introduced.


It does not define:

Capabilities

Traits

Contracts

Governance

Runtime Behaviour


Those remain concerns of other documents and future tranche work.

# Fundamental Principle

The topology described here is a:

Directory Convention

Discovery Convention

Organisation Convention


It is not intended to imply:

Runtime Registry Structure

Trust Level

Governance Posture

Execution Behaviour

# Registry Object Families

The following families are currently recognised.

standard_library
├── personas
├── clusters
├── ai
├── memory
├── databases
├── tools
├── mcp
├── pipes
├── pipe_chains
└── interpolators


The list above represents the currently recognised families.

It should not be interpreted as a closed or exhaustive set.

# Extension Principle

The standard library topology is intended to be extensible.

Future registry object families should generally adopt the pattern:

standard_library/<family>/<object>


rather than introducing alternate layouts.

Examples:

standard_library/ai/ollama

standard_library/memory/ephemeral

standard_library/pipes/json_transform

standard_library/interpolators/chord_variables


New families should extend the topology rather than fragment it.

# Registry Object Consistency Principle

The topology applies to all registry object families.

Examples include:

Providers

Personas

Clusters

Pipes

Pipe Chains

Interpolators


Future object families are expected to follow the same organisational approach unless explicit authority directs otherwise.

The objective is:

One Discovery Model

One Directory Model

Many Registry Object Types

# Provider Families

Provider families currently expected within the topology include:

AI

Memory

Database

Tool

MCP


These are provider families, not special architectural cases.

Provider families remain subject to:

Identity

Manifest

Capabilities

Traits

Admission

Resolution

Provenance


as defined elsewhere.

# Asset Families

The following are currently recognised as first-class asset families but are not provider families:

Personas

Clusters

Pipes

Pipe Chains

Interpolators


These remain registry objects.

They participate in discovery, provenance and governance.

They are not necessarily providers.

# Provider Layout Principle

Where practical, a registry object should occupy a dedicated directory.

Example:

standard_library/ai/ollama/

    provider.yaml

    implementation.py

    README.md


Equivalent examples may exist for:

personas

clusters

pipes

pipe_chains

interpolators


using family-appropriate files.

# Runtime Registry Independence

Directory topology and runtime registry topology are related but distinct concepts.

A directory family does not imply a dedicated runtime registry.

Likewise, a runtime registry category does not require a dedicated top-level directory.

The topology exists to support:

Discovery

Distribution

Human Navigation

Identity

Provenance

Governance

# Current Runtime Registry Model

The current RuntimeRegistryHub model includes categories such as:

providers
memory
safety
personas
clusters
pipes
pipe_chains
workspace
scenas
ingress
governors


These categories represent runtime organisation.

They should not be interpreted as a required one-to-one mapping with the standard library topology.

# Discovery Position

The following questions remain intentionally open:

Should provider families share
a common providers registry?

Should provider families gain
dedicated registries?

Should family selection be
metadata-driven?

Should family selection be
engine-driven?


These are discovery questions for future tranches.

This document intentionally does not decide them.

# Standard Library Principle

Registry objects distributed with Chorais should preferably be represented through:

Directory

Manifest

Identity

Capabilities

Traits

Provenance


rather than through hardcoded registration alone.

The standard library should participate in discovery wherever practical.

# Success Condition

This document is successful if a developer can answer:

Where should this registry object live?


before needing to answer:

How does this registry object work?


The topology should remain:

Consistent

Extensible

Predictable

Family-Agnostic


while supporting both known and future registry object families.
