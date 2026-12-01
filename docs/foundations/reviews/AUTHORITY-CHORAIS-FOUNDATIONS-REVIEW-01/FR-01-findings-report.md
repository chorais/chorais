# FR-01 Findings Report

**Commission:** AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01  
**Date:** 2026-11-30  
**Review disposition:** Complete; reviewed deliverables remain drafts  
**Changes to reviewed documents:** None

## Scope and method

Only the following documents were substantively reviewed:

| Input | Document | Review coverage |
|---|---|---|
| A | [Foundations Narrative](../../foundations-narrative-draft.md) | All sections, qualifications and uncertainty entries |
| B | [Foundation Concept Graph](../../foundation-concept-graph-draft.md) | All 40 concepts, 47 edges, three diagrams and validation claims |
| C | [Audience Translation Matrix](../../audience-translation-matrix-draft.md) | All eight audience routes, shared scenario and invariants |
| D | [Boundary Register](../../boundary-register-draft.md) | Every entry BR-01 through BR-12 and classification rules |
| E | [Documentation Entry Framework](../../documentation-entry-framework-draft.md) | All five levels and four recommended journeys |

This is a fresh, read-only functional review by the same assistant that performed
the synthesis, not a separately staffed external review. Previous synthesis
"Passed" statements were treated as claims to examine, not inherited approval.
No independent source-owner, human or external assurance is claimed.

The drafts' references to F-series source evidence and R-series interview
responses were distinguished from synthesis choices and recommendations.
Those external records were not substantively re-audited: the five-file scope
supports consistency review, not independent certification of every citation.
Repository link existence was checked without reviewing external evidence content.

## Finding summary

| Finding ID | Category | Severity | Publication effect |
|---|---|---|---|
| FND-01 | Semantic consistency / journey rationale | Moderate | One wording clarification required before publishing E or the complete set |
| FND-02 | Graph relationship presentation / governance scope | Minor | Non-blocking in the complete document; preserve scope if figures are extracted |
| FND-03 | Memory explanation / audience accessibility | Minor | Non-blocking first-reader clarity improvement |

No Critical or Major finding was established. The review did not identify an
explicit transfer of Host authority to Boundary or Engine, an actual upgrade
of recurrence evidence, or an unsupported assertion that the illustrative
workflow has been demonstrated.

## FND-01

**Finding ID:** FND-01  
**Category:** Semantic consistency; documentation journey rationale  
**Severity:** Moderate

**Description:** Level 4's rationale says that boundaries prevent
"distribution becoming federation". In context this may intend to warn against
reader conflation, but its grammatical subject is the boundaries themselves.
It can therefore be read as a claim about what boundaries prevent operationally,
rather than a distinction in explanation. That reading is inconsistent with
the account that an authority-boundary crossing is what makes an interaction
federated. The same sentence's unqualified "prevent" wording can also suggest
enforcement rather than an explanatory boundary.

This is a wording ambiguity, not evidence that the underlying federation
doctrine or implementation is wrong.

**Evidence:**

