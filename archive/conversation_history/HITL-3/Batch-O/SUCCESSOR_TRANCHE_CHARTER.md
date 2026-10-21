# SUCCESSOR_TRANCHE_CHARTER — Draft (HITL-3 successor to Batch O)

**Status:** DRAFT
**Authority:** NOT APPROVED

> This charter is successor-planning evidence produced by fugue-tranche-closure v1.0 Phase 9 under the successor-charter-formation procedure v1.0. It does not create, open, or approve a successor tranche; it does not allocate authority, create commitments, work units, implementation plans, schedules, deadlines, or architecture decisions. It remains draft material until explicitly approved by a human authority (approval model: APPROVED / APPROVED WITH AMENDMENTS / REJECTED / SUPERSEDED).

---

## 1. Charter Status

```text
Status:
DRAFT

Origin:
Generated from Batch O closure evidence (fugue-tranche-closure v1.0 Phase 9;
successor-charter-formation procedure v1.0 — the procedure's first live exercise)

Originating tranche:
HITL-3 Batch O — Cluster Materialisation & Execution (CLOSED 2026-10-12)

Creation date:
2026-10-12

Authority:
NOT APPROVED
```

---

## 2. Proposed Successor Identity

Proposed tranche identifier: **TBD BY AUTHORITY**
Proposed tranche name: **TBD BY AUTHORITY**

No successor identity is invented from closure evidence or directory convention. The identifier, formal name, and parent-branch placement are established only by explicit user statement or documentary authority at the next tranche opening.

---

## 3. Strategic Objective

The programme's distributed-cognition goal now holds a materialised governed cluster capability — but only as a deterministic, prompt-level consensus pipeline executing behind an intact ChorusExecutor fence, producing stdout-only evidence from bare CLI runs, absent from installed packaging, and without arbitration. The programme problem the successor should solve: **advance governed cluster cognition from materialised-and-demonstrated (deterministic, fenced, in-repo) to LLM-executing and deployment-reachable**, under freshly recorded authority, without losing the governance-carriage, identity, determinism, and coverage guarantees Batch O established and ratified. Evidence-derived; no implementation language.

---

## 4. Capability Objective

Close the capability gap between "governed cluster cognition executes end-to-end deterministically behind a fence" and "governed cluster cognition executes with real LLM fan-out, retrievable per-run evidence, and installed-CLI reachability."

Traceability (every element cites its recorded source):

- **Unfencing gap** — C1's unfencing half NOT EVIDENCED; O-R9 unexercised; fence intact (BATCH_O_CAPABILITY_ASSESSMENT.md §4 C1, §11 item 1, §12 L308; reconciliation Routing row 1; DECOR.md L20).
- **Provider-execution gap** — provider-backed cluster delegation refused loudly (runtime L243–248); assessment §11 item 2; Routing row 2.
- **Evidence-persistence gap** — bare CLI run emits trace hash only; no per-run artefact; verbose/debug UNKNOWN (assessment §6 item 3, §7; Routing row 7).
- **Packaging gap** — wheel include omits `cognition*`; installed reachability INFERRED (assessment §6 item 2, §11 item 8; pyproject.toml L33–34; Routing row 8).

---

## 5. Evidence Basis

| Category | Source |
|---|---|
| Capability findings | BATCH_O_CAPABILITY_ASSESSMENT.md §10 triage (10 reasonable / 6 premature / 5 false), §5 execution chain, §6–§7 recorded gaps, §11 items 1–16 |
| Deferred work | reconciliation-report.md §Disposition Table rows 22–23 (CLI Mode B; legacy census — destinations unchanged) |
| Routed work | reconciliation-report.md §Routing Table rows 1–16 (0 UNKNOWN destinations) |
| Authority decisions | O-R4 (A1 lift expires with Batch O, DECOR.md L15); O-R9 Batch-O-bounded scope (DECOR.md L20; Routing row 1 basis); closure authority scope/non-actions (closure-authority-record.md); grant 2 (xm8 → owning authority); V-2 resolved by D1 (V2_RESOLUTION_RECORD.md §10) |
| Closure findings | C1 NOT EVIDENCED / C7 PARTIALLY EVIDENCED, C2–C6+C8 evidenced (reconciliation-report.md §Closure Readiness Assessment L287); ratification accepted limitations (ratification-record.md L73–L89); SUCCESSOR_INPUTS.md (all sections) |

