# ECOS-E:8A — Reference Memory Provider Foundation (Commission)

DIRECTIVE ID:
ECOS-E:8A

Title:
Reference Memory Provider Foundation

Status:
COMMISSIONED

Classification:
Validation
Foundation
Reference Provider Assessment

Authority:
figurativelycthulhu

Consumers:
ECOS-E:8B
ECOS-E:8C
ECOS-E:8D
ECOS-E:8E
ECOS-E:9
ECOS-E:10

Origin:
ECOS-E:4
ECOS-E:5
ECOS-E:7
FC-001
FC-003A
FC-003B
FC-004
FC-004B

## Context

ECOS-E:7 validated that the accepted platform can consume the Memory Provider Object Model v1 without architectural modification.

FC-003A established that configuration consumption gaps were wiring concerns rather than baseline deficiencies.

FC-003B implemented and validated the complete provider configuration consumption pathway.

FC-004 established configuration governance.

FC-004B implemented documentation, governance standards, provider templates, engine templates, onboarding standards, and validation matrices.

The platform therefore now possesses:

Memory Object Model v1

Configuration Ownership

Configuration Consumption

Configuration Governance

Documentation Standards

Provider Templates

Engine Templates

Validation Standards


The burden of ECOS-E:8A is no longer architectural discovery.

The burden is validating that real memory providers successfully realise the accepted memory model.

## Primary Question

Can reference memory
provider implementations
successfully realise the
accepted Memory Object Model
while honouring the accepted
configuration, governance,
documentation, and validation
frameworks?

## Consumed Inputs

Mandatory

Memory Provider Object Model v1

ECOS-E:4 Findings

ECOS-E:5 Findings

ECOS-E:7 Findings

FC-001

FC-003A

FC-003B

FC-004

FC-004B

Provider Configuration Reference

Provider Configuration Blueprint

Engine Configuration Blueprint

Family Onboarding Template

CED-15

CED-17

AE-7

## Reference Provider Set

The following providers shall be assessed as the minimum validation substrate.

### P-1

SQLite Memory Provider

Purpose:

Local

Durable

Single-node

File-backed

### P-2

Redis Memory Provider

Purpose:

Remote

Hot

Shared

Network-backed


Runtime target:

localhost:6379


Authority notes:

Runtime instance exists.

Real connectivity testing
is authorised.

### P-3

Qdrant Memory Provider

Purpose:

Vector

Embedding-aware

Similarity-oriented

Collection-backed


Runtime target:

localhost:6333


Authority notes:

Runtime instance exists.

Real connectivity testing
is authorised.

## Runtime Testing Authority

Authority explicitly authorises:

pip packages

python dependencies

provider SDKs

Redis client libraries

Qdrant client libraries

supporting test utilities


where required to execute provider validation.

The burden is validation only.

Permanent runtime architecture changes are not authorised under E:8A.

## Assessment Areas

### A-1

Provider Registration

Questions:

Can providers register?

Can providers expose
required configuration?

Can providers expose
optional configuration?

Do providers satisfy
FC-004 governance?

### A-2

Admission

Questions:

Are required values validated?

Are malformed declarations rejected?

Are undeclared values warned?

Are admission surfaces observable?

### A-3

Configuration Consumption

Questions:

Do configuration values
reach the provider?

Are values consumed?

Do consumed values alter
provider behaviour?

Can consumption be demonstrated?

### A-4

Provider Execution

Questions:

Can providers read?

Can providers write?

Can providers mutate?

Can providers retrieve?

Can providers persist?

### A-5

Observation

Questions:

Are provenance surfaces visible?

Are admission outcomes visible?

Are runtime outcomes visible?

Are secret values protected?

### A-6

Object Model Coverage

Questions:

Identity

Spaces

Persistence

Mutation

Retrieval

Lifecycle

Composition


Which Memory Provider Object Model concepts are demonstrated by each provider?

## Explicit Non-Scope

These concerns belong to successor stages.

Not authorised:

Memory Segmentation

Execution Isolation

Shared Lanes

Global Memory

Namespace Design


Consumer:

ECOS-E:8B


Not authorised:

Memory Composition

Cross-Space Sharing

Inheritance Models


Consumer:

ECOS-E:8C


Not authorised:

