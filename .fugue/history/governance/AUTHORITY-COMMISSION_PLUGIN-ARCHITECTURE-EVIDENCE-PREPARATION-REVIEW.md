# AUTHORITY COMMISSION — Plugin Architecture Evidence Preparation Review — Receipt & Recorded Effect

| Field | Value |
|---|---|
| Record type | Authority commission receipt (commission received verbatim; no disposition ID minted by authority) |
| Work unit | Plugin Architecture Evidence Preparation Review |
| Status | Commissioned (authority wording) → RECEIPT RECORDED (this record) |
| Authority | figurativelycthulhu (Tech Lead) |
| Commission date | 2026-10-22 |
| Receipt recorded | 2026-10-22 |
| Recorded by | Fugue Executor |
| Programme | ECOS-ecosystem-expansion (branch ECOS) |
| Tranche context | No active tranche — ECOS-D CLOSED 2026-10-22 (protected); commission is programme-level commissioned work |
| Successor context | Executes the successor posture recorded by AD-ECOS-D-CLOSE-REVIEW-01 §Successor Posture (Plugin-Architecture ADR designated vehicle for PG/DE/CA/FB gap registers and the U-C recommendation set). This commission prepares evidence for that ADR; it does NOT commission the ADR itself. |

---

## §1 — Commission Verbatim

The following is the authority commission as received 2026-10-22, reproduced verbatim (original spelling, line breaks, and punctuation preserved):

```
Authority Commission
Plugin Architecture Evidence Preparation Review
WORK UNIT

Plugin Architecture Evidence Preparation Review

Status:
Commissioned

Purpose:

Prepare the evidential foundation for a future
Plugin Architecture ADR.

The objective is not to design the plugin
architecture.

The objective is to discover, classify,
and formalise the plugin architecture
already present or implied within:

- ECOS-D outputs
- current Chorais codebase
- delegated-provider substrate
- registry architecture
- dependency architecture
- capability architecture

Core Question
What must a first-class Chorais plugin
declare, advertise, prove, consume,
and expose in order to participate
within the ecosystem substrate?

Area 1 - Plugin Identity

Determine:

What is a plugin?
What identifies a plugin?
Can plugin identity be stable?

How does plugin identity relate to:
Provider
Registry Entry
Capability
Dependency
Tool
Extension
Package

Expected outputs:
Identity candidates
Identity relationships
Identity boundaries
Identity conflicts

Area 2 - Plugin Contract Surface

What information must a plugin expose
before the platform can reason about it?

Possible categories:

Plugin Id
Display Name
Version
Publisher
Capabilities
Dependencies
Resources
Trust Posture
Lifecycle Hooks
Configuration
Registration Metadata

Evidence only.

No design yet.

Area 3 - Capability Advertisement

This is one of the most important areas.

Review:

required_tool_capabilities
existing capability systems
registry capability surfaces
provider capability surfaces

Questions:

What are capabilities currently?
How are they advertised?
Can plugins advertise capabilities?
Can capability expressions become plugin dependency expressions?
Can capability operators participate in plugin selection?

ie Could capability operators drive dependency resolution?

which I think deserves explicit analysis.

For example:

Requires:
vector-storage

instead of

Requires:
qdrant-client

The ADR eventually needs to know if that is:

Useful
Implementable
Architecturally sound

Area 4 - Dependency Advertisement

Identify every dependency class you can.

Potential classes:

Python package
For other runtimes this will be whatever runtime or build time unit avaialbel (Dependent upon core runtime implmentation language) SUch as
- Java jars
- Dotnet assemblies
- Golang packages or compiled outputs, etc

Plugin dependency
Runtime dependency
Capability dependency
Configuration dependency
Service dependency
Infrastructure dependency
Version dependency

Questions:

Which are already present?
Which are implied?
Which are missing?

Area 5 - Provenance

Review:
ECOS-D:7 findings
C-2 findings
Provider-path provenance
Delegated-provider substrate

Questions:

What provenance metadata should a plugin carry?
What provenance metadata should results carry?
What provenance survives plugin boundaries?
Where are current asymmetries?

Area 6 - Security & Trust

This is a big one.

Questions:

How does the platform trust a plugin?
How does the platform distrust a plugin?
What is local trust?
What is publisher trust?
What is runtime trust?
What is execution trust?
What is capability trust?
What is distributed trust?
Can or should trust be layered?

Then explicitly ask Zed to identify potential future metadata.

Examples:

Publisher
Maintainer
Signature
Hash
Source
Trust Class
Execution Class

Evidence only.

No threat-model invention.

Area 7 - Integrity / Non-Tamper

Create a dedicated section.

Questions:

Can plugins be hashed?
Can plugins be signed?
Can manifests be signed?
Can capability contracts be signed?
Can registry advertisements be signed?


And importantly:

Are hashes and signatures the only integrity models?

Or do existing Chorais patterns suggest alternatives?


Area 8 - Governance Profiles

This is a very Chorais-specific area.

Examine:

Governance carriage
CR-08 patterns
ExecutionContext
Policy surfaces
Approval boundaries


Questions:

Can plugins declare governance requirements?
Can plugins declare governance profiles?
Can governance influence plugin selection?
Can governance influence availability?
Can plugins be executed under a the specific user profile and permissions of the perent caller?
Can admissibility and admission concepts in the EPA-B design handle this

Area 9 - Configuration & Resources

This is probably where future cloud integrations will live.

For every plugin ask:

What resources must exist?
What resources may exist?
What resources are optional?
What resources are forbidden?


Examples:

Filesystem
API endpoint
RabbitMQ
AWS
Azure
Website
Database
Qdrant
OpenSearch
Memory Store
ChatGPT API
Claude API

Potential metadata:

Required Resources
Optional Resources
Resource Classes
External Endpoints

Area 10 - Exposure Model

One of the most valuable areas.

Questions:

Can this plugin be invoked directly?
Can this plugin be called through Sutarti?
Can this plugin be exposed via Chorais API?
Can this plugin be exposed to external callers?
Can it call other plugins?


That may ultimately become one of the most important sections of the future ADR.

Deliverables

D1
Plugin Identity Review

D2
Plugin Contract Surface Review

D3
Capability Advertisement Review

D4
Dependency Advertisement Review

D5
Provenance Review

D6
Security & Trust Review

D7
Integrity Review

D8
Governance Profile Review

D9
Configuration & Resource Review

D10
Exposure Model Review

D11
Plugin Architecture Evidence Matrix

D12
ADR Readiness Assessment


Important:

Do not design the architecture.
Do not write the ADR.
Do not optimise.
Do not invent.
Observe the codebase.
Observe ECOS-D.
Observe existing substrate behaviour.
Describe what actually exists, what is implied, and what remains unknown.
```

