# Tranche DECOR — ECOS-F Tranche A

```text
Status: ACTIVE
DECOR anchor: DECOR-ECOS.7 (ECOS-F Tranche A Activation)
Activated: 2026-11-18 under TA-01 (ACA-07 D-9/D-10), verbatim at
           ECOS-F/ECOS-F-TA-01-tranche-a-opening-authority-act.md
Charter provenance: TIER-1 consumed (ECOS-E/SUCCESSOR_TRANCHE_CHARTER.md,
           DRAFT/NOT APPROVED) + charter-of-record
           ECOS-F-TRANCHE-A-charter.md APPROVED by TA-01 D-4
```

---

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| TA-R1 | Technology selection binds | Go (PD-01), filesystem persistence provider (PD-02), single static binary runtime (PD-03), contract-first testing (PD-04), trunk-based serial workflow (PD-05) — per the Technology Selection Analysis Report (2026-11-18) |
| TA-R2 | Independence | Lattice shares no build, module or deployment surface with Chorais or Chord; governance records live in the ECOS-F history root; the Lattice repository carries no Fugue machinery |
| TA-R3 | Exclusion standing pauses | The ten charter §4 exclusions are standing pauses for this tranche — no excluded surface may be built, scaffolded or stubbed beyond what contract generation mechanically requires; binding until the assertion persistence path is proven |
| TA-R4 | Serial WP discipline | WP-01…WP-08 execute in order; a WP closes only with its record and passing tests |

Binding conditions: CC-1…CC-5 per TA-01 D-4 (charter §5) — tracked,
non-lapsing.

---

## Mandate and Scope

**Mandate (TA-01 D-3; charter §1):** Establish the first production-quality
single-node implementation of Lattice — prove the foundational record path:
repository bootstrap → canonical contract generation (ADR-0140) → filesystem
persistence provider → validated, persisted, integration-tested **Assertion
persistence path**.

**In scope:** WP-01…WP-08 per charter §7 (repository structure, contract
strategy, Go module bootstrap, ADR-0140 contract generation, filesystem
persistence provider, assertion persistence path, contract validation,
integration test foundation). First milestone per TA-01 D-8: Contract →
Generated Type → Filesystem Provider → Persist Assertion → Retrieve
Assertion → Contract Validation → Integration Test Success.

**Operational principles (TA-01 D-9):** Contract First · Provider Based ·
Storage Abstracted · Operationally Simple · Strongly Typed · Performance
Conscious · Future Scalable.

## Programme Alignment

**Supported programme outcomes:** O5 and O9 loci of the ECOS programme-map
ECOS-F row (knowledge & content domain; contract-evolution deltas ratified;
integration tests green; negotiation hooks registered for later validation)
— delivered through the ECOS-F evolved posture: Lattice as an independent
knowledge fabric (ACA authority chain; ADR-0142 standalone/topology-agnostic).

**Programme acceptance criteria supported:** ECOS-F Tranche A charter §8
SC-1…SC-5.

**Inherited programme obligations — dispositions (recorded; §A1 never
silently carried):**

| Obligation | Disposition |
|---|---|
| Debt-register §A1 — D1 CLI Mode B transport wiring + operator-facing installed-CLI provider invocation | **DEFERRED** — ECOS-platform entry-debt; outside Tranche A scope (charter §4; TA-R2); remains owned by the ECOS debt register for a future ECOS charter evaluation |
| Debt-register §A2 — DP-7 boundary decision (optional at charter evaluation) | **NOT TAKEN** — no authority grant for it exists in TA-01 |
| ECOS-E successor-inputs: CR-002 embedding-boundary consumer evidence | **OUT OF SCOPE for Tranche A** — no knowledge/content ingestion surface exists in scope; posture decisions remain ADR-acts, not tranche inventions |
| ECOS-E successor-inputs: DX-FC-ABYSS-001 (Abyss mechanics — ECOS-F scope) | **DEFERRED** to later ECOS-F work — excluded by charter §4 (no storage engines beyond the filesystem provider; no network service surface) |
| ECOS-I dependency (requires ECOS-F/G/H closed) | **NOTED** — unaffected by this opening; ECOS-F closure will require Tranche completion first |

