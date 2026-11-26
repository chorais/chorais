# Programme Inputs — REGISTRY-ARCHITECTURE

> Working State (Governance Core §8). Discovery artefact created by
> `programme-open` Phase 3 on 2026-11-25. No disposition is applied here;
> every item cites source evidence. Opening authority basis:
> **AD-REGISTRY-ARCHITECTURE-OPEN-01** (issued by the Authority, 2026-11-25,
> Status: APPROVED TO OPEN; presented verbatim by the Authority in the
> opening session — to be filed at programme-record creation, Phase 8).

---

## 1. Inherited Debt

**Fact:** No debt item in the recorded corpus is explicitly routed to
REGISTRY-ARCHITECTURE. The FCQR ownership determination records that
ALPHA-DEMO and DEMO-ALIGNMENT own none of the register items — the register
owns the catalogue and "successor authorities own disposition"
(`.fugue/future/fcqr/INDEX.md` §Ownership Determination; §Register Summary
"Successor rule: successor programme work draws from this register").

**Inference:** REGISTRY-ARCHITECTURE, as the successor programme now opened,
may draw from the FCQR register where registry-relevant, but inherits no
debt obligation by default.
Reasoning: the FCQR successor rule names successor programme work generally;
no recorded act routes any specific item to this programme.

Adjacent (registry-relevant, destination unchanged — NOT inherited debt):

| Item | Source | Recorded destination |
|---|---|---|
| A1 cross-node stubs incl. canned `/api/registry/merge` (`sutarti/web/api.py:226–236`) | `.fugue/history/DEMO-ALIGNMENT/programme-debt-register.md` §A | "§6-controlled implementation / future activation — re-route by authority only if :1/:4 topology work requires it" |
| A2 suite-green concern | same, §A | Batch-M legacy (R2) / verification-suite authority (R3) |
| DA-FC-18 CAND-0146 ADR promotion | `.fugue/future/fcqr/INDEX.md` Stream E | Architecture Authority (separate act) |

## 2. Inherited Constraints

Standing constraints recorded in force (FCQR Stream E §B-1..9 — "Standing
constraints (B1–B9)"; underlying register:
`.fugue/history/DEMO-ALIGNMENT/programme-debt-register.md` §B). Per the
Governance Core, standing pauses and inherited rulings remain in force
unless explicitly lifted:

| # | Constraint | Programme-relevance |
|---|---|---|
| B1 | ADR-RX-01 standing pause — no implementation; lift is its own authority act | Consistent with determination §8 non-goals (specification programme, no implementation) |
| B2 | Post-closure cluster execution/activation + unfencing requires separate recorded authority | Adjacent — runtime, not registry specification |
| B3 | O-R10 consensus-before-arbitration | Adjacent — binding on any arbitration wiring encountered in contract design |
| B4 | DP-7 provider-validation claim boundary | Adjacent — governs provider-claim content only |
| B5 | XM8 freeze discipline — pinned changes break loudly; authority-owned re-freeze | In force — authoritative frozen digest `c9561e06…93` (FCQR INDEX, XM8 record) |
| B6 | HITL-3 reference corpus sentinels | In force — loud intended signals |
| B7 | Protected areas — `docs/adr/`, `docs/design/`, `docs/architecture/` approval-required; `archive/` always protected | Directly binding — RA:1–RA:5 architecture records that land in protected areas require explicit approval (also `.fugue/fugue-config.yaml` `protected:`) |
| B8 | Thirteen ECOS-F standing pauses carried unlifted; Lattice DF-B/DF-C uncommissioned (ADR-0142 AD-05) | In force — relevant to SAC-4 Lattice foundation review |
| B9 | AP-6 additive baseline discipline; certification evidence additive-only; historical records never edited | In force — binds all programme records |

Programme principles (RA-P1..RA-P5, determination §6) and explicit non-goals
(determination §8) are programme constraints set by the opening authority.

## 3. Inherited Pauses

**Fact:** No standing pause is recorded against REGISTRY-ARCHITECTURE itself.
Adjacent recorded pauses in the wider corpus (not lifts, not obligations of
this programme): ECOS OPEN · DORMANT and ADR-GOV OPEN · DORMANT with
authoritative dormancy markers
(`.fugue/programmes/INDEX.md` OPEN · DORMANT section). Per FM-M5, G-7 ECOS
reactivation remains invalid as a work grouping until an authority act
consumes the dormancy record (`.fugue/future/fcqr/INDEX.md` §Successor
Initiatives F-5/F-7).

