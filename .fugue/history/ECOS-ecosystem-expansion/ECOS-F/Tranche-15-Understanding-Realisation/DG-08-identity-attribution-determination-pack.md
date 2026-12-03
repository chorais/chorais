# DG-08 — Identity and Attribution Determination Pack

<!-- PROMOTION METADATA (ADDENDUM-02 §4 — additive only, content unaltered) -->
<!-- Ratified By: ECOS Authority -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-DG-08-DISPOSITION-01 -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Role: DG-08 Decision Record — Authoritative Identity and Attribution Baseline -->
<!-- Dispositioned by: AUTHORITY-ECOS-F-15-DG-08-DISPOSITION-01 -->
<!-- Promotion recommended by: ECOS-F-15-WS-B-1-review-report.md §11 (first F:15 foundation package) -->
<!-- Promoted from: .fugue/work/tranche-candidates/ECOS-F-15/WS-B/ (candidate original preserved) -->

<!-- DISPOSITION METADATA (ADDENDUM-02 §6 — additive only, content unaltered) -->
<!-- Status: DISPOSITIONED — DG-08 CLOSED by AUTHORITY-ECOS-F-15-DG-08-DISPOSITION-01 -->
<!-- Adopted: DP-ID-A=A, DP-ID-B=A, DP-ID-C=A, DP-ID-D=A, DP-ID-E=A, DP-ID-F=A, DP-ID-G=A, DP-ID-H=A -->
<!-- Promotion review pending (ADDENDUM-02 §6 mandatory promotion review; ADDENDUM-03 lifecycle) -->

**Parent Act:** AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 (§WS-B-2/WS-B-3 "PACK FIRST"; §4 parallel authorisation)
**Gate:** DG-08 Identity and Attribution Gate (AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-01) — **CLOSED** (AUTHORITY-ECOS-F-15-DG-08-DISPOSITION-01)
**Status:** DISPOSITIONED — all RECOMMENDED postures adopted in full (DP-ID-A..H all Option A). WS-B-2/WS-B-3 implementation authorised.
**Date:** 2026-12-03
**Evidence classification:** All findings carry citations (file + locator). Where the corpus is silent this is stated as SILENT — never inferred into existence. Analyst recommendations are labelled RECOMMENDED and remain subject to Authority determination.

---

## 1. The gate questions (ADDENDUM-01, DG-08)

> What identities must exist for: Understanding Event, Engram, Derived Assertion, System Invocation, Provider Execution? What attribution is mandatory? Role binding requirements? Permission model requirements?

## D1 — Identity doctrine corpus review

### D1.1 The ratified identity spine

**IR-1 identity discipline — ADR-0140 Determination 4** (`chorais/docs/adr/ADR-0140-canonical-lattice-object-schema.md` L575–581):

> "every contracted object carries exactly one canonical identifier of the grade its owning ADR ratifies (fabric-scoped relationship identity per ADR-0118 Determination 1; canonical assertion identity per ADR-0116; registry identity per ADR-0121; record identity per the owning record ADR)"

**Declaration, not issuance — ADR-0146 AA-3/AA-4** (`chorais/docs/adr/ADR-0146-addressability-and-discovery-architecture.md` L845–918). AA-3 determines the negative posture, quoting ratified ADR-0151 D-5:

> "IDENTITY EXISTS BY DECLARATION; NO ISSUER IS ARCHITECTURALLY REQUIRED (ADR-0151 D-5, ratified): 'Identity exists by declaration; no issuer is architecturally required … issuance/reservation/allocation out of scope … must preserve IP-5 (locally generatable) and IP-6 (centrally unallocated), enter only by separate authority act.'"

AA-4 records the residual: "the positive question (who issues, by what mechanism) is RECORDED, NOT DISSOLVED — it routes to GOV / F10-OQ1 and stands as the TR-10 cataphatic gap."

**Consequence:** any F:15 identity model must be **record-path identity** (locally generatable, declaration-based, registry-addressable), never an issuance system. Introducing issuance mechanics in F:15 would require the separate authority act AA-3/AA-4 reserve — and would contradict ADR-0147 REG-3.7, which consumes ADR-0151 "unchanged — D-5 identity exists by declaration; issuance mechanics not exercised" (`ADR-0147-registry-architecture-and-canonical-meaning.md` L1134–1145, Non-Responsibilities §7 citation).

### D1.2 The ratified attribution spine

**Anonymous mutation prohibition — PSU-004** (`platform-decisions/PSU-004-identity-authentication-attribution.md` L275–287):

> "The platform must prevent: Anonymous mutation / Anonymous administration / Anonymous governance activity. Every operation must be attributable to an authenticated identity."

The Core enforces authentication but "does not prescribe authentication technology" (L291–315) — mechanisms are implementation concerns; the identity *principle* is platform doctrine.

**Event attribution roles — ADR-0123 D-6**, as contracted on FA-UNDERSTANDING-EVENT (`lattice/contracts/families/fa-knowledge.yaml` L1211–1217): Attribution is an exactly-one StructuredRecord carrying "Requested By, Executed By, Reviewed By, Approved By"; the regime is "refined by CAND-0126".