**Relevant programme constraints:** ECOS-F independence posture (Lattice
separate from Chorais/Chord; governance linked); protected-area rules;
federated six-peer-root shape binds the ECOS platform side only, not the
independent Lattice repository.

## Routed DECOR Items

| Source | Item | Destination | Disposition |
|---|---|---|---|
| TA-01 D-4 | CC-1 ACA-07 Conditions 1..7 | All work packages (charter §5) | Adopted |
| TA-01 D-4 | CC-2 ADR-0140 F-4/F-F contract register production | WP-04 (register: `.fugue/work/adr-extraction/canonical-contract-register.md`) | Adopted |
| TA-01 D-4 | CC-3 G-3 crosswalk acceptance | Tracked WP item against WP-04 outputs | Adopted (tracked) |
| TA-01 D-4 | CC-4 D2-5 instrument-form / singular-plural naming flags | WP-04/F-4 production or routed future authority review — never silently lapsed | Adopted (tracked) |
| TA-01 D-4 | CC-5 C-R7 + OC-5 alignment items | Charter alignment work; recorded when touched | Adopted (tracked) |
| ACA-12 | READY WITH CONDITIONS conditions | Charter §5 (CC-1…CC-5) | Adopted (TA-01 D-10) |
| Opening preparation record | Implementation bootstrap plan §4 | WP-01 execution; TSD-1/2/3 decision points | Adopted (TSD items open; not architectural) |

## Inherited Constraints and Standing Pauses

Inherited, unlifted (no A1 grant exists; none names this opening):

- ADR-RX-01 standing pause ("no ADR-RX-01 implementation") — IN FORCE
- Post-closure cluster execution/activation/unfencing — separate recorded authority required
- xm8 freeze discipline (frozen digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`)
- HITL-3 five-fixture reference corpus — parse/IR regression sentinel
- O-R10 consensus-before-arbitration
- Certified-surface authority requirement for ECOS provider-path/transport work (AD-ECOS-D-5-CS-01) — noted: does not bind independent Lattice record work
- Deterministic-path byte-identity expectation
- Federated six-peer-root shape and frozen API surface (ECOS platform side)
- Protected-area rules (`docs/adr/`, `docs/design/`, `docs/architecture/` approval-gated)

Created at activation (TA-R3): Discovery, Understanding, Governance Runtime,
Collections, Relationships, Federation, Mesh, Placement, Recovery, Background
Re-Evaluation — Tranche A standing pauses until the assertion persistence
path is proven.

## Exit Expectations

Closure/ratification will require:

- Charter §8 SC-1…SC-5 satisfied: all eight WPs closed with records and
  passing tests; the end-to-end Assertion persistence path (create → persist
  → read back → restart re-read) conformant to ADR-0140 and validated under
  WP-07; CC-1…CC-5 all addressed; no excluded surface exists beyond
  mechanical contract-generation artefacts; the tranche record set complete.
- TA-01 D-8 first-milestone success criteria demonstrated (provider
  architecture, contract enforcement, persistence path, validation path,
  test strategy working end-to-end).
- Reconciliation per the fugue-tranche lifecycle (reconciliation →
  ratification → closure under recorded authority), consuming this DECOR
  and the session log.

## Programme Outcomes / Completion Position

Tranche A is the record-foundation tranche of ECOS-F implementation
delivery. It does not close ECOS-F: successor ECOS-F tranches (and the
ECOS-G/H positions and ECOS-I dependency) remain governed by the ECOS
programme-map and their own authority acts.

## Divergence Surfaced at Activation

TIER-1 charter (`ECOS-E/SUCCESSOR_TRANCHE_CHARTER.md`) describes ECOS-F as
knowledge/content provider delivery on the ECOS platform. Under ECOS-F's own
authority chain the mandate evolved to the independent Lattice fabric
(ACA-02…ACA-12; ADR-0142). Surfaced per fugue-tranche-open §2.4/§5; opening
authority (TA-01) remains authoritative; the TIER-1 artefact is
non-authoritative planning evidence. No ratified record is contradicted.

## End Of Tranche DECOR
