# ECOS-C:6:B — ADR-0100 Architectural Identity Model

```text
Work unit:      ECOS-C:6:B (continuance of ECOS-C:6:A, FM-M2 / trial status per C-R8)
Friendly name:  ADR-0100 — Architectural Identity Model
Tranche:        ECOS-C — Registry Unification & Semantic Resolution (DECOR-ECOS.3, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-21
Session:        ECOS-C-OPEN-01 (session-log.md)
Mode:           ADR Authoring
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE (ADR-0100 authored; RATIFIED WITH AMENDMENTS per AD-ECOS-C-6-B, 2026-10-21 — amendments A1–A5 incorporated)
Predecessors:   ECOS-C:6:A (Identity Model Evidence Collection & Architectural Framing —
                PRIMARY evidence source) · ECOS-C:3 (Trait Resolution & Identity Freeze
                Assessment) · ECOS-C:4 (RegistryHub Role & O3 Responsibility Determination) ·
                ECOS-C:5 (O3 Posture Assessment — ACCEPTED per AD-ECOS-C-5) ·
                ECOS-C:1, ECOS-C:1:A, ECOS-C:1:B, ECOS-C:2, ECOS-C:6 (inherited chain —
                reached through ECOS-C:6:A, not directly consumed) ·
                ADR-0095–0099 (consumed as commissioned inputs, Proposed) ·
                AD-ECOS-C-5 · ADR-0058 Scena Lifecycle Contract (Accepted) ·
                ADR-0059 Scena Retention Policy Specification (Accepted)
```

