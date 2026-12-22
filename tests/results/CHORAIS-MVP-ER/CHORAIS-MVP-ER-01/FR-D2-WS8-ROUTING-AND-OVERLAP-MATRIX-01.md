# D2 — WS-8 Routing and Overlap Matrix 01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-DESIRABLE-WORKSTREAM-ECOS-AND-FUTURE-CONCERN-ROUTING-COMMISSION-01 (ISSUED)
**Deliverable:** FR-D2
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Executor:** Zed (FM-M7 Fugue-Fast)
**Date:** 2026-12-22
**Classification:** Governance/routing research — WS-8 remains NOT STARTED; no owner invented; no ECOS tranche activated

---

## 1. WS-8 original requirement (preserved verbatim-ish; source locations)

| Element | Source | Text |
|---|---|---|
| Work unit definition | `.fugue/state/CHORAIS-MVP-ER/tranche-map.md` L5 | "WS-8 MCP and External Capability Integration (desirable)" — one of WS-1..WS-11 of the accepted tranche proposal `CHORAIS-MVP-EXECUTION-REALISATION-TRANCHE-PROPOSAL-01`; Dependency Sequence E (desirable extensions) |
| Desirable classification | `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` L29 | "Desirable late-stage (not core-completion-blocking): WS-8 MCP and External Capability Integration · WS-10 Lattice Knowledge Integration · WS-11 Understanding Continuity." |
| Binding capability text | `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/preimplementation/DECISION-PACKAGE.md` L387 (ratified D10 §10.2.7) | *"WS-8 MCP integration consumes the same resolution/governance path with a transport adapter — no vocabulary bypass."* |
| Scope fence | same file L486 | WS-8 bounded inside the preimplementation scope fence (no vocabulary bypass; no separate resolution path) |
| Charter guardrail | `.fugue/history/CHORAIS-MVP-ER/programme-charter.md` L30 | desirable extensions *"SHALL NOT block acceptance of the core Chorais MVP"* |
| Tranche-opening act | `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-TRANCHE-OPENING-AND-RECORD-PROMOTION-01.md` L53 | desirable late-stage extensions preserved |

Provenance note: the accepted tranche proposal is not preserved standalone (recorded in `WS5-ASSESSMENT-DELIVERABLES-01.md` L21; `MVP-PC-D2` §0); requirement text above is quoted from the secondary instruments at the cited lines. The full WS-8 proposal text is not available verbatim — reconstruction is confined to these recorded excerpts and is labelled as such.

**Stale-record warning (surfaced read-only):** `AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01/ASSESSMENT-PACKAGE.md` §D5 uses the label "WS-8" for **Lattice** integration — pre-proposal numbering. This conflicts with the current, ratified numbering (WS-8 = MCP; WS-10 = Lattice). Any future reader of the destination assessment must not conflate the two. Not corrected here (read-only discipline).

## 2. Existing Chorais MCP capability (what already exists)

Verified this session (FR-D1 §7):

- `chorais/runtime/mcp/` — `MCPTransportProtocol` (Protocol, `list_tools`/`invoke_tool`, `client.py` L11), `InMemoryMCPTransport` (L20), `MCPClientV1`, `MCPToolProviderV1`, `MCPProviderBackedWorkspaceAdapter`, `MCPProviderConfig`, `MCPToolDescriptor`, envelope/error helpers (`envelopes.py`, `errors.py`, `unified_error_mapping.py`, `tool_wrappers.py`).
- **InMemory transport only** — no stdio/HTTP/network transport exists (grep-verified; the only "http" hit is the `"http."` capability-prefix string in `provider.py` L27).
- MCP rides behind the same `DefaultToolInvoker` contract (`docs/providers/mcp_overview.md`) — i.e. the D10 "same resolution/governance path" constraint is already honoured at the in-process capability level.
- Envelope contracts incl. `replay_metadata` / `replay_sealing_contract` (`docs/providers/mcp_envelopes.md`); error mapping (`docs/providers/mcp_error_mapping.md`, `docs/design/error-handling/MCP_ERROR_HANDLING_{AUDIT,REFERENCE}.md`); example `examples/chord/mcp.chord` + tests; MCP symbols in `api_freeze_manifest.json`.