---

## 6. Proposed Scope

```text
IN SCOPE
```

(evidence-backed only; each item is a recorded destination, none authorised)

1. **C1 unfencing act** — perform the ChorusExecutor fence removal under its own recorded authority confirmation and evidence the resulting surface change (Routing row 1; assessment §11.1).
2. **Provider-backed governed cluster path** — real LLM fan-out on the governed route, carriage/ceilings preserved (Routing row 2; assessment §11.2).
3. **CLI persistence, trace retrieval, verbose/debug characterisation** — make per-run evidence retrievable; resolve the Q7 verbose/debug half evidentially or bound it (Routing row 7; assessment §11.7).
4. **Packaging** — include `cognition*` and evidence installed-script reachability (Routing row 8; assessment §11.8).
5. **Capability re-assessment** — updated truth-scale assessment of the successor's own outcomes (C8 pattern, charter §9).

*Conditional in-scope items (enter only with their own recorded authority):* consensus/response-contract placement (Routing row 4); route-level dissent-sourcing mandate (row 3); CLI Mode B transport wiring (row 9); legacy governance-field census (row 10).

---

## 7. Proposed Non-Goals

```text
OUT OF SCOPE
```

- **ADR-RX-01 implementation** — standing pause "no ADR-RX-01 implementation" remains in force (Batch M session-log §39 L8564–8566; Batch O DECOR.md L127; closure authority).
- **Memory integration** (memory_outputs, CR-17, DP-3) and **retirement programmes** (CR-12/CR-13/CR-06) — non-goals with unchanged destinations (DECOR.md L72–73; Routing row 11).
- **Runtime posture forks ×3** (runtime-carriage, runtime-normalisation, in-recovery) — post-closure tech-lead authority decisions; not reopened (Routing row 6).
- **Sutarti internals assessment** — future-activation territory; existence-level ceiling stands (Routing row 15).
- **Roadmap amendment of the replaced Batch O definition** ("Full-System Determinism & SHA Pinning") — separate-authority roadmap matter (O-R2; Routing row 14).
- **Foundations promotion into docs/design/** — gated, accepted post-ratification activity, separate authority (Routing row 13).
- **Promotion application** of approved baseline-review findings — separate authority review of PROMOTION_APPLICATION_PACKAGE.md; never a tranche activity (closure input contract L397).
- **Re-litigating Batch O outcomes** — reconciliation, ratification, and capability findings are accepted and closed.

---

## 8. Authority Requirements

**Authority Required** (for the proposed scope; none currently held):

- Cluster execution/activation authorisation for the successor (successor-bounded A1-class grant) — the Batch O A1 lift expired with Batch O (O-R4, DECOR.md L15; closure authority records the expiry).
- Unfencing authority confirmation for the C1 act — O-R9 was Batch-O-bounded and expired with the tranche; a successor act requires its own recorded authority (Routing row 1 basis).
- Provider-path certified-surface behaviour-change authority (D6-G posture; charter §6 item 1).
- Conditional: ADR-RX-01 pause lift (only if ADR work is ever contemplated); dissent-sourcing mandate; consensus/contract placement decision; Mode B governance-ingress decision.
- Charter approval itself (this draft: NOT APPROVED).

**Authority Already Present:** none post-closure. Every Batch O grant expired with the tranche; the closure authority's scope does not extend to successor execution.

**Authority Missing:** all of the above (recorded as missing, never assumed). **Unknown:** the xm8 lockdown manifest re-freeze decision — owned by the authority holding that manifest (Routing row 16, grant 2).

---

## 9. Entry Preconditions

Classified MET / UNMET / UNKNOWN; no automatic conversion.

**Technical**

| # | Precondition | State | Basis |
|---|---|---|---|
| T1 | Deterministic governed cluster path exists and executes end-to-end (the base to extend) | **MET** | assessment §5; O1/O7 records; ratification accepted capability statement |
| T2 | Provider transport exists on the persona path (input to reuse) | **MET** | Batch N N1/N6 records; assessment §6 item 1 |
| T3 | Coverage-before-activation corpus exists (252 cells, ledgered, cross-checked) | **MET** | o6 evidence L21–44, L252; assessment §2 |
| T4 | ChorusExecutor fence intact (state as recorded; the act is unperformed) | **MET** (as state) | assessment §4 C1; every O record `not_touched` |

**Governance**

| # | Precondition | State | Basis |
|---|---|---|---|
| G1 | Cluster execution/activation authority for the successor | **UNMET** | O-R4 expiry; closure authority; §8 above |
| G2 | Unfencing authority for the C1 act | **UNMET** | O-R9 Batch-O-bounded; Routing row 1 basis |
| G3 | Provider-path certified-surface authority | **UNMET** | D6-G posture; Routing row 2 basis |
| G4 | Charter approval (this draft approved or amended) | **UNMET** | Status: NOT APPROVED |
| G5 | ADR-RX-01 lift (only if ADR work contemplated) | **UNMET** | Standing pause in force |

**Capability**

| # | Precondition | State | Basis |
|---|---|---|---|
| C1 | Consensus-before-arbitration ordering satisfied (binding on any arbitration work) | **MET** | O-R10 evidenced and satisfied (DECOR.md L27; §O.9) |
| C2 | Verbose/debug observability characterisation | **UNKNOWN** | assessment §7 item 2 (Q7 half) |
| C3 | xm8 manifest re-freeze decision | **UNKNOWN** | Routing row 16 (owning authority) |

---

## 10. Candidate Work Streams

Recommendations only — not approved work units.

| Candidate stream | Purpose | Evidence basis |
|---|---|---|
| CS1 — Unfencing & Executor Activation | Perform the C1 unfencing act under its own recorded authority confirmation; evidence the resulting surface change (the natural first act per Routing row 1) | Routing row 1; assessment §11.1, §12 L308; DECOR.md L20 |
| CS2 — Provider-Backed Governed Cluster Path | Wire real LLM fan-out onto the governed route with carriage/ceilings preserved; loud refusal semantics retained where unfetched | Routing row 2; assessment §11.2; runtime L243–248 |
| CS3 — CLI Persistence, Trace Retrieval & Observability | Make per-run evidence retrievable from the published CLI; characterise verbose/debug or bound it explicitly | Routing row 7; assessment §11.7, §7 items 1–2 |
| CS4 — Packaging & Installed Reachability | Include `cognition*` in the wheel; evidence installed-script execution | Routing row 8; pyproject.toml L33–34 |
| CS5 — Consensus–Contract Placement & Dissent Mandate *(conditional on authority)* | Disposition consensus fields against the ratified eight-field contract; record a dissent-sourcing mandate if veto behaviour is wanted | Routing rows 3–4; assessment §11.3–§11.4 |

---

## 11. Success Criteria

**Strategic Success** — a successor tranche can be opened whose mandate, capability gap, evidence basis, authority requirements, and success criteria are answerable from this charter and SUCCESSOR_INPUTS.md without mandate reconstruction (the procedure's own success definition); and, if executed as proposed under granted authority, governed cluster cognition advances from deterministic-only to LLM-executing within freshly recorded authority boundaries.

**Capability Success** (measurable; each conditional on the matching authority grant):

1. The ChorusExecutor fence is removed under a recorded authority confirmation, with the resulting surface change evidenced — closing C1's unfencing half.
2. At least one provider-backed, governance-carried cluster execution is demonstrated end-to-end with evidence artefacts (declare → route → fan-out → coordinate → forward).
3. A bare published-CLI cluster run yields retrievable per-run evidence (trace content), and the Q7 verbose/debug half becomes evidential or is explicitly bounded.
4. Installed-script reachability of the cognition CLIs is evidenced (packaging gap closed).
5. An updated capability assessment on the truth scale re-answers the chain question for the new surface.

---

## 12. Deferred Work Consumed

| Deferred/routed item | Source | Rationale | Expected destination |
|---|---|---|---|
| CLI persistence + trace retrieval + verbose/debug characterisation | Routing row 7 (assessment §11.7) | Direct implementation remainder; makes Q7 evidential | CS3 |
| Packaging include `cognition*` | Routing row 8 (assessment §11.8) | Direct implementation remainder | CS4 |
| C1 unfencing act | Routing row 1 | The outstanding criterion substance; natural first act | CS1 |
| Provider-backed cluster path | Routing row 2 | The principal capability gap | CS2 |
| Consensus/contract placement; dissent mandate | Routing rows 3–4 | Conditional absorption — only with their own authority decisions | CS5 (conditional) |
| CLI Mode B wiring; legacy census | Routing rows 9–10 (§3 deferred items) | **Not absorbed as work** — recorded destinations unchanged; entry-precondition candidates only | Successor entry preconditions (if adopted) |

Not consumed (own destinations/owners): memory integration and retirement programmes (row 11); baseline-review follow-through (row 12 — complete; promotion package awaits its own review); foundations promotion (row 13); roadmap divergence (row 14); Sutarti internals (row 15); xm8 re-freeze (row 16); posture forks ×3 (row 6).

---

## 13. Risks

- **Authority risks.** Every enabling grant expired with Batch O (O-R4); "no ADR-RX-01 implementation" remains in force; no successor authority exists yet — nothing in the proposed scope may execute until separately granted (§8).
- **Capability risks.** The ratified evidence base is deterministic-only: C1's unfencing half is not evidenced, and any LLM-executing capability claim made before the act would be premature by the assessment's own triage (§10 premature item 1; ratification accepted limitations).
- **Dependency risks.** Provider transport is matured on the persona path only; live validation remains bounded (one host — 192.168.68.86:11434, three crossings, one session); the xm8 frozen-hash mismatch is an unresolved repo-state observation disjoint from Batch O's blast radius (assessment §9; grant 2).
- **Governance risks.** The promotion package awaits its separate authority review (nothing here depends on or applies it); V-3 (charter-evaluation procedure termination defect) is recorded and open — a successor charter evaluation must account for it; the successor identity is unknown until the authority decides.

---

## 14. Recommended DECOR Seed

Advisory only — the opening DECOR remains a separate artefact.

- **Proposed DECOR anchor:** DECOR-X.9.1 (HITL-3 Successor Tranche Activation) — the standing anchor per Batch L/M/N/O precedent (active-tranche.md L17); confirm at opening.
- **Proposed mandate summary:** extend governed cluster cognition from the materialised deterministic path to LLM-executing, deployment-reachable operation within freshly recorded authority — preserving carriage precedence, ceilings-before-fan-out, identity/determinism guarantees, and coverage-before-activation.
- **Proposed routing themes:** unfencing (C1); provider-backed governed fan-out; evidence persistence and observability; packaging; conditional authority-gated placements (contract, dissent, Mode B, census).

---

## Confidence Assessment

**Provenance tier: Tier 2** — closure evidence (reconciliation routing, capability assessment, ratified findings, closure record). No Tier-1 approved successor inputs exist; this draft is the artefact that would become Tier-1 material if approved.

**Score: 55 (MEDIUM).** Reasoning: every objective, stream, precondition, and non-goal traces to a recorded source at `path + locator` (+); routing consumed in full — 16 rows, 0 UNKNOWN destinations (+); ratified findings form the capability baseline (+); authority boundaries are recorded as missing/expired rather than assumed (+); the identity is deliberately TBD by rule and all activation authority is absent — honestly recorded, but the charter cannot be completed or lawfully consumed without them (−). Assumptions (explicit, per MEDIUM-band discipline): (1) the successor will address the routed remainders in approximately the grouping proposed here; (2) the authority will grant fresh cluster-execution and unfencing authority before any successor execution; (3) no successor opens without its own verbatim A1/A2/A3 package. Band behaviour: 50–79 — proceed; assumptions listed above.

---

**End of charter.** Status DRAFT; Authority NOT APPROVED. Approval remains a separate human authority decision. Until approved, this document is successor-planning evidence only and creates nothing.