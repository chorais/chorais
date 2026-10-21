# ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation

```text
Work unit:      ECOS-C:6 (canonical identifier, FM-M2 / trial status per C-R8)
Friendly name:  Semantic Resolution Foundation Architecture & ADR Formation
Tranche:        ECOS-C — Registry Unification & Semantic Resolution (DECOR-ECOS.3, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-20
Session:        ECOS-C-OPEN-01 (session-log.md)
Mode:           Architecture Formation, ADR Production, Design Baseline Creation
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE (artefacts authored; ADR ratification pending authority)
Predecessors:   ECOS-C:1 (Registry-Family Census) · ECOS-C:1:A (Resolution Authority & Termination Analysis) ·
                ECOS-C:1:B (Resolution Convergence & RegistryHub Participation Assessment) ·
                ECOS-C:2 (Semantic Resolution Model Assessment) ·
                ECOS-C:3 (Trait Resolution & Identity Freeze Assessment) ·
                ECOS-C:4 (RegistryHub Role & O3 Responsibility Determination) ·
                ECOS-C:5 (O3 Posture Assessment & Future-Scope Classification — ACCEPTED per AD-ECOS-C-5)
```

**Constraints honored:** directive exclusions verbatim — **this unit is an architecture unit, not an implementation unit**: no code implementation; no runtime refactoring (RegistryHub, cognition, providers, plugins); no behavioural change; **no new census work; no reopening of completed findings; no implementation discovery**. **Cognition Protection Rule absolute (VT-5):** the HITL3-M estate is evidence source / reference pattern source / architectural example source only; its mechanisms (capability inference, lineage, resolution, binding, deterministic identity freeze, replay equivalence) are consumed as evidence and shall never be recorded here as evidence that cognition owns future semantic-resolution or registry architecture, that cognition should become RegistryHub, or that RegistryHub should become cognition; no migration or re-platforming proposal appears in any artefact. **VT-4:** capabilities, traits, constraints, and identity remain separate domains in every artefact; no collapse occurs and none is authorised (a change requires a dedicated ratifying ADR). **VT-6:** every ADR explicitly separates Evidence / Interpretation / Architectural Decision. **Rulings C-R1…C-R9** observed (C-R1 discipline maintained — no consolidation/unification/designation recommendations; C-R3 Single Resolution used only as interpretive lens; C-R7 C-2 remainder untouched in its DECOR status; C-R8 FM-M2 trial posture, no version-header alignment; C-R9 P-S4–P-S8 unengaged). **AD-ECOS-C-5 honored throughout:** the ratified posture matrix is restated, never re-assessed; the blueprint domain is untouched (Undefined Domain Concept — no definition, no mapping, no resolution); no criterion (a)–(g) determination is made; no remediation commissioned; no additional ECOS-C work unit self-authorised. **ADR entry posture:** all five ADRs enter as **Proposed — submitted for authority ratification** (ADR-0078 precedent — the package is produced; ratification is a separate authority act); no self-ratification. **Design docs are mutable** baselines pending authority acceptance. **Register is classification-only** — zero commissioning predicates. Read-only with respect to code and tests — no code, test, spec, grammar, or runtime writes; suite untouched (nothing executed; `tests/results/ECOS/ECOS-C/` state unchanged).

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §3 (O3/O8 verbatim), §4, §10 (R-1…R-7), §11 (criteria (a)–(g)); APPROVED WITH AMENDMENTS rulings C-R1…C-R9 (`DECOR.md` §Governance Rulings). Predecessor evidence: all seven ECOS-C records COMPLETE; ECOS-C:5 ACCEPTED (AD-ECOS-C-5). Commissioning authority act: "ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation" (2026-10-20, session-log §6) with purpose, required inputs, architectural scope, ADR candidates ADR-ECOS-C-01…05, mutable design documents DESIGN-01…05, Future Alignment Register, special investigation themes, deliverables D1–D7, verification tests VT-1…VT-7, success condition, guiding principle. |
| **DECOR** | `DECOR.md` — anchor **DECOR-ECOS.3** (ECOS-C Tranche Activation, 2026-10-20, figurativelycthulhu); rulings C-R1…C-R9 binding; Routed DECOR Items rows 1–3 (C-2 successor-input status — untouched; `inheritance_sanity.py` standing input — restated in the register only; P-5/P-8 DX routing — restated in the register only); Exit Expectations L117–129 remain the authority-determination frame — no criterion determination is made here. |
| **Work unit** | This record. Commissioned by authority directive 2026-10-20 (session-log §6). FM-M2 canonical ID `ECOS-C:6`. |
| **Evidence** | The seven predecessor records + AD-ECOS-C-5 (§4 below maps every deliverable to its consumed evidence). Zero new code claims — no new code probes were performed; every locator in the authored artefacts is inherited from a predecessor record or the AD and cited there. |
| **Reconciliation** | **PENDING** — disposition occurs at tranche reconciliation; no reconciliation claim is made here. |