## 3. WS-8 classification (commission §B2 four categories)

| Category (commission §B2) | Assessment |
|---|---|
| Already substantially covered | **Partially** — the in-process MCP capability lane exists and is governance-path-integrated; but no external (stdio/HTTP) transport exists, and no certified-surface authority event covers any network transport surface |
| Bounded addition to an existing ECOS tranche | **No single ECOS tranche fits alone** — F:17/F:18 own knowledge-runtime/trust scope (not MCP); ECOS-J owns plugin formalisation (not transport); ECOS-H owns transport (but is unopened) |
| Separately commissioned successor | **Not required as a new entity** — ratified destinations exist (ECOS-J, ECOS-H); what is missing is activation + owner designation, not a new structure |
| **Partially overlapping several established responsibilities** | **SELECTED** — see §4 mapping |

**Classification: WS-8 = partially overlapping several established responsibilities.** The ratified Chorais MCP capability lane overlaps ECOS-J's plugin-formalisation remit (provider/tool identity, admission, governance of plugin surfaces — cf. R-01/R-02 deferred destinations) and ECOS-H's transport remit (external transports), while the existing Chorais adapter layer is the in-process substrate.

**ECOS-G candidacy rejected on evidence:** ECOS-G's ratified remit is Knowledge/Content Providers (Chorais): Knowledge Providers, Content Providers, Confluence, Git, Provider Acquisition, RAG (`AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-CLARIFICATION-01.md` L120-172) — i.e. knowledge/content acquisition lanes, not MCP capability transport or plugin formalisation. Commission §B2 requires ECOS-G/J candidates to be evidenced: **ECOS-J is evidenced as a candidate destination (plugin/tool governance); ECOS-G is evidenced as NOT a WS-8 destination.**

## 4. Traceable WS-8 requirement mapping

Every outstanding WS-8 requirement element → existing ECOS obligation → proposed receiving destination → responsible owner → dependency → future acceptance requirement. **WS-8 remains NOT STARTED throughout; owners are never invented.**

| # | WS-8 requirement element (source) | Existing ECOS obligation / capability | Proposed receiving destination (candidate, not activated) | Responsible owner | Dependency | Future acceptance requirement |
|---|---|---|---|---|---|---|
| 1 | Same resolution/governance path, no vocabulary bypass (DECISION-PACKAGE L387) | Chorais `DefaultToolInvoker` provider lane — already honoured in-process (`docs/providers/mcp_overview.md`) | Existing Chorais runtime MCP layer (capability-level, frozen-API governed) | Chorais frozen-contract governance owner (existing; M7/pin model) | `api_freeze_manifest.json` discipline; standing pauses | Any change preserves zero vocabulary bypass; certified-surface evidence per changed surface |
| 2 | Transport adapter for external MCP (stdio/HTTP) (D10 §10.2.7 "transport adapter") | ECOS-H ratified scope: Transport, Data Flow, Transformation, Provider Onboarding, BC-5 (CLARIFICATION L120-172) | **ECOS-H** (ratified, NOT opened) | **OWNER DESIGNATION PENDING** — no ECOS-H owner exists until a destination-establishing Authority act opens/commissions it | ECOS-H activation (separate Authority act); certified-surface authority event per transport surface | Per-surface certified-surface determination; D10 constraint re-evidenced on the new surface; no vocabulary bypass |
| 3 | Provider/tool identity + admission governance for MCP provider surfaces | ECOS-J ratified scope: Plugin Formalisation, Plugin Freeze, Plugin Governance; deferred destinations R-01 (RC-I11-1) + R-02 (RC-P4-1) (`MVP-RESIDUAL-CONCERNS-REGISTER-01.md` L14-50) | **ECOS-J** (ratified, NOT opened) | **OWNER DESIGNATION PENDING** — ECOS-J holds ratified structure + deferred destinations only | ECOS-J commissioning; resolution of R-01/R-02 | Plugin-identity collision and admission-refusal semantics resolved under ECOS-J formalisation without silent retirement |
| 4 | Persona+tool co-execution provider binding boundary | R-27 · RC-WS5A-TOOL-BINDING-01 (`MVP-RESIDUAL-CONCERNS-REGISTER-01.md` L720-735) — OPEN DEFERRED; owner verification found no separately established successor provider-binding governance owner | Provider-binding governance successor (destination-establishing Authority act required) | **OWNER DESIGNATION PENDING** (recorded in R-27) | Same destination-establishing act as R-27 | Co-execution impossibility reconciled under the designated owner; no owner invented here |
| 5 | Governance/allowlist representation of MCP provider identities | R-30 · RC-WS5C-PROVIDER-IDENTITY-REPRESENTATION-01 (same register, 2026-12-16) — OPEN DEFERRED | Provider-binding/frozen-contract governance successor (NOT YET COMMISSIONED) | CHORAIS-MVP-ER-01 confirmed current governance owner (instrument §2); final transfer reserved to Authority | R-30 reconsideration trigger | `@`-bearing provider identity representable through authoring + runtime contracts |
| 6 | New transport surfaces as certified surfaces | Standing-pauses review Row 6; `P-D2-RELEASE-GATE-ASSESSMENT-MATRIX-01.md` L101-105 (WS-8 named a future provider-path workstream) | Certified-surface governance (existing M7/protected-surface machinery) | Existing certified-surface governance owner | WS-8 implementation entry | Certified-surface authority event per transport surface before any external transport is admitted |
| 7 | No implementation without commission | Commission §B2: WS-8 remains NOT STARTED | n/a | Authority | This routing register (FR-D6) | Future WS-8 commission instrument must carry gates AC-01..AC-12 lineage and cite this mapping |

