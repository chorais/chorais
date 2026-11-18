# ECOS-E — Programme Direction Update: Post-E:9 Sequencing and E:10/E:11+ Realignment

PROGRAMME DIRECTION UPDATE

Authority:
figurativelycthulhu

Date:
2026-11-06

Status:
RECORDED — GUIDANCE ONLY. No authority act. Sequencing and tranche
planning guidance. Programme state unchanged; ECOS-E:9 remains awaiting
authority disposition.

## Verbatim guidance

ECOS-E Programme Direction Update

Authority Guidance

The Memory Programme has now completed the design and governance phase
through ECOS-E:9.

The following concerns are considered structurally complete:

| Concern | Title | Status |
|---|---|---|
| ECOS-E:8A | Reference Providers | ✓ Closed |
| ECOS-E:8B | Scope Segmentation | ✓ Closed |
| FC-005 | Execution / Provider Relationship | ✓ Closed |
| FC-006 | Memory Architecture | ✓ Closed |
| ECOS-E:8C | Topology | ✓ Closed |
| ECOS-E:8D | Lifecycle | ✓ Closed |
| ECOS-E:8E | Implementation Planning | ✓ Closed |
| ECOS-E:8EA | Boundary Ownership Audit | ✓ Closed |
| ECOS-E:9 | Capability Negotiation | ✓ Executed (awaiting authority disposition) |

The programme is now operating under:

| ADR | Title |
|---|---|
| ADR-0107 | Memory Layer Separation |
| ADR-0108 | Execution Memory Contract |
| ADR-0109 | Provider Memory Contract |
| ADR-0110 | Memory Boundary Layer |
| ADR-0111 | Identity Carriage Model |
| ADR-0112 | Memory Space Topology |
| ADR-0113 | Memory Lifecycle, Persistence & Recovery Model |

and pending disposition:

| ADR | Title |
|---|---|
| ADR-0114 | Memory Provider Capability Model |

ECOS-E:9 Direction

Authority's current interpretation of E:9:

Capability negotiation
is the final provider
governance concern.

The tranche has correctly determined:

Capabilities

≠

Semantics

and preserved the ownership boundaries established by:

ADR-0109
ADR-0110
ADR-0113

Specific findings likely to be accepted:

supports_delete
=
Optional Capability

delete
=
Optional Capability-Gated
Operation

Replay-Survivable
=
Derived Property

not

Provider Capability

and

capabilities()
remains the
source of truth

Registry
stores the
projection

Authority currently views ADR-0114 as justified and expects candidate
generation after E:9 disposition.

Revision To Programme Direction

The original tranche map treated:

ECOS-E:10

as:

Substrate Consumption &
Versioning / Evolution

with:

Implemented +
Demonstrated

↓

Operational Evidence

Authority interpretation is now clarified.

ECOS-E:10 is NOT an implementation tranche.

Revised ECOS-E:10 Intent

Classification
Governance
+
Operational Evidence
+
Evolution Control

not:

Implementation

Primary Purpose

Determine:

How capability claims
become trusted.

How substrate claims
become verified.

How providers evolve.

How capabilities evolve.

How capability evidence
is collected.

How capability maturity
is assessed.

How P-6 is disposed.

Candidate E:10 Outputs

Expected assessment areas include:

Capability Maturity

Capability Verification

Operational Evidence

Provider Evolution

Capability Deprecation

Substrate Consumption

Substrate Migration

P-6 Disposition

Questions of the form:

When can a capability
be claimed?

What evidence is required?

How is a claim verified?

When does a capability
become operationally valid?

What is the lifecycle
of capability evolution?

fit naturally within E:10.

Revised Post-E:10 Direction

Authority now views:

E:10

as the likely terminal governance tranche of the Memory Programme.

Upon successful completion of E:10, and subject to findings:

Architecture
✓

Topology
✓

Lifecycle
✓

Boundary Ownership
✓

Capability Model
✓

Operational Evidence
✓

Provider Evolution
✓

would all be governed.

E:11+ Realignment

Authority no longer views E:11 as another design tranche.

Instead:

E:11+

should be treated as:

Implementation Programme

unless E:10 uncovers a material design deficiency.

Expected E:11+ Scope

Likely concerns include:

Boundary Realisation

Identity Carriage Population

Replay Enablement

Capability Projection

Capability Negotiation Wiring

Namespace Enforcement

Delete Capability Support

Retention Enforcement

Execution Persistence

Provider Alignment

These are implementation activities rather than governance activities.

Planning Assumption

Unless E:10 uncovers a significant architectural gap:

E:10
=
Final Governance Tranche

E:11+
=
Implementation Sweep

The Memory Programme has therefore transitioned from:

"What is memory?"

to:

"How do we implement
the ratified model?"

and future tranche planning should reflect that change in posture.

Immediate Next Sequence

Anticipated authority sequence:

1.
Dispose ECOS-E:9

2.
Authorise CAND-0114

3.
Ratify ADR-0114

4.
Commission ECOS-E:10

5.
Dispose ECOS-E:10

6.
Transition programme
to implementation-led
concerns (E:11+)

No authority is granted by this update. It is guidance for programme
sequencing and tranche planning only.