**Constraints honored:** directive mode verbatim — **"This ADR is a ratifiable architecture record."** observed throughout: it is not a design document, schema proposal, implementation proposal, runtime roadmap, RegistryHub enhancement, query-language proposal, or trait-resolution engine proposal, and none of those artefacts were authored. **"NO OTHER SOURCES. NO NEW CENSUS WORK. NO CODE INVESTIGATION. NO REOPENING OF ECOS-C FINDINGS."** — the only sources consumed are the directive's listed inputs (§2); zero estate greps, zero code probes, zero test execution; every locator in the ADR is inherited through ECOS-C:6:A §4 and cited there. **Identity Domain Rule:** the mandatory statement appears verbatim in ADR-0100 Decision 2 — *"Capabilities answer what something can do. Traits answer what properties something possesses. Constraints answer what is required. Identity answers what thing was selected."* — and ADR-0095 separation is preserved; identity is never collapsed into capability, trait, or constraint. **No-collapse rule (binding):** ADR-0100 Decision 3 records Identity ↔ Capability / Trait / Constraint as relationships, not mergers, and explicitly prohibits future readers from interpreting `CapabilityIdentity` — an identity form that *carries* capability fields — as proof that identity and capability are identical domains. **RegistryHub boundary:** ADR-0097's posture is consumed and restated only — identity access host, identity carrier, provenance host evidenced; identity authority (RH-7) and identity freeze ownership (F8) not evidenced; no redesign or enhancement language anywhere in the ADR. **Cognition Protection Clause:** the mandatory statement appears verbatim in the ADR Cognition Boundary section — *"The existence of identity forms within cognition does not establish cognition as the owner of the architectural identity domain."* — and HITL3-M remains evidence source / example source / pattern source with no migration or ownership-transfer language. **Mandatory ADR discipline:** Evidence / Interpretation / Decision held separate (VT-6 audit); not intermingled. **Rulings C-R1…C-R9** observed (C-R1 wording discipline audited §6; C-R3 Single Resolution used only as the interpretive lens in the ADR Interpretation section; C-R7 C-2 remainder untouched in its DECOR status; C-R8 FM-M2 trial posture, no version-header alignment; C-R9 P-S4–P-S8 unengaged). **AD-ECOS-C-5 honored throughout:** the ratified posture matrix is consumed as an input, never re-assessed; the blueprint domain is untouched (Undefined Domain Concept — not referenced in the ADR); no criterion (a)–(g) determination is made; no remediation commissioned; no additional ECOS-C work unit self-authorised. **ADR entry posture:** ADR-0100 enters **Proposed** — *"Proposed — submitted for authority ratification (ECOS-C:6:B; awaiting authority act)"* — no self-ratification; ratification is an authority act (ADR-0078 precedent; ECOS-C:6 entry-posture pattern). **Protected-area writes:** limited to the commissioned ADR (`docs/adr/ADR-0100-architectural-identity-model.md`) and the one-line README Important Documents index entry — approval-gated per the recorded Q9 guidance, and this unit is the commissioned ADR-production act. Read-only with respect to code and tests — suite untouched (`tests/results/ECOS/ECOS-C/` state unchanged).

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §3 (O3/O8 verbatim), §4, §10 (R-1…R-7), §11 (criteria (a)–(g)); APPROVED WITH AMENDMENTS rulings C-R1…C-R9 (`DECOR.md` §Governance Rulings). Predecessor evidence: eight ECOS-C records COMPLETE; ECOS-C:5 ACCEPTED (AD-ECOS-C-5); ECOS-C:6 artefacts authored (ADR-0095–0099 Proposed); ECOS-C:6:A COMPLETE (framing record, D1–D7). Commissioning authority act: "ADR-0100 — Architectural Identity Model" (2026-10-21, session-log §6) with ADR intent 1–9, the ten identity categories, architectural findings AF-1…AF-6, RegistryHub boundary, Cognition Protection Clause, no-collapse rule, future boundaries, required sections 1–12, mandatory Evidence/Interpretation/Decision discipline, verification tests VT-1…VT-8, and success condition. |
| **DECOR** | `DECOR.md` — anchor **DECOR-ECOS.3** (ECOS-C Tranche Activation, 2026-10-20, figurativelycthulhu); rulings C-R1…C-R9 binding; Routed DECOR Items rows 1–3 unchanged (C-2 successor-input status — untouched; `inheritance_sanity.py` standing input — untouched; P-5/P-8 DX routing — untouched); Exit Expectations remain the authority-determination frame — no criterion determination is made here. |
| **Work unit** | This record. Commissioned by authority directive 2026-10-21 (session-log §6). FM-M2 canonical ID **ECOS-C:6:B**, continuance of ECOS-C:6:A. Directive label recorded verbatim as *"WORK UNIT: ECOS-C:B - Countinuance of ECOS-C:6:A"* — a typo'd label ("ECOS-C:B", "Countinuance") noted honestly; the canonical ID ECOS-C:6:B is used throughout. |
| **Evidence** | Primary: `ECOS-C-6-A-IDENTITY-MODEL-EVIDENCE-COLLECTION-ARCHITECTURAL-FRAMING.md` (D1–D7 framing; the sole source of every identity locator in the ADR). Supporting: ECOS-C:3, ECOS-C:4, ECOS-C:5 + AD-ECOS-C-5, ADR-0095–0099 (Proposed — consumed as commissioned inputs), ADR-0058/ADR-0059 (Accepted). Deliverable: `docs/adr/ADR-0100-architectural-identity-model.md` (§4 below maps it section by section). |
| **Reconciliation** | **PENDING** — disposition occurs at tranche reconciliation; no reconciliation claim is made here. |

---

## 1. Purpose of This Work Unit

ECOS-C:6:A consolidated the identity domain from recorded evidence: twelve identity forms (F1–F12), an eleven-responsibility model, an eight-stage evidenced lifecycle, a freeze participation map, interaction models, governance and RegistryHub interactions, and a six-class stability model — all classified with inherited locators and zero new census work. Its future-concerns register (D7, IM-10) classified the formalisation of that framing as a dedicated identity-domain ADR — **Future ECOS Candidate row 1**, the sanctioned extension path under the ADR-0095 no-collapse rule.

**The Authority adopted that register row by commissioning ECOS-C:6:B**: using ECOS-C:6:A as the primary evidence source, produce ADR-0100 establishing the **Architectural Identity Model** for Chorais — a ratifiable architecture record that formalises the identity concepts already evidenced across registry resolution, semantic resolution, deterministic selection, identity freeze, replay, governance, provenance, and recovery, without introducing implementation changes. The directive's ADR intent: (1) what identity is; (2) what identity is not; (3) which forms of identity are architecturally recognised; (4) how identity participates in resolution; (5) in freeze; (6) in governance; (7) in replay; (8) in recovery; (9) architectural boundaries for future programmes.