---

## 1. Purpose of This Work Unit

**Directive guiding principle (verbatim):** "ECOS-C:1 through ECOS-C:5 discovered and assessed the estate. ECOS-C:6 documents and formalises the architectural foundations revealed by that evidence. It is an architecture tranche. It is not an implementation tranche."

Predecessor chain: ECOS-C:1–ECOS-C:5 established registry topology, authority model, convergence model, semantic resolution model, trait resolution model, identity-freeze model, RegistryHub role classification, and the O3 posture (AD-ratified). **ECOS-C:6 transforms that accepted evidence base into durable architectural artefacts** — ADRs, mutable design documents, architectural vocabulary, ownership boundaries, and alignment guidance — consumable by ECOS-D, ECOS-E, ECOS-F, ECOS-G, ECOS-H, and future programme work, so that future tranches align directly against ratified architectural artefacts instead of inferring intent from session logs, ECOS-C records, and narrative history.

**Foundational architectural position (directive, verbatim structure):** ECOS-C evidence supports separation of **Capabilities** ("What can this thing do?"), **Traits** ("What properties does this thing possess?"), **Constraints** ("What requirements are imposed?"), and **Identity** ("What thing was selected?"). These domains may participate in common resolution machinery but are not presently evidenced as the same semantic domain.

## 2. Method — Authoring Performed (protected-area writes, evidence-inherited)

1. **Convention reads (pre-authoring):** `docs/adr/ADR-0094-unified-stage-action-semantic-contract.md` header format (Status/Date/Anchor/Tranche/Related/Consumes/binds pattern); `docs/design/registry/registry-protected-core-vs-overrideable-surfaces.md` design-note format (Status/Scope headers, numbered sections, "Key evidence:" locator lists); `docs/adr/README.md` Important Documents list format.
2. **Numbering allocation:** `ADR-0095`–`ADR-0099` verified unused (directory listing: highest existing = ADR-0094; new-series convention `ADR-NNNN-slug.md`, 0090+). Note: ADR-0093 exists in duplicate (engine-boundary; amendment-review) — pre-existing, untouched.
3. **Consumption:** complete consumption of the seven predecessor records (per directive "Required Inputs") + AD-ECOS-C-5; every architectural claim traces to that evidence (VT-1).
4. **Authoring:** five ADRs (new-series convention), five mutable design notes, one register; `docs/design/resolution/` created as a new category folder (sanctioned by the Q9 guidance: `docs/design/registry/`, `docs/design/resolution/`, `docs/design/semantic-authority/`, `docs/design/provider-model/`).
5. **Index maintenance:** `docs/adr/README.md` Important Documents extended with ADR-0095–0099 (0072–0089 index gap untouched — pre-existing FC-4 debt, out of scope).
6. **Wording audits (VT-2/VT-3 support):** case-insensitive greps over all eleven authored artefacts for `should|must` and `recommend|consolidat|designat|promot`; every hit reviewed and accepted only in negation or decision-record context (results §6).
7. **No code probes, no test execution, no suite runs** — the evidence base is consumed as recorded.

