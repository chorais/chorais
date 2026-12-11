# WSG-PF6 — Stewardship Pattern Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (§6 Application Of Service Pattern, §10 WSG-PF6) · ADDENDUM-01 (§2 PF-P1) · SERVICE-REALISATION-01-DISPOSITION-01 (§9 SP-1..SP-6)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / test run / accepted record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~87%). The six service-pattern invariants (SP-1..SP-6) are programme guidance elevated by Phase-1 disposition; each is dispositioned here exactly as the commission requires: **Accepted / Modified / Rejected**, with evidence and any deviation justification.

## 1. Scope of assessment

**Fact (accepted record):** the Phase-1 disposition
(`AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01` §9) elevated six service-pattern
invariants into programme guidance and directed that Pathfinder "shall explicitly disposition
SP-1..SP-6 and justify any deviation" before implementation. This deliverable performs that
disposition.

**Fact:** Pathfinder's stewardship responsibility of record (WSG-S3, accepted): Discovery,
Navigation, Path Analysis, Collection Traversal. The inventory (WSG-PF1) maps this to the realised
and proposed surface set; the pattern assessment below is performed against that mapping.

## 2. SP-1 — Stewardship Derivation

> Service boundaries derive from stewardship responsibilities.

**Disposition: ACCEPTED. Zero deviation.**

**Evidence:**

- **Fact (WSG-S3, accepted):** Pathfinder's boundary derives from the stewardship domain
  *Pathfinder Stewardship* (Discovery / Navigation / Path Analysis / Collection Traversal) — not
  from a technical decomposition. The Phase-2 commission (§3) restates this: responsible for
  discovery, navigation, traversal, path finding, collection exploration, knowledge location; **and
  not** understanding formation (Synthesis), governance decisions (Governance), registry
  stewardship (RegistryHub).
- **Fact:** the naming model of record assigns every realised and proposed command to a stewardship
  owner before any surface decision (WSG-PF2 §2): `discover` → Pathfinder; `traverse`/`explore`/
  `collections`/`relationships`/`explain` → Pathfinder; `query`/`understand` remain Lattice/
  Synthesis-owned and are not absorbed into Pathfinder.
- **Fact:** the distinction determinations demanded by the commission (AC-WSG-PF8/9/10) are
  dischargeable precisely because the boundary derives from stewardship: Pathfinder ≠ Synthesis
  (locates vs forms), Pathfinder ≠ RegistryHub (finds vs serves meaning), Pathfinder ≠ Governance
  (explains its own decisions vs decides).

**Deviation justification:** none required — no deviation exists.

## 3. SP-2 — Stateless Read Plane

> Reading scales independently whenever possible.

**Disposition: ACCEPTED. Zero deviation.**

**Evidence:**

- **Fact (exercised):** discovery over identical inputs produces **byte-identical outcomes across
  filesystem, SQLite and PostgreSQL** — `internal/discovery/corpus_test.go` (28 fixtures,
  byte-determinism + non-mutation checks, all green at session time). A read plane that is
  byte-deterministic cross-provider is stateless by construction.
- **Fact (WSG-D1 row 3, accepted, not reopened):** Pathfinder is independently scalable, very high
  read / low write, Tier-3 state — the "cleanest independent scaling" candidate in the family.
- **Fact (exercised):** zero-result discovery persists a regenerable Tier-3 record (round-trip
  verified, empty-set ordering digest) — reads never mutate the authoritative estate.
- **Fact (WSG-D2, accepted):** Pathfinder is capability-placed and stateless-friendly; discovery
  results are Tier-3/regenerable and belong to the disseminated store classes, not the
  authoritative store.
- **Inference:** session records are the only Pathfinder-authored state, and they are optional-
  persistence evidence artefacts — the read plane itself carries no authority.

**Deviation justification:** none required.

## 4. SP-3 — Governed Write Plane

> Writing remains coupled to governance.

**Disposition: ACCEPTED. Zero deviation.**

**Evidence:**

