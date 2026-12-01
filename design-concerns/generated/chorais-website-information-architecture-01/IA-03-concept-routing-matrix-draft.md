# IA-03 Concept Routing Matrix

**CHORAIS-WEBSITE-INFORMATION-ARCHITECTURE-01 | DRAFT - PENDING REVIEW**

## Interpretation and source keys

Landing locations are proposed [IA-01](IA-01-site-hierarchy-draft.md) routes,
not deployed URLs. Every Reference Section cell links to the existing LX-01
entry that would supply the projected Reference/Foundations Lexicon target.
No definitions are regenerated here.

**Prerequisites** reuse [DM-01][DM1] and [DM-03][DM3], not a fresh analysis.
They mean context supplied before or within an explanation, not mandatory
pages. C06 additionally uses C03/C04 role awareness in detailed L3 comparisons;
C22 adds C21 only for stage comparison; C23 adds C22 only for that stage model;
C25 adds C24 only for selection-replay comparison. These scoped additions do
not become universal prerequisites.

**Related Concepts** are all direct adjacent endpoints from [LX-03][LX3],
regardless of direction. These are navigation candidates, not new edges or
dependencies. Follow LX-03 for direction, type and scope.

**Audience Importance** reuses [LX-04][LX4] unchanged, grounded in the
[Audience Matrix][A]: fixed order **EU / AD / DV / AI / AR / EX / MG / TE**.
F/I/A mean First/Intermediate/Advanced source depth, not measured importance.
Starred codes are mappings; U means Unknown, not irrelevant. All 320 cells
retain their source evidence level; LX-01 supplies the separate why-care notes.

## Routing

| Concept | Landing Section | Reference Section | Prerequisites | Related Concepts | Audience Importance |
|---|---|---|---|---|---|
| C01 Chorais | `/foundations/what-is-chorais/` | [C01][C01] | None | C02, C03, C04, C05, C06, C07, C08, C09, C10, C13, C39, C40 | `F / F* / F* / F* / F* / F / F* / F` |
| C02 Governance | `/foundations/governance-first/` | [C02][C02] | None | C01, C11, C12, C13 | `F / F / F* / F / F / F / F / F` |
| C03 Chord | `/execution/chord/` | [C03][C03] | C01 | C01, C36 | `U / U / F / U / U / U / U / U` |
| C04 Runtime | `/execution/runtime/` | [C04][C04] | C01 | C01, C11, C28, C37 | `U / F / F / U / U / U / A* / U` |
| C05 Cognition | `/execution/cognition/` | [C05][C05] | C01 | C01, C09, C35 | `I / U / U / F / U / U / U / F` |
| C06 Registry | `/participation/registry/` | [C06][C06] | C39, C02 | C01, C17, C18, C19 | `A / I / I / U / I / A* / A* / I` |
| C07 Memory | `/boundaries/memory/` | [C07][C07] | C04 | C01, C29, C30, C31 | `I / U / U / I / U / U / U / U` |
| C08 Federation | `/boundaries/federation/` | [C08][C08] | C32 | C01, C32 | `A / A / A / A / I / A* / U / I` |
| C09 Engine Boundaries | `/boundaries/engine-boundaries/` | [C09][C09] | C04, C02 | C01, C05, C12, C14, C15, C16, C38 | `U / A* / A / U / F / U / U / U` |
| C10 Fugue | `/programme/fugue/` | [C10][C10] | C13 | C01, C13, C33, C34 | `U / U / U / A* / U / U / F / U` |
| C11 Runtime Governance | `/foundations/governance-first/#runtime-governance` | [C11][C11] | C02 | C02, C04 | `F* / F* / F* / F* / F* / F* / F* / F*` |
| C12 Architectural Governance | `/foundations/governance-first/#architectural-governance` | [C12][C12] | C02 | C02, C09 | `F* / F* / F* / F* / F* / F* / F* / F*` |
| C13 Programme Governance | `/foundations/governance-first/#programme-governance` | [C13][C13] | C02 | C01, C02, C10 | `F* / F* / F* / F* / F* / F* / F* / F*` |
| C14 Host | `/boundaries/engine-boundaries/#host` | [C14][C14] | C09 | C09 | `U / A* / A* / U / F* / U / U / U` |
| C15 Boundary | `/boundaries/engine-boundaries/#boundary` | [C15][C15] | C09 | C09 | `U / A* / A* / U / F* / U / U / U` |
| C16 Engine | `/boundaries/engine-boundaries/#engine` | [C16][C16] | C09 | C09 | `U / A* / A* / U / F* / U / U / U` |
| C17 RegistryHub | `/participation/registry/#registryhub` | [C17][C17] | C06 | C06 | `U / U / U / U / U / U / U / U` |
| C18 Registry Identity | `/participation/registry/#registry-identity` | [C18][C18] | C06, C02 | C06 | `U / F* / U / U / U / U / U / U` |
| C19 Discovery | `/participation/discovery/` | [C19][C19] | C06 | C06, C20 | `U / U / U / U / U / U / U / U` |
| C20 Candidate Sets | `/participation/discovery/#candidate-sets` | [C20][C20] | C06 | C19, C21 | `U / U / U / U / U / U / U / U` |
| C21 Selection | `/participation/selection/` | [C21][C21] | C20, C19 | C20, C22, C24 | `U / U / U / U / U / U / U / U` |
| C22 Resolution | `/participation/resolution/` | [C22][C22] | C06, C02 | C21, C23 | `U / U / I / I / A* / U / U / U` |
| C23 Admission | `/participation/admission/` | [C23][C23] | C06, C02 | C22 | `U / U / U / U / U / U / U / U` |
| C24 Freeze | `/participation/freeze/` | [C24][C24] | C21 | C21, C26 | `U / U / U / U / U / U / U / U` |
| C25 Replay | `/boundaries/replay/` | [C25][C25] | C04 | C26, C27 | `U / I / U / U / U / U / U / U` |
| C26 Selection-Equivalence Replay | `/boundaries/replay/#selection-equivalence-replay` | [C26][C26] | C25, C24 | C24, C25 | `U / I* / U / U / U / U / U / U` |
| C27 Recorded-Artefact Replay | `/boundaries/replay/#recorded-artefact-replay` | [C27][C27] | C25, C09 | C25 | `U / I* / U / U / U / U / U / U` |
| C28 Restart | `/boundaries/restart/` | [C28][C28] | C04 | C04 | `U / U / U / U / U / U / U / U` |
| C29 Execution Memory | `/boundaries/memory/#execution-memory` | [C29][C29] | C07 | C07, C31 | `I* / U / U / I* / U / U / U / U` |
| C30 Provider Memory | `/boundaries/memory/#provider-memory` | [C30][C30] | C07 | C07, C31 | `I* / U / U / I* / U / U / U / U` |
| C31 Memory Boundary | `/boundaries/memory/#memory-boundary` | [C31][C31] | C29, C30 | C07, C29, C30 | `U / U / U / U / A* / U / U / U` |
| C32 Authority Domains | `/boundaries/federation/#authority-domains` | [C32][C32] | C02 | C08 | `U / U / U / U / U / U / U / U` |
| C33 Programme Records | `/programme/records/` | [C33][C33] | C10 | C10 | `U / U / U / U / U / U / I / U` |
| C34 Working State | `/programme/working-state/` | [C34][C34] | C10 | C10 | `U / U / U / U / U / U / I / U` |
| C35 Personas | `/execution/cognition/#personas` | [C35][C35] | C05 | C05 | `I / U / U / F / U / U / U / U` |
| C36 Scena | `/execution/chord/#scena` | [C36][C36] | C03 | C03 | `U / U / U / U / U / U / U / U` |
| C37 EffectiveIR | `/execution/runtime/#effectiveir` | [C37][C37] | C04 | C04 | `U / U / U / U / U / U / U / U` |
| C38 Envelopes | `/boundaries/engine-boundaries/#envelopes` | [C38][C38] | C09 | C09 | `U / U / U / U / U / U / U / U` |
| C39 Participants | `/execution/participants/` | [C39][C39] | C01 | C01 | `F* / U / U / U / U / U / U / U` |
| C40 Providers | `/participation/providers/` | [C40][C40] | C39 | C01 | `F* / F* / F* / F* / F* / F* / F* / F*` |