## 3. Recorded Baseline Expectations (verbatim basis)

> "ECOS-C:6 exists to transform the accepted evidence base into durable architectural artefacts which may be consumed by: ECOS-D … ECOS-H … Future programme work. This unit is not an implementation tranche. This unit creates architecture. It does not create code." — commissioning directive (session-log §6, 2026-10-20).

> Cognition Protection Rule (verbatim): "The HITL3-M cognition estate is to be treated as: Evidence source, Reference pattern source, Architectural example source … The existence of those mechanisms SHALL NOT be interpreted as evidence that: Cognition owns future semantic-resolution architecture, Cognition owns future registry architecture, Cognition should become RegistryHub, RegistryHub should become Cognition."

> AD-ECOS-C-5 (2026-10-20): posture matrix RATIFIED (O3-R1/R3/R4/R5/O8-R1 Partially Satisfied; O3-R2 Satisfied evidence-bounded); "Blueprint Status = Undefined Domain Concept"; FS-1…FS-5 accepted; no criterion (a)–(g) ruled satisfied; criterion determinations reserved to authority.

> VT set (directive): VT-1 every architectural claim traces to ECOS-C:1–5 evidence or AD-ECOS-C-5 · VT-2 no implementation work proposed · VT-3 no runtime modification proposed · VT-4 domains remain separate unless a dedicated ADR explicitly ratifies a change · VT-5 HITL3-M cognition remains protected as evidence/reference architecture · VT-6 every ADR explicitly separates Evidence / Interpretation / Architectural Decision · VT-7 every future opportunity classified into Future ECOS / Future GOV / Future DX / Future RC / Unassigned.

> Success condition (directive): "ECOS-C:6 is successful when ECOS-C produces: Stable ADRs, Stable design baselines, Stable architectural vocabulary, Stable ownership models, Stable future alignment guidance — such that future tranches no longer need to infer architectural intent from session logs, ECOS-C records, narrative history, and may instead align directly against ratified architectural artefacts."

## 4. Deliverables — D1–D7 (file map)

| Directive deliverable | Artefact(s) | Path | Candidate mapping |
|---|---|---|---|
| **D1 — ADR Catalogue** | ADR-0095 Semantic Resolution Domains | `docs/adr/ADR-0095-semantic-resolution-domains.md` | ADR-ECOS-C-01 |
| | ADR-0096 Deterministic Selection & Identity Freeze | `docs/adr/ADR-0096-deterministic-selection-identity-freeze.md` | ADR-ECOS-C-02 |
| | ADR-0097 RegistryHub Architectural Role | `docs/adr/ADR-0097-registryhub-architectural-role.md` | ADR-ECOS-C-03 |
| | ADR-0098 Semantic Resolution Participation Model | `docs/adr/ADR-0098-semantic-resolution-participation-model.md` | ADR-ECOS-C-04 |
| | ADR-0099 Common Resolution Vocabulary | `docs/adr/ADR-0099-common-resolution-vocabulary.md` | ADR-ECOS-C-05 |
| **D2 — Architectural Vocabulary Baseline** | ADR-0099 (canonical terms with evidence anchors and "not" boundaries) + vocabulary threading in DESIGN-01–05 | `docs/adr/ADR-0099-…` + design notes | ADR-ECOS-C-05 |
| **D3 — Resolution Foundations Architecture** (DESIGN-01) | `registry-semantic-resolution-model.md` — 17-stage lifecycle, actors, E1–E12/C1–C4 convergence, information flow, binding model | `docs/design/resolution/registry-semantic-resolution-model.md` | DESIGN-01 |
| **D4 — Trait / Capability Separation Architecture** (DESIGN-02) | `trait-capability-domain-model.md` — domain inventories (capabilities; T1–T13; constraints; identity forms), interaction pattern, boundary rules, per-frame separation concerns | `docs/design/resolution/trait-capability-domain-model.md` | DESIGN-02 |
| **D5 — Identity Freeze Architecture** (DESIGN-03) | `identity-freeze-lifecycle.md` — Selection → Freeze → Persistence → Audit → Replay → Recovery stage/owner/artefact table, determinism requirements, hub boundary | `docs/design/resolution/identity-freeze-lifecycle.md` | DESIGN-03 |
| **D6 — RegistryHub Architectural Role Baseline** (DESIGN-04) | ADR-0097 (role record) + `registryhub-participation-model.md` — composition, H1–H13 responsibilities, F1–F9 non-responsibilities, lifecycle participation, convergence C1–C4, authority distribution | `docs/adr/ADR-0097-…` + `docs/design/registry/registryhub-participation-model.md` | ADR-ECOS-C-03 / DESIGN-04 |
| **D7 — Future Alignment Register** | `future-alignment-register.md` (six rows, five directive classes) + DESIGN-05 `ecos-resolution-alignment-guide.md` (per-tranche consumption ECOS-D/E/F/G/H + consumption rules) | `docs/design/resolution/future-alignment-register.md` + `docs/design/resolution/ecos-resolution-alignment-guide.md` | D7 / DESIGN-05 |

