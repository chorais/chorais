# WSG-SYN5 — Future Surface Candidates

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01)
Classification: Stewardship Service Design Review — Surface Classification (Design-Only)

## 1. Purpose

Delivers the surface-candidate classification required by commission §10. The commission names example candidates — understand, synthesise, compare, compose, condition, explain — and states the rule of record: "The purpose is classification, not delivery." No surface is authorised, implemented or scheduled by this report.

Classification instruments of record:

- **SP-6 Hybrid Surface Maturity** (WS-G programme guidance, AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01 §9): CLI → SDK → Service API as capability maturity increases.
- **SDK Decision Matrix** (AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01, ADDENDUM-01 §3): OUTCOME-A CLI Only / OUTCOME-B Public SDK Candidate / OUTCOME-C Service API Candidate / OUTCOME-D Internal Only.
- **SDK Foundation gates SDK-C1..C6** (AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01) and its accepted boundary model (DISPOSITION-01 §3): the SDK boundary of record already includes Understanding Execution and Executor Pattern.
- **Finding N:3** (NOM; ADR-0115 Det 6): service names do not prescribe deployment — a future Synthesis *service* surface is a maturity question, not a definition question.

## 2. Candidate Classification

| Candidate | Current State | Proposed Classification | Surface Maturity (SP-6) | Justification |
|---|---|---|---|---|
| **understand** | REALISED — CLI (`lattice understand`, RL1-O1) and SDK (`sdk/understand.go`, byte-identical guards) | OUTCOME-B already realised; **retain as the canonical Synthesis surface** | CLI + SDK (complete); Service API = future, deferred per SDK-SEAM-01 OUTCOME-C posture | Already inside the accepted SDK boundary of record ("Understanding Execution", SDK-REALISATION DISPOSITION-01 §6). No change proposed. |
| **synthesise** | NOT REALISED as a named surface; the *capability* is the RS-3..RS-15 chain itself | OUTCOME-D **Internal Only — do not create** | n/a | "Synthesise" would duplicate `understand`: formation is already fully exposed by the understand surface. Creating a second entry point to the same chain would risk an RG-5 contract-stability / RG-1 divergence posture and violates the anti-pattern the SDK seam review was commissioned to prevent ("Everything becomes public."). The RS-6 stage name "interpretive synthesis" is internal vocabulary and must not become a public command. |
| **compare** | NOT REALISED. Conceptual grounding exists: multi-perspective conflict strategies (MPV-RL-1, `internal/generation`), lens conflict machinery (`internal/lens/conflict.go`), assessment dissonance surfaces | OUTCOME-B **Candidate — future**, gated on defined comparison semantics | CLI → SDK when maturity supports | Comparing understandings (across perspectives, lenses, estates or revisions) is a plausible Understanding Stewardship capability, but no accepted doctrine defines what a comparison *result* is (no contract class, no output model). Classification only; would require its own definition + acceptance act before realisation. |
| **compose** | NOT REALISED as a command. Lens composition/ordering is REALISED as declared chain execution (six closed flow types, `internal/lens`) | OUTCOME-D for composition-as-execution; OUTCOME-B **Candidate — future** only for composition-*authoring* surfaces, gated on RegistryHub write posture | n/a / CLI → SDK (deferred) | Composing lens chains at runtime is what `lens.Execute` already does from declared records; a "compose" command would either duplicate it or author new FA-LENS definitions — and authoring definitions is RegistryHub-stewarded (ADR-0115 Det 3), outside the Synthesis boundary. Any authoring surface belongs to the Registry write plane, explicitly excluded from Phase-1 RegistryHub scope. |
| **condition** | NOT REALISED as a command. Conditioning is REALISED as declared-input resolution (PC-02 profiles, RL-2 lens conditioning, MPV bundles) | OUTCOME-D **Internal Only — do not create** | n/a | Conditioning is a *property of execution*, resolved inside the formation chain from declared records ("nothing is defaulted, widened or repaired"). A standalone conditioning surface would expose conditioning internals as a contract — precisely what SDK-C5 (Conditioning Gate) forbids: conditioning must be *preserved*, not *exposed*. |
| **explain** | PARTLY REALISED — reasoning trace + explanation on `understand`; `pathfinder explain` (session-level, versioned) ; `lattice explain` (address resolution) | OUTCOME-B **Candidate — extension**, extending the realised explanation family to understanding-session level | CLI + SDK (extension path) | The accepted explanation posture is "every discovery decision explainable" (Pathfinder AC-PFR-5/AC-WSG-PF11..16). A Synthesis-side session-level explanation (why was this understanding formed, which perspectives/lenses contributed, what was conditioned) is a natural extension consistent with C-21 and DP-UE attribution/lineage. Definition act required before realisation; classification only here. |