Earlier mentions are not forbidden: ownership appears at delegation,
Participants in the foundation premise, Providers in the illustrative example,
and three governance scopes at awareness depth. C36/C37/C38 receive bounded
lookup sections, not invented technical tutorials; see LX-05 TG-01/02/03/19.
Every row inherits the evidence/status controls in
[IA-08](IA-08-traceability-architecture-draft.md).

[DM1]: ../chorais-concept-dependency-matrix-01/DM-01-concept-dependency-matrix-draft.md
[DM3]: ../chorais-concept-dependency-matrix-01/DM-03-learning-dependencies-draft.md
[LX3]: ../../../website/chorais/generated/foundations-lexicon/LX-03-relationship-index-draft.md
[LX4]: ../../../website/chorais/generated/foundations-lexicon/LX-04-audience-visibility-matrix-draft.md
[A]: ../../../docs/foundations/audience-translation-matrix-draft.md
[C01]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c01-chorais
[C02]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c02-governance
[C03]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c03-chord
[C04]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c04-runtime
[C05]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c05-cognition
[C06]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c06-registry
[C07]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c07-memory
[C08]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c08-federation
[C09]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c09-engine-boundaries
[C10]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c10-fugue
[C11]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c11-runtime-governance
[C12]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c12-architectural-governance
[C13]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c13-programme-governance
[C14]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c14-host
[C15]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c15-boundary
[C16]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c16-engine
[C17]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c17-registryhub
[C18]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c18-registry-identity
[C19]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c19-discovery
[C20]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c20-candidate-sets
[C21]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c21-selection
[C22]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c22-resolution
[C23]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c23-admission
[C24]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c24-freeze
[C25]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c25-replay
[C26]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c26-selection-equivalence-replay
[C27]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c27-recorded-artefact-replay
[C28]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c28-restart
[C29]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c29-execution-memory
[C30]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c30-provider-memory
[C31]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c31-memory-boundary
[C32]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c32-authority-domains
[C33]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c33-programme-records
[C34]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c34-working-state
[C35]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c35-personas
[C36]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c36-scena
[C37]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c37-effectiveir
[C38]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c38-envelopes
[C39]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c39-participants
[C40]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c40-providers