**Success condition (directive):** a future engineer can answer what identity is, which identities exist, why multiple identities exist, how identities participate in resolution, freeze, replay, and governance, what role RegistryHub plays, what role cognition plays, and what boundaries hold — **without reading ECOS-C:1 through ECOS-C:6:A history records**.

## 2. Method — Consumption Performed (ADR authoring from the directive source list)

1. **Complete consumption (directive inputs, no others):** PRIMARY — `ECOS-C-6-A-IDENTITY-MODEL-EVIDENCE-COLLECTION-ARCHITECTURAL-FRAMING.md`; SUPPORTING — ECOS-C:3, ECOS-C:4, ECOS-C:5 + AD-ECOS-C-5, ADR-0095–0099 (Proposed, consumed as commissioned inputs), ADR-0058/ADR-0059 (Accepted). No other sources were opened.
2. **Numbering verification (pre-authoring):** glob `docs/adr/*0100*` returned no matches; highest existing ADR was ADR-0099 — ADR-0100 assigned as directed.
3. **Series conventions:** header metadata block (Status/Date/Anchor/Tranche/Directive/Consumes/Related) and section skeleton mirrored from ADR-0095/ADR-0096 — Context → Evidence basis → Interpretation → Decision → Boundaries and non-goals → body sections → Consequences → Future concerns → Alternatives considered → References → Filed footer.
4. **Authoring:** the twelve directive-required sections written in order; the ten identity categories mapped from the twelve ECOS-C:6:A forms without invention; AF-1…AF-6 each anchored to ECOS-C:6:A sections; the two mandatory verbatim statements placed exactly (Decision 2; Cognition Boundary blockquote); Evidence/Interpretation/Decision held separate.
5. **README index maintenance:** one bullet added to `docs/adr/README.md` `## Important Documents` after the ADR-0099 line.
6. **Wording audits (VT support):** case-insensitive greps over the ADR, this record, and the session-log entry for `\bshould\b|\bmust\b` and `recommend|consolidat|designat|promot`; every hit reviewed and accepted only in verbatim-quote, negation, or decision-record context (results §6).
7. **No new census work:** zero estate greps, zero code probes, no test execution, no reopening of completed findings — the sixteen ECOS-C unknowns are carried unchanged (§8).

## 3. Recorded Baseline Expectations (verbatim basis)

> "This ADR is a ratifiable architecture record. It is NOT: a design document, a schema proposal, an implementation proposal, a runtime roadmap, a RegistryHub enhancement, a query-language proposal, a trait-resolution engine proposal." … "NO OTHER SOURCES. NO NEW CENSUS WORK. NO CODE INVESTIGATION. NO REOPENING OF ECOS-C FINDINGS." — commissioning directive (IMPORTANT block).

> Identity Domain Rule (verbatim): "ADR-0100 MUST preserve ADR-0095. Identity remains a separate semantic domain. Identity is NOT: Capability, Trait, Constraint."

> Mandatory statements (verbatim): "Capabilities answer what something can do. Traits answer what properties something possesses. Constraints answer what is required. Identity answers what thing was selected." · "The existence of identity forms within cognition does not establish cognition as the owner of the architectural identity domain."

> No-collapse rule (verbatim): "The ADR shall establish: Identity ↔ Capability, Identity ↔ Trait, Identity ↔ Constraint as relationships. Not mergers. The ADR shall explicitly prohibit future readers from interpreting: CapabilityIdentity as proof that identity and capability are identical domains."

> RegistryHub boundary (verbatim): "RegistryHub is: identity access host, identity carrier, provenance host. RegistryHub is not evidenced as: identity authority, identity freeze owner. No redesign language. No enhancement language."

> Architectural findings to formalise (verbatim headings): AF-1 Identity Is A First-Class Architectural Domain · AF-2 Identity Is Distributed · AF-3 Identity Is Layered · AF-4 Identity Is Deterministic · AF-5 Identity Freeze Creates Architectural Stability · AF-6 Identity Equality Is A Replay Primitive ("re-derive ↓ compare ↓ validate equivalence rather than replay stored execution blindly").

> Future boundaries (verbatim): "These may be referenced as future concerns only. No architecture beyond evidenced findings. NO solution design. NO query language. NO schema. NO implementation plan."

