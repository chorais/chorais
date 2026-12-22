# Authority Addendum: WS-9 Presence–Sutarti–Chorais Integration Boundary

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS9-PRESENCE-SUTARTI-INTEGRATION-BOUNDARY-ADDENDUM-01
Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-DESIGN-AND-IMPLEMENTATION-ASSESSMENT-COMMISSION-01
Programme: CHORAIS-MVP-ER-01
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Status: ISSUED / BINDING ADDENDUM

Disposition: CLARIFY INTEGRATION SCOPE / PERMIT BOUNDED SUTARTI API ADAPTATION IN THE WS-9 DESIGN / NO IMPLEMENTATION RELEASE

1. Architectural clarification

The Authority recognises that the Presence UI depends on the Sutarti API surface to communicate with the Chorais execution core.

The governing WS-9 integration path is:

Presence UI → Sutarti API → Chorais Core → Execution Results/Evidence → Sutarti → Presence

Most essential MVP execution functionality has been implemented within Chorais Core.

Consequently, demonstrating that functionality through Presence may require changes to Sutarti's API or integration layer.

Such changes are within the legitimate assessment scope of WS-9.

2. Authorised assessment expansion

Zed shall include Sutarti in the WS-9 current-state and gap analysis.

Specifically:

Inventory existing Presence-to-Sutarti requests.
Identify the Sutarti endpoints and contracts relevant to MVP execution.
Trace Sutarti-to-Chorais dispatch and response handling.
Identify missing request, execution-status, result and evidence carriage.
Assess governance refusal and canonical error propagation across both boundaries.
Identify the smallest Sutarti adaptations needed to support the MVP demonstration.
Include those adaptations in the proposed WS-9 implementation footprint and test matrix.

The assessment must distinguish existing capabilities from missing integration.

3. Implementation boundary

The Authority confirms that Sutarti is not being opened as a separate feature-development workstream.

However, a future WS-9 implementation commission may authorise bounded Sutarti changes where they are necessary to connect Presence to accepted Chorais functionality.

Permissible proposed changes include:

Additive API endpoints or request handlers.
Request and response schema carriage.
Execution-status and progress retrieval.
Canonical error and governance-refusal projection.
Execution evidence and provenance retrieval.
Minimal adapter or routing corrections.

Such changes must reuse existing Chorais execution and governance contracts.

They must not introduce a second execution engine, alternative admission pathway or competing evidence model.

Any frozen or certified API surface remains subject to its existing change-authority requirements.

4. Additional acceptance requirements

The WS-9 design return shall additionally establish:

Gate	Requirement
ADD-AC-01	Presence → Sutarti → Chorais request path mapped
ADD-AC-02	Existing Sutarti API capabilities and gaps identified
ADD-AC-03	Minimal Sutarti adaptation footprint proposed
ADD-AC-04	Governance, error, provenance and replay boundaries preserved
ADD-AC-05	End-to-end integration tests specified across all three components
ADD-AC-06	No independent Sutarti feature expansion or unauthorised protected-surface change

These supplement WS9 AC-01 through AC-14.

5. Recording and non-effects

Zed shall record this addendum verbatim alongside the issued WS-9 design commission and incorporate its requirements into WS9-D1 through D8.

The resulting design proposal must include the complete Presence–Sutarti–Chorais integration path.

This addendum does not:

Authorise product implementation.
Open a separate Sutarti workstream.
Waive existing API compatibility or certification requirements.
Activate ECOS, CLE or other successors.
Close WS-9 or the MVP programme.

Signed: figurativelycthulhu

Rationale: This removes an artificial implementation boundary. WS-9 remains a small browser-demonstration milestone, but its design must account for the actual API layer connecting Presence to Chorais. Bounded Sutarti adaptation is therefore a legitimate part of the eventual implementation proposal, without expanding Sutarti into a separate programme.

---

Recorded verbatim by Zed (FM-M7 Fugue-Fast) on 2026-12-22, alongside COMMISSION-ISSUED-01.md in the same instrument directory. Recording commit to follow; local commit only, no remote push.
