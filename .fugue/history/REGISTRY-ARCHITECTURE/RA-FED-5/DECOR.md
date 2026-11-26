# Tranche DECOR — RA-FED:5

> Authoritative programme-record copy (promoted from working-state staging
> `.fugue/state/REGISTRY-ARCHITECTURE/tranche-decor.md` at the RA-FED:5
> opening transition, 2026-11-25).

Status: ACTIVE
DECOR anchor: DECOR-REGISTRY-ARCHITECTURE.RA-FED-5 (Registry Federation
  Tranche Activation) — activated 2026-11-25 by A2 ("RA-FED:5 COMMENCED",
  TRANCHE COMMISSION RA-FED:5 §14)
Charter provenance: TIER-2
Structure: five sections per fugue-governance/decor-model.md §3

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| R-FED-1 | OC-01 constraint set binds | `RA-FED:5-OC-01` is a binding opening constraint: FC-NEUTRAL-1 (federation operates only on Identity, Contracts, References, Capabilities, Compatibility Policies, Advertisements); FP-1..FP-4 prohibited as federation primitives (language, runtime, framework, execution identity); FH-1 (declarations are exchanged, implementations are not); FH-2 (participants identified solely by declared registry state); FFP-1..FFP-8 authorised opening primitives. All candidate models evaluated against FED-Q1, CL-1..CL-8, MESH-1, CRI-LT-1 before consideration for adoption; failure of any mandatory gate = presumption of rejection (OC-01 §7/§8/§9/§11) |
| R-FED-2 | OC-01A canonical-representation constraint binds | FR-1 (meaning canonical, encoding optional); FR-2 (one meaning, many encodings); canonical representation layer CFR-1..CFR-6 (declared registry state only); language-native structures prohibited; CFR-T1 semantic-equivalence conformance test governs any canonical-form determination (OC-01A) |
| R-FED-3 | OC-01B failure-semantics constraint binds | FG-1 (federation failures loud, typed, evidence-true); FG-2 (fail closed); FG-3 (disagreement is information); FG-4 (mesh participation does not imply trust); FF-1..FF-8 opening candidate classes; prohibitions on silent failure, implicit authority substitution, synthetic success; FFT-1..FFT-3 conformance tests (OC-01B) |
| R-FED-4 | FR-CRI-1 locality interaction rule binds | RA-FED:5 MAY identify locality/resolution/authority consequences and evaluate candidates against locality, authority placement, visibility boundaries, resolution boundaries; SHALL NOT independently disposition CRI-1 (Registry Locality & Resolution). Locality implications are Recorded and Routed to CRI-1 Reconciliation. No silent disposition, no invalidation, no assumption of CRI-1 outcomes (RA-FED:5-CRI-1-RULING-01 §3–§5) |
| R-FED-5 | No candidate assumed | No propagation model (FQ-1: advertisement / declaration / reference / hybrid) and no federation unit (FQ-2: node / domain / advertisement / authority / hybrid) is assumed; AV-1 (Transfer) / AV-2 (Visibility) / AV-3 (Hybrid) are unadopted candidates. Answers to FQ-1/FQ-2 (and FQ-AU-1..4, FQ-AV-1..4) drive advertisement, discovery, resolution, convergence and mesh participation — not the reverse (PRE-1 suggested opening position; AGENDA-01 §12; commission §10 hypothesis discipline) |
| R-FED-6 | Non-scope binds | Shall not reopen TM-1, FM-7, TY-8, RL-M, AP-M; shall not define programming languages, runtime implementations, storage technologies, network transports, or specific protocols except where unavoidable architectural findings require them (commission §9) |
| R-FED-7 | Working-state drift correction discipline | The stale working-state markers are corrected under No Silent Correction — Preserve Evidence / Record Drift / Record Correction Point — as part of the RA-FED:5 Opening Sequence; recorded in tranche-open-report and working-state regeneration notes; no separate authority act (A3, 2026-11-25) |
| R-FED-8 | Formalisation-ID convention | Doctrine outputs emerging from D-14/D-15/D-16 take formalisation IDs in the FED-x series (e.g. FED-M models), consistent with tranche convention; recorded here for uniform use across deliverables and session records |