Hibernate

Retention

Eviction

Cold Storage

Memory Reclamation


Consumer:

ECOS-E:8D


Not authorised:

Operational TTL Semantics

Recovery Semantics

Runtime Behaviour Studies


Consumer:

ECOS-E:8E

## Provider Blueprint Requirement

Each validated provider must receive a completed:

Provider Configuration Blueprint


using the FC-004B template.

Minimum required outputs:

SQLite Blueprint

Redis Blueprint

Qdrant Blueprint

## Provider Validation Matrix

### Registration

| ID | Requirement |
|---|---|
| REG-1 | Registration succeeds |
| REG-2 | Provider identity valid |
| REG-3 | Requirements exposed |
| REG-4 | Optional values exposed |
| REG-5 | Governance metadata visible |

### Admission

| ID | Requirement |
|---|---|
| ADM-1 | Required values enforced |
| ADM-2 | Missing required rejects |
| ADM-3 | Malformed declarations reject |
| ADM-4 | Unknown values warn |
| ADM-5 | Admission outcome observable |

### Consumption

| ID | Requirement |
|---|---|
| CON-1 | Configuration reaches provider |
| CON-2 | Consumed key demonstrated |
| CON-3 | Behavioural change demonstrated |
| CON-4 | Provenance visible |
| CON-5 | Consumed-or-disclosed honoured |

### Execution

| ID | Requirement |
|---|---|
| EXE-1 | Write validated |
| EXE-2 | Read validated |
| EXE-3 | Retrieval validated |
| EXE-4 | Persistence validated |
| EXE-5 | Mutation validated |

### Documentation

| ID | Requirement |
|---|---|
| DOC-1 | Blueprint completed |
| DOC-2 | Consumed keys documented |
| DOC-3 | Ignored keys documented |
| DOC-4 | Defaults documented |
| DOC-5 | Validation evidence recorded |

## Provider Blueprint Checklist

The following checklist must be completed for each provider.

### SQLite

□ Blueprint completed
□ Admission demonstrated
□ Consumed key demonstrated
□ Persistence demonstrated
□ Retrieval demonstrated
□ Provenance demonstrated
□ Documentation aligned

### Redis

□ Blueprint completed
□ Real localhost connectivity confirmed
□ Admission demonstrated
□ Consumed key demonstrated
□ Shared-state behaviour documented
□ Provenance demonstrated
□ Documentation aligned

### Qdrant

□ Blueprint completed
□ Real localhost connectivity confirmed
□ Admission demonstrated
□ Consumed key demonstrated
□ Collection operations demonstrated
□ Retrieval demonstrated
□ Provenance demonstrated
□ Documentation aligned

## Required Deliverables

Reference Memory Provider
Validation Report

Reference Memory
Provider Matrix

SQLite Blueprint

Redis Blueprint

Qdrant Blueprint

Provider Comparison Matrix

Object Model Coverage Report

## Success Criteria

E:8A is successful when:

SQLite validated

AND

Redis validated

AND

Qdrant validated


and:

All providers operate through:

Registration

Admission

Configuration Consumption

Execution

Observation


and:

Provider blueprints
exist for all validated
providers.


and:

No architectural
modifications were
required.

## Closure Question

Can reference memory
provider implementations
successfully realise the
accepted Memory Provider
Object Model and its
configuration-governance
frameworks?

## Authority Intent

E:8A is the provider
foundation stage of
the Memory Validation
Programme.

It does not determine:

Memory Isolation

Memory Sharing

Global Memory

Namespaces

Lifecycle Semantics

Operational Topology


Those concerns belong to:

E:8B

E:8C

E:8D

E:8E


respectively.

The objective of E:8A is simple:

Prove that real memory
providers can implement
the accepted model.


using:

SQLite

Redis

Qdrant


as reference validation substrates.

---

## ECOS-E:8A Addendum A1
Reference Provider Test Commands

ECOS-E:8A-A1

Reference Provider
Execution Commands

### SQLite Validation

Environment assumptions:

No external services required.


Validation targets:

Registration

Admission

Configuration

Persistence

Retrieval

Mutation


Expected execution patterns:

```
pytest tests/unit -k sqlite
pytest tests/unit/test_memory*
pytest tests/unit -k ecose8a
```