**Deliverable content summaries:**

- **ADR-0095 (ADR-ECOS-C-01):** formalises the four semantic resolution domains with the directive's definitional questions; boundary rules (capabilities declare / traits describe / constraints impose / identity addresses-and-freezes); per-role-per-use classification where a surface carries multiple domain roles; no-collapse rule (changes require a dedicated ratifying ADR); vocabulary binding into ADR-0099. Evidence: ECOS-C:4 RH-4/VT-4; ECOS-C:2 SR-2/SR-4/SR-5; ECOS-C:3 TR-3; ECOS-C:5 FS-3 (four frames); AD-ECOS-C-5 row 5.
- **ADR-0096 (ADR-ECOS-C-02):** adopts the evidenced pattern Selection → Freeze → Audit → Replay → Recovery as the deterministic-selection architecture baseline; stage/owner/artefact table from ECOS-C:4 RH-6 (selection = domain engines; freeze = orchestration/persona/admissibility; audit = frozen `RuntimeAuditRecord` + uuid5 `execution_id`; replay = harness re-derivation with `selected_*` UNSET, threshold 0.85; recovery = persisted-artefact consumption, bounded U-C1B-1); five freeze requirements; RegistryHub owns no stage; durable persistence single site (`scena/registry.py` L376–380, ECOS-E/P-6 boundary, U-C4-1); TR-10 coexistence statement. Evidence: ECOS-C:3 TR-5/TR-10; ECOS-C:4 RH-6; AD-ECOS-C-5 O3-R2.
- **ADR-0097 (ADR-ECOS-C-03):** RegistryHub classified as composite resolution substrate (thirteen evidenced responsibilities H1–H13 with key locators) and explicitly not (nine evidenced non-responsibilities F1–F9: no trait selection, no capability ranking, no persona/provider selection, no dependency arbitration, no requirement matching, no trait-expression evaluation, no selection freeze, no registration hosting, no discovery surface, no registry-of-registries); authority distribution preserved (resolution/trust/precedence/identity authority not at the hub — RH-7); **definitive-entrypoint status not settled** (O3-R4 Partially Satisfied; criterion (c) reserved to authority; four outside-accessor surfaces recorded as classified estate facts — RA-6).
- **ADR-0098 (ADR-ECOS-C-04):** participation model — 17-stage lifecycle × four-domain matrix (participation classes P/I/E/F/—; bounded stages marked U-C2-2) with per-row evidence; surface role table (Producer/Carrier/Interpreter/Arbitrator/Enforcer per SR-4); layered binding model (registration guards → evaluator pipeline fixed order → X.9 last rejection-capable gate → typed termination; no single binding authority — RA-1/RC-6); information flow origin → enrichment → interpretation → enforcement → termination (SR-7).
- **ADR-0099 (ADR-ECOS-C-05):** canonical definitions for Discovery, Resolution, Selection, Ranking, Filtering, Freeze, Replay, Capability, Trait, Constraint, Identity — each with evidenced basis and "not" boundary; Ranking recorded as defined-but-unevidenced at lookup time (U-C2-1); binding rules (precedence; extension via own ADRs); **blueprint explicitly excluded** (Undefined Domain Concept per AD-ECOS-C-5 — no definition, no synonym mapping).
- **DESIGN-01:** working model of semantic resolution — lifecycle, actor inventory (registries, substrate, hub, evaluators, X.9, precedence engine, domain engines, freeze domains, CLI, chord loader, legacy/shim), entry surfaces E1–E12 and convergence C1–C4, information flow, binding model, open bounds.
- **DESIGN-02:** domain model — definitions, evidenced inventories (capabilities; T1–T13 traits; constraints; identity forms incl. `CapabilityIdentity`, uuid5 `execution_id`), one-decision interaction pattern, boundary rules, per-frame separation concerns (cognition / registry resolution / governance / plugin), ownership boundaries.
- **DESIGN-03:** freeze lifecycle — stage/owner/artefact/consumer table with locators; determinism requirements (recorded tie-break; canonical identity; `selected_*`-UNSET re-derivation; auditable frozen record; deterministic envelope); ownership boundaries (hub owns no stage; persistence single site); coexistence property (TR-10).
- **DESIGN-04:** hub participation model — composition model, H1–H13 condensed matrix, F1–F9 non-responsibilities, lifecycle participation, convergence model, outside-accessor surfaces, authority distribution; designates nothing.
- **DESIGN-05:** alignment guide — foundations inventory; per-tranche consumption for ECOS-D/E/F/G/H (from ECOS-C:4 RH-8 + ECOS-C:5 FS-4, including the tranche-map-evidenced ECOS-H row); six consumption rules (align against artefacts not history; evidence discipline; changes are authority acts; routed-away estates stay routed; cognition protection absolute; blueprint domain closed pending authority).
- **Future Alignment Register:** six rows classified across the five directive classes — `inheritance_sanity.py` retirement (Future GOV Candidate); `registry query` usage share U-C3-3 (Future RC Candidate); O8 completion residual (Future ECOS Candidate); blueprint referent U-C5-1 (Unassigned — AD-ECOS-C-5 status restated, ADR-0064/0065/0069 noted as recorded context, not resolved); P-5/P-8 (Future DX Candidate — recorded routing restated, not re-routed); NATOS envelope alignment (Unassigned — directive theme, architectural discussion only, no recorded programme classification, classification reserved to authority). Current-ECOS rows (C-2 remainder; posture-bounding unknowns) remain in DECOR/FS-5 — not re-routed. Zero commissioning predicates. No cognition re-platform candidates (Special Treatment).

