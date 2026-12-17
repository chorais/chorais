AUTHORITY-CHORAIS-MVP-ER-01-WS5C-D1-MODEL-SET-AMENDMENT-01
Authority Amendment: WS5-C D-1 Live-Provider Model-Set Restriction

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Phase: WS5-C
Classification: Authority amendment to a recorded determination
Status: DRAFT FOR AUTHORITY ISSUE
Date: 2026-12-16

Amended instrument:
AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-ACCEPTANCE-AND-IMPLEMENTATION-DIRECTION-01 (Determination D-1, §3)

1. Authority direction (recorded as delivered)

The Authority directed:

"Amend the D-1 restriction to 'Additional models that are available may be used, but the minimum set is..' Then use the existing model set"

2. Amendment

D-1 (Live Provider Environment — CONDITIONALLY APPROVED), mandatory restriction previously recorded as:

    No additional model is authorised.

is AMENDED to:

    Additional models that are available may be used, but the minimum set is the existing model set.

The Executor is directed to use the existing model set.

3. Effect on the recorded disposition

- The D-1 determination (provider: Remote Ollama; endpoint configuration: CHORAIS_OLLAMA_ENDPOINT) is UNCHANGED.
- The previously verbatim-recorded disposition text in programme history is PRESERVED unmodified; this amendment record supersedes the D-1 restriction text as of 2026-12-16.
- All other D-1 restrictions remain BINDING: no alternative live provider; no new transport implementation; no credential or endpoint value in source or evidence; live transport disabled outside the authorised test; governance admission mandatory; external network execution explicitly enabled for the test; test inputs free of unauthorised sensitive information.

4. Executor interpretation (recorded for Authority confirmation)

The completing clause "use the existing model set" is interpreted conservatively as:

- MINIMUM SET: `gemma4:12b` — the previously authorised and conformance-targeted model — remains MANDATORY. All mandatory LIVE-01..LIVE-15 acceptance gates and WS5-C6 SHALL be demonstrated on `gemma4:12b`.
- ADDITIONAL MODELS: other models available on the approved endpoint MAY be used as supplementary targets (for example response-variation or negative-path materialisation evidence), but SHALL NOT substitute for `gemma4:12b` in any mandatory gate.
- No model outside the approved endpoint is authorised. No silent model substitution is authorised (FAT-2 posture unchanged); any supplementary model usage SHALL be explicitly identified in evidence with provider/model identity per disposition §9.

If this interpretation is incorrect, the Authority SHALL issue a correcting direction.

5. Implementation and invocation boundaries — UNCHANGED

This amendment does NOT authorise behavioural implementation, certified-surface modification, or live-provider invocation. The certification act AUTHORITY-CHORAIS-MVP-ER-01-WS5C-CERTIFIED-SURFACE-AND-LIVE-EXECUTION-IMPLEMENTATION-01 remains the prerequisite, and LIVE-G0 remains mandatory before invocation.

6. Standing governance

All thirteen standing pauses remain in force. WS-6 remains unopened. No remote Git push. No .fugue/work/ population.

Sign-off

Authority: figurativelycthulhu
Amendment: WS5C-D1-MODEL-SET-AMENDMENT-01
Effect: D-1 model restriction widened to "additional available models may be used; minimum set unchanged"
Minimum set: gemma4:12b (UNCHANGED — mandatory for all LIVE gates)
Provider/endpoint/transport restrictions: UNCHANGED
Implementation authority: NOT GRANTED by this amendment
Live invocation: NOT AUTHORISED by this amendment

End of Authority Amendment.