- [E, Level 4](../../documentation-entry-framework-draft.md#level-4---boundaries),
  line 115: the rationale begins "Boundaries prevent"; line 117 includes
  "distribution becoming federation".
- [A, section 8](../../foundations-narrative-draft.md#8-federation-and-authority),
  line 213, distinguishes authority from deployment shape; line 224 makes the
  authority-boundary crossing the condition for the scenario to be federated.
- [D, BR-11](../../boundary-register-draft.md#br-11-federation--multiple-machines),
  line 229, distinguishes federation from topology and machine count.

**Recommended Action:** Clarify whether the Level 4 rationale is describing
protection against explanatory conflation or an operational property. Retain
the authority-crossing condition already stated in A and D, without adding an
enforcement guarantee. Required amendment: AM-01 in
[FR-03](FR-03-required-amendments.md). No replacement doctrine or prose is
provided by this review.

## FND-02

**Finding ID:** FND-02  
**Category:** Concept graph presentation; authority/governance scope  
**Severity:** Minor

**Description:** C09, Engine Boundaries, denotes responsibility separation in
the concept catalogue, but is the target of both design governance and
per-interaction admission governance. The edge explanations distinguish
these uses correctly. The visual projection retains only the word "Governs",
so its meaning depends on the adjacent caption and catalogue.

In particular, Programme Governance -> Chorais can appear broader than
governance of evolution if the figure is viewed alone. This is a scope-visibility
issue, not an established incorrect edge class or authority-transfer claim.
The existing caption substantially mitigates it.

**Evidence:**

- [B, concept catalogue](../../foundation-concept-graph-draft.md#3-concept-catalogue),
  line 110, describes C09 as separation of authority, translation and capability.
- [B, edge catalogue](../../foundation-concept-graph-draft.md#4-edge-catalogue),
  line 165, scopes E14 to design; line 167 scopes E16 to admission to an interaction.
- [B, governance diagram](../../foundation-concept-graph-draft.md#governance-and-engine-responsibilities),
  line 62, shows Programme Governance governing Chorais without that scope in
  the edge label. The paragraph beginning at line 69 supplies the qualification.

**Recommended Action:** Preserve the scope qualifications whenever the figure
is rendered, extracted or used as a navigation element. Consider making the
design-model versus interaction uses more visible in the graph presentation
without changing responsibility ownership or inventing a new relationship class.
No mandatory rewrite is required if the complete document and its caption are
published together; standalone figure reuse needs a fresh presentation check.

## FND-03

**Finding ID:** FND-03  
**Category:** Memory model explanation; audience accessibility  
**Severity:** Minor

**Description:** "Context-free" is a repeated property of Provider Memory, but
the five drafts do not give a plain-language explanation of that property.
Readers are also told that restoration contextualises attributed material.
The distinction is not contradictory, but a first-time reader is left to
infer how those two statements fit together.

The drafts correctly preserve privacy, attribution and controlled sharing;
this finding is not a storage-model defect.

**Evidence:**

- [A, section 7](../../foundations-narrative-draft.md#7-memory-and-continuity),
  line 193, introduces "context-free"; line 207 describes interpretation in
  the new context.
- [B, concept catalogue](../../foundation-concept-graph-draft.md#3-concept-catalogue)
  repeats the property for C30 without expanding it.
- [D, BR-09](../../boundary-register-draft.md#br-09-execution-memory--provider-memory),
  line 205, cautions against execution-aware providers, again without a
  first-reader explanation.

**Recommended Action:** Ask the author to explain the intended property briefly,
grounded in the already cited record, and connect it to attribution/restoration.
Do not infer missing provider rules or redefine the memory boundary. This is a
clarity recommendation, not a publication-required amendment.

## A-J review coverage and conclusions

| Area | Conclusion and evidence |
|---|---|
| A. Semantic consistency | A sections 1, 5 and 10; B C01-C10; and C invariants preserve platform-first identity and the same component roles. FND-01 is the narrow wording exception. |
| B. Authority/responsibility | A section 5, B E16-E20 and D BR-05/06 consistently reserve authority to Host. Boundary validation is not policy ownership; capability work does not transfer authority. FND-02 concerns presentation only. |
| C. Registry family | A section 6, B E22-E32 and D BR-01/04/07/08 preserve Registry/RegistryHub, discovery/choice/usability, stage/process scope, replay variants and Restart distinctions. No contradictory stage ordering was found. |
| D. Memory model | A section 7, B C29-C31/E34-E38 and D BR-09/10 preserve private state, context-free sharing, attribution and mediation without storage reduction. FND-03 concerns explanation depth. |
| E. Governance scopes | A section 4, B E10-E16, C invariant 3 and D BR-12 distinguish actions, structure and evolution. No explicit automatic cross-scope grant was found. |
| F. Audience translation | All eight routes preserve the shared scenario and meanings. Outcomes are intended, not observed. Route-specific observations appear below. |
| G. Concept graph | Counts, endpoints and diagram correspondence independently confirmed; no zero-degree orphan. No definitively incorrect class was established under B's own definitions. FND-02 and the scope limits below remain. |
| H. Boundary register | All twelve entries reviewed below; none upgrades Recurrence Unknown to an observed recurring pattern. Claimed source support remains externally unverified under this scope. |
| I. Journeys | Purpose-first sequencing and audience-relative shortcuts are sensible. E Level 4 is dense but explicitly permits selective prerequisites. FND-01 requires clarification; other sequencing suggestions are non-mandatory. |
| J. Publication | Suitable for internal review; architecture review and conceptual contributor orientation with reservations. Full-set website release is Not Ready pending AM-01 and target-specific publication checks; see FR-04/05. |

## Audience-by-audience review

Basis: [C, translation matrix](../../audience-translation-matrix-draft.md#1-translation-matrix)
and [shared scenario](../../audience-translation-matrix-draft.md#2-shared-example-should-an-organisation-adopt-a-new-ai-provider).

| Audience | Explanation-quality assessment |
|---|---|
| End User | Outcomes and multiple perspectives provide a distinct entrance. The organisational provider-selection example is less immediately personal than the opening question, but remains usable as the agreed shared example. Comprehension is untested, not failed. |
| Administrator | Control, identity, permission and evidence form a meaningful route. Replay is scope-qualified; placing detailed boundary models later is reasonable because the common invariants already state the ownership rule. |
| Developer | Description, participant resolution and execution are connected without making Chord the whole platform. This is conceptual orientation, not a build/install guide; that limitation is explicit. |
| AI Engineer | Reasoning and personas distinguish the route from developer integration. Intermediate memory needs the clarity noted in FND-03. No measured improvement is promised. |
| Architect | Responsibility separation and authority domains form a coherent route. Advanced memory/resolution detail is appropriate; visual-scope care is needed under FND-02. |
| Executive | Organisational capability, limits of accountability and evidence for trust distinguish this from a technical feature tour. ROI/adoption claims are explicitly withheld. Advanced internals need not become compulsory reading. |
| Manager | Approval, change, Programme Records and Working State distinguish this from the executive route. Acceptance and runtime permission remain separate. |
| Technical Enthusiast | Ideas, perspectives and history provide a broader exploratory route than the AI Engineer's reasoning focus. Some overlap is useful rather than evidence of a redundant audience. |

No audience was omitted or merged. No additional doctrine, mandatory concept
or separate example is required on the evidence available. Whether the routes
work for actual readers remains a reservation, not an observed defect.

## Graph inventory and relationship review

Independent checks found:

- 40 unique concept IDs and 47 unique edge IDs; all endpoints exist.
- Edge classes: 20 Explains, 7 Contains, 4 Governs, 10 Participates In,
  6 Depends On. All are allowed by the synthesis commission.
- Three Mermaid projections contain 28 edges, each present in the catalogue.
- One weakly connected component and zero zero-degree orphans. This does not
  claim directed strong connectivity or usability from every entry point.

The ten requested foundation concepts and the relevant subordinate governance,
memory, registry and engine roles are present. No necessary additional concept
is established as missing by this five-file review. A's mention of further
platform roots does not make B a defective exhaustive architecture map: both
documents expressly limit that interpretation.

Contains is used for conceptual families, not physical containment. Participates
In does not grant authority. The six Depends On edges retain their stated
selection-stage, comparison or authority-crossing conditions. No universal
resolution pipeline or topology-based federation dependency is asserted.

C09's design/interaction uses merit FND-02. C01 remains platform-first even
when E15 discusses its evolution; C25 is explicitly a replay-scope grouping,
not a single mechanism. The remaining graph is bounded, not proven complete
for every future documentation purpose. No density target or new edge is
imposed by this review.

## Every boundary entry reviewed

The assessment below concerns what the drafts support internally. It does not
reclassify unreviewed external source records as independently verified.

| Entry | Classification/evidence assessment |
|---|---|
| [BR-01](../../boundary-register-draft.md#br-01-registry--registryhub) | Clear concept/implementation distinction. Source-Backed and Unknown recurrence are presented separately; Submitted status is expressly not upgraded. |
| [BR-02](../../boundary-register-draft.md#br-02-discovery--selection) | Candidate visibility and comparative choice are distinct. No recurring reader claim is made. |
| [BR-03](../../boundary-register-draft.md#br-03-selection--resolution) | Choice, usable result, process/stage scope and explicit failure remain distinct. |
| [BR-04](../../boundary-register-draft.md#br-04-registry-identity--authority) | Stable reference is not permission, trust or authority. No identity-based authority grant appears elsewhere. |
| [BR-05](../../boundary-register-draft.md#br-05-host-authority--engine-capability) | Known Clarification is a specific reported correction, not recurrence; Host authority remains intact. |
| [BR-06](../../boundary-register-draft.md#br-06-boundary-translation--governance) | Translation/validation versus policy/admissibility is explicit. The earlier conductor mapping is not adopted. |
| [BR-07](../../boundary-register-draft.md#br-07-freeze--replay) | Carefully limits the known event to replay-scope drift rather than claiming a literal Freeze=Replay belief or a recurring pattern. |
| [BR-08](../../boundary-register-draft.md#br-08-replay--restart) | Compare/validate/continue remain different; operational recovery capability is not inferred. |
| [BR-09](../../boundary-register-draft.md#br-09-execution-memory--provider-memory) | Privacy and sharing remain distinct. The storage shortcut is labelled risk, not historical recurrence; FND-03 concerns explanation only. |
| [BR-10](../../boundary-register-draft.md#br-10-memory-boundary--storage-synchronisation) | Promotion/restoration, attribution and identity carriage exceed byte synchronisation; no new owner is assigned. |
| [BR-11](../../boundary-register-draft.md#br-11-federation--multiple-machines) | Authority crossing, not topology, defines the concern. Source distinction and plausible risk do not become observed mistakes. |
| [BR-12](../../boundary-register-draft.md#br-12-runtime-governance--architectural-governance--programme-governance) | Explicitly limits Known Clarification to clarification need, not an independently observed mistaken belief. Cross-scope authority remains non-automatic. |

No additional anti-collapse is mandatory on this evidence. The register
already notes platform/component and Fugue/runtime risks, while the entry
framework also distinguishes Memory Boundary from Engine Boundary.

## Every level reviewed

Basis: [E, five-level framework](../../documentation-entry-framework-draft.md).

| Level | Assessment / recommendation |
|---|---|
| 1 - Foundations | Sensible purpose-first entrance with no technical prerequisites. Retain the three-part minimum rather than expanding it into a component catalogue. |
| 2 - Execution | Description, execution and reasoning follow the purpose. Scena/EffectiveIR are deferred within the level; early mention of the ownership rule avoids postponing all boundary awareness. |
| 3 - Participation | Identity, candidates, selection and resolution follow meaningful questions. Freeze is introduced here with deeper comparison later; no universal reading/execution dependency is imposed. |
| 4 - Boundaries | Covers several demanding topics. Selective, audience-specific subroutes would help, but are not required new content. Clarify the rationale under AM-01. |
| 5 - Programme | Correctly optional for understanding the platform's basic purpose. Review/authority and state/record distinctions are preserved without requiring compiler knowledge. |

The Executive, Technical, Architecture and Governance journeys are meaningfully
different. Their optional ordering avoids treating the levels as a technical
dependency graph. No concept is demonstrably introduced too early or too late
for every audience; effectiveness remains untested.

## Follow-through

[FR-02](FR-02-reservations-register.md) retains unanswered questions without
inventing defects. [FR-03](FR-03-required-amendments.md) contains only the required
correction. [FR-04](FR-04-website-integration-recommendation.md) separates website
integration from architecture. [FR-05](FR-05-publication-readiness-assessment.md)
records strengths, risks, input fingerprints and the review outcome.