> Mandatory ADR discipline (verbatim): "Separate clearly into: Evidence, Interpretation, Decision. Do not intermingle them."

> Success condition (verbatim, tail): "…without reading ECOS-C:1 through ECOS-C:6:A history records."

## 4. Deliverable Map — ADR-0100 (`docs/adr/ADR-0100-architectural-identity-model.md`)

| ADR-0100 section | Content recorded |
|---|---|
| Header metadata | Status **Proposed** — "submitted for authority ratification (ECOS-C:6:B; awaiting authority act)"; Date 2026-10-21; Anchor DECOR-ECOS.3; Directive line records ECOS-C:6:B as continuance of ECOS-C:6:A and as the ECOS-C:6:A D7 register row 1 adopted by commissioning; Consumes/Related links to the full directive source list. |
| Context | Why the ADR exists: identity evidenced everywhere in ECOS-C but always as a distributed concept; ECOS-C:6:A consolidated it; its D7 register row 1 is adopted here by commissioning; purpose is that future engineers answer identity questions against this record instead of re-reading ECOS-C:1–6:A history. |
| Evidence basis (VT-1) | Every claim traced to ECOS-C:6:A §4 with inherited locators (all twelve forms, eleven responsibilities, lifecycle, freeze map, governance surfaces, hub posture, stability model, domain posture); grounding hierarchy recorded honestly — ECOS-C evidence + AD-ECOS-C-5 + ADR-0058/0059 (Accepted) carry ratified anchors; ADR-0095–0099 cited as consumed commissioned inputs in Proposed status. |
| Interpretation (VT-6) | Identity as a layered, distributed, deterministic family rather than a single identifier; multiple forms coexisting is not fragmentation (C-R5 lessons applied); read through the Single Resolution lens (C-R3, interpretive only): many identity forms, one deterministic identity discipline. |
| Architectural Findings | AF-1 first-class domain · AF-2 distributed (no single authority) · AF-3 layered (five layers) · AF-4 deterministic (selection/derivation/hashing/freeze — not wall-clock; GRE-01) · AF-5 freeze creates architectural stability · AF-6 identity equality is the replay primitive — each with ECOS-C:6:A anchors. |
| Architectural Decision (VT-6) | Six decisions: (1) identity formalised as a first-class domain through the ten categories; (2) domain rule ratified verbatim; (3) no-collapse rule binding with the explicit `CapabilityIdentity` prohibition; (4) participation model adopted; (5) RegistryHub relationship and cognition boundary ratified as recorded (consumed, not altered); (6) no implementation authorised or proposed. |
| Boundaries and non-goals | Six bullets: no implementation/runtime change; no schema/identifier format/hashing spec beyond recorded evidence; no query language/engine/dependency grammar; no RegistryHub redesign/enhancement/designation; no cognition redesign/migration/ownership transfer; future concerns recorded as concerns only. |
| Identity Categories | Ten-category table (Registry, Category, Provenance, Scena, Execution, Selection, Invocation, Capability, Lineage, Dependency) mapped from F1–F12 without invention — F5 folds into Scena Identity as its derivation substrate; F7 and F11 fold into Selection Identity; fold stated in the table intro; Purpose / Scope / Authority / Participation recorded separately per category (C-R6). |
| Identity Participation Model | Six participation accounts: Resolution (identity-keyed lookup E; resolution I/F; execution routing E; identity-then-validate substrate), Freeze (participants vs created-by-freeze; three sites; ownership never the hub), Governance (eight evidenced surfaces; authority distributed), Replay (AF-6 re-derivation), Recovery (durable single site, bounded U-C4-1), Retirement (not evidenced — future concern). |
| RegistryHub Relationship | ADR-0097/ECOS-C:4 posture restated only: access host + carrier + provenance host evidenced; identity authority (RH-7), freeze ownership (F8), and traits→identity verb not evidenced; "No redesign language and no enhancement language appear in this ADR." |
| Cognition Boundary | HITL3-M as evidence/example/pattern source; the mandatory statement verbatim as blockquote; persona-domain authority recorded as evidenced without elevation; capability-binding vs lineage-freeze distinction noted as load-bearing for ADR-0095 separation; no migration or ownership transfer. |
| Consequences | Positive (durable ratifiable model; future tranches align against the record), costs/risks (none at runtime; documentation-alignment cost), open bounds carried unchanged (U-C4-1, U-C2-2, U-C1B-1, U-C2-1, U-C1-1) — the ADR resolves none of them. |
| Future Concerns | The four directive items as concerns only: cross-domain identity correlation surfaces; identity retirement lifecycle absence; identity-model evolution (via dedicated ratifying ADR under the no-collapse rule); future trait-request → identity-outcome architecture. |
| Alternatives considered | Three rejected alternatives: single unified identifier (contradicts AF-2/AF-3); naming RegistryHub the identity authority (contradicts RH-7); deferring formalisation (contradicts both success conditions). |
| References | ECOS-C:6:A (primary), ECOS-C:3/4/5, ADR-0095–0099, ADR-0058/0059, and the ECOS-C:6 design notes (`identity-freeze-lifecycle.md`, `trait-capability-domain-model.md`) — relative links. |
| Filed footer | "Status Proposed — ratification is an authority act and has not occurred." |

