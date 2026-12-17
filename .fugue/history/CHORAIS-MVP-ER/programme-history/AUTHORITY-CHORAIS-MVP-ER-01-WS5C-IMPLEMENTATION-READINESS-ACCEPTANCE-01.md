# WS5-C Implementation Readiness: Authority Review

Recorded VERBATIM by the Executor (Zed) on 2026-12-16 from the Authority (figurativelycthulhu).
Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01.
Workstream: CHORAIS-MVP-ER-01-WS-5. Phase: WS5-C.
Parent instruments:
- AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-ACCEPTANCE-AND-IMPLEMENTATION-DIRECTION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS5C-D1-MODEL-SET-AMENDMENT-01

---

WS5-C Implementation Readiness: Authority Review

Accept IR-D1..IR-D6 as READY WITH CONDITIONS and proceed to the narrow WS5-C implementation commission.

The WS5C-IMPLEMENTATION-READINESS-EVIDENCE-01.md establishes that the required change is limited to persona_executor.py. Existing Chord authoring, provider request structures, CIET validation, WS-3 binding and Ollama transport can remain unchanged.

1. Implementation determination
Item	Recommended ruling
IR-D1..IR-D6	ACCEPT
Readiness	READY WITH CONDITIONS
Certified surface	Authorise narrow persona_executor.py modification
io_schema carriage	AUTHORISE
Provider-facing instruction	AUTHORISE, prompt-side
ProviderRequest/ProviderSignal	Preserve existing contracts
CIET validation	Preserve unchanged
Strict JSON parsing	Preserve unchanged
opaque_text fallback	Preserve unchanged
XM8	Ledgered drift; separate re-freeze
WS-6	Not opened
2. Exact implementation scope

Authorise modifications only within:

chorais/runtime/persona_executor.py

Accepted starting SHA-256:

f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66

Permitted changes:

Extract io_schema from _persona_fields(persona_ir).
Convert its ValueIR representation using the accepted WS5-A normalisation semantics.
Carry the schema through _normalize_request.
Add an appropriate output-format instruction in _to_provider_request.
Preserve the schema in metadata["io_schema"].

The existing ProviderRequest shape and Ollama wire payload remain unchanged.

3. Live Ollama testing

The endpoint issue has been addressed, but LIVE-G0 must be reverified in the execution environment before invocation.

The readiness record confirms that a non-model /api/tags probe succeeded and that gemma4:12b was available. It also records the subsequent model-set amendment permitting additional available models as supplementary targets.

I recommend:

Mandatory baseline: gemma4:12b.
Additional models: Permitted as supplementary tests under the recorded D-1 amendment.
Provider: Existing remote Ollama transport only.
Endpoint: CHORAIS_OLLAMA_ENDPOINT.
Fallback: No silent model or mock substitution.

Before live execution, Zed must complete the remaining LIVE-G0 checks for model selection, admission, redaction, timeout, resource limits and retry behaviour.

4. Implementation acceptance

The separate commission should require:

WS5-C1..C11.
SC-01..SC-10.
LIVE-01..LIVE-15.
E2E-C1..C6.
Existing WS5-A/B regression.
Chord sanity.
XM8 reconciliation.
One complete unit regression at final closure review.

The tests must distinguish actual live model responses from deterministic mock evidence.

5. Important safeguards

The implementation must not:

Modify chorais/providers/models.py.
Change frozen request structures.
Modify CIET IOValidator.
Introduce new grammar.
Enable permissive Markdown-fence parsing.
Change schema-less opaque_text.
Introduce another materialisation engine.
Modify the XM8 manifest without separate authority.
Final recommendation

WS5-C READINESS: ACCEPTED WITH CONDITIONS.

CERTIFIED-SURFACE EXCEPTION: READY FOR ISSUE.

LIVE OLLAMA TESTING: READY FOR CONDITIONAL AUTHORISATION.

BEHAVIOURAL IMPLEMENTATION: AWAITING FORMAL ISSUE.

The next instrument should be:

AUTHORITY-CHORAIS-MVP-ER-01-WS5C-CERTIFIED-SURFACE-AND-LIVE-EXECUTION-IMPLEMENTATION-01

It should authorise the single-file schema-carriage implementation and live-provider testing, with LIVE-G0 as a mandatory pre-invocation gate.

Authority: figurativelycthulhu

---

End of Authority Review (recorded verbatim).