## 5. Deliverables Index

| Deliverable | Location |
|---|---|
| D1 ADR Catalogue (five ADRs, candidates mapped) | §4 table + the five `docs/adr/ADR-0095…0099-*.md` files |
| D2 Architectural Vocabulary Baseline | ADR-0099 §Decision |
| D3 Resolution Foundations Architecture | `docs/design/resolution/registry-semantic-resolution-model.md` |
| D4 Trait / Capability Separation Architecture | `docs/design/resolution/trait-capability-domain-model.md` |
| D5 Identity Freeze Architecture | `docs/design/resolution/identity-freeze-lifecycle.md` |
| D6 RegistryHub Architectural Role Baseline | `docs/adr/ADR-0097-…` + `docs/design/registry/registryhub-participation-model.md` |
| D7 Future Alignment Register (+ alignment guide) | `docs/design/resolution/future-alignment-register.md` + `ecos-resolution-alignment-guide.md` |
| Index maintenance | `docs/adr/README.md` (0095–0099 added) |

## 6. Verification Tests (VT-1…VT-7)

| VT | Requirement | Method | Result |
|---|---|---|---|
| **VT-1** | Every architectural claim traces to ECOS-C:1–5 evidence or AD-ECOS-C-5 | Authoring rule: zero new code probes; every locator inherited from a predecessor record and cited there (`<record §> <locator>` or AD row). Each ADR carries an explicit Evidence-basis section; each design note carries per-section "Key evidence" lists; deliverable summaries in §4 map claims to sources. | **PASS** |
| **VT-2** | No implementation work proposed | Wording audit over all eleven artefacts: `\bshould\b|\bmust\b` — **zero hits** in ADR-0095–0099; design-note hits reviewed, all negation context ("no sequencing recommendations", "No item is commissioned, approved, scheduled, or recommended for execution", "designates nothing"). No implementation, refactoring, commissioning, or migration language outside negations/decision-record context. | **PASS** |
| **VT-3** | No runtime modification proposed | Same audit plus scope check: no code/schema/envelope/grammar implementation language anywhere; the NATOS theme is recorded as Unassigned with the directive's explicit no-implementation scope quoted; every ADR carries a "Boundaries and non-goals" section with runtime exclusions. | **PASS** |
| **VT-4** | Capabilities, traits, constraints, identity remain separate domains unless a dedicated ADR explicitly ratifies a change | ADR-0095 formalises the separation and binds the no-collapse rule; the ADR-0098 matrix keeps the four domains as separate columns in every stage row; no artefact merges or re-scopes any domain; ADR-0099 definitions carry "not" boundaries. | **PASS** |
| **VT-5** | HITL3-M cognition remains protected as evidence/reference architecture | All five ADRs carry an explicit cognition boundary statement in Boundaries/non-goals; DESIGN-01–04 and the register carry Cognition Protection statements; the register's special-treatment note records zero cognition re-platform candidates; no migration/re-platforming/ownership-shift proposal exists in any artefact. | **PASS** |
| **VT-6** | Every ADR explicitly separates Evidence / Interpretation / Architectural Decision | Each of ADR-0095–0099 carries three marked sections: "Evidence basis (VT-6)", "Interpretation (VT-6)", "Decision (VT-6)"; decision sections contain only formalisations of the interpreted evidence. | **PASS** |
| **VT-7** | Every future opportunity classified into Future ECOS / Future GOV / Future DX / Future RC / Unassigned | Register audit: six rows, each carrying exactly one directive class (GOV ×1, RC ×1, ECOS ×1, DX ×1, Unassigned ×2); zero commissioning predicates; Current-ECOS rows left in DECOR/FS-5 with the non-re-routing note; no recommendation that work be executed. | **PASS** |