**README index:** `- [ADR-0100 Architectural Identity Model](ADR-0100-architectural-identity-model.md)` added after the ADR-0099 bullet in `docs/adr/README.md` `## Important Documents`.

## 5. Deliverables Index

| Deliverable | Location |
|---|---|
| ADR-0100 Architectural Identity Model (the commissioned ADR, Proposed) | `docs/adr/ADR-0100-architectural-identity-model.md` (§4 maps every section) |
| README Important Documents index entry | `docs/adr/README.md` (one line, after ADR-0099) |
| Governance record (this document) | `ECOS-C-6-B-ARCHITECTURAL-IDENTITY-MODEL-ADR.md` (this directory) |
| Session-log §6 entry | `session-log.md` §6 (ECOS-C:6:B block) |

## 6. Verification Tests (VT-1…VT-8, directive numbering)

| VT | Requirement | Method | Result |
|---|---|---|---|
| **VT-1** | All identity claims trace to ECOS-C:6:A | Authoring rule: zero new code probes; every ADR locator inherited through ECOS-C:6:A §4 and cited there. Grounding hierarchy recorded in the ADR Evidence basis: ECOS-C evidence + AD-ECOS-C-5 + ADR-0058/0059 (Accepted) carry ratified anchors; **ADR-0095–0099 are consumed as commissioned inputs in Proposed status** — cited as inputs, never presented as ratified baselines. | **PASS** |
| **VT-2** | Identity remains separate from capability, trait, and constraint domains | ADR Decision 2 ratifies the domain-rule statement verbatim; the ten categories classify identity forms *carrying* capability/trait-like fields as identity forms; no section redefines identity as another domain's concept. | **PASS** |
| **VT-3** | No implementation proposals | ADR Decision 6 + Boundaries and non-goals; wording audit (§2 item 6): `should/must` hits confined to verbatim directive quotes (§3 here); `recommend/consolidat/designat/promot` hits confined to negation or decision-record context ("no redesign", "no enhancement", "prohibited", "not authorised"). No implementation, commissioning, or migration language outside those contexts. | **PASS** |
| **VT-4** | No schema definitions | ADR Boundaries bullet 2: no schema, identifier format, hashing specification, or data model defined beyond what the evidence already records; the ten categories classify evidenced forms without introducing new formats. | **PASS** |
| **VT-5** | No query language | ADR Boundaries bullet 3: no query language, trait-resolution engine, or dependency grammar created anywhere in the ADR. | **PASS** |
| **VT-6** | No RegistryHub redesign | ADR RegistryHub Relationship restates ADR-0097/ECOS-C:4 posture only (access host / carrier / provenance host; not authority RH-7; not freeze owner F8; no traits→identity verb) and closes with the no-redesign/no-enhancement sentence; wording audit corroborates. | **PASS** |
| **VT-7** | No cognition redesign | ADR Cognition Boundary: mandatory statement verbatim; HITL3-M remains evidence/example/pattern source; no re-platforming, migration, relocation, or ownership-shift language anywhere. | **PASS** |
| **VT-8** | All future items remain concerns, not recommendations | ADR Future Concerns: the four directive items recorded under the header "concerns only — no solution design, no architecture beyond evidenced findings"; ADR Boundaries bullet 5 reinforces; no commissioning predicate appears. | **PASS** |

