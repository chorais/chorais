# D1 — Existing ECOS Tranche and Capability Inventory 01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-DESIRABLE-WORKSTREAM-ECOS-AND-FUTURE-CONCERN-ROUTING-COMMISSION-01 (ISSUED; recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-DESIRABLE-WORKSTREAM-ECOS-AND-FUTURE-CONCERN-ROUTING-COMMISSION-01/COMMISSION-ISSUED-01.md`)
**Deliverable:** FR-D1
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Executor:** Zed (FM-M7 Fugue-Fast)
**Date:** 2026-12-22
**Classification:** Governance/routing research — read-only; no ECOS activation, no owner designation, no product implementation

---

## 0. Purpose and scope

Per commission §B1, this deliverable inventories the **existing ECOS tranches and capabilities relevant to the routing of WS-8 (MCP and External Capability Integration), WS-10 (Lattice Knowledge Integration) and WS-11 (Understanding Continuity)**, so that FR-D2/FR-D3/FR-D4 route against evidenced ECOS responsibility rather than invented ownership. This inventory is descriptive; it activates nothing and preserves all ratified structures unchanged.

Original desirable workstream definitions (inventoried here, mapped in FR-D2/FR-D3/FR-D4):

| Workstream | Source location (verified) | Recorded text (verbatim) |
|---|---|---|
| WS-8 | `.fugue/state/CHORAIS-MVP-ER/tranche-map.md` L5 | "WS-8 MCP and External Capability Integration (desirable)" — work unit of the accepted tranche proposal `CHORAIS-MVP-EXECUTION-REALISATION-TRANCHE-PROPOSAL-01`; Sequence E (desirable extensions) |
| WS-10 | `.fugue/state/CHORAIS-MVP-ER/tranche-map.md` L5 | "WS-10 Lattice Knowledge Integration (desirable)" — Sequence E |
| WS-11 | `.fugue/state/CHORAIS-MVP-ER/tranche-map.md` L5 | "WS-11 Understanding Continuity (desirable)" — Sequence E |

Binding capability text for WS-8: `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/preimplementation/DECISION-PACKAGE.md` L387 (ratified D10 §10.2.7): *"WS-8 MCP integration consumes the same resolution/governance path with a transport adapter — no vocabulary bypass."* Scope fence at L486.

Provenance limitation (known and preserved): the accepted tranche proposal `CHORAIS-MVP-EXECUTION-REALISATION-TRANCHE-PROPOSAL-01` is **not preserved as a standalone file** (recorded in `WS5-ASSESSMENT-DELIVERABLES-01.md` L21 and `MVP-PC-D2-REMAINING-DESIRABLE-MILESTONE-INVENTORY-01.md` §0). WS-8/WS-10/WS-11 requirement text is therefore reconstructed from secondary instruments (tranche-map, active-tranche, charter, DECISION-PACKAGE), quoted at the locations above. No requirement is retired or rewritten by this reconstruction.

## 1. Method and inspection basis