## 3. Additional Candidates Observed During Inventory (Classification Only)

| Candidate | Classification | Justification |
|---|---|---|
| **refresh** (Engram Refresh) | OUTCOME-B Candidate — future, DOCTRINAL gap first | NOM §6 / ADR-0115 Det 4 assign Engram Refresh to Synthesis, but no dedicated surface or contract exists (WSG-SYN4 C-29). Requires definition of what refresh produces under ACA-09 D-2 (new Understanding Events consuming prior estates) before any surface. |
| **reevaluate** (understanding re-evaluation) | OUTCOME-C Service API Candidate — future; REALISED-ADJACENT engine exists | `internal/reeval` (ECOS-REEVAL, RO-1..RO-5) is operational and event-driven (ADR-0123 Det 10, CAND-0137 Mesh Re-Evaluation); its routing is data-only with zero grants. A surface would be multi-consumer and operational — OUTCOME-C posture, deferred. |
| **understanding query/inspect** | OUTCOME-B already covered | FA-UNDERSTANDING-EVENTs are first-class discoverable records (DP-UE-B); the accepted SDK boundary of record already includes Knowledge Query/Inspection, which reaches them. No new surface required. |
| **differential** (understanding influence arms) | OUTCOME-D Internal Only (evidence instrument) | The Pathfinder differential instrument (CF-PFR-2 of record) is a measurement instrument, not a developer surface; Discovery Influence remains NOT ESTABLISHED and the instrument is retained for future estates. Exposing it publicly would invite misreading of an unestablished classification. |

## 4. Boundary Rules Binding All Candidates

1. **No candidate may expose protected mechanisms.** SDK-REALISATION-01 §6 exclusions (`internal/journal`, `internal/stimulus`, `internal/repository`, `internal/authoritytrust`, `internal/provenance`, `internal/store/admission`, `internal/harness`, `internal/certify`, `internal/fidelity`, `internal/restart`) apply to every future Synthesis surface; the SDK-C1..C6 gates apply verbatim.
2. **No candidate may cross the "Understanding Proposes — Governance Decides" seam.** Any write-adjacent candidate (compare producing candidates, refresh producing events) remains admission-wrapped and governance-handed-off (RS-15 posture).
3. **No candidate may author Registry definitions.** Perspective/Lens/Goal/Strategy authoring is RegistryHub-stewarded (ADR-0115 Det 3); Synthesis surfaces consume definitions only.
4. **Vocabulary stays registry-driven.** SDK-C3 (Vocabulary Gate): externally visible vocabulary must be registry-driven, generated, verifiable — never hand-maintained.
5. **lrv remains untouched.** The reference runtime is excluded from all extraction analysis (SDK-SEAM-01 ADDENDUM-01 §6; SDK-REALISATION-01 §11).
6. **Any future realisation inherits the Makefile rule of record:** new commands created as part of SDK work are added to the Makefile (standing Authority instruction on SDK-REALISATION-01).

## 5. Threshold Contribution

- TD-SDK-3/TD-SDK-7 posture (0 unjustified candidates): every candidate above carries a justification or an explicit do-not-create determination with reasoning — satisfied in spirit and cited form.
- TD-WSG-SYN-4 (0 ownership ambiguities): candidates that would straddle boundaries (compose → RegistryHub authoring; condition → conditioning internals) are resolved to do-not-create with boundary grounds.

## 6. Source Register

Commission §10; AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01 §9 (SP-1..SP-6); AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 + ADDENDUM-01 (decision matrix, gates); AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01 (+ ADDENDUM-01, DISPOSITION-01); NOM Finding N:3; ADR-0115 Det 3/6; ADR-0123 Det 10; ADR-0124 Det 3; ACA-09 D-2; WSG-SYN4 (C-21, C-29, O-2, O-6); WSG-PFR3/CF-PFR-2 (differential instrument posture).