## Design

Mandate (commission §2): RA-CORE:1 established Participation; RA-TAX:2
established Classification; RA-REL:3 established Connection; RA-API:4
established Exercise. RA-FED:5 shall determine how authoritative declared
state becomes discoverable, resolvable, understandable and usable across
authority boundaries.

Governing question (commission §6): "How does authoritative declared state
become federated without losing authority?"

Primary questions (commission §7): FQ-1 (what propagates); FQ-2 (what
federates); FQ-AU-1..4 (authority-domain unit / declared-state payload /
transfer-vs-visibility / convergence meaning); FQ-AV-1..4
(visibility-vs-propagation / federated discoverability / discovery-
visibility-resolution relationship / replica-equality vs equivalent-
understanding).

Required deliverables (commission §11): D-14 `registry-federation-model-v1.md` (federation unit, participants, authority boundaries, propagation model); D-15 `registry-discovery-model-v1.md` (advertisement, discovery, visibility, resolution relationships); D-16 `registry-convergence-model-v1.md` (convergence, failure models, cross-estate interpretation, federation outcomes).

Acceptance criteria (commission §12): AC-FED-1 federation unit determined; AC-FED-2 federation payload determined; AC-FED-3 discovery model determined; AC-FED-4 cross-estate resolution model determined; AC-FED-5 convergence model determined; AC-FED-6 federation failure framework determined; AC-FED-7 compatibility with FED-Q1, CL-1..CL-8, MESH-1, CRI-LT-1; AC-FED-8 consistency with Core / Taxonomy / Relationships / API Architecture.

Exit expectations: deliverables submitted → Authority Submission Review (AD-RA-FED-5-SUBMISSION-xx) → Authority Closure Determination (AD-RA-FED-5-CLOSURE-xx); DECOR reconciled; `prior-tranche.md` regenerated; adopted outcomes become standing doctrine. Programme effect on success: five established layers — Registry Core, Registry Taxonomy, Registry Relationships, Registry API Architecture, Registry Federation (commission §13).

Programme outcomes supported: the RA-FED:5 acceptance focus from the
programme completion model — "One Logical Registry Surface · Across Many
Nodes · Across Many Implementations" (`tranche-map.md` RA-FED:5 row;
programme-completion-model.md).

### Non-Goals

- Reopen TM-1, FM-7, TY-8, RL-M, AP-M (commission §9)
- Define programming languages, runtime implementations, storage technologies, network transports, or specific protocols (HTTP, gRPC, message bus, RegistryHub) (commission §9; OC-01 §3 FP-1..FP-4)
- Define advertisement protocols, cross-estate propagation mechanics, or mesh convergence implementations beyond the architectural model (commission §8 boundary — architecture, not protocol mechanics)
- Disposition CRI-1 (Registry Locality & Resolution) or CRI-2 (Lattice Validation) — both remain RECORDED, DEFERRED; RA-FED:5 may analyse locality but may not settle it (FR-CRI-1; commission §5)

## Extensions

Work streams and goals authorised for this tranche, each with source:

- D-14 Federation Model — federation unit, participants, authority boundaries, propagation model (Source: Inherited — routed from AD-RA-REL-3-CLOSURE-01 §9 and AD-RA-API-4-CLOSURE-01 §10/§13 routes; commissioned)
- D-15 Discovery Model — advertisement, discovery, visibility, resolution relationships (Source: Inherited — G-9 discovery-expression architecture routes federation discovery here; commissioned)
- D-16 Convergence Model — convergence, failure models, cross-estate interpretation, federation outcomes (Source: Inherited — convergence and cross-estate resolution routed to RA-FED:5; commissioned)
- Hypothesis testing FH-1..FH-5 (commission §10): federation exchanges declarations not implementations; Authority Domains as participants; visibility may matter more than transfer; convergence may be equivalent understanding; federation compatible with language-neutral execution — authorised to test, not assume (Source: Authorised)

### Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| AD-RA-REL-3-CLOSURE-01 §9 (route to RA-FED:5) | Inter-domain semantics; advertisement protocol architecture; propagation; convergence; cross-estate resolution | This tranche | Adopted (within D-14/D-15/D-16 scope) |
| AD-RA-API-4-CLOSURE-01 §10/§13 (route to RA-FED:5) | Advertisement propagation; federation discovery; cross-estate resolution; convergence; inter-domain exercise; mesh participation | This tranche | Adopted (within D-14/D-15/D-16 scope) |
| D-12 §10 (RA-API:4) | Compatibility policy propagation across estates | This tranche | Adopted (within D-14/D-16 scope; policy content itself remains implementation-estate) |
| G-9 resolution note (INV-4, D-13) | Federation discovery discovery-expression requirements | This tranche | Adopted (D-15; concrete syntax remains implementation-class) |
| registry-identity-v1 §7 ED-30 | Addressing/discovery boundary ownership (open item; destination later authority / RA-FED:5) | This tranche | Adopted for analysis within D-15 scope; any disposition beyond analysis remains with later authority |
| CRI-1 (Registry Locality & Resolution) — all tranches | Locality/resolution implications arising from federation findings | CRI-1 Reconciliation (not this tranche's disposition) | Still Open — Routed per FR-CRI-1 |
| CRI-2 (Lattice Validation) | Lattice validation coupling | Later authority | Still Open — remains RECORDED, DEFERRED (commission §11) |
| OC-01 §10 CRI-LT-1 | Chorais/Lattice litmus test — standing future evaluation | This tranche (evaluation gate) | Adopted as mandatory gate |

### Inherited Programme Obligations

- R-7 Authoritative Input Set v1 remains the single authoritative
  architecture input set for the programme (AD-WS1-CORPUS-REVIEW-01 §AD-2;
  `tranche-map.md` Sequencing Notes) — the tranche works against it and
  adopted doctrine, never around it
- Adopted doctrine binds successors: TM-1, FM-7, TY-8, RL-M, RF-2, AD-1,
  AP-M, CAP-1, CMP-2, INV-2, INV-4 (`prior-tranche.md` §Adopted Doctrine);
  consistency is acceptance criterion AC-FED-7/AC-FED-8
- Object-carried architectural characteristic (closure determination §5,
  AD-RA-API-4-CLOSURE-01): Identity, Authority, Evidence, Lineage, Type,
  Relationship, Capability, Compatibility reside as declarations carried
  by Registry Objects — observed characteristic constraining federation
  model candidates (no new structural layer may be invented without
  evidence)

## Constraints

- OC-01 binding (R-FED-1): FC-NEUTRAL-1; FP-1..FP-4 prohibited primitives; FH-1/FH-2; FFP-1..FFP-8 only authorised opening primitives (programme-history/AUTHORITY-RA-FED-5-OC-01.md)
- OC-01A binding (R-FED-2): FR-1/FR-2; CFR-1..CFR-6; CFR-T1 (programme-history/AUTHORITY-RA-FED-5-OC-01A.md)
- OC-01B binding (R-FED-3): FG-1..FG-4; FF-1..FF-8; FFT-1..FFT-3 (programme-history/AUTHORITY-RA-FED-5-OC-01B.md)
- Mandatory gates (OC-01 §7/§8/§9; commission §4): FED-Q1; CL-1..CL-8; MESH-1; CRI-LT-1 — failure of any gate = presumption of rejection
- FR-CRI-1 binding (R-FED-4): locality analysis permitted, CRI-1 disposition prohibited (programme-history/AUTHORITY-RA-FED-5-CRI-1-RULING-01.md)
- Standing pauses carried in force unlifted (A1 "No Pause Required"; prior-tranche.md §Standing Pauses): B1 (ADR-RX-01 no-implementation pause), B2, B3, B4, B5 (XM8 freeze), B6 (HITL-3 sentinels), B7 (protected areas approval-gated; archive/ always protected), B8 (ECOS-F pauses; Lattice DF-B/DF-C uncommissioned), B9 (additive baseline; historical records never edited)
- Programme constraints (programme-charter.md / programme-completion-model.md): tranche sequential (RA-FED:5 follows RA-API:4); deliverables are ratified specification artefacts, not implementations; Nothing Operational / Nothing Production Proven while B1 stands
- Activation boundaries: governance operation only at opening; no source-code or implementation artefact modification; other tranches' records untouched; anti-bleed session-log placement rule

## Opportunities

- AGENDA-01 working sequence (RA-FED:5-AGENDA-01 §11): Federation Unit → Propagation Model → Locality & Resolution → Convergence → Cross-Language Validation — commission planning guidance, non-binding; may be adopted as a working structure if evidence supports it (Source: Discovered — pre-commission planning)
- AGENDA-01 §12 convergence hypothesis: FQ-1, FQ-2 and CRI-1 may be different perspectives on one underlying architectural problem — determining whether they converge or diverge may be the first substantial task (Source: Discovered — Authority observation; analysis opportunity only, CRI-1 disposition stays routed)
- PRE-2 §8 propagation-as-visibility reading and PRE-3 AV-2 visibility model: quiet doctrinal support exists (INV-4, RL-6, AD-1 avoid replication) — an evaluation lens for FQ-AU-3/FQ-AV-1, not an adopted position (Source: Discovered)
- Convergence semantics: "equivalent understanding vs replica equality" (FQ-AU-4/FQ-AV-4) as a framing device for D-16 (Source: Discovered)

None of the above are closure obligations (decor-model §3).

## Risks

- Terminology collision: two FH numbering schemes coexist — OC-01 FH-1/FH-2 are exchange/participation *principles*; commission §10 FH-1..FH-5 are testable *hypotheses*. Citing without qualification risks contradictory doctrine (Source: records; Mitigation: cite with source qualifier — OC-01 FH-x vs commission FH-x; R-FED-5)
- Premature propagation doctrine: authoring "the Registry propagates/transfers state" as settled language before FQ-1 is resolved would silently adopt a candidate (Source: PRE-1 opening position; Mitigation: R-FED-5 no-candidate-assumed ruling; deliverables written as candidate evaluation, not doctrine)
- CRI-1 silent disposition: federation findings on locality/visibility/resolution could implicitly close CRI-1 (Source: FR-CRI-1 §6 Failure Mode A; Mitigation: R-FED-4; implications recorded + routed to CRI-1 Reconciliation)
- Working-state drift recurrence: working-state markers were left stale across three transitions (RA-REL:3, RA-API:4 openings/closures) (Source: A3 determination; Mitigation: R-FED-7 — markers maintained at every transition this tranche; drift record preserved in tranche-open-report)
- Scope collapse risk: FQ-1/FQ-2/CRI-1 may be one problem (AGENDA-01 §12) — treating them as separable when they are not could produce an incoherent model; treating them as one could drag the tranche into CRI-1 disposition (Mitigation: R-FED-4 routing discipline; AGENDA-01 Group C locality mapping recorded, not actioned)
- Conformance-framework coverage risk: CL-1..CL-8/MESH-1/CFR-T1/FFT-1..3 are conformance tests for implementations, but no implementation exists (B1 unlifted) — the tranche can only establish conformance as an architectural property, not empirically verify it (Source: B1; Mitigation: record as architectural-evidence evaluation; CRI-LT-1 remains a standing future evaluation)
- Governance risk: commission deliverable names (D-14/D-15/D-16 filenames) differ from the tranche-map's programme-map outputs estimate (`registry-federation-v1.md` etc.) (Source: records; Mitigation: commission governs; map row annotated at opening; difference recorded, not silently overwritten)