## 4. Inherited Expectations

| Expectation | Source |
|---|---|
| Registry-Architecture readiness: "READY (no governance blocker; opening remains a separate authority act)" | `.fugue/future/fcqr/INDEX.md` §FCQR Opening Cycle Record (ratified AD-FCQR-CYCLE-CLOSE-01) |
| FCQR next authority event: REGISTRY-ARCHITECTURE opening — consumed by this determination | `.fugue/future/fcqr/INDEX.md` §Adjacent Records ("NEXT AUTHORITY EVENT"); naming note: FCQR's event label `REGISTRY-ARCHITECTURE-01` corresponds to the issued act `AD-REGISTRY-ARCHITECTURE-OPEN-01` |
| Governing design objective: One Registry Model · Many Implementations · capable of One Logical Registry Surface composed of many implementations across many nodes | AD-REGISTRY-ARCHITECTURE-OPEN-01 §5 |
| RA:1 shall produce `registry-architecture-corpus-review.md` as the single authoritative input set; no second historical deep-dive absent materially contradicting new evidence | AD-REGISTRY-ARCHITECTURE-OPEN-01 §9A (Required Deliverable, Success Condition) |
| Successor posture (as amended by AD-REGISTRY-ARCHITECTURE-A1 A4): the outputs of this programme are expected to become authoritative inputs to ECOS-F, Registry Fabric, Lattice Runtime, Multi-Lattice, future registry implementations — commissioning any successor remains a separate authority act | AD-REGISTRY-ARCHITECTURE-OPEN-01 §9 as amended by AD-REGISTRY-ARCHITECTURE-A1 §5 |
| FCQR queued P1 concerns (GOV-DEBT-1 REVIEW → DA-FC-14) remain available successor events — not inherited by this programme | `.fugue/future/fcqr/INDEX.md` §Adjacent Records |

## 5. Inherited Successor Inputs

Supporting architecture corpus mandated by the determination §9A:

| Corpus | Location / source |
|---|---|
| SAC-1 Historical Fugue records | `.fugue/history/ALPHA-DEMO/`, `.fugue/history/DEMO-ALIGNMENT/`, FCQR cycle records (`.fugue/future/fcqr/`), `.fugue/history/governance/ADR-GOV/` |
| SAC-2 ADR corpus | `docs/adr/` (incl. X6-era registry ADRs; registry reconciliation corpus at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/registry-reconciliation-0*.md`) |
| SAC-3 ECOS-F platform decisions | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/` (PSU-001..PSU-008 + registry pre-concern analyses) |
| SAC-4 Lattice foundation analysis | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/lattice-implementation-feasibility-report.md`; ECOS-F-ACA-11 lattice feasibility review |
| SAC-5 Registry design corpus | RegistryHub implementation (Chorais), registry family/taxonomy/relationship/federation/authority/discovery/fabric conclusions across ECOS-A..ECOS-F and X6-era design records (`docs/design/x6-canonical-registry-architecture-design.md` etc.) |

## 6. Contradictions Detected

None. The FCQR's event label (`REGISTRY-ARCHITECTURE-01`) and the issued act
identifier (`AD-REGISTRY-ARCHITECTURE-OPEN-01`) are the same opening event
under different labels — recorded as a naming note in §4, not a conflict.

## 7. Confidence Assessment

```text
Confidence Score: 92
Confidence Level: HIGH
```

Positive signals: explicit authority determination (verbatim, this session);
ratified FCQR readiness statement; no existing state domain or history
directory (no mutation conflict); standing-constraint corpus located with
citations.

Assumptions: (a) programme id is `REGISTRY-ARCHITECTURE` as stated in the
determination header — the FCQR label `REGISTRY-ARCHITECTURE-01` is treated
as the act/event label, not the programme id; (b) the B1–B9 constraint
family is treated as corpus-level standing constraints (recorded in force),
not DEMO-ALIGNMENT-specific — disposition of applicability to specific
tranche work belongs to tranche open.

Unknowns: none material to programme opening.