- **Fact:** all Pathfinder session persistence flows through the certified, admission-wrapped
  store: the exercised zero-result discovery persisted its record with `round_trip_verified: true`
  through the same certified write path as every other record class. No Pathfinder surface writes
  outside admission.
- **Fact:** Pathfinder **never creates knowledge**. Discovery records what was found and why;
  assertions, relationships and engrams enter the estate only through governed import/persist
  surfaces owned by Lattice/Registry stewardship (SDK governed-write boundary, accepted).
- **Fact (exercised):** the DM-1 chain's first stage is GOVERNANCE-FILTER and its class resolution
  consults the registry seam with pinned register revision (`mode class, revision 18, regime RG-1`
  — exercised trace, WSG-PF3 §1) — reads are themselves governance-mediated.
- **Fact (exercised):** scope violations produce content-free denial records (`denial: true` +
  `denial_reason`), not silent passes — the write of evidence about refusal is itself governed.
- **Fact:** the proposed traversal model (WSG-PF3 §2) is read-only over immutable certified
  relationship records; admissibility condition 1 requires resolution through B-7 and condition 2
  requires acceptance state — traversal cannot surface unaccepted knowledge.

**Deviation justification:** none required.

## 5. SP-4 — Revision-Disclosed Dissemination

> Copies must disclose their revision position.

**Disposition: ACCEPTED. One flagged partial, at session granularity — not a deviation.**

**Evidence:**

- **Fact (exercised):** the discovery chain trace discloses its register revision in the authority
  consultation: `authority consulted: class FA-ASSERTION (mode class, revision 18, regime RG-1)`.
- **Fact:** `discovery.RegisterRevision = 18` is **pinned and enforced** (also registryseam/query/
  assessment); chain traces, audit surfaces and `Session.Revision()` all disclose it; envelope
  revisions are disclosed per document.
- **Fact (WSG-PF4):** cross-service traversal posture of record — a Pathfinder node consuming a
  disseminated copy must disclose its revision position; stale copies refuse, never silently serve.

**Flagged partial (Fact + Inference):** the runtime discloses *register* revision everywhere, but
there are **no discovery/traversal/runtime version identity constants** (VR-1..4 of ADDENDUM-02
§3). Session-level version identities (Discovery Version, Runtime Version, Registry Revision as a
recorded triple; Traversal Version; Collection/Scope Version; explanation-attributable versions)
are therefore **partially compliant today**: revision position is disclosed, version identities are
a realisation requirement. This is recorded in the realisation-gap register (WSG-PF7) as
**VR-1..4: partial — version identities required**.

**Deviation justification:** none — SP-4 as stated (copies disclose revision position) is
satisfied; VR completeness is an additive realisation requirement, not a pattern deviation.

## 6. SP-5 — Fail-Closed Posture

> No silent fallback. No silent degradation.

**Disposition: ACCEPTED. Zero deviation.**

**Evidence (all exercised this session, exact outputs in WSG-PF3 §6):**

| Behaviour | Exercised outcome |
|---|---|
| Scope violation (PF-E107 class) | Content-free denial record, `denial: true` + `denial_reason` quoting the ratified scope set (ECOS-F:6 Scoped Read-Path Enumeration); exit 0 with explicit refusal record. |
| Invalid request (PF-E105) | `ET-1 discovery-request [E-UNKNOWN-FIELD] (bogus_key)`; exit 1. |
| Unknown class | Registry-seam refusal: `FA-UNICORN ... is not a register class`; exit 1. |
| DM-8 accelerator narrowing violated (PF-E100 class-level) | `collection filter class GOVERNANCE is outside the requested scope; the accelerator narrows, never widens (DM-8)`; exit 1. |
| Query filter outside capability advertisement (PF-E104) | `ET-1 query [E-UNKNOWN-FIELD] (NonexistentField)`; exit 1 — including unadvertised *valid* fields (`Lifecycle=Draft` refuses identically). |
| Zero results (PF-NR contract) | **Valid completion**, not failure: exit 0, persisted explainable record, empty-set digest. |

