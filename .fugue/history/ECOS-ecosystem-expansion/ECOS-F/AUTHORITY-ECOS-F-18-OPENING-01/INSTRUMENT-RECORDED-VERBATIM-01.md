# INSTRUMENT RECORDED VERBATIM — 01

- **Instrument:** AUTHORITY-ECOS-F-18-OPENING-01
- **Recorded as delivered by the Authority** (figurativelycthulhu) in the ECOS-F:18 Consolidated Authority Issuance Package (Instrument 1 of 5), status ISSUED / OPERATIVE upon receipt.
- **Recording act:** ECOS-F:18 opening execution, Zed (FM-M7 Fugue-Fast), 2026-12-24.
- **Receipt determination:** VERBATIM COPY / NO EDITORIAL CHANGE / NO PARAPHRASE. Text below is the instrument as transmitted, from the header through the signature line, inclusive.

---

INSTRUMENT 1
AUTHORITY-ECOS-F-18-OPENING-01
ECOS-F:18 Tranche Opening, Architecture and Design Release

Instrument: AUTHORITY-ECOS-F-18-OPENING-01
Status: ISSUED / OPERATIVE
Disposition: OPEN ECOS-F:18 / AUTHORISE F18-0 DESIGN AND PLANNING ONLY / STOP AT AUTHORITY REVIEW

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

1. Authority determination

The Authority accepts the completed ECOS-F:17 closure and authorises the opening of ECOS-F:18.

The governing predecessor evidence is:

Record	Commit
WS-G final closure	0a258bbe
ECOS-F:17 final closure	717120cd
F:17 Authority review	16836734

The accepted F:17 Lattice baseline remains:

Feature: READY.
Service: GOVERNANCE-GATED.
Security: GOVERNANCE-GATED.
Client integration: PARTIAL.

F:18 shall complete the Lattice-side service, security, identity, trust and bounded distributed foundations.

Authorised activities

Zed may:

Verify the accepted F:17 baseline.
Open F:18 through Fugue.
Establish the F:18 charter and workstream map.
Reconcile inherited requirements.
Produce WS-S, P5-R and WS-I architecture.
Define the minimum secure-service contract.
Establish implementation milestones and acceptance tests.
Prepare bounded implementation commissions.
Record F18-0 evidence.
Return for Authority review.

No product implementation is released.

2. Entry conditions

All ten entry conditions are mandatory.

Gate	Requirement
ENT-01	F:17 formally CLOSED
ENT-02	WS-G formally CLOSED
ENT-03	Accepted closure evidence and commits present
ENT-04	Lattice preservation baseline unchanged
ENT-05	WS-S and WS-I successor routing verified
ENT-06	P5-D accepted; P5-R remains governance-gated
ENT-07	DP/ISR/DR/CF-PFR obligations intact
ENT-08	Protected surfaces and thirteen pauses preserved
ENT-09	HEAD, branch, working tree and scratch inventoried
ENT-10	No superseding Authority conflict

If a material condition fails, STOP without opening F:18.

3. Governing scope
3.1 WS-S: Security, Identity and Trust Fabric

WS-S shall design:

Principal and service identity.
Authentication and authorisation.
Delegation and revocation.
Service Trust and System Trust.
Trust Exchange.
Lattice-to-Lattice Trust.
Provider Trust.
System Trust Policies.
Attestation and federation.
Secrets, keys and encryption.
Governance-evaluated authority.
Identity and credential lifecycle.

Identity = Declared. Attribution = Recorded. Authority = Governance Evaluated.

The detailed binding requirements are in Instrument 2.

3.2 P5-R: Secure Lattice Service Exposure

P5-R shall establish a governed service boundary around accepted Lattice capabilities.

Design requirements:

Supported operations and API schemas.
Service lifecycle and deployment.
Authentication and authorisation.
Layer-A admission preservation.
Typed errors and controlled disclosure.
Actor and source provenance.
Health, readiness and diagnostics.
Timeouts, cancellation and resource limits.
Version compatibility.
Safe recovery and failure behaviour.

No unrestricted exposure of internal SDK operations is authorised.

P5-R implementation requires prior acceptance of the minimum secure-service contract.

3.3 WS-I: ADR-Governed Distributed Registry and PoC Mesh

WS-I shall implement the existing accepted Distributed Registry ADR architecture.

The F18-0 design must reconcile:

Registry taxonomy and families.
Identity and naming.
Versioning.
Registration and discovery.
Deterministic resolution.
Cross-registry references.
Stale and conflicting records.
Revocation.
Provenance.
Trust and authorisation.
Cross-node communication.
Cross-system call semantics.

The Go-side implementation must establish language-neutral interoperability contracts suitable for later Chorais/Python consumption.

The illustrative reference:

lattice://engrams/<name-or-id>

expresses the intended cross-application capability but is not an accepted URI syntax.

The detailed requirements are in Instrument 3.

3.4 F18-X: Cross-Workstream Integration Gate

F18-X is mandatory but is not a fourth implementation workstream.

Its eventual acceptance must demonstrate:

Real Lattice service connection.
Authentication.
Governance-evaluated authorisation.
Permitted knowledge retrieval.
Actor and source provenance.
Governance refusal.
Credential or trust revocation.
Bounded cross-node execution.
Typed failure attribution.
Safe partial-failure behaviour.

The flagship integration test must use the real service and security evaluator.

4. Implementation sequence
Phase	Scope	Status
F18-0	Architecture, contracts and design	RELEASED
F18-1	Identity, credentials and service accounts	RESERVED
F18-2	Delegation and Trust Fabric	RESERVED
F18-3	Secure Lattice service exposure	RESERVED
F18-4	Distributed Registry and PoC Mesh	RESERVED
F18-5	Integrated acceptance and regression	RESERVED

Each implementation phase requires a separate Authority release.

The design may propose bounded overlap where dependencies permit.

5. Inherited obligations

The F18-0 assessment shall preserve and map:

WS-S and WS-I ratified charters.
P5-D/P5-R boundary.
ISR-1 through ISR-5.
CF-PFR-1.
DR-1 through DR-10.
DP-6 and DP-10.
DP-4 future documentation.
X-5/X-6/G1 reserved DECOR concerns.
CF-WSG-4/5.
F:17 Lattice preservation baseline.
Thirteen standing pauses.

No concern may be silently retired or activated.

6. Explicit exclusions

This commission does not authorise:

ECOS-G opening or implementation.
Chorais/Python distributed-registry implementation.
Chorais-to-Lattice knowledge-consumer implementation.
ECOS-H transport expansion.
ECOS-I Chorais-side identity/trust implementation.
ECOS-J plugin formalisation.
RC Mesh standardisation.
New Chord grammar.
Unrelated Presence/Sutarti development.
Redesign of accepted Lattice knowledge models.
New Engram semantics.
Protected-surface or security-policy changes.

---

*End of Instrument 1 verbatim recording. The remaining instruments of the consolidated package are recorded verbatim in their own instrument directories (see ISSUANCE-PACKAGE-RECEIPT-01.md in this directory for the package-level receipt).*