## 7. Success-Condition Check (directive)

| Directive question | Recorded answer (ADR-0100 section) |
|---|---|
| What is identity? | A first-class architectural domain realised through a layered, distributed, deterministic family of forms — not a single identifier (Decisions 1–2; AF-1…AF-3) |
| Which identities exist? | Ten categories — Registry, Category, Provenance, Scena, Execution, Selection, Invocation, Capability, Lineage, Dependency — mapped from the twelve evidenced forms without invention (§Identity Categories) |
| Why do multiple identities exist? | Layered ownership of distinct lifecycle stages; forms compose (scena identity feeds execution identity; selection freezes into invocation identity); layering is not conflict (AF-2/AF-3; Interpretation) |
| How do identities participate in resolution? | Identity-keyed lookup (E), resolution I/F, execution routing (E); the identity-then-validate substrate precedes validation layers (§Identity Participation Model) |
| How do identities participate in freeze? | Selection/Capability/Lineage participate in freeze; Execution/Invocation/bundle hashes are created by freeze; three evidenced freeze sites; ownership never the hub (§Identity Participation Model) |
| How do identities participate in replay? | Identity equality is the replay primitive — re-derive → compare → validate equivalence, not blind replay (AF-6) |
| How do identities participate in governance? | Eight evidenced consumption surfaces; authority remains distributed (§Identity Participation Model) |
| What role does RegistryHub play? | Identity access host + identity carrier + provenance host; not identity authority (RH-7); not freeze owner (F8); no traits→identity verb (§RegistryHub Relationship) |
| What role does cognition play? | Evidence source / example source / pattern source; the boundary statement verbatim; no ownership (§Cognition Boundary) |
| What boundaries must not be crossed? | The no-collapse rule (relationships, not mergers; the `CapabilityIdentity` prohibition); hub not authority; cognition not owner; future concerns remain concerns (Decision 3; Boundaries and non-goals) |
| "…without reading ECOS-C:1 through ECOS-C:6:A history records" | Confirmed — all ten questions answerable from ADR-0100 alone (Consequences, positive row) |

## 8. Unknowns

No new code unknowns were created — this unit performed no census probes and no code investigation (directive constraint). All sixteen ECOS-C unknowns are carried unchanged: U-C1-1, U-C1-2, U-C1-3, U-C1A-2, U-C1B-1, U-C2-1, U-C2-2, U-C2-3, U-C2-4, U-C3-1, U-C3-2, U-C3-3, U-C3-4, U-C4-1, U-C4-2, U-C5-1. Identity-relevant bounds are restated in the ADR Consequences where they bound the model's evidenced coverage (U-C4-1 durable persistence single site; U-C2-2 activation/eviction; U-C1B-1 recovery depth; U-C2-1 lookup-time capability ranking; U-C1-1 usage share) — the ADR resolves none of them. U-C5-1 (blueprint) remains an authority-interpretation matter per AD-ECOS-C-5; the blueprint domain is not referenced in the ADR. **ADR status honesty:** ADR-0095–0099 and ADR-0100 are all **Proposed**; no ADR in the chain is presented as ratified.

## 9. Consistency Verification