**Planning reconciliation ratification** (`AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01.md` §2.6 L248–255, promoted RC-15-1): the identity-posture table determines Understanding (process) = no identity; Understanding Event = first-class identity; Engram = identity complete except AD-14-ENGRAM-1 gaps; Derived Assertions = encapsulated, not independently addressed; Roles/Permissions = GOV-owned, role bindings only via AUTH commission (AUTH-HOLD-01 active); identity issuance = GA-1 D-3 future-programme, out of F:15.

### D1.3 Roles and permissions: what the corpus actually holds

- **SILENT.** No corpus document defines a role model or a permission model (G-8; planning reconciliation §2.6: "No knowledge in corpus of role or permission models").
- **Ownership.** Roles/permissions are GOV-owned (FT-4; ADR-0148); binding authority sits with the AUTH commission.
- **AUTH-HOLD-01** (`lattice/design-concerns/candidates/auth-01/interview-sessions/AUTH-HOLD-01.md` L54–62): AUTH "enters HOLD status" — "No further interview rounds shall be commissioned solely to restate, refine or challenge findings already recorded in AUTH-R001 unless materially new evidence becomes available." The hold records as outstanding: a complete authority chain, reviewer appointments, approval assignments, canonical artefact ownership assignments, operational escalation routes (L33–39, L74–109).
- **PSU-005** (`platform-decisions/PSU-005-governance-and-core-boundary.md`) fixes the governance/Core boundary: governance decides, Core enforces.

**Consequence:** WS-B-3 (Roles & Permissions) cannot be *discovered* into existence; it can only be *determined* by the Authority or *bound* by the resumption of AUTH discovery. The pack's role-permission section therefore proposes a minimal, surface-level model that satisfies WS-B's exit criteria without inventing governance doctrine.

## D2 — Identity requirements per entity (gate question 1)

| Entity | Identity posture | RECOMMENDED determination |
|---|---|---|
| **Understanding Event** | First-class record identity: `{FA-UNDERSTANDING-EVENT, id}` (planning reconciliation §2.6; FA-UNDERSTANDING-EVENT `Id` field, fa-knowledge.yaml L1091–1096). Persisted immutable (D1 DP-D=A). | Identity is **required** and already contract-complete. No new identity machinery needed — record-path identity only |
| **Engram** | Identity exists; obligations complete except AD-14-ENGRAM-1 contract gaps | No new identity obligation; the contract gaps are WS-B-5 work, gated by DG-04/DG-03 |
| **Derived Assertion** | **Encapsulated, not independently addressed** (planning reconciliation §2.6): exists within the engram whose inputs make it derivable; promotion to a standalone addressed record class requires an Authority Register revision (F14-RC-D6 row 8) | No independent identity in F:15; identity-by-containment (locatable via engram identity + internal index). DG-04 governs any promotion |
| **System Invocation** | SILENT as a record class. The corpus records invocation context, not invocation identity: Event `Provenance` (illustrative classes System Initiated, Human Initiated, Persona Requested, Replay — fa-knowledge.yaml L1203–1210, "NOT a closed set") | RECOMMENDED: **no new record class**. Invocation identity is attribution content within the Event's Provenance/Attribution records (executor principal + invocation class + determinism profile, fa-knowledge.yaml L1198–1217). Creating a SYSTEM-INVOCATION class would be a register addition the corpus never ratifies |
| **Provider Execution** | The Understanding Provider is a provenance-grade StructuredRecord field (fa-knowledge.yaml L1138–1145): "Provider identity and relevant versions, including underlying model versions (ADR-0123 D-6 — execution capability, not a Registry Artefact)" | RECOMMENDED: provider identity remains a **field-grade provenance record**, never a Registry Artefact identity. Provider *framework* ownership (F9-FC6) remains unowned (ECOS-F:8:8 D-4 UUC-5) and routes to the Authority — out of DG-08 scope |

**Understanding (the process):** no identity — process, not artefact (planning reconciliation §2.6, DD-1). Engine provenance (which understanding engine executed) is recorded on the Event — this is provenance content, not a distinct identity class. This preserves the position ratified during planning reconciliation against the compacted-session question: Understanding is an engine/process; the Event is its persisted execution record.

## D3 — Mandatory attribution (gate question 2)

RECOMMENDED mandatory attribution set for interpretive surfaces, each element already corpus-grounded:

1. **Requested By** — the invoking principal (human, system actor or persona class), per ADR-0123 D-6.
2. **Executed By** — the executing principal/engine.
3. **Reviewed By / Approved By** — governance roles where the owning-system decision occurred (candidate discipline: understanding proposes, owning systems decide).
4. **Provider identity and model versions** — for provider-executed understanding (fa-knowledge.yaml L1138–1145).
5. **Determinism Profile** (L1198–1202) — execution reproducibility posture.
6. **Supplier attribution for confidence** — DP-6 (producer supplies) requires the confidence-supplying principal to be attributable; an unattributed confidence value cannot satisfy "no actor possesses unilateral confidence authority".