Read-only inspection of `.fugue/state/`, `.fugue/history/`, Chorais source (`chorais/runtime/mcp/`, docs), and the sibling lattice repository (`/Users/calum.shaw-mackay/dev/lattice` — layout only, read-only sibling-repo inspection, noted in §9). Build on the MVP-PC assessment (D2/D3/D4 at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/`) rather than redoing it. Every claim cites the inspected path; anything not directly inspected is marked UNVERIFIED/INFERRED.

## 2. ECOS programme ratified successor structure

Source: `AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01.md` (2026-12-11) + `AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-CLARIFICATION-01.md` L120-172 + `.fugue/state/ecos/tranche-map.md` L11978 (all in `.fugue/history/ECOS-ecosystem-expansion/` and `.fugue/state/ecos/`).

| Tranche | Ratified scope | Chorais relevance | Status |
|---|---|---|---|
| **ECOS-F** | Knowledge Runtime (Lattice): Discovery, Synthesis, Synaptic, Tension, Trust Fabric, Identity, AuthN/Z, RBAC, Secrets, Keys, Encryption, Governance Stewardship, Iceberg | Hosts the Lattice estate (WS-10 alignment target); F:17 OPEN+PAUSED, F:18 ratified-unopened (WS-S only) | F:17 OPEN · implicitly PAUSED (D-5); F:18 NOT OPENED |
| **ECOS-G** | Knowledge/Content Providers (Chorais): Knowledge Providers, Content Providers, Confluence, Git, Provider Acquisition, RAG | NOT the MCP/transport owner (its remit is knowledge/content provider acquisition, not MCP capability transport) | RATIFIED, NOT OPENED, NOT chartered; opening gated P-1 + P-2/BC-5 + separate Authority act (MVP-PC-D3 D-10) |
| **ECOS-H** | Data Flow, Transport, Transformation, Provider Onboarding, BC-5 (Chorais) | Transport remit is directly relevant to WS-8's "transport adapter" capability text | RATIFIED, NOT OPENED |
| **ECOS-I** | Cross-System Trust (Chorais + completed ECOS-F trust outputs; consume/extend only) | Adjacent to WS-8 governance-path requirements; consume/extend constraint binding | RATIFIED, NOT OPENED |
| **ECOS-J** | Plugin Formalisation, Plugin Freeze, Plugin Governance (Chorais + Canonical Documentation) | Directly relevant to WS-8: plugin/tool provider surfaces, identity, admission; holds deferred destinations R-01/R-02/R-20 | RATIFIED, NOT OPENED |

All of ECOS-G/H/I/J hold **ratified structure only** — none is opened, chartered or commissioned. No ownership is conferred by ratification alone (MVP-PC-D4 §5 rule 4: successor routing is not successor activation).

## 3. ECOS-F:17 — current state

Source: `.fugue/state/ecos/active-tranche.md` (inspected); `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-17-OPENING-01.md` + addendum; `AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01.md` (at ECOS-ecosystem-expansion root, not in the ECOS-F/ subdir).

- **ECOS-F:17 OPEN · ACTIVE, implicitly PAUSED** per D-5 (`active-tranche.md` L126-138) pending MVP final acceptance; operative gate is exactly the MVP disposition (MVP-PC-D3 D-5).
- **Backlog:** P3 Operator Surface Completion, P4 Iceberg Preservation, Understanding Tension Derivation Surface, DP-1..DP-6.
- **WS-G OPEN**, pending final closure (WSG-C11 + G10/AD-DP-1..4 adjudication); WS-S **uncommenced**, routed to ECOS-F:18 (see §4).
- **Zero WS-8/WS-10/WS-11 hits** in ECOS-F:17 records (verified by MVP-PC-D3; re-confirmed by this inventory's searches — no WS-8/WS-10/WS-11 requirement is owned, scheduled or referenced inside ECOS-F:17 material).

WS-G service work executed inside F:17 (knowledge-runtime services on the Lattice substrate) — evidence: `WSG-*.md` deliverables in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-Applications-Trust/` covering RegistryHub, Pathfinder, Synthesis, Synaptic, Engram candidates, preservation/replay; Engram references additionally verified in `AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01.md` and the ECOS-F:15 WS-B-5 preservation package addenda (grep hits confirmed this session).

## 4. ECOS-F:18 — ratified successor scope (WS-S only)

Source: `AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01.md`.

- L207: WS-S = **PRESERVED · ROUTED TO ECOS-F:18 · ECOS-F OWNERSHIP RETAINED**.
- L238-249: F:18 scope = WS-S only (Trust Fabric, Identity, Authentication, Authorisation, RBAC, Secrets, Keys, Encryption, Governance Stewardship, Governance Tension).
- L251: P5 Service Interfaces **blocked by AG-4** (network service exposure gated by design; SDK-SEAM-01).
- L281-286: the preservation act does **NOT** authorise ECOS-G opening or WS-S execution.
- L178-188: the old realignment conflict ("WS-S → ECOS-I") is SUPERSEDED.

**Routing consequence (recorded, not decided):** F:18 owns no MCP/external-capability or Lattice-consumer scope; neither WS-8 nor WS-10 consumer work routes to F:18.

## 5. ECOS-J — ratified but NOT opened

Source: `AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01.md`; `AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-CLARIFICATION-01.md` L120-172; searches for "ECOS-J" across `.fugue/`.

- ECOS-J = **Plugin Formalisation, Plugin Freeze, Plugin Governance** (Chorais + Canonical Documentation). RATIFIED structure; **NOT opened**.
- ECOS-J holds deferred destinations only: residual register R-01 (RC-I11-1, plugin identity collision) and R-02 (RC-P4-1, admission-refusal reason) — `MVP-RESIDUAL-CONCERNS-REGISTER-01.md` L14-50 — and R-20 (ECOS-J-DEVELOPER-DOCUMENTATION-01, deferred to ECOS-J commissioning).
- **No ECOS-J operational ownership exists.** Any WS-8 routing toward ECOS-J is routing toward a ratified-but-unopened destination whose activation is a separate Authority act.

## 6. ECOS-F:15 Lattice realisation estate

Source: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-LATTICE-REALISATION-VALIDATION-01.md` + LRV-* validation files; `AUTHORITY-ECOS-F-15-WS-S-SCOPING-DECLARATION-01.md`; WS-D preservation commit `47facab` to the lattice repo (per MVP-PC-D3 and ECOS-F:15 records).

- ECOS-F:15 validated the Lattice realisation (LRV estate) — the knowledge-runtime substrate exists as realised Go code.
- Stage-F Lattice capabilities realised at L1+L2 (in-process CLI/SDK): RegistryHub, Pathfinder, Synaptic, Synthesis, assertion admission, perspective-conditioned understanding, engram construction/persistence/retrieval (destination assessment `AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01/ASSESSMENT-PACKAGE.md` L80-84, L210-243).
- Network service exposure **ABSENT** — AG-4-gated by design (SDK-SEAM-01).

## 7. Chorais-side MCP capability inventory (existing, capability-level)

Source: `chorais/runtime/mcp/` (inspected this session — file list: `__init__.py`, `client.py`, `provider.py`, `envelopes.py`, `errors.py`, `tool_wrappers.py`, `unified_error_mapping.py`).

- `client.py` L11: `class MCPTransportProtocol(Protocol)`; L20: `class InMemoryMCPTransport`. Exported surface (`__init__.py`): `InMemoryMCPTransport`, `MCPClientV1`, `MCPTransportProtocol`, `MCPToolProviderV1`, `MCPProviderBackedWorkspaceAdapter`, `MCPProviderConfig`, `MCPToolDescriptor`, envelope helpers.
- **Transport surface is InMemory-only.** A repo-wide search for stdio/http transports in `chorais/runtime/mcp/` found no transport class other than `InMemoryMCPTransport`; the only "http" hit is the capability-prefix string `"http."` inside a `tool_family` tuple (`provider.py` L27) — not a transport. Any stdio/HTTP/network MCP transport is future work.
- Provider IDs dotted with `mcp.` prefix (e.g. `mcp.default`).
- Docs: `docs/providers/mcp_overview.md` (*"MCP is a provider lane behind the same `DefaultToolInvoker` contract"* — i.e. the D10 same-resolution-path constraint is honoured at the capability level), `docs/providers/mcp_envelopes.md` (envelope mapping incl. `replay_metadata`, `replay_sealing_contract`), `docs/providers/mcp_error_mapping.md`; `docs/design/error-handling/MCP_ERROR_HANDLING_AUDIT.md` + `REFERENCE.md`; example `examples/chord/mcp.chord` + `tests/examples/test_mcp_scena_x142.py`; unit tests `test_mcp_client_x1360.py`, `test_mcp_invoker_integration_x1360.py`; MCP symbols in `api_freeze_manifest.json`.
- Release-gate context: `P-D2-RELEASE-GATE-ASSESSMENT-MATRIX-01.md` L101-105 and P-D3 L69-70 name WS-8 a future provider-path workstream; new transport surfaces require certified-surface authority events (standing-pauses review Row 6).

## 8. Option C knowledge-capability set and WS-11 boundaries (inventory only)

Source: `.fugue/history/CHORAIS-MVP-ER/programme-charter.md` L30: *"Option C knowledge capabilities (Chorais-to-Lattice integration, knowledge discovery, assertion classification and admission, synthesis, Engram construction, understanding reuse) are preserved as desirable late-stage extensions — within the broader MVP destination, but SHALL NOT block acceptance of the core Chorais MVP (Ratification-recorded Disposition §4)."* Charter L73 preserves ECOS-F:17/F:18 positions unmodified and records ECOS-G/H/I as consume/extend-only, ECOS-J governing plugin formalisation, ECOS-F retaining Lattice and Trust Fabric responsibilities.

Tranche-opening act L53 (`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-TRANCHE-OPENING-AND-RECORD-PROMOTION-01.md`): *"Lattice knowledge integration and understanding continuity remain desirable late-stage extensions."*

WS-11's binding FC parameters (Instrument B) are summarised verbatim in the active-tranche session log `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` `:24-instruments-abc-recorded-fr-ws9-released` (L2081 area): WS-11 → explicit HIGH-VISIBILITY FUTURE CONCERN `MVP-FC-WS11-UNDERSTANDING-CONTINUITY-01`, FUTURE CONCERN / STRATEGIC CAPABILITY, OPEN / NOT COMMISSIONED, HIGH VISIBILITY / SEQUENCING RESERVED, PRIMARY OWNER: AUTHORITY DESIGNATION PENDING. Full registration proposal in FR-D4.

## 9. Sibling lattice repository inspection (read-only, noted as sibling-repo evidence)

Source: `/Users/calum.shaw-mackay/dev/lattice` (layout inspection only, this session).

- Confirmed real Go estate: `go.mod`/`go.sum`, `internal/` packages including `absence`, `assertion`, `discovery`, `fabric`, `certify`, `confidence`, `contract`, `determination`, `descriptor`, `exchange`, `fidelity`, `harness`, `addressing`, `behaviour`/`behaviourgen`, `assessment`, `authoritytrust`, `evolution`, `generation` (first 20 entries shown); `cmd/` binaries including `lattice`, `lattice-exchange`, `understanding`, `semantic-matrix`, `conformance`, `certify`, `fidelitycheck`, `restartcheck`, `lifecycle`, `reeval`, `registergen`; plus `sdk/`, `contracts/`, `docs/`, `tests/`, LRV/preservation scripts (`scripts-pfr`, `scripts-rr`, `scripts-syn`, `scripts-synaptic`).
- This corroborates §6: the Lattice capability estate (assertion, discovery, fabric/exchange, understanding) exists as realised code — while **no Chorais-side consumption of it was found** (Chorais→Lattice zero cross-references per destination assessment §D5, L210-243; re-confirmed as the basis for FR-D3's coverage matrix).

## 10. Capability-to-responsibility map (feed for FR-D2/FR-D3/FR-D4)

| Capability area | Existing holder / evidence | Gaps observed |
|---|---|---|
| MCP capability lane (in-process) | Chorais `chorais/runtime/mcp/` (§7); governance-path-integrated per D10 | No stdio/HTTP transports; per-surface certified-surface authority events required |
| Plugin/tool identity + admission governance | ECOS-J ratified scope; deferred destinations R-01/R-02; R-27 (RC-WS5A-TOOL-BINDING-01) OWNER DESIGNATION PENDING | ECOS-J unopened; no provider-binding governance owner established |
| Transport / data flow (Chorais) | ECOS-H ratified scope (Transport, Data Flow, Transformation, Provider Onboarding, BC-5) | ECOS-H unopened |
| Knowledge runtime (Lattice substrate) | ECOS-F:15 realisation; ECOS-F:17 WS-G services; F:17 paused | Network exposure AG-4-gated; F:17 closure pending MVP disposition |
| Knowledge/content providers (Chorais) | ECOS-G ratified scope | NOT opened, NOT chartered; gated P-1/P-2/BC-5 + D-10 |
| Lattice consumer integration (Chorais→Lattice) | **None found** — zero cross-references | No Chorais-side consumer obligation exists anywhere in ratified ECOS scope |
| Understanding continuity / reuse | Option C set (charter L30); WS-11 desirable unit | No ratified requirement; no owner; no destination — FC registration proposed (FR-D4) |

## 11. AC gate evidence

| Gate | Requirement (commission §B6) | Evidence section(s) |
|---|---|---|
| AC-02 | Existing ECOS contracts inspected and inventoried | §2 (ratified F/G/H/I/J structure), §3 (F:17 state + zero WS-8/10/11 hits), §4 (F:18 scope), §5 (ECOS-J ratified-unopened), §6 (F:15 Lattice estate), §7 (Chorais MCP estate), §8 (Option C / WS-11 parameters), §9 (lattice sibling repo), §10 (capability-responsibility map) |

---

*End of FR-D1. Read-only inventory; nothing activated, owned or routed by this file.*