| # | Claim | Primary basis | Cross-check | Result |
|---|---|---|---|---|
| 1 | ADR-0100 numbering was unused at authoring time | Glob `docs/adr/*0100*` → no matches (§2 item 2) | Highest existing ADR ADR-0099; directive target file name matches the assigned number | PASS |
| 2 | Header and section conventions match the ADR-0095 series | §2 item 3 | Bold metadata block + Context → Evidence basis → Interpretation → Decision → Boundaries → body → Consequences → Future Concerns → Alternatives considered → References → Filed footer, as in ADR-0095/0096 | PASS |
| 3 | All twelve directive-required sections present in order | §4 map | Status · Context · Evidence Basis · Architectural Findings · Architectural Decision · Identity Categories · Identity Participation Model · RegistryHub Relationship · Cognition Boundary · Consequences · Future Concerns · References — plus series extras (Interpretation, Boundaries, Alternatives) | PASS |
| 4 | Both mandatory verbatim statements appear exactly | ADR Decision 2; ADR Cognition Boundary blockquote | Compared character-for-character against the directive text in §3 | PASS |
| 5 | No-collapse rule present with the explicit `CapabilityIdentity` prohibition | ADR Decision 3 | Directive wording ("explicitly prohibit future readers from interpreting CapabilityIdentity as proof that identity and capability are identical domains") recorded; same prohibition extended to trait-like and constraint-like fields | PASS |
| 6 | AF-1…AF-6 all present, each anchored to ECOS-C:6:A sections | ADR Architectural Findings | AF-1 (§4.2–4.4, 4.6, 4.8) · AF-2 (§4.3; RH-7) · AF-3 (§4.5) · AF-4 (§4.10) · AF-5 (ADR-0096; §4.6) · AF-6 (§4.6; replay harness locators) — no finding without an anchor | PASS |
| 7 | Ten directive categories map F1–F12 without invention | ADR Identity Categories table | F5 → Scena Identity (derivation substrate); F7 + F11 → Selection Identity; fold stated in the table intro; no eleventh category invented; every form accounted for | PASS |
| 8 | RegistryHub and Cognition sections are restatement-only | ADR RegistryHub Relationship; ADR Cognition Boundary | ADR-0097/ECOS-C:4 classifications consumed without alteration; no redesign, enhancement, designation, migration, or ownership-transfer language (VT-4 audit corroborates) | PASS |
| 9 | Wording discipline (C-R1) across ADR, record, and session-log entry | §6 VT-3 audit greps | `should/must` hits confined to verbatim directive quotes; `recommend/consolidat/designat/promot` hits confined to negation or decision-record context | PASS |
| 10 | Protected-area writes limited to the commissioned set | §5; constraints | Only `docs/adr/ADR-0100-architectural-identity-model.md`, the README index line, this record, and the session-log entry written; ADR-0095–0099, the five design notes, the future-alignment register, and the ECOS-C:6/6:A records untouched as authored; suite untouched (`tests/results/ECOS/ECOS-C/` state unchanged) | PASS |
| 11 | ADR status honesty | ADR header + Filed footer; §8 | ADR-0100 enters Proposed ("awaiting authority act"); footer states ratification has not occurred; no self-ratification anywhere (ADR-0078 precedent) | PASS |
| 12 | Commissioning boundary respected | AD-ECOS-C-5; C-R7 | Only the commissioned work unit executed; C-2 remainder untouched (DECOR row 1); blueprint domain untouched (U-C5-1); no criterion (a)–(g) determination; no remediation; no reconciliation claim; no new work unit self-authorised | PASS |

---

**Status: COMPLETE — ADR-0100 authored at `docs/adr/ADR-0100-architectural-identity-model.md`; RATIFIED WITH AMENDMENTS per AD-ECOS-C-6-B (2026-10-21), amendments A1–A5 incorporated (see §Authority Disposition below).** ADR-0100 joins the ECOS-C architectural baseline per the disposition closure guidance; ADR-0095–0099 remain Proposed pending separate authority acts. Reconciliation: **PENDING** (disposition occurs at tranche reconciliation).

---

## Authority Disposition (AD-ECOS-C-6-B, 2026-10-21)

Ruling received from **figurativelycthulhu** (Tech Lead) on **ADR-0100 Architectural Identity Model**, reviewed together with ECOS-C:6:A (Identity Model Evidence Collection & Architectural Framing), ADR-0095 (Semantic Resolution Domains), ADR-0096 (Deterministic Selection & Identity Freeze), ADR-0097 (RegistryHub Architectural Role), ADR-0098 (Semantic Resolution Participation Model), and ADR-0099 (Common Resolution Vocabulary). Authority Record: **AD-ECOS-C-6-B**; disposition type: *Ratified with Amendments*; recorded verbatim-structured.