## 5. Overlap-and-conflict notes

1. **No duplication:** the mapping reuses existing ratified structures (Chorais MCP layer, ECOS-J, ECOS-H, R-27/R-30 concerns, certified-surface machinery). No new tranche, programme or successor entity is created; no existing obligation is duplicated or superseded.
2. **R-27/R-30/FC-2 non-merge preserved:** WS-8's provider-binding elements remain distinct concerns (R-27 co-execution impossibility; R-30 `@`-representation; FC-2 held with recommended adjudication by the R-27 destination act — `MVP-RESIDUAL-CONCERNS-REGISTER-01.md` FC-2 row). WS-8 routing does not absorb, merge or mutate them.
3. **ECOS-G explicitly not assumed:** zero WS-8/MCP-transport references found in ECOS-G's ratified scope material; its provider-acquisition remit is knowledge/content, not MCP.
4. **ECOS-I adjacency only:** ECOS-I (cross-system trust, consume/extend-only) is adjacent to WS-8 governance-path requirements but holds no WS-8 obligation; consume/extend constraint noted, no routing assigned.
5. **ECOS-F:18 non-candidacy:** F:18 scope is WS-S (trust/identity/RBAC/secrets) only (`AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01.md` L238-249); it covers no MCP or transport scope. Verified and excluded.

## 6. Gates binding any future WS-8 entry

1. WS-8 remains **NOT STARTED** — no commission issued by this routing (commission §B2).
2. Any WS-8 implementation commission must be issued by the Authority; it must resolve the §4 owner designations (rows 2, 3, 4) via destination-establishing acts before implementation entry.
3. Per-surface certified-surface authority events for each new transport surface (row 6).
4. All thirteen standing pauses remain in force; XM8/pin/frozen-API discipline unchanged (preservation posture per active-tranche `:24` entry).

## 7. AC gate evidence

| Gate | Requirement (commission §B6) | Evidence section(s) |
|---|---|---|
| AC-03 | Traceable mapping from every outstanding WS-8 requirement → existing ECOS obligation → proposed receiving tranche → owner or OWNER DESIGNATION PENDING → dependency → future acceptance requirement | §4 (rows 1-7, complete mapping), §5 (non-duplication + ECOS-G/I/F:18 exclusion evidence) |
| AC-01 (WS-8 portion) | WS-8 original requirements located and preserved; WS-8 classified into one of the four categories; WS-8 NOT STARTED | §1 (source locations + quotes + provenance note), §3 (classification table, category selected), §6 (NOT STARTED gates) |

---

*End of FR-D2. Routing-only; no WS-8 work authorised, no owner designated, no ECOS tranche activated.*
