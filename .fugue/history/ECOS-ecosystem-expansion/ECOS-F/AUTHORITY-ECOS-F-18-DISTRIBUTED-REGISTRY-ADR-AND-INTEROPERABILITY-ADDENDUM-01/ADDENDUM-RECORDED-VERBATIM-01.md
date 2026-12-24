# ADDENDUM RECORDED VERBATIM — 01

- **Instrument:** AUTHORITY-ECOS-F-18-DISTRIBUTED-REGISTRY-ADR-AND-INTEROPERABILITY-ADDENDUM-01
- **Parent:** AUTHORITY-ECOS-F-18-OPENING-01 — **Status:** ISSUED / BINDING ADDENDUM
- **Recorded as delivered by the Authority** (figurativelycthulhu) in the ECOS-F:18 Consolidated Authority Issuance Package (Instrument 3 of 5), 2026-12-24.
- **Receipt determination:** VERBATIM COPY / NO EDITORIAL CHANGE / NO PARAPHRASE.

---

INSTRUMENT 3
AUTHORITY-ECOS-F-18-DISTRIBUTED-REGISTRY-ADR-AND-INTEROPERABILITY-ADDENDUM-01

Parent: AUTHORITY-ECOS-F-18-OPENING-01
Status: ISSUED / BINDING ADDENDUM
Disposition: REQUIRE ADR-FAITHFUL DISTRIBUTED REGISTRY DESIGN / IMPLEMENTATION RESERVED

1. Architectural authority

The accepted Distributed Registry ADRs govern WS-I.

The implementation must preserve:

Registry taxonomy.
Registry families.
Canonical resource identity.
Naming and versioning.
Resolution semantics.
Cross-registry references.
Provenance and attribution.
Governance and trust.
Distributed coordination boundaries.

No simplified node-discovery registry may replace the accepted architecture.

2. Go/Python interoperability

F:18 shall design the Go-side registry foundation and language-neutral contracts.

ECOS-G may later implement Chorais/Python consumption.

The design must establish:

Canonical resource references.
Registry-family resolution.
Stable identity.
Version compatibility.
Typed failure contracts.
Trust and authorisation requirements.
Cross-application conformance fixtures.

No final lattice:// syntax is authorised by this addendum.

3. ADR reconciliation deliverables

Zed shall produce:

WSI-D1: Accepted ADR inventory.
WSI-D2: Taxonomy and registry-family matrix.
WSI-D3: Identity, naming and resolution contract.
WSI-D4: Language-neutral interoperability contract.
WSI-D5: Trust and provenance dependencies.
WSI-D6: Bounded Go implementation and PoC Mesh proposal.
WSI-D7: Cross-application acceptance specification.

These may be incorporated into F18-D5/F18-D8.

4. Distributed Registry acceptance specification
Test	Requirement
DR-AC-01	Accepted taxonomy/families represented
DR-AC-02	Canonical identity preserved
DR-AC-03	Registry-family resolution
DR-AC-04	Deterministic cross-registry references
DR-AC-05	Stable identity across nodes
DR-AC-06	Version compatibility
DR-AC-07	Unknown/ambiguous references fail explicitly
DR-AC-08	Provenance retained
DR-AC-09	Trust and governance enforced
DR-AC-10	Revoked/stale registrations rejected
DR-AC-11	Two-node resolution
DR-AC-12	Cross-application reference contract
DR-AC-13	Language-neutral Go contract
DR-AC-14	Python conformance tests specified
DR-AC-15	No competing registry architecture
DR-AC-16	Existing protected contracts preserved

These tests govern future WS-I implementation acceptance.

---

*End of Instrument 3 verbatim recording.*