The enforcement principle is PSU-004: **no anonymous mutation on interpretive surfaces** (WS-B-2 exit criterion). Attribution is recorded on the Event (the execution record); the Understanding Result is transient (D1 DP-E) and carries attribution only by being copied into the persisted Event/Engram Candidate.

## D4 — Role bindings and permissions (gate questions 3–4)

**Corpus position: SILENT (G-8), GOV-owned, AUTH-HOLD-01 active.** The pack proposes the *minimum* model that satisfies WS-B-3's exit criteria ("Roles defined. Permissions defined. Role bindings governed. Interpretive access model documented.") without authoring governance doctrine the corpus does not contain.

RECOMMENDED — four principal classes, mapped to the already-ratified ADR-0123 attribution roles:

| Principal class | Binds to | Powers on interpretive surfaces |
|---|---|---|
| **Operator** (human) | Requested By | May invoke understanding; may supply inputs; may craft successors |
| **System Actor** | Executed By | Executes understanding; emits candidates; never decides (candidate discipline) |
| **Governance/Authority** | Reviewed By, Approved By | Decides candidate promotion; owns policies, thresholds, behaviour categories |
| **Provider** | Understanding Provider record | Executes reasoning; carries no knowledge authority (INV-1: execution artefact never carries knowledge-state) |

RECOMMENDED permission posture: permissions attach to **surfaces and operations** (invoke, construct, supersede, promote, configure policy), not to knowledge semantics — consistent with PSU-005's governance/Core boundary and with the never-decides rule (D13 §10). Role bindings themselves are records; binding changes are governed acts, not silent configuration.

**Explicitly out of scope for F:15** (unless the Authority determines otherwise): authentication technology (PSU-004 leaves it to implementation), identity issuance (AA-3/AA-4; D-3 future programme), a full enterprise RBAC. If the Authority wants a deeper model, the path is resumption of AUTH discovery under a materially-new-evidence finding — AUTH-HOLD-01 prohibits re-interviewing the same corpus.

## D5 — Recommended determination options

| ID | Question | Options | RECOMMENDED |
|---|---|---|---|
| DP-ID-A | Identity issuance posture for F:15 | (A) record-path identity only; issuance untouched. (B) begin issuance mechanics | **A** — required by AA-3/AA-4 and ADR-0147 REG-3.7; B contradicts ratified doctrine |
| DP-ID-B | System Invocation identity | (A) attribution-content within Event Provenance/Attribution. (B) new SYSTEM-INVOCATION record class | **A** — corpus ratifies no such class; B is a register addition without doctrine basis |
| DP-ID-C | Provider Execution identity | (A) field-grade provenance StructuredRecord (existing). (B) promote provider to Registry Artefact | **A** — ADR-0123 D-6 says execution capability, not Registry Artefact; F9-FC6 ownership routed separately |
| DP-ID-D | Derived Assertion identity | (A) encapsulated, identity-by-containment. (B) independent addressed identity now | **A** — planning reconciliation determines A; B requires the F14-RC-D6 row-8 register revision, which is DG-04 territory |
| DP-ID-E | Mandatory attribution set | (A) six-element set per D3. (B) minimal three-element (Requested/Executed only) | **A** — DP-6 and PSU-004 require supplier and governance attribution; B cannot detect anonymous mutation of confidence |
| DP-ID-F | Roles | (A) four principal classes per D4. (B) defer roles beyond F:15 | **A** — WS-B-3 exit criteria and Amendment A-1 make roles non-droppable; the minimal set invents no governance doctrine |
| DP-ID-G | Permissions | (A) surface-operation permissions per D4. (B) knowledge-semantics permissions | **A** — PSU-005 boundary; B would let permissions mutate meaning |
| DP-ID-H | AUTH-HOLD-01 treatment | (A) hold respected; role/permission determination made by Authority act directly. (B) resume AUTH discovery | **A** for F:15 scope (the minimal model needs no new interview evidence); the hold remains active for deeper governance discovery |

## D6 — Routed / open items

| Item | Route | Basis |
|---|---|---|
| Identity issuance mechanics | GOV / F10-OQ1 (recorded deferral; D-3 future programme) | AA-3/AA-4 |
| Positive authority attribution (TR-10) | :12:7 and GOV | AA-5 |
| Attribution regime refinement | CAND-0126 | fa-knowledge.yaml L1217 |
| Provider framework ownership (F9-FC6) | Authority (unowned; ECOS-F:8:8 D-4 UUC-5) | Out of DG-08 scope; must be dispositioned before WS-D provider work |
| Deeper roles/permissions discovery | AUTH-HOLD-01 hold; resumption only on materially new evidence | AUTH-HOLD-01 L62 |
| Confidence supplier attribution mechanics | WS-B-1 D1 §4 item 4 (joint) | DP-6 |

*End of DG-08 pack.*
