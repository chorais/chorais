# H — Generation readiness assessment

Date: 2026-11-30. Status: Advisory discovery assessment.

## Overall position

**Not ready for complete-corpus generation or publication.**

There is a substantial source estate and usable documentary seed material.
There is not yet a complete semantic discovery, project generation policy,
validated graph, eligibility decision set or offline publication implementation.
These are separate findings, not a judgment on Chorais architecture or runtime
quality.

The five required project design-concerns files are missing. The shared
design-concerns contract therefore blocks generation. This generated discovery
directory neither supplies nor approves those missing policies.

No whole major area is assessed as **immediately publishable as-is**.
Some selected source passages are suitable documentary inputs for later
curation, but their public eligibility remains Unknown. Even a source-labelled
Ratified ADR is not automatically suitable for a public source view.

## Area-by-area assessment

Each row gives the primary next condition. Conditions can overlap.
“Interview required” means unresolved audience or meaning evidence, not that
an interview alone could verify implementation or production outcomes.

| Major area | Content readiness | Enrichment needed | Interview need | Evidence need |
|---|---|---|---|---|
| Platform identity and concepts | Requires enrichment | Scope the platform and six peer components; recover distributed definitions | Residual audience/product meaning after source review | Current source and authority lineage; E01/E02/E24/E34/E38 |
| Signals, Behaviour and other unanalysed semantic families | Evidence required | Recover scoped definitions before attempting summaries | Only where meaningful source evidence exists but cannot settle meaning | Targeted source recovery and later ADR/interview lineage; E17/E33/E37; G16 |
| Architecture and boundaries | Requires enrichment | Current component/boundary synthesis and temporal decision links | Any unresolved interpretation after source recovery | Recorded architecture distinguished from current implementation and deployment; E08–E11/E27 |
| Capability and maturity map | Evidence required | Capability-to-component and supported-scope crosswalk | Audience-facing value/limits where unresolved | Separate declared, implemented, tested and operational states; E20/E21/E34 |
| Runtime execution/lifecycle | Evidence required | Align conceptual pipeline, adapters, metadata and failure scopes | Not a substitute for test evidence | Current implementation and recorded result validation; E03–E06/E41/E42 |
| Registry and federation | Requires enrichment | Definitions, authority-domain boundaries, later dispositions and conformance | Residual scope ambiguities only | Resolve original Submitted text and later acts; do not infer deployment from federation; E10/E11/E27/E28/E38 |
| Memory and persistence | Evidence required | Layers, boundary, identity, lifecycle and provider reference crosswalk | Missing practical workflows after later memory records reviewed | Current persistence/recovery and backend support; E09/E17 |
| Development, APIs and extensions | Requires enrichment | Versioned references and separate runtime/plugin/provider paths | Incomplete create-to-publish author journeys | Current contract/help/test evidence, not API names alone; E16/E17/E20 |
| Cognition and AI engineering | Evidence required | Separate orchestration, delegation and cognition internals | Evaluation goals and missing conceptual journeys | Present implementation/evaluation state; historical M.4 deferrals are not today's verdict; E07/E08/E20/E29 |
| Administrator/deployment operations | Evidence required | Component-specific installation/configuration/lifecycle procedures | Operating expectations that sources do not settle | Supported topology, hardening, upgrade, incident and recovery validation; E15/E20/E30/E43 |
| Governance and acceptance processes | Requires enrichment | Replace no sources; project a usable overview, record types and practitioner route | Residual process understanding | Scope-specific controlling acts and policy-to-evidence links; E12/E20/E23/E28 |
| Executive and management material | Interview required | Evidence-qualified capability/governance/roadmap interpretation | Keep CIO/executive and manager needs distinct | Value, adoption, workforce and enterprise outcomes cannot be inferred; E20/E21 |
| End-user and enthusiast journeys | Interview required | Distinct first-success versus exploration routes | Non-developer tasks and enthusiast learning goals | Usability/outcome evidence and source-labelled experiments; E01/E20/E22/E31 |
| History, experiments and lessons | Requires enrichment | Extend chronology; identify explicit supersession/abandonment and outcomes | Unrecorded meaning only after archaeology | Dated events, source statuses, acceptance and rejection chains; E02/E22/E25/E29 |
| Fugue methodology | Requires enrichment | Current method/version and record-class synthesis | Whether/how it should be independently exposed as reusable method | Governing method revisions and publication-scope decisions; E23/E26/E28 |
| Examples and narratives | Requires enrichment | Keep instructional, future, demo and recorded-history classes separate | Missing genuine narratives, not invented user incidents | Current execution where claimed; out-of-scope supporting evidence; E13/E14/E30/E31 |
| Publication and visual foundation | Evidence required | Independent Chorais policy; compatibility with existing docs automation | Presentation follows semantics; branding outside scope | Offline/Pages/reproducibility/eligibility acceptance evidence; E18/E19; X references comparison only |

