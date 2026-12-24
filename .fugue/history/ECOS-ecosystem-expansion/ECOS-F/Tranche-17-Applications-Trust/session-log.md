# ECOS-F:17 — Applications, Runtime Surfaces & Trust Foundations · Session Log

Tranche: ECOS-F:17 — Applications, Runtime Surfaces & Trust Foundations
Session ID: ECOS-F:17-opening
Date of opening: 2026-12-10
Mode: Usability + Trust + Applications
Status: OPEN · ACTIVE · APPLICATIONS, RUNTIME SURFACES & TRUST FOUNDATIONS

---

## 1. Tranche Identity & DECOR Anchor

| Field | Value |
|---|---|
| Tranche | ECOS-F:17 |
| Formal name | ECOS-F:17 — Applications, Runtime Surfaces & Trust Foundations (of record — AUTHORITY-ECOS-F-17-OPENING-01 Classification: "Applications, Runtime Surfaces & Trust Foundations"; identity established by the authority acts, not by opening interview) |
| Parent branch/megatranche | ECOS-F (ECOS-ecosystem-expansion) |
| Tech lead | figurativelycthulhu (carried from F:15/F:16 practice — disclosed as such; no new personnel values recorded by the opening acts) |
| Executor | Fugue Agent (Zed) (carried from F:15/F:16 practice — disclosed as such) |
| Mode | Usability + Trust + Applications (of record — OPENING-01 §§2/8/9 and §14: F:15 Proof Of Existence → F:16 Proof Of Operational Utility → F:17 Proof Of Usability and Proof Of Trust; distinguishes this tranche from "Understanding + Realisation" (F:15) and "Operationalisation + Utility + Services" (F:16)) |
| Location (records) | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-Applications-Trust/` |
| Results location | `tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/` |
| Purpose | Answer: how do real people, real applications, real services and real organisations use and trust Lattice? (OPENING-01 §2). Tranche-15 established Proof of Existence; Tranche-16 established Proof of Operational Utility; Tranche-17 establishes Proof of Usability and Proof of Trust (OPENING-01 §14) |
| DECOR anchor | DECOR-ECOS.F-17 — ECOS-F:17 Tranche Activation (of record — OPENING-01 §15; no opening interview held for this tranche) |
| Charter provenance | TIER-1 — SUCCESSOR_TRANCHE_CHARTER.md (DRAFT · Authority NOT APPROVED, generated from ECOS-F:16 closure evidence; verified §1); superseded where AUTHORITY-ECOS-F-17-OPENING-01 + ADDENDUM-01 differ |
| Session log naming | `session-log.md` (carried F:15/F:16 convention) |
| Lineage | …ECOS-F:15 (COMPLETE · ACCEPTED · RECONCILED · CLOSED 2026-12-10 — LATTICE REALISED) → ECOS-F:16 (COMPLETE · ACCEPTED · PRESERVED · RECONCILED · RATIFIED · CLOSED 2026-12-10 — UNDERSTANDING OPERATIONALISED) → **ECOS-F:17** |
| Predecessor | ECOS-F:16 — Operationalisation Tranche — COMPLETE · ACCEPTED · PRESERVED · RECONCILED · RATIFIED · CLOSED 2026-12-10; closure evidence: `Tranche-16-Operationalisation-Validation/closure-record.md` §Final Closure Decision · TRANCHE_CLOSURE_REPORT.md (AC-TC16-1..7, TD-TC16-1..4 VERIFIED) · ratification-record.md · reconciliation-record.md · closure-authority-record.md · SUCCESSOR_TRANCHE_CHARTER.md · session-log §58; preservation commit + tag `ecos-f16-operational-understanding-baseline` both estates (lattice HEAD `1374f10`, tag verified) |
| Successor batches | Workstreams T17-W1 WS-G (Applications & Runtime Surfaces) · T17-W2 WS-S (Security & Trust) — both ACTIVE by OPENING-01 §4/§15; execution work commissioned workstream-by-workstream (R-17-4) |

## 2. Governance Rulings (recorded at activation, binding)

| # | Ruling |
|---|---|
| R-17-1 | Fourteen foundational assumptions inherited — Perspective Conditioning · Multi-Perspective Conditioning · Confidence Families · Interpretation Vocabulary · Knowledge Evolution · Cross-Service Understanding · Operational Recovery · Governed Runtime Behaviour · Replay · Recovery · Governance · Traceability · Evidence Lineage · Buildability remain accepted foundations, not re-litigable unless explicitly reopened by Authority Act (OPENING-01 §5) |
| R-17-2 | `lrv` remains the Permanent Reference Instrument — Authoritative · Replayable · Auditable; shall not be retired; future operational surfaces coexist with it (OPENING-01 §10) |
| R-17-3 | `lrv` is a Protected Programme Asset — roles RP-1..RP-5 permanently assigned (Reference Runtime · Canonical Example Executor · Replay Investigation Runtime · Coverage Verification Runtime · Architecture Validation Runtime); behavioural change classes LC-1..LC-9 require an explicit Authority act before implementation; routine Bug Fix / Refactoring / Documentation / Performance / Build / Developer Ergonomics work producing no behavioural change proceeds without escalation; escalation triggers AT-1..AT-5 (ADDENDUM-01 §§4–8) |
| R-17-4 | Serial commissioning retained — G-11 retained; G-12 retained; each workstream execution requires its own recorded authority commission (carried R-16-4); WS-G and WS-S are ACTIVE by the opening act, but their execution work is commissioned workstream-by-workstream |
| R-17-5 | Documentation runtime distinction — future documentation shall explicitly distinguish Reference Runtime → Operational Runtime → Application Runtime, avoiding confusion of Validation with Operational Usage (ADDENDUM-01 §12) |
| R-17-6 | Mandatory carry-forward review — the first charter, assessment or execution package of each workstream shall explicitly disposition CF-LRV2-1..3, CF-WSG-1..5, CF-WSS-1..2 (and DP-1..DP-6); no item may silently disappear (OPENING-01 §12; ADDENDUM-01 §7) |

## 3. Entry Preconditions Disposition

| # | Precondition | State | Evidence / Resolution |
|---|---|---|---|
| EP-1 | Inter-tranche state confirmed; no active tranche | MET | `prior-tranche.md` (F:16 CLOSED); no `active-tranche.md` in `.fugue/state/ecos/` at Phase 2; tranche-map tail `:16-tranche-closure-01`; INDEX.md refresh 451 (ECOS row OPEN · INTER-TRANCHE) |
| EP-2 | Predecessor closure evidence | MET | `closure-record.md` §Final Closure Decision; TRANCHE_CLOSURE_REPORT.md §1 (AC-TC16-1..7, TD-TC16-1..4 VERIFIED); ratification-record.md; closure-authority-record.md; commission §15 intent |
| EP-3 | F:15 preservation baseline available | MET | `ECOS-F/Tranche-15-Understanding-Realisation/` package + `ECOS-F/state/` retirement set; PRESERVATION-01 commits of record (OPENING-01 §13 □1) |
| EP-4 | F:16 preservation baseline available | MET | `Tranche-16-Operationalisation-Validation/` package + `state/` (PRESERVATION_MANIFEST.md, 6 SHA-256 artefacts); PRESERVATION-01/-02 commit + tag `ecos-f16-operational-understanding-baseline` both estates (verified: lattice HEAD `1374f10`, tag present) (OPENING-01 §13 □2) |
| EP-5 | RTM available | MET | Of record — RTM-LRV2 Extensions preserved unmodified (closure commission §3/§7; charter §9; lattice implementation register + crosswalk `docs/contracts/generated/crosswalk.md`) (OPENING-01 §13 □3) |
| EP-6 | CEM available | MET | Of record — Operational Crosswalks preserved unmodified (closure commission §7; charter §9) (OPENING-01 §13 □4) |
| EP-7 | Canonical Corpus available | MET | Of record — CAN-1..12 (F:15) + CAN-L1..L5 (LENS-VALIDATION-02) preserved (charter §9; closure commission §3) (OPENING-01 §13 □5) |
| EP-8 | Operational Understanding Corpus available | MET | Of record — OUV-1..6 + MPV + lens corpora preserved in the operational baseline (closure commission §3/§7) (OPENING-01 §13 □6) |
| EP-9 | Carry-forward register imported | MET | `SUCCESSOR_INPUTS.md` §2 — all 16 commission §8 mandatory CF/DP items destinationed; TD-TC16-4 framing disclosed (OPENING-01 §13 □7) |
| EP-10 | Workstream boundaries confirmed | MET | OPENING-01 §4 (T17-W1 WS-G, T17-W2 WS-S) + §6/§7 ownership lists; WS-G-CHARTER-01 of record; charter §6 scope (OPENING-01 §13 □8) |
| EP-11 | Opening itself (verification + startup report) | MET — resolved by A3 | UNKNOWN at charter-formation time (charter §9); resolved by the A2 grant of record — the opening acts direct commencement, and this opening executes under them (this artefact + `tranche-open-report.md` are the resolution evidence) |

Startup checklist verification (OPENING-01 §13): F:15 preservation ✓ (EP-3) ·
F:16 preservation ✓ (EP-4) · RTM ✓ (EP-5) · CEM ✓ (EP-6) · Canonical
Corpus ✓ (EP-7) · Operational Understanding Corpus ✓ (EP-8) · Carry-Forward
Register imported ✓ (EP-9) · Workstream boundaries confirmed ✓ (EP-10). All
eight checklist items complete before execution begins.

## 4. Initial Scope & Non-Goals

**In scope (of record — OPENING-01 §§3/4/6/7):** Applications · Runtime
Surfaces · Operational Tooling · Developer Experience · Operator Experience
· Trust Foundations · Identity & Security — and not Realisation Validation
(§3). Two workstreams:

1. **T17-W1 WS-G — Applications & Runtime Surfaces** (primary owner):
   Operational CLI · Developer CLI · Operator Tooling · Knowledge Import ·
   Knowledge Export · Knowledge Query · Engram Operations · Administrative
   Surfaces · Governance Interfaces · Runtime APIs · User-Facing
   Applications (§6), with stewardship alignment per the Service
   Nomenclature & Stewardship Model, Distributed Fabric Model, Operational
   Model and Knowledge Exchange Model of record. Guiding principle: **Proof
   Of Usability** — can users, operators, developers and applications
   actually use Lattice? (§8)
2. **T17-W2 WS-S — Security & Trust** (primary owner): Trust Fabric ·
   Identity · Authentication · Authorisation · RBAC · Service Trust ·
   Secrets · Keys · Encryption · Federated Trust, together with the
   security implications of a distributed understanding fabric (§7).
   Guiding principle: **Proof Of Trust** — can users, operators, services
   and organisations trust Lattice? (§9)

Maturity ladder of record: WS-F defined the environment → LRV2 validated
the environment → **WS-G builds the surfaces** → **WS-S establishes
trust** (§11).

**Out of scope (non-goals):**

- Re-litigation of the fourteen foundational assumptions (R-17-1).
- Realisation Validation — explicitly excluded by the tranche
  classification (OPENING-01 §3).
- Behavioural change to `lrv` without an explicit Authority act (R-17-3;
  LC-1..LC-9; escalation triggers AT-1..AT-5).
- Replacing `lrv` or absorbing its responsibilities (R-17-2; ADDENDUM-01
  §10 — WS-G builds operational instruments around the reference
  instrument).
- Forcing reality to look like the clean-room — `lrv` remains the
  definitive single-user, single-runtime, all-other-things-equal answer
  (ADDENDUM-01 §3).
- Security controls automatically applied to the reference instrument —
  security belongs to operational deployments; WS-S shall not alter
  preserved clean-room semantics without an explicit Authority act
  (ADDENDUM-01 §11).
- Thirteen standing pauses — UNLIFTED, carried constraints; routing ≠
  lift; disposition reserved to the ECOS Authority.
- F:15/F:16 closure reopening; promotion of SR-2/SR-5/dormant capabilities
  without new evidence (Presence ≠ Influence).
- Charter non-goals bind where not superseded by the authority acts of
  record (charter §7).

## 5. Opening Record

**A1 — standing-pause lifts:** none required. Thirteen standing pauses carry
forward UNLIFTED from F:13/F:14 through F:15/F:16 closure; routing ≠ lift;
none names ECOS-F:17 or tranche-opening (`prior-tranche.md` §Standing
Pauses). PATH-01 pause-gating discipline continues to bind. Disposition
remains reserved to the ECOS Authority.

**A2 — opening authorisation (verbatim):** AUTHORITY-ECOS-F-17-OPENING-01
§15 — "The Authority records: ECOS-F:17 — OPEN · ACTIVE · AUTHORISED TO
COMMENCE — with: WS-G ACTIVE, WS-S ACTIVE — under the governance boundaries
already established by Tranche-15 and Tranche-16." Grounded by §1 (F:15
COMPLETE · ACCEPTED · RECONCILED · CLOSED → LATTICE REALISED; F:16 WS-F
COMPLETE · LRV2 COMPLETE → COMPLETE · ACCEPTED · PRESERVED → UNDERSTANDING
OPERATIONALISED → "The Authority therefore opens: ECOS-F:17 as the next
successor tranche") and §4 (workstream activation: T17-W1 WS-G —
Applications & Runtime Surfaces; T17-W2 WS-S — Security & Trust). The `lrv`
preservation, authority control and clean-room runtime protection regime is
issued by ADDENDUM-01 of record. Opening executed under
`fugue-tranche-open` v1.9 for ECOS-F:17 (FM-M3 Authority Context Review
performed before activation, 2026-12-10).

**A3 — per-precondition decisions (verbatim of record):** one item was
UNKNOWN at charter-formation time — EP-11, the opening itself
(SUCCESSOR_TRANCHE_CHARTER.md §9) — and is resolved by the A2 grant of
record: the opening acts direct commencement, and this opening executes
under them. No other non-MET precondition existed at Phase 2; no override;
no accepted-unknown.

**DECOR anchor:** DECOR-ECOS.F-17 — ECOS-F:17 Tranche Activation — promoted
this date; authoritative copy `DECOR.md` in this directory; staging mirror
`.fugue/state/ecos/tranche-decor.md`.

**Charter provenance:** TIER-1 — SUCCESSOR_TRANCHE_CHARTER.md consumed
(Status DRAFT · Authority NOT APPROVED, verified §1; originating tranche
ECOS-F:16; charter formed 2026-12-10 at F:16 closure). Authority acts
supersede where differences exist. Not TIER-3 — no charter-of-record
substitution; this session log is the session log only.

**Standing pauses carried forward:** thirteen UNLIFTED; none lifted by this
opening. G-11 and G-12 retained (administrative; R-17-4).

**FM-M3 Authority Context (informational, non-authoritative,
non-scope-creating):** the Authority's framing of record is the opening
acts themselves — the tranche question (§2: "How do real people, real
applications, real services and real organisations use and trust
Lattice?"), the guiding principles (§8 Proof Of Usability · §9 Proof Of
Trust), the maturity ladder (§11), the `lrv` preservation and clean-room
protection regime (ADDENDUM-01 §§1–15), and the Authority Observation (§14:
Tranche-15 Proof Of Existence → Tranche-16 Proof Of Operational Utility →
Tranche-17 Proof Of Usability and Proof Of Trust). The architecture has
been realised; the understanding has been operationalised; the next
challenge is making both usable and trustworthy. No additional authority
context captured beyond the acts of record ("No additional authority
context captured beyond the acts of record" — active-tranche.md §Authority
Context). Recorded without altering authority, evidence, DECOR obligations
or charter obligations (FM-M3 — satisfied).

**Transition confidence:** 85 (HIGH). Reasoning: TIER-1 charter consumed
(+15); explicit predecessor closure and ratification evidence (+15);
verbatim authority grants complete — A2 of record, A1 none required, single
A3 disposition (+10); all entry preconditions MET with cited evidence
(+15); consistent lineage (charter ↔ OPENING-01/ADDENDUM-01 ↔ map ↔
registry) (+10); startup state agrees with repository signals (+10); fresh
same-day closure chain corroborated across state domain, registry and
history root. No negative signals; no contradiction surfaced.

## 6. Registry Refresh Commission Receipt & Execution

**A4 — commission receipt (verbatim of record):**
AUTHORITY-ECOS-F-17-REGISTRY-REFRESH-01 — ECOS-F:17 Activation Registry
Refresh Commission — received and filed verbatim at
`ECOS-F/AUTHORITY-ECOS-F-17-REGISTRY-REFRESH-01.md` (2026-12-10). Scope of
record (§10): "This commission does not change programme findings. It
changes only the: Derived Registry View — to align with the accepted and
already-recorded programme reality."

**Execution:** Registry Refresh 452 executed per refresh-451 precedent
(`.fugue/work/tranche-candidates/ECOS-F-17/registry-refresh-452.py`, line-index
script with inline assertions; all pre-write and post-write assertions
passed on first run):

- **RR-D1** — pre-refresh ECOS OPEN · INTER-TRANCHE row (1847 bytes,
  7 pipes, refresh-451-authored) preserved verbatim, single line,
  byte-identical → `ECOS-F/state/registry-ecos-row-refresh-451-preservation.md`
  (commission §3 naming followed exactly).
- **Active row inserted** — OPEN · ACTIVE-TRANCHE: ECOS-F:17 —
  Applications, Runtime Surfaces & Trust Foundations — OPEN · ACTIVE ·
  AUTHORISED TO COMMENCE (USABILITY & TRUST); workstream visibility of
  record: **T17-W1 WS-G — ACTIVE — Proof Of Usability** · **T17-W2 WS-S —
  ACTIVE — Proof Of Trust** (commission §5); lineage chain preserved:
  Tranche-15 → LATTICE REALISED → Tranche-16 → UNDERSTANDING
  OPERATIONALISED → Tranche-17 → USABILITY & TRUST (commission §6);
  authority cell cites OPENING-01 §15 verbatim + ADDENDUM-01 +
  REGISTRY-REFRESH-01; charter cell TIER-1 (DRAFT · NOT APPROVED; WS-G/WS-S
  execution commissions pending, R-17-4); state-domain cell cites
  `active-tranche.md` = ECOS-F:17 + `Tranche-17-Applications-Trust/`.
- **Inter-tranche row vacated** — replaced with refresh-452 vacate note
  pointing to RR-D1 ("no content lost"); refresh-451 vacate note and all
  historical vacate notes preserved unmodified.
- **Refresh log entry 452** prepended (newest-first; refresh 451 intact
  immediately below — no historical refresh mutation).

**Assertions (commission §7) — ALL PASS:** exactly one ECOS row (scoped to
live sections; refresh log embeds historical row copies) · exactly one
OPEN · ACTIVE-TRANCHE ECOS entry · no pipe-count drift (7 pipes) · no
historical refresh mutation (refresh-451 entry verified via verbatim
fragment) · no registry row duplication · no preservation loss.

**Deliverables (commission §8):** RR-D1
`ECOS-F/state/registry-ecos-row-refresh-451-preservation.md`; RR-D2
`REGISTRY_REFRESH_RECORD.md` (this directory) + INDEX.md refresh-log entry
452 + refresh script; RR-D3 `REGISTRY_ACTIVATION_VERIFICATION.md` (this
directory). Acceptance criteria AC-RR-1..7 all VERIFIED.

**Posture (commission §11):** ECOS-F:17 OPEN · ACTIVE — WS-G ACTIVE ·
WS-S ACTIVE — reflected consistently across the programme registry, the
programme state domain, the active-tranche record and the programme
records. Refresh recorded UNCOMMITTED per refresh-451 convention (G-12
programme-governance controlled). Disclosure carried unchanged: INDEX.md
refresh-log gap for entries 411–450 remains a disclosed F:16-era
condition, not repaired or obscured by this refresh.

## 7. WS-G Commission Receipt & Execution (AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01)

**A4 — commission receipt (verbatim of record):**
AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01 — Applications, Runtime Surfaces &
Stewardship Service Realisation (T17-W1 WS-G — Proof Of Usability) —
received and filed verbatim at
`ECOS-F/AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01.md` (2026-12-10). Scope of
record: assessment, analysis, inventory and plan (§§7–14); no surface
construction authorised by this commission alone (R-17-4 serial
commissioning).

**Execution:** WS-G execution package delivered — seven deliverables
produced against the four models of record (Service Nomenclature &
Stewardship, Distributed Fabric, Operational, Knowledge Exchange) and the
realised runtime evidence (`cmd/lattice`, `cmd/lattice-exchange`,
`internal/store/{fs,sqlite,postgres}`):

- **WSG-D1** Service Independence Matrix — seven stewardship domains ×
  commission §7 columns; §2 answers independence question (§6); §3
  covers IA-1..IA-7 (§8).
- **WSG-D2** Storage & Dissemination Analysis — fs/sqlite/postgres/future
  store classes vs the fabric; five-mechanism dissemination distinction
  (replication/caching/mirroring/dissemination/knowledge transfer);
  WSG-Q1..Q5 answered (§12); non-goals §10 respected (§4 explicit
  non-adoption).
- **WSG-D3** Operator Surface Inventory — WSG-S1..S7 minimum surfaces →
  REALISED/PARTIAL/PROPOSED per realised `cmd/` facts; five executable
  operator workflows (§2).
- **WSG-D4** Developer Surface Inventory — developer surfaces; CF-WSG-1..3
  dispositions; CF-WSG-4/5 declared binding (§3); five executable
  developer workflows (§4).
- **WSG-D5** Stewardship Service Realisation Plan — phases P1 (complete) →
  P2 canonical examples/SDK → P3 operator completion → P4 Iceberg → P5
  service interfaces (justified deferral, AG-4); authority gates AG-1..AG-5.
- **WSG-D6** Usage & Workflow Assessment — persona postures (operator/
  developer usable core; no application runtime yet); charter verb
  coverage; friction register F-1..F-5.
- **WSG-D7** WS-G Determination Report — AC-WSG-1..10 all MET (with honest
  statuses); §4 full CF-WSG disposition + non-disappearance of CF-LRV2-1..3
  (routed future-LRV2), CF-WSS-1..2 (→ WS-S), DP-1..6 (binding on WS-G
  documentation).

All seven records carry evidence citations (`<path> <locator>`) and
confidence scores 82–86 · HIGH.

**Acceptance criteria (commission §13):** AC-WSG-1..10 all MET —
AC-WSG-2 with honest status (each domain holds ≥1 REALISED or PARTIAL
surface; PROPOSED gaps declared, none silently claimed) — AC-WSG-6 with
the P5 deferral justified rather than built.

**Carry-forward (OPENING-01 §12):** CF-WSG-1 ADOPTED-SCHEDULED (P2-1);
CF-WSG-2 ADOPTED-BASIS REALISED, canonical walkthrough scheduled (P2-2);
CF-WSG-3 ADOPTED-SCHEDULED (P2-3); CF-WSG-4 ADOPTED-BINDING NOW; CF-WSG-5
ADOPTED-BINDING NOW. No item silently disappeared: CF-LRV2-1..3
re-affirmed routed to future LRV2 scope; CF-WSS-1..2 routed to T17-W2
WS-S; DP-1..6 binding on WS-G documentation work.

**Posture:** WS-G execution package COMPLETE against commission scope.
`lrv` untouched (ADDENDUM-01 §§5–7: no behavioural change, no escalation
class exercised). All records UNCOMMITTED (G-12/R-17-4). Next work is
Authority-issued: P2 canonical-example package, P3 operator-surface
packages, P4 preservation package (AG-1/AG-3 gates), P5 only after the
WS-S trust-fabric posture (AG-4).

## 8. Canonical Example Commission Receipt & Execution (AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01)

**A4 — commission receipt (verbatim of record):**
AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 — Canonical Examples, Stewardship
Walkthroughs & Usability Baseline — received and filed verbatim at
`ECOS-F/AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01.md` (2026-12-10). Scope:
realise EX-CONF, EX-EXCH, EX-LENS-101 (CF-WSG-1..3 now executed) plus
operator/developer companions and determination.

**Execution:** Canonical Example Programme delivered — validation method
changed for this commission: every walkthrough command was **actually
executed** against throwaway sandboxes (`/tmp/conf-lens-demo`,
`/tmp/exch-demo`) on 2026-12-10; all quoted outputs are real run outputs
(deterministic echo provider; no LLM required on `cmd/lattice`).

- **WSG-C1** EX-CONF — confidence family/value/source/evolution/replay
  coverage; verified operator/developer/replay walkthroughs (assertion
  create/show, B-9 query threshold filtering, understand digest-influence
  + out-of-range refusal, lrv EX-B1 run with 9 families and byte-identical
  journal replay into fresh root).
- **WSG-C2** EX-EXCH — verified end-to-end Model-1 exchange flight
  (export → exchange point → import → provenance extension → governance
  records); wrong-agreement refusal, write-once re-export collision
  (exit 1), tampered-copy integrity refusal recorded as Review/Challenge;
  builds on OUV-4 accepted evidence of record.
- **WSG-C3** EX-LENS-101 — accepted corpus (City/Forest/River/Hospital/
  Climate) + verified deterministic differential on the operational
  runtime: single-lens vocabulary/conditioning change, chain-order
  significance (all digests differ), conflict-strategy visibility vs
  priority; `understand` verified read-only.
- **WSG-C4** Operator Guide Companion — index, five-minute first contact,
  verified refusal catalogue, operator rules of thumb, honest open-work
  record (P3/P4 surfaces).
- **WSG-C5** Developer Guide Companion — surface map with locators,
  enforced invariants, CF-WSG-5 invocation triangle (conditioning /
  multi-perspective / perspective-set), SDK-gap boundary, DP-1..6
  disposition.
- **WSG-C6** Determination — AC-WSG-C1..10 all MET; TD-WSG-C1..C5 all at
  100%; CF-WSG-1..3 EXECUTED; disclosures §6; confidence 87 HIGH.

**Acceptance criteria (commission §9):** all MET — walkthroughs verified
by execution (AC-WSG-C7/C8 grounded in real runs, not narrative).

**Disclosures of record:** Confidence Source lacks a ratified definition
act (taught as declared provenance; gap recorded, Authority scope);
confidence replay is not a `cmd/lattice` subcommand (lrv/lifecycle
replay surfaces — say-so recorded); corpus arms are LLM-capture live-run
evidence with the deterministic re-demonstration using the four Active
estate lenses; FD-EXCHANGE-RECORDS (ADR-0130) is adjacent doctrine, not
the Model-1 record format; `lrv` untouched (documentation-only work,
ADDENDUM-01 §7).

**Posture:** Canonical Example Programme COMPLETE against commission
scope; records UNCOMMITTED (G-12/R-17-4). Examples are permanent
programme knowledge base inputs for future WS-G/WS-S work unless
superseded by Authority act (commission §13).

## 9. Canonical Example Disposition Receipt (AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01-DISPOSITION-01)

**A4 — disposition receipt (verbatim of record):**
AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01-DISPOSITION-01 — received and filed
verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01-DISPOSITION-01.md`
(2026-12-10).

**Disposition of record: PASS.** WSG-C1..C6 accepted; WS-G Canonical
Example Programme **COMPLETE · ACCEPTED**; AC-WSG-C1..C10 ALL SATISFIED;
TD-WSG-C1..C5 satisfied (3/3 · 100% × 4).

**Designations of record (disposition §3):** EX-CONF = Canonical
Confidence Example; EX-EXCH = Canonical Knowledge Exchange Example;
EX-LENS-101 = Canonical Lens Behaviour Example — permanent Validation,
Documentation, Teaching, Developer and Operator Assets of record.

**Carry-forward of record (disposition §4):** CF-WSG-1..3 **RESOLVED**;
CF-WSG-4 and CF-WSG-5 remain **ACTIVE** as standing constraints on future
WS-G work.

**Reaffirmations of record:** runtime distinction Reference →
Operational → Application accepted as documented and exercised (§5);
`lrv` remains the Permanent Reference Instrument, unaltered (§5);
stewardship Responsibility → Behaviour → Surface mapping accepted as
satisfying the core WS-G intent (§6); no trust claims made — Trust
Fabric/Identity/Authentication/Authorisation/RBAC/Secrets/Keys/Encryption
remain routed to WS-S (§10).

**Authority observation of record (§9):** accepted operational behaviour
becomes understandable — "This is the first substantive proof of
usability in the programme."

**Record alignment executed:** all six WSG-C records' status lines
updated to cite the disposition (accepted-canonical of record); no
deliverable content altered; WSG-D1..D7 and DECOR left untouched
(historical records of their own commissions).

**Next WS-G decision point of record (disposition §12):** P2-5 SDK Seam
Evaluation — final major developer-experience boundary (WSG-D4/WSG-D5);
Authority's commission to issue. WS-S remains READY · NOT YET COMMENCED,
inheriting CF-WSS-1..2 and all Trust Fabric responsibilities.

**Posture:** UNCOMMITTED (G-12/R-17-4). No registry/state mutation —
workstream-internal acceptance; derived registry view unchanged (no
refresh commission issued).

## 10. SDK Seam Commission Execution (AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 + ADDENDUM-01)

**A4 — commission receipt:** AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01
(with ADDENDUM-01 inline) received and filed verbatim at
`ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01.md` (2026-12-10).

**Commission executed in full (assessment-only).** Deliverables of
record, all filed in `ECOS-F/Tranche-17-Applications-Trust/`:
SDK-D1 CLI Surface Audit (96/96 in-scope surfaces classified from
routing source: 56 OUTCOME-B incl. 4 facade-bound, 38 OUTCOME-A incl.
4 A→C registry writes, 2 OUTCOME-D CLI-published, 0 unclassified);
SDK-D2 Package Boundary Assessment (verified 42-package `internal/`
inventory: 22 Must Remain Internal incl. vacant `internal/record`
flagged, 17 Requires Facade, 3 Could Become Public — confidence,
contract gen vocabulary, addressing); SDK-D3 Stewardship Surface
Matrix (7/7 domains, CF-WSG-4 discipline held — Responsibility →
Behaviour → Surface only); SDK-D4 Developer Experience Analysis
(SA-4 verdict: **Hybrid — deliberately**; SDK for deterministic
read/query/import/export/execute, CLI for human-attributed stewardship
acts and diagnostics, future API behind AG-4/P5, replay stays lrv);
SDK-D5 SDK Suitability Assessment (SDK-X1..X6 applied to 10/10
OUTCOME-B candidates, 4 facade conditions; SDK-4 verdict: yes-with-
conditions SDK-C1..C6); SDK-M1 SDK Boundary Matrix (32 rows — filed
earlier this commission); SDK-D6 SDK Determination Report.

**Determination of record (SDK-D6):** an SDK is appropriate for
Lattice but narrow and not yet realised — 10 evidence-backed
candidates behind facades, Intentional Exposure not maximum exposure
(ADDENDUM-01 §10). No SDK published; no package refactored; no
runtime/governance/replay behaviour modified (act §3/§7 exclusions
held). `lrv` excluded throughout (ADDENDUM-01 §6; R-17-2/3).

**Acceptance criteria:** AC-SDK-1..12 ALL SATISFIED; TD-SDK-1..8 ALL
SATISFIED (96/96 surfaces · 7/7 domains · 10/10 candidates
traceable · 0 unclassified · 0 unjustified).

**Disclosures:** `internal/record/` vacant, flagged remove-or-define;
working note of 33-package count superseded by verified 42; WS-S
owns `internal/identity` and all Trust Fabric responsibilities — no
trust claims made.

**Next authority points of record:** SDK realisation commission
(future act, conditions SDK-C1..C6 inherit); P5 service posture
unchanged behind AG-4; WS-S remains READY · NOT YET COMMENCED.

**Posture:** UNCOMMITTED (G-12/R-17-4). Assessment-only commission —
no registry/state mutation; no lattice code modified; derived
registry view unchanged (no refresh commission issued).

## 11. SDK Seam Disposition Receipt (AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01-DISPOSITION-01)

**A4 — disposition receipt (verbatim of record):**
AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01-DISPOSITION-01 — received and
filed verbatim at
`ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01-DISPOSITION-01.md`
(2026-12-10).

**Disposition of record: PASS.** SDK-D1..D6 and SDK-M1 accepted;
SDK-SEAM-01 **COMPLETE · ACCEPTED**; AC-SDK-1..12 ALL SATISFIED;
TD-SDK-1..8 satisfied (100% × 4 · 100% × 2 · 0 · 0).

**Primary determination of record (disposition §2):** a public SDK is
Appropriate but Narrow; both extremes (Everything Public, Nothing
Public) rejected; accepted conclusion **Intentional Exposure**.

**Four-boundary model accepted (disposition §3):** CLI (stewardship
acts, diagnostics, operational workflows, visualisation); SDK (query,
inspection, import, export, understanding execution, executor
pattern, persist, exchange, registry read) through approved facade
boundaries; Service API (registry write surfaces, exchange at scale,
future Synthesis services) deferred; Internal (replay, conditioning,
governance, evidence lineage, trust mechanisms, programme
instrumentation) protected.

**Protection determination of record (disposition §6):** replay,
conditioning, governance and evidence-lineage mechanisms remain
Internal — accepted architectural protection, not a missing feature.

**Reaffirmations of record:** hybrid developer experience (CLI + SDK
+ future service APIs) accepted; no single surface type replaces the
others (§8); ten candidate SDK areas recorded as evidence-backed,
candidates only, not realised packages (§9); `lrv` remains the
Permanent Reference Instrument — no SDK extraction alters
lrv/replay/recovery/clean-room behaviour without explicit Authority
disposition (§7).

**Constraints of record (disposition §11):** SDK-C1..C6 inherit as
mandatory conditions on any future SDK Realisation commission.

**Additional finding of record (disposition §12):** `internal/record`
recorded Vacant/Undefined, classified WS-G Internal Follow-up —
explicitly defined or removed in future workstream work; not a
blocker.

**Authority observation of record (§10):** usability does not
require boundary erosion — a developer surface can exist while
governance, replay, recovery, lineage and trust remain protected.

**Record alignment executed:** SDK-ALL_DELIVERABLES.md consolidated
(seven deliverables concatenated unmodified, package header citing
the disposition); all seven per-file status lines updated to
`EXECUTED — ACCEPTED (…DISPOSITION-01)`; no deliverable content
altered.

**Next decision points of record (disposition §13):** SDK Realisation
Commission or WS-S Commencement, at Authority discretion — the SDK
review provides the boundary definition required for either path.
WS-S remains READY · NOT YET COMMENCED, inheriting CF-WSS-1..2 and
all Trust Fabric responsibilities.

**Posture:** UNCOMMITTED (G-12/R-17-4). Disposition receipt and
record alignment only — no registry/state mutation; no lattice code
modified; derived registry view unchanged (no refresh commission
issued).

## 12. SDK Realisation Commission Execution (AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01 + ADDENDUM-01)

**Commission received and executed.** The approved SDK boundary (ten
OUTCOME-B capabilities, SDK-SEAM-01 DISPOSITION-01 §3) realised as the
additive Go library package `github.com/chorais/lattice/sdk` over the
realised runtime — a facade, never a second runtime (ADDENDUM-01 §11).

**Realisation of record:** 7 implementation files (~2,353 lines: sdk,
knowledge, write, exchange, executors, understand, registry) + 7 test
files (~1,678 lines). Public surface: Session facade (`Open`/`Close`,
`Revision`, `Capabilities`) over BOTH accepted runtime surfaces
(operator lifecycle + invocation behaviour, one provider estate);
knowledge plane (ObjectQuery/Status/VerifyRecord/Enumerate/Lookup/
Resolve/Trace/VerifyAddress/Inspect/Explain); executors (`Dispatch` over
declared kinds, `Discover`); governed writes (`Persist` B-9 admission,
`ImportRecord` Registry Mode admission, `ExportRecord` with facade-classified
ET-2 absence, envelope parse/marshal helpers); exchange
(`ExchangeExport`/`ExchangeImport`/`ReadExchangeManifest`); registry
read-only facade (`Registry`: Enumerate/Search/Query/Validate/Reconcile/
Export/Audit/Scope/FamilyName over AUTHORITY/IDENTITY/TOPOLOGY/CAPABILITY/
ROUTING); understanding execution (`Understand`, byte-identical facade
over PC-02/LV-1/MPV-RL-1 conditioning). Classification helpers
`IsET1`/`IsET2`/`ErrNotRealised`; `DefaultDiscoveryScope`.

**Acceptance suite of record:** 41 tests, ALL PASSING (`go test ./sdk/`
→ ok; `go build ./...` and `go vet ./sdk/...` clean, 2026-12-10).
Suite includes 11 CLI↔SDK parity surfaces (real `lattice`/`lattice-exchange`
binary oracle), 3 replay-determinism tests, PC-02/RL-2/MPV conditioning
equivalence, lens-ordering sensitivity, registry read-only-by-construction,
and honest-classification tests (retirement located-but-withheld;
exchange agreement gate single refusal with empty FailureClass;
divergent-import refusal carried verbatim — no fabricated sentinels).

**Release gates of record:** SDK-C1..C6 satisfied by construction; none
of the ten excluded internal packages (journal, stimulus, repository,
authoritytrust, provenance, store/admission, harness, certify, fidelity,
restart) appears in the SDK import graph. Phases **P1..P5 all READY**
(ADDENDUM-01 §8 simultaneous-hold met). Rollback gates RG-1..RG-5: zero
triggers; SDK Recovery Ledger empty (TD-SDK-R12: 0).

**Deliverables of record** (history directory, aggregate
`SDK-Realisation-ALL_DELIVERABLES.md`): SDK-R1 Runtime Facade Design ·
SDK-R2 SDK Capability Map · SDK-R3 Facade Implementation · SDK-R4 SDK
Traceability Matrix · SDK-R5 SDK Replay Validation · SDK-R6 SDK
Determination Report. All AC-SDK-R1..R10 and AC-SDK-R11..R18 SATISFIED;
TD-SDK-R1..R12 satisfied (100% × 4 · 0 × 4 · 100% × 2 · 0 × 2).

**Makefile statement of record (Authority instruction honoured):** no
new command was created — the SDK is a library package; the Makefile
`CMDS` list is byte-unchanged by this commission. Observation only
(pre-existing, not acted upon): `CMDS` already omits `lattice-exchange`
and `semantic-matrix`, both present under `cmd/`.

**Boundary preservation of record:** zero `internal/` and zero `cmd/`
modifications; `lrv` untouched; replay, recovery, governance,
traceability and evidence-lineage doctrine unchanged. No trust claims
made (WS-S scope preserved: CF-WSS-1/2, WS-S READY · NOT YET
COMMENCED). Service APIs (OUTCOME-C) remain gated by AG-4/WS-S.

**Posture:** UNCOMMITTED (G-11/G-12). Additive `sdk/` only; no
registry/state mutation; no commits; registry row untouched.
Awaiting Authority disposition on SDK-REALISATION-01; next decision
point per disposition §13 — SDK release recommendation (now possible,
P1..P5 READY) or WS-S Commencement, at Authority discretion.

## 13. Service Realisation Commission Execution — Phase 1 RegistryHub
(AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01)

**Commission received and executed.** Phase-1 scope honoured exactly:
define service boundaries, contracts, commands, runtime responsibilities
and scaling characteristics **before** broader service implementation —
no code changed, no service implemented, `lrv` untouched, no commits.

**RegistryHub clarification honoured (commission §5):** RegistryHub is a
local steward of registry functionality, not the Registry; a Runtime
Realisation of Registry Capabilities, never a replacement for Registry
Architecture (ADR-0151..0159 + accepted estates remain authoritative).

**Findings of record:** the registry read plane already exists on CLI
(F14-1-D5: enumerate/search/query/validate/reconcile/export/audit/families)
and SDK (SDK-P5 facade, read-only by construction); Registry Mode gating
is repository-layer realised and provider-portable (RM-1 RegisterRevision
18, RM-2 declared classes; fs/sqlite/postgres all declare raw
SupportsRegistryMode=false). The only genuinely new Phase-1 work item is
the `registry resolve` semantic (ADR-0153-conformant, fail-closed,
single-classification, silent-fallback-eliminated) — defined, not
implemented. `list`/`inspect` are operator compositions over realised
capabilities; naming verdicts deferred to implementation under CF-WSG-4.

**Command model of record:** Hybrid — CLI + SDK; Service API deferred
(OUTCOME-C behind AG-4/WS-S). Write commands (`create/update/remove`)
remain CLI steward acts through Registry Mode admission; deliberately not
service commands. **Makefile statement:** registry commands are
subcommands of the existing `lattice` binary — the `CMDS` list is
unchanged by any Phase-1 implementation (CMDS enumerates binaries;
`lattice` is listed).

**Scaling verdicts (SR-1..4):** readers scale without coordination
(stateless SI-1 read plane, register-revision-consistent); write
governance coupling is mandatory (RM-1/RM-2); reads can be served from
revision-disclosed disseminated copies (staleness refuses, never
silently serves — RC-05 posture); caches participate only through
governed promotion, never as authority.

**Storage verdicts (AR-1..3):** filesystem Conditionally Suitable
(operational today as default); SQLite Conditionally Suitable (natural
single-node shape until concurrent writers / networked fan-in);
Postgres Suitable (the WSG-D2-named canonical-definition store for
multi-service deployment). No store is doctrinally required —
governance portability is structural.

**Authority boundary of record (AR-5, commission §12/§15):** the
Registry (architecture + estates) remains authoritative; RegistryHub is
steward — stateless service plane, gatekeeping not authorship;
dissemination flows one-way (Authority → Dissemination) with disclosed
register revision. The §15 prohibited outcome (a Registry Service
silently becoming the Registry) is prevented by four structural
properties: statelessness, single admission boundary, revision
disclosure everywhere, read-only Phase-1 surface — with an honest
residual watch-item recorded for any future OUTCOME-C write-API
commission (WSG-SR6 §4).

**Deliverables of record** (aggregate
`WSG-Service-Realisation-P1-ALL_DELIVERABLES.md`): WSG-SR1 Registry
Service Inventory · WSG-SR2 Registry Command Model · WSG-SR3 Registry
Surface Matrix (all capabilities classified Read-Only / Read-Write ·
Governed / Administrative · Governed) · WSG-SR4 Registry Scaling
Analysis · WSG-SR5 Registry Storage Analysis · WSG-SR6 Registry
Authority Boundary Analysis · WSG-SR7 RegistryHub Determination Report.
AC-WSG-SR1..SR8 ALL SATISFIED.

**Service pattern of record (commission §16):** six transferable
invariants proposed as standing constraints on Phases 2–6 — stewardship
derivation; stateless read plane; governance-gated write plane;
revision-disclosed one-way dissemination; fail-closed posture; hybrid
surface maturity.

**Posture:** UNCOMMITTED (G-11/G-12). Definition-only commission: no
lattice code modified (zero diffs under `internal/`, `cmd/`, Makefile);
no registry mutation; no commits; registry row untouched. Awaiting
Authority disposition on SERVICE-REALISATION-01 Phase 1; next decision
point — Phase 2 (Pathfinder Service) commission, Phase-1 implementation
commission (registry resolve surface), or other, at Authority
discretion. Earlier commissions remain pending disposition:
SDK-REALISATION-01 (§12).

## 14. Service Realisation Phase-1 Disposition Receipt
(AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)

**A4 — disposition receipt (verbatim of record):**
AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01 —
received and filed verbatim at
`ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01.md`
(2026-12-10).

**Disposition of record: PASS.** WSG-SR1..SR7 accepted; WS-G Service
Realisation Phase-1 **COMPLETE · ACCEPTED**; AC-WSG-SR1..SR8 ALL
SATISFIED.

**Primary determination of record (disposition §2):** RegistryHub is
**A Stewardship Service**, not the Registry; a Runtime Realisation of
Registry Capabilities **at a local instance level**, with the Registry
remaining defined by ADR-0151..0159 and the accepted registry estates.
New determination of record: to allow registry operations at a higher
level within a network system or mesh, the definitions per
ADR-0151..0159 (federation doctrine of that chain) should be
implemented as well — recorded as forward guidance for future
mesh-level registry work, not as a Phase-1 obligation.

**Service boundary accepted (§4):** Registry Discovery · Registry
Inspection · Registry Query · Registry Family Discovery · Registry
Resolution · Registry Validation as the Phase-1 RegistryHub
responsibility set; Registry Authority/Governance/Federation/Trust and
Registry Write APIs remain outside Phase-1 scope.

**Scaling posture of record (§5):** Readers = Scale Independently
(10/20/50 readers are a storage-capacity concern, not a
service-governance concern); Writers = Governance Coupled, located at
the authoritative boundary.

**Storage posture of record (§6):** Filesystem Conditionally Suitable ·
SQLite Conditionally Suitable · Postgres Suitable · Future Stores
Candidate Only; **Postgres Everywhere explicitly rejected** as programme
doctrine — store selection remains a responsibility-context decision.

**Dissemination posture of record (§7):** Authority → Dissemination is
the governing RegistryHub principle; Registry = Authority → RegistryHub
= Steward → Dissemination Copies/Caches/Replicas/Exchange Copies;
**authority does not flow backwards through that chain.**

**Registry resolve determination of record (§8):** `registry resolve`
accepted as the only materially new Phase-1 capability requiring future
implementation; accepted behaviour shall remain Single Classification ·
Fail Closed · No Silent Fallback, consistent with ADR-0153.

**Service-pattern elevation of record (§9):** SP-1 Stewardship
Derivation · SP-2 Stateless Read Plane · SP-3 Governed Write Plane ·
SP-4 Revision-Disclosed Dissemination · SP-5 Fail-Closed Posture ·
SP-6 Hybrid Surface Maturity — elevated from Phase-1 findings into
**programme guidance for future service realisation workstreams**;
Pathfinder, Synthesis, Governance and Iceberg shall explicitly review
SP-1..SP-6 during subsequent phases.

**Authority direction of record (§11):** next natural workstream is
Phase-2 Pathfinder Service using the accepted invariants; Pathfinder
shall disposition SP-1..SP-6 and justify any deviation before
implementation.

**Authority observation of record (§10):** the most important result is
that the programme now possesses a Reusable Service Pattern — future
stewardship services no longer need to invent their structure
independently.

**Record alignment executed:** disposition filed verbatim; all seven
WSG-SR deliverable status lines updated to `EXECUTED — ACCEPTED
(…SERVICE-REALISATION-01-DISPOSITION-01)`; WSG-SR7 §7 closing posture
updated (SP-1..SP-6 elevation recorded); aggregate
`WSG-Service-Realisation-P1-ALL_DELIVERABLES.md` regenerated
byte-faithfully from the aligned files; no deliverable analysis content
altered.

**Standing constraints now of record:** SP-1..SP-6 (service-pattern,
programme guidance); registry-resolve behaviour contract (Single
Classification · Fail Closed · No Silent Fallback); SDK-C1..C6 heritage
on any SDK-side service facade; AG-4/WS-S gates on service write APIs
and trust claims; CF-WSS-1/2 remain WS-S scope.

**Posture:** UNCOMMITTED (G-12/R-17-4). Disposition receipt and record
alignment only — no registry/state mutation; no lattice code modified;
derived registry view unchanged (no refresh commission issued).
Pending dispositions of record: SDK-REALISATION-01 (§12, suite green,
awaiting Authority disposition).

## 15. SDK Realisation Disposition Receipt

**Receipt of record:** AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01-DISPOSITION-01
(SDK Foundation Realisation — SDK Boundary, Runtime Surface & Developer
Integration Assessment; Status: DISPOSITION ISSUED) received and filed verbatim at
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01-DISPOSITION-01.md`,
received 2026-12-10. Disposition: **PASS**.

**Primary determination of record (§1):** the Authority accepts SDK-R1 Runtime
Facade Design · SDK-R2 SDK Capability Map · SDK-R3 Facade Implementation ·
SDK-R4 SDK Traceability Matrix · SDK-R5 SDK Replay Validation · SDK-R6 SDK
Determination Report and determines **SDK FOUNDATION COMPLETE · ACCEPTED**.

**Acceptance criteria of record (§2):** AC-SDK-R1 through AC-SDK-R18 —
ALL SATISFIED.

**Release gates of record (§3):** SDK-C1 Deterministic Runtime Gate · SDK-C2
Governance Gate · SDK-C3 Vocabulary Gate · SDK-C4 Contract Gate · SDK-C5
Conditioning Gate · SDK-C6 Storage Provider Gate — ALL SATISFIED. The SDK is
accepted as **Governed · Replay-Safe · Conditioning-Safe · Traceable**.

**Phase determination of record (§4):** SDK-P1 Runtime Facade Layer · SDK-P2
Knowledge Plane SDK · SDK-P3 Governed Write SDK · SDK-P4 Understanding SDK ·
SDK-P5 Registry Read SDK — all READY; the staged implementation programme is
determined complete.

**Boundary determination of record (§5):** final boundary model accepted as
CLI → SDK → Future Service APIs; Replay, Governance, Recovery, AuthorityTrust,
Provenance and Admission remain protected internal concerns; **no protected
mechanism has crossed the SDK boundary**.

**Capability set of record (§6):** the ten candidate classes — Knowledge Query,
Knowledge Inspection, Knowledge Import, Knowledge Export, Understanding
Execution, Executor Pattern, Record Persist, Exchange Export, Exchange Import,
Registry Read — are accepted as realised through approved facades and now
constitute the accepted SDK capability set of record.

**Runtime protection of record (§7):** `lrv` = Permanent Reference Instrument;
the SDK does not replace `lrv`; relationship of record is Reference Runtime →
Operational Runtime → SDK → Future Applications; the clean-room remains
authoritative.

**Traceability of record (§8):** SDK Capability → Stewardship Responsibility →
Accepted Evidence → Traceability Matrix → Operational Surface, demonstrated for
every accepted SDK capability; the SDK satisfies **Intentional Exposure, not
Maximum Exposure**.

**Additional finding of record (§9):** `internal/record` recorded as Vacant ·
Undefined · Non-Blocking; disposition WS-G Internal Follow-Up; no corrective
action required for SDK acceptance.

**Workstream consequence of record (§11):** with the Canonical Example Programme
Accepted and the SDK Foundation Accepted, the Authority determines **WS-G
Foundational Usability Layer = Realised**.

**Authority direction of record (§12):** next natural workstream activity is
WS-G Phase 2 Pathfinder Service under the accepted Stewardship Service Pattern
(SP-1..SP-6), or alternatively commencement of WS-S Proof Of Trust — at
Authority discretion.

**Record alignment executed:** disposition filed verbatim; all six SDK-R
deliverable status lines updated to `EXECUTED — ACCEPTED
(…SDK-REALISATION-01-DISPOSITION-01)`; aggregate
`SDK-Realisation-ALL_DELIVERABLES.md` status line updated and regenerated
byte-faithfully from the aligned files (diff-verified identical); no deliverable
analysis content altered; no code modified.

**Posture:** UNCOMMITTED (G-11/G-12). Disposition receipt and record alignment
only — no registry/state mutation; lattice `sdk/` remains additive untracked
work; Makefile unchanged; `lrv` untouched. Pending dispositions of record:
none — SDK-REALISATION-01 is now COMPLETE · ACCEPTED. Await next Authority act
(candidate directions per §12: WS-G Phase-2 Pathfinder Service or WS-S
Commencement).

## 16. Service Realisation Phase-2 Commission Execution — Pathfinder

**Receipt:** Authority commission
`AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02` received with four active
addenda (`-ADDENDUM-01` Phase Plan/Evidence/Exit Criteria/Command Contracts,
`-ADDENDUM-02` Validation Corpus/Versioning/Failure Semantics,
`-ADDENDUM-03` Fixtures/Query Grammar/Error Contract, `-ADDENDUM-04` Query
Plans/Filter Composition/Expected Results/Developer Diagnostics), filed
verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02{,-ADDENDUM-01,-ADDENDUM-02,-ADDENDUM-03,-ADDENDUM-04}.md`,
2026-12-10. Commission purpose: determine whether the accepted RegistryHub
Stewardship Service Pattern (SP-1..SP-6) generalises into Pathfinder — the
steward of Discovery, Navigation, Path Analysis, Collection Traversal — and
disposition CF-LRV2-1/2 as first-class acceptance gates.

**Commission classification observed:** this is a definition/assessment
commission — classify, disposition the pattern, define realisation — not a
code-realisation commission. No lattice code modified; runtime exercised
read-only for evidence.

**Exploration executed:** two read-only exploration passes over `lattice`
established the realised-substrate facts of record: discovery is REALISED
(B-8 executor `internal/discovery`; DM-1 six-stage governed chain
`internal/addressing/chain.go` with GOVERNANCE-FILTER → COLLECTION-FILTER →
DISCOVERY → RANKED-CANDIDATES → DESIGNATION-HANDOFF → REFERENCE-RESOLUTION and
checked monotonic narrowing; SDK `Session.Discover` with CLI parity tests
green); `ChainTrace.Render()` already satisfies the ADDENDUM-04 execution-plan
requirement; no traversal/graph walk exists in the runtime; B-8 request key set
is closed (`request`/`scope.classes`/`materialisation`) — no goal input, no
text search, no filter dimensions; `FA-RELATIONSHIP.Type` is a
VocabularyReference, not a closed enum; `discovery.RegisterRevision = 18`
pinned and enforced everywhere (vs corpus seeds pinned at 13 — recorded as
observation, not resolved); no `pathfinder` Go identifier exists (lens
vocabulary only).

**Exercised evidence generated** (binary built to `/tmp/pf-lattice`, estate
`/tmp/pf-exercise`, no repo file modified; lattice tests green —
`go test ./internal/discovery/ ./internal/query/ ./sdk/`): zero-result
discovery returned a persisted round-trip-verified record with empty-set
ordering digest, exit 0 — the PF-NR no-result contract honoured as valid
completion; scope violation produced a content-free denial record
(`denial: true` + doctrine-quoting `denial_reason`) — PF-E107; invalid request
key refused typed (`ET-1 discovery-request [E-UNKNOWN-FIELD] (bogus_key)` —
PF-E105); unknown register class refused at the registry seam
(`FA-UNICORN … is not a register class`); DM-8 accelerator-widening refused
(`the accelerator narrows, never widens (DM-8)`); query-plane capability-
advertisement refusals typed (`ET-1 query [E-UNKNOWN-FIELD]` — PF-E104,
including unadvertised valid field `Lifecycle=Draft` refusing identically);
query zero-result (`count: 0`) valid completion. Full DM-1 chain trace on
empty estate captured verbatim, including `authority consulted: class
FA-ASSERTION (mode class, revision 18, regime RG-1)`.

**Deliverables of record** (all written to the Tranche-17 dir, status
`EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION`, Fact/Inference/
Assumption labels, confidence ~87–88%):
`WSG-PF1-PATHFINDER-SERVICE-INVENTORY.md` (realised/proposed/gated surface
inventory; stewardship boundary vs RegistryHub/Synthesis/Governance);
`WSG-PF2-DISCOVERY-COMMAND-MODEL.md` (command model of record: pathfinder
family inside `cmd/lattice` — no Makefile change; fixture encoding via YAML
contract-class documents; filter model; explain model);
`WSG-PF3-TRAVERSAL-AND-TOPOLOGY-ANALYSIS.md` (traversal model: depth-bounded
FA-RELATIONSHIP walk, 4 admissibility conditions, dead end = valid
completion; participation vocabulary registry-driven, never invented; error
mapping PF-E10x = naming layer over ET-1/ET-2);
`WSG-PF4-PATHFINDER-SCALING-ANALYSIS.md` (readers scale independently —
byte-determinism exercised cross-provider; writes governance-coupled; depth
bounds as stewardship rule; cross-service traversal via revision-disclosed
dissemination);
`WSG-PF5-DISCOVERY-INFLUENCE-REVIEW.md` (SR-2 lineage of record — Lens-Pattern
finding, CF-LRV2-1/2 register entries, SA-D3 SO-1/SO-2, DECOR routing
superseded by this commission; **PF-I1 Discovery Influence: Structural
PRESENT / Operational PRESENT / Demonstrated Influence NOT ESTABLISHED —
SR-2 maintained**; **PF-I2 Relationship Influence: same classification**;
PF-DI1/DI2 + PF-RI1/RI2 defined with comparison dimensions; explicit
non-promotion clause — no influence verdict fabricated; differentials are the
acceptance gate);
`WSG-PF6-STEWARDSHIP-PATTERN-ASSESSMENT.md` (**SP-1..SP-6 all dispositioned
ACCEPTED — zero deviations**; VR-1..4 flagged partial as additive realisation
requirement, not a pattern deviation; pattern-reusability finding: two
domains, one pattern, zero deviations);
`WSG-PF7-PATHFINDER-DETERMINATION-REPORT.md` (determination: pattern
REUSABLE/TRANSFERABLE; nine-item realisation-gap register G-1..G-9;
AC-WSG-PF1..28 assessed — 12 fully satisfied, 16 partially satisfied with
exercised substrate and named gating items, none failed; TD-WSG-PF1..10
assessed; recommended disposition posture: Phase-2 definition/assessment
COMPLETE, full COMPLETE · ACCEPTED attaches upon realisation, mirroring the
Phase-1 `registry resolve` precedent; corpus rev-13-vs-18 tension recorded as
observation);
`WSG-PF-E1-3-EVIDENCE-MATRICES.md` (PF-E1 discovery evidence matrix with
exercised rows and digests; PF-E2 traversal evidence matrix — all rows GATED,
DM-1 chain recorded as the realised path-evidence analogue; PF-E3 failure
evidence matrix — eight exercised refusals classified verbatim).

**Aggregate assembled:** `WSG-Service-Realisation-P2-ALL_DELIVERABLES.md`
(header block + realisation summary + deliverables table + concatenation of
the eight deliverable files with `---` separators), regenerated and
diff-verified byte-faithful.

**Record alignment:** none required — no accepted status lines exist yet for
Phase-2; all eight deliverable status lines remain
`EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION`.

**Posture:** UNCOMMITTED (G-11/G-12). Commission execution and evidence
generation only — no registry/state mutation, no lattice code modified, no
Makefile change (pathfinder family lands inside `cmd/lattice` per command
model of record), `lrv` untouched (exercised lens-vocabulary facts read from
it read-only only). Pending dispositions of record:
`SERVICE-REALISATION-02` awaiting Authority disposition — recommended posture
in WSG-PF7 §6. Await next Authority act (candidate directions: Phase-2
disposition, Pathfinder Realisation Commission with CF-LRV2-1/2 differentials
as headline acceptance gate, Phase-3 Synthesis, or WS-S Commencement).

## 17. Pathfinder Realisation Commission Execution — AUTHORITY-ECOS-F-17-WS-G-PATHFINDER-REALISATION-01

**Receipt:** Authority commission
`AUTHORITY-ECOS-F-17-WS-G-PATHFINDER-REALISATION-01` (Discovery Influence &
Relationship Influence Realisation), filed verbatim at
`ECOS-F/AUTHORITY-ECOS-F-17-WS-G-PATHFINDER-REALISATION-01.md`, 2026-12-10.
Commission purpose: realise Pathfinder G-1..G-9 as defined by
WSG-Service-Realisation-P2-ALL_DELIVERABLES.md and — the headline gate —
execute the influence differentials PF-DI1/DI2 (Discovery Disabled vs
Enabled) and PF-RI1/RI2 (Relationship Blind vs Aware) so the Authority can
determine influence through evidence rather than inference.

**Authority WSG-PF7 Determination Response received and recorded verbatim:**

> AUTHORITY RESPONSE
> WSG-PF7 Determination Response
>
> The Authority accepts the assessment's central finding:
>
> The Stewardship Service Pattern
>
> is
>
> REUSABLE
>
> and
>
> TRANSFERABLE.
>
> The RegistryHub pattern has now successfully crossed into a materially
> different stewardship domain:
>
> RegistryHub
> = Meaning Stewardship
>
> ↓
>
> Pathfinder
> = Discovery Stewardship
>
> with:
>
> SP-1 Stewardship Derivation
> SP-2 Stateless Read Plane
> SP-3 Governed Write Plane
> SP-4 Revision-Disclosed Dissemination
> SP-5 Fail-Closed Posture
> SP-6 Hybrid Surface Maturity
>
> accepted without deviation.
>
> That is a significant architectural result.
>
> The Authority also accepts the assessment's second major finding:
>
> Discovery Influence
>
> =
>
> Not Established
>
> Relationship Influence
>
> =
>
> Not Established
>
> and specifically records that:
>
> Structure
> ✓
>
> Execution
> ✓
>
> Influence
> ?
>
> remains the correct classification.
>
> No silent promotion shall occur.
>
> No assumption of influence shall be recorded.
>
> The influence question must be answered through dedicated operational
> evidence.
>
> The Authority therefore agrees with the recommendation that:
>
> Pathfinder Definition
>
> COMPLETE
>
> Pathfinder Realisation
>
> REQUIRED
>
> is the correct posture.

**Realisation executed (lattice code of record, uncommitted per G-11/G-12):**
seven `cmd/lattice` subcommands realised and wired (`pathfinder
discover/traverse/explore/collections/relationships/explain/differential`);
governed DM-1 discovery chain delegation with goal-ranking-never-filtering;
deterministic explained traversal under B-3 hop admissibility (acceptance
ranking ≥ Accepted, lifecycle ≠ Retirement, PF-RIV-1 participation vocabulary
= strategy ∪ lens canonicalised {Supports, Contradicts, Corroborates,
Challenges, Derived-From}); PF-SV-1 membership-level collection constraints
(`Metadata["Members"]` `{Class, Id, Membership Type}` against B-4 classes and
membership types); six version identities (PF-DV-1/RV-1/TR-1/RIV-1/SV-1/EV-1)
with VR-1..VR-4 discharged and register revision 18 pinned; PF-E100..E109
error contract and PF-NR1..NR4 no-result contract with fail-closed exit
discipline (typed 1 / definitive 0 / usage 2); record-alone explanation
surface (VIS-EVAL-AT-ACCESS); four-arm differential executor
(`internal/pathfinder/arms.go`) with SHA-256 candidate digests and per-arm
understanding formed through the exact `runUnderstandingCore` chain extracted
from `cmd/lattice/understand.go` (identical RS-3..RS-10 chain, stage-identical
errors, stdout discipline preserved). `go build ./... && go vet ./... &&
go test ./...` all green. No register revision bump; no B-8 request-key
change; no Makefile change; `lrv` untouched.

**Runtime-surface discovery reported honestly (B-7 ACCESS charter gap):** the
behaviour-surface charter covers `ACCESS` for FA-ASSERTION/FA-COLLECTION
only; FA-RELATIONSHIP and FA-ENGRAM records were uniformly denied at B-7
under the pre-existing posture (Gate 4 refuses unsupported (class, kind)),
which emptied traversal hops and blocked relationship read-back. Realisation
of record is the **composed uncharted posture**
(`internal/behaviour/visibility.go`): `EvaluatePosture` distinguishes
held/denied/uncharted (uncharted detected structurally from the refusal
outcome, never by class special-casing); uncharted records are consumed under
their **own governance instruments** (relationships via hopAdmissible B-3
instruments; engrams via estate existence) and are **disclosed, never
silent** (`TraversalOutcome.Uncharted`, `RelationshipSurvey.Uncharted`,
`VisibilitySession.Uncharted()`); genuine denials (Mesh classification)
remain denials, counted content-free. Pinned by
`TestUnchartedPostureDisclosed` (uncharted = 7 relationships + 1 engram
destination; denied = 1). Raised as candidate carry-forward CF-PFR-1
(FA-RELATIONSHIP/FA-ENGRAM ACCESS chartering vs ratifying the composed
posture as doctrine) — **not silently papered over**.

**Executable evidence battery executed** (working scratch `scripts-pfr/` in
the lattice working dir, untracked, not programme evidence; binary
`/tmp/pfr-lattice`; estate `/tmp/pfr-estate`, 18 records built by
`build-estate.sh` from positive conformance fixtures — perspective fixture
crafted to the governance-released `Lifecycle: Active` posture mirroring the
`lrv` reference-corpus pattern, lens left verbatim Draft exercising
provisional participation; pristine estate snapshot taken after the discover
commands and before the first governed differential write). 22 verbatim
evidence files captured under `/tmp/pfr-evidence/`: read-plane battery
(collections, discover ×2, traverse ×4, explore, relationships ×2, explain);
typed-refusal battery — PF-E100/101/102/105/107 all observed, exit 1, never
silent; differential battery (PF-DIFF-001/002/003); replay discipline —
post-estate re-execution typed PF-E109 (identity fail-closed, exit 1);
pristine re-execution **byte-identical** (diff of 20↔31 and 21↔32 differs
only in the harness capture-label line; runtime output identical).

**Influence determinations of record (from the executed arms only, criterion-
stamped AC-PFR-13 on output):** RELATIONSHIP influence = **DEMONSTRATED VIA
UNDERSTANDING QUALITY** (PF-DIFF-002: blind 5 candidates digest
`61f3e70e…` vs aware 6 candidates digest `1d59e5f8…`; understanding result
digests `11eb8b42…` vs `17e326cb…`, working sets 5 → 6 items; identical
declared inputs, candidate set the only variable — the one-hop widening added
the engram via the single admissible relationship 107, every other expansion
rejected with stated reason). DISCOVERY influence = **NOT ESTABLISHED**
(PF-DIFF-001/003: both arms formed identical candidate sets and identical
understanding results — estate-scoped honest classification, no silent
promotion; the instrument is realised and replayable for a narrowing estate,
CF-PFR-2). Lens-conditioned control (PF-DIFF-003): lens conditioning
demonstrably participates (result digests shift `11eb8b42…` → `60739843…`)
while the discovery classification remains NOT ESTABLISHED — conditioning and
discovery are independently exercisable variables of the same instrument.

**Deliverables of record** (Tranche-17 dir, status `EXECUTED — COMPLETE ·
AWAITING AUTHORITY DISPOSITION`, Fact/Inference/Assumption labels, confidence
~88%): `WSG-PFR1-REALISATION-REPORT.md` (G-1..G-9 realisation of record, B-7
charter finding, estate/battery provenance, protections honoured);
`WSG-PFR2-ACCEPTANCE-TRACEABILITY.md` (primary gates + AC-PFR-1..14 + G-1..G-9
traceability + thresholds + carry-forwards CF-PFR-1/2/3);
`WSG-PFR3-DIFFERENTIAL-EVIDENCE.md` (verbatim PF-DIFF-001/002/003 outputs,
replay discipline verbatim, determination table, scope caveat);
`WSG-PFR4-DETERMINATION-REPORT.md` (determination: executed complete, all
AC-PFR-1..14 satisfied, influence classifications evidence-backed, carry-
forwards for Authority disposition). Aggregate
`WSG-Pathfinder-Realisation-ALL_DELIVERABLES.md` regenerated and
python-verified byte-faithful against the four constituent files.

**Record alignment:** none required — the programme registry was untouched;
no accepted status lines exist for this commission yet; all four deliverables
carry `EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION`.

**Posture:** UNCOMMITTED (G-11/G-12). Commission execution and evidence
generation only — no registry/state mutation, no commits, programme registry
untouched, `lrv` untouched (read-only), `scripts-pfr/` left untracked working
scratch. Pending disposition of record:
`PATHFINDER-REALISATION-01` awaiting Authority disposition — evidence
complete: G-1..G-9 realised, AC-PFR-1..14 satisfied, PF-DI1/DI2 and
PF-RI1/RI2 executed with understanding formed on all arms. Await next
Authority act (candidate directions: Pathfinder Realisation disposition,
CF-PFR-1 behaviour-surface chartering decision, CF-PFR-2 discovery-influence
narrowing-estate run, Phase-3 Synthesis Service, or WS-S Commencement).

## 18. Pathfinder Realisation Disposition Receipt & CF-PFR-3 Package Retirement Execution

**Receipt of record:** AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01
(Pathfinder Service Realisation; Status: DISPOSITION ISSUED) received and filed
verbatim at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01.md`,
received 2026-12-11, together with its active addendum `-ADDENDUM-01`
(CF-PFR-3 Resolution — Vacant Package Retirement) filed verbatim at
`...-DISPOSITION-01-ADDENDUM-01.md`. Disposition: **PASS**.

**Primary determination of record (§1–2):** the Authority accepts WSG-PFR1
Pathfinder Realisation Report · WSG-PFR2 Acceptance & Traceability · WSG-PFR3
Differential & Influence Evidence · WSG-PFR4 Pathfinder Determination Report
and determines **PATHFINDER REALISATION COMPLETE · ACCEPTED**; Pathfinder is
**Realised** — Discovery, Traversal, Explanation, Membership Constraints,
Relationship Participation, Version Identity and Failure Classification
demonstrated as operational runtime capabilities.

**Stewardship pattern of record (§3):** RegistryHub Pattern → Pathfinder
Pattern successfully transferred; SP-1..SP-6 remain accepted with **Zero
Deviations**.

**Influence determinations of record (§4–5):** DISCOVERY INFLUENCE =
**NOT ESTABLISHED** — expressly recorded as *not a failure*; the differential
instrument exists and the exercised estate demonstrated no observable
influence differential; the classification is accepted as honest and correct.
RELATIONSHIP INFLUENCE = **DEMONSTRATED** — understanding-quality divergence
arising from relationship participation; **Relationship Behaviour →
Operationally Proven**.

**Acceptance criteria of record (§6):** AC-PFR-1 through AC-PFR-14 — ALL
SATISFIED; influence classification, replay validation, explanation validation
and versioning validation all completed using operational evidence.

**Carry-forward dispositions of record (§7):** CF-PFR-1 ACCESS Charter Gap →
**DEFERRED TO WS-S** (the currently realised Uncharted → Explicitly Disclosed
posture is accepted as the operational posture of record until WS-S determines
otherwise); CF-PFR-2 Discovery Influence Differential → **RETAIN AS ACTIVE
EVIDENCE ITEM** (instrument Realised · Replayable · Repeatable; finding remains
*Not Established* rather than *Absent*; routed to Future LRV2 / Operational
Review, not a Pathfinder blocker); CF-PFR-3 → WS-G Internal Follow-Up,
non-blocking.

**Authority direction of record (§10):** next logical workstream is **WS-G
Phase 3 Synthesis Service**, because Pathfinder has demonstrated Discovery →
Feeds Understanding.

**CF-PFR-3 retirement executed under ADDENDUM-01** (governance hygiene, §7 of
the addendum): the three execution-time conditions were verified before
removal — `internal/record` was a completely empty directory (0 entries,
unchanged since 2025-11-18); zero Go references across the module; no RTM/CEM
references (the 64 programme-record mentions are historical/observational,
e.g. tranche-map `OBS-37-3 (internal/record/ empty — recorded)`, never
active-capability references). `rmdir internal/record` executed — removed
completely, no stub/placeholder/reserved namespace (§6 honoured); recreation
rule recorded (§5: deletion does not prohibit future creation; ordinary
implementation work suffices, no special approval). Post-removal
`go build ./... && go vet ./... && go test ./...` all green; no Makefile
change; no register/B-8 surface touched; `lrv` untouched.

**Retirement record of record:**
`WSG-CF-PFR-3-PACKAGE-RETIREMENT-RECORD.md` written to the Tranche-17 dir
(status `EXECUTED — COMPLETE · ACCEPTED`), recording the execution-time
verification table, the action, the post-removal validation and the §7
traceability statement (governance hygiene — reopens no accepted disposition,
including SDK-REALISATION-01 §9 and SDK-SEAM-01 §12).

**Record alignment executed:** disposition + addendum filed verbatim; the four
WSG-PFR deliverable status lines updated to `EXECUTED — COMPLETE · ACCEPTED
(AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01)`; the WSG-PFR4
§6 posture line updated to ACCEPTED with the carry-forward dispositions cited
(status alignment only, no analysis content altered); aggregate
`WSG-Pathfinder-Realisation-ALL_DELIVERABLES.md` status line updated and
regenerated, python-verified byte-faithful against the aligned files; zero
stale `AWAITING AUTHORITY DISPOSITION` lines remain in the aggregate.

**Posture:** UNCOMMITTED (G-11/G-12). Disposition receipt, record alignment,
governance-hygiene package retirement and evidence generation only — no
registry/state mutation, no commits, `lrv` untouched, `scripts-pfr/` remains
untracked working scratch. Pending dispositions of record: none —
SERVICE-REALISATION-02 and PATHFINDER-REALISATION are now COMPLETE · ACCEPTED;
CF-PFR-3 RESOLVED. Await next Authority act (candidate directions per §10:
WS-G Phase-3 Synthesis Service; plus standing routes: CF-PFR-1 at WS-S
Commencement, CF-PFR-2 at Future LRV2 / Operational Review).

---

## 19. Synthesis Service Design Commission Execution — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03

**Act received and filed verbatim:**
`ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03.md`
(Synthesis Service Definition, Boundary Analysis & Design Review — DESIGN-ONLY
commission: definition, classification, boundary analysis, stewardship analysis;
no implementation, no runtime modifications, no command surfaces, no APIs).
Required source corpus located at
`ECOS-F/shared-understanding/` (service-nomenclature-and-stewardship-model,
understanding-model, knowledge-foundations, knowledge-ontology, synaptic-model,
operational-model, distributed-fabric-model) plus ratified ADRs
(ADR-0115/0123/0124/0142 and title-confirmed neighbours), accepted WS-F findings
(WSF-D1/D2/D3/D5/D7) and accepted LRV/LRV2 evidence.

**Design-only execution:** read-only evidence passes over the corpus and over
the lattice understanding machinery (no runtime modifications, no commands, no
APIs, no builds run beyond none — read-only). Two parallel evidence passes:
(1) corpus grounding — verbatim doctrine extraction with source-grade ladder
(ratified ADRs > ACA reconciliation addenda > shared-understanding interview
corpus consumed by reference > WSF executor findings); (2) lattice inventory —
understanding-formation machinery (RS-3..RS-15 chain in
`cmd/lattice/understand.go::runUnderstandingCore`, mirrored byte-identically in
`sdk/understand.go` and the Pathfinder differential arm; packages
`internal/perspective`, `internal/lens`, `internal/generation`,
`internal/understandingevent`, `internal/understanding`, `internal/confidence`,
`internal/reeval`; 248 `synthes` occurrences resolved — none names a Synthesis
service/package; 139 `iceberg` hits all in descriptors/journals/LRV harness;
no `internal/governance` package).

**Deliverables of record written to the Tranche-17 dir (status EXECUTED —
AWAITING DISPOSITION):**
- `WSG-SYN1-SYNTHESIS-DEFINITION-REPORT.md` — executive definition; is/is-not
  (S-1..S-8, N-1..N-8); owns O-1..O-7 / not-owns X-1..X-7 with owners of
  record; Synthesis Responsibility Matrix (commission §7 columns); core-question
  answer with ADR-0115 rejection rationale; design gaps G-1..G-3 recorded.
- `WSG-SYN2-STEWARDSHIP-BOUNDARY-ANALYSIS.md` — six mandated boundary analyses
  (RegistryHub, Pathfinder, Synaptic, Lattice, Governance, Iceberg) each
  answering its commission question with cited doctrine + runtime
  corroboration; Stewardship Boundary Matrix (§8 columns); WSF-D3 §4.1 lineage
  invariants for understanding in motion.
- `WSG-SYN3-UNDERSTANDING-LIFECYCLE-MODEL.md` — lifecycle L-1..L-11
  (Knowledge→Preservation) with stewardship owner + doctrine + runtime per
  stage; Synthesis begins at Perspective execution over the working set (RS-3/
  RS-4), ends at the Governance handoff (RS-15); nine-stage commission trace
  delivered as a reconciled composite (composite-chain gap G-2 disclosed);
  ACA-09 D-2 cited as controlling output model; confidence split attributed
  (assertion-side Lattice, relationship-side Synaptic, understanding-side
  Synthesis DP-UE-D).
- `WSG-SYN4-SYNTHESIS-CAPABILITY-INVENTORY.md` — 33 capabilities classified
  REALISED / REALISED-ADJACENT / DOCTRINAL / NOT REALISED with exact file
  paths; inventory observations O-1..O-6 (triple-wired chain; "synthesis" token
  is not the service; stewardship rehearsed as declared lens vocabulary in
  LV02 corpus; Iceberg has no runtime footprint; no internal/governance
  package; protected-mechanism adjacency).
- `WSG-SYN5-FUTURE-SURFACE-CANDIDATES.md` — commission §10 candidates
  classified against SP-6 maturity and the SDK decision matrix:
  understand = OUTCOME-B already realised (retain, canonical);
  synthesise = OUTCOME-D do-not-create (would duplicate understand; protects
  against "everything becomes public"); compare = OUTCOME-B future candidate
  (no contract class exists); compose = do-not-create as execution /
  Registry-gated as authoring; condition = OUTCOME-D do-not-create (SDK-C5
  forbids exposing conditioning internals); explain = OUTCOME-B extension
  candidate (session-level); plus observed candidates refresh (doctrinal gap
  first), reevaluate (OUTCOME-C future), understanding query/inspect (already
  covered), differential (internal evidence instrument). Boundary rules and
  SDK-C1..C6 gates inherited; Makefile rule of record noted.
- `WSG-SYN6-DESIGN-DETERMINATION-REPORT.md` — determination: Synthesis defined,
  bounded, grounded; no stewardship ambiguity remains; no implementation
  authorised. AC-WSG-SYN-1..10 all SATISFIED; TD-WSG-SYN-1..4 all SATISFIED
  (TD-4 met via resolution-or-explicit-flag posture, mirroring the accepted
  Discovery Influence honesty posture). SP-1..SP-6 design-stage disposition:
  ACCEPTED — SP-2 scoped (Synthesis has no read plane; formation plane),
  SP-6 with recorded maturity posture, rest zero-deviation. Design gap G-1
  ("Engram Generation" ownership post-ACA-09) flagged with proposed design
  reading (Synthesis owns Engram Candidate construction + handoff; Engram
  Construction-as-stage/persistence/lifecycle remain Lattice/IA-08) requiring
  Authority ratification, ideally before IMPLEMENTATION-03. Exit criteria:
  all MET; recommendation COMPLETE · ACCEPTED posture conditional on G-1
  ratification. Foundation statement for
  AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 recorded
  (seven inheritance items).

**Key doctrinal findings of record:** ACA-09 D-2 (on ADR-0123) supersedes
event-to-Engram body text — Understanding Events produce Results/Candidates/
Signals, Engram Construction separate subsequent stage, zero-to-many Engrams;
no accepted record re-assigns "Engram Generation" ownership post-ACA-09 (G-1);
the nine-stage chain is nowhere verbatim in the corpus (G-2 — composite
disclosed, per-stage citations); SP-1..SP-6 originate in WS-G programme
guidance (SERVICE-REALISATION-01-DISPOSITION-01 §9), not the ECOS-F doctrine
corpus — cited accordingly; terminology collision (service vs output noun vs
RS-6 stage vs declared lens `lens-synthesis`) resolved by context-carried
citation (G-3).

**Posture:** UNCOMMITTED (G-11/G-12). Design-only execution — no runtime
modifications, no command surfaces, no APIs, no lattice changes at all, no
registry/state mutation, no commits, `lrv` untouched. Pending dispositions of
record: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03 (awaiting
Authority disposition; G-1 ratification requested within it). Next natural act
per commission §16: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03
once the design determination is dispositioned.

---

## 20. Synthesis Design Ratification Receipt & Executor Confirmation — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-ADDENDUM-01

**Act received and filed verbatim:**
`ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-ADDENDUM-01.md`
(Synthesis Design Ratification & Implementation Preconditions — DISPOSITION
ISSUED). The Authority accepts WSG-SYN1..SYN6 as the authoritative Synthesis
design package; records Synthesis = Understanding Stewardship; ratifies the
Engram responsibility split (Synthesis Service owns Understanding Formation,
Results, Candidates, Signals, Engram Candidate Construction, Understanding
Provenance, Governance Handoff — does NOT own Accepted Engrams; Governance
Framework owns Evaluation/Admissibility/Review/Challenge/Acceptance Outcomes
and determines whether an Engram Candidate may become an accepted Engram, and
does not form Understanding; Lattice owns Engram Persistence/Accepted Engram
Storage/Knowledge Persistence; Iceberg owns Snapshots/Archives/Retention/
Rehydration/Preservation); clarifies Governance is decision logic, not
necessarily human — outcomes may be Auto-Accept/Auto-Reject/Review Required/
Escalation Required provided governed, traceable, replayable and attributable;
resolves G-1 ("Engram Generation" ⇒ read as "Engram Candidate Generation" for
Synthesis responsibilities; historical records unchanged); accepts G-2
composite chain AS DOCUMENTED (must keep per-stage ownership/doctrine/evidence,
never presented as quoted doctrine); accepts G-3 with naming guidance
(Synthesis Service / Synthesis Stewardship / Interpretive Synthesis (RS-6) /
Understanding Synthesis (output); no renaming programme); records no material
stewardship/ownership/lifecycle ambiguity remains; implementation preconditions
all satisfied (§9 ✓); Discovery Influence Not Established / CF-PFR-2 remain
non-blocking (§10). Design is implementation-ready.

**Record alignment executed:** the six WSG-SYN deliverable status lines updated
to `EXECUTED — COMPLETE · ACCEPTED
(AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-ADDENDUM-01)` (status
alignment only, no analysis content altered — per the act's §5 "historical
records remain unchanged"); aggregate `WSG-SYN-ALL_DELIVERABLES.md` regenerated
from the aligned files; python-verified: the prior aggregate was exactly the
byte-concatenation of the six pre-alignment files (structure-match True) and
the regenerated aggregate is byte-faithful to the aligned files; zero stale
`AWAITING DISPOSITION` lines remain.

**Naming guidance adopted for all future WS-G records** (G-3, §7): the service
is cited as Synthesis Service / Synthesis Stewardship; the RS-6 chain-closing
stage is cited as Interpretive Synthesis (RS-6); the understanding output noun
is cited as Understanding Synthesis (output).

---

### EXECUTOR RESPONSE (required by ADDENDUM-01 §12)

**1. Ownership model understood — CONFIRMED.** The Synthesis Service owns
Understanding Formation, Understanding Results, Understanding Candidates,
Understanding Signals, Engram Candidate Construction, Understanding Provenance
and Governance Handoff, and does not own Accepted Engrams. In runtime terms of
record this maps to: formation chain RS-3..RS-15 as the owned machinery; the
RS-11/RS-13/RS-14 construction stages as owned proposal/candidate/engram-
candidate production; RS-15 as the owned handoff terminating at "Understanding
Proposes — Governance Decides"; persistence and accepted storage owned by
Lattice behind the certified admission pipeline; snapshots/archives/retention/
rehydration owned by Iceberg (preservation doctrine of record; no runtime
footprint today). The ratified split matches the proposed design reading in
WSG-SYN1 §7 G-1 and WSG-SYN6 §6, and matches ACA-09 D-2 (Results/Candidates/
Signals; Engram Construction separate; zero-to-many Engrams).

**2. Governance evaluates admissibility, not necessarily human approval —
CONFIRMED.** The Governance Framework is Evaluation/Classification/
Admissibility/Decision Logic. This is consistent with the accepted governance
doctrine of record (ADR-0124 Det 1–3; ADR-0141 implementation form) and with
the runtime posture (data-only governance routing, zero grant paths,
`internal/reeval/governance.go`; `internal/determination` B-11 executors
persisting FF-EVOLUTION-CANDIDATE → FB-GOVERNANCE-RECORDS). A Governance
Outcome of Auto-Accept/Auto-Reject/Review Required/Escalation Required is
acceptable provided it is governed, traceable, replayable and attributable —
the existing journal/evidence obligations (RS-mapped J-stages, provenance
PR-1..PR-6, replay RP-1..RP-6) already provide the traceability and
attributability substrate. No governance behaviour will be modified by
implementation work; the runtime packages, governance decides.

**3. Engram Candidate Creation, Engram Persistence and Engram Preservation are
distinct responsibilities — CONFIRMED.** Creation (Synthesis Service): Engram
Candidate Construction (RS-14) plus the Governance Handoff (RS-15) — governed
by the Engram boundary "no Understanding Event = no Engram" (DP-UE-F,
`internal/understanding/boundary.go`). Persistence (Lattice): accepted Engram
storage via the certified admission pipeline — only Governance-accepted
candidates enter. Preservation (Iceberg): snapshots/archives/retention/
rehydration through time — accepted-Engram-scoped, semantics-neutral
("Iceberg does not own knowledge semantics"). The three responsibilities do
not merge at any point of the lifecycle model L-1..L-11 (WSG-SYN3 §2).

**4. No remaining design blocker exists — CONFIRMED.** G-1 RESOLVED (§5);
G-2 ACCEPTED AS DOCUMENTED (§6); G-3 ACCEPTED WITH NAMING GUIDANCE (§7);
no material stewardship/ownership/lifecycle ambiguity remains (§8);
implementation preconditions all satisfied (§9). Non-blocking items of record
stand outside the Synthesis design: Discovery Influence Not Established /
CF-PFR-2 (retained instrument, Future LRV2 / Operational Review) and CF-PFR-1
(deferred to WS-S). None gates implementation.

**5. READY.**

Basis: the ownership model, governance boundaries and Engram responsibilities
are understood and matched against both the accepted doctrine corpus and the
realised runtime; all five implementation preconditions are ratified;
implementation will proceed only under the accepted service-pattern invariants
(SP-1..SP-6), the ratified Engram responsibility split, the ACA-09 D-2 output
model, the SDK-C1..C6 gates with the SDK-REALISATION §6 exclusion list, and the
Makefile rule of record for any new commands.

**Posture:** UNCOMMITTED (G-11/G-12). Act receipt, record alignment, aggregate
regeneration and executor confirmation only — no implementation work begun, no
runtime modifications, no commands, no APIs, no registry/state mutation, no
commits, `lrv` untouched. Next authorised activity upon Authority commission:
AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 (and not
earlier).

---

## 21. Synthesis Design Disposition Receipt — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01

**Act received and filed verbatim:**
`ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01.md`
(Synthesis Service Definition & Assessment — DISPOSITION ISSUED). The Authority
issues a **PASS** disposition, accepts WSG-SYN1..SYN6 as the authoritative
Synthesis design package, and determines:

**SYNTHESIS SERVICE DESIGN — COMPLETE · ACCEPTED.**

**Disposition determinations of record:**

- **§2 Primary Determination.** Synthesis = Understanding Stewardship. Synthesis
  is the stewardship boundary responsible for: Understanding Formation,
  Perspective Evaluation, Lens Evaluation, Reasoning, Understanding Events,
  Understanding Results, Understanding Candidates, Understanding Signals,
  Understanding Provenance, Governance Handoff — and NOT for: Knowledge
  Stewardship, Relationship Stewardship, Discovery Stewardship, Registry
  Stewardship, Governance Stewardship, Preservation Stewardship. Grounded per
  WSG-SYN-ALL_DELIVERABLES.md.

- **§3 Acceptance Criteria.** AC-WSG-SYN-1..10 ALL SATISFIED.

- **§4 Thresholds.** TD-WSG-SYN-1..4 ALL SATISFIED.

- **§5 G-1 RATIFIED — Engram ownership model of record.** Synthesis owns:
  Engram Candidate Construction, Understanding Results, Understanding
  Candidates, Understanding Signals, Understanding Provenance, Governance
  Handoff. Governance Framework owns: Evaluation, Admissibility, Acceptance
  Outcome — and determines whether an Engram Candidate may become an accepted
  Engram. Lattice owns: Persistence, Storage, Lifecycle Admission, Accepted
  Engram Storage. Iceberg owns: Retention, Preservation, Snapshots, Archives,
  Rehydration. "Engram Generation" is interpreted as "Engram Candidate
  Generation" within Synthesis responsibilities; historical documents remain
  unchanged; the interpretation is clarified rather than rewritten.

- **§6 Governance boundary ratified.** Governance is not a person and not
  inherently human; it represents Evaluation, Classification, Admissibility and
  Decision Logic. Outcomes may include Auto-Accept / Auto-Reject / Review
  Required / Escalation Required, provided they remain Governed, Traceable,
  Replayable, Attributable.

- **§7 Composite lifecycle accepted.** Knowledge → Discovery → Relationship
  Context → Perspective → Lens → Understanding → Proposal → Candidate →
  Governance → Preservation accepted as a Ratified Composite Model (constructed
  from accepted doctrinal stages; not a verbatim quotation from a single
  source).

- **§8 Terminology (G-3) resolved through contextual naming.** Accepted forms:
  Synthesis Service, Synthesis Stewardship, Interpretive Synthesis (RS-6),
  Understanding Synthesis (output). No renaming programme authorised.

- **§9 Surface determinations.** understand / compare / compose / condition /
  explain / refresh / reevaluate classifications as documented in the design
  review are accepted. Explicitly ratified: **synthesise = DO NOT CREATE** and
  **condition = DO NOT CREATE**, because both would violate accepted ownership
  and SDK-boundary principles.

- **§10 Service pattern.** SP-1..SP-6 ACCEPTED WITH ZERO DEVIATIONS for
  Synthesis. The RegistryHub service pattern is confirmed reusable across
  RegistryHub → Pathfinder → Synthesis.

- **§11 Architecture (now BINDING).** RegistryHub = Meaning Stewardship;
  Pathfinder = Discovery Stewardship; Synthesis = Understanding Stewardship;
  Governance Framework = Governance Stewardship; Iceberg = Preservation
  Stewardship. This structure becomes binding for future implementation work
  unless explicitly reopened by Authority act.

- **§13 Authority Direction.** Progression authorised to
  `AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03`, using
  WSG-SYN1..SYN6 and the ratified ownership model as binding inputs. No
  additional design clarification required before implementation begins.

**Record alignment executed (completing §21 receipt):** the six WSG-SYN
deliverable status lines updated to `EXECUTED — COMPLETE · ACCEPTED
(AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01)`
(superseding the ADDENDUM-01 alignment; status alignment only, no analysis
content altered); aggregate `WSG-SYN-ALL_DELIVERABLES.md` regenerated from the
aligned files and python-verified byte-faithful (True); six DISPOSITION-01
status lines confirmed, zero stale lines remain.

**Posture:** UNCOMMITTED (G-11/G-12). Act receipt, record alignment, aggregate
regeneration and this session-log entry only — no implementation work begun, no
runtime modifications, no commands, no APIs, no registry/state mutation, no
commits, `lrv` untouched. The §20 executor confirmation (five confirmations +
READY) stands on record. Next authorised activity upon Authority commission:
AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03.

## 22. Synthesis Service Realisation Execution — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 (+ ADDENDUM-01, ADDENDUM-02)

**Commission received and filed verbatim** (act + ADDENDUM-01 Engram Candidate
Equivalence/Re-Formation/Negative Validation + ADDENDUM-02 Replay &
Equivalence Validation) into
`ECOS-F/` per the standing pattern. Executor posture: IMPLEMENTATION-03
authorised by the §21 receipt following the §20 READY confirmation; design
disposition PASS with zero deviations; ownership model ratified and binding.

### Implementation executed (all Fact, validated)

- **`internal/synthesis` package realised.** `Formulate` (RS-3..RS-15
  understanding-stewardship chain over the runtime packages — no new
  understanding engine, no parallel runtime), `Replay` (QFG-2 per-stage
  re-derivation; digest drift surfaces the runtime `ReplayEngramCandidate`
  typed refusal verbatim, RAT-RS14-F5), service identity constants
  (`StewardshipService="Synthesis"`,
  `ServiceRealisation="…IMPLEMENTATION-03"`,
  `RealisedChain="RS-3..RS-15 understanding stewardship chain"`), derived
  deterministic `EventIdentity` (`fa-understanding-event-syn-` + 32 hex of
  SHA-256 over goal|strategy|working-set|result — no timestamp, no salt).
  10 package tests green.
- **`cmd/lattice/synthesis.go` CLI realised** and registered in `main.go`.
  `synthesis run` mirrors the `understand` command of record verbatim
  (MPV-RL-1 guards, declared confidence basis, FA-ASSERTION corpus
  discipline), attribution `lattice-synthesis`, replay-before-report,
  deterministic output with disclosed absences. `synthesise`/`condition`
  DO-NOT-CREATE refusals (ratified §9 determination quoted);
  `compare`/`explain`/`refresh` definition-act refusals (WSG-SYN5). RG-1
  parity test: `runUnderstandingCore` vs `Formulate` produce identical
  digests at every stage. 5 CLI tests green.
- **`go test ./...` fully green; `go vet ./...` clean; `make build` verified.**
- **`Makefile` `evidence-synthesis` target added** (first evidence-* target;
  builds `/tmp/syn-lattice`, runs both battery scripts).

### Executable-evidence battery executed (all Fact, verbatim under /tmp/syn-evidence/)

`scripts-syn/build-estate.sh` (Blue + Red estates — identical identifiers,
single-field content mutation on `asrt-bob-001`; crafted from positive
conformance fixtures only) + `scripts-syn/exercise.sh`:

- **01 unconditioned:** exit 0; event `fa-understanding-event-syn-fe38f66e…`;
  result `a8611f90…`; Engram Candidate `f62b1604…`; handoff `7d7e5968…`;
  per-stage replay zero divergence; zero estate writes; disclosed absences
  (attribution roles, signal carriage, empty lens chain, not-completed M-B4-4).
- **02 conditioned (Fixture D):** result `f2d4058a…`; lens conditioning digest
  `0264971f…` enters formation — divergence via declared conditioning
  demonstrated (AC-SYN-34).
- **03 MPV:** result `6e83084a…`; perspective-set digest `bfd05886…` enters
  formation — MPV conditioning divergence demonstrated.
- **10 Fixture B (Red estate, identical declared inputs):** result and event
  identity **identical to 01** — the deterministic echo posture of record
  (see finding below).
- **20/21 replay-pristine:** byte-identical to 01 (`40-replay-identity.txt`)
  and zero-divergence replay of the conditioned run — Fixture A equivalence at
  the service surface (AC-SYN-14/21/29).
- **30..37 refusals:** usage-shaped exit 2 (bare, synthesise, condition,
  compare, missing flags, weights-without-set, unknown subcommand); typed
  exit 1 (bad confidence basis). DO-NOT-CREATE and definition-act gates
  exercised.

### Deliverables written (all Fact)

`WSG-SYN-I1..I6` + `WSG-SYN-EC1..EC4` (ten files) + aggregate
`WSG-SYN-Implementation-ALL_DELIVERABLES.md` (byte-concat, python-verified:
60,301 bytes, concat-size match True) in `Tranche-17-Applications-Trust/`.
All deliverables carry Fact/Inference/Assumption tagging and the
EXECUTED — COMPLETE RECOMMENDED posture.

### Honest finding of record — flagged for Authority determination (not self-dispositioned)

**SYN-RES-1 — ENG-EQ-2 echo posture.** Fixture B (source-content mutation,
Blue→Red, identical identifiers) produced **identical** candidates: the
formation chain consumes declared references verbatim and estate content
behind identifiers never enters formation under the deterministic echo
provider (WS-D-UR-01 C5). No widening was performed (forcing divergence would
trip the §14 replay-divergence rollback gate and fork the accepted
deterministic posture); no divergence claimed silently (AC-PFR-13 posture).
Divergence **is** demonstrated through the channels that do enter formation:
declared relationship corpus membership (Fixture C, package level — the CLI
corpus discipline is FA-ASSERTION-only, verbatim with `understand`) and
declared conditioning (Fixtures D/MPV). Authority asked to determine:
accept as boundary of record (executor recommendation — the CF-PFR-2
instrument pattern) or commission a content-resolving formation surface
(separate definition act; does not reopen this realisation).

### Posture

**UNCOMMITTED (G-11/G-12).** Implementation artefacts (`internal/synthesis/`,
`cmd/lattice/synthesis.go`, `scripts-syn/`, Makefile target) exist as working
evidence; nothing committed; accepted estates untouched; `lrv` untouched
(read-only); `understand` unchanged; SDK untouched; register revision 18
unchanged. All AC-SYN-1..13, 20..35 satisfied; AC-SYN-17..19/32 recorded as
NOT DEMONSTRATED at this surface under the echo-boundary classification
(fully explained, flagged); TD-SYN-1..11 satisfied as recorded. Executor
recommends **SYNTHESIS SERVICE REALISATION COMPLETE · ACCEPTED** with
SYN-RES-1 reserved for Authority determination. Awaiting disposition.

## 23. SYN-RES-1 Deliberation Support — Prompt-of-Record Exercise & Evidence-Dereference Gap Analysis

**Session context:** During Authority deliberation on SYN-RES-1 (echo posture), the Authority directed a sequence of grounding exercises and then requested a formal gap statement. All exercises executed against live estates with the session lattice binary (`/tmp/syn-lattice`); every digest verbatim; nothing committed (G-11/G-12).

### Exercises executed (all Fact, digest-pinned)

1. **Fixture B evidence chain re-verified live:** one-line estate diff (`asrt-bob-001` Statement Blue→Red, same Id), runs 01 vs 10 byte-identical (result `a8611f90…ff0d6`, event `fa-understanding-event-syn-fe38f66eee7792aaa26540beba4c66ea`), `TestFixtureBSourceContentMutation` PASS. Confirmed: the battery already was live-estate testing; the echo posture is the provider of record (`NewEchoProvider("generation-echo","v1")` hard-wired identically in `internal/synthesis/synthesis.go` L277 AND `cmd/lattice/understand.go` L357 — runtime-wide posture, WS-D-UR-01 C5).
2. **Content-sensitivity boundary drawn empirically:** lens record content (same Id `fa-lens-001`, Vocabulary designations vs `[]`) → different result/conditioning digests, different event identity, different candidate (`f2d4058a…267066` vs `610051de…c13eb`); perspective record content (same Id, `Configuration.note` mutated) → different result digest, event identity, candidate (`a8611f90…ff0d6` vs `b7da5aea…c8b2`). Boundary of record: formation is content-sensitive to records it resolves as formation-constitutive inputs (perspective, lens) and content-insensitive to records carried as corpus references (assertions, relationships).
3. **Dereference audit (code-verified at every stage):** evidence IDs → `RecordReference` verbatim, no store lookup (`cmd/lattice/synthesis.go` L183–188); working set "performs no store access of any kind" (`workingset.go` L300–301); echo-provider "quotes" are selection dispositions, never statement text (`echo.go` L108–122); candidate evidence anchors carry Reference + disposition-quote into digests (`candidate.go` L376–380, L469–471). Perspective dereferenced by effect only; lens = the single bounded dereference-and-project precedent; strategy expanded but code-pinned; Aim expanded but declared-input.
4. **Phantom-reference probe:** `-evidence asrt-does-not-exist-999` against a live estate lacking the record → exit 0, fully valid formation (event `fa-understanding-event-syn-b76d10b9027e261585cadd915d818b04`, candidate `f28d5265…bef`). ENG-N2 (Broken Provenance → Fail Closed) is undetectable at this surface.
5. **Prompt-of-record rendering (U1):** the exact `ProviderRequest` rendered as a live-LLM prompt contains zero knowledge content — declared question + code-pinned vocabularies + identifiers/dispositions/digests only. A reasoning provider is un-commissionable under the current request structure; `generation-echo v1` is the only provider the current request admits (the runtime already discloses the hold: "the Real-LLM hold does not fork the structure").

### Deliverable filed

**WSG-SYN-GAP1 — Evidence-Dereference Gap Statement** (`WSG-SYN-GAP1-EVIDENCE-DEREFERENCE-GAP-STATEMENT.md`, Tranche-17-Applications-Trust). Executor-originated at Authority request; determines nothing. Contents: formal gap statement (formation over identity structure, not knowledge); five digest-pinned walkthroughs (W1 U1/U2 echo; W2 prompt-of-record; W3 phantom references; W4 lens precedent; W5 perspective-by-effect); the dereference/expansion map of record; the prompt-content analysis (PCG-1..13 executor-proposed: Tier A dereferenced corpus content — statement, epistemic posture, lineage, contradictions, provenance, currency, visibility; Tier B corpus-scoped relationship context grounded in RELATIONSHIP INFLUENCE = DEMONSTRATED, with the no-widening boundary; Tier C existing conditioning channels; Tier D unchanged instruction side); consequences for existing gates (AC-SYN-17..19/32 demonstrable, ENG-N2 exercisable, quotation-only anchors become real quotations, replay contract → witnessed-request model); executor recommendation: close the gap as a separate definition act + implementation (CF-PFR-2 instrument pattern), discharging SYN-RES-1 option 2.

### Posture

**UNCOMMITTED (G-11/G-12).** No runtime changes made in this section — analysis and one deliverable only. SYN-RES-1 remains reserved for Authority determination; WSG-SYN-GAP1 supplies its evidentiary basis. The synthesis disposition (§22) remains pending; this section does not alter the COMPLETE RECOMMENDED posture of the realisation. Awaiting Authority determination on SYN-RES-1 and disposition on IMPLEMENTATION-03.

## 24. Synthesis Realisation Disposition Receipt — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01

**Disposition received:** PASS — SYNTHESIS SERVICE REALISATION COMPLETE · ACCEPTED. Filed verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01.md`.

### Determinations of record (Disposition §§1–16)

- §1/§2: SYN-I1..I6 and SYN-EC1..EC4 accepted; the implementation faithfully realises the ratified Synthesis design; no protected boundary weakened.
- §3: ratified ownership model reaffirmed (Synthesis = Engram Candidate Construction; Governance = Admissibility; Lattice = Persistence; Iceberg = Preservation).
- §4: AC-SYN-1..16 and AC-SYN-20..35 SATISFIED, with the explicit source-content-influence exception recorded.
- §5/§6: SYN-RES-1 resolved — the Fixture B finding documented in WSG-SYN-GAP1 is accepted as **correct, honest, replayable, traceable** given the ratified formation posture, and classified **Architectural Boundary Discovery**, not implementation failure. The gap statement is accepted as evidence of record (§9 source, §13 evidence of record).
- §7: Engram Candidate Replay = Sufficient; the existing candidate model accepted as replayable/reconstructable/auditable/governance-reviewable with no metadata additions (WSG-SYN-EC4 of record).
- §8/§11: Fixture B is "wrong from intended behaviour but right from current behaviour" and becomes **Baseline Evidence — Canonical Before State**; preserved unchanged, never regenerated, no equivalent re-creation accepted. Future evaluation compares Before (dereference absent → no divergence) against After (dereference present → expected divergence) on the same scenario.
- §9/§10/§16: **CF-SYN-1 — Evidence Dereference Gap** created, classification CRITICAL · Architecture · Design-Level (not implementation defect), routed to `AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04` as sole primary concern. Implementation-04 shall not be commissioned until Design-04 is complete and ratified.
- §12: journal-evidence-reuse doctrine extended — Fixtures A/B/C/D and MPV conditioning evidence reused rather than regenerated.
- §13: Authority observation of record — understanding currently reasons over **knowledge identity, not knowledge content**, proved through evidence rather than speculation.
- §14: Synthesis Service = Realised; remaining work = Evidence Dereference Design.

### Executor post-disposition actions (this section)

1. Deliverable status lines aligned to the acceptance: `EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)` across SYN-I1..I6, SYN-EC1..EC4 (ten accepted deliverables), with SYN-I4's line additionally recording the §5–§6 echo classification and §9 CF-SYN-1 creation. SYN-I4 §4 and SYN-I6 §7 content unchanged — their NOT-DEMONSTRATED-with-disclosure posture is exactly what the disposition records, so no edit was required or made.
2. WSG-SYN-GAP1 header updated: Status → ACCEPTED AS EVIDENCE OF RECORD (Disposition §5, §9, §13); Classification → CF-SYN-1 created, CRITICAL, routed to DESIGN-04 (§10, §16). GAP1 **stands alone** in the tranche directory — it is not among the ten deliverables accepted at §1, so it was not folded into the aggregate.
3. `WSG-SYN-Implementation-ALL_DELIVERABLES.md` regenerated as the pure byte-faithful concatenation of the ten accepted deliverables in order I1→I6→EC1→EC4 and python-verified: aggregate == concat (True); sha256 `f96e5c332c7540eaaf651219175e64edb8332b74ff5797a92cdb2a039e8ef7a2`.
4. Disposition filed verbatim in the ECOS-F history root. Nothing committed (G-11/G-12); no estate touched; `lrv`, `understand`, SDK and runtime packages untouched.

### Posture

**UNCOMMITTED (G-11/G-12).** Implementation-03 is COMPLETE · ACCEPTED with the boundary discovery of record. The active programme item is now CF-SYN-1 (CRITICAL), awaiting the Design-04 commission. The executor stands ready to execute `AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04` per the standing pattern, consuming WSG-SYN-GAP1 as a binding input alongside the ratified ownership model. No implementation work will commence before Design-04 is ratified (Disposition §16).

## 25. Synthesis Evidence-Dereference Design Execution — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04

**Commission received:** Evidence Dereference Model & Understanding Formation Content Architecture (design-only — act §2). Filed verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04.md`.

### Execution (all Fact unless tagged)

Binding inputs consumed: WSG-SYN-GAP1 (PCG-1..13 adjudicated — adopted as the requirement baseline with the one-hop/depth qualification; nothing rejected), SYN-EC1..EC4, ratified ownership model, SP-1..SP-6, and the doctrinal corpus of act §4. Source review performed via two read-only surveys: (a) doctrine — 13 shared-understanding/implementation-architecture/platform-decisions documents; (b) code — full field inventory of every formation-participating artefact class and all three `ProviderRequest` construction sites (`cmd/lattice/understand.go:357-358`, `internal/synthesis/synthesis.go:276`, `cmd/lrv/main.go:1177`). Nothing was implemented, run or mutated (act §2); nothing committed (G-11/G-12).

### Decisive findings

1. **The doctrine already specifies content projection (Fact):** IA-05 §7–8 defines the Provider Input Package as containing **Selected Knowledge** and §8.4 has the provider receiving "only the selected subset"; understanding-model §13 lists Knowledge State among replay inputs. CF-SYN-1 is therefore an **implementation-posture gap, not a doctrine gap** — Design-04 specifies the projection contract that closes implementation toward ratified doctrine. Disclosed negatives: "dereference/projection/conditioning/noise budget" are absent from the doctrinal corpus and are ratified as composite terms of art (DESIGN-03-DISPOSITION-01 §7 pattern).
2. **Three dereference postures enumerated (DP-1 dereference-and-project / DP-2 dereference-by-effect / DP-3 identity-only); every class KF-1..11 assigned exactly one** (D04-D1 §3, D04-D2 §1) — AC-D04-7 satisfied by construction.
3. **Engram determination (act §9):** Accepted Engram → context-only-as-declared-input (content IS knowledge for later formation, knowledge-ontology F:1.5/F:1.11); **Engram Candidate → never directly consumed** (its consumption is governance's act, per the ratified ownership model).
4. **Minimum Useful Context defined (act §16 satisfied from both sides):** content-pinned AssertionBlocks + corpus-scoped RelationshipBlocks + existing conditioning channels + existing instruction envelope — a strict superset of today's request by exactly two blocks, a strict subset of "all content" (D04-D2 §3, D04-D3 §6).
5. **Replay determination (act §12): Two-Tier Model** — R1 re-derived byte-identity on deterministic surfaces (TD-SYN-7 unchanged; identity function extended to content digests); R2 witnessed-request replay for non-deterministic providers (request-with-content-pins = replay object; response = witnessed evidence). TD-SYN-7 split TD-7a/7b flagged for Authority ratification.
6. **Fail-closed dereference validation specified** — phantom ref / stale revision pin / content-digest drift / visibility-restricted / supersession, all typed refusals; closes GAP1 W3 (ENG-N2 becomes exercisable).
7. **Fixtures reinterpreted, never regenerated (Disposition-01 §11 honoured):** FX-A equivalence preserved (identity extends); FX-B divergence expected After vs absent Before on the same scenario (the Disposition-01 §11 comparison contract); FX-C honest scope note — the demonstrated channel was declared-membership; the relationship-*content* variant was never exercised (evidence absence disclosed) and becomes exercisable under the model; FX-D unchanged. All After-state expectations are design predictions gated on Implementation-04 evidence.

### Deliverables filed

`WSG-D04-D1-UNDERSTANDING-CONTENT-MODEL.md`, `WSG-D04-D2-ARTEFACT-PROJECTION-MATRIX.md`, `WSG-D04-D3-NOISE-BUDGET-ANALYSIS.md`, `WSG-D04-D4-REPLAY-MODEL-ASSESSMENT.md`, `WSG-D04-D5-FIXTURE-REINTERPRETATION-REPORT.md`, `WSG-D04-D6-DESIGN-DETERMINATION.md`, aggregate `WSG-D04-ALL_DELIVERABLES.md` (python byte-verified == header + concat of the six; sha256 `c3f68f0ff56bb947e21efbe859a1faa1e9c33e5a1e8aa1c744ecd56c320957fe`). AC-D04-1..8 all assessed SATISFIED in D04-D6 §3. Four non-blocking Authority decision points recorded (D04-D6 §5): engram-declared-input surface commissioning; dereference depth (recommended: remain unscoped); TD-7a/7b ratification; provider determinism declaration mechanism.

### Posture

**UNCOMMITTED (G-11/G-12).** Design-only; no code, no estate, no fixture regenerated; `lrv`, `understand`, SDK and runtime packages untouched. All six deliverables status: EXECUTED — COMPLETE RECOMMENDED (disposition pending). IMPLEMENTATION-04 is not commissioned until DESIGN-04 is COMPLETE · ACCEPTED and ratified (act §18). Awaiting disposition.

## 26. Synthesis Design-04 Disposition Receipt — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01

**Disposition received:** PASS — EVIDENCE DEREFERENCE MODEL & UNDERSTANDING FORMATION CONTENT ARCHITECTURE COMPLETE · ACCEPTED. Filed verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01.md`.

### Determinations of record (Disposition §§1–13)

- §1/§2: D04-D1..D6 accepted; the Evidence-Dereference Gap is a **valid architectural finding** — a gap between accepted doctrine and current formation posture, explicitly **not** a governance, replay, stewardship or implementation failure within Implementation-03.
- §3: doctrine already specifies Provider Input Package → Selected Knowledge (IA-05 §7–8); **CF-SYN-1 interpreted as an Implementation Posture Gap, not a Doctrine Gap**.
- §4: **DP-1 dereference-and-project / DP-2 dereference-by-effect / DP-3 identity-only ratified** as the official understanding-formation dereference model; every artefact class possesses an explicit dereference posture; no implicit dereference behaviour remains permitted.
- §5: **Minimum Useful Context ratified** = Assertion Blocks + Relationship Blocks + Declared Conditioning + Instruction Envelope. "Project Everything" and "Identity Only" both explicitly rejected as accepted formation models.
- §6: Engram determination — Accepted Engrams = **Context Input when explicitly declared**; Engram Candidates = **Never Directly Consumed**; the Candidate→Governance→Acceptance→Persistence→Preservation chain shall not be collapsed.
- §7: **Two-Tier Replay ratified** — R1 deterministic re-derived byte-identity; R2 witnessed-request (request-with-content-pins = replay object; response = witnessed evidence). No provider is required to be deterministic to participate in R2.
- §8: Fixture corpus — FX-A accepted (equivalent replay); **FX-B = Canonical Before State** (lack of divergence remains historically valid evidence; no replacement fixture authorised); FX-C relationship-influence fixture and FX-D conditioning-influence fixture remain accepted. The four fixtures become the **mandatory reference corpus for Implementation-04**.
- §9: AC-D04-1..8 ALL SATISFIED.
- §10: Authority decision points resolved — **D04-A1** Engram-as-input surface Permitted; **D04-A2** dereference depth One Hop By Default (deeper dereference future-scoped); **D04-A3** TD-SYN-7 split ratified as TD-SYN-7A request identity / TD-SYN-7B response identity; **D04-A4** provider determinism Must Be Declared at implementation.
- §11: **CF-SYN-1 RESOLVED AT DESIGN LEVEL** — status becomes Implementation Required; the design question is closed, the implementation question remains open.
- §13–§16: **IMPLEMENTATION-04 AUTHORISED** — implementation focus exclusively on Content Dereference, Evidence Projection, Replay Adaptation, Fixture Validation; FX-A..D as mandatory evidence corpus; no replacement fixtures; no implementation may weaken Replay, Governance, Lineage or Stewardship boundaries as protected by prior dispositions.

### Executor post-disposition actions (this section)

1. Deliverable status lines aligned to the acceptance: `EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01)` across D04-D1..D6.
2. `WSG-D04-ALL_DELIVERABLES.md` regenerated as the pure byte-faithful concatenation of the six accepted deliverables and python-verified: aggregate == concat (True); sha256 `1bf77d1243ef6a4c31010f3524fb5bd6b2d1c229596bb1bb3f97cd245cef56c1`.
3. Disposition filed verbatim in the ECOS-F history root. Nothing committed (G-11/G-12); no estate touched; no fixture regenerated; `lrv`, `understand`, SDK and runtime packages untouched.

### Posture

**UNCOMMITTED (G-11/G-12).** DESIGN-04 is COMPLETE · ACCEPTED; CF-SYN-1 is Resolved at Design Level with status Implementation Required. The next authorised activity is `AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04` (Disposition §13, §16). The executor stands ready to execute that commission per the standing pattern, consuming the ratified dereference model (DP-1/2/3), the Minimum Useful Context, the Two-Tier Replay model, decision points D04-A1..A4, and FX-A..D as the mandatory evidence corpus. No implementation work has commenced.
## 27. Synthesis Evidence-Dereference Realisation Execution — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04 (+ ADDENDUM-01, ADDENDUM-02)

**Commission executed:** Evidence Dereference Realisation per the ratified DESIGN-04 model (DP-1 dereference-and-project / DP-2 dereference-by-effect / DP-3 identity-only), closing CF-SYN-1 at the implementation level. Deliverables D04-I1..I6 filed plus the SUN dual-leg classification D04-I7; aggregate `WSG-D04-I-ALL_DELIVERABLES.md` regenerated (python byte-verified: aggregate == concat (True); sha256 `403fc0f6e9baf8b5dec39a27b9d81c30a18003cde3f71999c34f4a69f43157cb`). `go test ./...` green; `go build ./... && go vet ./...` clean.

### Governing Authority directions consumed

1. **SUN dual-leg standard:** EX-SUN regression under BOTH echo and live legs; pass = same overall outcome structure (valid event → proposals → candidates → signals → handoff; replay mechanics intact; perturbation divergence intact) — **NOT** like-for-like digest equivalence, **NOT** byte-reproduction of historical SUN digests. Echo-leg reproduction of the accepted per-journal estate counts recorded as observed confirmation; structural equivalence is the gate.
2. **Echo leg executes the same way** — replay and input-perturbation divergence unbroken.
3. **Live host of record `192.168.68.86`** (lrv default endpoint; closed-set models resident).

### Realisation summary (code)

- `internal/dereference` resolver: DP-1 projection of assertion + corpus-scoped relationship blocks (revision pin + content digest per artefact), typed fail-closed refusals (phantom, stale pin, digest drift, visibility, invalid chain), manifest carriage on `ProviderRequest.Evidence`.
- `cmd/lattice` formation + materialised evidence: MR-1 render / MR-2 manifest / MR-3 projection explanations emitted per execution.
- `sdk/understand.go` facade: dereference parity added (`RequestIdentityDigest` + `DereferenceCarriage` disclosed; render-gate-then-digest) — CLI↔SDK AT digest parity restored.
- Makefile `evidence-dereference` target; `scripts-d04/battery.sh` (echo) + `scripts-d04/live-battery.sh` (live). `lrv` provider-request site untouched — identity-only by design (disclosed).

### Defects found and fixed during execution (disclosed)

1. **MR-2 manifest defect:** `writeMaterialisedEvidence` never assigned `DereferenceManifest` — persisted as `null` in every materialised-evidence YAML. Fixed and verified non-null.
2. **SDK facade dereference parity:** facade lacked the dereference step → CLI↔SDK divergence in 4 AT tests. Fixed as above.
3. **AB-3 absence-gate collision:** test renamed `TestVerifyDetectsContentMutationBetweenEstates` (forbidden stem `crossestate` substring-matched `AcrossEstates`).

### Evidence — dual-provider fixture corpus (durable filing: `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/`)

- **FX-A:** byte-identical two-run equivalence; synthesis replay 7/7 stages incl. RS-9/RS-10 R1 re-derivation match.
- **FX-B (principal gate):** Before-state (canonical, preserved, `syn-before-state/41-fixture-b-echo-posture.txt`, `a8611f90…ff0d6`, event identical Blue/Red) vs After-state: Blue `d38505a1…06a3` ≠ Red `7a7277e1…4a72`; requests `7048926f…` ≠ `1546e1c1…`; manifests `3d9be3f7…` ≠ `27355807…`. Divergence fully explained: SVO content mutation → assertion block digest/pin → request → understanding → candidate. Live leg reproduces the gate.
- **FX-C:** relationship Supports→Contradicts diverges (`5d3fd98b…7843`). **FX-D:** conditioning divergence preserved (`45f902b6…5104`). **FX-E≡FX-F:** 5 assertion + 5 relationship blocks materialised; 2 reasoned exclusions (mesh/engram participants outside declared corpus, PCG-9); FA-COLLECTION/FA-ENGRAM never projected; request `07b74de8…5f97` = live LLM-E request digest (cross-provider identity).
- **Cross-provider request identity (TD-SYN-7A):** echo = live for all six checks — the materialised request is provider-independent.
- **Live legs:** LLM-A..E all exit 0 (`gemma4:12b` closed-set member at the declared host; first `gemma4:e4b` FX-E attempt's typed PR-3 `"length"` refusal recorded as evidence).
- **Negatives:** NG-1/NG-4 typed `store.ET1` refusals, exit 1 (operational); NG-2/3/5 in-suite + Verify-path coverage (disclosed).

### EX-SUN dual-leg regression (D04-I7)

Descriptor of record unchanged (`b6925635caba1ff7c4edeffb587593f6522cd262799ce229d469511670ebb613` on all 72 journals). **Run-shape evolution disclosed:** accepted S5 corpus = 6 journals (historical single-question posture); current runtime = PC-02 EXECUTION-01 Independent Runs, 6 questions × 6 perspectives = 36 journals per leg with `-qN` suffixes; q1 runs carry the identical Reasoning Goal Digest `7e1ed207…` — the structural successors of the accepted journals.
- **Echo leg:** 36/36 journals; 396/396 replay Reproduced, 0 Diverged; per-journal estate counts identical to accepted (11 replay entries · 9 proposals · 9 candidates · 0 raised citations); 36/36 `Governance Intakes: []`; comparative report sha `7a6e8824e32b1bce3724084550d91da118d9ec7fa74e6dfa0ce3a4363836a9a1`.
- **Live leg (`gemma4:26b` at the declared host, F-LLM-1 budgets 16384/8192):** 36/36 journals; 396/396 within-run capture-and-pin Reproduced (F-LLM-2 posture; cross-invocation identity not fabricated); 36/36 `Governance Intakes: []`; 100/100 captured completions `done_reason: stop`; bounded recovery per POSTURE-REVIEW-01 PR-5 (31×3/2×2/1×1 attempts; quote-fidelity gate refusals disclosed, no semantic retry); proposal distribution 0×10/1×4/2×21/4×1 — ten Valid zero-proposal journals are honest live-model variance, nothing fabricated (RAT-SUN-F4); comparative report sha `0005b74d14d19d626f6bb996779fafa8b64ff46b630e0c5c0661bc7d6ffd3d36`.
- **Classification: EQUIVALENT (structural) — SUN dual-leg regression PASS** under the governing standard; AC-D04-I17..I20 satisfied.

### Evidence durability

All run evidence filed byte-identically (verified `diff -r`) under `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/` — `echo-battery/`, `live-battery/`, `sun-echo/`, `sun-live/` (journals + write-once captures), `syn-before-state/`. Journals are digest-pinned write-once records whose internal generation-time temporary path references are preserved exactly as generated; the durable filing is a copy, never an in-place edit.

### Posture

**UNCOMMITTED (G-11/G-12).** IMPLEMENTATION-04 executed — COMPLETE · RECOMMENDED (deliverables D04-I1..I7 + aggregate; AC-D04-I1..I29 and TD-D04-I1..I13 satisfied; all six rollback gates untriggered). CF-SYN-1 closure posture: FX-B before/after proves the Identity→Content transition on the same fixture; upon Authority disposition the gap may be considered fully closed. Estates untouched; preserved fixtures and the accepted `LRV-H1` corpus read-only; no fixture regenerated. Awaiting Authority disposition.

## 28. Implementation-04 Follow-Up Audit — Confidence Recommendation Determination & Future-Area Booking

**Authority follow-up (2026-12-11):** field-completeness audit over the filed `WSG-D04-Evidence-Dereference/` corpus — (a) which runs created proposals; (b) whether any responses are missing expected fields. Findings reported: every accepted formation run creates proposals (echo battery FX-A..E: 2–5 derived-assertion proposals each under `fa-perspective-001` carriage; live battery LLM-A..E: 2–3 provider-authored content proposals each, FX-B Blue/Red divergence carrying into proposal statements; SUN echo 9 proposals/9 candidates × 36 journals; SUN live 0–4 per capture with 10 honest zero-proposal journals). Field completeness: all 8 required schema fields present in 100/100 live captures; record shapes uniform (178 findings / 150 proposed assertions / 116 proposed relationships / 708 evidence items); `confidence_recommendations` declared-but-optional (99/100 omit — disclosed; 1 empty-list capture, schema-valid). No genuine gap; no carry-forward created; deliverables stand unamended.

### Authority determination (2026-12-11)

`confidence_recommendations` shall **not** be made a required provider field — recommendation-never-decision posture (ACM-3/ACM-5), no-fabrication discipline (RAT-SUN-F4), and the 99/100-capture honest-absence evidence. Three hardening enhancements identified by the audit were booked by authority direction into the future areas (ED-31-style directive-added registration, outside the CF/EP/UP/SU/SF lineage):

- **ECH-01** — confidence posture (Absent/Declared) declared in the materialised provider-request instruction envelope (currently journal-side only), making posture explicit and request-identity-visible under both replay tiers.
- **ECH-02** — declared-confidence fixture corpus exercising the optional per-proposal `producer_confidence_recommendation` locus (0 uses in 100 captures; corpus exercises only the Absent posture).
- **ECH-03** — enum-constrain the confidence `recommendation` value vocabulary (contingent on ECH-02).

### Records created

- `.fugue/future/ED-34-confidence-recommendation-carriage-hardening.md` — concern document (Placement Note, origin, negative determination, ECH-01..03, destination placement).
- `.fugue/future/future-concern-register.md` — **ED-34** record appended (Primary Category ECOS; Destination Programme: RC suggested consumer + POST-1.0 evidence-horizon view; Blocking Status: Informational Constraint, no execution block, non-blocking for the pending Implementation-04 disposition).
- `.fugue/future/rc/future-concerns.md` + `.fugue/future/post-1.0/future-concerns.md` — ED-34 destination-view rows added as recorded future updates (2026-12-11) per README change rule 5.

**Posture:** future-area booking only — no work created, no identifier reserved, no programme/tranche/charter/ADR created. Implementation-04 remains COMPLETE · RECOMMENDED, awaiting Authority disposition (receipt will be §29). UNCOMMITTED (G-11/G-12).

## 29. Evidence Dereference Realisation Disposition Receipt — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01

**Disposition received:** PASS — EVIDENCE DEREFERENCE REALISATION COMPLETE · ACCEPTED; **CF-SYN-1 (Evidence Dereference Gap) RESOLVED**. Filed verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01.md`.

### Determinations of record (Disposition §§1–16)

- §1/§2: D04-I1..I7 accepted; the **Evidence Dereference Gap = CLOSED** — the platform now forms understanding from Knowledge Content, Relationship Content, Conditioning and Reasoning Context rather than solely Knowledge Identity.
- §3: **FX-B determination** — Before (Blue→Red, no divergence, identity-based) vs After (Blue→Red, different materialised request → different understanding → different candidate, content-aware) accepted as the principal proof that the dereference model materially affects formation. The FX-B Before/After pair becomes a **permanent architectural comparison pair** (§11).
- §4/§5: AC-D04-I1..I29 ALL SATISFIED; TD-D04-I1..I13 ALL SATISFIED — including 0 corpus-widening events, 0 silent dereference failures, 0 unattributed divergences, 0 governance boundary violations.
- §6: DP-1/DP-2/DP-3 implemented per the Design-04 ratification; no implicit dereference behaviour remains; no undocumented projection behaviour remains.
- §7: **Two-Tier Replay operational** (R1 deterministic; R2 witnessed-request). The replay object for non-deterministic providers is accepted as Materialised Request + Dereference Manifest + Witnessed Response — not the regenerated response.
- §8: Assertions now participate through Content, Context, Lineage Presence, Conflict Presence, Confidence Context; corpus-scoped relationships participate through Type, Direction, Acceptance State, Confidence, Strength. Relationship influence remains **Operationally Proven**.
- §9: Engram model reaffirmed — Accepted Engrams may participate when explicitly declared; Engram Candidates may not.
- §10: **EX-SUN dual-leg regression PASS under the structural-equivalence standard** — EQUIVALENT (STRUCTURAL); historical corpus remains valid; no silent behaviour regression.
- §11: FX-A/B/C/D/E-F/EX-SUN preserved as evidence assets; the Identity-Based → Content-Aware transition preserved as programme evidence.
- §13: **CF-SYN-1 RESOLVED** — removed from active carry-forward status.
- §16: Authority authorises progression beyond the Synthesis implementation cycle; focus may shift to **WS-G Remaining Stewardship Services and/or WS-S Commencement** at Authority discretion.

### Executor post-disposition actions (this section)

1. Deliverable status lines aligned to the acceptance: `EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01)` across D04-I1..I7 (status lines only; execution-time body prose preserved unchanged per the D04-D6 precedent).
2. `WSG-D04-I-ALL_DELIVERABLES.md` regenerated as header + pure byte-faithful concatenation of the seven accepted deliverables and python-verified: aggregate == concat (True); sha256 `0f3883c3f56e149a3fd70d33a214d9f613e003cdcd001a296fac8c2ca5578bc7`.
3. Disposition filed verbatim in the ECOS-F history root. Nothing committed (G-11/G-12); no estate touched; no journal or capture edited; preserved fixtures untouched; `lrv` code untouched.

### Posture

**UNCOMMITTED (G-11/G-12).** IMPLEMENTATION-04 is COMPLETE · ACCEPTED. The Synthesis stewardship domain is fully realised within currently authorised scope (Design accepted, Implementation-03 accepted, Evidence Dereference Model accepted, Realisation accepted — Disposition §15). ED-34 (confidence recommendation carriage hardening, ECH-01..03) remains booked in the future areas as an informational constraint — non-blocking, no execution obligation. No further commission is currently open: per Disposition §16 the Authority directs next focus toward WS-G remaining stewardship services and/or WS-S commencement, at Authority discretion. The executor awaits the next Authority act before any further work.

## 30. Synaptic Design Review Execution — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 (Synaptic)

**Commission received and filed:** Synaptic Service Definition & Assessment — Relationship Stewardship design review. Filed verbatim (Act ID inside unchanged as issued) at the disambiguated path `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-SYNAPTIC-01.md`.

### ⚠ Act ID collision — Authority reconciliation requested

The issued Act ID `AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04` **collides** with the already-accepted Evidence-Dereference design act of the same number (complete and accepted per `…DESIGN-04-DISPOSITION-01`). Internal evidence indicates the drafter intended DESIGN-05: the act's §2 names its consuming commission as "IMPLEMENTATION-04 or successor implementation act" (IMPLEMENTATION-04 is already executed/accepted) and §17 names the future realisation commission `IMPLEMENTATION-05`. Handling: act filed **verbatim** at the disambiguated `-SYNAPTIC-01` path with a header note; the pre-existing DESIGN-04 family files were never touched; deliverables carry the unambiguous `(Synaptic)` commission qualifier. **The Authority is requested to issue a numbering reconciliation for the Synaptic act (precedent: AUTHORITY-ADR-NUMBERING-RECONCILIATION-01) — e.g. formal re-identification as DESIGN-05 — and to confirm the successor realisation commission number (IMPLEMENTATION-05 assumed per act §17).**

### Execution summary (design-only; no implementation authorised)

Six deliverables written and delivered to `Tranche-17-Applications-Trust/`:

- `WSG-SYNP1-SYNAPTIC-DEFINITION-REPORT.md` — Relationship Stewardship defined (NOM §4; F:3 §2/§3/Provisional Position); four doctrinal grounds for why Synaptic exists (ontology §10/§12; three origin classes §4; independent dynamic not-knowledge state §6/§7; perspective-dependence F:2.8); owned/not-owned sets with cited owners; the derived-assertion emergence seam (§8).
- `WSG-SYNP2-SYNAPTIC-STEWARDSHIP-BOUNDARY-ANALYSIS.md` — all six mandated boundary reviews answered (RegistryHub: declared vs discovered meaning; Pathfinder: knowledge discovery vs relationship discovery, with the PF-DIFF-002 influence seam; Synthesis: explicit Meaning-vs-Understanding analysis per understanding-model §2 + ADR-0124 Det 1; Governance: propose/decide, model-not-adjudicate; Iceberg: state use vs temporal preservation via the decay principle; Lattice: five independent grounds why relationships are not knowledge records) + seven-service Stewardship Boundary Matrix + WSF-D3 §4.1 lineage invariants.
- `WSG-SYNP3-RELATIONSHIP-LIFECYCLE-MODEL.md` — SYN-R1: Knowledge → Relationship Formation → Relationship Classification → Relationship Use → Relationship Evolution → Relationship Preservation, with a per-stage stewardship owner (R-0..R-5) each grounded in cited doctrine; the two cross-lifecycle seams (Use→L-3; Origin→R-1) identified as proposal-shaped; contradiction sub-model; deferred concerns recorded with destinations.
- `WSG-SYNP4-RELATIONSHIP-CAPABILITY-INVENTORY.md` — Supports/Contradicts/Corroborates/Challenges/Derives/Supersedes/Related-To + Extended/Emergent future classes classified across Owner/Interpreter/Governor/Preserver; vocabulary-of-record alignment gap (Challenges/Corroborates vs F:3 §9 core list) recorded under A.3; five cross-cutting interpretation rules.
- `WSG-SYNP5-SYNAPTIC-FUTURE-SURFACE-CANDIDATES.md` — relate/contradictions/supports/corroborates/relationship-explain/relationship-trace/relationship-impact classified (shape × stewardship fit × governance shape × precedent alignment); explicit no-implementation statement; no surface is governance-shaped; `relate` blocked on the write-authorisation gap and A.2.
- `WSG-SYNP6-SYNAPTIC-DETERMINATION-REPORT.md` — Relationship Influence review (why DEMONSTRATED via PF-DIFF-002; what it means for stewardship — including reusability of the differential instrument as the Implementation-05 conformance instrument); SG-1..SG-5 answered with gate-level evidence; AC-WSG-SYNP-1..10 all SATISFIED; TD-WSG-SYNP-1..4 all SATISFIED; exit-gate answers (§7); eight named open questions routed to IMPLEMENTATION-05 (A.6 persistence, A.4 contradiction surfacing, A.1/A.2/F3-FC1 governance policy, A.3 vocabulary governance, F12-OQ2/F3-OQ10 aggregates, relationship write-authorisation gap [Inference], undefined term "Relationship Assertions" [Gap], CF-PFR-2 Discovery Influence NOT ESTABLISHED restated honestly).

Aggregate regenerated per convention: `WSG-SYNP-ALL_DELIVERABLES.md` = byte-faithful concatenation of the six deliverables, python-verified aggregate == concat (True); sha256 `d82bb5e17f192901879d4af5a8368a15aac26aaa26186df496c11c80c670a64c` (69,320 bytes).

### Sources consumed

shared-understanding corpus (synaptic-model F:3 read in full earlier this commission; knowledge-ontology F:1, knowledge-foundations F:2, understanding-model F:6, operational-model F:12, distributed-fabric-model F:10, service-nomenclature-and-stewardship-model — all verbatim quotes spot-checked against source this session); docs/adr/ADR-0124-governance-stewardship-model.md (Det 1, Det 3), ADR-0123-understanding-model.md (Det 10); WSG-PFR3 §2/§4/§5 (PF-DIFF-002 verbatim, replay evidence, determinations of record); WSG-SYN2 (§4 contribution model, §8 matrix precedent), WSG-SYN3 (L-3/L-7/lifecycle precedent), WSG-SYN-EC3 (FX-C), WSG-D04-D2 (KF-2 projection rules); accepted dispositions: SERVICE-REALISATION-01 (RegistryHub read-plane), -02 (Relationship Influence accepted §5), DESIGN-03 (ratified stewardship structure §11), IMPLEMENTATION-04 (§4/§7/§8 corpus-scoped relationship participation, replay object, FX determinations).

### Posture

**UNCOMMITTED (G-11/G-12).** Design-only execution complete: no lattice writes, no commands, no runtime modification, `lrv` untouched, estates untouched, preserved fixtures untouched. Six deliverables + aggregate delivered; all acceptance criteria and thresholds satisfied per WSG-SYNP6 §5/§6; exit-gate answers provided (WSG-SYNP6 §7). **Act ID collision disclosed above — Authority numbering reconciliation requested before or with disposition.** The executor awaits the Authority disposition for the Synaptic design review, and confirms the successor realisation commission should be numbered IMPLEMENTATION-05 per act §17 unless the Authority directs otherwise.

## 31. Numbering Reconciliation Receipt — AUTHORITY-WSG-NUMBERING-RECONCILIATION-02

**Reconciliation act received and filed verbatim** at `ECOS-F/AUTHORITY-WSG-NUMBERING-RECONCILIATION-02.md` — NUMBERING COLLISION RESOLVED: the Synaptic design review is canonically renumbered **DESIGN-05** (`AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-05`); DESIGN-04/IMPLEMENTATION-04 remain owned by the Evidence Dereference commission (with all D04-*/I04-*/CF-SYN-1 records); **IMPLEMENTATION-05** is confirmed as the authoritative successor to DESIGN-05.

### Executor reconciliation actions (this section)

1. **Historical artefacts preserved untouched (act §5):** the filed Synaptic act `…DESIGN-04-SYNAPTIC-01.md` is the Historical Submission Record — not rewritten. The six deliverables `WSG-SYNP1..SYNP6` and aggregate `WSG-SYNP-ALL_DELIVERABLES.md` are byte-unchanged (per act §3 "without changing … Deliverables"); the aggregate integrity sha256 of record is unchanged: `d82bb5e17f192901879d4af5a8368a15aac26aaa26186df496c11c80c670a64c` (69,320 bytes). The deliverable headers' `Commission: …DESIGN-04 (Synaptic)` lines are accurate historical filing chronology and are retained as such.
2. **Interpretation layer recorded (act §§5–6):** `Tranche-17-Applications-Trust/WSG-SYNP-NUMBERING-INTERPRETATION-NOTE.md` created — the authoritative mapping table (DESIGN-04-Synaptic→DESIGN-05; WSG-SYNP1..6→DESIGN-05 Deliverables; Synaptic Implementation→IMPLEMENTATION-05), preservation of record, the reading rule (all future references use DESIGN-05/IMPLEMENTATION-05 except historical filing chronology), and the canonical sequence DESIGN-03→I03→DESIGN-04→I04→DESIGN-05→I05 (act §9).
3. **DECOR / tranche-map:** no existing DECOR.md or tranche-map entry references the Synaptic filing (verified by narrow grep — no SYNAPTIC/SYNP/DESIGN-04-Synaptic entries exist), so no record edits were required; future DECOR, tranche-map, disposition and implementation records shall use the canonical numbering from creation.
4. **Session-log §30 retained unedited** — it is the historical disclosure of the collision; this section records its resolution.

### Posture

**UNCOMMITTED (G-11/G-12).** Numbering collision RESOLVED per Authority act; canonical sequence of record: DESIGN-03=Synthesis → IMPLEMENTATION-03=Synthesis → DESIGN-04=Evidence Dereference → IMPLEMENTATION-04=Evidence Dereference → **DESIGN-05=Synaptic → IMPLEMENTATION-05=Synaptic**. The Synaptic design review (canonically DESIGN-05) remains EXECUTED — DELIVERED, awaiting its Authority disposition; its successor realisation commission will be **IMPLEMENTATION-05**. No evidence, doctrine, deliverable or determination was affected by the reconciliation (act §8). The executor awaits the DESIGN-05 disposition.

## 32. Synaptic Design Disposition Receipt — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-05-DISPOSITION-01

**Disposition received:** PASS — SYNAPTIC SERVICE DESIGN COMPLETE · ACCEPTED (canonically DESIGN-05 per AUTHORITY-WSG-NUMBERING-RECONCILIATION-02). Filed verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-05-DISPOSITION-01.md`.

### Determinations of record (Disposition §§1–14)

- §1: WSG-SYNP1..SYNP6 accepted — **SYNAPTIC SERVICE DESIGN COMPLETE · ACCEPTED**.
- §2: **Synaptic = Relationship Stewardship**; "Relationships represent Meaning. / Understanding represents Reasoning Applied To Knowledge." accepted as the **definitive architectural interpretation of record**.
- §3: Synaptic owns the eight-concern NOM §4 set (Formation/Discovery/Classification/Confidence/Strength/Decay/Contradiction/Lifecycle) and does not own Knowledge/Discovery/Understanding/Governance/Preservation/Registry Definition.
- §4/§5: AC-WSG-SYNP-1..10 ALL SATISFIED; TD-WSG-SYNP-1..4 ALL SATISFIED.
- §6: **Relationship Influence = Operationally Proven reaffirmed** — changing relationship awareness changes Candidate Formation, Understanding Formation and Understanding Quality with other declared inputs constant. Principal determination: **"Meaning is not merely descriptive. Meaning participates in understanding."**
- §7: **Stewardship chain of record accepted**: RegistryHub = Meaning Definition → Pathfinder = Discovery → Synaptic = Meaning Between Knowledge → Synthesis = Understanding → Governance Framework = Decision → Lattice = Persistence → Iceberg = Preservation.
- §8: A.1/A.2/A.3/A.4/A.6/A.7/F3-FC1/F12-OQ2/F3-OQ10 ratified as **routed implementation concerns, not design failures** — accepted implementation-phase questions, non-blocking.
- §9: **"Relationship Assertions" recorded as An Undefined Doctrine Term — IMPLEMENTATION-05 MUST CLASSIFY OR DEFINE; no implicit interpretation by implementers.**
- §10: Discovery Influence = NOT ESTABLISHED stands (CF-PFR-2 → Future LRV2 / Operational Review); no Synaptic implementation work shall silently resolve or promote it.
- §11: WSG-SYNP5 surface classifications accepted as Design Candidates only; become inputs to IMPLEMENTATION-05; no implementation authority granted by this disposition.
- §13: progression authorised to **AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05** with WSG-SYNP1..6 as binding inputs; Implementation-05 must explicitly disposition A.1, A.2, A.3, A.4, A.6, A.7, F3-FC1 and Relationship Assertions before implementation acceptance.
- §14: SYNAPTIC — DEFINED, BOUNDED, RATIFIED, ACCEPTED.

### Executor post-disposition actions (this section)

1. Deliverable status lines aligned to the acceptance: `EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-05-DISPOSITION-01)` across WSG-SYNP1..SYNP6 (status lines only; execution-time body prose preserved unchanged per the established precedent). The WSG-SYNP-NUMBERING-INTERPRETATION-NOTE retains its interpretation-of-record status unchanged.
2. `WSG-SYNP-ALL_DELIVERABLES.md` regenerated as pure byte-faithful concatenation of the six accepted deliverables and python-verified: aggregate == concat (True); sha256 `cb89a24aa002b49797bda9f06c7977abd1ce981aae95f51e0d8e280cb8e623da` (69,812 bytes; previously `d82bb5e1…` at DELIVERED status — the delta is the six status-line alignments only).
3. Disposition filed verbatim in the ECOS-F history root under its canonical DESIGN-05 Act ID. Historical artefacts untouched (…DESIGN-04-SYNAPTIC-01 remains the Historical Submission Record). Nothing committed (G-11/G-12); no estate touched; no runtime or `lrv` code touched; no implementation work commenced (Disposition §11: no implementation authority granted through this disposition).

### Posture

**UNCOMMITTED (G-11/G-12).** Synaptic is the second WS-G stewardship service fully designed and accepted (RegistryHub accepted and realised Phase-1; Pathfinder designed, realised, dispositioned; Synthesis designed, realised through Implementation-04 with CF-SYN-1 closed; **Synaptic now designed and accepted**). Next authorised activity: **IMPLEMENTATION-05 (Synaptic Service Realisation)** — binding inputs WSG-SYNP1..6 + ratified stewardship chain (Disposition §7); mandatory pre-acceptance dispositions: A.1, A.2, A.3, A.4, A.6, A.7, F3-FC1, Relationship Assertions (§9/§13). The executor awaits the IMPLEMENTATION-05 commission before any realisation work.

## 33. Synaptic Service Realisation Execution — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 (+A1, +SYN-TP1)

**Commission received and executed.** IMPLEMENTATION-05 (Synaptic Service Realisation) filed verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05.md`; ADDENDUM-01 (Relationship Conflict, Contradictory Evidence and Promotion Traceability Expansion) at `…-IMPLEMENTATION-05-A1.md`. A third commission was issued inline in session — the **Tension Placement Report (SYN-TP1)** — carrying no Act ID of record; it is recorded here and delivered as an analysis-only report with **no implementation authority** granted.

### Realisation delivered (D1–D10, A1, TP1)

- **Runtime (lattice):** `internal/synaptic` — five-stage pipeline (candidate → normalisation → dedup/classify → governance classification → promotion) under pinned policy `synaptic-governance-policy-v1` (floor 0.70, reversal 0.50, duplicate 0.05; closed outcome set AUTO ACCEPT / REVIEW REQUIRED / ESCALATION REQUIRED / AUTO REJECT / DUPLICATE RECORDED) and vocabulary `synaptic-vocabulary-v1` (13 core + 3 extended + 6 negation members, alias map, retired set). CLI surface `lattice synaptic relate|contradictions|relationship-explain|relationship-trace` registered in `cmd/lattice/main.go`; future surfaces `supports`/`corroborates`/`relationship-impact` refused exit 2 per WSG-SYNP5/DESIGN-05-DISPOSITION-01 §11. 19 unit tests green; build + vet clean.
- **Battery:** `make evidence-synaptic` → `scripts-synaptic/build-estate.sh` + `exercise.sh` (31 legs), snapshot at `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-I05-Synaptic/`. All legs verified against expected posture before acceptance.
- **Deliverables (chorais, Tranche-17 history root):** `SYN-I05-D1-RUNTIME-DESIGN.md`, `…-D2-DATA-MODEL.md`, `…-D3-RELATIONSHIP-LIFECYCLE-SPEC.md`, `…-D4-VOCABULARY-GOVERNANCE-SPEC.md`, `…-D5-CONTRADICTION-HANDLING-SPEC.md`, `…-D6-PROVENANCE-MODEL.md`, `…-D7-GOVERNANCE-INTEGRATION-SPEC.md`, `…-D8-PERSISTENCE-PLACEMENT-DETERMINATION.md`, `…-D9-OPERATIONAL-TEST-SUITE.md`, `…-D10-ACCEPTANCE-REPORT.md`, `SYN-I05-A1-CONFLICT-PROMOTION-TRACEABILITY-REPORT.md`, `SYN-TP1-TENSION-PLACEMENT-REPORT.md`; aggregate `WSG-I05-ALL_DELIVERABLES.md` regenerated as byte-faithful concatenation and python-verified (aggregate == concat: **True**; sha256 `dc3ce52034e0f77512dd3a41d41bbcc1481375c2484fd38b52c1f527a6b7673c`; 73,687 bytes).

### Key determinations of record

- **F3-FC1 + "Relationship Assertions" (Disposition §9 obligation):** Relationship Assertion = **BOTH by lifecycle stage** — transient governance object in the review role (Supposed rung) and permanent immutable lineage artefact (Iceberg-preserved promotion-chain link). Realised and disclosed in D2 §3.
- **WSG-SYNP1..P6:** governance lifecycle, deterministic acceptance, vocabulary governance (review/retire/alias), contradiction surfacing (first-class typed entities, lifecycle-rung reduction, evidence-carrying), persistence placement (estate FA-RELATIONSHIP via certified admission pipeline — **no parallel store**, lineage-not-mutation evolution, no delete path), provenance (closed class set, end-to-end trace, fail-closed missing-link disclosure) — all realised, all evidenced.
- **A1:** CE-1..CE-8 all exercised and dispositioned (D5 §5); TM-1..TM-25 all PASS (D9 §4); AC-11 promotion traceability demonstrated (`missing links: none — the chain reconstructed in full`). Verified mass-import (CE-8): auto-accepted 1 · review 3 · escalation 1 · duplicates **1198** (paper ≈1196 + 2 negation re-submissions — arithmetic reconciled exactly) · conflicts surfaced 1 · persisted 13 · non-conflicting submissions never blocked.
- **Relationship influence reproduction (AC-7):** accepted Supports vs accepted Contradicts over identical knowledge → different result digests (`0a645d04…` vs `d3a46e3d…`), type visible in materialised renders, 3 FA-RELATIONSHIP dereference-manifest blocks. **INFLUENCE CONFIRMED** on the Synaptic-realised estate.
- **SYN-TP1 (Tension placement):** Lattice has no tension record class (provider-disclosure obligation only, `cmd/lrv/provider_llm.go:173`); `concept:tension` stands DORMANT-BY-RECORD (F:12 register TR-8); synaptic-model.md has zero substantive occurrences. **Determination: the Synaptic relationship plane IS the correct home for tension *derivation*** — as a derived, recreatable analytical signal over relationship state, never a persisted authoritative record; governance-side registration stays authoritative (ADR-0124 D-3, data-only routing); senses must be disambiguated (F:12 design-pressure sense vs the commissioned semantic-relationship sense). **PLACEMENT CONFIRMED — DEFINITION ACT REQUIRED**; no request opened, TR-8 posture respected.

### Boundaries preserved

Preserved fixture corpus (FX-A..F, EX-SUN) and all prior evidence directories untouched; no substitute fixtures; C-1..C-4 audited (C-4: `cmd/lrv`, lens, MPV, conditioning unmodified). Governance routing data-only throughout. Nothing committed (G-11/G-12).

### Posture

**UNCOMMITTED (G-11/G-12), AWAITING DISPOSITION.** WS-G realisation state: RegistryHub realised (Phase-1) · Pathfinder realised, dispositioned · Synthesis realised through Implementation-04, CF-SYN-1 closed · **Synaptic realised through Implementation-05, executed, awaiting disposition**. The Authority is asked to adjudicate AC-1..AC-11 (D10) and the release gate (all twelve items demonstrable). On acceptance: **RELATIONSHIP STEWARDSHIP REALISED** — Synaptic becomes the first operational implementation of the accepted Relationship Stewardship doctrine. Candidate next commissions noted for Authority discretion: tension definition act (per SYN-TP1), remaining WS-G stewardship services, or WS-S commencement.

## 34. Tension Definition Investigation — AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01 (+ TD-WS-01, + ADR-TENSION-01)

**Commission received and executed.** Filed inline in session as `AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01` (Tension Primitive Definition and Architectural Placement Investigation), with workspace commission TD-WS-01 and ADR formalisation commission ADR-TENSION-01. Definition/investigation only — **no runtime implementation, no persistence changes, no governance changes, no Synaptic/Synthesis modifications, no new record classes, no new command surfaces.** Issued ahead of IMPLEMENTATION-05-DISPOSITION-01, which remains paused at the Authority's discretion until the tension concept is defined, accepted and (if authorised) implemented.

### Evidence gathering

Two read-only investigation tracks: (1) full corpus sweep of chorais for every substantive "tension" occurrence (ECOS-F estate, platform-decisions, docs/adr) with per-occurrence classification (Design/Semantic/Relationship/Governance Pressure) — note the systemic "ex**tension**" substring pollution, corrected for throughout; (2) lattice runtime structure audit — package inventory, `internal/synaptic` exports and imports, all `\btension\b` code hits (4: provider_llm.go:173 disclosure obligation confirmed; lrv LEN-F1/F2 comment; synaptic trace.go:242 and cmd/lattice synaptic.go:303 "claims in tension" prose), internal dependency edges, contradiction/conflict representation, MPV divergence locations, and the derived-signal precedents (Repository Index IDX; Understanding Event Signal Envelopes; internal/assessment dissonance adjacency).

### Deliverables (11, Tranche-17 history root)

`TD1-TENSION-DEFINITION-REPORT.md` · `TD2-ARCHITECTURAL-PLACEMENT-REPORT.md` · `TD3-OWNERSHIP-STEWARDSHIP-ANALYSIS.md` · `TD4-PERSISTENCE-REPLAY-ANALYSIS.md` · `TD5-DERIVATION-MODEL-ASSESSMENT.md` · `TD6-GOVERNANCE-INTERACTION-ASSESSMENT.md` · `TD7-SERVICE-INTERACTION-MATRIX.md` · `TD8-HISTORICAL-DOCTRINE-RECONCILIATION-REPORT.md` · `TD9-CANONICAL-TENSION-EXAMPLES.md` · `TD10-IMPLEMENTATION-RECOMMENDATION.md` · `ADR-TENSION-001-TENSION-PRIMITIVE.md` (candidate ADR, pending Authority ratification and canonical docs/adr numbering). Aggregate `WSG-TD01-ALL_DELIVERABLES.md` regenerated as byte-faithful concatenation and python-verified (aggregate == header+concat: **True**; sha256 `fa1aeb262dd43a0e6043cb764c86bb0fb860a2ffed70b15963ef83856e98949b`; 76,628 bytes).

### Determinations of record

- **Primary outcome (TD-WS-01 core question):** Tension is a **Semantic Primitive (TD-2B)** — a foundational cross-domain analytical construct. Synaptic is one derivation surface among several, not the owner. Evidence: tension arises outside the relationship plane (assertion evidence divergence, confidence reversal, MPV posture disagreement, replay divergence-of-record, governance churn); sibling services never import each other, so Synaptic placement would force an ownership inversion; the house derived-signal pattern (IDX, Signal Envelopes) is the correct posture.
- **SYN-TP1 reconciliation:** its Synaptic determination is preserved but recognised as **scoped to the relationship-tension derivation surface**; primitive placement moves to the foundational layer (`internal/tension`, AP-2 — recommended, created only under a future implementation act). AP-1 (synaptic), AP-3 (knowledge), AP-4 (governance), assessment and confidence placements all rejected with reasons.
- **Definition (TD1):** Tension = derived, recreatable analytical signal of unresolved opposing influence between records of record (N-1..N-5). Distinguished from contradiction (declared binary conflict artefact — "tension generalises what contradiction specialises"), uncertainty, ambiguity, conflict, incompleteness, dissonance and governance review. Tension-without-contradiction is the dominant case; adjudicated contradiction persists with resolved tension.
- **Taxonomy:** Assertion / Relationship / Understanding / Governance axes (+ Definition Tension as historical-only). No stewardship service owns tension; deriving surfaces steward only their derivation surface.
- **Persistence doctrine: P-2 Derived** — never a persisted authoritative record; snapshots evidence-only; caching secondary only. R1 deterministic byte-stable recompute (derivation identity+revision in provenance); R2 witnessed disclosure for live providers.
- **Derivation model (TD5):** valid inputs = relationship contradiction, support/opposition ratio, understanding divergence, governance churn + conditional set (confidence reversal across sources, provenance divergence over one claim, strength-as-pair-member, overlapping temporal conflict, directional revision reversal). Invalid: low confidence alone (uncertainty), absence (incompleteness), unopposed plurality (ambiguity), adjudicated opposition (resolved), phantom inputs (fail-closed). No corpus widening in derivation.
- **Governance interaction: informs (advisory) only** — TI-1..TI-4 permitted, PX-1..PX-4 prohibited; ADR-0124 D-3 propose/decide preserved; resolution is always a side effect of adjudicating underlying elements, never an act on the signal.
- **Historical reconciliation (TD8):** four coexisting historical senses (protected `concept:tension` — TR-8 DORMANT-BY-RECORD, Level-3 gate NOT reopened, criterion E unresolved; architectural T-6; programme register; informal runtime disclosure sense) + the new operational primitive as a fifth, deliberate sense. Usage rules NR-1..NR-5 proposed (unqualified **Tension** = the primitive in runtime/WS-G records). This act is recorded as the recipient of the TEN-03 definition-side review concern. No historical record reinterpreted or rewritten.
- **Canonical examples (TD9):** assertion (divergent evidence chains; CE-3 reversal 0.92→0.12), relationship (CE-2 accepted-vs-challenge; CE-7 sub-threshold provenance divergence), understanding (provider_llm.go:173 disclosure as R2; TD-SYN-7 divergence-of-record as R1), governance (review churn; held-open competing sources), plus negative cases (low-confidence-only, retired predicate, phantom, TemporalDistinct, adjudicated).
- **Implementation recommendation (TD10): IMPLEMENTATION RECOMMENDED** (not required, not none) — nothing is broken without it, but four live informal mechanisms (provider disclosure, replay divergence-of-record, synaptic "claims in tension" prose, TR-8 preserved observation) would unify under one deterministic contract. Suggested sequence: TENSION-DEFINITION-01 → ADR-TENSION-001 ratification → TENSION-IMPLEMENTATION-01 (axis-scoped, relationship axis first, SYN-TP1 conditions verbatim). No new record classes; no persistence; no governance policy change; no CLI without separate authorisation.

### Boundaries preserved

No runtime code touched (definition act). Fixture corpus (FX-A..FX-F, EX-SUN) and all prior evidence untouched; canonical examples are analysis artefacts, not fixtures. C-1..C-4 respected; ADR-0124 D-3 data-only posture throughout; CF-PFR-2 remains NOT ESTABLISHED and unpromoted. Nothing committed (G-11/G-12).

### Posture

**UNCOMMITTED (G-11/G-12), AWAITING AUTHORITY REVIEW.** The Authority is asked to adjudicate AC-T1..AC-T10 and ADR-T1..ADR-T8 (candidate ADR §cross-reference). On acceptance: ADR-TENSION-001 may be promoted to docs/adr under canonical numbering, and the Authority may commission TENSION-IMPLEMENTATION-01 (per TD10) or return to **IMPLEMENTATION-05-DISPOSITION-01** (Synaptic realisation, executed and awaiting disposition per §33). Per the Authority's stated sequencing, the tension concept is now defined; the disposition decision returns to the Authority.

## 35. Tension Definition Disposition Receipt — AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01

**Disposition received and recorded.** Issued inline in session; ACCEPTED · CLOSED · RATIFIED. TENSION-DEFINITION-01 complete.

### Determinations of record (Authority)

- **Primary classification:** Tension = **TD-2B Semantic Primitive — ACCEPTED**. The relationship-primitive determination is **rejected**: Relationship Tension is a *specialisation* of Tension, not the root concept. Enduring programme determination: "Tension is a foundational semantic primitive of the ECOS runtime, derived and recreatable in nature, with individual services acting as derivation surfaces rather than owners of the concept."
- **Definition ratified:** "Tension is a derived, recreatable analytical signal representing unresolved opposing influence between records of record."
- **Distinctions accepted:** contradiction, conflict, ambiguity, uncertainty, incompleteness, governance review, cognitive dissonance — contributors, not equivalences. "Tension generalises / contradiction specialises": all contradictions may possess tension; not all tension requires contradiction.
- **Placement:** `internal/tension` ACCEPTED as the preferred/reference future runtime placement — **no package creation authorised**; `internal/synaptic` / `internal/governance` / `internal/synthesis` rejected as ownership locations (may consume or derive, never own).
- **Ownership:** no service owns Tension; services own derivation surfaces (Synaptic → Relationship, Synthesis → Understanding, Governance → Governance tension).
- **Persistence:** P-2 Derived ACCEPTED; authoritative persistence **rejected**; **FA-TENSION not authorised** — no authoritative tension record class established.
- **Governance:** Advisory Signal — tension informs, does not determine/override/replace/automatically trigger governance outcomes.
- **Historical reconciliation accepted:** unqualified "Tension" now refers to the semantic primitive; historical references unchanged; `concept:tension` within TR-8 preserved in original context, not retroactively modified.
- **AC-T1..AC-T10: all PASS.**
- **ADR-TENSION-001: RATIFIED** into the canonical architectural doctrine corpus.
- **Future work:** TENSION-IMPLEMENTATION-01 shall **not** be issued directly; the next authorised activity is **AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01** (runtime contracts, derivation interfaces, replay requirements, service integration patterns, tension assessment structures, implementation boundaries) before implementation authority is granted.

### Executor actions on receipt (§35)

- **ADR promotion:** canonical **`docs/adr/ADR-0160-tension-primitive.md`** created in house style from the disposition's ratified ADR text (ten sections + usage rule of record; Status header records the full disposition determination set; TR-8/D-4 §2.2/ADR-0124 D-3/ADR-0118 D-6/SYN-TP1/DESIGN-04 D-6/CF-PFR-2 dependency chain declared; candidate preserved as Historical Submission Record). `docs/adr/README.md` index updated with the ADR-0160 entry (numbering continues from the highest ratified number per the README Numbering Notes).
- **Deliverable status alignment:** TD1..TD10 status lines aligned to `EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)`; ADR-TENSION-001 candidate file status aligned to RATIFIED with promotion pointer.
- **Aggregate regenerated:** `WSG-TD01-ALL_DELIVERABLES.md` rebuilt as byte-faithful concatenation of the 11 aligned deliverables and python-verified (aggregate == header+concat: **True**; sha256 `2b7c4ef22cbec3c3d8f765cf5b22f48f5d408998e5c8e16d207c392b6ecb4746`; 77,382 bytes). Prior aggregate sha `fa1aeb26…` (76,628 bytes) superseded; verification lives here, not in the aggregate header.
- **No runtime, fixture, or historical-record changes.** No commits (G-11/G-12).

### Posture

**UNCOMMITTED (G-11/G-12), AWAITING AUTHORITY DIRECTION.** Tension doctrine is now ratified core architecture (ADR-0160). Open Authority items: (a) **AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01** — the next authorised activity per the disposition, design-only; (b) **IMPLEMENTATION-05-DISPOSITION-01** — Synaptic realisation remains executed and awaiting disposition (per §33); the disposition sequencing note ("return to IMPLEMENTATION-05-DISPOSITION-01" after tension definition) is now satisfied and the decision rests with the Authority. No implementation work proceeds on either track without its commission.

## 36. Synaptic Service Realisation Disposition Receipt — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01

Commission received and recorded: **AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01**, Synaptic Service Realisation Disposition — **STATUS: ACCEPTED · CLOSED**. The disposition is the closing authority instrument for the Synaptic realisation executed under §33.

### Determinations of record (§36)

- **Disposition: PASS / ACCEPTED · CLOSED.** Scope review confirms all commissioned scope executed: Synaptic service realisation, WSG-SYNP1..6 resolution, F3-FC1 resolution, operational validation, Relationship Stewardship establishment.
- **WSG-SYNP1..6 — all REALISED / ACCEPTED:** governance policy, acceptance policy, vocabulary governance, contradiction surfacing, persistence placement, provenance model.
- **F3-FC1 — CLOSED.** Relationship Assertions determined **Transient Governance Objects** during review lifecycle stages and **Permanent Lineage Artefacts** after admission.
- **AC-1..AC-11 — all PASS.** Acceptance burden fully discharged (incl. AC-11 promotion traceability from the A1 addenda).
- **Architectural boundary review — clean.** No evidence of violation of C-1 (Separation of Responsibilities), C-2 (Synthesis Boundary), C-3 (Governance Boundary), C-4 (LRV Protection).
- **Relationship Influence — OPERATIONALLY REPRODUCIBLE**; finding entered as programme record. Does not alter **CF-PFR-2** (Discovery Influence), which remains open and unresolved.
- **Tension clarification:** TENSION-DEFINITION-01 + ADR-0160 ratification established Tension as a Semantic Primitive; Synaptic correctly realised Relationship Stewardship without requiring Tension implementation. **Tension work does not reopen Implementation-05.**
- **Programme record status table accepted:** RegistryHub DEFINED · ACCEPTED; Pathfinder DEFINED · ACCEPTED · REALISED · ACCEPTED; Synaptic DEFINED · ACCEPTED · REALISED · ACCEPTED.
- **Accepted programme determination of record: RELATIONSHIP STEWARDSHIP REALISED.**
- **Carry-forward (outside closure):** ADR-0160 Tension Primitive; TENSION-IMPLEMENTATION-DESIGN-01; CF-PFR-2 Discovery Influence; WS-S Trust Fabric.

### Executor actions on receipt (§36)

- **Deliverable status alignment (12 files):** all `SYN-I05-D1..D10`, `SYN-I05-A1` (via `SYN-I05-*.md` sed) and `SYN-TP1` (individually — it sits outside the glob) aligned to `Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)`. SYN-TP1's status line additionally carries: *superseded as placement-of-record by ADR-0160 (primitive placement `internal/tension`; SYN-TP1 determination preserved as scoped to the relationship-tension derivation surface)*.
- **Aggregate regenerated:** `WSG-I05-ALL_DELIVERABLES.md` rebuilt as byte-faithful concatenation of the 12 aligned deliverables, python-verified (aggregate == header+concat: **True**). **sha256 `e205b9d798779e12ec34049f689dc157f550943b5d1f898f45b34a7a09e19dbf`, 75,079 bytes.** Prior shas (`dc3ce520…`, and TD01-era `fa1aeb26…`/`2b7c4ef2…` for TD01) superseded where applicable; verification lives here, not in the aggregate header.
- **No runtime, fixture, or historical-record changes.** No commits (G-11/G-12).

### Posture

**UNCOMMITTED (G-11/G-12).** Implementation-05 is closed; the accepted programme determination **RELATIONSHIP STEWARDSHIP REALISED** is entered of record. Remaining authorised activity: **AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01** (APPROVED FOR EXECUTION per the Authority's commission; design-only — runtime contracts, derivation interfaces, replay requirements, service integration patterns, assessment structures, implementation boundaries; no implementation authority). Execution of TDI-D1..TDI-D10 proceeds under that commission.

## 37. Tension Runtime Design Execution — AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01 (+ Evidence Addendum)

Commission executed: **AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01** (Tension Runtime Design and Integration Investigation), including the evidence-requirements addendum (E-1..E-6, CAV-1..CAV-7, assumption register, tracking matrix, AC-TDI-11). Status at execution: **APPROVED FOR EXECUTION** — design/investigation only; **no implementation authority, no code changes, no package creation** (C-4 LRV protection preserved throughout; `internal/tension` confirmed absent and untouched).

### Deliverables executed (§37)

- **TDI-D1** `TDI-D1-RUNTIME-CONTRACT.md` — Runtime Contract: `TensionScore`, `TensionBand`, `TensionContributor`, `TensionSignal`, `TensionAssessment` fully specified with required/optional fields; deterministic content-scoped identity rules TID-ID1..ID4 (no serial identities — TID-ID2); replay requirements summary. Provider/plane split: providers emit TensionSignals (description of opposition), the plane assesses (T-I4).
- **TDI-D2** `TDI-D2-PACKAGE-ARCHITECTURE.md` — Package Architecture: `internal/tension` reference skeleton (model.go, contracts.go, assessment.go, derive.go, replay.go); placement re-justified across all TD-WP4 dimensions; permitted edges (tension → contract/gen + store only; services → tension) and prohibited edges (tension → any service; any service→service via tension; tension → internal/generation per C-4; evidence-as-source). Scoring/banding structurally pure.
- **TDI-D3** `TDI-D3-DERIVATION-PROVIDER-MODEL.md` — Derivation Provider Model: SignalBuilder/Assessor contract; initial providers Synaptic (Relationship/Assertion), Synthesis (Understanding), reeval (Governance) with concrete seams (promote.go:158, trace.go:180, vocabulary.go:172, synthesis.go:164, reeval/governance.go:34); extension model; derivation-without-ownership verification table; engram candidates excluded (DESIGN-04 D-6).
- **TDI-D4** `TDI-D4-ASSESSMENT-GENERATION-MODEL.md` — Assessment Generation: **G-4 hybrid determined** — on-demand derivation primary/default (direct expression of P-2); pure identity-keyed cache secondary/optional; evidence-grade materialisation conditional on separate authorisation; authoritative persistence (FA-TENSION) rejected per ratification; no write surface exists on the package.
- **TDI-D5** `TDI-D5-REPLAY-DETERMINISM-REPORT.md` — Replay & Determinism: Equivalent Inputs → Equivalent Outputs with **zero variance** in score/band/identity; deterministic-input enumeration; prohibited inputs (wall-clock, randomness, provider-LLM per C-4, cache, environment); replay tiers **R1 deterministic recompute / R2 witnessed derivation disclosure**; recompute outranks materialised evidence; determinism test obligations recorded for implementation.
- **TDI-D6** `TDI-D6-DERIVATION-MATRIX.md` — Derivation Matrix: of the 8 authorised candidates — **Contradiction, Support/Opposition Balance, Confidence Reversal, Provenance Divergence, Understanding Divergence VALID**; **Governance Churn, Revision Instability, Temporal Instability CONDITIONAL** (churn expires on adjudication; temporal requires window overlap — CE-4 TemporalDistinct is distinction, not tension); **0 rejected outright**; 6 non-authorised inputs affirmatively rejected (duplicates — I05 batch leg 1,198 reconciled via ExactDuplicateDelta; bare low confidence; incompleteness; lens/MPV state per C-4; adjudicated outcomes). Evidence-cited per CE-1..CE-8.
- **TDI-D7** `TDI-D7-ASSESSMENT-TAXONOMY.md` — Assessment Taxonomy: **five ordered versioned bands (NONE/LOW/MODERATE/HIGH/CRITICAL)**, axis-uniform, pure function of score; continuous-only alternative evaluated and rejected (scale drift, governance legibility, priority routing); advisory-only constraints hold for every band including CRITICAL (visibility obligation, not escalation); contradiction-in-scope ⇒ ≥ MODERATE floor as versioned policy constant.
- **TDI-D8** `TDI-D8-SERVICE-INTEGRATION-DESIGN.md` — Service Integration: producer/consumer/stewardship/dependency matrices with concrete integration points; integration sequences (contradiction surfacing → relationship tension with governance behaviour untouched; formation divergence → understanding tension; R1 replay sequence); Pathfinder consumption gated by CF-PFR-2 caution (Discovery Influence = NOT ESTABLISHED — not silently resolved or promoted); cmd/* read-only display only.
- **TDI-D9** `TDI-D9-CONTRADICTION-INTEGRATION-REPORT.md` — Contradiction Integration: **one-way influence** (contradiction → tension; tension never creates/modifies/resolves contradiction entities); surfaced contradiction deterministically implies relationship tension ≥ MODERATE; conflict-type mapping (Logical/Source/Semantic/Classification full; Temporal conditional on window overlap per CE-4); resolution lowers tension as a **derivation side-effect** (no deletion/expiry — tension state does not exist); mass events (CE-8) per-scope, volume-independent.
- **TDI-D10** `TDI-D10-IMPLEMENTATION-RECOMMENDATION.md` — Implementation Recommendation: readiness assessed (doctrine COMPLETE, runtime VERIFIED, risk posture low); **IMPLEMENTATION RECOMMENDED**; next act **TENSION-IMPLEMENTATION-01 after this design's disposition**, scoped (create internal/tension per D2 skeleton; contract + pure scoring with D6/D7 policy constants as initial DerivationRevision; Synaptic surface first, then Synthesis/reeval; mandatory determinism test suite per D5 §5; read-only operator surfacing in cmd/lattice only if separately authorised; **no cmd/lrv changes whatsoever per C-4**). Explicitly out of scope: FA-TENSION, governance changes (C-3), LRV/MPV/conditioning (C-4), Pathfinder discovery-tension surfacing, any reopening of I05/DESIGN-05 determinations (CAV-7).

### Compliance of record (§37)

- **AC-TDI-1..11 mapped** in TDI-D10 §4; AC-TDI-11 (evidence completeness) satisfied via per-deliverable Finding/Evidence/Determination/Implication traceability tables, each citing ≥ 1 accepted artefact (ADR-0160, TD1–TD10, I05 deliverables/CE evidence, runtime audit) plus design rationale.
- **CAV-1..CAV-7 audit** in TDI-D10 §8 — all protected determinations preserved (TD-2B; placement refined not reconsidered; derived-only; advisory-only; no record class; contradiction never merged; I05 closure not reopened).
- **Assumption register** consolidated in TDI-D10 §7: A-1..A-3 Verified; A-4 Ratified; A-5 carried to implementation (CI import checks recommended); A-6/A-7 added and explicitly carried into implementation scope, not assumed away.
- **Addendum deliverable tracking matrix** included in every deliverable and consolidated in TDI-D10 §6 — all ten Delivered, none yet Accepted.

### Aggregate (§37)

`WSG-TDI01-ALL_DELIVERABLES.md` regenerated as byte-faithful concatenation of TDI-D1..D10 (header + `\n`-joined bodies, TD01 convention), python-verified (aggregate == header+concat: **True**). **sha256 `901be6ce8b5c5416f96ddb488fef125f2c5a30b1ff30deecbe035d97794f49e4`, 95,610 bytes.** Verification lives here, not in the aggregate header.

### Posture

**UNCOMMITTED (G-11/G-12), AWAITING AUTHORITY DISPOSITION.** TENSION-IMPLEMENTATION-DESIGN-01 is executed — TDI-D1..D10 delivered, aggregate verified, §36 (I05 disposition receipt) and §37 recorded. The Authority is asked to adjudicate **AC-TDI-1..11**. On acceptance, the recommended next act is **AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01** within WS-G, scoped per TDI-D10 §3. No implementation, package creation, or runtime change proceeds without that commission.

## 38. Tension Runtime Design Disposition Receipt — AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01

Commission received and recorded: **AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01** — **STATUS: ACCEPTED · CLOSED**. The disposition closes the Tension Runtime Design investigation executed under §37.

### Determinations of record (§38)

- **Disposition: ACCEPTED · CLOSED.** Scope fully discharged; all protected determinations (ADR-0160, TENSION-DEFINITION-01-DISPOSITION-01) preserved without exception.
- **TDI-D1..TDI-D10 — all ACCEPTED**, including: five-contract model as runtime contract of record (deterministic content-scoped identity, derivation-revision participation, provider/plane separation, no serial identities, no authoritative persistence); `internal/tension` accepted as future implementation location with the five-file reference decomposition (remains a design object only — no package exists, none created by this disposition); Synaptic/Synthesis/Governance as initial derivation surfaces under **Derivation Without Ownership** (may observe/derive/emit/consume; may not own/score/redefine/persist); **On-Demand Derivation** as default runtime posture (caching as pure optimisation only; evidence materialisation only as separately authorised artefacts; authoritative persistence rejected without exception); **R1 Deterministic Recompute / R2 Witnessed Disclosure** as the replay model of record with **Acceptable Variance = None** for score/band/identity; derivation matrix adjudication (Contradiction, Support/Opposition Balance, Confidence Reversal, Provenance Divergence, Understanding Divergence accepted; Governance Churn, Revision Instability, Temporal Instability conditional); five-band taxonomy with **CRITICAL = Visibility Obligation, not Escalation Trigger or Governance Outcome**; service interaction model accepted with CF-PFR-2 preservation — Pathfinder may consume tension, but consumption shall not be interpreted as evidence of Discovery Influence until CF-PFR-2 is separately resolved; one-way Contradiction → Tension influence accepted, Tension → Contradiction rejected, with the programme statement of record: *Contradiction is an authoritative conflict artefact. Tension is a derived assessment of unresolved opposing influence.*; **IMPLEMENTATION RECOMMENDED** adopted without amendment (IMPLEMENTATION REQUIRED and NO IMPLEMENTATION REQUIRED both declined).
- **AC-TDI-1..11 — all PASS.** Acceptance burden fully discharged.
- **CAV-1..CAV-7 — all PRESERVED.** No ratified doctrine reopened, contradicted, or breached.
- **Programme determinations entered (TDI-PD-1..5):** PD-1 `internal/tension` accepted as implementation location; PD-2 TensionAssessment is the runtime assessment artefact of record; PD-3 Deterministic Recompute authoritative over all tension evidence artefacts; PD-4 Contradiction contributes to Tension — Tension does not create Contradiction; PD-5 CRITICAL creates visibility obligations only, no governance obligations.
- **Programme determination of record: TENSION RUNTIME DESIGN REALISED IN DESIGN; IMPLEMENTATION READY — YES.**

### Executor actions on receipt (§38)

- **Deliverable status alignment (10 files):** all `TDI-D1..TDI-D10` aligned to `Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)`.
- **Aggregate regenerated:** `WSG-TDI01-ALL_DELIVERABLES.md` rebuilt as byte-faithful concatenation of the 10 aligned deliverables (TD01 convention: header + `\n`-joined bodies), python-verified (aggregate == header+concat: **True**). **sha256 `59a708d12b96feeebcd001017e8dad772b1c01dee1c947638a5c7c3b27c50485`, 96,260 bytes.** Prior sha `901be6ce…` (95,610 bytes, §37) superseded; verification lives here, not in the aggregate header.
- **No runtime, package, fixture, or historical-record changes.** `internal/tension` remains absent — package creation awaits its commission. No commits (G-11/G-12).

### Posture

**UNCOMMITTED (G-11/G-12).** The Authority has authorised progression to **AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01**, constrained by ADR-0160, TENSION-DEFINITION-01-DISPOSITION-01 and TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01, preserving: no FA-TENSION, no governance changes, no `cmd/lrv` changes, no conditioning changes, no lens changes, no MPV changes (C-4). Implementation scope per TDI-D10 §3 as adopted without amendment. Execution of the implementation act proceeds upon receipt of its commission instrument.

## 39. Tension Implementation Execution — AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01

Commission received and executed: **AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01** — Tension Primitive Realisation, WS-G, within the ratified doctrine frame (ADR-0160; TENSION-DEFINITION-01-DISPOSITION-01; TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01). Scope of record: primitive realisation (internal/tension), Relationship Tension derivation through Synaptic, determinism and replay, understanding-context advisory integration. All protected boundaries preserved: no FA-TENSION, no governance changes, no cmd/lrv changes, no conditioning/lens/MPV changes (C-4), no relationship-governance changes.

### Deliverables executed (§39)

- **TI-D1** `TI-D1-RUNTIME-IMPLEMENTATION.md` — Runtime Implementation: `internal/tension` realised per the accepted TDI-D2 five-file decomposition (model.go, contracts.go, assessment.go, derive.go, replay.go), stdlib-only. Contracts of record: `TensionContributor`, `TensionSignal`, `TensionAssessment`, `DigestResolver`, `Policy`/`DefaultPolicy`; pure deterministic functions `Assess`, `Replay` (R1 + R2), `Witness`, `BandFor`, `ValidateSide`. Bands NONE/LOW(0,0.2]/MODERATE(0.2,0.5]/HIGH(0.5,0.75]/CRITICAL(0.75,1]; score `(2·W2/(W1+W2))·min(1,(W1+W2)/2)`; contradiction side ⇒ band floor MODERATE, provenance-only scope ⇒ band ceiling MODERATE; content-scoped identity sha256 over `revision\0scope\0axis\0` + sorted deduped contributors; driver closed set `contradiction`/`support-opposition-balance`/`confidence-reversal`/`provenance-divergence`; derivation revision `tension-derivation-r1` pinned by test. No wall clock, no randomness, no environment dependence, no provider interaction.
- **TI-D2** `TI-D2-SYNAPTIC-INTEGRATION.md` — Synaptic Integration: first derivation surface of record under Derivation Without Ownership (`internal/synaptic/tension.go`, 587 lines): `DeriveRelationshipTensionSignals` / `AssessRelationshipTension` (NONE-band scopes withheld as disclosed absence), derivation strictly over the certified admission path's estate, canonical store-digest resolver, relationship scope = sorted class-qualified participant pair. Derivation inputs per accepted TDI-D6: contradiction (severity base high 0.9 / medium 0.6 / low 0.3, +0.05 per evidence reference, cap 1.0), support/opposition balance (governed vocabulary sides), confidence reversal (ReversalDelta 0.50), provenance divergence (≥2 declared actors per (scope, type)). Temporal instability deliberately not a contributor (CE-4).
- **TI-D3** `TI-D3-REPLAY-SUITE.md` — Replay Suite: R1 Deterministic Recompute and R2 Witnessed Disclosure realised; **Acceptable Variance = None** for score/band/identity under equivalent inputs; revision-drift disclosed, never silently reconciled.
- **TI-D4** `TI-D4-DETERMINISM-SUITE.md` — Determinism Suite: mandatory determinism framework; TIT-1 identity determinism, TIT-2 ordering invariance, fail-closed refusals (unknown namespace/driver, empty actor/digest/scope/axis/revision, zero/over weight), contributor deduplication, witness disclosure determinism; TIT-13 fixture-fidelity note.
- **TI-D5** `TI-D5-UNDERSTANDING-CONTEXT-INTEGRATION.md` — Understanding Context Integration: synthesis carriage (`Inputs.TensionContext` / `Formation.TensionContext`, carried verbatim in `assemble`); CLI `-tension` flag (default false, fail-closed derivation) with the `TENSION CONTEXT` advisory disclosure block between the replay report and `estate writes:` — post-formation and presentational only; disclosed-absence posture over empty estates; TI-5A adopted in full with PT-1..PT-6 each dispositioned NOT IMPLEMENTED with proving tests; CLI strip-invariance mechanic of record.
- **TI-D6** `TI-D6-ACCEPTANCE-REPORT.md` — Acceptance Report: gates TI-R1..TI-R11 all DISCHARGED; battery TIT-1..TIT-23 all PASS (23/23); two derivation fixes disclosed within unaccepted revision r1; boundary-preservation git-status evidence; fixture doctrine (no certified fixture recreated); no-commit posture.
- **TI-D7** `TI-D7-EVIDENCE-CORPUS.md` — Evidence Corpus: five verbatim captures (internal/tension verbose suite; synaptic tension suite; synthesis advisory battery; cmd/lattice TIT-15; full build/vet/gofmt/test sweep).

### TI-5A amendment adoption (§39)

TI-5A (Understanding Prompt Materialisation Clarification) adopted **in full and without deviation**: tension participates in understanding prompt materialisation **as disclosed contextual information only**; prohibited forms PT-1 (corpus modification), PT-2 (corpus weighting), PT-3 (relationship weighting), PT-4 (understanding selection), PT-5 (governance routing), PT-6 (conditioning influence) are each **NOT IMPLEMENTED**, proven by TIT-16/TIT-19 (corpus), TIT-17 (relationships), TIT-21 (selection neutrality across LOW/HIGH/CRITICAL), TIT-20/TIT-23 (governance, behavioural), TIT-22 (conditioning). Additional release gate **TI-R11 (Advisory Integrity)** discharged: tension can influence visibility but cannot influence decisions.

### Derivation fixes — disclosed (§39)

Two fixes within the derivation implementation, disclosed under Revision Disclosure doctrine. Derivation revision `tension-derivation-r1` is **not yet accepted**; nothing accepted is retroactively altered:

1. **Rung reduction scoped to the provenance chain** (TI-D2 §5): the initial actor-blind comparison collapsed CE-7 provenance-divergence contributors; a lower rung now reduces only if confidence is equal **and** the actor is equal. Empirically verified: actor-blind version fails TIT-7/CE-7; scoped version passes the full battery.
2. **TIT-13 fixture fidelity** (TI-D4): mass-event fixture now performs unordered-pair triangular enumeration so synthetic claims remain distinct under the unordered-set `claimKey` (reversed pairs collide). Fixture fix, not a derivation change.

Neither fix reopens ratified doctrine: formulas, bands, identity rules and derivation inputs of record unchanged (pinned by `TestTensionDerivationRevisionPinned` and formula-of-record tests).

### Release gates and battery (§39)

- **TI-R1..TI-R11 — all DISCHARGED** (TI-D6 §2): package created; determinism suite passing; replay suite passing; synaptic integration passing; understanding-context integration passing; no persistence introduced (no FA-TENSION exists anywhere); no governance behaviour changes; no LRV changes (`cmd/lrv` + `internal/reeval` untouched); no conditioning changes; all acceptance tests passing; advisory integrity proven simultaneously (visible + replayable + derivable + non-authoritative).
- **TIT-1..TIT-23 — 23/23 PASS** (TI-D6 §3), including the TI-5A advisory-integrity extension TIT-15..TIT-23.

### Full-suite evidence (§39)

`go build ./...` BUILD-OK; `go vet ./...` VET-OK; `gofmt -l` clean on touched dirs; `go test ./...` **54 packages ok** — including `cmd/lrv`, `internal/synaptic`, `internal/synthesis`, `internal/tension`, `cmd/lattice` (TI-D7 E-5). Boundary evidence: `git --no-optional-locks status --short` = 45 paths, 5 modified (all pre-existing I05/TI-era: `Makefile`, `cmd/lattice/main.go`, `cmd/lattice/understand.go`, `internal/generation/echo.go`, `internal/generation/provider.go`); TI-01-attributable surfaces are untracked new paths (`internal/tension/`, `internal/synaptic/`, `internal/synthesis/`, `cmd/lattice/synthesis.go`, `cmd/lattice/synthesis_test.go`); zero modifications to protected surfaces.

### Aggregate (§39)

`WSG-TI01-ALL_DELIVERABLES.md` regenerated as byte-faithful concatenation of TI-D1..TI-D7 (header + `\n`-joined bodies, TD01 convention), python-verified (aggregate == header+concat: **True**). **sha256 `429b2d932ddbc653af848b68b10af188f8ce51ee893a2b85ea5ead8f2b492f81`, 46,137 bytes.** Verification lives here, not in the aggregate header.

### Posture

**UNCOMMITTED (G-11/G-12), AWAITING AUTHORITY DISPOSITION.** TENSION-IMPLEMENTATION-01 is executed — TI-D1..D7 delivered, gates TI-R1..R11 discharged, battery TIT-1..TIT-23 green, aggregate verified, §39 recorded. The Authority is asked to adjudicate the release gates and acceptance battery. On acceptance, derivation revision `tension-derivation-r1` becomes the accepted revision including the two disclosed fixes, and the programme may record **RELATIONSHIP TENSION REALISED** within **RELATIONSHIP STEWARDSHIP REALISED**. No commits until disposition.

## 40. Tension Implementation Disposition Receipt — AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01

Commission receipt recorded: **AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01** — **STATUS: ACCEPTED · CLOSED**. The disposition closes the Tension Primitive Realisation executed under §39.

### Determinations of record (§40)

- **Disposition: ACCEPTED · CLOSED.** Implementation complete, evidence-backed, doctrinally compliant, consistent with all previously ratified Tension determinations.
- **TI-D1..TI-D7 — all ACCEPTED**, including: `internal/tension` accepted as the implementation package of record realising the five-contract model with deterministic identity/scoring, replay support and no persistence surface; **`tension-derivation-r1` accepted as the initial implementation revision of record**; Relationship Tension accepted as the first operational derivation surface with the four TDI-D6 derivation drivers realised exactly as authorised; the **disclosed provenance-chain-scoped rung reduction amendment accepted** as part of r1 (restores CE-7 provenance-divergence derivation without altering accepted doctrine); R1 Deterministic Recompute + R2 Witnessed Disclosure accepted with **Acceptable Variance = None** for score/band/identity; the TIT-13 fixture correction accepted as a **fixture validity correction rather than a doctrinal change**; **TI-5A accepted in full**, with the programme statement of record: *Tension may participate in understanding prompt materialisation as disclosed contextual information only and shall not participate in corpus construction, relationship selection, weighting, governance routing, understanding formation, conditioning behaviour or any other decision-producing runtime activity.*; PT-1..PT-6 confirmed unimplemented and explicitly proven absent through the advisory-integrity battery.
- **Advisory Integrity Review**: special weight placed on TIT-15..TIT-23 as validating the central doctrine of ADR-0160 — **Visibility Influence: YES; Decision Influence: NO** — preserving Advisory Signal status exactly as ratified.
- **Release gates TI-R1..TI-R11 — all PASS. Acceptance battery TIT-1..TIT-23 — 23/23 PASS** with no outstanding acceptance exceptions.
- **Boundary Preservation Review**: no evidence of violation of C-3 Governance Boundary or C-4 LRV Protection Boundary, nor of any accepted Lens, MPV, Conditioning, Governance or Preservation doctrine — no `cmd/lrv` modifications, no governance-code modifications, no conditioning modifications, no FA-TENSION record class, no persistence layer (verified in the implementation evidence).
- **Programme determinations entered (TDI-R1..R6):** R1 Tension Primitive **REALISED**; R2 Relationship Tension **REALISED**; R3 Tension Assessments Derived · Replayable · Deterministic · Non-Authoritative; R4 Advisory Integrity **OPERATIONALLY PROVEN**; R5 Prompt Materialisation may disclose Tension and may not consume Tension as a decision input; R6 Contradiction contributes to Tension — Tension does not create Contradiction.
- **Status update accepted:** RegistryHub DEFINED·ACCEPTED; Pathfinder DEFINED·ACCEPTED·REALISED·ACCEPTED; Synaptic DEFINED·ACCEPTED·REALISED·ACCEPTED; **Tension Primitive DEFINED·ACCEPTED·DESIGNED·ACCEPTED·REALISED·ACCEPTED**.
- **Programme determination of record: RELATIONSHIP TENSION REALISED within the already accepted determination of RELATIONSHIP STEWARDSHIP REALISED.** WS-G may proceed to the next authorised programme activity without further Tension implementation work.

### Executor actions on receipt (§40)

- **Deliverable status alignment (7 files):** all `TI-D1..TI-D7` aligned to `Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)`.
- **Aggregate regenerated:** `WSG-TI01-ALL_DELIVERABLES.md` rebuilt as byte-faithful concatenation of the 7 aligned deliverables (TD01 convention: header + `\n`-joined bodies), python-verified (aggregate == header+concat: **True**). **sha256 `940299ee15d31d30c728ed6553b9352d708a20e8f962ea2e7c1f481f11f6ae7a`, 46,543 bytes.** Prior sha `429b2d93…` (46,137 bytes, §39) superseded; verification lives here, not in the aggregate header.
- **No runtime, package, fixture, or historical-record changes.** Derivation revision `tension-derivation-r1` stands as accepted, inclusive of the two disclosed execution-time corrections. No commits (G-11/G-12).

### Open carry-forward of record (§40)

- **CF-PFR-2** Discovery Influence — remains open and unresolved; Pathfinder consumption of tension shall not be interpreted as evidence of Discovery Influence until separately resolved.
- **ADR-0160 Tension Primitive** — ratified doctrine; Understanding Tension and Governance Tension derivation surfaces (Synthesis, Governance) remain future authorised work; this act realised Relationship Tension only.
- **WS-S Trust Fabric** — outside the scope of this closure.

### Posture

**UNCOMMITTED (G-11/G-12).** TENSION-IMPLEMENTATION-01 is **COMPLETE · ACCEPTED · CLOSED** — Tension Primitive and Relationship Tension REALISED, Advisory Integrity operationally proven. The executor awaits the next Authority instrument for WS-G.

## 41. CF-PFR-2 Discovery Influence Investigation — AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01

Commission receipt recorded: **AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01** — **STATUS: APPROVED FOR EXECUTION** (Discovery Influence Operational Assessment). Purpose: determine whether Discovery Influence should remain **NOT ESTABLISHED** or be elevated, using the now-realised RegistryHub → Pathfinder → Synaptic → Tension dependency chain to isolate discovery effects from relationship, tension and understanding effects. Evidence standard EI-1 (Discovery Differential), EI-2 (Understanding Differential), EI-3 (Attribution Isolation); non-evidence classes NE-1..NE-4 excluded by design; binding null hypothesis of record: **Pathfinder influences nothing**.

### Deliverables (PFR2-D1..D8, Tranche-17-Applications-Trust/)

- **PFR2-D1-DISCOVERY-INFLUENCE-HYPOTHESIS.md** — positive definition of Discovery Influence; hypothesis structure H0/H1a/H1b with the joint EI-1+EI-2+EI-3 standard for elevation; NE-1..NE-4 non-evidence register; prior-findings constraints (Relationship Influence proven channel; tension advisory doctrine; PF harness as sanctioned instrument).
- **PFR2-D2-EXPERIMENTAL-DESIGN.md** — 4 estate conditions (base, reduced, tension-enriched, denial) built from the certified EX-SUN-heritage fixture set via the certified `lattice persist` mechanism (fixture substitution justification recorded; no fixture regenerated); sanctioned differential harness PF-DI1/PF-DI2/PF-RI1/PF-RI2; 13-leg plan; within-run validity discipline; capture-header stripping; self-tested grep pattern.
- **PFR2-D3-ISOLATION-MATRIX.md** — per-leg held-constant/altered matrix; attribution matrix for the sole cross-estate divergence; structural isolation findings from `internal/pathfinder/arms.go`.
- **PFR2-D4-DISCOVERY-DIFFERENTIAL-EVIDENCE.md** — EI-1 executed (legs 01, 02, 03, 12) with verbatim excerpts.
- **PFR2-D5-UNDERSTANDING-DIFFERENTIAL-EVIDENCE.md** — EI-2 executed (legs 01, 03, 06, 06b, 07, 08, 09, 13) with verbatim excerpts; sole divergence attributed.
- **PFR2-D6-REPLAY-ASSESSMENT.md** — E4 discharged (legs 01/04/05 byte-identical, headers stripped; acceptable variance = none).
- **PFR2-D7-ALTERNATIVE-EXPLANATIONS-REVIEW.md** — AE-1..AE-9 register, each excluded or attributed with executed evidence; structural tension-exclusion grep verbatim; estate-write accounting verbatim.
- **PFR2-D8-OPERATIONAL-DETERMINATION.md** — determination, standard discharge table, structural findings, scope limits, AC1..AC5 mapping, proposed programme-record statement.

### Evidence battery (scripts-pfr2/build-estate.sh + exercise.sh; evidence /tmp/pfr2-ev/, 19 files; re-executed this session end-to-end)

- **Leg 01 (E1 primary):** PF-DI1 vs PF-DI2 over the base estate — candidate digests byte-identical `9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a`; understanding result/document/materialised digests identical across arms. Harness classification self-computed: NO DIFFERENTIAL OBSERVED.
- **Leg 02 (expansion mechanism probe):** PF-RI2 loaded 1 FA-RELATIONSHIP, executed one-hop expansion — **additions: 0**; all digests identical. Confirms the structural finding that expansion destinations are always already blind candidates.
- **Leg 03 (E1 × E5 dynamic):** same differential over the tension estate (Synaptic artefacts only; FA-ASSERTION unchanged) — candidate digests **byte-match leg 01**; understanding result digests differ (`3747dfa7…` → `578830f3…`) — the sole divergence of the battery, attributed in leg 13.
- **Legs 04/05 (E4):** replay over pristine copies — **byte-identical to leg 01** (capture headers stripped). Replay reproducibility holds; acceptable variance = none.
- **Legs 06/06b/07 (instrument sensitivity):** evidence-set change (4-id vs 3-id) produces a 22-content-line understanding difference (primary control holds). Corpus-membership control (06b vs 07, identical 3-id evidence, base vs reduced estate): **content-identical** — unreferenced corpus membership does not enter formation; estate composition reaches understanding only via declared-evidence dereference (DP-2). Harness initially mis-verified this comparison on capture-header noise; corrected to header-stripped diffs and re-executed — verdicts now evidence-true.
- **Legs 08/09 (E5 disclosure invariance):** synthesis over the tension estate, default vs `-tension` — **byte-identical after TENSION CONTEXT strip** (HIGH over `fa-assertion|asrt-heat-001->fa-assertion|asrt-sun-001`, drivers contradiction + support-opposition-balance, advisory status informational only, estate writes: none).
- **Leg 10 (accounting):** differential writes exactly 1 `FD-DISCOVERY-RESULT-RECORDS`; understanding writes zero.
- **Leg 11 (E5 structural):** static grep `(^|[^a-zA-Z])tension([^a-zA-Z]|$)` over `internal/discovery`, `internal/addressing`, `internal/pathfinder` — **no matches**; positive control fires on standalone `tension`/`TENSION`; negative control does not fire on `extension`/`tensionful`/`tensionless`/`detensioned` (controls strengthened this session: negative-control line originally contained `ex-tension`, whose hyphen-delimited `tension` token legitimately matches — corrected to purely affixed forms).
- **Leg 12 (E1 boundary condition):** discovery differential over the denial estate (Mesh-reserved assertion, fail-closed B-7) — denial parity, criterion-identical arms, identical candidate digest. The only code path capable of candidate divergence was exercised: parity held.
- **Leg 13 (E3 attribution):** materialised-request renders, base vs tension estate, identical declared evidence — manifest `4 assertion blocks, 1 relationship blocks` vs `4 assertion blocks, 7 relationship blocks`, 0 exclusions, declared corpus identical (4 declared corpus references); DP-2 dereference-by-effect disclosure lines name each projected FA-RELATIONSHIP and its derivation. **Attribution complete: the sole divergence is DP-2 relationship projection — the pre-existing IMPLEMENTATION-04 Relationship Influence channel — discovery exonerated.**

### Determination (PFR2-D8)

```text
Outcome A — DISCOVERY INFLUENCE: NOT ESTABLISHED (existing programme record retained)
```

- **EI-1 failure condition observed** in every tested estate condition; **EI-2 failure condition observed** for discovery (byte-identical understanding across arms); **EI-3 discharged** (sole divergence fully attributed to DP-2/Synaptic, not discovery); **E4 discharged**; **E5 discharged**.
- **Structural findings of record (stronger than the observational null):** PF-DI1/PF-DI2 criterion-identical by construction (differential reachable only via fail-closed events, and parity holds there — leg 12); PF-RI2 expansion structurally incapable of adding candidates (leg 02 executed confirmation); understanding reachable by estate composition only through declared-evidence dereference, which is the proven Relationship Influence channel, not Discovery Influence.
- **Non-evidence discipline:** no reliance on NE-1 (ordering), NE-2 (metadata), NE-3 (quantity), NE-4 (tension consumption).
- **CFPFR2-AC1..AC5 — all SATISFIED.**
- **Carry-forward effect:** CF-PFR-2 record **retained as NOT ESTABLISHED** — awaiting Authority ratification of the determination. WS-S Trust Fabric remains open. The differential harness, replay discipline and isolation methodology are reusable as a regression battery should any future commission alter discovery semantics.

### Aggregate

- **WSG-PFR201-ALL_DELIVERABLES.md** regenerated as byte-faithful concatenation of PFR2-D1..D8 (TD01 convention: header + `\n`-joined bodies), python byte-verified in order. **sha256 `854e630cca1f62860064a215451a92ad46d13c700b9a5a49192186107ba40474`, 48,601 bytes.** Verification lives here, not in the aggregate header.
- Regen script: `chorais/scripts/regen-pfr201-aggregate.py`.

### Posture

**UNCOMMITTED (G-11/G-12).** CF-PFR-2-INVESTIGATION-01 is **EXECUTED — AWAITING AUTHORITY DISPOSITION**. Determination issued: Outcome A — Discovery Influence NOT ESTABLISHED, retained on executed evidence. The executor awaits the Authority disposition for WS-G.

---

## §42 — CF-PFR-2-DISPOSITION-01 receipt and alignment (2026-12-11)

**Instrument:** AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01 — **Status: ACCEPTED · CLOSED.**

**Primary determination accepted:** Outcome A — **Discovery Influence: NOT ESTABLISHED** (retained), now supported by dedicated operational evidence rather than standing carry-forward status. The disposition accepts the determination of record from PFR2-D8 without amendment.

### Disposition determinations received

- **EI-1 NOT SATISFIED** — candidate sets remained byte-identical across all evaluated arms; no candidate, expansion or fail-closed-boundary differential observed.
- **EI-2 NOT SATISFIED** — understanding outputs byte-identical across discovery variants; the sole recorded divergence attributed to Relationship Influence (DP-2 dereference pathway), not Discovery.
- **EI-3 SATISFIED** — attribution isolation discharged; observed outcomes attributable to established programme mechanisms, not Discovery.
- **E5 tension independence accepted** — tension structurally absent from the Discovery chain; tension disclosure ≠ Discovery Influence; no evidence links tension carriage to discovery behaviour.
- **E4 replay accepted** — byte-identical replay across repeated executions; acceptable variance = none.
- **Structural findings given particular weight:** the finding is elevated beyond observational absence — "influence mechanism not demonstrated": PF-DI1/PF-DI2 criterion-identical; PF-RI2 expansion cannot introduce new candidates under tested conditions; understanding divergence entered only through Relationship Influence pathways; Discovery contributed no independent causal path.
- **Corrections accepted as methodology/control corrections** (harness sensitivity verdict defect; negative-control strengthening) — not finding corrections, not doctrinal amendments.

### Acceptance criteria — all PASS

CFPFR2-AC1..AC5 PASS (behaviour isolated; understanding measured; alternative causes excluded; replay evidence produced; determination made).

### Additional determinations

- **CF-PFR-2 IS CLOSED** — no remaining unresolved investigation burden.
- **Reopening conditions (FR-1..FR-4):** material discovery-semantics change; new Pathfinder candidate-generation capability; Pathfinder learning/weighting/tension-aware behaviour; explicit future Authority act. Absent these, NOT ESTABLISHED remains binding.
- **Regression preservation directed:** the CF-PFR-2 investigation harness and PF-DI1/PF-DI2/PF-RI1/PF-RI2 preserved as programme regression assets; future Pathfinder changes should execute the battery before any attempt to reassert Discovery Influence.
- **Programme record updated** — accepted service chain now: RegistryHub DEFINED·ACCEPTED · Pathfinder REALISED·ACCEPTED · **Discovery Influence NOT ESTABLISHED · ACCEPTED** · Synaptic REALISED·ACCEPTED · Relationship Stewardship REALISED · Tension Primitive REALISED · Relationship Tension REALISED.

### Alignment executed (this section)

- **PFR2-D1..D8 header alignment:** all eight deliverable headers updated `Status: EXECUTED — AWAITING AUTHORITY DISPOSITION` → `Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)`. Bodies unchanged.
- **Aggregate regen:** `WSG-PFR201-ALL_DELIVERABLES.md` regenerated via `chorais/scripts/regen-pfr201-aggregate.py`, python byte-verified in order (8/8). **sha256 `efd21e20aea1a18be901f6a6c315715301e22de6f0dd2c289f97d7c613a81cb3`, 48,929 bytes** (previous sha `854e630c…`, 48,601 bytes; delta = header status lines only).

### Posture

**UNCOMMITTED (G-11/G-12).** CF-PFR-2-INVESTIGATION-01 and CF-PFR-2-DISPOSITION-01 are **ACCEPTED · CLOSED**. CF-PFR-2 is closed as a carry-forward. Remaining open WS-G / tranche items of record: WSG-D5 P3 (operator surface completion) and P4 (Iceberg preservation, AG-1/AG-3), P5 gated behind AG-4/WS-S; RegistryHub `registry resolve`; Governance Framework and Iceberg stewardship-domain realisation; future tension derivation surfaces (Understanding/Governance) ratified but uncommissioned; WS-S Trust Fabric ACTIVE but NOT YET COMMENCED. The executor awaits the next Authority instrument.

## §43 — Receipts: RESCOPING-DISPOSITION-01, TRANCHE-BOUNDARY-DISPOSITION-01, premature-disposition correction (2026-12-11)

**Instrument 1:** AUTHORITY-ECOS-F-17-WS-G-GOVERNANCE-REALISATION-RESCOPING-DISPOSITION-01 — **Status: ACCEPTED.** Governance Framework realisation is re-scoped from WS-G to WS-S for realisation purposes (doctrine unchanged; ownership changed). Governance Stewardship Realisation and the Governance Tension Derivation Surface are transferred into WS-S mandatory planning. Recorded as: Governance Stewardship DEFINED · ACCEPTED · REALISATION DEFERRED TO WS-S. Reconciliation against §42 posture: "Governance Framework realisation" is removed from the WS-G execution backlog of record; it now sits with WS-S (Trust Fabric, Identity, Authentication, Authorisation, RBAC, Service Trust, Federated Trust).

**Instrument 2:** AUTHORITY-ECOS-F-17-TRANCHE-BOUNDARY-DISPOSITION-01 — **Status: ACCEPTED.** Completion-bias determination: complete accepted usability foundations before commencing new trust foundations. Remaining valid Tranche 17 backlog of record: (a) Registry Resolve Implementation, (b) P3 Operator Surface Completion, (c) P4 Iceberg Preservation Package, (d) Understanding Tension Derivation Surface, (e) DP-1..DP-6 Documentation Obligations. WS-S scope (Trust Fabric, Governance Stewardship, Governance Tension, Identity, Authentication, Authorisation, RBAC, Secrets, Keys, Encryption, Federated Trust) is reserved for ECOS-F:18 — preserved, not cancelled, not deferred indefinitely. P5 Service Interfaces remain blocked by AG-4 and are outside executable Tranche 17 scope. Preservation requirement: all routed work preserves existing Governance doctrine, ADR-0160, RegistryHub/Pathfinder/Relationship Stewardship/Tension determinations without reopening accepted findings. Reconciliation against §42 posture: WS-S "ACTIVE but NOT YET COMMENCED" is refined to ROUTED TO TRANCHE 18 (ECOS-F ownership retained).

**Instrument 3:** Authority correction on disposition timing. A disposition for REGISTRY-RESOLVE-REALISATION-01 was prepared before execution; the Authority corrected posture: REGISTRY-RESOLVE-REALISATION-01 was APPROVED · IN EXECUTION · NOT YET EXECUTED, so a disposition would be premature. The runway was instead established via Instruments 1–2, and the commission was re-issued as **AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 — APPROVED FOR EXECUTION** (RR-1..RR-9, RRV-1..8, RRT-1..10, RR-G1..G8, RR-D1..D7). The IMPLEMENTATION-01 deliverable set is authoritative; RR-D7 §6 carries the cross-mapping from the earlier REALISATION-01 framing.

## §44 — AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 execution (2026-12-11)

**Commission:** Registry Resolve Capability Realisation — final outstanding RegistryHub Phase-1 capability. Status of record: EXECUTED — AWAITING AUTHORITY DISPOSITION.

### Runtime surface (all uncommitted, G-11/G-12)

- `internal/registry/resolve.go` (new): `ResolveVerdict` (FOUND/NOT_FOUND/AMBIGUOUS), `RuleResolveIdentifier = "F14-1-RESOLVE-IDENTIFIER"`, `ResolveResult`, `Resolve`/`resolve` (verbatim grammar; bare scan over canonical `EnumerateAllState` order; 0→NOT_FOUND, >1→AMBIGUOUS with sorted candidates, 1→FOUND), `foundPosture` (Query posture mirrored: `CurrentOf` tip/state, listing retirement disclosure, `Superseded = ref != tip && TombstoneFor empty`, `SpineOf` lineage, tip-document materialisation only under the current-truth rule), `derivedLineageOf` (disclosure-only envelope-shape extraction of `Derived From`; fail-closed typed on unparseable/non-typed refs). Header of record documents the documented Query divergence: NOT_FOUND/AMBIGUOUS are verdicts (Resolve classifies), invalid identifiers are ET-1 refusals.
- `internal/repository/chains.go`: additive `SpineOf(ref) ([]store.RecordRef, ChainState, error)` — root→tip spine walk, tombstone single-element special case, typed ET-2 on absence.
- `internal/registry/registry.go`: `Resolve` added to the `RegistryView` interface.
- `internal/registry/family.go`: `FamilyRegistry.Resolve` — scoped resolution; out-of-scope qualified → ET-1 `F14-1-SCOPE`; bare filtered to family classes (scope constrains, never empowers).
- `sdk/registry.go`: `RegistryResolveResult` + `ResolveFound/ResolveNotFound/ResolveAmbiguous` constants; `Resolve()`; `ResolveRevision()` / `ResolveLineage()` refuse typed on non-FOUND. No internal store semantics exposed.
- `cmd/lattice/registry.go`: `registry resolve` command — FOUND → exit 0 banner `REGISTRY: RESOLVE <id> — <VERDICT> (register revision N)` + posture lines; NOT_FOUND/AMBIGUOUS → exit 1 with loud stderr banner + sorted candidates; missing argument → exit 2 usage.

### Tests

- `internal/registry/resolve_test.go`: 11 resolve tests (qualified/bare found, superseded lineage, retired chain + tombstone, NOT_FOUND as definitive verdict, ambiguous sorted candidates, invalid identifiers fail typed, derived-from disclosure, determinism across executions, family scope constrains) plus estate-unchanged assertions.
- `sdk/registry_test.go`: 3 resolve tests incl. `TestSDKRegistryResolveCLIParity`.
- `cmd/lattice/registry_test.go`: 2 resolve tests (golden exit-code/posture matrix with read-plane audit; AMBIGUOUS behaviour).
- `go vet` clean; `go test -count=1 ./internal/registry/ ./sdk/ ./cmd/lattice/` green at execution time (re-verified).

### Evidence corpus

- `scripts-rr/build-estate.sh` + `scripts-rr/exercise.sh` (chmod +x). Estates built exclusively through the governed CLI write plane: `/tmp/rr-estate` (rep chain A1 base→update→tomb removal, standalone derived `rr-active-001`, shared pair `rr-shared-001` in FA-ASSERTION + FA-PERSPECTIVE), `/tmp/rr-estate-superseded` (interior superseded posture), `/tmp/rr-estate-flat` (discovery comparison legs). Sources crafted by identity substitution from byte-stable fixtures of record; no fixture of record regenerated.
- `/tmp/rr-ev/` — 30 leg files: RRV-1 (resolved ×4, incl. tombstone and retired-chain postures), RRV-2 (NOT_FOUND ×2, invalid multi-slash / undeclared class / empty class, usage), RRV-3 (AMBIGUOUS sorted candidates + qualified disambiguation ×2), RRV-4 (interior-superseded, retired-chain, derived-from disclosure), RRV-5 (`rrv5-01-replay-identity`: full battery replay over `-replay` estate copies, byte-identical after estate-label normalisation, `identity-exit=0`), RRV-6 (digest manifests before/after identical, diff exit 0 — zero registry mutation), RRV-7 (rrv7-01..08 discovery separation: distinct semantics on identical input; **scope boundary** — discovery's realised scope excludes FA-PERSPECTIVE so it ranks 1 candidate while resolve discloses 2 → AMBIGUOUS; **chain boundary** — discovery fail-closes "resolution did not deliver content" on an interior chain candidate while resolve delivers FOUND with retired posture; absent-goal pair — ranked set vs definitive NOT_FOUND), RRV-8 (SDK parity, 3/3 PASS, timing-normalised).

### Deliverables and aggregate

- RR-D1-RESOLUTION-DESIGN, RR-D2-RESOLUTION-CONTRACT, RR-D3-SPINE-RESOLUTION-MODEL, RR-D4-DISCOVERY-BOUNDARY-ASSESSMENT, RR-D5-REPLAY-ASSESSMENT, RR-D6-EVIDENCE-CORPUS, RR-D7-ACCEPTANCE-REPORT — written to the Tranche-17 history directory.
- Aggregate regenerated via new `chorais/scripts/regen-rr01-aggregate.py`, python byte-verified in order (7/7). **sha256 `b0db6e66c6e0fdfa80fb5536e0bd7109a7aa1c58d6118d2120abe3f4d4f86473`, 39,853 bytes.**

### Posture

**UNCOMMITTED (G-11/G-12).** Registry Resolve is EXECUTED — all release gates RR-G1..G8 PASS, all acceptance tests RRT-1..10 PASS, SP-1..SP-6 all SATISFIED (RR-D7 §4). Upon disposition the programme may state RegistryHub Phase-1 COMPLETE and remove `registry resolve` from the WS-G execution backlog. Remaining Tranche 17 backlog of record (per TRANCHE-BOUNDARY-DISPOSITION-01): P3 Operator Surface Completion, P4 Iceberg Preservation Package, Understanding Tension Derivation Surface, DP-1..DP-6. The executor awaits the Authority disposition on AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01.

## §45 — REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01 receipt (2026-12-11)

**Instrument:** AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01 — **Status: ACCEPTED · CLOSED.** The Authority reviewed RR-D1..RR-D7 and finds the commissioned implementation complete.

### Determinations received

- **Primary:** Registry Resolve **REALISED** — the final accepted-but-unimplemented RegistryHub Phase-1 capability is operationally realised.
- **RR-D1 ACCEPTED · RR-D2 ACCEPTED:** Resolve contract and outcome model accepted — FOUND / NOT_FOUND / AMBIGUOUS with fail-closed handling; the documented Query divergence accepted, with invalid queries treated as explicit contract failures rather than resolution outcomes.
- **RR-D3 ACCEPTED:** `SpineOf()` accepted as the canonical resolution model, including the revision-disclosed traversal (Root → Derived → Current) with Superseded / Retired / Derived / Tombstoned disclosure.
- **RR-D4 ACCEPTED:** Resolution ≠ Discovery accepted both structurally and behaviourally; Discovery Influence remains NOT ESTABLISHED **without qualification**.
- **RR-D5 ACCEPTED:** Equivalent Registry State + Equivalent Identifier = Equivalent Resolution; acceptable variance NONE; Registry Resolve DETERMINISTIC and REPLAYABLE.
- **SP-1..SP-6:** all SATISFIED. **RRV-1..8:** all PASS. **AC-RR-1..7:** all PASS. **RR-G1..G8:** all PASS.
- **Programme determinations RR-PD-1..PD-6:** Registry Resolve REALISED; Registry Resolution DETERMINISTIC; REPLAYABLE; Resolution ≠ Discovery; Discovery Influence NOT ESTABLISHED preserved; Revision Disclosure OPERATIONALLY REALISED through Registry Resolution.
- **Programme determinations RR-PD-7..PD-10** (Authority-recommended additions, accepted on the execution record): Resolution is Identifier Classification of registry truth; Query and Resolve are distinct capability classes; Discovery and Resolve possess independently validated semantics; RegistryHub Phase-1 contains no remaining accepted-but-unimplemented capability.
- **RegistryHub determination:** RegistryHub DEFINED · ACCEPTED · REALISED · ACCEPTED; **RegistryHub Phase-1 COMPLETE** — programme statement entered into record.
- **WS-G backlog update:** Registry Resolve Implementation removed. Remaining backlog of record: P3 Operator Surface Completion; P4 Iceberg Preservation Package; Understanding Tension Derivation Surface; DP-1..DP-6 Documentation Obligations — subject to existing constraints and tranche planning acts.
- **Addendum — Tranche Realignment Confirmation Marker:** consistent with AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-01 and TRANCHE-BOUNDARY-DISPOSITION-01, Trust Fabric, Identity, Authentication, Authorisation, RBAC, Secrets, Keys, Encryption, Federated Trust, Governance Stewardship Realisation and Governance Tension Derivation Surface remain ECOS programme work, reserved for execution under the future tranche structure — PRESERVED · ROUTED · NOT CANCELLED · ECOS PROGRAMME SCOPE RETAINED.

### Record updates executed

- RR-D1..D7 header status lines updated to `EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)`; bodies byte-identical to the execution record.
- `WSG-RR01-ALL_DELIVERABLES.md` regenerated via `chorais/scripts/regen-rr01-aggregate.py`, python byte-verified in order (7/7). **sha256 `27dc76b9728e65c6083c5aecb97ff8f74865e0bcd43c037210c89184f315abb3`, 40,322 bytes** (previous sha `b0db6e66…f86473`, 39,853 bytes; delta = the seven header status lines only).

### Posture

**UNCOMMITTED (G-11/G-12).** AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 is **ACCEPTED · CLOSED**. Programme state of record: RegistryHub Phase-1 **COMPLETE** (RegistryHub DEFINED · ACCEPTED · REALISED · ACCEPTED); Registry Resolve REALISED · DETERMINISTIC · REPLAYABLE; Resolution ≠ Discovery; Discovery Influence NOT ESTABLISHED (preserved without qualification). Remaining WS-G backlog of record: P3 Operator Surface Completion, P4 Iceberg Preservation Package, Understanding Tension Derivation Surface, DP-1..DP-6. WS-S scope (Trust Fabric, Identity, Authentication, Authorisation, RBAC, Secrets, Keys, Encryption, Federated Trust, Governance Stewardship, Governance Tension) is routed to the future tranche structure per the Realignment Confirmation Marker — preserved, not cancelled. The executor awaits the next Authority instrument.

## §46 — AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 execution (2026-12-11)

**Commission:** Operator Surfaces, Service Boundaries and Runtime Exposure Assessment (with Addendum A1: Runtime Exposure Decision Matrix and P3/P5 Classification Framework — binding). Analysis-only: implementation authority withheld; Explicit Non-Goals honoured (no services, APIs, listeners, REST endpoints, RPC contracts or federation created; zero runtime changes made). Status of record: EXECUTED — AWAITING AUTHORITY DISPOSITION.

### Evidence grounding (read-only codebase investigation)

- Runtime of record: single-process Go runtime (NR-1); **zero network listeners** verified across `internal/`, `cmd/`, `sdk/` (no `net.Listen`/`http`/`rpc`).
- CLI inventory: registry (create/update/remove/enumerate/search/query/resolve/validate/reconcile/export/audit/families), pathfinder (discover/traverse/explore/collections/relationships/explain/differential), synthesis (run/compare/explain/refresh/synthesise/condition, incl. `-tension` TI-5A advisory disclosure), synaptic (relate/contradictions/relationship-explain/relationship-trace/supports/corroborates/relationship-impact), operator (trace/verify/inspect/explain) plus topology/address/node/persist/provider/understand/lookup/validate/audit/diagnostics/doctor/status/export/import/fabric/capabilities.
- SDK inventory (Go only; no Python SDK exists): `Session` (Open/Close/Revision/Capabilities/Persist/Dispatch/Query/Discover/ObjectQuery/Status/VerifyRecord/Enumerate/Lookup/Resolve/Trace/VerifyAddress/Inspect/Explain/ExchangeExport/ExchangeImport), `Registry` view (Enumerate/Search/Query/Resolve/ResolveRevision/ResolveLineage/Validate/Reconcile/Export/Audit), package-level `Understand`; CLI↔SDK parity discipline proven (`TestSDKRegistryResolveCLIParity`).
- Exchange plane realised (`registry export`/`import`, SDK ExchangeExport/ExchangeImport) — entered as RM-E, a realised alternative deployment posture.
- `internal/tension` is a pure library consumed by Synaptic derivation and surfaced read-only via `synthesis run -tension` (TI-5A advisory disclosure).

### Deliverables (OSSD-D1..D11, addendum framework applied)

- **D1** Runtime Exposure Analysis — RM-A..RM-E assessed; RM-E (exchange-mediated) discovered and entered; current posture = RM-D minus services.
- **D2** Service Boundary Assessment — all five capabilities Library Only today (correct posture); RegistryHub/Synthesis/Synaptic local services conditional post-WS-S; Pathfinder service rejected for T17 (trust + CF-PFR-2 grounds); Tension permanently never a standalone service.
- **D3** Client Inventory — required consumers today = CLI, Go SDK, automation (all fully served); Chorais served by SDK embedding, not services; no external-application consumer of record.
- **D4** P3/P5 Classification Matrix (primary objective) — all six commission-named surfaces are **P3 realised**; P5 counterparts all Future Work post-WS-S; full realised P3 inventory recorded.
- **D5** Trust Dependency Matrix — no networked surface is better than TR-3; the pre-WS-S realisable set (TR-1/TR-2) is already fully realised; Tension networked exposure doctrine-rejected beyond TR-3; write contracts TR-3 even locally; TR-3 set coincides exactly with the AG-4 gate.
- **D6** Service Contract Catalogue — S-1 Resolve + S-2 Query/Enumerate Justified (post-WS-S, S-1 design-ready via accepted RR-D2); S-3 Discover / S-4 Explain-Trace / S-5 Formulate / S-8 Exchange Premature; S-6 AssessTension **Rejected absolutely** (ADR-0160); S-7 write Justified post-WS-S; S-9 administrative Rejected for T17.
- **D7** Network Runtime Assessment — NR-1 required and sufficient (the certified posture); NR-2 conditional post-WS-S with determinism re-certification; NR-3 not justified by any requirement of record; NR-4 = Exchange plane (realised).
- **D8** Governance/Trust Interaction — P3 creates zero trust dependencies; P5 creates all six (Federation conditional); service realisation would additionally couple to WS-S-routed Governance Stewardship — the in-band governance needs no principal, the service boundary does.
- **D9** Operational Readiness — technically sufficient (replay/determinism/traceability certified per capability) but no justification to realise now; boundary maturity is both the strongest asset and the sharpest premature-exposure risk.
- **D10** Recommended Strategy — RM-D Hybrid phased: Phase 1 P3 completion (tension surfacing consolidation, operator gap closure, SDK parity, P4, DP-1..6) in Tranche 17; Phase 2 post-WS-S service realisation per D6 sequencing. OS-G1..G6 assessable now; OS-G7 is the single trust-bound gate. A service realisation programme **is justified in principle** (AC-OSSD-10 affirmative) with sequencing fixed by trust posture.
- **D11** Decision Matrix (addendum) — DM-1..18 scored consistently across RM-A..E: **RM-D +29 (recommended) · RM-B +28 · RM-A +27 · RM-E +20 · RM-C −16 (rejected)**; service-candidate matrix, trust readiness matrix, and determinations OSSD-D11-A..F (recommended: RM-D phased; rejected: RM-C as primary; P3/P5 membership; never-services: Tension, store/repository layer, administrative contracts; WS-S-blocked: the entire TR-3 set).

### Aggregate

`WSG-OSSD01-ALL_DELIVERABLES.md` regenerated via new `chorais/scripts/regen-ossd01-aggregate.py`, python byte-verified in order (11/11). **sha256 `0e7e1dc22d36e30bda80ba50b897c2b55d4c5cbcc9c4576ec9537a105141075e`, 54,262 bytes.**

### Posture

**UNCOMMITTED (G-11/G-12).** OSSD-01 is EXECUTED — awaiting Authority disposition. Accepted doctrine preserved throughout: no RegistryHub/Pathfinder/Synaptic/Relationship Stewardship/Tension/Registry Resolve/Discovery Influence determination amended; CF-PFR-2 reopening conditions cited as a binding constraint on any Pathfinder service contract; AG-4/WS-S boundary confirmed as the P5 gate. The commission determines: P3 = CLI + SDK operator surfaces (realised, gap-closure remains); P5 = post-WS-S service contracts; Tension permanently excluded from P5; ECOS-F requires NR-1 only for the Tranche 17 remainder. The executor awaits the Authority disposition on AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01.

## §46 — AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01 receipt, ratification of the three transition instruments, F:17 preservation execution and INDEX 411–450 gap reconciliation (2026-12-11)

### Ratification received

- **AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01** received verbatim and filed at `.fugue/history/ECOS-ecosystem-expansion/AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01.md` — **RATIFIED · IN FORCE**.
- Ratified of record: **AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-01** · **AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-CLARIFICATION-01** · **AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01**. All three status lines updated to `RATIFIED (AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01, 2026-12-11) — was PROPOSED FOR AUTHORITY RATIFICATION` (lifecycle update; bodies unchanged — no historical rewrite).
- **Supersession determination (SD-1..SD-3):** "WS-S execution transfers into ECOS-I" superseded; authoritative interpretation = WS-S remains ECOS-F scope, routed to **ECOS-F:18** (PRESERVED · ROUTED · NOT CANCELLED · OWNERSHIP RETAINED); CLARIFICATION-01 authoritative wherever REALIGNMENT-01 and CLARIFICATION-01 conflict.
- **Programme doctrine entered:** "ECOS-F completes the trust model. ECOS-I consumes and extends the trust model."
- **Ratified tranche planning model:** ECOS-F Knowledge Runtime (Lattice) · ECOS-G Content Providers (Chorais) · ECOS-H Data & Flow (Chorais) · ECOS-I Cross-System Trust Expansion (Chorais + completed ECOS-F trust outputs) · ECOS-J Plugin Formalisation (Chorais + Canonical Documentation). Old→new mapping table recorded at tranche-map `:17-realignment-ratification-01` — **precondition P-3 DISCHARGED**; no historical record renumbered, rewritten or migrated.

### Preservation execution (G-11/G-12 override for this authorised action only)

Under the ratified PRESERVATION-AND-TRANSITION-01 §Authorised Outputs (Preservation Commit Execution · Annotated Tag Execution · Commit SHA Recording · Baseline Recording):

- **Chorais (governance estate):** preservation commit of the accepted F:17 records — `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/**` (WS-G/Tension/RegistryResolve/CF-PFR-2 corpus incl. session-log), programme-level AUTHORITY instruments (REALIGNMENT-01 · CLARIFICATION-01 · PRESERVATION-AND-TRANSITION-01 · RATIFICATION-01), `.fugue/state/ecos/**` (tranche-state consolidation), `.fugue/programmes/INDEX.md` (refresh-453), `.fugue/future/**` (ED-34 + register updates), `docs/adr/ADR-0160-tension-primitive.md` + `docs/adr/README.md`.
- **Lattice (runtime estate):** preservation commit of the accepted F:17 realisation — `internal/tension` · `internal/synthesis` · `internal/synaptic` · `internal/pathfinder` · `internal/dereference` · `internal/registry/resolve.go` + `resolve_test.go` · `internal/generation/*` · `cmd/lattice/*` · `sdk/` · `Makefile` · `tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/`.
- **Annotated tag `ecos-f17-foundation-preservation-baseline`** executed on both repositories.
- **Disclosed exclusions** (per act §Explicit Exclusions): scratch scripts (`scripts-*` lattice; `scripts/regen-*.py` chorais) · workspace PNGs · `.playwright-mcp/` · `website/.nojekyll` · `.fugue/work/tranche-candidates/` · `design-concerns/**` (F:16 preservation precedent) · `audit/` state-of-play working report.
- **Commit SHA recording:** both commit SHAs + tag recorded post-commit in the preservation act §Preservation Execution Record.

### INDEX refresh gap reconciliation

- **INDEX entries 411–450 reconciled** as directed by RATIFICATION-01 §Reconciliation Requirement: the 411–450 write-point range was consumed by ECOS-F:16-era registry maintenance recorded in the tranche-map (`:16-preservation-01` cites REGISTRY REFRESH 449; `:16-preservation-02` cites REGISTRY REFRESH 450), with the refresh-450 active-tranche row preserved verbatim at `ECOS-F/state/registry-ecos-row-refresh-450-preservation.md` and F:16 session-log/DECOR/closure-package record continuity. No accepted programme record is missing; no historical refresh entry back-filled or rewritten. The gap is closed as a log-keeping condition via INDEX refresh-453. **Tranche state consolidation** executed in the same cycle (`.fugue/state/ecos/**` committed; tranche-map `:17-realignment-ratification-01` appended).

### Preconditions for ECOS-G opening

- **P-1 Tranche Preservation — DISCHARGED** (this preservation execution).
- **P-3 Old→New Traceability Mapping — DISCHARGED** (tranche-map `:17-realignment-ratification-01`).
- **P-2 BC-5 Disposition — OUTSTANDING** (Authority decision required before provider-onboarding implementation begins).

### Posture

**ECOS-F:17 PRESERVED BASELINE ESTABLISHED** (both repositories, tag `ecos-f17-foundation-preservation-baseline`). F:17 remains OPEN · ACTIVE with backlog P3 Operator Surface Completion · P4 Iceberg Preservation Package · Understanding Tension Derivation Surface · DP-1..DP-6. WS-S PRESERVED · ROUTED TO ECOS-F:18 · ECOS-F OWNERSHIP RETAINED. Successor structure ECOS-G/H/I/J RATIFIED · NOT OPENED; ECOS-G opening blocked only on the P-2 BC-5 disposition ruling and the formal opening act. The executor does not self-ACT on ECOS-G opening — **STOP — next execution items remain Authority-directed.** Source: AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01; tranche-map `:17-realignment-ratification-01`; INDEX refresh-453.

## §47 — AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 REANALYSIS execution (2026-12-11)

**Commission:** Authority Position — OSSD-01 Reanalysis Request (Cross-Runtime Integration, Trust Entry Points and Service Boundary Reconsideration) with binding Addendum (Dual-Layer Runtime Exposure, Cross-Runtime Integration and Deferred Trust Hardened — CRI-1..6, Q-1..Q-6, RM-F, Doorway Principle, Risk A/B, OSSD-RA-1..5, Outcome A..D space). Analysis-only; Explicit Non-Request honoured (no trust/governance/authn/authz bypass, no AG-4 removal); zero runtime changes; zero OSSD-01 deliverable bodies modified. Status of record: EXECUTED — AWAITING AUTHORITY DISPOSITION.

### Evidence grounding (read-only verification)

- **OSSD-D3-B verified unsound:** the claim "Chorais integration is served by Go SDK embedding" cannot hold — `sdk/` is pure Go; repository-wide verification shows **zero cgo** (no `import "C"`, no `//export`) and no Python SDK/binding exists. A Python runtime cannot embed a Go library. The Authority's "Current Runtime Consumers lens" hypothesis is thereby converted into a verified finding.
- **Realised cross-runtime channels confirmed:** exchange plane (YAML manifests + records, `registry export`/`import`, SDK `ExchangeExport`/`ExchangeImport`, manifest-verified) is Python-consumable today — elevated from "deployment posture" to the sanctioned cross-runtime channel of record; CLI subprocess viable but convention-grade; FFI permanently rejected (would dissolve the ratified independent-runtime structure).
- **Dual-runtime doctrine is ratified record:** RATIFICATION-01 tranche map (ECOS-F Knowledge Runtime/Lattice · ECOS-G/H/I/J Chorais-oriented) grounds cross-runtime integration as scheduled programme structure, not speculation.
- **Disclosed defect (OSSD-D11 §2):** published totals RM-A +27 / RM-C −16 / RM-D +29 / RM-E +20 do not reproduce from the published cells under the published scale (SF=+2/F=+1/N=0/U=−1/SU=−2); recomputed RM-A +23 · RM-B +28 (✓) · RM-C −10 · RM-D +24 · RM-E +15. RM-B now numerically leads; **no qualitative determination changes** (RM-B insufficient alone — DM-9 + corrected DM-17 basis; RM-C still only negative model). Disclosed per evidence discipline; correction Authority-directed, not self-executed.

### Deliverables (OSSD-RA-D1..D6)

- **D1** Reanalysis Scope/Method/Review — two material findings (D3-B unsound; D11 §2 arithmetic defect) with corrected totals table; surviving-conclusions inventory (D4/D5/D7/D8/D10, AG-4 all stand).
- **D2** Cross-Runtime Integration Analysis (primary concern) — verified zero coupling both directions; channel matrix C-1 exchange (REALISED, sanctioned) · C-2 CLI subprocess (realised, convention) · C-3 FFI (REJECTED permanently) · C-4 Layer-2 service (FUTURE, AG-4-gated); **WBR-1..3** wire-boundary requirements for cross-language contracts (wire-stable serialisation, cross-language replay identity, failure transparency) — doctrine-strengthening (SP-4/SP-5/replay extend naturally).
- **D3** RM-F Assessment — scored DM-1..18 at **+24** (= corrected RM-D): RM-F is not a competing posture but **RM-D's structuring discipline** (Layer 1 = realised legs + exchange channel; Layer 2 = designed-not-listening). Adoption of record: "RM-D phased, structured as RM-F dual-layer." No P3/P5 reclassification.
- **D4** Doorway Analysis — **Refined Option B adopted**: design doors now (P5-D, versioned design artefacts), hang doors at WS-S entry, install locks during WS-S, **doors default-locked** throughout. Raw Option B (permissive stubs) rejected; Option C-as-sole rejected. Q-1..Q-6 and CRI-1..CRI-6 all answered YES in designed (non-realised) form; AG-4 preserved (gates realisation, not design — RR-D2 precedent).
- **D5** Trust Interface Assessment — stub taxonomy adjudicated: **Permissive REJECTED · Pass-Through REJECTED · No-Op admissible only as no-op-DENY · Stub admissible only as fail-closed reference default.** Governing rule: every seam shipped before WS-S must fail closed, or must not exist. Seam set TS-1..TS-4 (Principal · Authentication · Authorization · Audit); **federation and identity-provider interfaces deliberately excluded from WS-G** (WS-S-owned). SP-5 strengthened; C-3/C-4/ADR-0160/CF-PFR-2/C-4 LRV all preserved.
- **D6** Retrofit Risk and Determinations — Risk B evidenced by three record instances (RBE-1 D3-B assumption itself; RBE-2 ratified ECOS-G/H/I schedule; RBE-3 existing design anchors); Risk A mitigated to versioned contract-freeze residual. **OSSD-RA-1 NO (realisation deferral stands) · RA-2 YES (P5-D layer) · RA-3 NO-as-posed (fail-closed variant admissible) · RA-4 YES-conditional · RA-5 YES-verified.** Outcome of record: **A partially adopted · B adopted (design) · C adopted (restricted, fail-closed only) · D not adopted.** Composite answer: the viable architecture EXISTS — WS-G designs contracts/transport-definitions/fail-closed seams; WS-S implements enforcement behind them; nothing listens in between. Suggested next commission recorded (SERVICE-CONTRACT-DESIGN-01 shape) — not self-executed.

### Aggregate

`WSG-OSSDRA01-ALL_DELIVERABLES.md` regenerated via new `chorais/scripts/regen-ossdra01-aggregate.py`, python byte-verified in order (6/6). **sha256 `7d7f8466c63cba5b0221e8ebc878f2d27ba082cbaca6ee0881cc77b422cc40a6`, 49,437 bytes.**

### Posture

**UNCOMMITTED (G-11/G-12).** The OSSD-01 reanalysis is EXECUTED — awaiting Authority disposition. All OSSD-01 trust and boundary findings stand; OSSD-D3-B is corrected on the record of this reanalysis (bodies untouched); the OSSD-D11 §2 arithmetic defect is disclosed for Authority-directed correction at disposition. The executor awaits the disposition on the reanalysis (and any direction regarding the D11 totals correction), with the P5-D service-contract-design commission identified as the candidate next instrument if Outcome B/C are accepted.

## §48 — AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01 receipt (2026-12-11)

**Disposition received:** OSSD-01 + documented reanalysis **ACCEPTED · CLOSED**. Determinations accepted of record: Outcome A partially · **Outcome B ACCEPTED** (contracts may be designed before WS-S) · **Outcome C ACCEPTED, fail-closed form only** · Outcome D NOT adopted (no P3/P5 reclassification). RM-D accepted as programme runtime posture with **RM-F as its structuring discipline** (Layer 1 = CLI/SDK/Exchange Plane; Layer 2 = Service Contracts/Transport Definitions/Trust Seams). Cross-runtime: Chorais↔Lattice first-order; **Go SDK embedding rejected as invalid** for Chorais; **Exchange Plane = current sanctioned channel of record**; wire-grade contract design = future strategy. **P5-D / P5-R distinction established.** Trust seams TS-1..TS-4 accepted as the complete inventory; fail-closed reference implementations admissible (RejectAllAuthenticator, DenyAllAuthorizer); permissive and pass-through stubs rejected without exception; **programme guidance entered: "A trust seam that cannot fail closed shall not exist."** AG-4 fully preserved — no listeners/sockets/network services/transport instantiation/trust enforcement authorised pre-WS-S. OSSD-PD-1..PD-7 entered into programme record. AC-OSSD-1..11 all PASS.

### Record updates executed

- OSSD-D1..D11 and OSSD-RA-D1..D6 header status lines updated to `EXECUTED — COMPLETE · ACCEPTED (…-DESIGNANALYSIS-01-DISPOSITION-01)` (17/17); bodies byte-identical to the execution record.
- **OSSD-D11 §2 arithmetic disclosure:** the disposition passed AC-OSSD-11 without issuing a correction direction for the published totals. Bodies remain byte-identical per precedent (no self-executed corrections); the corrected totals (RM-A +23 · RM-B +28 · RM-C −10 · RM-D +24 · RM-E +15) stand as recorded in OSSD-RA-D1 §5, which the disposition accepted in full. No further action required; disclosure remains on the record.
- `WSG-OSSD01-ALL_DELIVERABLES.md` regenerated via `regen-ossd01-aggregate.py` (11/11 byte-verified). **sha256 `40e68e45d34bd66ebe22a75ee1302036ebfbcba5454479926bad9e1c37ca68fe`, 55,109 bytes** (prior `0e7e1dc2…075e`, 54,262 bytes; delta = 11 header status lines only).
- `WSG-OSSDRA01-ALL_DELIVERABLES.md` regenerated via `regen-ossdra01-aggregate.py` (6/6 byte-verified). **sha256 `ee62a3ec07d8cea6a95e6494ca777146351b19aa6cfcf16a5bb1c0bf64ed79e3`, 49,899 bytes** (prior `7d7f8466…40a6`, 49,437 bytes; delta = 6 header status lines only).

### Posture

**UNCOMMITTED (G-11/G-12).** OSSD-01 (+ reanalysis) COMPLETE · ACCEPTED · CLOSED. The programme runtime architecture of record is RM-D structured as RM-F dual-layer; the exchange plane is the sanctioned cross-runtime channel; doors may be designed, locks remain WS-S property. Next authorised activity per the disposition: **AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01** (P5-D — wire contracts, transport definitions, trust seams; Resolve/Query/Enumerate + Explain/Trace families) — commissioned APPROVED FOR EXECUTION with binding Addendum A1 in the same transmission. Executor proceeding to execution.

---

## §49 — AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 — Execution Record

**Commission:** AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) — P5-D Wire Contract, Transport Boundary and Trust Seam Design.
**Posture at record:** EXECUTED — AWAITING AUTHORITY DISPOSITION.

### Evidence grounding

Design grounded in accepted, realised material only — no new semantics invented:

- **RR-D2 Resolution Contract** (accepted, AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01): ResolveResult field set; FOUND/NOT_FOUND/AMBIGUOUS verdicts with INVALID as typed ET-1 refusal (`F14-1-RESOLVE-IDENTIFIER`); register_revision disclosed on every verdict (SP-4); Query divergence (absent ref = explicit ET-2 refusal, never success-shaped; invalid query = contract failure); `F14-1-CLASS` / `F14-1-SCOPE` / `F14-1-FAMILY` error namespace.
- **Realised SDK read plane** (`lattice/sdk/registry.go`): RecordRef; RegistryListing{RegisterRevision, RegistryMode, Entries{Ref, Retired, RetiredBy, TombstoneFor}}; RegistryQueryResult{Ref, State, Tip, RetiredBy, TombstoneFor, Document} with current-truth rule; undeclared-class refusal; empty listing as legitimate success.
- **Realised Synaptic diagnostics**: Explain(st,id) → gen.Relationship (full provenance+lineage disclosure); TraceResult{Subject, Steps[]{Kind, Ref, Detail}, Missing[]} with step kinds relationship/decision/assertion/candidate/evidence/source; Missing disclosed explicitly, never fabricated.
- **Accepted dispositions binding on design**: OSSD-PD-1..PD-7 (CLI+SDK surfaces of record; Exchange Plane sanctioned channel; wire-boundary contract design; seams definable pre-implementation and fail-closed by default; P5-D precedes P5-R; P5-R AG-4/WS-S gated); RR-PD-4/PD-5 (Resolution ≠ Discovery; Discovery Influence NOT ESTABLISHED preserved); CF-PFR-2 closure conditions FR-1..FR-4; ADR-0160 (Tension advisory-only; AssessTension rejected absolutely).

### Deliverables written (10/10)

- **SCD-D1 Service Contract Strategy** — P5-D frame; authority boundaries honoured (NG-1..6); CF-1 Registry Read + CF-2 Diagnostic designed now; Discover/Formulate/write-family/Exchange-over-network deferred with named gates; AssessTension/administrative/store-layer rejected; SCP-1..4 + TSP-1..5 applied; 8-category evaluation methodology.
- **SCD-D2 Registry Read Contract Family** — Resolve/Query/Enumerate wire payloads projected verbatim from RR-D2 + SDK read plane; INVALID carried as typed `F14-1-*` refusal, not resolution outcome; Query divergence documented at wire; family matrix 8/8 Satisfied, Trust Independent (TR-1).
- **SCD-D3 Diagnostic Contract Family** — Explain/Trace wire payloads from realised Synaptic surfaces; `missing` array structurally mandatory (never omissible); step-kind enumeration closed at v1; matrix 8/8 Satisfied, Trust Independent.
- **SCD-D4 Wire Serialisation Specification** — **Typed Envelope** (fixed order: `scd-version`=1 · `contract` · `payload` · `digest`=sha256-hex over canonical payload bytes) + **canonical JSON profile** (UTF-8, lexicographic keys, no insignificant whitespace, minimal escaping, JCS-derived) + **hard rule: no floating-point in any wire payload** (eliminates the JCS number pitfall; Go struct-order + sorted keys and Python `sort_keys=True, separators=(",",":"), ensure_ascii=False` are byte-identical by construction). YAML rejected for wire (retained for Exchange Plane file carriage); Binary rejected for v1. Typed-refusal error model (`F14-1-*` closed namespace); golden-fixture concept defined.
- **SCD-D5 Cross-Language Replay Model** — three-level identity (logical → payload → digest); digest pivot lets Python verify Go artefacts without reimplementing semantics; verification over **files/pipes only (no sockets — AG-4)**; acceptable variance NONE; **SCT-1..10 battery** formalised as replay/validation model and future regression assets (WS-S converts expectations from deny-all to deny-per-policy inside a fixed harness); NR-2 determinism re-certification flagged for realisation.
- **SCD-D6 Trust Seam Specification** — TS-1 PrincipalContext/PrincipalResolver (no principal synthesis; empty PrincipalID = fail state); TS-2 Authenticator + **RejectAllAuthenticator**; TS-3 Authorizer + **DenyAllAuthorizer** (unknown ops/resources deny); TS-4 AuditSink (empty sink; nothing emits in WS-G). Go interface listings are **spec text only — no code committed**; placement deferred (OSSD-RA-D5-C); federation/identity-provider/RBAC interfaces deliberately excluded (WS-S-owned); permissive/pass-through postures structurally excluded.
- **SCD-D7 Versioning and Compatibility Rules** — envelope strict (unknown fields reject — fail-closed framing); two version axes (envelope vs contract); additive-only within major; removal/renaming/retyping/new enum value = major bump; error namespace closed at v1 with fail-closed treatment of unknown codes; SP-4 revision disclosure non-removable within major; captured artefacts replay byte-exactly forever; no silent deprecation.
- **SCD-D8 Chorais Integration Assessment** — Python as first-class consumer: stdlib-only digest verification, language-neutral payload types, explicit failure space, machine-checkable `missing`; zero Go-SDK bias (D8 §4 neutrality table); no Python bindings/transport/trust surface in WS-G (P5-R work, same gates as all consumers); Exchange Plane↔wire transition is a carriage change, not a verification-model change.
- **SCD-D9 Implementation Readiness Assessment** — **zero-implementation verified: the Lattice repository was not touched** (no listener/endpoint/service could exist — absence of code is the strongest evidence of absence of runtime exposure; AG-4 compliance by construction); component readiness table (all P5-D components complete; every gap is a deliberate gate); AC-SCD-1..12 preliminary self-check 12/12; forward gate inventory for P5-R (trust fabric discharging AG-4; providers replacing RejectAll; enforcement replacing DenyAll; audit replacing empty sink; transport instantiation; NR-2 re-certification; SCT battery green).
- **SCD-D10 Service Realisation Recommendation** — **sequencing: First = Registry Read (S-1/S-2), Second = Diagnostic (TR-1); Deferred = Discover (CF-PFR-2 FR-1..4), Formulate (S-5), write family (governance/WS-S), Exchange-over-network (WS-S); Rejected = AssessTension (ADR-0160 absolute), administrative, store-layer.** **Recommendation (AC-SCD-12): P5-R READY (contract-side complete)** — explicitly conditional: realisation must not commence until WS-S discharges AG-4 and the seven forward gates in §3. Doctrine preservation statement included.

### Aggregate

`WSG-SCD01-ALL_DELIVERABLES.md` regenerated via new `scripts/regen-scd01-aggregate.py` (10/10 byte-verified in order). **sha256 `f433cbdf5769d1d528c65b96abdcaaceb31cb4cbf78c2d4c21e2b93a42a95267`, 58,264 bytes.**

### Posture

**UNCOMMITTED (G-11/G-12).** No Lattice code written, moved or deleted; no listener, endpoint, service, transport or trust implementation exists (AC-SCD-9 trivially and permanently preserved). AG-4, WS-S ownership, governance routing, CF-PFR-2 and ADR-0160 preserved without exception. Awaiting Authority disposition of SCD-D1..D10; on receipt, header status lines only, then aggregate regen and receipt record. Candidate next activity after disposition: remaining Tranche-17 WS-G backlog (P3 Operator Surface Completion, P4 Iceberg Preservation, Understanding Tension Derivation Surface, DP-1..DP-6); **SERVICE-CONTRACT-REALISATION-01 remains blocked until WS-S trust fabric exists**.

---

## §50 — AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01 — Receipt Record

**Disposition received:** AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01 — Status: ACCEPTED · CLOSED.

### Disposition determinations received

- **Primary:** P5-D Service Contract Design COMPLETE. Service Realisation Readiness now constrained by Trust, Governance and Transport Realisation — no longer by Contract Design. No further contract-analysis commissions.
- **CF-1 Registry Read Family** (Resolve/Query/Enumerate): APPROVED · DESIGN COMPLETE — inherits Determinism, Replayability, Revision Disclosure, Fail-Closed Behaviour from RegistryHub doctrine and Registry Resolve realisation.
- **CF-2 Diagnostic Disclosure Family** (Explain/Trace): APPROVED · DESIGN COMPLETE — particular approval of Mandatory Missing Disclosure, Closed Step Enumeration, Provenance Completeness.
- **Formulate:** REMAINS DEFERRED (FD-1..FD-4) — Deferred · Owned by Future Contract Design · Not Rejected; Authority expectation Post-WS-S · Post-Trust Fabric · Pre-Service Realisation; future commissions to record where Formulate enters the roadmap.
- **Cross-runtime:** Chorais↔Lattice integration FIRST-CLASS PROGRAMME CONCERN; WBR-1..WBR-3 binding design doctrine.
- **Trust seams:** TS-1..TS-4 complete inventory of record; RejectAllAuthenticator/DenyAllAuthorizer the only acceptable pre-WS-S defaults; permissive/pass-through forms rejected under all circumstances; "a trust seam that cannot fail closed shall not exist" entered as permanent programme guidance.
- **Mesh/Federation:** Mesh Semantics, Federation Semantics, Node Topology recorded as Post-WS-G Concerns; family-aware addressability (`lattice://node/identifier`, `chorais://node/identifier`) PRESERVED · UNDEFINED · NOT AUTHORISED FOR IMPLEMENTATION; transitional principle Contracts → Trust → Services → Mesh; ECOS-I to define mesh/federation/distributed registry after trust completion, Lattice as reference model, Chorais refining/extending; **SCD-PD-9 addendum received** (mesh and distributed-registry deferral; reserved commission AUTHORITY-ECOS-I-MESH-ARCHITECTURE-DESIGN-01).
- **Acceptance:** AC-SCD-1..12 all PASS. Programme determinations SCD-PD-1..PD-8 (+ PD-9 addendum) entered into record. SCD-PD-6: P5-R READY · AG-4 GATED.
- **Next authorised activity:** AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01, scoped to **P3 Operator Surface Completion only**; P5-R remains blocked until WS-S discharges AG-4.

### Receipt actions executed

- SCD-D1..D10 header status lines updated 10/10 to `EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)`; bodies byte-identical to the execution record.
- `WSG-SCD01-ALL_DELIVERABLES.md` regenerated via `regen-scd01-aggregate.py` (10/10 byte-verified in order). **sha256 `04fdbce2fb491b79e20050a337225a82b904632c8a1b1332903b749626e074c3`, 58,854 bytes** (prior `f433cbdf…95267`, 58,264 bytes; delta = 590 bytes, header status lines only).

### Posture

**UNCOMMITTED (G-11/G-12).** SCD-01 (+ A1) COMPLETE · ACCEPTED · CLOSED. Programme record now holds: P5-D complete; CF-1/CF-2 design-approved; WBR-1..3 binding; TS-1..4 defined fail-closed; Formulate deferred-not-rejected; mesh/federation/addressability preserved for ECOS-I; transitional sequence Contracts → Trust → Services → Mesh. Next authorised activity: **AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 — P3 Operator Surface Completion only**, per the disposition. Executor standing by for commission or further Authority instruction.

---

## §51 — ECOS-F Workstream Charter Addendum: WS-I Proof of Integration — Receipt Record

**Instrument received:** ECOS-F Workstream Charter Addendum — WS-I Proof of Integration. Status as presented: **Proposed Charter of Record** (Programme: ECOS-F; Tranche: ECOS-F:18, Post WS-S Commencement). Recorded as received; ratification remains an Authority act.

### Charter content of record

- **Positioning:** WS-G Proof Of Usability → WS-S Proof Of Trust → WS-I Proof Of Integration. WS-I defines cooperation between trusted runtimes; consumes WS-G capabilities (RegistryHub, Pathfinder, Synthesis, Synaptic, Tension, Registry Resolve, Service Contracts) and WS-S capabilities (Trust Fabric, Identity, Authentication, Authorisation, RBAC, Governance Stewardship, Federated Trust); creates neither.
- **Scope owned:** Distributed Registry, Registry Federation, Cross-Node Resolution, Mesh Addressing, Node Discovery, Cross-System Calls/Replay/Verification/Provenance, Mesh Routing, Mesh Governance Consumption. Explicit non-scope: knowledge, relationships, understanding, tension, trust fabric, authentication, authorisation, governance realisation (consumed, not created).
- **Foundational principle:** Single Runtime → Trusted Runtime → Integrated Runtime (not directly to Distributed Runtime).
- **Registry Philosophy:** Lattice establishes the first authoritative model of Distributed Registry, Cross-Node Resolution, Registry Federation. **Reference Model Principle:** Lattice = reference implementation. **Chorais Validation Principle:** Chorais = first validation runtime. **Uplift Principle:** Lattice → Chorais Validation → Lattice Refinement cycle; "Design in Lattice. Validate in Chorais. Refine in both. Preserve one coherent ECOS integration model."
- **Contract/Trust consumption:** WS-I consumes P5-D service contracts and WS-S trust doctrine without redefining Resolve/Query/Enumerate/Explain/Trace semantics or trust doctrine.
- **Addressability:** requirements stated (Runtime Family, Node Identity, Resolution, Replay, Verification, Federation); `lattice://…` / `chorais://…` examples illustrative only; no syntax approved.
- **Expected commission series (ECOS-F:18):** DISTRIBUTED-REGISTRY-DESIGN-01 · MESH-ARCHITECTURE-DESIGN-01 · ADDRESSABILITY-DESIGN-01 · CROSS-SYSTEM-CALLS-DESIGN-01.

### Consistency with existing programme records (confirmed)

- Consumes WS-G P5-D outputs (SCD-PD-1..PD-6: CF-1/CF-2 design-approved; WBR-1..3 binding) without redefinition — consistent.
- Addressability posture matches SCD-PD-9 (PRESERVED · UNDEFINED · NOT AUTHORISED) — consistent; charter likewise approves no syntax.
- Lattice reference-model / Chorais validation cycle consistent with OSSD cross-runtime determinations and SCD-D8.
- Foundational sequence (single → trusted → integrated) consistent with SCD disposition transitional principle's first three stages (Contracts → Trust → Services).

### Divergence surfaced to Authority (recorded, not resolved by executor)

**Mesh architecture ownership naming.** SCD-01-DISPOSITION-01 (+ SCD-PD-9 addendum) reserved `AUTHORITY-ECOS-I-MESH-ARCHITECTURE-DESIGN-01` under the **ECOS-I** programme, with the transitional principle stating ECOS-F completes Contracts/Trust/Services for a single-node model and "only then shall ECOS-I define Mesh". The WS-I charter establishes mesh architecture design under **ECOS-F:18 WS-I** via `AUTHORITY-ECOS-F-18-WS-I-MESH-ARCHITECTURE-DESIGN-01`. Sequencing is compatible (post WS-S commencement), but the owning programme and commission identifier differ between the two instruments. Reconciliation (supersession of the ECOS-I reservation, renaming, or continuity mapping) requires an explicit Authority act. Executor holds both records as written until directed.

**Charter status.** Instrument is presented as "Proposed Charter of Record"; executor records it as received-pending-ratification and takes no WS-I action (no WS-I commissions are yet APPROVED FOR EXECUTION, and WS-I work is post-WS-S-commencement by the charter's own positioning).

### Posture

**UNCOMMITTED (G-11/G-12).** No repository changes; no WS-I work initiated. Active authorised activity remains **AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 (P3 Operator Surface Completion only)**. WS-I charter recorded; standing by for ratification, divergence direction, or the next Tranche-17 commission.

---

## §52 — AUTHORITY-ECOS-F-18-WS-I-CHARTER-CLARIFICATION-01 — Receipt Record

**Instrument received:** AUTHORITY-ECOS-F-18-WS-I-CHARTER-CLARIFICATION-01 — WS-I Ownership, Mesh Scope and Future Programme Boundary Clarification. Status as presented: **PROPOSED FOR AUTHORITY RATIFICATION**. Recorded as received.

### Clarification content of record

- **ECOS-I remains Identity & Trust Expansion** (Cross-System Trust Consumption, Provider Identity Alignment, Federated Trust Consumption) for Chorais and future runtime families. Nothing in the WS-I charter supersedes or amends ECOS-I scope.
- **WS-I is an ECOS-F workstream** whose purpose is a **stable proof-of-concept** Distributed Registry / Mesh / Cross-System Call / Addressability / Integration model sufficient for **Lattice↔Chorais interoperation** — not the final ECOS-wide mesh.
- **Lattice-First Principle:** first implementation and validation target is the Lattice Runtime, not a runtime-neutral specification; deliverables are Reference Mesh / Distributed Registry / Cross-System Call / Addressability Semantics, Lattice first.
- **Chorais = Primary Validation Runtime** (Consume · Stress · Validate · Challenge). **Uplift cycle:** Lattice initial design → Chorais validation → Lattice refinement → One Proven Integration Model.
- **WS-I does not own:** final ECOS mesh specification, ECOS-wide federation model, cross-vendor routing, provider identity model, global interoperability standard. **Mesh standardisation / federated governance / ECOS-wide taxonomy / distributed-registry generalisation** expected in a future **RC Programme** following foundational runtime work.
- **P5-D ↔ WS-I layering:** P5-D provides Contracts/Transport Definitions/Trust Seams; WS-I provides Routing/Registry Federation/Addressability/Cross-System Cooperation. Complementary; neither supersedes the other.
- **Addressability:** `lattice://node/identifier` / `chorais://node/identifier` concepts recognised; **No Syntax · No Scheme · No Registry URI Standard** approved; preserved only.
- **Programme rule entered into record:** "WS-I establishes the first operational proof-of-concept mesh and distributed-registry model inside Lattice and validates it through Chorais. Future mesh standardisation, federation and broader multi-runtime generalisation remain outside WS-I scope and are expected to be addressed in later programme phases."
- **WS-I ↔ ECOS-I relationship:** WS-I produces the Reference Integration Model → ECOS-I consumes, extends and generalises.

### Divergence resolution status (vs §51 surfaced item)

The §51 divergence (mesh ownership: SCD-PD-9 reserved `AUTHORITY-ECOS-I-MESH-ARCHITECTURE-DESIGN-01` under ECOS-I vs `AUTHORITY-ECOS-F-18-WS-I-MESH-ARCHITECTURE-DESIGN-01` under ECOS-F:18) is **resolved in intent** by this clarification:

- ECOS-I is re-affirmed as Identity & Trust Expansion — **not** a mesh-defining programme.
- WS-I (ECOS-F:18) owns the first operational mesh/distributed-registry **reference model**.
- Mesh **standardisation** moves to a future **RC Programme**, beyond both.

**Residual item held for Authority direction:** the SCD-01-DISPOSITION-01 (+ SCD-PD-9) reservation of the commission name `AUTHORITY-ECOS-I-MESH-ARCHITECTURE-DESIGN-01` is not explicitly retired or renamed by this clarification. Executor holds both records as written; a supersession/renaming act (or confirmation that the reservation is absorbed by the WS-I charter series + future RC Programme) remains open. No executor reconciliation performed.

### Consistency confirmed

- Lattice-first / Chorais-validation / uplift cycle: consistent with the WS-I charter, OSSD cross-runtime determinations and SCD-D8.
- P5-D ↔ WS-I complementary layering: consistent with SCD-PD-1..PD-6 (P5-D complete, contracts binding, semantics not redefined by consumers).
- Addressability posture: consistent with SCD-PD-9 and the WS-I charter (preserved, undefined, not authorised).
- Foundational sequence (single → trusted → integrated) and post-WS-S-commencement positioning: unchanged.

### Posture

**UNCOMMITTED (G-11/G-12).** No repository changes; no WS-I work initiated (charter + clarification both pending Authority ratification; WS-I is post-WS-S-commencement by its own positioning). Active authorised activity remains **AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 (P3 Operator Surface Completion only)**. Standing by for ratification, the residual reservation direction, or the next Tranche-17 commission.

---

## §53 — Mesh Commission Reservation Resolution — Authority Direction Record

**Direction received:** Resolve the SCD-01 mesh reservation to the WS-I charter series, with mesh standardisation reserved to the RC Programme.

### Resolution entered into record

- The commission reservation `AUTHORITY-ECOS-I-MESH-ARCHITECTURE-DESIGN-01` (created by AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01 + SCD-PD-9 addendum) is **superseded**: mesh architecture design is owned by the WS-I charter series commission **`AUTHORITY-ECOS-F-18-WS-I-MESH-ARCHITECTURE-DESIGN-01`** (ECOS-F:18, WS-I Proof of Integration) — the identifier as named in the WS-I charter; the Authority's shorthand "ECOS-F-WS-I-MESH-ARCHITECTURE-DESIGN-01" is recorded as referring to this charter-series commission.
- **Mesh standardisation, federated mesh governance, ECOS-wide mesh taxonomy and distributed-registry generalisation** are reserved to the future **RC Programme**, per AUTHORITY-ECOS-F-18-WS-I-CHARTER-CLARIFICATION-01.
- ECOS-I remains **Identity & Trust Expansion** for Chorais and future runtime families; it holds no mesh-defining commission and consumes/extends/generalises the WS-I reference integration model.

### Effect

- The §51 divergence and §52 residual item are **closed**. Programme record is now unambiguous: mesh model ownership = WS-I (ECOS-F:18); mesh standardisation = RC Programme; ECOS-I = identity/trust expansion.
- No SCD deliverable bodies are affected (the reservation was carried in Authority dispositions and session-log records, not in SCD-D1..D10); no file or repository changes required.

### Posture

**UNCOMMITTED (G-11/G-12).** Active authorised activity remains **AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 (P3 Operator Surface Completion only)**. WS-I charter and clarification remain recorded pending Authority ratification. Standing by.

---

## §54 — WS-I Charter Ratification + P3 Commission Authorisation — Receipt Record

**Instrument 1 — AUTHORITY-ECOS-F-18-WS-I-CHARTER-RATIFICATION-01** (Status: RATIFIED · IN FORCE):
- WS-I Charter + AUTHORITY-ECOS-F-18-WS-I-CHARTER-CLARIFICATION-01 both RATIFIED. Programme rule in permanent record: "WS-I establishes the first proven integration model. Chorais validates that model. RC standardises that model."
- Ownership triangle of record: WS-G = capability/runtime/contracts; WS-S = trust/identity/authn/authz/governance stewardship; WS-I = integration/distributed registry/federation/mesh routing/cross-system calls/replay/verification. ECOS-I remains Identity & Trust Expansion — unchanged.
- Mesh ownership: `AUTHORITY-ECOS-I-MESH-ARCHITECTURE-DESIGN-01` supersession **confirmed by ratification** (§53 direction now ratified lineage): `AUTHORITY-ECOS-F-18-WS-I-MESH-ARCHITECTURE-DESIGN-01` is the authoritative commission lineage.
- Uplift cycle (Lattice design → Chorais validation → Lattice refinement) ratified as governing integration cycle. RC Programme reserved: mesh standardisation, ECOS-wide federation, cross-runtime taxonomy, distributed-registry generalisation, cross-system mesh governance — after WS-I completion.
- Addressability: `lattice://node/identifier` / `chorais://node/identifier` PRESERVED · UNDEFINED · NOT AUTHORISED FOR IMPLEMENTATION until WS-I design commissions.

**Instrument 2 — AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01** (Status: APPROVED FOR EXECUTION):
- P3 Operator Surface Completion Programme — strictly P3-scoped; no service, transport or trust-realisation authority. Explicit exclusions: listeners/endpoints/REST/RPC/gRPC/network services/transport instantiation/trust-seam implementation/authn/authz (P5-R/WS-S/WS-I concerns).
- Work items P3-1..P3-8: RegistryHub surface review/completion; Pathfinder (preserve Discovery Influence NOT ESTABLISHED); Synthesis (replay visibility, input disclosure, formation transparency); Synaptic (provenance/lineage visibility); Tension (advisory-only preserved, no new decision pathways); CLI/SDK parity; surface consistency under CF-WSG-4/CF-WSG-5; Chorais consumption readiness (usability review only).
- Required deliverables P3-D1..D10; acceptance tests P3T-1..10; release gates P3-G1..5. Architectural constraints: no modification of P5-D contracts, trust seams, WS-S ownership, discovery doctrine, tension doctrine, RegistryHub semantics without explicit Authority act.
- Closure objective: P3 COMPLETE; active WS-G backlog reduces to P4 Iceberg Preservation, Understanding Tension Derivation Surface, DP-1..DP-6 prior to WS-S commencement in ECOS-F:18.

### Posture

**UNCOMMITTED (G-11/G-12).** Executor proceeding to P3 execution: grounding pass over Lattice CLI/SDK surfaces, then P3-D1..D10. Any gap closure that requires code changes in lattice will be assessed against the architectural constraints before implementation; design-only improvements recorded first, code changes only where explicitly within P3 authority.

---

## §55 — AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 — Execution Record

**Commission executed:** P3 Operator Surface Completion (P3-1..P3-8). Deliverables P3-D1..D10 written to the Tranche-17 record directory; aggregate regenerated and byte-verified.

### Grounding (implementation repository, lattice)

- Inventoried every SDK-exported operation (`sdk/*.go`) and every command surface of record (`cmd/lattice` domain surfaces: `registry`, `pathfinder`, `synaptic`, `synthesis`; base-plane verbs; `cmd/lattice-exchange`).
- Confirmed RegistryHub read family complete on both surfaces (Resolve/Query/Enumerate/Search/Validate/Audit/Reconcile/Export/Families + ResolveRevision/ResolveLineage).
- Confirmed justified CLI-only postures: governed write planes (registry mutate, synaptic relate, lifecycle stewardship verbs — SDK-C2/AC-SDK-R7); pathfinder discovery execution (materialisation act producing FD-DISCOVERY-RESULT-RECORDS; SDK consumes via Explain); differential harness (operator-operated comparator instrument).

### Gap closures realised (P3-2/P3-4/P3-6 — the only code changes; lattice only)

- **`sdk/synaptic.go`** (new): read-plane SDK closure — mirror types (`Locator`, `Designation`, `Reference`, `Relationship` with all sixteen FA-RELATIONSHIP contract fields, `RelationshipTraceStep`, `RelationshipTraceResult`) and three Session operations: `RelationshipContradictions(withImpact)`, `RelationshipExplain(id)`, `RelationshipTrace(id)`. Governed write plane (relate) remains CLI stewardship surface only.
- **`sdk/pathfinder.go`** (new): read-plane SDK closure — `Pathfinder` facade (`Session.Pathfinder()` hosting the visibility session of record) with `Collections()`, `Traverse()`, `Explore()`, `SurveyRelationships()`, `Explain()`; full disclosure carriers (hops, discards, denials, uncharted, depth defaulting, shown/total deltas, ExplainSession). Discovery doctrine preserved: Discovery Influence NOT ESTABLISHED.
- **`sdk/synaptic_test.go`**, **`sdk/pathfinder_test.go`** (new): eight CLI-parity acceptance tests executed against the real built binaries over shared estates, including dark cases on both surfaces for every closed family.

### Validation of record

- `go build ./...` clean; `go vet ./sdk/` clean.
- `go test ./sdk/` — 52/52 test cases passing (`ok github.com/chorais/lattice/sdk`), including the eight new parity tests and the full pre-existing SDK corpus (no regressions).
- Evidence excerpts recorded in P3-D9 §3–§5.

### Deliverables of record

P3-D1 RegistryHub Surface Assessment · P3-D2 Pathfinder Surface Assessment · P3-D3 Synthesis Surface Assessment · P3-D4 Synaptic Surface Assessment · P3-D5 Tension Surface Assessment · P3-D6 CLI/SDK Parity Review (full parity matrix, eight closures) · P3-D7 Surface Consistency Matrix · P3-D8 Gap Closure Realisation Report (incl. two recommendations routed to the Authority: synthesis formation-act SDK mirror; standalone tension SDK surface — both disclosed justified deferrals) · P3-D9 Evidence Corpus · P3-D10 Acceptance Report (P3T-1..10 PASS, P3-G1..5 DISCHARGED, architectural constraints held).

### Aggregate

- Regenerated via `scripts/regen-p3real01-aggregate.py` (new, byte-verify pattern of record) from **chorais root**.
- `WSG-P3REAL01-ALL_DELIVERABLES.md`: **OK: 10 deliverables byte-verified in order · aggregate bytes: 42296 · sha256: aed75ca11a1b03f636ac015e0ae62339a09beab8a935376302017d9718613404**

### Posture

**UNCOMMITTED (G-11/G-12).** All P3T acceptance tests self-assessed PASS; all release gates discharged; no architectural constraint violated (zero listeners/endpoints/transport/trust-seam/authn/authz/P5-R work). Awaiting Authority disposition of AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01. On receipt: header status lines only, regen, receipt record.
## §56 — AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01 receipt (2026-12-11)

**Instrument:** AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01 — **Status: ACCEPTED · CLOSED.** The Authority reviewed P3-D1..P3-D10 and WSG-P3REAL01-ALL_DELIVERABLES.md and finds the commission complete and within scope. No separate disposition file was created — the instrument arrived inline (§45/§48 precedent); this section is the record of receipt.

### Determinations received

- **Primary:** P3 Operator Surface Completion **COMPLETE** — all commissioned objectives discharged **without amendment** to Trust, Governance, Transport, Service Realisation, or P5-R scope.
- **P3-D1 ACCEPTED:** RegistryHub Operator Surfaces COMPLETE with no additional parity work required — Resolve, Query, Enumerate, Validate, Audit, Reconcile, Export remain fully surfaced and accepted.
- **P3-D2 ACCEPTED:** the five Pathfinder SDK parity gaps closed (Collections, Traverse, Explore, SurveyRelationships, Explain); Discovery doctrine preserved — **Discovery Influence NOT ESTABLISHED reaffirmed without amendment or qualification**.
- **P3-D3 ACCEPTED:** Understand possesses parity; Run / Compare / Explain / Refresh SDK mirrors justifiably deferred as formation-act surfaces (not a parity failure); **Formulate Family remains deferred under SCD-PD-7**.
- **P3-D4 ACCEPTED:** Synaptic read-plane parity gaps closed (RelationshipContradictions, RelationshipExplain, RelationshipTrace); Relationship Stewardship, Provenance, Lineage, Contradiction Visibility preserved in full; **relate remains CLI-only** as a governed write-plane operation.
- **P3-D5 ACCEPTED:** Tension Surfaces COMPLETE under current doctrine; **Tension Advisory Only** reaffirmed; standalone SDK assessment surface deferred pending future Understanding Tension work.
- **P3-D6 ACCEPTED:** **Zero Silent Gaps** entered as the parity finding of record — every remaining asymmetry is Disclosed · Justified · Doctrinally Grounded, not accidental.
- **P3-D7 ACCEPTED:** Naming, Diagnostics, Replay Vocabulary, Traceability all CONSISTENT, with only the disclosed accepted variations noted in the report.
- **P3T-1..10:** all PASS. **P3-G1..G5:** all DISCHARGED.
- **Architectural boundary review:** no evidence of P5-R realisation, listener, endpoint, transport, trust implementation, or governance modification within commission scope. All boundaries preserved.
- **Programme determinations P3-PD-1..PD-5:** Operator Surface Completion REALISED; CLI/SDK Surface Parity COMPLETE; Discovery Doctrine PRESERVED; Relationship Stewardship Visibility COMPLETE; Tension Advisory Doctrine PRESERVED.
- **Routed recommendations (Deferred · Not Rejected · Future Authority Consideration Required):** Synthesis Formation-Act SDK Surface; Standalone Tension SDK Surface. Receipt of these recommendations does not affect acceptance and no implementation is authorised without a new commission.
- **Resulting WS-G state:** RegistryHub Phase-1 COMPLETE · Pathfinder COMPLETE · Synthesis COMPLETE · Synaptic COMPLETE · Tension Primitive COMPLETE · Relationship Tension COMPLETE · P3 Operator Surfaces COMPLETE.
- **Remaining WS-G backlog of record:** P4 Iceberg Preservation Package; Understanding Tension Derivation Surface; DP-1..DP-6 Documentation Obligations — prior to WS-S commencement in ECOS-F:18.
- **Next logical ECOS-F commission named by the disposition:** AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 (Preservation Stewardship, Retention, Historical Reconstruction, Archive Semantics, Replay Preservation — P4 foundation, design before realisation).

### Record updates executed

- P3-D1..D10 header status lines updated to `Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)`; bodies byte-identical to the execution record (10/10, python-verified single-occurrence replacement per file).
- `WSG-P3REAL01-ALL_DELIVERABLES.md` regenerated via `scripts/regen-p3real01-aggregate.py` from **chorais root**, byte-verified in order (10/10). **sha256 `b7a495a216ce45950f4bc8c3734ec189fa3316639a19c0cc337f928aee157956`, 43,036 bytes** (previous sha `aed75ca1…18613404`, 42,296 bytes; delta = the ten header status lines only).

### Posture

**UNCOMMITTED (G-11/G-12).** AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 is **ACCEPTED · CLOSED**. Programme state of record: P3 Operator Surface Completion REALISED with zero silent gaps; all accepted runtime capabilities now possess complete, traceable, fail-closed operator surfaces with SDK parity demonstrated or explicitly justified. The two routed recommendations are Deferred · Not Rejected · Future Authority Consideration Required — no self-execution. The executor awaits the next Authority instrument (the disposition names AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 as the next logical commission).
## §57 — AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 — Execution Record

**Commission:** AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 (+ Addendum A1) — P4 Iceberg Preservation Package: Preservation Stewardship design, retention, rehydration and historical reconstruction assessment. **Status: EXECUTED — AWAITING AUTHORITY DISPOSITION.**

### Execution performed

- **Grounding (read-only):** accepted stewardship chain of record (DESIGN-03-DISPOSITION-01 §5 / DESIGN-05-DISPOSITION-01 §7: Lattice = Persistence → Iceberg = Preservation); Iceberg owned vocabulary of record (service-nomenclature: Snapshots, Archives, Backups, Recovery, Rehydration, Retention, Dark Tier, Preservation Catalogues); Registry Resolve determinations RR-PD-1..PD-10; realised runtime machinery inventoried (`internal/registry` spine + `ResolveRevision`/`ResolveLineage`; DEL-3 terminal retirement / DEL-4 tombstone chain-identity binding in `cmd/lattice/lifecycle.go`; `internal/understandingevent` replay machinery — ReplayLoad/Reconstruct, non-empty replay-metadata carriage, RAT-B2-F-1 explicit corruption failure; store layers fs/sqlite/postgres; envelope serialisation). No lattice code was modified by this commission.
- **Deliverables produced (11/11):** IPD-D1 Preservation Taxonomy (classes A–F, statuses Preserve Forever/Conditioned/Temporarily/Not Preserved, readiness matrix) · IPD-D2 Archival Trigger Assessment (authoritative trigger set T1..T6 mapped to ATP-1..6, precedence T1>T2>T3>T4>T5>T6, deterministic conflict resolution with fail-closed on ill-formed resolution, escalation rules) · IPD-D3 Archival Policy Model (PL-0..PL-3 incl. Dark Tier, per-class entry/transition postures, Preservation Catalogue preserve-forever, chain-disclosure over duplication) · IPD-D4 Rehydration Model (Rehydrate() contract, five explicit fail-closed outcomes, four states with Reference→Replay→Reconstruct→Restore discipline, RH-1..RH-5) · IPD-D5 Historical Reconstruction Model (chain-disclosure-based reconstruction for Registry/Relationship/Understanding/Governance; RP obligations per domain) · IPD-D6 Current vs Historical Truth (determinations PD-IPD-6a..6e; "retirement deletes nothing; it closes") · IPD-D7 Replay Preservation Assessment (RP-1..RP-4 ladder; Registry/Synthesis RP-1 perpetual, Tension RP-2, mesh floor DR-3) · IPD-D8 Preservation Scope Matrix ("preservation follows consequence"; stateless read plane, Discovery and Tension doctrines preserved) · IPD-D9 Distributed Registry Preservation Requirements (DR-1..DR-10 as the WS-I preservation floor; no mesh behaviour defined) · IPD-D10 Iceberg Security and WS-S Requirements (ISR-1..ISR-5 assessed and reserved for WS-S; nothing realised) · IPD-D11 Implementation Readiness Assessment (IPT-1..10 PASS, AC-IPD-1..15 PASS, future realisation gates IP-G1..G7 with evidence requirements, recommendation: implementation-ready).
- **Doctrine integrity:** no amendment to Registry Resolve, Relationship Stewardship, Tension, Discovery, Trust Ownership or WS-I Ownership. Discovery Influence remains NOT ESTABLISHED; Tension remains advisory-only; SP-2 stateless read plane preserved (read-plane traffic not a preservation artefact); explicit non-goals honoured (no archival/encryption/retention-engine/storage implementation).
- **Aggregate:** regenerated via `scripts/regen-ipd01-aggregate.py` (new, byte-verify pattern of record) from **chorais root**: `WSG-IPD01-ALL_DELIVERABLES.md` — **OK: 11 deliverables byte-verified in order · aggregate bytes: 59818 · sha256: 9185c7e4848b228afd0085bd0f3d944f5e83f9206709ebbd6fc8f4587024da2d**.

### Posture

**UNCOMMITTED (G-11/G-12).** Design-only execution; zero implementation authority exercised; no listeners, endpoints, storage layers, retention engines or trust realisation created. Implementation-ready determination is the executor's self-assessment; acceptance authority remains with the Authority. Awaiting disposition of AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01. On receipt: header status lines only, regen, receipt record.
## §58 — AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01 receipt (2026-12-11)

**Instrument:** AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01 — **Status: ACCEPTED · CLOSED.** The Authority reviewed IPD-D1..IPD-D11 and finds the commission complete. The instrument arrived inline (§45/§56 precedent); no separate disposition file was created — this section is the record of receipt.

### Determinations received

- **Primary:** Iceberg Preservation Stewardship **DEFINED**; Iceberg Preservation Model **IMPLEMENTATION READY**, subject to the implementation gates established in the design package (IP-G1..G7).
- **Iceberg formally recognised** as the preservation stewardship service of the ECOS runtime — DEFINED · ACCEPTED. Responsibilities of record: Retention, Archival, Rehydration, Historical Reconstruction, Replay Preservation, Preservation Classification.
- **Preservation Taxonomy ACCEPTED** (IPD-PD-2): the classification system is authoritative for Authority Acts, ADRs, Determinations, Runtime Records, Evidence Artefacts and Derived Artefacts; future preservation work inherits those classifications.
- **Archival Trigger Hierarchy ACCEPTED** (IPD-PD-3): ATP-1..ATP-6 with precedence ATP-1 > ATP-2 > ATP-3 > ATP-4 > ATP-5 > ATP-6; archival precedence shall be **deterministic and replayable**.
- **Rehydration Model ACCEPTED** (IPD-PD-4): RH-1..RH-5 as the official Iceberg rehydration model.
- **Historical Truth Determination:** Current/Historical/Superseded/Retired truth RECONCILED (IPD-PD-6). Enduring programme statements entered: **"Retirement deletes nothing. Retirement closes."** and **historical truth shall be disclosed but shall not be served as current truth.**
- **Replay Preservation Framework ACCEPTED:** RP-1..RP-4 with the enduring determination — Registry Replay **Perpetual**; Understanding Replay **Perpetual**; Tension Replay **Preserved** — as specified by the accepted replay ladder.
- **Distributed Registry Determination:** DR-1..DR-10 accepted as preservation requirements for future integration work (IPD-PD-7); **WS-I shall consume these requirements** when defining Distributed Registry, Registry Federation, Cross-Node Resolution and Mesh Semantics. No mesh behaviour authorised by this disposition.
- **WS-S Handoff Determination:** ISR-1..ISR-5 accepted as the preservation-security requirements handoff (IPD-PD-8 — ROUTED TO WS-S); Encryption, Key Management, Protected Retention, Historical Access Control and Auditability remain WS-S responsibilities — PRESERVED · ROUTED · NOT REALISED.
- **AC-IPD-1..15:** all PASS. **IPT-1..IPT-10:** all PASS.
- **Implementation Readiness:** IP-G1..G7 accepted as the future implementation gate framework; **AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 is now an admissible future commission** (admissibility recorded; not self-authorised).
- **Programme determinations IPD-PD-1..PD-8 entered into programme record.**
- **Programme state of record:** RegistryHub, Pathfinder, Synthesis, Synaptic, Relationship Stewardship, Tension Primitive, Relationship Tension, Registry Resolve, P3 Operator Surfaces — COMPLETE; Iceberg Preservation Model — DEFINED.
- **Remaining WS-G backlog:** Understanding Tension Derivation Surface and DP-1..DP-6 Documentation Preservation Obligations **only**.
- **Strategic determination:** Capability, Contracts, Operator Surfaces and Preservation Model are now established — materially completing the foundational runtime shape required before WS-S and WS-I progress further. Enduring determination: future runtime, trust and integration work **shall consume the Iceberg model** rather than define preservation semantics independently.

### Record updates executed

- IPD-D1..D11 header status lines updated to `Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)`; bodies byte-identical to the execution record (11/11, python-verified single-occurrence replacement per file).
- `WSG-IPD01-ALL_DELIVERABLES.md` regenerated via `scripts/regen-ipd01-aggregate.py` from **chorais root**, byte-verified in order (11/11). **sha256 `07a62156d77e51fb86c953c5e358174abae4f512ab911afafea4e34f55e9cbd0`, 60,511 bytes** (previous sha `9185c7e4…024da2d`, 59,818 bytes; delta = the eleven header status lines only).

### Posture

**UNCOMMITTED (G-11/G-12).** AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 is **ACCEPTED · CLOSED**. Programme state of record: Iceberg Preservation Stewardship DEFINED · ACCEPTED · IMPLEMENTATION READY; the foundational runtime shape (capability, contracts, operator surfaces, preservation model) is complete prior to WS-S/WS-I progression. Realisation commission AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 is admissible but not self-authorised. Remaining WS-G backlog of record: Understanding Tension Derivation Surface; DP-1..DP-6. The executor awaits the next Authority instrument.

## §59 — AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 — Execution Record

**Commission:** AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 (+ Addendum A1) — Iceberg Preservation Stewardship Realisation: retention, archival, rehydration, replay preservation and historical reconstruction realised as operational Go code, with the WS-S security integration points as fail-closed placeholders. **Status: EXECUTED — AWAITING AUTHORITY DISPOSITION.**

### Execution performed

- **Binding inputs honoured without amendment:** IPD-PD-1..PD-8; DR-1..DR-10; ISR-1..ISR-5; RP-1..RP-4; RH-1..RH-5; PL-0..PL-3; ATP-1..ATP-6; IRT-1..IRT-32; IP-G1..G9 (+A1 IP-G8/G9); AC-IPR-16..20. Explicit non-goals honoured: no encryption, no keys, no secrets, no authentication/authorisation, no federation, no mesh routing, no distributed-registry runtime, no listeners/sockets/transport (single runtime, single node).
- **Realised code (new package `internal/iceberg/`, ten source files, ~2,530 lines):** `doc.go` (AG-4 posture) · `taxonomy.go` (Classes A–F, nine artefact kinds, fail-closed ProfileOf, PL-0..PL-3, RH-1..5, RP-1..4, four StateKinds) · `trigger.go` (T1..T6 with lawful direction vocabularies, mandatory precedence metadata, pure deterministic `ResolveTriggers` with eight-stage fail-closed validation order; composition semantics — T2 hold suppresses T5/T6 without level change, T1 overrides all, T3/T4 force the PL-2 retired floor, T6 expiry lawful only per class: F→PL-0, E→PL-2, A–D refused) · `policy.go` (pure `Apply` decision engine: de-escalation lawful only via T1/T2 plus the disclosed doctrine-grounded Class F taxonomy-floor carve-out; retired floor "retirement deletes nothing") · `catalogue.go` (Preservation Catalogue: full transition lineage with inputs/winner/outcome/reason, fail-closed ET1 admission, duplicate-identity refusal, `RebuildCustody` fail-closed divergence check, wire-grade canonical JSON export) · `rehydrate.go` (`Rehydrate` RH-1..RH-5 with five-outcome model REHYDRATED/PARTIAL/DENIED/UNRECOVERABLE/INVALID, four states, entitlement + fail-closed access gates, SHA-256 integrity precheck → UNRECOVERABLE on corruption, retired-chain denial "retirement closes"; governed `Restore` denied on terminality at both catalogue and registry surfaces) · `replay.go` (`VerifyRegistryReplay` fingerprint equivalence incl. dark identifiers; `VerifyUnderstandingReplay` double-Reconstruct DeepEqual) · `hooks.go` (AccessHook/DenyAllHistoricalAccess, EncryptionHook/NoEncryptionHook, RetentionHook/NoRetentionDowngrade, AuditSink/MemoryAuditSink — all fail-closed, ISR-cited refusals) · `service.go` (composition root; seams mandatory in every Service) · `readiness.go` (read-only live `ReadinessReport` across DR-1..DR-10 with computed evidence).
- **Test battery (new, 32 test functions, ~1,100 lines):** `iceberg_test.go` IRT-1..20, `trigger_test.go` IRT-21..32; IRT-19 exercised jointly with IRT-8/11/12 (in-test annotations). Fixtures consumed byte-stable read-only; registry Create/Update/Remove and the full exported understandingevent construction floor exercised so tests run on the same doctrine surfaces as production.
- **Verification runs:** `go build ./...` clean; `go vet ./internal/iceberg/...` clean; `go test ./internal/iceberg/...` ok (32/32); `go test ./internal/... ./sdk/...` ok across all packages (sdk 52/52 pre-existing tests undisturbed). **IRT-1..IRT-32 all PASS · IP-G1..G9 discharged (executor self-assessment; acceptance authority remains with the Authority).**
- **Execution-time conformance corrections (disclosed in IR-D3 §2.2, IR-D7 §2.3, IR-D10 §4, IR-D11 §6):** (1) IRT-14 exposed the `Apply` de-escalation guard denying the doctrine-lawful Class F PL-1→PL-0 T6 window-expiry descent; fixed at the model root with a scoped carve-out (T6 ∧ Class F ∧ PL-1 → PL-0), grounded verbatim in IPD-D3 §3 — doctrine right, implementation narrower than doctrine. (2) IRT-15 exposed that `Restore` and the DR-6/DR-7 readiness probes consulted only catalogue-lifecycle terminality; both now also honour registry-posture terminality (DEL-4 tombstone binding) via a `terminalChain` gate. Neither correction amends doctrine, semantics or accepted determinations; no production file outside `internal/iceberg/` was modified.
- **Deliverables produced (11/11):** IR-D1 Preservation Catalogue Realisation · IR-D2 Trigger Engine Realisation · IR-D3 Archival Policy Realisation · IR-D4 Rehydration Realisation · IR-D5 Historical Reconstruction Realisation · IR-D6 Replay Preservation Realisation · IR-D7 Current vs Historical Truth Verification · IR-D8 Distributed Registry Readiness Evidence · IR-D9 Security Integration Readiness · IR-D10 Acceptance Report · IR-D11 Evidence Corpus. Header line-3 status of each: `Status: EXECUTED — AWAITING AUTHORITY DISPOSITION`.
- **Doctrine integrity:** Registry Resolve, Current Truth, Relationship Stewardship, Discovery (Influence NOT ESTABLISHED), Tension (advisory-only), Trust Ownership and WS-I Ownership all consumed unamended. `lattice://node/identifier`-style addressing remains PRESERVED · UNDEFINED · NOT AUTHORISED FOR IMPLEMENTATION. SHA-256 appears solely as integrity digests (defensible under IPD-D10); IRT-17/IRT-18 structurally prove zero cryptography/network surface.
- **Aggregate:** regenerated via `scripts/regen-ir01-aggregate.py` (new, byte-verify pattern of record) from **chorais root**: `WSG-IR01-ALL_DELIVERABLES.md` — **OK: 11 deliverables byte-verified in order · aggregate bytes: 65399 · sha256: d0ab816cdc3c29e491a09b41e32f845096ac3a5cf1001760ec5dbb8aceaa1f74**.

### Posture

**UNCOMMITTED (G-11/G-12).** Realisation executed strictly within commission scope; the working tree also retains the uncommitted P3-era SDK additions (`sdk/synaptic.go`, `sdk/pathfinder.go` + tests) — untouched. Iceberg Preservation Stewardship now stands DEFINED · ACCEPTED · REALISED (executor posture) pending the Authority's acceptance of IRT-1..IRT-32 and IP-G1..G9. Awaiting disposition of AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01. On receipt: header status lines only, regen, receipt record.

## §60 — AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01 receipt (2026-12-11)

**Instrument:** AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01 — **Status: ACCEPTED · CLOSED.** The Authority reviewed IR-D1..IR-D11 and WSG-IR01-ALL_DELIVERABLES.md and finds the commission complete and within scope. The instrument arrived inline (§45/§56/§58 precedent); no separate disposition file was created — this section is the record of receipt.

### Determinations received

- **Primary:** Iceberg Preservation Stewardship **REALISED** — status of record **DEFINED · ACCEPTED · REALISED · ACCEPTED**. Iceberg is now recognised as the preservation stewardship layer of the ECOS runtime.
- **Catalogue Determination:** Preservation Catalogue realisation ACCEPTED, tracking class, policy level, trigger, transition history, rehydration entitlements and replay obligations per artefact; catalogue reconstruction and custody validation accepted as realised capabilities.
- **Trigger Engine Determination:** T1..T6 resolution accepted as implemented; the hierarchy T1 > T2 > T3 > T4 > T5 > T6 is now **operationally enforced rather than solely documented**; the engine accepted as Deterministic · Replayable · Fail Closed.
- **Rehydration Determination:** RH-1..RH-5 accepted as realised capabilities; **REHYDRATED / PARTIAL / DENIED / UNRECOVERABLE / INVALID** accepted as the outcome model of record.
- **Historical Truth Determination:** PD-IPD-6a..6e implementation accepted. Enduring programme statement entered: **"Historical truth is preserved forever and disclosed explicitly. Current truth alone is served as current truth."** Reaffirmed: **"Retirement deletes nothing. Retirement closes."**
- **Replay Determination:** RP-1..RP-4 implementation accepted with the variance requirement **NONE** for replay-capable artefacts. Enduring runtime obligations recorded: **Registry Replay PERPETUAL · Understanding Replay PERPETUAL.**
- **Security Boundary Determination:** ISR-1..ISR-5 remain **PRESERVED · ROUTED · NOT REALISED**; the fail-closed placeholders (DenyAllHistoricalAccess, NoEncryptionHook, NoRetentionDowngrade, MemoryAuditSink) accepted as acceptable pre-WS-S seam implementations.
- **Acceptance Tests:** IRT-1..IRT-32 all **PASS** (incl. IRT-19 via the jointly-annotated IRT-8/11/12 assertions).
- **Release Gates:** IP-G1..G9 (incl. Addendum A1 IP-G8/G9) all **DISCHARGED**.
- **Additional programme determinations:** **IPD-PD-9** "Preservation follows consequence" (preservation burden proportional to consequences imposed upon truth, governance, replay, lineage or authority) and **IPD-PD-10** "Historical truth is preserved forever. Current truth is served." (preservation obligations and runtime resolution obligations distinct but consistent) — entered into programme record.
- **Residual risks (accepted, non-blocking):** FC-IPD-1 Dark Tier Semantics (future concern, WS-S-dependent), FC-IPD-2 Long-Term Key Stewardship (WS-S scope), FC-IPD-3 Distributed Preservation (owned by WS-I), FC-IPD-4 Addressability Preservation.
- **Future Concern Registry Allocation:** FUTURE-IPD-001..006 directed to be recorded under `.fugue/future` — 001 Dark Tier Semantics (WS-S), 002 Long-Term Key Stewardship (WS-S), 003 Distributed Preservation (WS-I), 004 Cross-Node Rehydration (WS-I), 005 Addressability Preservation Model (WS-I), 006 Federated Preservation Governance (RC Programme).
- **Programme state of record:** RegistryHub, Pathfinder, Synthesis, Synaptic, Relationship Stewardship, Tension Primitive, Relationship Tension, Operator Surfaces, Iceberg Preservation Stewardship — all **COMPLETE**.
- **Remaining WS-G backlog:** Understanding Tension Derivation Surface and DP-1..DP-6 Documentation Preservation Obligations **only**.
- **Final programme determination:** Iceberg Preservation Stewardship is now realised; preservation, archival, replay, rehydration and historical reconstruction are operational runtime capabilities, and future trust, integration and federation work **shall consume this preservation model rather than redefine it**.

### Record updates executed

- IR-D1..IR-D11 header status lines updated to `Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)`; bodies byte-identical to the execution record (11/11, python-verified single-occurrence replacement per file).
- `WSG-IR01-ALL_DELIVERABLES.md` regenerated via `scripts/regen-ir01-aggregate.py` from **chorais root**, byte-verified in order (11/11). **sha256 `126924a902398b48d5adb5273ff4e92c6a3f2dcbe3f178177f77772a13344433`, 66,147 bytes** (previous sha `d0ab816c…aa1f74`, 65,399 bytes; delta = the eleven header status lines only).
- Future Concern Registry recorded at `.fugue/future/ecos/FUTURE-IPD-iceberg-concerns.md` — executor transcription of the Authority's allocation (FUTURE-IPD-001..006 with consumers of record, FC-IPD-1..4 provenance, IPD-PD-9/PD-10 and enduring statements carried). Recorded as the Authority's accepted risks for later programme consumption; no consumption, commission or tranche created by the record.

### Posture

**UNCOMMITTED (G-11/G-12).** AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 is **COMPLETE · ACCEPTED · CLOSED**. Iceberg Preservation Stewardship stands **REALISED · ACCEPTED** as the final foundational runtime stewardship service: the complete WS-G stewardship estate (RegistryHub, Pathfinder, Synthesis, Synaptic, Relationship Stewardship, Tension Primitive, Relationship Tension, Operator Surfaces, Iceberg) is COMPLETE. Remaining WS-G backlog of record: Understanding Tension Derivation Surface; DP-1..DP-6 — ahead of WS-S commencement in ECOS-F:18. WS-S and WS-I shall consume the realised preservation model (IPD-PD-1..PD-10; DR-1..DR-10; ISR-1..ISR-5; RP-1..RP-4) rather than redefine preservation semantics. The executor awaits the next Authority instrument.

## §61 — AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 — Execution Record

**Commission:** AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) — Understanding Tension Derivation Surface Realisation: the final unrealised derivation surface of the accepted Tension doctrine realised as operational Go code, deriving advisory, replayable, reconstructable, non-authoritative tension from divergence of record between understandings. **Status: EXECUTED — AWAITING AUTHORITY DISPOSITION.**

### Execution performed

- **Binding inputs honoured without amendment:** ADR-0160; TDI-D6 Derivation Matrix (Input 6 Valid; TR-D6-6 engram candidates excluded); OSSD findings; SCD determinations; TI-5A; IPD-PD-1..PD-10; UT-1..UT-6; UTT-1..UTT-12 and UTT-N1..N5 (+A1); UT-G1..G6 (+A1 gate-evidence and acceptance-matrix requirements); AC-UT-1..15 (+A1 AC-UT-10..15). Explicit non-goals honoured: no governance tension, no trust fabric, no authorisation, no identity, no mesh, no distributed registry, no service contracts, no service realisation, no relationship-tension change. May-not-modify list untouched: Registry Resolve, Discovery Doctrine, Relationship Tension, Trust Seams, Service Contracts, ADR-0160, Tension/Understanding/Replay doctrine.
- **Realised code (additive):** `internal/tension/contracts.go` extended with `AxisUnderstanding`, `DriverUnderstandingDivergence` (`understanding-divergence`, driver-of-record set still closed) and the `understanding:` side prefix; `internal/tension/derive.go` extended with `SidePrefixUnderstanding` and the ValidateSide namespace extension; **new provider `internal/synthesis/tension.go` (449 lines)** — `DeriveUnderstandingTensionSignals` (two passes: formation-scope over declared `reasoning-goal` pins → `ECOS-UNDERSTANDING-SCOPE:<goal>`; recorded-opposition over `conceptual-opposition` markers → class-qualified pair scopes `ECOS-UNDERSTANDING:<idA>->ECOS-UNDERSTANDING:<idB>`, unordered-pair dedupe for mutual declarations), `DivergenceDigest` (SHA-256 over canonical YAML of results/signals/canonical-input-digests, record identity deliberately excluded so equivalent formed outcomes never compete), `formationScopeOf` (missing/non-string/empty pin → typed refusal), `loadUnderstandingEstate` (ComputeDigest-vs-carried verification; superseded set from Supersedes refs → exclusion per UTT-N5/IPD-PD-10), `AssessUnderstandingTension` — all versioned under `UnderstandingDerivationRevision = tension-derivation-r1`, uniform `UnderstandingDivergenceWeight = 0.6` (canonical two-way → 0.6/HIGH; volume 1.2/0.6 → 0.6/HIGH), pure over estate bytes (no wall clock, no randomness, sorted contributor sets). **CLI disclosure `cmd/lattice/synthesis.go` `runSynthesisTension`** (`lattice synthesis tension -location L [-witness]`, usage block updated in `cmd/lattice/main.go`): read-only per-assessment scope/band/score/identity/drivers/contributors + verbatim declared lineage ("declared reference of record; resolution not asserted"; "none disclosed"; retrieval failure disclosed, never repaired) + R1 replay line (variance NONE / FAILED CLOSED / DIVERGENCE disclosed) + optional `tension.Witness` block + disclosed-absence posture on an empty estate + "advisory status: informational only" / "estate writes: none" footers; exit discipline 0/1/2 per the established CLI posture. The existing `synthesis run -tension` TI-5A disclosure is byte-preserved.
- **Test battery (new, ~1,000 lines):** `internal/synthesis/tension_test.go` — 18 tests: revision pinning; matrix refusals (unknown driver/side/discriminator); missing reasoning-goal refusal; UTT-1 equivalence; UTT-2 competing; UT-G1 scenario battery ((a) results, (b) signals, (c) opposition, (d) volume, (e) equivalence arm); UTT-4 replay consistency with 3× `tension.Replay` variance NONE; UTT-7 advisory integrity (estate walk+hash write-freedom, invocation purity, visibility); UTT-11 lineage preservation (declared-dangling disclosed, never fabricated); UTT-12 Iceberg compatibility (cross-estate copy re-derivation); UTT-N1 corrupt digest (typed refusal); UTT-N3 unknown driver; UTT-N4 mutual-opposition dedupe; UTT-N5 superseded-chain exclusion; opposition-marker fail-closed; dangling-target refusal; equal-divergence opposition → no contributors. `cmd/lattice/synthesis_test.go` — `TestSynthesisTensionDisclosure` (UT-G5): full disclosure grammar assertions, `-witness` line-for-line extension, byte-identical repeat invocation, disclosed absence, typed `-location` refusal. Fixtures mirror the certified reeval posture verbatim; `tests/fixtures/` untouched.
- **Verification runs:** `go build ./...` clean; `go vet ./internal/synthesis/ ./cmd/lattice/` clean; `gofmt -l` clean on touched packages; `go test ./internal/synthesis/` ok (18/18 new + full pre-existing suite incl. TestTIT16CorpusInvariance, TestTIT21SelectionNeutrality, TestTIT22ConditioningNeutrality); `go test ./internal/... ./sdk/... ./cmd/lattice/` ok across all packages (synaptic green — AC-UT-13; iceberg green — AC-UT-14; sdk 52/52 P3-era tests undisturbed; cmd/lattice green — AC-UT-15). **UTT-1..12, UTT-N1..N5 all PASS · UT-G1..G6 discharged (executor self-assessment; acceptance authority remains with the Authority).**
- **Execution-time correction (disclosed):** the initial test battery computed pair scopes with the class prefix on the first side only (`ECOS-UNDERSTANDING:<a>-><b>`); the provider of record class-qualifies both sides (`ECOS-UNDERSTANDING:<a>->ECOS-UNDERSTANDING:<b>`). The tests were corrected to the provider construction via a shared `pairScopeOf` helper — test-side fix only; no production code changed.
- **Deliverables produced (9/9):** UT-D1 Understanding Tension Design · UT-D2 Understanding Divergence Model · UT-D3 Derivation Driver Assessment · UT-D4 Replay Integration Assessment · UT-D5 Lineage Interaction Assessment · UT-D6 Disclosure Model · UT-D7 Advisory Integrity Assessment · UT-D8 Evidence Corpus · UT-D9 Acceptance Report. Header line-3 status of each: `Status: EXECUTED — AWAITING AUTHORITY DISPOSITION`. Every determination carries Finding/Evidence/Determination/Implication traceability per A1. UT-D9 records: DP-1..DP-6 NOT discharged; Synthesis formation-act SDK and standalone Tension SDK surfaces remain deferred-not-rejected under the accepted P3 disposition; Formulate Family remains deferred under SCD-PD-7; SDK tension surface skipped by design under the standing deferral posture (UT-G5 evidence is CLI + replay disclosure).
- **Doctrine integrity:** ADR-0160 (§5 Synthesis→Understanding derivation; §7 no persistence; §8 replay) honoured; TDI-D6 matrix consumed unamended; tension plane extension purely additive to the accepted namespace; `tests/fixtures/` untouched; synaptic/iceberg/reeval/understanding production code untouched.
- **Aggregate:** regenerated via `scripts/regen-ut01-aggregate.py` (new, byte-verify pattern of record) from **chorais root**: `WSG-UT01-ALL_DELIVERABLES.md` — **OK: 9 deliverables byte-verified in order · aggregate bytes: 53102 · sha256: 4e3153fe7244b9df1d162e603af474e27ce93ce2b9850a070d5335501be96d75**.

### Posture

**UNCOMMITTED (G-11/G-12).** Realisation executed strictly within commission scope; the working tree retains the uncommitted P3-era SDK additions (`sdk/synaptic.go`, `sdk/pathfinder.go` + tests) — untouched. Understanding Tension stands REALISED (executor posture): advisory, replayable (variance NONE), reconstructable, non-authoritative — the final capability-realisation commission of WS-G, leaving DP-1..DP-6 as the sole remaining active WS-G backlog, ahead of WS-S commencement in ECOS-F:18. Awaiting disposition of AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01. On receipt: header status lines only, regen, receipt record.

## §62 — AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01 receipt (2026-12-11)

**Instrument:** AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01 — **Status: ACCEPTED · CLOSED.** The Authority reviewed UT-D1..UT-D9 and WSG-UT01-ALL_DELIVERABLES.md and finds the commission complete within authorised implementation scope. The instrument arrived inline (§45/§56/§58/§60 precedent); no separate disposition file was created — this section is the record of receipt.

### Determinations received

- **Primary:** Understanding Tension **DEFINED · REALISED · ACCEPTED** — an operational derivation surface of the ratified Tension Primitive. Implementation preserves ADR-0160, Synthesis ownership of understanding formation, Tension's derived and non-authoritative status, advisory-only behaviour, deterministic replay, Iceberg preservation doctrine and existing Relationship Tension behaviour. No amendment to Tension Primitive doctrine authorised or required.
- **Understanding Divergence Determination:** the implemented model accepted — formation-scope divergence (equivalent formed outcomes → no tension; distinct formed outcomes within declared scope → tension; record identity excluded from the divergence digest) and recorded conceptual opposition (mutual declarations → one deduplicated pair assessment; malformed/dangling/unsupported → fail closed); historical exclusion accepted (superseded understandings do not participate as current competing understandings; historical material remains disclosable under Iceberg doctrine).
- **Derivation Model Determination:** `AxisUnderstanding` and `DriverUnderstandingDivergence` accepted as Tension Plane additions. Initial derivation revision parameters accepted as **implementation behaviour of record, not immutable conceptual doctrine**: revision `tension-derivation-r1`; provider Synthesis; driver `understanding-divergence`; canonical weight 0.6; canonical two-way band HIGH; replay variance NONE. Future changes affecting derivation identity, scoring, contributor selection or classification require explicit revision governance. Relationship Tension derivation remains unchanged.
- **Advisory Integrity Determination (particular Authority weight):** **Visibility Influence YES · Decision Influence NO** — ADVISORY INTEGRITY PRESERVED. Permitted: surface opposing influence, disclose contributors, explain divergence, disclose lineage, provide replay and witness evidence. Prohibited: selecting understandings, modifying the evidence corpus, altering relationship weighting, changing perspective conditioning, influencing governance decisions, triggering automatic escalation, modifying accepted understanding formation behaviour. Write-freedom, repeatability and regression evidence supports the posture.
- **Replay and Preservation Determination:** reuse of `tension.Replay`, `tension.Witness`, Understanding Replay Metadata and Iceberg Replay Obligations accepted. Binding requirement: **Equivalent Inputs + Equivalent Derivation Revision = Equivalent Tension Assessment**, variance **NONE**. Revision-pinned derivation, deterministic assessment identity, stable contributor ordering, cross-estate reproducibility, explicit corruption refusal and replay-before-presentation accepted. Understanding Tension remains derived and recreatable; **no authoritative Tension record class is introduced.**
- **Lineage Determination:** Derived From → Explanation; Supersedes → Historical Exclusion; Lineage ≠ Tension Derivation Driver. Declared lineage disclosed faithfully; missing/unresolved lineage never fabricated. ACCEPTED.
- **Disclosure Surface Determination:** `lattice synthesis tension` accepted as the operational Understanding Tension disclosure surface (scope identity, assessment identity, score/band, contributor evidence, declared lineage, R1 replay verification, optional R2 witness, advisory-status disclosure, explicit absence reporting). `synthesis run -tension` behaviour remains protected. **No standalone Tension SDK surface is authorised by this disposition.**
- **Acceptance Test Adjudication:** positive battery **12/12 PASS** (UTT-1..12); negative battery **5/5 PASS** (UTT-N1 corrupt replay metadata, UTT-N2 missing lineage, UTT-N3 unknown driver, UTT-N4 circular references, UTT-N5 historical exclusion). The disclosed test-fixture correction (class-qualified pair-scope construction) classified **TEST FIXTURE CORRECTION — NOT DOCTRINE AMENDMENT**; no production semantics changed.
- **Release Gates:** UT-G1..G6 all **DISCHARGED**. **Acceptance Criteria:** AC-UT-1..15 all **PASS**.
- **Additional programme determinations entered into programme record:** **UT-PD-1** Understanding Tension Realised (operational derivation surface of the shared Tension Primitive; not an independently owned service or authoritative record class) · **UT-PD-2** Understanding Divergence Is a First-Class Tension Source (divergence established through recorded formed outcomes and accepted derivation inputs; different record identities alone do not establish divergence) · **UT-PD-3** Historical Understandings Do Not Compete (disclosable, reconstructable, replayable — never competing as current; preserves IPD-PD-10: Historical Truth PRESERVED, Current Truth SERVED) · **UT-PD-4** Lineage Explains, But Does Not Derive Tension (any future lineage-as-driver proposal requires explicit Authority review and derivation-revision governance).
- **Residual concerns (non-blocking, recorded):** UT-FC-1 Divergence Weighting (uniform 0.6 accepted for the current revision; differentiated weighting requires separate evidence and authorisation) · UT-FC-2 Conceptual Opposition Governance (marker admission/validation/maintenance governance is future work; none authorised here) · UT-FC-3 Standalone SDK Surface (DEFERRED · NOT REJECTED; shall not be introduced without explicit Authority instruction) · UT-FC-4 Formulate Contract Family (remains deferred under SCD-PD-7; future contract design shall preserve Understanding Tension's advisory-only posture).
- **Documentation Preservation Obligations:** the disposition explicitly confirms DP-1..DP-6 remain **OPEN** and binding WS-G obligations — to be addressed through a separate documentation-preservation commission before WS-G closure; no obligation may be silently marked complete on the basis of Understanding Tension acceptance.
- **WS-G Programme Determination:** all capability-realisation items accepted as realised (RegistryHub Phase-1, Pathfinder, Synthesis, Synaptic, Relationship Stewardship, Tension Primitive, Relationship Tension, Understanding Tension, Operator Surfaces, Iceberg Preservation Stewardship). **WS-G CAPABILITY REALISATION: COMPLETE. WS-G WORKSTREAM CLOSURE: NOT YET AUTHORISED** — documentation obligations and closure reconciliation remain outstanding.
- **G-11/G-12 Preservation:** execution remains uncommitted; the disposition accepts the delivered implementation, authorises deliverable-status reconciliation and receipt recording, and preserves the evidence corpus — it does not independently authorise repository commits or preservation tags. G-11/G-12 remain binding.
- **Closure Determination:** AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 **COMPLETE · ACCEPTED · CLOSED**. Final determinations: Understanding Tension REALISED · Understanding Divergence FIRST-CLASS TENSION SOURCE · Advisory Integrity PRESERVED · Replay DETERMINISTIC · Historical Exclusion ENFORCED · Lineage EXPLANATORY ONLY. Final Authority statement: Relationship Tension and Understanding Tension now operate as distinct derivation surfaces of one shared, derived and non-authoritative semantic primitive.

### Record updates executed

- UT-D1..UT-D9 header status lines updated to `Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)`; bodies byte-identical to the execution record (9/9, python-verified single-occurrence replacement per file).
- `WSG-UT01-ALL_DELIVERABLES.md` regenerated via `scripts/regen-ut01-aggregate.py` from **chorais root**, byte-verified in order (9/9). **sha256 `987906845bda093df2526b9991d1877d7cacb798a06caa28e276bc62c7e07515`, 53,723 bytes** (previous sha `4e3153fe…5be96d75`, 53,102 bytes; delta = the nine header status lines only).

### Posture

**UNCOMMITTED (G-11/G-12).** AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 is **COMPLETE · ACCEPTED · CLOSED**. Understanding Tension stands **REALISED · ACCEPTED** as the final capability-realisation commission of WS-G: the WS-G capability estate (RegistryHub, Pathfinder, Synthesis, Synaptic, Relationship Stewardship, Tension Primitive, Relationship Tension, Understanding Tension, Operator Surfaces, Iceberg) is COMPLETE, with **DP-1..DP-6 as the sole remaining active WS-G scope** before workstream closure may be considered. The executor awaits the next Authority instrument — expectedly a documentation-preservation commission addressing DP-1..DP-6 ahead of WS-G closure reconciliation and WS-S commencement in ECOS-F:18.

## §63 — AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 execution (2026-12-12)

**Instrument:** AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 (DP-1..DP-6 Documentation Preservation, Doctrine Alignment and Evidence Reconciliation). **Status as executed: APPROVED FOR EXECUTION → EXECUTED — AWAITING AUTHORITY DISPOSITION.** No disposition has been received; WS-G closure is not claimed. The separate WS-G Closure Assessment instrument remains NOT authorised and was not commenced.

### Scope determination — the Lattice documentation corpus

Per the Authority's direction that user-facing Lattice documentation is generated into the website repo, the corpus was determined before any edit, with source precedence verified against the repository rather than assumed from document age:

- **`website/lattice/custom/` — the edit target.** Hand-authored canonical user documentation (Markdown → HTML). All twelve documentation changes (C-01..C-12) were made here.
- **`website/lattice/generated/` — regeneration route, not edit route.** Generated pages are doctrine-derived artefacts; conflicts found there were routed as regeneration-side STOP items rather than hand-edited (§12 exclusion).
- **`lattice/docs/contracts/` — anchors, not edit targets.** Includes `implementation-register.md`, governed by the regen gate `go run ./cmd/registergen -verify`. The missing exchange-plane row was routed to the Authority + registergen rather than edited.
- **ADRs, `tests/fixtures/`, accepted deliverable bodies — untouched.** Historical documents were not silently rewritten; classifications CURRENT/OUTDATED/CONFLICTING/HISTORICAL were applied per commission §5 with status retention.

DP source locations (accepted determinations, runtime evidence, dispositions) were verified against the repository before the traceability matrix was completed — e.g. RL2 ledger replay entries (23, not 253), LV02 replay digests (1,013), MPV-RL1 (319), `LRV2-MPV-RL1/run-01/RESULTS-NOTE.md` L28 (9/9 PASS), `internal/lens/conditioning.go` (Purpose/Scope/GovernanceRules/Vocabulary carriage; CONDITIONING FAILURE fail-closed), `execute.go` L252–262 replay-drift refusal, `internal/iceberg/{rehydrate,catalogue,trigger,hooks}.go`, `cmd/lattice-exchange/main.go` flag surface, `sdk/exchange.go` report model, and the 14-command `lattice/cmd/` inventory.

### Context recorded

WS-G has recently realised these surfaces into the CLI and begun promoting them under their actual service names (WS-F / WS-G designs and implementations). The underlying foundations — understanding engine, signals, conditioning, exchange, preservation — have existed in the runtime for some time, but no earlier point at which users could exercise them. The documentation therefore carried structure without realised behaviour: conditioning was largely invisible, the preservation/rehydration layer was invisible, and the Governed Exchange Plane was invisible. DP-1..DP-6 were executed to close that gap within accepted doctrine only.

### Documentation changes executed (C-01..C-12, all in `website/lattice/custom/`; full register in DP-D8)

1. **C-01 `lens-scenarios`** — scenario-253 journal claim replaced with the ledger-verified record (23 arms journaled; 23 replay entries, none diverged).
2. **C-02 `emerging-understanding`** — weighted-blend description replaced with the closed effect set (Include / Exclude / Prioritise); aspirational persona material annotated as aspiration, not realised behaviour.
3. **C-03 `capability-map`** — "condition a perspective" corrected to conditioning inside the understanding event; multi-perspective, governed-exchange and preservation/rehydration rows added; P5-D (design) vs P5-R (realisation) boundary paragraph added.
4. **C-04 `perspectives-and-lenses`** — new "Conditioning: how a lens is put to work" section (DP-2: definition ≠ behaviour distinction preserved).
5. **C-05 `understanding-engine`** — maturity register boundary stated (governance-configured automatic grading not implemented); declared-lenses fail-closed note; conditioning-digest carriage documented.
6. **C-06 `determinism-and-replay`** — new "When replay disagrees, it refuses" section (replay-drift refusal, `execute.go` L252–262); Reference-vs-Operational runtime distinction made explicit.
7. **C-07 `evolving-knowledge`** — governed rehydration outcome model of record (REHYDRATED / PARTIAL / DENIED / UNRECOVERABLE / INVALID); retired chains never restored (Retirement closes, deletes nothing).
8. **C-08 `cognitive-tension`** — governed reconstruction and disclosure≠service distinction added (DP-6 boundary).
9. **C-09 `conflict-and-dissonance`** — same reconciliation as C-08 for the dissonance surface.
10. **C-10 `recovery`** — MAJOR: new "The operational half: preservation and rehydration" section — 4R contracts (Reference / Replay / Reconstruct / Restore), Iceberg preservation stewardship, Preservation Catalogue, rehydration outcome model, corruption → UNRECOVERABLE (no reconstruction permitted), WS-S fail-closed seam disclosure (DenyAllHistoricalAccess, NoEncryptionHook, NoRetentionDowngrade, MemoryAuditSink).
11. **C-11 `recovery`** — Iceberg vs Lattice responsibility separation and historical-access restriction disclosure completed.
12. **C-12 `developers/command-reference`** — `lattice-exchange` command entry added; command count corrected Thirteen→Fourteen and exchange surface count two→three.

All edited pages verified well-formed post-edit. No generated page, contract, ADR, fixture or accepted deliverable body was modified. Runtime behaviour was not touched (§12 exclusions honoured).

### Unsupported claims (DP-D9) and STOP items

Twelve claims corrected or qualified with evidence (DP-UC-01, 02, 07..12); three routed as regeneration-side items with named mechanisms (DP-UC-13..15). **Four STOP items escalated to the Authority, not acted upon (DP-UC-03..06):**

1. **DP-UC-03** `custom/what-lattice-cannot-do.html` L72 — recovery-scope sentence narrows recovery to the LRV refusal/retry story; correction would restate an accepted limits boundary. **Authority ruling required.**
2. **DP-UC-04** `generated/trust.html` — "Implemented" badge on a federation-trust concept over `internal/authoritytrust` (a Layer-A admission gate, not federation trust). **Authority ruling + graph regeneration required.**
3. **DP-UC-05** `generated/structural-absence.html` — exchange-exclusion wording now conflicts with the realised Exchange Plane, and cites LD-3.1 incorrectly (the exclusion is LD-2.3/MD-1). **Authority ruling + graph regeneration required.**
4. **DP-UC-06** `lattice/docs/contracts/implementation-register.md` — no exchange-plane row among the 58 registered concepts. **Authority act + registergen required.**

### Future concerns

Ten future concerns (FUTURE-DOC-DP-1..10) are recorded in DP-D10 with originating DP obligation, finding, evidence, deferral reason, proposed consumer and consumption condition. Per DP-D10 §2, the persistence file `chorais/.fugue/future/ecos/FUTURE-DOC-wsg-documentation-concerns.md` will be written **only upon Authority acceptance** — it has not been created yet.

### Acceptance and gate results (executor self-assessment; acceptance authority remains with the Authority)

- **DPT-1..DPT-12: 12/12 PASS** (coverage, authority traceability, runtime accuracy, historical preservation, unsupported claims, runtime distinction, governance boundary, LRV protection, replay/lineage, change traceability, future concerns, completeness).
- **DP-G1..DP-G9: 9/9 discharged** (source inventory, per-obligation assessment, STOP routing, change verification, runtime distinctions, historical preservation, future-concern allocation, acceptance battery, final determination).
- **Deliverables: DP-D1..DP-D12 (12/12)** in the tranche directory, each carrying the Finding/Evidence/Determination/Implication discipline and the mandatory distinctions per obligation (DP-1 definition≠behaviour; DP-2 conditioning≠formation/governance; DP-3 current≠historical truth; DP-4 transfer≠federation; DP-5 4R contracts and restoration-governed; DP-6 governance≠trust enforcement).

### Aggregate

Regenerated via the new byte-verify script `scripts/regen-dp01-aggregate.py` (pattern of record per `regen-ut01-aggregate.py`), run from **chorais root**: `WSG-DP01-ALL_DELIVERABLES.md` — **OK: 12 deliverables byte-verified in order · aggregate bytes: 93264 · sha256: a74c4b04d75b300b47ca21168f556d8b61ee260518f704864a71e385cf06a538**.

### Posture

**UNCOMMITTED (G-11/G-12).** DP-1..DP-6 executed and evidenced; DP-D1..DP-D12 delivered with header status `Status: EXECUTED — AWAITING AUTHORITY DISPOSITION`. Four STOP items and ten future concerns stand before the Authority; the FUTURE-DOC persistence file awaits acceptance. WS-G capability realisation remains COMPLETE; workstream closure remains unauthorised and unclaimed. The executor awaits the Authority disposition of AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01. On receipt: header status lines only, regen, §64 receipt record. The WS-G Closure Assessment instrument follows only after the DP disposition, per the governing sequence.

## §64 — AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01 receipt (2026-12-12)

**Instrument:** AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01 — **Status: ACCEPTED · CLOSED.** Execution record: session-log §63. The instrument arrived inline (§45/§56/§58/§60/§62 precedent); this section is the record of receipt.

### Determinations received

- **Primary:** DOCUMENTATION-PRESERVATION-01 **EXECUTION COMPLETE · ACCEPTED · CLOSED.** DP-1..DP-6 all **ACCEPTED · COMPLETE** within the authorised documentation corpus. Acceptance qualification recorded: the determination applies to the commissioned preservation work only — it does not establish that all generated documentation is current, every registered concept is correctly classified, every implementation-register entry is complete, or that documentation enrichment is finished.
- **Acceptance evidence:** C-01..C-12 (12 DOCUMENTATION CHANGES) accepted as confined to the authorised hand-authored corpus; DPT-1..12 **12/12 PASS**; DP-G1..G9 **9/9 DISCHARGED** — accepted subject to the residual-publication distinction (commission completion ≠ publication-wide consistency).
- **STOP adjudication (Section 4) — four narrowly scoped corrective directions issued:**
  - **AD-DP-1 (DP-UC-03) CORRECTION AUTHORISED:** recovery-scope statement in `website/lattice/custom/what-lattice-cannot-do.html` may be amended to distinguish LRV refusal/retry recovery from Iceberg operational recovery (preservation, rehydration, reconstruction, governed restoration). Constraints: no unrestricted restoration implied; retired chains still cannot be restored; no accepted LRV limitation removed. Checks AD-DP-1-AC1..3.
  - **AD-DP-2 (DP-UC-04) CORRECTION REQUIRED:** Layer-A Admission Gate ≠ Federated Trust Realisation. The generated `trust.html` "Implemented" badge shall be corrected **at the canonical graph/registry source**, then regenerated through the sanctioned pipeline. Direct hand-editing of generated output is not authorised. Checks AD-DP-2-AC1..3.
  - **AD-DP-3 (DP-UC-05) CORRECTION REQUIRED:** Governed Exchange REALISED; Federation NOT IMPLIED; Mesh NOT IMPLIED. Canonical structural-absence doctrine shall be inspected, LD/MD citations verified (LD-3.1 → LD-2.3/MD-1), source corrected and page regenerated. No amendment to underlying LD/MD doctrine authorised; if reconciliation would require one, execution stops and returns to the Authority. Checks AD-DP-3-AC1..3.
  - **AD-DP-4 (DP-UC-06) NARROW REGISTER RECONCILIATION AUTHORISED:** the Exchange Plane shall be accurately represented in the implementation register via source reconciliation + regeneration + `go run ./cmd/registergen -verify`. Constraints: no invented concept class, no reclassification of unrelated concepts, no unsupported state changes, no register-governance bypass, no direct edit of generated output. Checks AD-DP-4-AC1..4.
- **Corrective execution boundary (Section 5):** the rulings do not reopen DP-1..6, LRV2, Lens Validation, MPV, Exchange Plane Realisation, Iceberg Realisation, WS-S or WS-I ownership. Accepted DP deliverable bodies are preserved; corrections are recorded as subsequent Authority-directed activity.
- **Future concerns (Section 6):** FUTURE-DOC-DP-1..10 accepted for formal registration under the Fugue mechanism, routed per AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-FUTURE-CONCERNS-ROUTING-01. Recording preserves the obligation; it neither discharges nor authorises implementation.
- **Publication integrity (Section 7):** commission completion ACCEPTED; publication-wide documentation consistency CORRECTIVE VERIFICATION REQUIRED. The generated corpus shall not be described as fully reconciled until the generated-source conflicts are corrected and verified; the four corrections shall be examined during the WS-G Closure Assessment.
- **G-11/G-12 (Section 8):** uncommitted state recognised; receipt recording, status alignment, aggregate regen, future-concern registration and narrow corrective execution authorised — no commits or tags.
- **Closure Assessment release (Section 9):** the condition for commencing AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01 is satisfied; the assessment may proceed and must examine AD-DP-1..AD-DP-4 as explicit closure-reconciliation items. No automatic WS-G closure follows.
- **Final:** DOCUMENTATION-PRESERVATION-01 COMPLETE · ACCEPTED · CLOSED; DP-1..DP-6 DISCHARGED within the commissioned scope; FOUR CORRECTIVE DIRECTIONS AUTHORISED, NOT YET VERIFIED COMPLETE.

### Record updates executed

- DP-D1..DP-D12 header status lines updated to `Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)`; bodies byte-identical to the execution record (12/12, python-verified single-occurrence replacement per file).
- `WSG-DP01-ALL_DELIVERABLES.md` regenerated via `scripts/regen-dp01-aggregate.py` from **chorais root**, byte-verified in order (12/12). **sha256 `430ea7d97eac5bbef60fb4aee1177a6b2cf91be7136dfd3d688ff83c16a761fa`, 94,008 bytes** (previous sha `a74c4b04…06a538`, 93,264 bytes; delta = the twelve header status lines only).

### Posture

**UNCOMMITTED (G-11/G-12).** AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 is **COMPLETE · ACCEPTED · CLOSED**; DP-1..DP-6 stand DISCHARGED within the commissioned preservation scope. Four corrective directions (AD-DP-1..4) are authorised but **NOT YET VERIFIED COMPLETE**. The companion routing act and the WS-G Closure Assessment commission arrived in the same package; execution proceeds per the directed sequence — Phase 1 receipt (this record), Phase 2 future-concern registration, Phase 3 corrective execution, Phase 4 Closure Assessment, Phase 5 final recommendation.

## §65 — Phase 2 future-concern registration and Phase 3 corrective-direction execution (2026-12-12)

Executed under the directed sequence of AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01 (Execution Sequence §13), following the §64 receipt. Both phases were executed in the same session; no commit or tag was made (G-11/G-12 preserved throughout).

### Phase 2 — FUTURE-DOC-DP-1..DP-10 registration

`chorais/.fugue/future/ecos/FUTURE-DOC-wsg-documentation-concerns.md` created per AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-FUTURE-CONCERNS-ROUTING-01. All ten concerns recorded with stable identifier, originating commission, finding, evidence, assigned consumer, programme routing, consumption condition, required future decision, status and closure-evidence requirement. Statuses per the Routing Act allocation matrix: DP-1, DP-2, DP-3, DP-5, DP-10 PRESERVED; DP-4 PRIORITY CONCERN; DP-6 DEFERRED (WS-S, ECOS-F:18); DP-7, DP-8, DP-9 AUTHORISED FOR CORRECTIVE EXECUTION — PENDING EVIDENCE. Historical identifiers unchanged. sha256 `89b1c024d0b4839c2b0f73708e27efcc951f68a0fdb761831d648cd47fe1db47`, 15,882 bytes. No concern was marked closed; recording preserves the obligation without discharging it.

### Phase 3 — AD-DP-1..AD-DP-4 corrective execution

All four Authority-directed corrections executed with evidence recorded per direction. The accepted DP deliverable bodies were not modified; corrections stand as subsequent Authority-directed activity per disposition Section 5.

**AD-DP-1 (DP-UC-03) — Recovery scope clarification. CORRECTION EXECUTED.**
`website/lattice/custom/what-lattice-cannot-do.html`: the L72 recovery-scope paragraph retained (LRV refusal/retry recovery bounded and declared; "Recovery never means relaxing a rule") and a second paragraph added distinguishing the two recovery domains: execution recovery (LRV reference-runtime refusal and retry) versus Iceberg operational recovery (preservation, cataloguing, rehydration, replay, reconstruction for historical inspection; restoration as a governed act only). Explicit preservation of the accepted limitations: retired chains cannot be restored to operational use; corrupted material reported unrecoverable, not silently reconstructed.
- AD-DP-1-AC1 PASS (both recovery domains accurately described); AD-DP-1-AC2 PASS (no unrestricted restoration implied); AD-DP-1-AC3 PASS (no accepted LRV limitation removed).
- File sha256 `898154a25267be65132d8d6001d33463b29e76fb29cca9d0cd52c0738a47b077` (11,012 bytes). Custom pages are published separately from the generation pipeline; no regeneration applies.

**AD-DP-2 (DP-UC-04) — Trust classification correction. CORRECTION EXECUTED.**
Canonical source `lattice/docs/contracts/implementation-register.md` corrected at source (no generated output hand-edited): `trust` reclassified Implemented → Partial, moved to the Partial table (register line 116). Present: Layer-A authority-claim admission gate in `internal/authoritytrust` (+ tests). Missing: federated trust realisation (WS-S Trust Fabric); ISR-1..ISR-5 PRESERVED · ROUTED · NOT REALISED (WS-S, ECOS-F:18); the Layer-A gate is an admission check, not federation trust. Table headings and totals updated: `### Implemented (44)`, `### Partial (7)`, totals line 130 `58 concepts — 44 Implemented · 7 Partial · 7 NotStarted`. Dated amendment section (line 218) records AD-DP-2 authority. The docs-discover-07 projection was reconciled (trust → Partial, evidence `internal/authoritytrust` unchanged, every `register_line` recomputed from the edited register, register sha256 and totals metadata refreshed, `reconciled` provenance block added).
- AD-DP-2-AC1 PASS (source classification reflects accepted implementation evidence); AD-DP-2-AC2 PASS (regenerated `generated/concepts/trust.html` now renders `Implementation: Partial` with the not-federation-trust wording); AD-DP-2-AC3 PASS (Layer-A admission gate remains accurately documented).

**AD-DP-3 (DP-UC-05) — Exchange Plane / structural-absence reconciliation. CORRECTION EXECUTED.**
Citations verified against `chorais/docs/adr/ADR-0150-lattice-1.0-definition.md`: LD-2.2 (L161, not multi-estate), LD-2.3 (L166, not a realised federation), LD-2.5 (L174, not cross-boundary), MD-1 (L78, L130, mesh exercising no authority), LD-3.1 (L195 — the observability obligation, NOT the exclusion source). No ADR/LD/MD doctrine amendment was required (no stop-and-return trigger fired). Corrections at canonical source, both copies kept byte-identical:
- `design-concerns/generated/discovered-concepts.json` and `design-concerns/generated/docs-discover-07/discovered-concepts.json` (both sha256 `afa63885e0c94f3f2669f1c5d021f54fd73f4bacea41a1ff43e7738e4b4c82b0`, 127,666 bytes): concept `structural-absence` definition rewritten to cite LD-2.2/LD-2.3/LD-2.5 (+MD-1) as the exclusions and LD-3.1 as the demonstration obligation, with the carve-out that the realised governed Exchange Plane (OUV-4) — manifest-based, agreement-scoped, governance-evaluated transfer — is not federation, autonomous cross-system invocation or mesh and sits within the exclusions' bounds; boundary amended to record that the gate deliberately does not scan the Exchange* register vocabulary; sources now cite the LD-2 block (ADR-0150#L155) in addition to the implementation evidence and LD-3.1 (ADR-0150#L195).
- `design-concerns/generated/discovered-reference-surfaces.json` and the docs-discover-07 copy (both sha256 `ad3563c13d6d281ae25a2afb6c764cde9486e2176297e28ea15198553db12f50`, 80,271 bytes): the absencecheck reference-surface summary corrected from the LD-3.1 misattribution to the LD-2.2/LD-2.3/LD-2.5/MD-1 exclusions plus the LD-3.1 obligation (same finding class; renders on `generated/reference/reference-fidelity-absence.html`).
- HISTORICAL disposition: the identical stale phrase in `design-concerns/generated/docs-discover-03..06/discovered-reference-surfaces.json` is retained unchanged — those are historical discovery-pass outputs of earlier commissions (HISTORICAL class: retain with status, no silent rewriting). They surface only as archived evidence-source excerpts, not as live classification. Routed as a residual note under FUTURE-DOC-DP-4 (generated-corpus reconciliation).
- AD-DP-3-AC1 PASS (governed Exchange no longer represented as absent); AD-DP-3-AC2 PASS (federation and mesh exclusions preserved verbatim — "no capability beyond the determined exclusions"); AD-DP-3-AC3 PASS (every corrected citation resolves to the intended canonical source).

**AD-DP-4 (DP-UC-06) — Exchange Plane register reconciliation. CORRECTION EXECUTED.**
`lattice/docs/contracts/implementation-register.md` amended with a dated `## Amendment 2026-12-12: Exchange Plane realisation recorded under AD-DP-4` section appended at end of file (line 238; end-of-file addition shifts no table lines). Records: capability (governed cross-service exchange, OUV-4, ECOS-F:16 LRV2); evidence (`internal/exchange`, `cmd/lattice-exchange`, `sdk/exchange.go` — all verified to exist; Tranche-16 OUV-4 evidence root); doctrine posture (Governed Exchange REALISED; Federation NOT IMPLIED; Mesh NOT IMPLIED, per AD-DP-3). Classification rationale recorded: the keyed register covers exactly the 58 concept-registry concepts and no exchange concept exists, so the Exchange Plane is recorded as a capability-realisation amendment, not a concept row — adding a row would break the exact-coverage contract with the generation pipeline. Totals unchanged by this amendment.
- AD-DP-4-AC1 PASS (Exchange Plane accurately represented); AD-DP-4-AC2 PASS (existing canonical taxonomy used; no invented concept class); AD-DP-4-AC3 PASS (`go run ./cmd/registergen -verify` from lattice root: **REGENERATION GATE: PASS (empty diff)**); AD-DP-4-AC4 PASS (no unrelated registration changes; concept-row coverage still exactly 58).

### Regeneration and acceptance battery

- `./docs.sh regenerate` (website/lattice, docs-v1.1 pipeline): **2984 pages, 58 concepts, 36525 source uncertainty units; AT-01–AT-17 Pass; 124 unavailable referenced paths retained, no content invented.** The regen was expected to widen: newly scanned chorais ECOS-F history sources (§61–§65, DP deliverables) now enter the graph — recorded as regen evidence under FUTURE-DOC-DP-4, not hand-tuned.
- `./docs.sh test`: **5 pass / 0 fail / 0 skipped.**
- Key artefact shas: implementation-register.md `ca0de42ae36265b87fd696964aabcadffed9790593a94b1592fbfd4a33b1a92b` (17,233 bytes); discovered-implementation-surfaces.json `929d32e15856864d6cb4b4eea0eba1d0eecf30af8cd044b9eb19720be5673a5d` (22,064 bytes).

### Boundary compliance

No runtime implementation change; no ADR amendment; no LRV behaviour change; no generated output hand-edited; no doctrine amendment; no accepted DP deliverable body modified; no commits or tags. The correction set was confined to: one custom page, the implementation register (one reclassification + two dated amendments), two canonical concept-graph source pairs, and the discovery projection.

### Posture

**UNCOMMITTED (G-11/G-12).** AD-DP-1..AD-DP-4 are executed with acceptance checks PASS; they now stand as explicit closure-reconciliation items for AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01 (disposition Section 9). FUTURE-DOC-DP-1..10 are registered. Phase 4 (Closure Assessment) commences against this state.

## §66 — AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01 EXECUTED (PHASE 4)

### Execution record

All twelve mandatory deliverables of the Closure Assessment commission produced and recorded against the post-Phase-3 state (§65):

- `WSG-C1-CAPABILITY-ACCEPTANCE-REGISTER.md` — 13 capability rows verified (not reproduced) against session-log receipts; all verified; no commission awaiting disposition.
- `WSG-C2-WORKSTREAM-EXIT-CRITERIA-MATRIX.md` — WSG-X1..X12 assessed against the charter acceptance theme (Import/Query/Replay/Recover/Inspect/Govern); 11 PASS, X12 CONDITIONAL (preservation pending).
- `WSG-C3-OPERATOR-AND-SDK-ACCEPTANCE-REVIEW.md` — operator surfaces usable/traceable/fail-closed (Zero Silent Gaps, §56); SDK Foundational Usability Layer realised (§12/§15); P5-D complete, P5-R AG-4 gated; deferred SDK surfaces classified, not gaps. Framed against the recent CLI realisation/promotion under WS-F/WS-G.
- `WSG-C4-REPLAY-AND-LINEAGE-PRESERVATION-REVIEW.md` — Registry, Understanding (R1/R2), Tension (both axes, variance NONE), Iceberg (RP-1..4, RH-1..5, IRT-1..32) replay guarantees intact; lineage guarantees intact (F3-FC1, UT-PD-3/4, DP-3/DP-5 corpora); no guarantee lost.
- `WSG-C5-GOVERNANCE-AND-BOUNDARY-COMPLIANCE-REVIEW.md` — no WS-S/WS-I absorption; §43 rescoping honoured; AD-DP-2 correction removed a trust overclaim (boundary-strengthening evidence); P5-R remains gated.
- `WSG-C6-DP-ACCEPTANCE-RECONCILIATION.md` — DP-1..6 accepted under §64 receipt with the scope qualification faithfully carried; four corrective directions reconciled with §65 evidence.
- `WSG-C7-CARRY-FORWARD-AND-FUTURE-CONCERNS-REGISTER.md` — every WS-G carry-forward classified (CF-WSG-1..3 CLOSED; CF-WSG-4/5 STANDING CONSTRAINT; CF-PFR-2 CLOSED; CF-SYN-1 CLOSED; Formulate and the two SDK surfaces DEFERRED · NOT REJECTED / FUTURE AUTHORITY CONSIDERATION; Governance Tension, ISR-1..5 → WS-S; DR-1..10, mesh → WS-I; CF-LRV2-1..3 → future LRV2; X-7/WSF-D1-OD1/SB-8 RESERVED; X-5/X-6/G1 executor-proposed pending confirmation). FUTURE-IPD-001..006 reconciled to consumers. FUTURE-DOC-DP-1..10 reconciled; DP-7/8/9 marked EVIDENCED citing §65 (NOT closed — final closure reserved to the Authority disposition).
- `WSG-C8-DECOR-RECONCILIATION-REPORT.md` — R-17-1..6 and every routed DECOR item given an explicit disposition; constraints (Presence ≠ Influence, thirteen standing pauses, runtime distinction) PRESERVED; no category silently omitted; X-5/X-6/G1 explicitly flagged PRESERVED pending Authority confirmation rather than assumed discharged.
- `WSG-C9-PRESERVATION-AND-COMMIT-POSTURE-ASSESSMENT.md` — full uncommitted inventory of both estates post-`ecos-f17-foundation-preservation-baseline` (§46 Ratification); the post-baseline accepted state has NO preservation anchor; pending-preservation recommendation via a future preservation act following the §46(b) precedent; G-11/G-12 observed (no commit or tag executed).
- `WSG-C10-RESIDUAL-RISK-AND-NEGATIVE-CHECKS.md` — WSG-N1..N10 each with Finding/Evidence/Result/Required action: **10/10 PASS**. WSG-N3's single finding (stale phrase in HISTORICAL `docs-discover-03..06`) is resolved by routing under FUTURE-DOC-DP-4, not silence. WSG-N8 verified: uncommitted work is explicitly NOT claimed as preserved. Seven residual risks recorded, all owned and non-blocking.
- `WSG-C11-FINAL-CLOSURE-RECOMMENDATION.md` — full WSG-G1..G12 gate matrix; exactly one outcome issued: **Outcome B — CONDITIONALLY READY FOR CLOSURE**.
- `WSG-C12-CORRECTIVE-DIRECTION-VERIFICATION.md` — independent per-direction verification of AD-DP-1..4 against their own acceptance checks with §65 execution evidence (shas, regen 2984 pages AT-01..17 PASS, `docs.sh test` 5/0, `registergen -verify` empty diff); all four CORRECTED; final adjudication reserved to the Authority disposition.

### Gate matrix (WSG-G1..G12)

G1 Capability Acceptance PASS · G2 Operator Usability PASS · G3 SDK and Contract Integrity PASS · G4 Replay and Lineage PASS · G5 Governance Boundaries PASS · G6 Documentation Preservation PASS · G7 Corrective Direction Reconciliation PASS (on executed §65 evidence; Authority adjudication outstanding — future-concern registration alone would not have satisfied this gate) · G8 Future Concern Integrity PASS · G9 DECOR Reconciliation PASS · G10 Preservation Governance **CONDITIONAL** (post-baseline work uncommitted; future preservation act recommended) · G11 Tranche Boundary Integrity PASS · G12 Final Closure Recommendation ISSUED.

### Recommendation

**Outcome B: WS-G CONDITIONALLY READY FOR CLOSURE.** Conditions recorded: (1) preservation anchor for the post-baseline accepted state via an authorised preservation act; (2) Authority adjudication of AD-DP-1..4 evidence (WSG-C12); (3) the Authority's disposition of this assessment (including confirmation of executor-proposed DECOR items X-5/X-6/G1 and final closure of FUTURE-DOC-DP-7/8/9). Outcome A becomes available immediately upon execution of the recommended preservation act. No mandatory acceptance condition failed; Outcome C was not warranted.

### Aggregate

`WSG-CL01-ALL_DELIVERABLES.md` regenerated as a byte-faithful concatenation of WSG-C1..C12 via `scripts/regen-wsgcl01-aggregate.py` (run from chorais root). Byte verification: 12 deliverables in order, OK. sha256 `d037fe87ecd8afbd16f410ccdee9f7a51abaf1597a378efd4cbeed0d8c21bc23`, 64,642 bytes.

### Boundary compliance

No runtime implementation change; no ADR amendment; no LRV change; no doctrine amendment; no generated output hand-edited; no accepted deliverable body modified; no commits or tags (G-11/G-12 binding). This assessment produced evidence and a recommendation only; it does not close WS-G.

### Posture

**UNCOMMITTED (G-11/G-12).** Phase 4 complete. Phase 5 pending: the closure recommendation is submitted to the Authority for determination. WS-G remains OPEN pending the Authority disposition.

## §67 — DISPOSITION-01 RECEIPT AND AUTHORITY-ECOS-F-17-WS-G-POST-BASELINE-PRESERVATION-01 EXECUTED (PHASE 5)

### Receipt of the combined Authority package

The executor records receipt of:

- **AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01-DISPOSITION-01** — WS-G Closure Assessment Disposition: assessment ACCEPTED · CLOSED; **Outcome B CONDITIONALLY READY FOR CLOSURE** accepted; gate adjudication WSG-G1..G9 and G11 PASS, **G10 CONDITIONAL** (to be discharged by the preservation act), G12 ACCEPTED; WSG-N1..N10 **10/10 PASS**; AD-DP-1..4 adjudicated **ACCEPTED · COMPLETE** (§4); FUTURE-DOC-DP-7/8/9 **CLOSED** (§5); FUTURE-DOC-DP-4 remains **PRESERVED · PRIORITY CONCERN**; X-5/X-6/G1 adjudicated **PRESERVED · RESERVED FOR FUTURE AUTHORITY CONFIRMATION** (§6.1 — continued registration confirmed; underlying substance not approved or authorised); WS-I ownership reconciliation confirmed (§7); preservation condition **WSG-CLOSE-P1** established (§8); final status **ACCEPTED · CONDITIONAL CLOSURE READINESS**.
- **AUTHORITY-ECOS-F-17-WS-G-POST-BASELINE-PRESERVATION-01** — Three-Repository Preservation Act: APPROVED FOR EXECUTION with explicit G-11/G-12 override for the authorised preservation operations only (stage approved changes; create preservation commits; create annotated preservation tags; push authorised commits and tags; record SHAs and tag references) across Lattice, Chorais and the Lattice Website, subject to mandatory pre-commit inventory (§5), explicit exclusions (§6), the controlled execution sequence P-1..P-5 (§7), and website publication verification (§8).

This receipt constitutes Closure Assessment Phase 5 submission-adjacent recording; the assessment itself remains ACCEPTED · CLOSED and WS-G closure remains a separate future Authority act.

### WS-I ownership traceability annotation (Disposition §7)

Per CLOSURE-ASSESSMENT-01-DISPOSITION-01 §7, the following annotation is recorded (in the session-log only; no historical SCD record body is rewritten):

> Any historical reference in the WS-G corpus (including SCD deliverables and their aggregates) assigning distributed-registry, mesh or cross-system realisation to ECOS-I shall be interpreted through the subsequently ratified WS-I charter and clarification. The authoritative ownership is: **ECOS-F WS-I — Initial Distributed Registry, Proof-of-Concept Mesh, Cross-System Call Semantics**, while **ECOS-I — Chorais Identity & Trust** remains unchanged. Future ECOS-wide mesh standardisation remains reserved to the RC Programme. Historical SCD records are preserved unchanged; this annotation is the traceability bridge of record.

### FUTURE-DOC register closure update (Disposition §5)

`.fugue/future/ecos/FUTURE-DOC-wsg-documentation-concerns.md` updated: **FUTURE-DOC-DP-7, DP-8 and DP-9 → CLOSED**, each with closure evidence citing the corrective execution (§65), WSG-C12 verification, and the AD-DP-1..4 ACCEPTED · COMPLETE adjudication (CLOSURE-ASSESSMENT-01-DISPOSITION-01 §4/§5). Allocation summary rows and detail sections updated; consumption-classes section annotated. All other concerns retain their recorded consumers and consumption conditions; **FUTURE-DOC-DP-4 remains PRESERVED · PRIORITY CONCERN** and does not reopen the accepted corrective work. Register sha256 after update: `c9e49d5c55e63c86b1cf52db33e77684ef85c652a80ca3f409016399a69b16a4` (prior `89b1c024…b47`).

### Phase P-1 — Inventory (per repository)

Working-tree status, branch, HEAD, prior anchor and staging allowlists produced for all three repositories before any staging (instrument §5). Every proposed file attributed to an accepted commission, disposition or session-log §; unattributable files excluded and disclosed (below). No broad staging command used; all staging by explicit path.

### Phase P-2 — Verification

- **Lattice:** `go build ./...` OK; `go vet ./...` OK; `go test ./internal/... ./sdk/... ./cmd/lattice/...` — 40 packages ok; `go run ./cmd/registergen -verify` — PASS (empty diff).
- **Chorais:** `scripts/regen-wsgcl01-aggregate.py` — 12/12 byte-verified, WSG-CL01 sha `d037fe87…bc23` unchanged; `scripts/regen-dp01-aggregate.py` — 12/12, WSG-DP01 sha `430ea7d9…61fa` unchanged; session-log continuity §63→§66 intact.
- **Website:** `./docs.sh test` — 5/0; `./docs.sh regenerate` — 2,997 pages, 58 concepts, 36,630 uncertainty units, AT-01–AT-17 Pass; **regeneration verified deterministic** (two consecutive runs produce identical status, md5 `63257378cc0b94d1220282cb7f29642e`).
- **Website regeneration delta diagnosed and resolved:** the working-tree status count change 3010 → 3023 between the §65-era regen and this preservation's rerun is fully explained by **13 new generated evidence pages for the 13 Chorais sources created after the §65 regen — WSG-C1..C12 and WSG-CL01-ALL_DELIVERABLES.md** (uncertainty units 36,525 → 36,630, +105; pages 2,984 → 2,997). All 13 are sanctioned pipeline output attributable to the accepted Closure Assessment; folded into the allowlist and disclosed.
- **§8 content greps (pre-commit):** trust.html no-overclaim classification present; structural-absence.html governed-Exchange reconciliation with preserved exclusions present; what-lattice-cannot-do.html corrected recovery distinction present; command-reference.html governed exchange command present. All PASS.

### Phase P-3/P-4/P-5 — Commits, annotated tags, pushes

**Lattice (PS-1) — COMPLETE.** Staged exactly 31 paths (13 modified runtime/register/graph sources; 12 `internal/iceberg/*`; `internal/synthesis/tension.go`+test; `sdk/pathfinder.go`+test; `sdk/synaptic.go`+test). Commit `d50c2f8dbe7d3ee4223169419e139dd0e8be8c75` `preserve(ecos-f17): accepted WS-G runtime baseline` (31 files, +6,281/−60). Annotated tag `ecos-f17-wsg-accepted-preservation-baseline` → d50c2f8 (tag object `902c1dff1305fe92f43ea10642c8994d14f010f0`). Push to `git@github.com-fig:chorais/lattice.git`: `1374f10..d50c2f8 main` + new tag; `git ls-remote` verified (head, tag, peeled all resolve). Push carried the previously unpushed baseline commit 9528d12 (accepted work, already tagged) — expected and disclosed.

**Lattice Website (PS-3) — COMPLETE.** Staged exactly 3,021 paths (12 modified custom pages; 3,009 generated — 2,675 modified tracked + 334 new evidence pages). Commit `583d458796e8708f45d0a17cbaa330e56c572741` `docs(ecos-f17): publish accepted Lattice documentation` (+337,474/−65,349). Annotated tag → 583d458 (tag object `3cdc877ac1ecbbbd91af029a9a3ad6e437f1c372`). Push to `git@github.com-fig:chorais/website.git`: `14ff9d7..583d458 main` + new tag; ls-remote verified.

**Chorais (PS-2) — COMMIT/TAG/PUSH executed after this entry; SHAs recorded in the evidence addendum below** (the record is contained in the commit whose SHA it records; §46(b) precedent). Verification, inventory and staging were completed before commit; aggregates byte-verified; session-log continuity maintained.

**Website publication verification (instrument §8):** established workflow `.github/workflows/pages.yml` (Deploy to GitHub Pages, on push to main) ran for 583d458 — run `48914943997` **completed / success**; companion `pages build and deployment` run `48914942326` **completed / success**. Live verification against `https://chorais.dev` (CNAME): corrected trust classification and corrected recovery distinction both served. Publication status: **DEPLOYED AND VERIFIED**.

**Exclusions (disclosed, none staged):** Lattice — `design-concerns/additional-assets/`, interview-session scratch (14 files), tension-preparation scratch, 3 design PNGs, root `scripts-{d04,pfr,pfr2,rr,syn,synaptic}/` scratch dirs. Chorais — `.fugue/work/tranche-candidates/**`, `.playwright-mcp/`, `audit/`, root screenshot PNGs, `website/.nojekyll` stray. Website — `lattice/site.css` and `lattice/generated/assets/site.css` (2-line whitespace delta unattributable to accepted scope; the generated copy's only delta mirrors the excluded source edit; no rendering effect).

### Deliverable

`WSG-PRES-D1-THREE-REPOSITORY-PRESERVATION-EVIDENCE-RECORD.md` recorded in this directory: full per-repository commit SHA / tag / push result / verification table, staged and excluded manifests, publication evidence, PRES-G1..G10 gate table (Chorais rows adjudicated in the addendum), provenance per commit, and residual items.

### Boundary compliance

Commits, tags and pushes executed strictly within the PS-1/PS-2/PS-3 scopes and the P-1..P-5 sequence of the Preservation Act. No force push; no history rewrite; no unrelated branch push; no tag moved or overwritten; no unauthorised repository touched. No runtime change, ADR amendment, LRV change, doctrine amendment, accepted deliverable body modification, or generated-output hand-edit occurred under this act. Historical records preserved unchanged; the WS-I annotation recorded here only.

### Posture

**PRESERVATION EXECUTED.** Lattice and Website: committed, tagged, pushed, remote-verified; Website publication deployed and live-verified. Chorais: preservation commit/tag/push executed immediately after this entry; its SHA and tag recorded in the §67 addendum (second evidence-record commit). WSG-CLOSE-P1 discharge evidence: complete pending the addendum. **WS-G remains OPEN pending the Authority's final closure act**; this act does not close WS-G, ECOS-F:17, or commence WS-S or WS-I.

### §67 Evidence addendum — Chorais preservation SHAs (second evidence-record commit)

Per the §46(b) precedent ("Record preservation baseline SHAs"), the Chorais preservation commit necessarily precedes the recording of its own SHA. This addendum records the completed PS-2 evidence:

- **Preservation commit:** `48e16ba016502d0870dd4fbcb97e70fe5d7dfd66` — `preserve(ecos-f17): accepted WS-G programme record` (116 files staged: Tranche-17 directory — Closure Assessment deliverables WSG-C1..C12 + WSG-CL01 aggregate, DP deliverables + WSG-DP01 aggregate, session-log through §67, WSG-PRES-D1 initial record — plus 2 FUTURE-DOC registers, 11 regeneration scripts).
- **Annotated tag:** `ecos-f17-wsg-accepted-preservation-baseline` — tag object `a6c79c129b7df54bd382c66441dbbab9b883a15f` → `48e16ba0`. Tag created new; no existing tag moved or overwritten.
- **Push result:** SUCCESS — `8548864b..48e16ba0 main` + `[new tag]` to `git@github.com-fig:chorais/chorais.git`. Remote verified via `git ls-remote`: head = `48e16ba0`, tag = `a6c79c12`, peeled = `48e16ba0`. The push carried the previously unpushed foundation baseline commit `d20827f4` (tagged accepted work) — expected and disclosed.
- **Staged:** 116 paths, all attributed to accepted scope (Disposition-01 receipt, Preservation Act execution, §63/§66 aggregates, §67 record). **Excluded and disclosed (none staged):** `.fugue/work/tranche-candidates/**`, `.playwright-mcp/`, `audit/`, root screenshot PNGs, stray `website/.nojekyll`.
- **WSG-PRES-D1:** completed in this addendum commit with Chorais rows finalised; **PRES-G1..G10 all PASS**; PRES-G10 records **WSG-CLOSE-P1 DISCHARGED**.
- **Posture:** three-repository preservation **COMPLETE** (Lattice `d50c2f8`, Chorais `48e16ba0`, Website `583d458`; all tagged, pushed, remote-verified; Website publication deployed and live-verified). **WS-G remains OPEN** pending the Authority's separate final closure act; this act does not close WS-G, ECOS-F:17, or commence WS-S or WS-I.

## §68 — Cross-programme instrument receipt: ECOS-F:15-bound WS-D preservation acceptance and WS-E opening commission — STOP AND RETURN

Cross-programme additive entry under the D-ACT precedent. The ECOS Authority (figurativelycthulhu) issued two instruments bound to the **closed** programme ECOS-F:15 Understanding Realisation, received and processed under F:17's active-tranche discipline. No ECOS-F:15 record was reopened, rewritten, or modified; no ECOS-F:17 workstream state changed.

### Instruments received and filed verbatim

1. `AUTHORITY-ECOS-F-15-WS-D-PRESERVATION-ACCEPTANCE-01` — WS-D Preservation Acceptance and Successor Handoff.
2. `AUTHORITY-ECOS-F-15-WS-E-OPENING-AND-BEHAVIOUR-REALISATION-READINESS-01` — WS-E Historical Scope, Behaviour Architecture, Dependency Reconciliation and Implementation Readiness (read-only opening; deliverables WSE-D1..D14; gates WSE-G01..G18).

Both filed verbatim with additive filing-note footers at:

- `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-WS-D-PRESERVATION-ACCEPTANCE-01.md`
- `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-WS-E-OPENING-AND-BEHAVIOUR-REALISATION-READINESS-01.md`

### Verified material conflict — §15 stop condition triggered

Pre-execution verification of the WS-E commission against the authoritative record established that the instruments' framing ("Predecessor: WS-D… WS-E next implementation workstream, NOT OPENED BY THIS ACT") contradicts six months of recorded programme history:

- **WS-D preservation was already executed and accepted 2026-12-06**: `tranche-map.md` line 11067 (`:15-ws-d-preservation`; Lattice commit `47facab`, 234 files / 30,210 insertions); commits `47facab` (lattice) and `b0ebbbde` (chorais) exist in both repository histories.
- **WS-E is already COMPLETE · ACCEPTED · CLOSED · PRESERVED within ECOS-F:15**: `AUTHORITY-ECOS-F-15-WS-E-CLOSURE-AND-PRESERVATION-01.md` (APPROVED) of record at `ECOS-F/`; `tranche-map.md` lines 11333–11340 (§184) record all domains Realised, the eight behavioural workstreams preserved, evolution-layer commits across both repos (lattice `eceb301`, chorais `611318a8`), and adoption of **WS-E-9 NOT JUSTIFIED** ("any future behaviour capability requires new programme-level justification"); WS-E-1..8 commission/review/disposition chain filed of record (§§5–7 adoptions at line 11458).
- **ECOS-F:15 is CLOSED**: `tranche-map.md` line 11878 (§248 Tranche-15 LRV COMPLETE · ACCEPTED · CLOSED) and line 11880 (§249 reconciliation; chorais closure commit `9ada5629`). F:16 is CLOSED (`prior-tranche.md`). F:17 is the sole OPEN · ACTIVE tranche.
- **LRV R-6 routing**: "WS-E-* re-execution → WS-S" (`tranche-map.md` line 11686).
- F:17's A2 opening of record states **WS-S ACTIVE** (not "DEFERRED" as the instrument supposes); WS-S is not yet commenced, but its activation status of record contradicts the instrument's successor framing.
- Zero hits in both repositories for either new instrument name — no reopening or supersession of the closed WS-E record exists of record.

This triggers the WS-E commission's own **§15 first stop condition: "Historical Authority instruments conflict materially."** Executing §16's directive to "Record WS-E as OPEN FOR ASSESSMENT AND PLANNING ONLY" would constitute retrospective rewriting of an accepted closure, which is prohibited.

### Stop-and-return record

Filed at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-15-WS-E-OPENING-EXECUTION-STOP-AND-RETURN-01.md` — full evidence with exact locators, conflict matrix C-1..C-8, and three smallest-corrective options returned to the Authority:

- **Option A — WITHDRAW** both instruments (status quo: WS-E remains CLOSED · PRESERVED).
- **Option B — REFRAME** as a successor-scoped instrument consistent with WS-E-9 and LRV R-6 (e.g. WS-S-scoped or F:17 programme-level commission for a new behaviour capability).
- **Option C — REOPEN WITH SUPERSESSION AUTHORITY**: an explicit instrument naming its relationship to the closed WS-E record, owning programme, and the WS-E-9 programme-level justification.

WSE-D1..D14 were **NOT produced**. WS-D acceptance §1–§3 content is consistent with the preserved WS-D record and is acknowledged of record via the stop document; WS-D §4/§5 successor clauses and the WS-E status recording were **not executed**. R-3 `compareValues()` and QF-OB-1 remain **MONITOR** (preserved, not promoted). WS-G remains OPEN pending final closure; WS-S remains uncommenced.

### Posture

**NO ECOS-F:17 STATE CHANGE.** No commits in either repository (chorais HEAD `6217047b…`, lattice HEAD `d50c2f8`); no remote push in either repository; no `.fugue/work/` population; no new record classes; all records additive and attributable. ECOS-F:15 records untouched. **Return to Authority: selection among Options A / B / C.**

## §69 — Authority Option A WITHDRAWAL EXECUTED: conflicting ECOS-F:15 instruments withdrawn; ECOS-F:17 remains OPEN AND ACTIVE; Chorais MVP is the immediate implementation priority

The Authority determined **Option A — WITHDRAW**, with an explicit cross-programme sequencing disposition, and accepted the §68 stop-and-return. Instrument filed VERBATIM at:

- `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-WS-E-WITHDRAWAL-AND-MVP-PRIORITY-DETERMINATION-01.md` (with additive Executor filing note recording §11 execution)

### Determinations of record (disposition §12)

- **D-1** the WS-E stop-and-return (`ECOS-F-15-WS-E-OPENING-EXECUTION-STOP-AND-RETURN-01.md`) is ACCEPTED.
- **D-2** both conflicting ECOS-F:15 instruments WITHDRAWN AS TO OPERATIVE EFFECT (originals remain in history, text unchanged, additive withdrawal annotations appended to both files).
- **D-3** historical WS-D and WS-E acceptance remain VALID AND PROTECTED (WS-D commits lattice `47facab` / chorais `b0ebbbde`; WS-E-9 programmatic-justification requirement stands).
- **D-4** ECOS-F:15 and ECOS-F:16 remain CLOSED; no retrospective amendment authorised.
- **D-5** ECOS-F:17 remains **OPEN AND ACTIVE — PAUSED, NOT DORMANT**: implicitly paused because it is not the current tranche of activity (MVP is). Sequencing decision, NOT a lifecycle transition (§5). No existing F:17 commission cancelled, discharged or modified.
- **D-6** WS-S and WS-G retain their existing authoritative states (WS-S ACTIVE, uncommenced; WS-G OPEN pending final closure).
- **D-7** Chorais MVP Execution Realisation (CHORAIS-MVP-ER-01) is the **IMMEDIATE IMPLEMENTATION PRIORITY** — continue already commissioned MVP work through remaining authorised workstreams and final acceptance.
- **D-8/D-9** existing MVP commissioning and governance restrictions binding; further ECOS-F implementation decisions DEFERRED until MVP closure without lifecycle change.
- **D-10** ECOS-G opening AUTHORITY-RESERVED (post-MVP review per §7; no outcome predetermined).
- **D-11** R-3 `compareValues()` and QF-OB-1 remain MONITOR.
- **D-12** no programme, tranche or workstream opened, closed, suspended, made dormant or transferred.
- **D-13** no implementation, publication or remote-push authority granted.

### Recording executed (disposition §11)

Withdrawal annotations appended additively to both withdrawn instrument files; withdrawal status recorded as refresh-457 log entry in `.fugue/programmes/INDEX.md` (no row change — D-12); additive sequencing notes in `.fugue/state/ecos/active-tranche.md` (F:17 working state) and `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` (MVP working state) plus the MVP session log. Stop-and-return preserved unchanged. ECOS-F:15/16 records untouched.

### Posture

**ECOS-F:17: OPEN · ACTIVE-TRANCHE — implicitly paused (MVP is the current tranche of activity); no lifecycle change; no WS-G or WS-S commission change; WS-G closure act and WS-S commencement remain pending with the ECOS Authority post-MVP.** MVP-side continuation of record: CHORAIS-MVP-ER-01 ACTIVE — EMR-II-A implemented and awaiting the Authority's EMR-II acceptance determination and the separately-issued two-entry XM8 re-freeze (`AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-A-XM8-REFREEZE-01`); remaining MVP workstreams under their established R-17-4 serial commissioning. No commits (chorais HEAD `6217047b…`, lattice HEAD `d50c2f8`); NO remote push; no `.fugue/work/` population; all records additive and attributable.

## §70 — AUTHORITY-ECOS-F-17-RESUMPTION-AND-GOVERNANCE-RECONCILIATION-01 EXECUTED: ECOS-F:17 RESUMED FOR GOVERNANCE AND REMAINING-WORK ASSESSMENT (2026-12-24)

Following the recorded formal MVP closure (CHORAIS-MVP-ER-01 CLOSED / GREEN WITH CARRIED QUALIFICATIONS, MVP-CL-01..10 = 10/10 PASS, closure commit `1c073967`, INDEX refresh 463), the Authority retransmitted Instrument B VERBATIM into the ECOS-F execution conversation (retransmission, not a new issuance or amendment) and directed its execution.

**Recording:** instrument recorded verbatim at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-17-RESUMPTION-AND-GOVERNANCE-RECONCILIATION-01/INSTRUMENT-RECORDED-VERBATIM-01.md` (receipt header notes retransmission provenance and recording context).

**Entry conditions (B2) — 7/7 VERIFIED:** MVP closure verified and committed (`1c073967`); carried qualifications and 21-concern successor routing preserved without activation; ECOS-F:17 current governing tranche (active-tranche.md :7-10); no later ECOS-F act supersedes (WS-E withdrawal D-5/D-7/D-9/D-10 remain governing; refresh 463 declares resumption eligible); repository/Fugue states reconciled (chorais clean, 21 scratch preserved; lattice `d50c2f8` == origin at the accepted preservation tag, 27 scratch entries only); thirteen standing pauses binding (active-tranche.md :59-64).

**Recorded determination (dated supersession):** **ECOS-F:17: RESUMED FOR GOVERNANCE AND REMAINING-WORK ASSESSMENT.** The D-5 sequencing pause (paused-not-dormant while MVP was the current tranche of activity) is LIFTED FOR GOVERNANCE, ASSESSMENT AND COMMISSIONING ACTIVITY ONLY. This is NOT a general implementation release: no new Lattice implementation; completed WS-G work not reopened; ECOS-F:18 not opened; WS-S not activated beyond ACTIVE-uncommenced; ECOS-G not opened; certified/protected surfaces, security policy and admission contracts unchanged; deferred MVP successors NOT activated.

**Gates:** EF-R-01..08 = **8/8 PASS** — full gate matrix with evidence at `AUTHORITY-ECOS-F-17-RESUMPTION-AND-GOVERNANCE-RECONCILIATION-01/RESUMPTION-EXECUTION-RECORD-01.md`.

**Recording executed (additive, dated):** active-tranche.md new dated-supersession section (prior sections preserved verbatim); tranche-map additive bullet `:17-resumption-01`; INDEX refresh 464 (ECOS row unchanged — lifecycle state unchanged); this session-log §70.

**Posture: ECOS-F:17 RESUMED FOR GOVERNANCE AND REMAINING-WORK ASSESSMENT** — WS-G OPEN pending final Authority closure act; WS-S ACTIVE · uncommenced (ECOS-F:18); ten FUTURE-DOC concerns registered (DP-7/8/9 CLOSED, DP-4 PRIORITY PRESERVED); ECOS-F:18 NOT opened; ECOS-G NOT opened/chartered; no implementation released. Next: AUTHORITY-ECOS-F-17-STATE-OF-PLAY-AND-CLOSURE-REMAINDER-ASSESSMENT-01 (Instrument C) execution. Recording commit executed with exact per-path staging (commit SHA of record in the Authority return and commit message); NO remote push; STOP at Authority review after the combined return.

## §71 — AUTHORITY-ECOS-F-17-STATE-OF-PLAY-AND-CLOSURE-REMAINDER-ASSESSMENT-01 EXECUTED: EVIDENCE-ONLY STATE-OF-PLAY ASSESSMENT COMPLETE — VERDICT GREEN — OPTION F-A RECOMMENDED (2026-12-24)

**Instruments in force:** AUTHORITY-ECOS-F-17-STATE-OF-PLAY-AND-CLOSURE-REMAINDER-ASSESSMENT-01 (Instrument C, retransmitted verbatim, recorded with both binding addenda at `ECOS-F/AUTHORITY-ECOS-F-17-STATE-OF-PLAY-AND-CLOSURE-REMAINDER-ASSESSMENT-01/`) — executed EVIDENCE-ONLY per §B3/§C9 after Instrument B resumption (§70, commit `9bbb164c`).

**Deliverables filed** at `Tranche-17-Applications-Trust/` (EF-D1..D8 + checklist, 9 files):

- `ECOS-F17-STATE-OF-PLAY-BASELINE-AND-TRANCHE-INVENTORY-01.md` — EF-D1: ECOS-F baseline; F:2..F:14 CLOSED·PRESERVED, F:15 CLOSED→LATTICE REALISED, F:16 CLOSED→UNDERSTANDING OPERATIONALISED, F:17 ACTIVE, F:18 NOT OPENED.
- `ECOS-F17-WSG-RECONCILIATION-01.md` — EF-D2: every commissioned WS-G capability accepted of record; WS-G CLOSE-READY (governance recording only remains).
- `ECOS-F17-WSG-DECISION-REGISTER-01.md` — EF-D3: WSG-C11 ACCEPTED (Outcome B); G10 CONDITIONAL→DISCHARGED (PRES-G1..G10 10/10); AD-DP-1..4 each ACCEPTED·COMPLETE (registergen re-verified live: PASS, empty diff); standing CF-WSG-4/5 binding; routed CF-LRV2-1..3, CF-PFR-1→WS-S, ISR-1..5→WS-S, DR-1..10→WS-I; reserved X-7/WSF-D1-OD1/SB-8; X-5/X-6/G1 PRESERVED·RESERVED FOR FUTURE AUTHORITY CONFIRMATION (disposition §6.1).
- `ECOS-F17-WSS-F18-BOUNDARY-01.md` — EF-D4: WS-S NONE implemented, ACTIVE·uncommenced, ECOS-F-owned, ECOS-F:18 routing verified intact (RATIFICATION-01 SD-2; triple-confirmed); dependency sets recorded (ISR-1..5, CF-PFR-1, DP-6, DP-10, OSSD-D5 trust matrix); WS-I also F:18 (charter ratified, §51–54); ECOS-F:18 NOT opened.
- `ECOS-F17-LATTICE-READINESS-MATRIX-01.md` — EF-D5 (Addendum B binding artefact): **Feature READY** (LR-F01..08, 8/8); **Service GOVERNANCE-GATED** (S01/S03/S04/S08 PASS; S02/S05/S06/S07 missing — network exposure deliberately absent per P5-R/OSSD-RA; no ListenAndServe/net server in cmd/sdk, verified; no Version constant in sdk.go — stated, not fabricated); **Security GOVERNANCE-GATED** (SEC04 admission gate, SEC05 journal provenance, SEC06 WS-7 typed errors, SEC08 routing PASS; SEC01–03 = WS-S/F:18; SEC07 N/A); **Client PARTIAL** (C01/C03..C08 PASS; C02 missing Chorais-to-Lattice client = successor dependency, ECOS-G candidate — does not block F:17 closure). No invented percentages.
- `ECOS-F17-REMAINING-WORK-AND-CLOSURE-OPTIONS-01.md` — EF-D6: F:17 remaining = final WS-G closure act (governance recording) + DP-4 phase decision (FUTURE-DOC-DP-4 PRIORITY PRESERVED, Authority decision point); F:18 = WS-S + WS-I + DP-6/DP-10 + ISR/CF-PFR/DR consumption; successor = ECOS-G client integration, RC reservations, MVP successors NOT activated, X-5/X-6/G1 reserved. **Genuine F:17 closure blockers: NONE.** F-A recommended; F-B rejected (premise false — no F:17 implementation obligation); F-C rejected (redundant — boundary already ratified).
- `ECOS-F17-CLOSURE-SEQUENCE-RECOMMENDATION-01.md` — EF-D7: Step 1 final WS-G closure act (smallest next commission; executor recording only); Step 2 ECOS-F:17 tranche closure/preservation commission with DP-4 phase decision surfaced; Step 3 F:18 opening Authority-reserved, no timing recommended. Decision register D-1..D-6.
- `ECOS-F17-PRESERVATION-AND-RECORDING-EVIDENCE-01.md` — EF-D8: commits of record (`1c073967` MVP closure, `9bbb164c` resumption, this §71 commit — SHA in the Authority return); lattice `d50c2f8` == tag `ecos-f17-wsg-accepted-preservation-baseline` untouched; scratch manifests (21 chorais, 27 lattice); NO-push evidence.
- `ECOS-F17-STATE-OF-PLAY-ASSESSMENT-CHECKLIST-01.md` — Addendum A: **EF-CK-01..36 = 36/36 dispositioned (32 PASS / 4 PARTIAL / 0 FAIL / 0 BLOCKED)**; PARTIAL items EF-CK-16, EF-CK-17, EF-CK-22, EF-CK-23 — all deliberate ratified deferrals (WS-S / P5-R / F:18) with destinations and next actions.

**Gate matrix:**

- **EF-AC-01..12 (Instrument C acceptance gates): 12/12 PASS** — baseline verified (EF-AC-01); inventory produced (02); WS-G reconciled (03); WSG-C11/G10/AD-DP dispositioned (04); WS-S/F:18 boundary verified (05); feature/service/security readiness assessed (06/07/08); remaining work and blockers identified — none (09); F-A/F-B/F-C compared (10); protected surfaces and standing governance preserved (11); evidence, recording and STOP completed (12).
- **ADD-AC-01..08 (Addendum B acceptance gates): 8/8 PASS** — 36/36 checklist items dispositioned (01); 32/32 readiness criteria dispositioned (02); four independent evidence-based ratings (03); governance-gated distinguished from implementation failures (04); F:17/F:18/successor boundaries established (05); closure blockers distinguished from successor dependencies (06); no protected-surface or security-policy change (07); complete evidence, recording and Authority STOP (08).
- **Addendum B criteria: 32/32 dispositioned** — LR-F 8/8 PASS; LR-S 4/8 PASS + 4 gated; LR-SEC 4/8 PASS + 3 routed-to-WS-S + 1 N/A; LR-C 7/8 PASS + LR-C02 successor dependency.

**Live verification (read-only; lattice `d50c2f8` == annotated tag `ecos-f17-wsg-accepted-preservation-baseline`, tracked tree clean, untouched):** `go build ./...` exit 0; `go vet ./...` exit 0; `go test ./internal/... ./sdk/... ./cmd/lattice/...` = 53 pkgs ok, 0 FAIL, 1,290 test functions (skip enumeration not captured — run without `-v`; recorded honestly, no skip total invented); `go run ./cmd/registergen -verify` = REGENERATION GATE: PASS (empty diff), exit 0. Chorais posture: HEAD `9bbb164c` pre-staging, tracked tree clean, 21 pre-existing scratch entries preserved untouched.

**Verdict: GREEN** (evidence-only assessment per Addendum A §A3) — no unexplained missing evidence; no unclassified F:17 obligation; no unauthorised protected-surface change; every incomplete capability destinationed; closure blockers explicitly none; every Authority decision surfaced (EF-D7 D-1..D-6). GREEN does not assert Lattice is fully implementation-ready: Service and Security are GOVERNANCE-GATED (deliberate ratified design boundaries), Client is PARTIAL (successor dependency).

**Non-effects (binding):** no ECOS-F product implementation; no ECOS-F:18 opening; no ECOS-G opening or chartering; no WS-S activation; no Lattice modification (read-only verification only); no pin, certified-surface, protected-surface, security-policy or admission-contract change; thirteen standing pauses UNLIFTED; MVP successors NOT activated; MVP-lane records untouched (lane discipline preserved).

**Recording executed:** 9 deliverable files + this §71; INDEX refresh 465 (ECOS row unchanged — evidence-only, no lifecycle change); tranche-map additive bullet `:17-state-of-play-01`. Recording commit executed with exact per-path staging (commit SHA of record in the Authority return); NO remote push; **STOP at Authority review.**

## §72 — AUTHORITY REVIEW OF THE STATE-OF-PLAY ASSESSMENT RECORDED: ASSESSMENT ACCEPTED GREEN — OPTION F-A RATIFIED — WS-G CLOSURE-READY ACCEPTED — DP-4 RETAINED PRESERVED (2026-12-24)

**Review receipt:** the Authority (figurativelycthulhu) reviewed the completed state-of-play assessment (commit `ed89851f`). The review is recorded verbatim at `Tranche-17-Applications-Trust/AUTHORITY-REVIEW-STATE-OF-PLAY-ASSESSMENT-RECEIPT-01.md`, with executor receipt determinations. **This section records the review; it does not close WS-G, does not close ECOS-F:17, and opens nothing.**

**Authority determinations of record:**

1. **Assessment ACCEPTED GREEN** — Instrument B 8/8; Instrument C EF-AC-01..12 12/12; ADD-AC-01..08 8/8; EF-CK-01..36 36/36 dispositioned; readiness criteria 32/32 dispositioned; zero unexplained drift; zero F:17 closure blockers. Governance resumption accepted.
2. **Lattice readiness accepted as assessed** — Feature READY (forward responsibility: accepted WS-G capability baseline); Service GOVERNANCE-GATED (P5-R/F:18); Security GOVERNANCE-GATED (WS-S/F:18); Client integration PARTIAL (future ECOS-G consideration). Binding distinction: accepted feature capabilities are ready, but Lattice is not yet a fully network-accessible, secured service; the missing Chorais-to-Lattice client remains a separately governed successor dependency. Does not prevent F:17 closure.
3. **WS-G CLOSURE-READY accepted** — WSG-C11 Outcome B, WSG-CLOSE-P1 discharge, G10 verification, WSG-N1..N10, AD-DP-1..4, DP-1..DP-6, and existing preservation/reserved DECOR obligations all accepted. WS-G requires **governance closure recording, not further implementation**. **WS-G is NOT closed by this review.**
4. **Option F-A RATIFIED** — ECOS-F:17 closes after recording WS-G's final closure and preserving the established transition into F:18. F-B rejected (no outstanding F:17 product implementation); F-C rejected (F:18 transfer already ratified).
5. **DP-4 determination** — RETAIN AS A PRESERVED FUTURE DOCUMENTATION OBLIGATION: FUTURE-DOC-DP-4 remains visible and assigned to its established successor governance; shall not reopen WS-G or prevent F:17 closure; a sequencing determination, not a completeness claim.
6. **Recommended sequence** — (1) AUTHORITY-ECOS-F-17-WSG-FINAL-WORKSTREAM-CLOSURE-01, recording-only closure commission, no Lattice product changes, STOP at closure recording return; (2) ECOS-F:17 Tranche Closure (verify WS-G closure, reconcile F:17 obligations, preserve WS-S/WS-I transfers to F:18, record DP-4 disposition, close F:17 with carried successor obligations, STOP at Authority review); (3) ECOS-F:18 Opening — prepared only after F:17 closure; **not authorised by this review**.
7. **Binding routing unchanged** — WS-S → F:18 Trust Fabric; WS-I → F:18 Distributed Registry and Mesh; P5-R service exposure governance-gated; DP-6/DP-10 successor obligations; X-5/X-6/G1 reserved DECOR concerns; FCQR and thirteen standing pauses; ECOS-G not opened/chartered; MVP successor concerns preserved without activation. No service, security, client integration or provider implementation is released.

**Executor governance note (binding rule applied):** the named next act AUTHORITY-ECOS-F-17-WSG-FINAL-WORKSTREAM-CLOSURE-01 is recommended for issuance, but its complete operative instrument text has not been retransmitted to the executor. Per the binding rule of record (Zed must possess the complete operative instrument text before recording or executing an instrument; an Authority direction does not substitute for the instrument), the executor records this review, reconciles the planning posture, and **STOPS awaiting issuance of the closure instrument's full verbatim text**. The Authority return of record requests the verbatim instrument text.

**State reconciliation executed (additive, dated):** active-tranche.md dated additive section (prior sections preserved verbatim); tranche-map additive bullet `:17-authority-review-01`; INDEX refresh 466 (ECOS row unchanged — review recorded, no lifecycle change); this §72. Planning posture now: **WS-G CLOSURE-READY (not closed); ECOS-F:17 ACTIVE — CLOSURE READY AFTER WS-G (not closed); ECOS-F:18 NOT opened; ECOS-G NOT opened/chartered; WS-S ACTIVE·uncommenced; thirteen standing pauses UNLIFTED.**

**Non-effects (binding):** no ECOS-F product implementation; no service/security/client-integration/provider implementation released; no pin, certified-surface, protected-surface, security-policy or admission-contract change; no WS-S activation; no ECOS-F:18 opening; no ECOS-G opening or chartering; MVP successors NOT activated; MVP-lane records untouched.

**Recording commit executed with exact per-path staging** (commit SHA of record in the Authority return); NO remote push; **STOP at Authority review — awaiting verbatim issuance of AUTHORITY-ECOS-F-17-WSG-FINAL-WORKSTREAM-CLOSURE-01.**

## §73 — AUTHORITY-ECOS-F-17-WSG-FINAL-WORKSTREAM-CLOSURE-01 EXECUTED: WS-G CLOSED / GREEN WITH CARRIED SUCCESSOR OBLIGATIONS (2026-12-24)

**Determination: WS-G: CLOSED / GREEN WITH CARRIED SUCCESSOR OBLIGATIONS.** The instrument, retransmitted verbatim and recorded under its official identity (ISSUED / OPERATIVE; recording-only closure commission, no Lattice product changes), was executed as a governance closure recording. Entry conditions §2 verified **10/10 VERIFIED**: HEAD `c25269c4` == the Authority-review commit itself with `c25269c4..HEAD` empty; `ed89851f` confirmed ancestor; WS-G commission/disposition chain complete (WS-G opening → capability dispositions → DP disposition → WSG-C1..C12 closure assessment + `WSG-CL01-ALL_DELIVERABLES.md` → closure-assessment disposition → preservation act); WSG-C11 Outcome B ACCEPTED; WSG-CLOSE-P1 DISCHARGED (WSG-PRES-D1; PRES-G1..G10 10/10; pushes remote-verified — chorais `48e16ba0`+`5ddbb88c`, lattice `d50c2f8`, website `583d458`; shared tag `ecos-f17-wsg-accepted-preservation-baseline`); G10 accepted; AD-DP-1..4 ACCEPTED · COMPLETE; DP-1..6 ACCEPTED · COMPLETE; reservations and successor concerns recorded (CF-WSG-4/5 standing; CF-LRV2-1..3, CF-PFR-1→WS-S, ISR-1..5→WS-S, DR-1..10→WS-I routed; X-7, WSF-D1-OD1, SB-8 reserved; X-5/X-6/G1 PRESERVED · RESERVED; FUTURE-DOC DP-7/8/9 CLOSED, DP-4 PRIORITY PRESERVED); no material evidence or protected-surface conflict (lattice `d50c2f8` == tag, untouched read-only; chorais protected surfaces unchanged); 21 pre-existing scratch entries inventoried and preserved.

**Closure gates §4: WSG-CL-01..10 = 10/10 PASS** — full gate matrix with per-gate evidence recorded at `ECOS-F/AUTHORITY-ECOS-F-17-WSG-FINAL-WORKSTREAM-CLOSURE-01/WSG-CL-CLOSURE-RECORD-01.md`; instrument text recorded verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WSG-FINAL-WORKSTREAM-CLOSURE-01/INSTRUMENT-RECORDED-VERBATIM-01.md`.

**Carried successor ledger (§5) preserved verbatim WITHOUT activation:** P5-R GOVERNANCE-GATED / NOT IMPLEMENTED (P5-D design completion is not service exposure — no ListenAndServe/net server in cmd/sdk, no Version constant in sdk.go — stated, not fabricated); WS-S → ECOS-F:18 Trust Fabric (identity, authentication, authorisation, secrets, keys, encryption, federated trust NOT represented as completed WS-G functionality); WS-I → ECOS-F:18 Distributed Registry and Mesh; DP-4 preserved future documentation obligation; DP-6/DP-10, ISR-1..5, CF-PFR-1, DR-1..10 existing successor obligations; X-5/X-6/G1 and CF-WSG-4/5 preserved/reserved. No concern is discharged merely by WS-G closure; no successor is activated.

**Non-effects (§7, binding):** ECOS-F:17 NOT closed; ECOS-F:18 NOT opened; ECOS-G NOT opened/chartered; P5-R NOT implemented; WS-S/WS-I NOT activated; no Lattice product code, service, security, protected-surface, pin or admission-contract change; no standing successor concern discharged; no standing pause lifted; no new WS-G implementation authorised; no remote push.

**Chained execution note:** instrument §6 Step 5 directs STOP at Authority review; the contemporaneously issued AUTHORITY-ECOS-F-17-FINAL-TRANCHE-CLOSURE-AND-F18-TRANSITION-01 §10 explicitly pre-authorises executing the F:17 closure recording immediately after satisfying its entry conditions, without another routine Authority decision. On that explicit pre-authorisation the executor proceeds directly to the F:17 closure commission and delivers one combined Authority return.

**Recording:** session-log §73; active-tranche dated additive section (prior sections preserved verbatim); tranche-map `:17-wsg-final-closure-01`; INDEX refresh 467 (ECOS row unchanged — workstream closure inside the active tranche, no lifecycle change). Per-path staging (6 paths exactly); tracked tree clean before staging; 21 pre-existing scratch entries preserved; NO remote push; combined return then STOP at Authority review.

## §74 — AUTHORITY-ECOS-F-17-FINAL-TRANCHE-CLOSURE-AND-F18-TRANSITION-01 EXECUTED: ECOS-F:17 CLOSED / GREEN WITH CARRIED SUCCESSOR OBLIGATIONS (2026-12-24)

**Determination: ECOS-F:17: CLOSED / GREEN WITH CARRIED SUCCESSOR OBLIGATIONS.** The retransmitted ISSUED / CONDITIONALLY OPERATIVE instrument was recorded verbatim under its official identity and executed as the F:17 formal closure recording, conditional on verified WS-G closure. Entry conditions §2 verified **10/10 VERIFIED**: MVP-ER-01 formally CLOSED at `1c073967` (MVP-CL-01..10 10/10); resumption `9bbb164c`; assessment `ed89851f`; Authority review `c25269c4` — all confirmed ancestors; WS-G formally CLOSED under AUTHORITY-ECOS-F-17-WSG-FINAL-WORKSTREAM-CLOSURE-01 at commit `0a258bbe` with WSG-CL-01..10 evidenced 10/10 PASS (`WSG-CL-CLOSURE-RECORD-01.md`) — closure NOT inferred from the closure-ready status; WSG-C11 (Outcome B ACCEPTED), WSG-CLOSE-P1 (DISCHARGED, PRES-G1..G10 10/10, remote-verified pushes), G10 (accepted) and AD-DP-1..4 (ACCEPTED · COMPLETE) reconciled; ratified WS-S → F:18 Trust Fabric and WS-I → F:18 Distributed Registry/Mesh routing intact; standing reservations, thirteen pauses and protected-surface restrictions binding; entry HEAD `0a258bbe`, tracked tree clean, 21 pre-existing scratch entries inventoried and preserved. No material entry condition failed.

**Closure gates §6: F17-CL-01..12 = 12/12 PASS** — combined indexed closure report with every deliverable individually identifiable at `ECOS-F/AUTHORITY-ECOS-F-17-FINAL-TRANCHE-CLOSURE-AND-F18-TRANSITION-01/F17-CL-CLOSURE-REPORT-01.md`: F17-CL-D1 entry verification and WS-G closure crosswalk (§1); F17-CL-D2 final F:17 capability and acceptance reconciliation (§2 — RegistryHub Phase-1, Pathfinder, Discovery Influence Assessment, Synthesis, Synaptic and Relationship Stewardship, Tension Primitive and Relationship Tension, Registry Resolve, Understanding Tension, Iceberg, Exchange Plane, P3 runtime surfaces, P5-D design completion, DP-1..6 dispositions, WS-G preservation and closure evidence — all subject to their accepted contracts, no new capability inferred); F17-CL-D3 Lattice readiness preservation statement (§3 — Feature READY / Service GOVERNANCE-GATED P5-R / Security GOVERNANCE-GATED WS-S/F:18 / Client PARTIAL ECOS-G candidate preserved verbatim WITHOUT overstatement; feature readiness does not imply service or security readiness; closure does not represent Lattice as a fully network-accessible, authenticated and authorised service); F17-CL-D4 F:18 successor and dependency handover register (§4 — WS-S ACTIVE/UNCOMMENCED → F:18 Trust Fabric; WS-I → F:18 Distributed Registry and Mesh; P5-R GOVERNANCE-GATED; DP-6/DP-10, ISR-1..5, CF-PFR-1, DR-1..10 PRESERVED — handover without activation, no ownership moved); F17-CL-D5 DP-4 (PRESERVED / FUTURE DOCUMENTATION OBLIGATION — does not block closure), DECOR, FCQR and standing-concern preservation (§5 — CF-WSG-4/5 standing; CF-LRV2-1..3 routed; X-5/X-6/G1 PRESERVED · RESERVED; X-7, WSF-D1-OD1, SB-8 reserved; thirteen pauses UNLIFTED; MVP successors preserved without activation); F17-CL-D6 acceptance matrix (§6); F17-CL-D7 recording, commits and repository evidence (§7).

**Non-effects (§9, binding):** ECOS-F:18 NOT opened; WS-S/WS-I NOT activated; ECOS-G NOT opened/chartered; P5-R NOT implemented; no Lattice product code, service, identity or security-policy change; no protected-surface or pin change; no standing successor concern discharged; thirteen standing pauses UNLIFTED; no new F:17 product implementation; no remote push; the wider ECOS programme NOT closed.

**Recording:** session-log §74; active-tranche dated additive section (prior sections preserved verbatim); tranche-map `:17-final-closure-01`; INDEX refresh 468 with ECOS row dated update (ECOS-F:17 tranche closure = lifecycle change; prior row text preserved in the cell; ECOS programme NOT closed; no F:18 lane transition performed — the F:18 opening act owns lane transitions). Per-path staging (6 paths exactly: 2 new commission files + session-log + active-tranche + tranche-map + INDEX); tracked tree clean before staging; 21 pre-existing scratch entries preserved; NO remote push; combined return then **STOP at Authority review** — the next controlled gate is a separately governed ECOS-F:18 opening instrument, NOT authorised by this closure commission.

## §75 — AUTHORITY REVIEW OF THE ECOS-F:17 FINAL CLOSURE RECORDED: BOTH CLOSURES ACCEPTED GREEN — F:17 COMPLETE — F:18 READY FOR SEPARATE OPENING DECISION (2026-12-24)

**Determination of record:** the Authority (figurativelycthulhu) reviewed the chained closure returns and ACCEPTED both closure recordings — WS-G Final Workstream Closure at `0a258bbe` (WSG-CL-01..10 10/10 PASS, ACCEPTED GREEN) and ECOS-F:17 Final Tranche Closure at `717120cd` (F17-CL-01..12 12/12 PASS, ACCEPTED GREEN). Chained execution accepted because the F:17 closure instrument expressly authorised progression once WS-G's formal closure was verified. Both records preserve the separate instrument identities and closure evidence. **Final statuses: WS-G CLOSED / GREEN WITH CARRIED SUCCESSOR OBLIGATIONS; ECOS-F:17 CLOSED / GREEN WITH CARRIED SUCCESSOR OBLIGATIONS; no additional F:17 implementation or closure work required.**

**Accepted Lattice baseline:** the four-dimensional readiness determination remains binding — Feature READY; Service GOVERNANCE-GATED; Security GOVERNANCE-GATED; Client integration PARTIAL — establishing the accepted F:17 foundation without overstating maturity; F:17 closure does NOT certify Lattice as a network-accessible, authenticated and authorised service.

**Successor handover accepted:** the preserved transition into F:18 is accepted as recorded (WS-S → F:18 Trust Fabric; WS-I → F:18 Distributed Registry and Mesh; P5-R → service exposure and successor governance; DP-6/DP-10, ISR-1..5, CF-PFR-1, DR-1..10, DP-4, X-5/X-6/G1 preserved per their recorded destinations); all thirteen standing pauses remain binding; no successor was activated by closure.

**Recording integrity accepted:** exact per-path staging; local commits only; no remote push; 21 pre-existing scratch entries preserved; Lattice baseline `d50c2f8` unchanged; no protected-surface or pin modifications; historical Fugue records preserved through dated supersession.

**Next controlled gate:** the Authority's recommendation of record is to establish the ECOS-F:18 opening instrument — reconciling WS-S Trust Fabric, WS-I Distributed Registry and Mesh, P5-R service exposure, security/identity/authorisation/provenance contracts, DP-6/DP-10 and the ISR/DR dependency sets, the accepted F:17 Lattice baseline, boundaries with future ECOS-G provider integration, and protected surfaces and standing pauses — and recommends opening F:18 for bounded design and implementation planning first rather than releasing the entire implementation scope immediately. **Executor governance note:** this review is NOT an ECOS-F:18 opening instrument; the executor records the review and STOPS — no F:18 opening, chartering, state, directory or lane transition has been created; ECOS-G remains NOT opened/chartered.

**Recording:** review recorded verbatim at `Tranche-17-Applications-Trust/AUTHORITY-REVIEW-ECOS-F-17-FINAL-CLOSURE-RECEIPT-01.md`; session-log §75; active-tranche dated additive section (prior sections preserved verbatim); tranche-map `:17-closure-review-01`; INDEX refresh 469 (ECOS row unchanged — review recording only, no lifecycle change; F:18 NOT opened). Per-path staging (5 paths exactly); tracked tree clean before staging; 21 pre-existing scratch entries preserved; NO remote push; STOP at Authority review — awaiting the ECOS-F:18 opening instrument if the Authority elects to issue it.

## §76 — ECOS-F:18 OPENED (ADDITIVE CROSS-REFERENCE ONLY — THIS TRANCHE REMAINS CLOSED) (2026-12-24)

**Cross-reference of record:** the Authority issued the ECOS-F:18 opening — the consolidated AUTHORITY-ECOS-F-18-OPENING-01 package (five instruments, ISSUED / OPERATIVE) plus the AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01 binding supplement — and the executor has executed the F:18 opening. **This §76 is an additive cross-reference only: ECOS-F:17 remains CLOSED / GREEN WITH CARRIED SUCCESSOR OBLIGATIONS; no F:17 status record is rewritten, reopened or modified; the F:18 opening, its state-lane transition, F18-0 design and all subsequent records are owned by the F:18 lane.**

- **F:18 tranche of record:** Tranche-18-Trust-Service-Registry (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-18-Trust-Service-Registry/`) — Trust, Secure Service Exposure & Distributed Registry Foundations; workstreams WS-S · P5-R · WS-I · F18-X (integration gate).
- **Entry conditions ENT-01..ENT-10 verified 10/10** against this tranche's closure evidence (`717120cd`, `0a258bbe`, `16836734`) and the preserved Lattice baseline `d50c2f8`.
- **Release posture:** F18-0 design ONLY released; F18-1..F18-5 RESERVED; GREEN ≠ implementation authorisation; P5-R blocked until the minimum secure-service contract (MSS-01..10) is separately Authority-accepted.
- **Carried obligations preserved WITHOUT activation:** WS-S, WS-I, P5-R, DP-6/DP-10, ISR-1..5, CF-PFR-1, DR-1..10, DP-4, X-5/X-6/G1, CF-WSG-4/5, MVP successors (R-33/R-34, WS-8/WS-10); thirteen standing pauses UNLIFTED; ECOS-G NOT opened/chartered.
- **Records:** session-log Tranche-18 §1; DECOR-ECOS.F-18 R-18-1..R-18-10; tranche-map `:18-opening-01`; INDEX refresh 470 (ECOS row lifecycle dated update); instrument receipts verbatim at `ECOS-F/AUTHORITY-ECOS-F-18-*/`.

Recording: this section is additive; per-path staging; local commit; NO remote push. F:17 session-log closed at §76 (no further sections).
