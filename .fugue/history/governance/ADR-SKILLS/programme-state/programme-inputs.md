# ADR-SKILLS Programme Inputs Report

## ADR Capability Suite Design and Implementation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-SKILLS |
| Document Type | Working State — Programme Inputs Report |
| Stage | Programme Open — Phase 3 |
| Classification | Operational |
| Discipline | Governance |
| Date | 2026-11-04 |

---

# 1. Opening Authority and Recorded Interpretation

Opening authority: the ADR-SKILLS-01 commission — "ADR Capability Suite Design and Implementation Commission", Type: Capability Creation Programme, **Status: Authorised** (issued by the programme authority / Tech Lead) — plus the authority's Reading-1 directive of the same session:

> "ADR-SKILLS-01 shall be interpreted as a new standalone programme consuming the ADR-GOV corpus and FM-M5 capability as authority inputs and dependencies. ADR-GOV remains OPEN · DORMANT. No PROGRAMME-RESTART-01 shall be issued. No ADR-GOV-T5 shall be opened. Record the interpretation explicitly during programme opening: the commission header reference to ADR-GOV is lineage and authority provenance, not programme ownership. … It remains separate to ADR-GOV and should not be considered a sub programme or tranche of ADR-GOV."

**Recorded interpretation (FM-M5 precedent, programme-open report §2):** the commission header field `Programme: ADR-GOV` is interpreted as **lineage and authority provenance, not programme ownership**, per explicit authority direction. ADR-SKILLS is a standalone programme. This interpretation is recorded here and at Charter §1; it is an authority-directed interpretation, not an agent inference.

Phase 7 (user confirmation) note: the commission supplied identity, purpose, required capabilities, quality framework, deliverables, success criteria and explicit non-goals verbatim, and the authority issued the Reading-1 directive in direct response to the routing interview — the Phase 7 programme-summary confirmation is therefore treated as pre-confirmed by the issuing authority (same recorded precedent as the FM-M5 programme open). No re-request is made; if the authority amends the summary, the programme artefacts are amended through recorded authority.

---

# 2. Inherited Debt

**NONE.** Discovery scanned the governance corpus, state domains, programme closure records and the registry. No historical record routes deferred work, routed debt or successor obligations to ADR-SKILLS:

- Corpus-wide search for `ADR-SKILLS` across `.fugue/**/*.md`: **zero pre-existing matches** (the only occurrences are this programme's own opening records). Nothing predates the programme; nothing can be routed to it retroactively.
- FM-M5 closure carry-forwards (`.fugue/history/governance/FM-M5/programme-history/programme-closure-record.md` §7): CF-01 (ADR-GOV dormancy) owned by ADR-GOV; CF-02 (global skill promotion) a separate authority decision; CF-03 (future dormancy/restart consumers) programme-specific authority acts. **None routes work to ADR-SKILLS.** UF-1…UF-5 are informational lessons owned by future registry/template maintenance, not routed to ADR-SKILLS (relevant as design context only).
- FM-M4-CLOSURE-01: closed further FM-M4 work; no routing beyond ADR-GOV/FM-M5 lineage.

This is a substantive finding, not an omission.

# 3. Inherited Constraints

| # | Constraint | Source | Treatment |
|---|---|---|---|
| IC-1 | Exclusive working-state domain `.fugue/state/adr-skills/` | FM-M5 Charter §6 IC-1 precedent; ADR-GOV exclusive-domain precedent (ADR-GOV-charter §7); registry "Adjacent working-state domains" note (root-level `.fugue/state/` files are ECOS's live state) | All ADR-SKILLS working state stays in its own domain |
| IC-2 | ADR-GOV is consumed as authority input and dependency only — OPEN · DORMANT, never transitioned, never mutated, never evaluated for ADR-GOV-0106; **no PROGRAMME-RESTART-01 shall be issued; no ADR-GOV-T5 shall be opened** | Authority Reading-1 directive (2026-11-04); `.fugue/state/adr-gov/programme-dormancy.md` (restart conditions R1/R2 unsatisfied) | Recorded binding constraint; dormancy marker unchanged |
| IC-3 | ADR-SKILLS is **separate from ADR-GOV** — not a sub-programme and not a tranche of ADR-GOV | Authority Reading-1 directive (2026-11-04) | Recorded binding constraint |
| IC-4 | No new governance frameworks; no modification of ADR-GOV or FM-M5; no portfolio/organisational governance, ownership or funding models | Commission Explicit Non-Goals | The suite consumes governance capabilities; it does not recreate them |
| IC-5 | Accepted governance (ADR-GOV-0101…0105) is consumed as dependency, never re-adjudicated | ADR-GOV corpus discipline; debt-register model precedent | By-reference consumption only |
| IC-6 | Methodology/skill changes apply to **project-local skills only**; global skill promotion (`~/.agents/skills/`) is a separate later authority act | Recorded standing user direction (FM-M5-APPLICATION-01); FM-M5 closure CF-02 | Any ADR-SKILLS skills are created project-local |
| IC-7 | Protected areas: `archive/` (always); `docs/adr/`, `docs/design/`, `docs/architecture/` (approval required); `.fugue/history/` nominally protected outside open-tranche outputs | `.fugue/fugue-config.yaml` §protected L106–122 | D4 file mapping must respect these; generated-ADR destination is a D4 design question |

# 4. Inherited Pauses

| Pause | Status | Applicability |
|---|---|---|
| ADR-RX-01 standing pause | In force (HITL-3 close, 2026-10-14) — `.fugue/state/programme-close-report.md` L50 | **Not applicable** to ADR-SKILLS: it scopes post-closure cluster execution/activation/unfencing; ADR-SKILLS executes no clusters. Recorded, not lifted, not a blocker |
| Post-closure cluster execution/activation and unfencing authority ungranted | In force — `.fugue/state/prior-tranche.md` §Standing Pauses item 2 | Not applicable (same scope); recorded, carried as context |

# 5. Inherited Expectations

| # | Expectation | Source | Disposition at opening |
|---|---|---|---|
| IE-1 | ADR-GOV corpus capabilities (accepted governance, evidence collection, question management, concern management, determination discipline, lifecycle management) are consumed, not recreated | Commission §Authority Basis ("The skill suite shall consume these capabilities. It shall not recreate them.") | Binding design expectation for D1/D2 |
| IE-2 | FM-M5 capability (DORMANT, PROGRAMME-DORMANCY-01, PROGRAMME-RESTART-01, registry, queryability) is the operational environment the suite lives in; lifecycle integration consumes it, does not modify it | FM-M5 closure record; commission §Purpose | Binding design expectation; ADR-LIFECYCLE and ADR-GOVERNANCE capabilities build on it |
| IE-3 | The ADR itself is the primary artefact; governance supports ADR quality and lifecycle; an ADR must remain valid as an ADR if removed entirely from Fugue (Q-10 is the highest-order validation rule) | Commission §Purpose and §ADR Quality Framework | Foundational principle, carried into Charter §2 |
| IE-4 | Architectural quality is the highest-order concern — before an ADR is governed it must first be architecturally sound; quality outranks process compliance (SC-07) | Commission §Core Principle, SC-07 | Foundational principle, carried into Charter §2 and the completion model |
| IE-5 | FM-M1/M2/M3 ratified amendments and the applied skill set (fugue-governance v1.7, fugue-startup v1.3, fugue-tranche-open v1.8, fugue-reconcile v1.2) remain in force and bind ADR-SKILLS records | FM-M5 open report IE-2; FM-M5-APPLICATION-01/02 | Recorded; ADR-SKILLS records follow the same discipline |

# 6. Inherited Successor Inputs

**NONE.** No programme hands material forward to ADR-SKILLS. The relationship runs the other way: ADR-SKILLS consumes the ADR-GOV corpus and FM-M5 capability as inputs. The first operational consumers of the suite, once implemented, are expected to be future programmes and the repository's own `docs/adr/` practice — but that expectation is created by this programme, not inherited.

# 7. Dependencies (Consumed By Reference — Not Debt, Not Ownership)

| Dependency | State at consumption | ADR-SKILLS relationship |
|---|---|---|
| ADR-GOV | OPEN · DORMANT (ADR-GOV-DORMANCY-01, 2026-11-03); accepted governance 0101–0105; 39 ACTIVE questions; IC-A…IC-E; 0106 at REQUIRE ADDITIONAL EVIDENCE | Authority input and dependency. Never transitioned, never mutated, never evaluated for 0106. No restart act issued (IC-2) |
| FM-M5 capability | ADOPTED · APPLIED · VALIDATED BY CONSUMPTION; FM-M5 programme CLOSED · RETIRED (FM-M5-PROGRAMME-CLOSE-01, 2026-11-03) | Operational environment: dormancy semantics, restart pathway, programme registry, queryability records. Consumed; not modified |
| Programme Registry | `.fugue/programmes/INDEX.md` — derived discovery surface (R-1…R-6) | Consumed for discovery integration (ADR-DISCOVER / ADR-GOVERNANCE design input); rows written only by state-changing acts (this open writes one) |

---

# 8. Discovery Statement

ADR-SKILLS inherits: **no debt, no routed obligations, no applicable pauses, no successor inputs.** It inherits five binding constraints (IC-1…IC-7, §3), five design expectations (IE-1…IE-5, §5), and three by-reference dependencies (§7). The lifecycle gap it addresses — the absence of a dedicated ADR capability suite — is unoccupied: no prior corpus record creates or routes ADR-skills capability.

---

End of ADR-SKILLS Programme Inputs Report