## 7. Success-Condition Check (directive)

| Directive requirement | Recorded answer |
|---|---|
| Stable ADRs | Five ADRs authored at the allocated numbers 0095–0099, header format matching the 0094-series convention, candidates ADR-ECOS-C-01…05 mapped in each header — **status Proposed, awaiting authority ratification** (ADR-0078 precedent; ratification is an authority act and has not occurred) |
| Stable design baselines | Five mutable design notes at the sanctioned category paths (`docs/design/resolution/` created; DESIGN-04 in the existing `docs/design/registry/`), each declaring mutability and the governance path for amendments |
| Stable architectural vocabulary | ADR-0099 eleven-term baseline with evidence anchors and "not" boundaries; threaded through all design notes |
| Stable ownership models | ADR-0096 freeze-chain ownership table; ADR-0097/DESIGN-04 hub responsibility/non-responsibility and authority distribution; DESIGN-02 §7 ownership boundaries — all owner/host/consumer/authority-separated per C-R6 |
| Stable future alignment guidance | DESIGN-05 per-tranche consumption map (ECOS-D/E/F/G/H) + six consumption rules; D7 register with classes and zero commissioning |
| "Future tranches no longer need to infer architectural intent from session logs …" | Achieved at artefact level: the architectural content of ECOS-C:1–5 + AD-ECOS-C-5 is now expressed in the five ADRs and five design notes; the ratified state arrives with authority ratification/acceptance of those artefacts |
| Zero implementation / zero ADR amendments to existing ADRs / blueprint untouched / cognition protected | Confirmed: no existing ADR content amended (README index lines added only); blueprint domain untouched (Undefined Domain Concept restated, not resolved); cognition protected in every artefact |