Additional validation:

Create

Persist

Reload

Retrieve

Mutate

Observe


using a physical on-disk database.

### Redis Validation

Environment target:

localhost:6379


Connectivity verification:

```
redis-cli -h localhost -p 6379 ping
```


Expected response:

PONG


Python validation dependency:

```
pip install redis
```


Validation categories:

Registration

Admission

Connectivity

Write

Read

Persistence

Configuration Consumption


Mandatory behavioural validation:

Write item

Retrieve item

Mutate item

Observe provenance

Restart connection

Confirm persistence semantics

### Qdrant Validation

Environment target:

localhost:6333


Connectivity verification:

```
curl http://localhost:6333/collections
```


Python dependency:

```
pip install qdrant-client
```


Validation categories:

Registration

Admission

Collection Creation

Vector Write

Vector Retrieval

Configuration Consumption


Mandatory behavioural validation:

Create collection

Insert vectors

Search vectors

Observe retrieval behaviour

Observe provenance

---

## ECOS-E:8A Addendum A2
Python Test Fixture Authority

ECOS-E:8A-A2

Validation Fixture Authority


Authority explicitly authorises creation of:

tests/results/ECOS/ECOS-E/fixtures


and:

tests/results/ECOS/ECOS-E/providers


validation assets.

Permitted fixture types:

SQLite databases

Redis datasets

Qdrant collections

Synthetic embeddings

Retrieval corpora

Repeatable benchmark data


Requirements:

Deterministic

Self-contained

Disposable

Re-runnable


The fixture corpus becomes an official validation substrate for:

E:8A

E:8B

E:8C

E:8D

E:8E


where applicable.

---

## ECOS-E:8A Addendum A3
Reference Provider Comparison Matrix

ECOS-E:8A-A3

Reference Provider
Comparison Matrix

| Capability | SQLite | Redis | Qdrant |
|---|---|---|---|
| Local Execution | ✓ | Optional | Optional |
| Remote Execution | ✗ | ✓ | ✓ |
| Durable Storage | ✓ | Configurable | ✓ |
| Hot Memory | Limited | ✓ | ✓ |
| Structured Records | ✓ | ✓ | Limited |
| Vector Retrieval | ✗ | Optional | ✓ |
| Similarity Search | ✗ | Optional | ✓ |
| Replay Support | TBD | TBD | TBD |
| Mutation Support | TBD | TBD | TBD |
| Provenance Visibility | TBD | TBD | TBD |
| Admission Validation | TBD | TBD | TBD |
| Configuration Consumption | TBD | TBD | TBD |
| FC‑004 Governance | TBD | TBD | TBD |
| Blueprint Produced | TBD | TBD | TBD |

Completion of E:8A replaces every:

TBD


with evidence-backed results.

---

## ECOS-E:8A Addendum A4
Provider Blueprint Completion Checklist

### SQLite

□ Registration validated

□ Admission validated

□ Required values tested

□ Rejection path tested

□ Configuration consumption proven

□ Persistence proven

□ Retrieval proven

□ Mutation proven

□ Provenance proven

□ Blueprint completed

□ Comparison matrix completed

### Redis

□ localhost:6379 reachable

□ Registration validated

□ Admission validated

□ Required values tested

□ Rejection path tested

□ Configuration consumption proven

□ Write/read operations proven

□ Persistence semantics documented

□ Provenance proven

□ Blueprint completed

□ Comparison matrix completed

### Qdrant

□ localhost:6333 reachable

□ Registration validated

□ Admission validated

□ Required values tested

□ Rejection path tested

□ Configuration consumption proven

□ Collection lifecycle validated

□ Vector retrieval validated

□ Provenance proven

□ Blueprint completed

□ Comparison matrix completed

---

## ECOS-E:8A Addendum A5
Exit Criteria

E:8A cannot close until:

SQLite
✓ Validated

Redis
✓ Validated

Qdrant
✓ Validated


and:

Three provider blueprints
completed


and:

Comparison matrix
fully populated


and:

At least one consumed
configuration key demonstrated
per provider


and:

Admission rejection path
demonstrated per provider


and:

Real localhost Redis
validation completed


and:

Real localhost Qdrant
validation completed


and:

No Memory Object Model
violations identified


without escalation.