**Fact:** the failure taxonomy mapping (WSG-PF3 §6) shows the realised posture is fail-closed at
every exercised boundary; the *no-result* contract is the deliberate, principled exception —
"nothing found" is an explainable completion, never silently converted into a failure or into
fallback results.

**Deviation justification:** none required.

## 7. SP-6 — Hybrid Surface Maturity

> CLI ↓ SDK ↓ Service API as capability maturity increases.

**Disposition: ACCEPTED. Zero deviation.**

**Evidence:**

- **Fact:** discovery is realised at **both** the CLI surface (`lattice discovery` via B-8;
  `lattice discover` via DM-1 chain) **and** the SDK (`Session.Discover`) with CLI↔SDK parity
  tests passing (`TestSDKDiscoverCLIParity`, `TestSDKDiscoverCollectionNarrowing`) — exactly the
  CLI→SDK maturity step the invariant prescribes.
- **Fact (accepted, not reopened):** SDK-M1 #6 / SDK-D1 classify discovery as **OUTCOME-B** via the
  executor seam; realised under SDK-R2. SDK-D3 places a multi-consumer discovery *service* at
  future posture: "only if discovery demand becomes cross-team (P5 posture)".
- **Fact:** no Pathfinder Service API is proposed by this programme; the service-API step remains
  gated by SDK-D3 posture and AG-4 / WS-S trust posture, consistent with the SDK-SEAM disposition
  boundary model (CLI ↓ SDK ↓ Service API ↓ Internal).
- **Inference:** the maturity ladder is not a mandate to build every step immediately — it is a
  sequencing rule. Pathfinder currently sits at CLI+SDK for discovery, CLI-only-or-proposed for the
  remaining commands (traverse/explore/collections/relationships/explain — realisation register,
  WSG-PF7), which is the correct position on the ladder for their maturity.

**Deviation justification:** none required.

## 8. Disposition summary

| Invariant | Disposition | Deviations | Evidence anchors |
|---|---|---|---|
| SP-1 Stewardship Derivation | **ACCEPTED** | None | WSG-S3; WSG-PF1/2; boundary determinations |
| SP-2 Stateless Read Plane | **ACCEPTED** | None | Cross-provider byte-determinism (corpus tests); WSG-D1 row 3; exercised zero-result persistence |
| SP-3 Governed Write Plane | **ACCEPTED** | None | Certified admission-wrapped persistence (exercised); Pathfinder never creates knowledge; governed reads |
| SP-4 Revision-Disclosed Dissemination | **ACCEPTED** | None (VR partial flagged as realisation requirement) | RegisterRevision 18 pinned + disclosed (exercised trace); VR-1..4 gap registered |
| SP-5 Fail-Closed Posture | **ACCEPTED** | None | Six exercised refusal/zero-result behaviours; no-result contract |
| SP-6 Hybrid Surface Maturity | **ACCEPTED** | None | CLI+SDK parity realised for discovery; Service API correctly deferred per SDK-D3/AG-4 |

## 9. Pattern reusability finding

**Determination:** the RegistryHub service pattern **transfers**. All six invariants disposition
ACCEPTED with zero deviations against a stewardship domain (discovery) that is materially different
from the registry domain (meaning stewardship) — different state profile, different write posture,
different consumer class. The one flagged partial (VR session-level version identities) is an
additive realisation requirement, not a pattern failure; it is shared with RegistryHub's own VR
posture and is registered for realisation.

**Inference:** the pattern's reusability is now evidenced by *two* dispositions (RegistryHub,
Pathfinder). Phases 3–5 (Synthesis, Governance, Iceberg) should expect the same disposition
mechanics: inventory → SP disposition against exercised evidence → gap register.

**Posture:** SP-1..SP-6 formally dispositioned — 6/6 ACCEPTED, zero deviations, one flagged
realisation requirement (VR-1..4) carried in the WSG-PF7 gap register. AC-WSG-PF4 is satisfied at
this deliverable.