## 8. Unknowns

No new code unknowns were created — this unit performed no code probes. All sixteen ECOS-C unknowns are carried unchanged: U-C1-1, U-C1-2, U-C1-3, U-C1A-2, U-C1B-1, U-C2-1, U-C2-2, U-C2-3, U-C2-4, U-C3-1, U-C3-2, U-C3-3, U-C3-4, U-C4-1, U-C4-2, U-C5-1. The register's Unassigned rows (blueprint referent; NATOS envelope alignment) restate existing classification posture rather than new unknowns; U-C5-1's disposition remains AD-ECOS-C-5's ruling (Undefined Domain Concept, pending future authority interpretation).

## 9. Consistency Verification

| # | Claim | Primary basis | Cross-check | Result |
|---|---|---|---|---|
| 1 | ADR numbers 0095–0099 were unused at authoring | Directory listing (`docs/adr/`): highest existing = ADR-0094; glob `*009*` inventory | New-series convention 0090+ follows the observed 0090–0094 pattern | PASS |
| 2 | ADR header conventions match the recorded series pattern | ADR-0094 header (Status/Date/Anchor/Tranche/Related/Consumes) | All five new ADRs carry the same metadata block + candidate mapping + Filed footer | PASS |
| 3 | Posture restatements match AD-ECOS-C-5 verbatim intent | AD-ECOS-C-5 rows 1–2 | ADR-0097 (O3-R4 Partially Satisfied; convergence Proven / definitive Not Yet Proven); ADR-0096 (O3-R2 Satisfied evidence-bounded); no artefact re-assesses or upgrades any posture row | PASS |
| 4 | Blueprint domain untouched | AD-ECOS-C-5 row 2 (Undefined Domain Concept) | ADR-0099 explicitly excludes the term; register row 4 restates the AD ruling and notes ADR-0064/0065/0069 as recorded context only; no definition or mapping created | PASS |
| 5 | Domain separation maintained everywhere | ECOS-C:4 VT-4; ECOS-C:5 FS-3; AD-ECOS-C-5 row 5 | ADR-0095 §Decision 3–4; ADR-0098 matrix columns; ADR-0099 "not" boundaries; DESIGN-02 §5 | PASS |
| 6 | Register restates FS-5 future-class rows without amendment; adds only directive-theme rows | ECOS-C:5 §4.12 (AD-accepted) | Register §1 out-of-scope note for Current-ECOS rows; rows 1–5 restate recorded classifications/routings verbatim in intent; row 6 (NATOS) is a new directive-theme row honestly classed Unassigned | PASS |
| 7 | Wording discipline (C-R1) across authored artefacts | §6 audit greps | Zero `should/must` in ADR-0095–0099; all other hits in negation or decision-record context | PASS |
| 8 | No self-ratification | ADR-0078 precedent | All five ADRs status "Proposed — submitted for authority ratification"; design notes "awaiting authority acceptance"; trailers state ratification is an authority act | PASS |
| 9 | Code/test estate untouched | §2 method item 7 | No code, test, spec, grammar, or runtime writes; nothing executed; `tests/results/ECOS/ECOS-C/` unchanged; the 0072–0089 README index gap (pre-existing FC-4 debt) untouched | PASS |
| 10 | Commissioning boundary respected | AD-ECOS-C-5 ("no additional ECOS-C work unit authorised" — ECOS-C:6 itself being the commissioned unit) | Only the commissioned unit executed; C-2 remainder untouched (DECOR row 1 status); no criterion determination; no remediation; no reconciliation claim | PASS |

---

**Status: COMPLETE — the five ADRs authored at `docs/adr/` (ADR-0095–0099); RATIFIED per AD-ECOS-C-R1…R5 (2026-10-21), without amendments (see §Authority Disposition below).** The ECOS-C architectural baseline ADR-0095–0100 is fully ratified; design baselines' acceptance and any designation arising from them remain authority matters. Reconciliation: **COMPLETE** (2026-10-21 — session-log §9; reconciliation report; Option C recommended, ADR-ratification condition discharged); tranche closure remains an unexercised authority decision.

