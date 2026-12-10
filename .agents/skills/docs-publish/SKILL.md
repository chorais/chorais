---
name: docs-publish
description: Prepare validated documentation for publication.
---

# DOCS-PUBLISH-SKILL-01
# Documentation Publication Skill

## Skill Name

docs-publish

## Status

Canonical

## Purpose

Prepare validated documentation for publication.

This skill transforms:

```text
Generated Documentation
```

into:

```text
A Publishable Documentation Release
```

The purpose of this skill is not to generate content.

The purpose of this skill is to establish a controlled publication artifact.

---

# Principle

Publication is a release activity.

Not a content creation activity.

---

# Core Philosophy

The documentation lifecycle is:

```text
Discover
        ↓

Graph
        ↓

Generate
        ↓

Validate
        ↓

Publish
```

This skill owns only:

```text
Publish
```

---

# Responsibilities

The skill shall:

```text
Verify

Package

Index

Version

Manifest

Publish
```

documentation.

---

# The Skill Shall Not

```text
Discover

Interpret

Generate

Rewrite

Validate
```

documentation.

All content creation must already be complete.

---

# Inputs

---

## Generated Documentation

```text
website/<project>/generated/
```

---

## Validation Outputs

```text
graph-validation-report.md

truthfulness-report.md

validation-summary.md
```

---

## Generation Manifest

```text
generation-manifest.json
```

---

# Required Contract Reading

Read:

```text
website-contract.md

website-areas-contract.md

generation-contract.md
```

---

# Required Principles

Read:

```text
documentation-truthfulness.md

projection-not-authority.md
```

---

# Publication Preconditions

Publication may proceed only when:

```text
Generation Complete

Validation Complete

Manifest Present
```

---

# Publication Blockers

Publication must stop when:

```text
BLOCKING Issues > 0

CRITICAL Issues > 0
```

in validation outputs.

---

# Publication Pipeline

```text
Publication Candidate
        ↓

Preflight Validation
        ↓

Manifest Creation
        ↓

Navigation Assembly
        ↓

Index Assembly
        ↓

Publication Package
        ↓

Release Report
```
---

Publication must not include:

```text
Candidate Concepts

Candidate Patterns

Candidate Journeys

Candidate Stories
```

unless promoted through authoritative project sources.

---

# Phase 1
# Publication Candidate Review

Verify existence of:

```text
generated/

concepts/

patterns/

journeys/

stories/

reference/

navigation/
```

---

# Missing Content

Missing mandatory content results in:

```text
BLOCKING
```

severity.

---

# Phase 2
# Manifest Verification

Validate:

```text
generation-manifest.json
```

exists and is complete.

---

# Required Fields

```json
{
  "project": "",
  "generated_by": "",
  "generated_at": "",
  "graph_revision": ""
}
```

---

# Phase 3
# Navigation Assembly

Generate publication navigation.

Inputs:

```text
navigation-model.json
```

---

# Navigation Rules

Navigation should prioritise:

```text
Audience
        ↓

Concept
        ↓

Journey
        ↓

Story
        ↓

Reference
```

---

# Publication Navigation Outputs

Generate:

```text
site-navigation.json

site-navigation.md
```

---

# Phase 4
# Index Generation

Generate:

```text
site-index.md
```

---

# Contents

The index should list:

```text
Concepts

Patterns

Journeys

Stories

References
```

with relationship summaries.

---

# Phase 5
# Audience Landing Pages

Generate:

```text
Audience Indexes
```

for:

```text
Individual

Researcher

Engineer

Architect

Team Lead

Executive

Governance

AI Builder

Integrator
```

---

# Purpose

Allow users to enter the graph from an audience perspective.

---

# Phase 6
# Publication Metadata

Create:

```text
publication-manifest.json
```

---

# Required Fields

```json
{
  "project": "",
  "publication_timestamp": "",
  "generator": "docs-publish",
  "content_graph_revision": "",
  "generation_manifest_revision": "",
  "validation_revision": ""
}
```

---

# Phase 7
# Coverage Reporting

Generate:

```text
publication-summary.md
```

containing:

```text
Concept Count

Pattern Count

Journey Count

Story Count

Reference Count

Audience Coverage

Relationship Density
```

---

# Phase 8
# Release Notes

Generate:

```text
release-notes.md
```

---

# Contents

Summarise:

```text
Added Concepts

Added Journeys

Added Patterns

Retired Content

Coverage Changes
```

---

# Publication Outputs

All publication outputs belong beneath:

```text
website/<project>/generated/publication/
```

---

# Required Outputs

```text
publication-manifest.json

publication-summary.md

site-index.md

site-navigation.md

site-navigation.json

release-notes.md
```

---

# Publication States

Every publication candidate shall be categorised as:

---

## Draft

Generated but not validated.

---

## Validated

Successfully passed validation.

---

## Publishable

Ready for publication.

---

## Published

Released.

---

# Publication Report

Generate:

```text
publication-report.md
```

containing:

```text
Inputs

Outputs

Validation Status

Publication Status

Recommendations
```

---

# Traceability Requirements

Every publication must be traceable to:

```text
Design Concerns

Discovery Artifacts

Content Graph

Generation Manifest

Validation Reports
```

---

# Publication Integrity

The website published must be reproducible from:

```text
Design Concerns

Content Graph

Generated Documentation
```

alone.

---

# Behaviour Rules

The skill may:

```text
Assemble

Package

Index

Summarise

Version
```

---

# The Skill Must Not

```text
Regenerate Documentation

Modify Content

Rewrite Concepts

Repair Validation Failures
```

---

# Failure Conditions

Publication fails when:

```text
Missing Manifest

Missing Validation Reports

Critical Validation Failures

Missing Navigation

Missing Audience Coverage
```

exist.

---

# Success Criterion

Publication succeeds when:

```text
A complete website projection
exists which is:

Traceable

Reproducible

Validated

Navigable
```

and ready for deployment.

---

# Final Principle

The purpose of docs-publish is not to make documentation available.

The purpose of docs-publish is to create a trustworthy documentation release.

Generated content becomes documentation.

Published content becomes institutional knowledge.

Publication is therefore a governance activity, not a formatting activity.