## DOCS-DISCOVER readiness categories

Ratings describe safe downstream use of this package, not project maturity.

| Category | Rating | Reason |
|---|---|---|
| Lexicon | LOW | Useful definitions found; broad coverage, later authority and scope disambiguation incomplete |
| Patterns | MEDIUM | Seven evidence-backed seeds with missing examples/conformance explicitly retained |
| Journeys | LOW | Six documented workflow seeds; audience-complete and observed adoption journeys absent from this pass |
| Stories | LOW | Five historical/instructional candidates; narrative completeness and outcomes vary |
| Interviews | MEDIUM | Eight bounded candidate topics; source review must precede questions that records may already answer |
| References | MEDIUM | Twelve documented surfaces; current implementation/help/API accuracy not established |
| Graph | LOW | Candidate associations and evidence exist; global semantics, edge validity, degree and orphan/circularity checks incomplete |
| Documentation generation | LOW | Some meaningful source-backed content possible in principle; missing policy and semantic coverage block complete generation |
| Publication | NONE | No Chorais eligibility policy, approved theme, validated site or demonstrated offline bundle |

## Suitable next activities

1. **Continue docs-discover**, using the per-file `NotReviewed` inventory and
   G15 as the explicit remaining corpus boundary. Give Sutarti, Ensemble,
   Presence, runtime history, registry/memory evolution and methodological
   history substantive treatment rather than deriving them from core-runtime
   or ECOS-F accounts.
2. Resolve distributed definitions, current governing acts and record classes.
   Record incompatible meanings and unknown applicability rather than merging.
   Recover authoritative interview material already present before proposing
   duplicate interviews.
3. Use **docs-interview** for evidenced unresolved conceptual, audience,
   narrative and journey gaps. Prioritise established protected/foundational
   meanings actually present in Chorais, then canonical concepts and audience
   journeys; presentation comes later.
4. Establish the missing independent project policy through an appropriately
   recorded decision. Discovery recommends but does not write/adopt that policy.
5. Recover current implementation/operating evidence and classify public
   source eligibility. Interviews cannot certify runtime results, business
   outcomes or operational fitness.

The [interview candidate register](interview-candidates.json) records priorities
and prerequisites. It is not a request to begin interviews in this discovery.

## Blocked activities

- Complete `docs-graph`: the package can seed bounded candidates without source
  rereads, but cannot yet support a complete Chorais graph.
- `docs-generate`, website construction or release: forbidden by commission,
  additionally blocked by missing project inputs and evidence/eligibility gates.
- Branding approval, architecture redesign, ownership assignments, authority
  creation, programme opening or governance-state mutation.

## Commission completion posture

Deliverables A–H have initial evidence-backed artefacts.
The bounded file inventory is complete. **Full semantic discovery remains
open**, with the unreviewed sources explicitly visible. The commission's
complete-understanding success criterion must not be declared satisfied by
this first-pass package or by the presence of all output filenames.