---

## Authority Disposition — ADR-0095–0099 Ratification (AD-ECOS-C-R1…R5, 2026-10-21)

Ruling received from **figurativelycthulhu** (Tech Lead) ratifying the five ADRs authored under this work unit. Authority Records: **AD-ECOS-C-R1** … **AD-ECOS-C-R5**; disposition type: *Ratified* (each, without amendments). Recorded verbatim-structured at session-log §10 (full reviewed-together inputs, ratified findings, and authority notes per act — R1 reviewed together with ECOS-C:2, ECOS-C:3, ECOS-C:6, and ECOS-C:6:C).

| Act | ADR | Disposition | Ratified essence |
|---|---|---|---|
| AD-ECOS-C-R1 | ADR-0095 Semantic Resolution Domains | **RATIFIED** | Capability, Trait, Constraint, Identity = distinct architectural domains; domain interaction ≠ domain equivalence; no-collapse rule adopted as binding architectural guidance. Creates no implementation work, no runtime obligation, no domain-merger authority; future domain changes require a dedicated ratifying ADR. |
| AD-ECOS-C-R2 | ADR-0096 Deterministic Selection & Identity Freeze | **RATIFIED** | Selection → Freeze → Audit → Replay → Recovery accepted as the evidenced architectural pattern; deterministic selection, deterministic identity generation, deterministic freeze, replay equivalence, recovery participation ratified as the architectural baseline. Identity Freeze is an architectural pattern — current implementations evidence but do not exclusively define it. |
| AD-ECOS-C-R3 | ADR-0097 RegistryHub Architectural Role | **RATIFIED** | RegistryHub ratified as Composition Layer, Convergence Surface, Access Surface, Hosting Surface, Enforcement Participant; **not** ratified as Primary Authority, Identity Authority, Semantic Authority, or Selection Authority. Authority ≠ Hosting ≠ Consumption ≠ Enforcement — architecturally distinct concerns. |
| AD-ECOS-C-R4 | ADR-0098 Semantic Resolution Participation Model | **RATIFIED** | Participation model spanning Discovery → Resolution → Selection → Freeze → Audit → Replay → Recovery and the recorded domain participation mappings ratified; participation does not imply ownership — describes where domains interact, not which domains govern. |
| AD-ECOS-C-R5 | ADR-0099 Common Resolution Vocabulary | **RATIFIED** | Eleven-term vocabulary (Discovery, Resolution, Selection, Filtering, Ranking, Freeze, Replay, Capability, Trait, Constraint, Identity) ratified as the ECOS semantic-resolution baseline; **Blueprint remains an Undefined Domain Concept** — ADR-0099 shall not be interpreted as defining the term; future interpretation remains an authority-reserved act. |

**Companion note AN-ECOS-C-01** (Criterion (d) Interpretation Guidance) was issued alongside the ratifications and is recorded separately per the Authority's instruction — see session-log §10, AN-ECOS-C-01 subsection: the absence of validation artefacts in `tests/results/ECOS/ECOS-C/` shall not, by itself, be interpreted as evidence that semantic capability-aware resolution behaviour was absent; criterion (d) evaluation is guided thereby but remains reserved to Authority.

**Executor execution of the acts (2026-10-21):** ADR-0095–0099 header Status lines updated Proposed → **Ratified — AD-ECOS-C-R1…R5** and Filed footers updated to the ratified convention (no amendments were directed; no ADR body text altered); reconciliation-report Addendum (2026-10-21, post-reconciliation) appended and synced to the staging mirror `.fugue/state/tranche-reconcile-report.md`; suite untouched (`tests/results/ECOS/ECOS-C/` state unchanged); zero new unknowns (sixteen carried).

Authority Disposition: COMPLETE. Session log: §10 (authority disposition record). The record body above is unchanged; this section records the disposition taken elsewhere and neither re-opens nor amends any finding of record.