---

## §2 — Recorded Effect

This record effects the following and nothing else:

1. **Receipt.** The commission above is recorded as received and accepted for execution on 2026-10-22.
2. **Placement.** Deliverables D1–D12 will be produced at `.fugue/history/ECOS-ecosystem-expansion/PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION/` as `D1-PLUGIN-IDENTITY-REVIEW.md` … `D12-ADR-READINESS-ASSESSMENT.md`, plus a commission record/index (`00-COMMISSION-RECORD.md`). Rationale: no active tranche exists (ECOS-D closed 2026-10-22 and protected); the commission is a programme-level commissioned work unit, consistent with the existing programme-level record style (cf. `SINGLE-RESOLUTION-INTERPRETIVE-OBSERVATION.md` naming style).
3. **Method.** Evidence-only classification per item: **Present** (observed with `path + locator`), **Implied** (derivable from recorded evidence, inference labelled), **Missing** (absence established by search), **Unknown** (not searchable/not determinable). No design, no ADR text, no optimisation, no invention.
4. **Boundaries.** The commission's closing instruction ("Do not design the architecture. Do not write the ADR. Do not optimise. Do not invent. Observe the codebase. Observe ECOS-D. Observe existing substrate behaviour. Describe what actually exists, what is implied, and what remains unknown.") is adopted as binding on all D1–D12 artefacts.
5. **Non-effects.** No code changes; no ADR/design/architecture writes (protected areas untouched); no ECOS-A/B/C/D record modification; no XM8 manifest/ledger changes; no capability promotion; no ADR commissioning.

## §3 — Identifier Note (surfaced, unresolved)

- The authority commission carries **no disposition ID** (no "AD-" identifier was minted). This receipt uses a descriptive filename per governance-filing convention for un-IDed authority records. No AD- identifier has been invented.
- The commission assigns **no FM-M2 identifier**. The work unit is identified by its descriptive title. This identifier gap is surfaced to authority; a designation may be minted later if desired.
- The commission references "**the EPA-B design**" (Area 8). No artefact named "EPA-B" exists anywhere in the repository or programme record (word-boundary search `\bEPA`: zero matches). The nearest genuine artefact is **EBA-P — Engine Boundary Architecture and Protocol (ADR-0093**, `docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md`), which carries the host/boundary/engine ownership model, registry admission, and admissibility language. D8 records this as an explicit interpretive observation and analyses admissibility against ADR-0093 EBA-P while flagging the naming discrepancy for authority confirmation. It has not been silently treated as identical.

**Authority confirmation (2026-10-22, received during execution):** figurativelycthulhu — *"EPA-B was a typo - yes consider EBA-P as the definitive meaning."* The referent of Area 8's "the EPA-B design" is therefore **EBA-P (ADR-0093: Engine Boundary Architecture and Protocol)**, definitively. The interpretive observation is closed; D8 analyses admissibility and admission against ADR-0093 EBA-P as the confirmed referent.

## §4 — Deliverable Contract

| ID | Deliverable | Commission area |
|---|---|---|
| D1 | Plugin Identity Review | Area 1 |
| D2 | Plugin Contract Surface Review | Area 2 |
| D3 | Capability Advertisement Review | Area 3 (incl. the capability-operator analysis: Useful / Implementable / Architecturally sound) |
| D4 | Dependency Advertisement Review | Area 4 |
| D5 | Provenance Review | Area 5 |
| D6 | Security & Trust Review | Area 6 |
| D7 | Integrity Review | Area 7 (dedicated integrity/non-tamper section) |
| D8 | Governance Profile Review | Area 8 (incl. EPA-B naming observation; EBA-P/ADR-0093 admissibility analysis) |
| D9 | Configuration & Resource Review | Area 9 |
| D10 | Exposure Model Review | Area 10 |
| D11 | Plugin Architecture Evidence Matrix | Consolidation of D1–D10 |
| D12 | ADR Readiness Assessment | Consolidation; states what the ADR can be drafted from today vs what requires authority decisions vs genuine UNKNOWNs |

**Status at receipt:** Commissioned — execution beginning 2026-10-22.