| # | Disposition |
|---|---|
| 1 | **ADR-0100 RATIFIED WITH AMENDMENTS.** Authority accepts the architectural finding that Identity constitutes a first-class architectural domain distinct from Capabilities, Traits, and Constraints, and accepts the ten-category identity model as an architectural baseline. Authority further accepts the findings that: Identity is distributed; Identity is layered; Identity is deterministic; Identity participates in selection, freeze, audit, replay, recovery, and governance; RegistryHub is not evidenced as Identity Authority; RegistryHub is not evidenced as Identity Freeze Owner. |
| 2 | **Amendment A1 — identity categories as architectural categories:** the ten categories are architectural categories evidenced at the time of ratification, not exhaustive implementation classes — "The ten categories defined in this ADR represent architectural categories evidenced at the time of ratification. Future identity forms may emerge without invalidating the category structure. The category model is therefore extensible rather than exhaustive." Reason: avoid accidental coupling to a finite list. Incorporated at ADR-0100 §Identity Categories. |
| 3 | **Amendment A2 — correlation-surface non-decision:** the recorded absence of a unified cross-domain identity correlation surface remains a finding — "This ADR neither requires nor implies the existence of a unified identity correlation surface. Future consideration of such a surface requires separate evidence, authority direction, and architectural review." Reason: prevent future teams interpreting ADR-0100 as approval for such a system. Incorporated at ADR-0100 §Future Concerns row 1. |
| 4 | **Amendment A3 — identity authority boundary:** "Identity Authority and Identity Access are distinct concerns. Identity Authority determines identity. Identity Access consumes identity. RegistryHub is evidenced as an identity access host and carrier. RegistryHub is not evidenced as the identity authority for any ratified identity category." Reason: protect ADR-0097 from future reinterpretation. Incorporated at ADR-0100 §RegistryHub Relationship. |
| 5 | **Amendment A4 — freeze scope:** "Identity Freeze is an architectural pattern rather than a specific runtime implementation. Current implementations provide the evidence base for the pattern but do not exclusively define it." Reason: prevent ADR-0100 becoming locked to current implementation details. Incorporated at ADR-0100 §Identity Participation Model (Freeze). |
| 6 | **Amendment A5 — trait→identity boundary:** "This ADR recognises the existence of trait-informed deterministic selection ending in identity outcomes. This ADR does not define a generic Trait→Identity resolution mechanism. No such mechanism is ratified by this decision." Reason: protect against architectural overreach. Incorporated at ADR-0100 §Future Concerns row 4. |
| 7 | **Identity domain status (adopted interpretation):** Identity is now a peer domain to Capability, Trait, and Constraint within the ECOS semantic architecture; Identity shall not be treated as metadata only, implementation detail, or by-product of selection. |
| 8 | **Cognition boundary reaffirmed:** Cognition is evidence; Cognition is precedent; Cognition is not ownership. Nothing in ADR-0100 shall be interpreted as transfer of Identity ownership to Cognition, transfer of Registry ownership to Cognition, or future migration direction. |
| 9 | **NATOs boundary (noted):** Identity forms may eventually participate in envelope architectures; no envelope model is ratified by ADR-0100; no NATOs alignment decision is made by ADR-0100; this remains future work. |
| 10 | **Future concern classification (accepted):** cross-domain identity correlation; identity retirement lifecycle; identity-model evolution — legitimate future architectural concerns; acceptance does not constitute approval, commissioning, or roadmap commitment. |
| 11 | **Closure guidance:** upon incorporation of amendments A1–A5, ADR-0100 is considered **ratified** and added to the ECOS-C architectural baseline, which comprises ADR-0095 (Semantic Resolution Domains), ADR-0096 (Deterministic Selection & Identity Freeze), ADR-0097 (RegistryHub Architectural Role), ADR-0098 (Semantic Resolution Participation Model), ADR-0099 (Common Resolution Vocabulary), and ADR-0100 (Architectural Identity Model). |

**Executor execution of the closure guidance (2026-10-21):** amendments A1–A5 incorporated into `docs/adr/ADR-0100-architectural-identity-model.md` at the locations noted above; ADR-0100 header Status and Filed footer updated Proposed → **Ratified — AD-ECOS-C-6-B**; no other ADR text altered; ADR-0095–0099 remain **Proposed** pending separate authority acts; suite untouched (`tests/results/ECOS/ECOS-C/` state unchanged); zero new unknowns (sixteen carried).

Authority Disposition: COMPLETE. Session log: §8 (authority disposition record). The record body above is unchanged; this section records the disposition taken elsewhere and neither re-opens nor amends any finding of record.