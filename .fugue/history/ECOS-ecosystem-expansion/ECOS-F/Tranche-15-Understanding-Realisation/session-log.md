# ECOS-F:15 — Understanding Realisation · Session Log

Tranche: ECOS-F:15 — Understanding Realisation
Session ID: ECOS-F:15-opening
Date of opening: 2026-12-03
Mode: ECOS FM-M2/FM-M3 Execution
Status: OPEN · ACTIVE · UNDERSTANDING REALISATION

---

## 1. Tranche Identity & DECOR Anchor

| Field | Value |
|---|---|
| Tranche | ECOS-F:15 |
| Formal name | ECOS-F:15 — Understanding Realisation |
| Parent branch/megatranche | ECOS (ECOS-ecosystem-expansion) |
| Tech lead | figurativelycthulhu |
| Executor | Fugue Agent (Zed) |
| Mode | ECOS FM-M2/FM-M3 Execution |
| Location (records) | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-15-Understanding-Realisation/` |
| Results location | `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/` |
| Purpose | Realise the Interpretive Layer identified, bounded and accepted during ECOS-F:14 — convert defined/stored/addressable Understanding Layer concepts into executable interpretive behaviour |
| DECOR anchor | DECOR-ECOS.F-15 — ECOS-F:15 Understanding Realisation Tranche Activation |
| Charter provenance | TIER-3 — no successor charter from ECOS-F:14; authoritative sources: AUTHORITY-ECOS-F-15-OPENING-COMMISSION-01 (Rev B), AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-01, AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01; **this session log is the charter-of-record** (F:9 → F:14 precedent) |
| Lineage | …ECOS-F:13 (CERTIFIED · CONCLUDED 2026-12-02) → ECOS-F:14 (COMPLETE · CLOSED 2026-12-02, WTW-10 Option A) → **ECOS-F:15** → CP-F |
| Predecessor | ECOS-F:14 — COMPLETE · CLOSED 2026-12-02; closure evidence: `Tranche-14-Lattice-1-0-Implementation-Realisation/AUTHORITY-ECOS-F-14-CLOSURE-DISPOSITION-01.md` (CQ-1..CQ-5 YES; EC-14-A..M dispositioned; EC-14-E/F ratified authorised-absent; §9 next authorised activity = AUTHORITY-ECOS-F-15-OPENING-COMMISSION-01) and `ECOS-F-14-CLOSURE-REVIEW-report.md` (recommendation CLOSE WITH CONDITIONS) |
| Governing principle | "F:12 Determined. F:13 Certified. F:14 Realised. F:15 Interprets." (subject to WS-A-D8 ratification/correction of the F:13 posture — A-4; blocks closure, not opening) |
| Successor batches | Not yet defined — F:15 structure is WS-A..WS-F workstreams (commission §4); no successor charter exists |

## 2. Governance Rulings (recorded at activation, binding)

No new R-IDs were created at activation (Authority confirmation). The
following carried programme rulings and act constraints bind ECOS-F:15
(see DECOR.md Governance Rulings table GR-1..GR-10 for the full binding
statement of each):

| # | Ruling / constraint |
|---|---|
| GR-1 | Register Revision 14 preserved; register change binds RM-5/RM-6/RM-12 |
| GR-2 | Thirteen standing pauses UNLIFTED; routing ≠ lift; none names ECOS-F:15 |
| GR-3 | COND-CLOSE-1..4 (F:14 closure conditions) bind |
| GR-4 | COND-DS-A..D (Canonical Scenario Corpus) bind; G-1 routed to F:15; G-3/G-5/G-7 postures pending Authority disposition |
| GR-5 | Commission §6 non-goals bind unless separately commissioned |
| GR-6 | Dependency gates DG-01..DG-10 (ADDENDUM-01) bind every work-unit commission |
| GR-7 | Protected-area posture (READ / READ-ANALYSE / WRITE-only-through-authority) per Authority confirmation |
| GR-8 | A-5: corpus changes require explicit reviewable acts under COND-DS-C; LS-1..7 / G-1..10 protected from silent alteration |
| GR-9 | A-4: WS-A-D8 F:13-posture ratification blocks F:15 closure, not opening |
| GR-10 | WS-A Critical Foundational Determinations (D13, D1, D3) precede all implementation workstreams |

## 3. Entry Preconditions Disposition

| # | Precondition | State | Evidence / Resolution |
|---|---|---|---|
| EP-1 | Predecessor concluded and evidenced | MET | AUTHORITY-ECOS-F-14-CLOSURE-DISPOSITION-01 + closure review report (Tranche-14 records directory); refresh-167 posture |
| EP-2 | Mandate and scope complete and reviewable | MET | Planning reconciliation F15-PR-D1..D6 + commission Rev B (§2–§8) + ADDENDUM-01 DG-01..DG-10; commission review dispositioned (RETURN FOR AMENDMENT → A-1..A-5 applied → structurally sound) |
| EP-3 | Opening authority acts filed verbatim | MET | AUTHORITY-ECOS-F-15-OPENING-COMMISSION-01.md, -REVIEW-DISPOSITION-01.md, -ADDENDUM-01.md (ECOS-F/); AUTHORITY-ECOS-F-15-OPENING-DISPOSITION-01 (FULL ACTIVATION APPROVED) filed with the opening records |
| EP-4 | Stale ECOS-F:14 active-state markers retired losslessly | MET (A3-resolved) | A3 APPROVED (verbatim §5): four lossless retires to `ECOS-F/state/` + fresh F:15 working state; F:13→F:14 precedent; no state history destroyed |
| EP-5 | Single active tranche; no state contradiction | MET | No active-tranche marker after EP-4; thirteen standing pauses UNLIFTED, none names ECOS-F:15 (A1 none required) |

Disposition summary: **5/5 MET** (EP-4 resolved by explicit A3 decision).

## 4. Initial Scope & Non-Goals

**In scope** (commission Rev B §4; planning baseline F14-RC-D6 — 20 rows +
row 21 Engram Contract Completion; COND-CLOSE-2 boundary integrity):

- **WS-A Authority Posture Gate** — WS-A-D1 Mutability Law (G-6/UPS-9);
  WS-A-D2 Understanding Execution Mechanisms; WS-A-D3 Signal Class
  Disposition (IR-1); WS-A-D4 Derived Assertion Register Position;
  WS-A-D5 Engram Contract Amendment (AD-14-ENGRAM-1); WS-A-D6 Content
  Visibility Posture (G-7); WS-A-D7 Retired Content Posture (G-3);
  WS-A-D8 F:13/F:15 Sequencing Note; WS-A-D9 Successor-ID Naming Posture
  (G-10); WS-A-D10 IA-09 Re-Evaluation Deployment Model (F10-OQ3);
  WS-A-D11 Trust Broadening Determination; WS-A-D12 Understanding Event
  Materialisation Posture; WS-A-D13 Confidence Behaviour Determination
  (Critical Foundational).
- **WS-B Foundations** — Identity; Roles; Permissions (restored per A-1);
  Attribution; Understanding Event Materialisation; Engram Contract
  Completion; Confidence Formalisation.
- **WS-C Interpretive Core** — Perspective Execution; Lens Execution;
  Interpretive Eligibility Set (IES); Conflict Behaviour; Flow Types.
- **WS-D Understanding Generation** — Understanding Runtime; Provider
  Integration; Understanding Generation; Engram Production; Signal/Stimulus
  Fidelity Contract.
- **WS-E Behaviour Realisation** — Engram Maturity; Derived Assertions;
  Re-Evaluation; Confidence-Aware Retrieval; Interpretive Discovery.
- **WS-F Services and Surfaces** — Understanding Services; Programmatic
  Integration Surface; Retired Content Plane; Operator Surfaces.

**Mandatory runtime model** (commission §5 as amended by A-3): Invocation →
Understanding Event → Perspective Application → Lens Chain Execution → IES →
Reasoning Goal → Strategy → Provider → Understanding Result → Engram
Construction → Engram Candidate → Owning-System Governance → Engram.
Understanding remains Process, not artefact; Engram the persistent
Understanding artefact; Understanding Event the execution artefact.

**Out of scope** (commission §6 non-goals): re-opening F:14 closure;
re-opening WTW-10; re-opening ADR convergence; activating D-3; realising
Mesh; realising Federation; realising Collaboration Fabric; implementing
Identity Issuance; implementing Concurrency Runtime — unless separately
commissioned.

## 5. Opening Record

**A1 — standing-pause lifts:** none required. Thirteen standing pauses carry
forward UNLIFTED; none names ECOS-F:15 or tranche-opening (routing ≠ lift).

**A2 — opening authorisation (Authority Opening Direction, 2026-12-03,
verbatim):**

> Proceed with ECOS-F:15 FULL ACTIVATION.
>
> Retire F:14 active-state markers.
> Create F:15 active-state records.
> Promote DECOR-ECOS.F-15.
> Activate WS-A Authority Posture Gate.
> Begin preparation of:
>
> WS-A-D13 Confidence Behaviour Determination
> WS-A-D1 Mutability Law Determination
> WS-A-D3 Signal Class Determination
>
> These remain the highest-priority activities of the tranche and shall be
> treated as foundational gates for the remainder of F:15 execution.
>
> ECOS-F:15 OPEN ACTIVE UNDERSTANDING REALISATION
>
> is hereby authorised.

Corroborated by AUTHORITY-ECOS-F-15-OPENING-DISPOSITION-01 §1 (verbatim):
"FULL ACTIVATION APPROVED … The Authority therefore authorises: ECOS-F:15
UNDERSTANDING REALISATION OPEN ACTIVE." Programme determination adopted
subject to WS-A-D8: "F:12 Determined. F:13 Certified. F:14 Realised. F:15
Interprets."

**A3 — precondition decisions (Authority, 2026-12-03, verbatim):**

Item 4 (A3 Grant) — Confirmed:

> A3 APPROVED
>
> Retire the ECOS-F:14 active-marker estate losslessly using the proven
> F:13→F:14 precedent.
>
> Authorised actions:
>
> active-tranche.md → active-tranche-ECOS-F-14-closed.md
> tranche-decor.md → tranche-decor-ECOS-F-14-closed.md
> tranche-open-report.md → tranche-open-report-ECOS-F-14-closed.md
> prior-tranche.md (F:13 content) → prior-tranche-ECOS-F-13-superseded.md
>
> Create fresh F:15 working-state records thereafter.
>
> No state history may be destroyed.

Interview confirmations: item 5 — TIER-3 charter provenance with the three
authoritative sources listed in §1; item 7 — DECOR anchor DECOR-ECOS.F-15,
title "ECOS-F:15 Understanding Realisation Tranche Activation"; item 9 —
personnel/mode as recorded in §1; item 10 — protected-area posture as
recorded in GR-7 (verbatim summary in DECOR.md).

**A3 execution evidence:** ECOS-F:14 active-marker estate retired losslessly
2026-12-03 to `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/` —
`active-tranche-ECOS-F-14-closed.md` · `tranche-decor-ECOS-F-14-closed.md` ·
`tranche-open-report-ECOS-F-14-closed.md` · `prior-tranche-ECOS-F-13-superseded.md`;
fresh F:15 working state created (`state/ecos/{active-tranche.md,
tranche-decor.md, tranche-open-report.md, prior-tranche.md}`).

**Standing pauses carried forward:** thirteen UNLIFTED (as recorded at
F:13/F:14 opening and closure); none lifted by this opening.

**Authority Context (FM-M3 — informational, non-authoritative,
non-scope-creating):** captured verbatim at opening —

> F:15 is not intended to discover what Understanding is.
> F:15 is intended to make Understanding executable.
> The conceptual architecture is accepted as sufficiently mature.
> The primary objective is promotion of existing semantic models into
> executable behaviour.
> Where ambiguity remains, the default action is: Authority determination
> first, implementation second.

**Transition confidence score: 50 (MEDIUM)** — predecessor closure +15;
verbatim authority grants complete +10; entry preconditions resolved (EP-4 by
explicit A3) +15; consistent lineage +10; richer documentary substitutes
+10; TIER-3 charter provenance −10. No contradictions detected. Decoupling:
no unlifted pause names this opening; no queued precondition remains
unresolved.

## 6. Opening Preservation

**AUTHORITY GRANT — ECOS-F:15 Opening Preservation** (ECOS Authority,
2026-12-03, recorded verbatim):

> Scope:
>
> ECOS-F:15 opening transition estate
>
> Tranche-15 promoted records
>
> session-log updates
>
> DECOR updates
>
> state/ecos updates
>
> tranche-map updates
>
> INDEX refresh-168
>
> startup artefacts
>
> opening summary
>
> opening report
>
> Purpose:
>
> Preserve the formal opening of ECOS-F:15 against the programme audit
> chain.
>
> Suggested commit message: ECOS-F-15 tranche opening
>
> No implementation artefacts are included in this grant.

**Grant interpretation applied (disclosed):** the F:15 opening transition
estate comprises — the Tranche-15 promoted records (`session-log.md`,
`DECOR.md`, `TRANCHE_OPEN_SUMMARY.md`); the five working-state files
(`active-tranche.md`, `tranche-decor.md`, `prior-tranche.md`,
`tranche-map.md`, `tranche-open-report.md`); the startup artefacts
(`startup-report.md`, `initial-decor.md`); INDEX refresh-168; the four
retired F:14/F:13 markers at `ECOS-F/state/` (EP-4, A3 grant —
`active-tranche-ECOS-F-14-closed.md`, `tranche-decor-ECOS-F-14-closed.md`,
`tranche-open-report-ECOS-F-14-closed.md`,
`prior-tranche-ECOS-F-13-superseded.md`); and the three F:15 opening-chain
authority acts filed verbatim at `ECOS-F/`
(`AUTHORITY-ECOS-F-15-OPENING-COMMISSION-01.md`,
`AUTHORITY-ECOS-F-15-OPENING-COMMISSION-REVIEW-DISPOSITION-01.md`,
`AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-01.md`) — included per the
F:14-opening precedent (commit `5ffea174` included the opening commission
act) and the grant's purpose of preserving the formal opening against the
programme audit chain.

**Not included (remains uncommitted pending its own grant):**
`AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01.md` (work candidate,
`.fugue/work/tranche-candidates/ECOS-F-15/`); the F:14-era uncommitted act
estate (Tranche-14 records); the three corpus aggregates at `ECOS-F/`
(`shared-understanding-all.md`, `implementation-architecture-all.md`,
`platform-decisions-all.md`); root scratch files; lattice (untouched).
The results directory `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`
is empty and carries no committable content at opening.

**Authority direction recorded:** upon preservation, ECOS-F:15
OPEN · ACTIVE shall be considered fully established; implementation
execution remains blocked by WS-A; next authorised activity WS-A-D13
(Confidence Behaviour Determination) before WS-A-D1 and WS-A-D3.

**Execution:** committed in chorais as `ECOS-F-15 tranche opening`.
Authority observation recorded (informational): F:12 discovered concepts ·
F:13 proved architecture · F:14 realised infrastructure · F:15 will
determine behaviour — the programme has transitioned from "What is
Lattice?" to "How does Lattice think?"; WS-A-D13 is the first step toward
answering that question in executable terms.

---

## 7. WS-A Critical Foundational Determinations (D13 · D1 · D3 — DISPOSITIONED)

Date: 2026-12-03. All three WS-A Critical Foundational Determinations
named at tranche opening (GR-10) were commissioned, executed as
determination packs, and dispositioned by the ECOS Authority this
session. Dependency-gate status after this section:

| Gate | Status | Disposition act |
|---|---|---|
| DG-01 Confidence Behaviour | **CLOSED** | AUTHORITY-ECOS-F-15-D13-DISPOSITION-01 |
| DG-02 Mutability Law | **CLOSED** | AUTHORITY-ECOS-F-15-D1-DISPOSITION-01 |
| DG-05 Signal Class | **CLOSED** | AUTHORITY-ECOS-F-15-D3-DISPOSITION-01 |
| DG-03..DG-04, DG-06..DG-10 | OPEN (non-blocking for WS-B entry; block named workstreams per ADDENDUM-01) | — |

**D13 — Confidence Behaviour (DG-01 CLOSED).** CONF-1..CONF-10 in
force: confidence participates, influences, proposes — never decides;
canonical representation decimal 0.0–1.0 (CONF-7..CONF-10); DP-1=B
(canonical confidence + Perspective Confidence Profiles simultaneously),
DP-2=A (ranking/selection/ordering — never a discovery filter stage),
DP-3=B (confidence change creates Re-Evaluation Candidates at governed
thresholds, never auto-trigger), DP-4=B (one maturity factor, never
maturity), DP-5=B (Understanding Confidence first-class confidence
class), DP-6=HYBRID (producer supplies · admission validates · policy
constrains · understanding recommends), DP-7=B (WS-B defines a bounded
confidence behaviour model — Conservative / Balanced / Exploratory /
Evidence Weighted / Governance Weighted).

**D1 — Mutability Law (DG-02 CLOSED).** DP-A=A, DP-B=A (FA-PERSPECTIVE
and FA-LENS gain Supersedes succession bindings — **Register Revision
Act required** as an Authority act before WS-C succession
implementation); DP-C=B (**engrams evolve only through Understanding
Events** — FA-ENGRAM permanently retains the UPS-9 refusal; no
succession binding); DP-D=A (Understanding Events persisted immutable
records), DP-E=A (Understanding Results remain transient; Understanding
Confidence copies into Engram Candidate and/or Event at construction),
DP-F=A (**no structural merge tranche-wide** — synthesis mechanism is
the Understanding Event), DP-G=A (Candidates-Only mutation model for
Re-Evaluation, Maturity, Confidence Review), DP-H=A (no-removal
invariant extended to all interpretive artefacts incl. Derived Assertion
lineage). **MUT-8 Interpretive Artefact Preservation Principle issued:**
"Knowledge evolves by addition. Understanding evolves by
reinterpretation. History evolves by extension. Nothing evolves by
deletion" — governing interpretation of UPS-1/UPS-6/ADR-0121..0124 for
F:15 implementation. Authority commentary recorded: "Perspective and
Lens become versioned artefacts. Engrams do not" — configuration
evolution ≠ understanding evolution.

**D3 — Signal Class (DG-05 CLOSED).** Central finding adopted:
**"Signals are not one thing."** Stratified model ratified, no unified
first-class SIGNAL record class (DP-S1=B; ADR-0140 D2-5 inventory gate
remains unexercised; IR-1 unchanged as identity discipline);
Stimulus Events remain transient with consumer-side persistence
(DP-S2=B; IA-06.14, not revisited in F:15); IA-06 Observation Plane ≠
ST-9 Operational Trigger Plane formally recognised as intentional
stratification (DP-S3=A); Understanding Signal working catalogue for
F:15 = the nine IA-05 §11.3 exemplars, recorded-not-enumerated
(DP-S4=B); Reinforcement remains recorded-not-enumerated (DP-S5=B);
telemetry formality remains F12-FC2-deferred (DP-S6=B). **SIG-10**
Signal Stratification Model adopted (each plane's permitted/forbidden
verbs); **SIG-11** — the shared-understanding vs IA-05/ACA-09
discrepancy on Understanding Signals is governed by the authority line
(IA-05 + ACA-09 D-2) until an explicit reconciliation act; **SIG-12** —
the FA-UNDERSTANDING-EVENT signal-carriage gap is routed to WS-B
Contract Completion + WS-D Understanding Runtime, not an open semantic
question. **G-4 (signal class)**: semantics resolved, corpus finding
remains OPEN pending the COND-DS-C corpus change act (SIG-8; amendment
A-5) — disposition resolves semantics, does not close the corpus
finding. WS-D directed to implement the Signal/Stimulus Fidelity
Contract (C-12/LD-3.3 realisation-grade obligation) on the stratified
model.

**Artefacts filed this session:**
`AUTHORITY-ECOS-F-15-D13-DISPOSITION-01.md`,
`AUTHORITY-ECOS-F-15-D1-DISPOSITION-01.md`,
`AUTHORITY-ECOS-F-15-D3-DISPOSITION-01.md`,
`AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-02.md` (all verbatim
at `ECOS-F/`); determination packs at
`.fugue/work/tranche-candidates/ECOS-F-15/WS-A-D{13,1,3}/` (D13/D1
packs executed earlier this session; D3 pack executed this session with
all verbatim citations re-verified against source).

**ADDENDUM-02 — Tranche-Candidate Ratification and Promotion
(ACTIVE):** ratified candidate set RC-15-1..4 (Planning Reconciliation =
F:15 Planning Baseline; D13/D1/D3 packs = DG-01/DG-02/DG-05 Decision
Records) promoted into this tranche record directory as authoritative
copies with additive ratification metadata (Ratified By · Authority
Act · Ratification Date; no content rewriting; candidate originals
preserved in the candidate estate). Post-promotion tranche record
status: Planning Reconciliation = **Authoritative Planning Record**;
D13 pack = **Authoritative Confidence Baseline**; D1 pack =
**Authoritative Mutability Baseline**; D3 pack = **Authoritative Signal
Baseline**. Standing rule for the remainder of F:15: candidate
artefact + authority disposition = mandatory promotion review; no
candidate may silently become normative; no normative artefact may
remain only inside `.fugue/work/tranche-candidates/` after adoption.

**ADDENDUM-03 — Candidate Artefact Retirement, Promotion and Authority
Source Control (ACTIVE):** establishes the F:15 candidate-artefact
lifecycle — State A ACTIVE-CANDIDATE (`.fugue/work/tranche-candidates/`,
non-authoritative), State B RATIFIED-AND-PROMOTED (tranche records,
authoritative), State C HISTORICAL-CANDIDATE (candidate location,
provenance only). Candidate Retirement Rule: once dispositioned and
promoted, the promoted copy is the authoritative source; the original
remains retained/readable/auditable but ceases to be the authoritative
reference. **CA-15-1..4 executed:** the four RC-15 artefacts (Planning
Reconciliation + D13/D1/D3 packs) transitioned ACTIVE-CANDIDATE →
HISTORICAL-CANDIDATE, each carrying §5 retirement metadata (Status ·
Superseded By · Authority Act · Ratification Date) at its candidate
location. Standing rules for the remainder of F:15: candidate +
disposition + promotion = mandatory retirement review; no candidate
remains ACTIVE-CANDIDATE once part of an adopted Authority position.
**§7 exclusion:** `DEMO-AL-MINI-1-chord-visualise-mermaid.md`
(`.fugue/work/tranche-candidates/`) remains ACTIVE-CANDIDATE until
separately commissioned, adopted, deferred or archived. Authority
intent recorded: from this point forward the tranche-candidate copies
exist as provenance and the tranche-record copies exist as authority —
in force for the remainder of ECOS-F:15.

**Next authorised activity:** preservation of the WS-A estate (per
ADDENDUM-02 §7 and ADDENDUM-03 §8 as a single coherent unit), then WS-B
Foundations per the accepted planning reconciliation sequence.

**Preservation grant (proposed, pending Authority confirmation):**
scope — `AUTHORITY-ECOS-F-15-D13-DISPOSITION-01.md`,
`AUTHORITY-ECOS-F-15-D1-DISPOSITION-01.md`,
`AUTHORITY-ECOS-F-15-D3-DISPOSITION-01.md`,
`AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-02.md`,
`AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-03.md` (ECOS-F/);
the promoted RC-15-1..4 copies, `DECOR.md` and this session-log entry
(Tranche-15-Understanding-Realisation/); the working-state staging copy
(`.fugue/state/ecos/tranche-decor.md`); the candidate estate
`.fugue/work/tranche-candidates/ECOS-F-15/` (retired HISTORICAL-CANDIDATE
originals + candidate planning reconciliation, preserving provenance).
Suggested commit: `ECOS-F-15 WS-A determinations D13/D1/D3`. Refresh
number: 169 (state-changing act).

**Preservation grant — APPROVED and EXECUTED.** The Authority confirmed
the proposed scope without amendment (Disposition APPROVED; Refresh 169).
Authority determination recorded: DG-01/DG-02/DG-05 form part of the
permanent F:15 foundation baseline; the promoted planning reconciliation
and determination packs are no longer planning artefacts — they are
**Authoritative Tranche Foundations** for F:15 execution. Next
authorised activity after preservation: **WS-B Foundations**, whose
work-unit commission shall open with an explicit Dependency Gates
section — DG-01 CLOSED (AUTHORITY-ECOS-F-15-D13-DISPOSITION-01), DG-02
CLOSED (AUTHORITY-ECOS-F-15-D1-DISPOSITION-01), DG-05 CLOSED
(AUTHORITY-ECOS-F-15-D3-DISPOSITION-01); DG-03 (Understanding Event),
DG-04 (Derived Assertion) and DG-08 (Identity and Attribution) OPEN as
active dependencies affecting execution scope.

**Execution:** committed in chorais as
`ECOS-F-15 WS-A determinations D13/D1/D3` (refresh 169).

---

## 8. WS-B Foundations Realisation — Commissioned

Date: 2026-12-03. **AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01** received
and filed verbatim at `ECOS-F/`. WS-B Foundations Realisation is now
COMMISSIONED. The executor's commission-preparation draft
(`.fugue/work/tranche-candidates/ECOS-F-15/WS-B/WS-B-foundations-
commission-draft.md`) transitioned ACTIVE-CANDIDATE →
HISTORICAL-CANDIDATE (superseded by the issued commission, which
carries Authority amendments); retirement metadata applied per
ADDENDUM-03 §5.

**Commission posture:** WS-B-1 Confidence Formalisation — AUTHORISED
IMMEDIATELY (implement CONF-1..CONF-10; discharge IA-07-O2; outputs
WS-B-1-D1..D5). WS-B-2 Identity & Attribution and WS-B-3 Roles &
Permissions — PACK FIRST, gated by DG-08. WS-B-4 Understanding Event
Materialisation — PACK FIRST, gated by DG-03 (no implementation until
AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01). WS-B-5 Engram Contract
Completion — PARTIAL AUTHORISATION (Lens References, Evidence
References, Contract Alignment authorised now; Derived Assertion
materialisation deferred pending DG-04; exit includes AD-14-ENGRAM-1
discharge). Parallel authorisation: WS-B-1 implementation + DG-08 pack
+ DG-03 pack may run simultaneously. Non-negotiable: no assumption of
identity, attribution, roles, permissions, event-persistence or
derived-assertion semantics before gate disposition.

**Pre-execution anchor verification (executor, anti-hallucination
discipline — all cited anchors verified in-corpus before WS-B work
begins):**

- **IA-07-O2** — VERIFIED, `IA-07-knowledge-evolution-contract.md` Open
  Questions L963–965: "Confidence adjustment algorithms remain
  implementation-defined." WS-B-1's discharge obligation is well-formed.
- **AUTH-HOLD-01** — VERIFIED, exists at
  `lattice/design-concerns/candidates/auth-01/interview-sessions/AUTH-HOLD-01.md`
  (auth-01 candidate estate interview session).
- **PSU-005** — VERIFIED,
  `platform-decisions/PSU-005-governance-and-core-boundary.md`.
- **AD-14-ENGRAM-1** — VERIFIED, `AUTHORITY-ECOS-F-14-4-DECISION-01.md`
  §3; field-coverage gaps recorded in F14-D4-D11 §4 (Derived Assertions,
  Lenses, Evidence References absent from FA-ENGRAM fields) and carried
  through F14-RC-D4/D6 into F:15 Engram realisation.
- **NUMBERING DISCREPANCY FLAGGED (not silently reconciled):** the
  commission cites DG-02 binding outputs as "MUT-1 through MUT-8", but
  the D1 record issued **DP-A..DP-H plus MUT-8 only** — no MUT-1..MUT-7
  numbering exists in the corpus. Likewise, SIG-1..SIG-9 are the D3
  pack's RECOMMENDED clauses whose substance was adopted via the
  DP-S1..S6 dispositions plus SIG-10/11/12 (issued determinations); the
  commission cites "SIG-1 through SIG-12" as binding outputs. Executor
  will treat the *substance* of DP-A..DP-H/MUT-8 and DP-S1..S6/
  SIG-10..12 as binding (never inventing MUT-1..7 or SIG-1..9 text),
  pending any Authority numbering-ratification act.

**Next authorised activity:** WS-B-1 Confidence Formalisation estate
survey (CONF-10 representation audit baseline) begins immediately;
DG-08 and DG-03 determination packs prepared in parallel per the
commission's parallel-execution authorisation.

---

## 9. WS-B Determination Packs Dispositioned — DG-03 and DG-08 CLOSED

Date: 2026-12-03. **AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01** and
**AUTHORITY-ECOS-F-15-DG-08-DISPOSITION-01** received and filed verbatim
at `ECOS-F/`. Both determination packs accepted; all RECOMMENDED
postures adopted (DG-03: DP-UE-A=A, B=A, C=A, **D=C**, E=A, F=A, G=A —
DP-UE-D adopted at Option C exactly as recommended; DG-08:
DP-ID-A..H=A in full).

**Key determinations now binding:**

- **Understanding Event** = the authoritative execution record of an
  understanding process: persisted, addressable, replayable, auditable,
  immutable once completed; corrections only through new Events.
- **Understanding Confidence** carried on Understanding Event and Engram
  Candidate simultaneously; **Event copy authoritative** (operationalises
  D13 DP-5=B; register amendment under WS-B-4).
- **Understanding Signals** explicitly carried by the Event contract
  (SIG-12 implemented; never hidden inside Metadata/Provenance).
- **Placeholder `fa-understanding-event-000`** retired from active
  execution paths; historical records unchanged (no history rewriting);
  post-WS-B-4: No Understanding Event = No Engram Creation.
- **Register `generation: active` vs deferred tension** (DP-UE-G):
  reconciliation directed through the register-maintenance pathway;
  recorded, auditable, non-destructive; no silent correction.
- **Identity model**: identity by declaration (no issuance in F:15);
  System Invocation = attribution content (no new record class);
  Provider execution = provenance, not Registry identity; Derived
  Assertions = identity-by-containment until promotion (DG-04 governs
  promotion); no anonymous interpretation-capable surface (mandatory
  attribution: Requested/Executed/Reviewed/Approved By + Provider
  Identity + Determinism Profile).
- **Roles**: four principal classes (Operator, System Actor,
  Governance/Authority, Provider) as foundational categories; permissions
  bind to surfaces/operations, never to meaning. AUTH-HOLD-01 remains in
  effect. Role/permission *binding* remains governance-controlled — F:15
  establishes machinery and surface contracts, not authority doctrine.

**Gate board:** DG-01 CLOSED · DG-02 CLOSED · DG-03 CLOSED · DG-05
CLOSED · DG-08 CLOSED. Next open foundational gate: **DG-04 Derived
Assertions**. WS-B implementation may proceed on all closed-gate
workstreams subject to DG-04 limitations already recorded in the WS-B
commission.

**Pack status updates:** DG-03 and DG-08 packs marked DISPOSITIONED
(additive metadata only, content unaltered); promotion review pending
under ADDENDUM-02 §6 / ADDENDUM-03 lifecycle — to ride the next
preservation grant (refresh 170) together with the WS-B-1 deliverables.

**Executor activity this session:** WS-B-1 deliverables D1–D5 produced
(`.fugue/work/tranche-candidates/ECOS-F-15/WS-B/WS-B-1/`); DG-03 and
DG-08 packs produced and now dispositioned; placeholder ground truth
corrected against the handoff (no "never materialised" declaration
exists in `fa-knowledge.yaml` — the placeholder lives in
`craft.go` L290–300 + fixtures + F:14 scenario disclosures; register
`generation: active` tension flagged, now DP-UE-G dispositioned);
DG-04 derived-assertion determination pack prepared next (F14-D4-D11
Derived Assertion row, UD-2, AD-14-ENGRAM-1, synaptic-model §8 and
operational-model Tier 3 anchors verified before drafting).

**Next authorised activity:** prepare DG-04 pack; WS-B-2/3/4
implementation authorised on closed gates (WS-B-4 contract amendments
under DP-UE-C/D require the register pathway — no generated-file edits).
WS-B-1 deliverables remain ACTIVE-CANDIDATE pending Authority review.

## 10. DG-04 CLOSED — Final Foundational Gate · WS-B-1 Review Executed

Date: 2026-12-03. **AUTHORITY-ECOS-F-15-DG-04-DISPOSITION-01** (as
amended by **AUTHORITY-ECOS-F-15-DG-04-ADDENDUM-01**) received and
recorded. **DG-04 Derived Assertions: CLOSED** — the final foundational
semantic gate. All six gates DG-01/02/03/04/05/08 are now dispositioned.

**DG-04 binding posture (as amended):** Proposal ≠ Candidate ≠ Assertion.
Proposals may be generated *during* Understanding execution (no identity,
lifecycle, addressability or governance standing); a formal Derived
Assertion Candidate exists only at Understanding Event completion +
Result materialisation into Engram construction inputs; promotion is
Governed Promotion (explicit, governed, reviewable, auditable — never
automatic, never confidence-driven, never threshold-driven). Target form
is standard FA-ASSERTION (no FA-DERIVED-ASSERTION class; the "no register
amendment" ruling governs the record-class question only — the
AD-14-ENGRAM-1 encapsulation-field obligation remains WS-B-5 work).
Identity-by-containment until promotion; mandatory lineage; promotion
never mutates the Engram; no-removal invariant confirmed. Governing
interpretation: *Understanding creates candidates. Governance decides.
Lattice persists. Knowledge emerges.*

**WS-B-1 REVIEW EXECUTED** — the Authority-issued review report
(`ECOS-F-15-WS-B-1-review-report.md`, AUTHORITY-ECOS-F-15-WS-B-1-REVIEW-01,
classification Recommendation Only) filed verbatim at
`Tranche-15-Understanding-Realisation/`. Findings: Sections A–D PASS;
Section E PASS WITH CONDITIONS; B1-RQ-1..5 all YES; B1-RV-1 (representation
contract gap — MODERATE, remediation RA-C1, carried forward); B1-RV-2
(silent confidence consumption — MINOR, Authority disposition required,
carried forward); B1-RV-3 (Understanding Confidence carrier gap —
MODERATE, ROUTED via DG-03 DP-UE-D). **Recommended disposition: PASS WITH
CONDITIONS** (COND-B1-A..D); WS-B-1 COMPLETE · ACCEPTED recommended
subject to conditions; B1-D-1 IA-07-O2 discharged (YES); B1-D-2 no
semantic blockers for WS-C/WS-D/WS-E (remaining items are implementation
tasks); B1-D-3 RA-C1..C5 all require explicit Authority handling.
**Disposition is reserved to the Authority** — the recommended act is
AUTHORITY-ECOS-F-15-WS-B-1-REVIEW-DISPOSITION-01.

**Foundation-package promotion prepared (uncommitted).** Per the review
report §11 recommendation, promoted copies of the three dispositioned
packs were prepared at `Tranche-15-Understanding-Realisation/` with
ADDENDUM-02 §4 promotion metadata (DG-03, DG-04, DG-08); the candidate
originals were marked HISTORICAL-CANDIDATE per ADDENDUM-03 §5 (superseded
by the promoted copies). Repair note: the DG-04 candidate carried a
pre-existing duplicated header fragment appended at end-of-file with a
stale top header — consolidated into a single correct header (body
untouched); recorded here for audit transparency.

**Gate board (current):** DG-01 CLOSED · DG-02 CLOSED · DG-03 CLOSED ·
DG-04 CLOSED · DG-05 CLOSED · DG-08 CLOSED · DG-06 OPEN · DG-07 OPEN ·
DG-09 OPEN · DG-10 OPEN. (The DECOR GR-10 note and §7 table predate the
DG-03/04/08 closures and are superseded by this entry; state refresh rides
the next preservation grant.)

**Next authorised activity:** Authority disposition of the WS-B-1 review
recommendation; refresh-170 preservation grant covering the DG-03/04/08
pack promotions + WS-B-1 D1–D5 estate + review act/report + this session
log; then WS-B implementation (WS-B-4 first: Event materialisation,
DP-UE-C signal-carriage and DP-UE-D confidence-carriage register
amendments drafted for review, placeholder retirement per DP-UE-E/F,
DP-UE-G register-hygiene reconciliation).

## 11. DG-07 Lens Semantics Determination Pack — Produced (DISPOSITION PENDING)

Date: 2026-12-03. **AUTHORITY-ECOS-F-15-DG-07-COMMISSION-01** received and
executed. The Lens Semantics Determination Pack was produced at
`.fugue/work/tranche-candidates/ECOS-F-15/WS-C/DG-07-lens-semantics-`
`determination-pack.md` (new WS-C candidate directory) — Status
RECOMMENDATION · DISPOSITION PENDING. Commission §8 honoured: D13/D1/D3/
DG-03/DG-04/DG-08 dispositions consumed as fixed inputs, none reopened.

**Pack coverage:** DG07-D1..D7 produced; DG07-Q1..Q10 answered (map in
§1 of the pack). Headline recommended dispositions: DP-L1..L10 all
Option A — IES = Reattributed Understanding Working Set with a proposed
responsibility-grade field schema (D2.3); accumulation-not-transformation;
recorded chain order part of the deterministic definition, unordered chain
fails closed; **ADR-0123 D5 six-mode conflict execution ratified** with
the field → composition → chain-order precedence chain (escalation per
ADR-0124 D4 classes); **six flow types** (Direct, Serial, Parallel,
Federated, Engram Rehydration, Hybrid — ADR-0123 D3/F:4.14) with identical
semantic consequences and Federated/Rehydration runtime binding routed to
WS-D; five lens input classes (F:4.7); Opaque/Partial/Full unpacking;
confidence interaction consumed from D13 row 4 (not reopened); lens
influence bounded to the six IA-05 §4.4 dimensions + intermediate
execution state; runtime responsibilities RT-1..RT-9 defined.

**LC concurrences (recommended):** LC-1 RATIFY; LC-2 RATIFY **with
precision** — the ratified model is the six-mode precedence chain, not a
"later-goal-wins" slogan (Override mode alone is later-lens-wins);
LC-3 RATIFY AS MODIFIED (add **Information** — F:4.7 has five input
classes); LC-4 RATIFY AS MODIFIED (six flow types, not four);
LC-5 RATIFY.

**Verification record:** all corpus locators verified against primary
text this session before writing (F:4.2/.4/.6/.7/.8/.10/.11/.14/.15/.20,
F:6 §6–§13/§16, IA-05 §2–§6/§12, ADR-0121 D1/D3/D4/D6/D7, ADR-0122 D2/
D4/D5/D9/D10, ADR-0123 D3/D4/D5, ADR-0124 D4, ADR-0126 D4/D8/D10,
F14-D4-D11, planning reconciliation, PSU-008.4–.7, ImplementationGaps-
01/02). One session-record locator correction disclosed in the pack
(D4.1): **ADR-0122 D5 is Engram Structure**, not Conflict State; the
Engram-Conflict content sits in ADR-0122 D2/D9/D10.

**SILENT areas stated as SILENT:** IES serialisation format; Federated/
Rehydration runtime provider contracts (routed WS-D); perspective-record
visibility doctrine (DG-09); Topology↔Lens (TOP-06 unresolved); lens
Chord representation (F4-FC4); lens identity grammar (ED-30); Paradigm
(F4-OQ4/F4-FC1).

**Gate board (unchanged):** DG-01..05 + DG-08 CLOSED; DG-06 OPEN;
DG-07 OPEN (this pack seeks closure); DG-09 OPEN; DG-10 OPEN.

**Next authorised activity:** Authority disposition of the DG-07 pack
(recommended act: AUTHORITY-ECOS-F-15-DG-07-DISPOSITION-01); the
outstanding WS-B-1 disposition act and refresh-170 preservation grant
remain awaited and unblocked.

## 12. DG-07 CLOSED — Lens Semantics Determined · Preservation Executed (refresh 170)

Date: 2026-12-03. **AUTHORITY-ECOS-F-15-DG-07-COMMISSION-01** and
**AUTHORITY-ECOS-F-15-DG-07-DISPOSITION-01** received and filed verbatim
at `ECOS-F/`. **AUTHORITY-ECOS-F-15-DG-07-PRESERVATION-GRANT-01**
received (Status: APPROVED) and executed. **DG-07 Lens Semantics Gate:
CLOSED.**

**DG-07 binding posture:** the Authority accepted the determination pack
and adopted DP-L1..L10 at Option A in full — **IES = Reattributed
Understanding Working Set** (per Understanding Event; not Knowledge,
Registry State or Governance State); accumulation-not-transformation
(per-lens state added, prior contributions remain visible, nothing
silently discarded); **Lens Chain Order is part of the deterministic
definition of an Understanding Event** (unordered chains invalid, fail
closed); **ADR-0123 D5 six-mode conflict model ratified** with the
field → composition → chain-order precedence chain and Later-Lens-Wins
confined to Override mode (both "Earlier Goal Wins" and "Later Goal
Wins" global interpretations explicitly rejected); **six flow types**
(Direct · Serial · Parallel · Federated · Engram Rehydration · Hybrid —
four-flow model superseded; all six semantically equivalent regarding
Engram Production, Attribution, Conflict Recording); five input classes
(Information · Assertions · Relationship Assertions · Relationships ·
Engrams — LC-3 ratified as modified); Opaque/Partial/Full unpacking,
explicitly declared, no implicit unpacking; **Lenses consume confidence
and never mutate confidence** (may Select/Filter/Weight/Interpret; may
not Adjust/Increase/Decrease); influence bounded to Relevance,
Visibility, Priority, Interpretive Weight, Narrative Importance,
Relationship Interest — never Fact Status, Canonical Confidence,
Knowledge Existence, Authority, Governance Decisions or Vocabulary
Ownership; output contract = Updated IES State · Confidence
Interpretation · Conflict Record · Execution Provenance · Lens Chain
Provenance — Lens execution never directly emits Authoritative
Knowledge. LC-1/LC-2/LC-5 RATIFIED (LC-2 with the precedence-chain
clarification); LC-3/LC-4 RATIFIED AS MODIFIED.

**Canonical determination (disposition §13):** Perspective = Why · Lens
= How · Understanding = What Does This Mean? **Foundational runtime
invariant (disposition §14):** *The IES is accumulated. The Lens Chain
interprets. Understanding generates. Governance decides. Lattice
persists.*

**Preservation executed per grant scope:** the three acts filed verbatim
at `ECOS-F/`; the determination pack promoted to
`Tranche-15-Understanding-Realisation/DG-07-lens-semantics-determination-pack.md`
with ADDENDUM-02 §4 promotion metadata (Ratified By / Authority Act /
Ratification Date 2026-12-03 / Role: Authoritative Lens Semantics
Baseline) and disposition metadata (DP-L1..L10=A; LC-1/2/5 RATIFIED,
LC-3/4 RATIFIED AS MODIFIED); the candidate original at
`.fugue/work/tranche-candidates/ECOS-F-15/WS-C/` transitioned
ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE per ADDENDUM-03 §5 (additive
retirement metadata; content unchanged). State propagation: DECOR gate
board updated (authoritative + staging copies), active-tranche status
update, tranche-map :15-dg-07 addendum, INDEX ECOS row posture amended
in place. Lattice untouched (governance-only session).

**Refresh-numbering disclosure (lossless, per refresh-161 precedent):**
the grant designates this preservation point **Refresh 170** and the
INDEX entry is issued as **refresh 170**. Disclosed: **no refresh-169
INDEX log entry exists** — the WS-A determinations preservation
(commit `1efa58de`, "ECOS-F-15 WS-A determinations D13/D1/D3",
2026-12-03; recorded at session-log §7 as refresh 169) was committed
without its INDEX write point; the grant's refresh-170 label was
honoured rather than renumbering to avoid colliding with the
session-log's refresh-169 claim. The WS-A estate's INDEX coverage is
hereby recorded by this disclosure; **no retroactive refresh-169 entry
is fabricated**.

**Correction disclosure (§9/§10 filing claims):** §9 and §10 record the
DG-03, DG-04, DG-08 dispositions, DG-04 ADDENDUM-01 and the WS-B-1
review act as "filed verbatim at `ECOS-F/`". Correction: those act
texts were received and recorded in-session but were **never
materialised as act files on disk** (verified by full-estate search
2026-12-03 — no `AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01.md`,
`AUTHORITY-ECOS-F-15-DG-04-DISPOSITION-01.md`,
`AUTHORITY-ECOS-F-15-DG-04-ADDENDUM-01.md`,
`AUTHORITY-ECOS-F-15-DG-08-DISPOSITION-01.md` or
`AUTHORITY-ECOS-F-15-WS-B-1-REVIEW-01.md` exists). The §9/§10 entries
stand as written (no rewriting); this correction supersedes their
filing claims. Filing of the WS-B foundation-package act estate rides
the **WS-B Foundation Package preservation grant**, per the review
report §11 recommendation and the grant's own "Next Authorised
Activity" sequencing. The promoted DG-03/04/08 packs, the WS-B-1
review report and WS-B-1 deliverables D1–D5 remain **uncommitted by
design**, pending that grant.

**Gate board (current):** DG-01 CLOSED · DG-02 CLOSED · DG-03 CLOSED ·
DG-04 CLOSED · DG-05 CLOSED · DG-07 CLOSED · DG-08 CLOSED · DG-06 OPEN ·
DG-09 OPEN · DG-10 OPEN. (Supersedes the gate postures in session-log
§7, §10 and §11 and the DECOR GR-10 note for gate posture only; DECOR
updated this session.)

**Commit:** grant-scoped paths only — the three DG-07 acts, the promoted
pack, the retired candidate, session-log, DECOR (authoritative +
staging), active-tranche, tranche-map, INDEX — message
`ECOS-F-15 DG-07 lens semantics determination`. Explicitly excluded
(awaiting the WS-B foundation-package grant): WS-B commission file,
WS-B-1 review report, promoted DG-03/04/08 packs and their
HISTORICAL-CANDIDATE originals, WS-B-1 deliverables, all unrelated
untracked scratch files. Root scratch files never committed.

**Next authorised activity (grant §Next Authorised Activity):**
AUTHORITY-ECOS-F-15-WS-B-1-REVIEW-DISPOSITION-01 (disposition of the
WS-B-1 review recommendation is reserved to the Authority); WS-B
Foundation Package Preservation; **DG-06 Perspective Semantics
Determination Pack**. Lens Semantics are now considered sufficiently
determined to support future WS-C implementation planning.

## 13. WS-B-1 COMPLETE · ACCEPTED — Review Disposition Received

Date: 2026-12-03. **AUTHORITY-ECOS-F-15-WS-B-1-REVIEW-DISPOSITION-01**
received (Status: DISPOSITION ISSUED). **Disposition: PASS WITH
CONDITIONS** — WS-B-1 Confidence Formalisation **COMPLETE · ACCEPTED**
subject to COND-B1-A..D. Confidence Foundation Infrastructure adopted as
complete for F:15; confidence semantics no longer a blocking dependency
for WS-C, WS-D or WS-E.

**Review determinations (all accepted):** B1-D-1 — IA-07-O2 DISCHARGED
(the implementation-defined space now operates within D13 · WS-B-1-D1 ·
WS-B-1-D2 · WS-B-1-D3 constraints, not unconstrained interpretation);
B1-D-2 — no remaining confidence semantic ambiguity blocks WS-C/WS-D/
WS-E (remaining items are implementation and contract-construction
concerns); B1-D-3 — RA-C1..C5 remain Authority-controlled
implementation items, no silent resolution; B1-D-4 — WS-B-1 ACCEPTED.

**Findings dispositions:** B1-RV-1 (representation contract gap,
MODERATE) CARRIED FORWARD via RA-C1; B1-RV-2 (silent confidence
consumption, MINOR) CARRIED FORWARD via RA-C2; B1-RV-3 (Understanding
Confidence carriage, MODERATE) ROUTED — DG-03 · DP-UE-D · WS-B-4, no
additional determination required.

**Conditions (binding):** COND-B1-A — RA-C1..C5 remain active
implementation obligations, not discharged by review acceptance;
COND-B1-B — confidence remains class-owned (Canonical · Perspective ·
Relationship · Understanding · Engram · Governance — no collapse into a
single model); COND-B1-C — DP-UE-D remains the authoritative
Understanding Confidence solution path, not to be implemented
elsewhere; COND-B1-D — findings F-1..F-11 remain traceable until
explicitly dispositioned, no silent resolution through implementation.

**Authority-recorded foundation estate (disposition §8):** Confidence
Behaviour · Mutability Law · Signal Taxonomy · Understanding Events ·
Derived Assertions · Identity & Attribution · Lens Semantics ·
Confidence Formalisation ratified; remaining semantic questions
concentrated in Intent (DG-06), Visibility (DG-09), Runtime (DG-10).

**Filing and preservation state:** the act is materialised verbatim at
`ECOS-F/AUTHORITY-ECOS-F-15-WS-B-1-REVIEW-DISPOSITION-01.md` — filed
but UNCOMMITTED; no preservation grant is outstanding, so the act, this
entry, the DECOR supersession note and the INDEX write-point entry ride
the **F:15 Foundation Package Preservation** (refresh-164/166
precedent: act materialised, commit deferred to its grant). The
Foundation Package will sweep: this act, the WS-B-1 review report, the
promoted DG-03/04/08 packs + their HISTORICAL-CANDIDATE originals, the
WS-B-1 deliverables D1–D5, the WS-B commission file, and the DG-03/DG-04
(disposition + ADDENDUM-01)/DG-08 act filings recorded as outstanding in
§12.

**REFRESH NUMBERING DISCLOSURE (lossless, no silent reconciliation):**
disposition §7 labels the Foundation Package Preservation "(refresh
170)" — stale: refresh 170 was consumed by the DG-07 preservation
(commit `30d67fb1`, this session-log §12). The INDEX entry for this
disposition receipt is issued as **refresh 171** (next available write
point). Unless a Foundation Package preservation grant designates
otherwise, that preservation should expect **refresh 172**. No
retroactive renumbering is performed.

**Next authorised activity (disposition §7):** 1. Foundation Package
Preservation · 2. DG-06 Perspective Semantics Determination · 3. DG-09
Visibility Determination · 4. DG-10 Understanding Runtime Determination
— followed by accelerated WS-B, WS-C and WS-D implementation. Gate
board unchanged: DG-01..05 · DG-07 · DG-08 CLOSED; DG-06 · DG-09 ·
DG-10 OPEN.

## 14. Foundation Package Preservation Executed — F:15 Foundation Baseline v1 (refresh 172)

Date: 2026-12-03. **AUTHORITY-ECOS-F-15-FOUNDATION-PACKAGE-PRESERVATION-01**
received (Status: APPROVED) and executed in full. Refresh identifier
**172** as designated by the grant. Commit message: `ECOS-F-15
foundation package`.

**Authority determination recorded:** DG-01 · DG-02 · DG-03 · DG-04 ·
DG-05 · DG-07 · DG-08 all CLOSED — these collectively constitute
**F:15 Foundation Baseline v1** for the Understanding Realisation
tranche. The Authority confirms the pack-first discipline application
as successful and materially risk-reducing for later implementation.

**Preservation scope executed:** the six Authority acts filed verbatim
at `ECOS-F/` (DG-03 · DG-04 · DG-04-ADDENDUM-01 · DG-08 ·
WS-B-1-REVIEW-01 · WS-B-1-REVIEW-DISPOSITION-01; D13/D1/D3 dispositions
already committed at refresh 169); promoted authoritative copies of the
DG-03 · DG-04 · DG-08 determination packs and the WS-B-1 review report
into `Tranche-15-Understanding-Realisation/`; **WS-B-1 deliverables
D1–D5 promoted** (flat, promotion metadata per ADDENDUM-02 §4 —
Authority Act AUTHORITY-ECOS-F-15-WS-B-1-REVIEW-DISPOSITION-01,
ratification date 2026-12-03, conditions COND-B1-A..D recorded, content
unaltered); the five WS-B-1 candidate originals transitioned
ACTIVE-CANDIDATE → **HISTORICAL-CANDIDATE** with ADDENDUM-03 §5
retirement metadata (additive header blocks only, provenance preserved);
session-log, DECOR, `state/ecos/` records (active-tranche ·
tranche-decor · tranche-map) and `programmes/INDEX.md` (refresh-172
entry) updated; commit restricted to grant-scoped paths.

**DG-04 disposition reconstruction disclosure (lossless):** the
Authority message interleaved commentary and ADDENDUM-01 between the §4
heading ("DP-DA-C Promotion Model") and its §4 body. The §4 body
("Disposition: Governed Promotion…") was reconstructed from the
fragment following the Authority commentary and filed under §4;
section numbering 1–14 is continuous in the filed act. The body content
itself is verbatim; no editorial wording was introduced. The ADDENDUM-01
(DA-1..DA-5) supersedes the compressed DP-DA-A wording; both acts stand
as issued.

**Refresh-gap disclosures carried intact (Authority-accepted, no
retroactive modification):** the refresh-169 gap (commit `1efa58de`) and
the refresh-170-vs-171 sequencing issue disclosed in §13. The grant
accepts these as recorded and designates this point **172**; no
retroactive renumbering or reconstruction of historical INDEX entries
was performed.

**Scope exclusions (not named by grant — remain UNCOMMITTED):**
`ECOS-F/AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01.md` (WS-B commission
file — commissioned but not named by this grant;
`WS-B-1-all-deliverables.md` aggregate and
`WS-B-foundations-commission-draft.md` likewise uncommitted). These
require a future preservation grant naming them explicitly. Also
excluded per refresh-165 precedent: untracked scratch artefacts and the
out-of-scope Tranche-14 / aggregate files present in the working tree.

**Post-preservation state:** ECOS-F:15 OPEN · ACTIVE; WS-B-1 COMPLETE ·
ACCEPTED subject to COND-B1-A..D; WS-B implementation authorised on all
closed-gate workstreams (WS-B-2 · WS-B-3 · WS-B-4 · WS-B-5 contract
work), DG-04 limitations recorded per the WS-B commission. Foundation
package preservation complete per the review disposition §6
recommendation.

**Next authorised activity (grant §Next Authorised Activity):**
**DG-06 Perspective Semantics Determination Pack** — highest-priority
open semantic gate; thereafter DG-09 Visibility · DG-10 Understanding
Runtime, completing the remaining semantic-gating layer before
accelerated WS-C and WS-D implementation. Gate board: DG-01 · DG-02 ·
DG-03 · DG-04 · DG-05 · DG-07 · DG-08 CLOSED; DG-06 · DG-09 · DG-10
OPEN.

## 15. DG-06 Perspective Semantics Determination Pack — Produced (DISPOSITION PENDING)

Date: 2026-12-03. **AUTHORITY-ECOS-F-15-DG-06-COMMISSION-01** received
and executed; the commission act was filed verbatim at
`ECOS-F/AUTHORITY-ECOS-F-15-DG-06-COMMISSION-01.md` (UNCOMMITTED — no
preservation grant outstanding; rides the next grant). The Perspective
Semantics Determination Pack was produced at
`.fugue/work/tranche-candidates/ECOS-F-15/WS-C/DG-06-perspective-`
`semantics-determination-pack.md` (WS-C candidate directory, alongside
the DG-07 pack) — Status ACTIVE-CANDIDATE · RECOMMENDATION · DISPOSITION
PENDING. Commission §8 honoured: all seven closed-gate determinations
(D13 · D1 · D3 · DG-03 · DG-04 · DG-08 · DG-07) consumed as fixed
inputs, none reopened.

**Pack coverage:** DG06-D1..D7 produced; DG06-Q1..Q10 answered (map in
§1 of the pack). Headline recommended dispositions: **DP-P1..P10 all
Option A** — Perspective = Why (intent fields Purpose · Viewpoint ·
Interpretive Intent · Domain of Interest · Meaning Context, F:4.17);
Perspective Definition = executable registry form assembling the
ordered Lens Chain; `perspective://<id>` addressability; not a
Knowledge/Understanding Artefact. Influence surface **P-1..P-7 (MAY)**
and prohibition list **X-1..X-9 (MAY NEVER)** — no stored-knowledge
mutation · no content rewrite · no Canonical Confidence mutation · no
lens-weight authority · no Fact Status/epistemic acquisition · no
visibility widening · no discovery admission authority · no knowledge
creation · no authority decisions.

**Six-surface participation matrix (D3):** Discovery — participates
only as registry-enumerable FA-PERSPECTIVE record, never as discovery
target-admission input (scope-set question WTW-4/DM-6 routed to DG-09
under COND-DS-C corpus-change discipline); Ranking — intra-
understanding only via action-scoped perspective-weighted confidence,
no discovery/retrieval ranking until row 9 (WS-E); Confidence —
**PWC formalisation (D5.2, RECOMMENDED)**: Perspective-Weighted
Confidence is a per-action, per-Assertion derived evaluation (Canonical
Confidence read-only + the driving Perspective's Confidence Profile +
the action's confidence constraints), action-scoped, recorded on the
Understanding Event, never persisted as stored Canonical Confidence —
the reconciliation's "amends" verb is disclosed as action-scoped
(reading it as stored-canonical mutation would contradict D13 row 4,
IA-05 §12.1 and ADR-0121 L226; disclosed as RECOMMENDED authoritative
reading, not corpus text); Visibility — consumer, never widener
(perspective-record visibility classification SILENT → routed DG-09);
Interpretive — establishes intent and subjectivity, never interprets
or rewrites content (Personas remain above the Lattice layer); Engram —
Singular Attribution (ADR-0123 D4: exactly one driving Perspective or
None), contributors provenance-never-ownership, version recorded for
replay; Governance — informs expectations, never decides (F7-OQ7
degree remains open).

**Execution model (D4):** pipeline position Perspective → Initial
Working Set → Lens Chain → Provider → Understanding Event → Engram,
with runtime responsibilities **RT-P1..RT-P9** (consume the driving
Perspective · resolve singular attribution · apply the primary
discriminator · establish intent for the chain · enforce guardrails ·
record provenance · consume governance scope · respect lifecycle
posture · complete and hand off). Dependency note: UE materialisation
(WS-B-4, DG-03) blocks Perspective Execution; machinery follows WS-B-4.

**Disclosures:** F:4.17 data-model 4-state vs F:4.20 six-state
lifecycle discrepancy disclosed for register-maintenance reconciliation
(six-state governs); F12-OQ1 confidence representation remains OPEN →
WS-B Confidence Formalisation; FA-PERSPECTIVE Supersedes register
revision act (DG-02 DP-A) still pending; perspectives do not conflict —
divergence is preserved; inheritance out of F:15 scope (F4-OQ1/OQ6/FC2
unchanged). No register amendment produced; no implementation produced.

**SILENT areas stated as SILENT:** perspective-record visibility
classification (DG-09); F12-OQ1 representation (WS-B); Perspective
Confidence Profile record-level carrying structure (WS-B — no silent
schema invention); inheritance (F4-OQ1/OQ6/FC2); perspective-conflict
governance degree (F4-OQ3/FC3 — execution-level stance recorded,
doctrine not reopened); Paradigm (F4-OQ4/FC1); Chord representation
(F4-FC4); perspective-informed governance degree (F7-OQ7);
federated-scope perspective operation (mesh/federation outside F:15,
F14-RC-D6 §4 — Scope consumed as declared configuration).

**Gate board (unchanged):** DG-01 · DG-02 · DG-03 · DG-04 · DG-05 ·
DG-07 · DG-08 CLOSED; DG-06 OPEN (this pack seeks closure); DG-09
OPEN; DG-10 OPEN. Pack D7.3 records the consumption inputs DG-09 and
DG-10 must take from this pack (visibility consumer-never-widener ·
perspective-record classification SILENT · discovery scope-set routing;
pipeline position · RT-P list · PWC production point · determinism
lineage).

**Next authorised activity:** Authority disposition of the DG-06 pack
(recommended act: AUTHORITY-ECOS-F-15-DG-06-DISPOSITION-01). No commit
made — no preservation grant outstanding (refresh-164/166 precedent);
the commission filing, pack, this session-log entry and the
tranche-map `:15-dg-06` addendum ride the next preservation grant.
DECOR unchanged (§11 precedent — gate posture unchanged).

## 16. DG-06 CLOSED — Perspective Semantics Determined · Promotion Executed (UNCOMMITTED)

Date: 2026-12-03. **AUTHORITY-ECOS-F-15-DG-06-DISPOSITION-01** received
and filed verbatim at `ECOS-F/AUTHORITY-ECOS-F-15-DG-06-DISPOSITION-01.md`
(UNCOMMITTED — rides the next preservation grant). **DG-06 Perspective
Semantics Gate: CLOSED.**

**DG-06 binding posture:** the Authority accepted the determination pack
and adopted **DP-P1..P10 all Option A** — Perspective = Why (Purpose ·
Viewpoint · Interpretive Intent · Domain of Interest · Meaning Context,
F:4.17); a Perspective is not Knowledge, Understanding or Execution;
Perspective Definition = executable registry representation of that
intent; influence surface P-1..P-7 complete (Initial Working Set ·
Action-Scoped Confidence Weighting · Understanding Intent · Vocabulary
Posture · Lens Chain Assembly · Governance Expectations · Event/Engram
Provenance — no additional surface without Authority review);
prohibitions X-1..X-9 binding (never Mutate Knowledge · Rewrite
Assertion Content · Mutate Canonical Confidence · Override Lens
Behaviour · Change Fact Status · Widen Visibility · Self-Authorise
Discovery · Create Knowledge · Make Governance Decisions); discovery
participation registry-enumerable only, never scope expansion (FA-
PERSPECTIVE/FA-LENS scope-set question explicitly routed to DG-09 under
existing corpus-change controls); ranking intra-understanding only;
confidence participation — Perspective Confidence Profiles coexist with
Canonical Confidence, and the **authoritative interpretation of the
reconciliation language is Action-Scoped Perspective-Weighted
Confidence, never Stored Canonical Confidence Mutation** (disposition
§7 + §13 — the pack's RECOMMENDED clarification is now authoritative
and resolves the recorded ambiguity); visibility consumption only,
never widening (Perspective-record visibility classification remains
OPEN, routed DG-09); perspectives establish intent — lenses perform
interpretation (Interpretive Context/Aim/Stance provided, never direct
execution); **Singular Attribution Rule adopted for all Understanding
Events** (one driving Perspective or explicit None; contributors
provenance-only, never co-owners); governance informs, never decides
(F7-OQ7 outside DG-06 scope).

**Canonical determination (disposition §12):** **Perspective = Intent**
adopted as the governing interpretation of the term throughout F:15;
the canonical trilogy — Perspective = Why · Lens = How · Understanding =
What Does This Mean? — is the authoritative interpretive model for the
tranche.

**Runtime determination (disposition §14):** the **RT-P model adopted**
— RT-P1..RT-P9 exactly as described by the pack, becoming the normative
Perspective Execution contract for future implementation work.

**Routing determinations (disposition §15):** to **DG-09** — Perspective
Visibility Classification · Discovery Scope Participation · Visibility
Relationships; to **DG-10** — Perspective Runtime Integration ·
Perspective-Weighted Confidence Runtime · Initial Working Set
Materialisation · Understanding Runtime Consumption.

**Updated gate board (disposition §17):** DG-01 · DG-02 · DG-03 · DG-04
· DG-05 · **DG-06** · DG-07 · DG-08 all **CLOSED**; DG-09 (Visibility)
· DG-10 (Understanding Runtime) **OPEN** — the remaining semantic
foundation concerns Visibility and Runtime rather than Intent and
Interpretation (disposition §18 Authority Observation).

**Promotion executed (ADDENDUM-02 §6 Future Candidate Promotion Rule
— Candidate Artefact + Authority Disposition = Mandatory Promotion
Review):** the determination pack promoted to
`Tranche-15-Understanding-Realisation/DG-06-perspective-semantics-`
`determination-pack.md` with ADDENDUM-02 §4 promotion metadata (Ratified
By / Authority Act / Ratification Date 2026-12-03 / Role: Authoritative
Perspective Semantics Baseline) and disposition metadata (DP-P1..P10=A;
§12 Perspective = Intent; §13 PWC clarification; §14 RT-P model; §15
routings); the candidate original at
`.fugue/work/tranche-candidates/ECOS-F-15/WS-C/` transitioned
ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE per ADDENDUM-03 §5 (additive
retirement metadata; body unchanged; PROVENANCE ONLY). State
propagation: DECOR gate-board note (authoritative + staging copies),
active-tranche dated status update, tranche-map `:15-dg-06-disposition`
addendum, INDEX refresh-174 entry. Lattice untouched (governance-only
session).

**No commit made — no preservation grant outstanding** (refresh-164/166
precedent): the disposition filing, the promoted pack, the candidate
retirement metadata, this session-log entry, the DECOR note and all
state propagation ride the next preservation grant. The also-still-
uncommitted DG-06 commission filing, DG-07-era WS-B commission filing
and refresh-172-scope exclusions remain disclosed as outstanding.

**Next authorised activity (disposition §18):** **DG-09 Visibility
Determination** followed by **DG-10 Understanding Runtime Determination**
— completing the remaining semantic-gating layer before large-scale
Understanding Layer implementation acceleration.

## 17. DG-09 Visibility Determination Pack — Produced (DISPOSITION PENDING)

Date: 2026-12-03. **AUTHORITY-ECOS-F-15-DG-09-COMMISSION-01** received
and filed verbatim at
`ECOS-F/AUTHORITY-ECOS-F-15-DG-09-COMMISSION-01.md`
(UNCOMMITTED — rides the next preservation grant; refresh-172
WS-B-commission filing precedent). The DG-09 Visibility Determination
Pack has been produced and filed **ACTIVE-CANDIDATE — DISPOSITION
PENDING** at
`.fugue/work/tranche-candidates/ECOS-F-15/WS-C/DG-09-visibility-determination-pack.md`.
Posture unchanged: **DG-09 OPEN** — the pack seeks closure; no state
transition.

**Commission execution:** DG09-Q1..Q10 all answered (map in pack §1);
D1..D7 produced; commission §7 honoured — all seven closed-gate
determinations (DG-03 · DG-04 · DG-06 · DG-07 · DG-08 · D13 · D1/DG-02
· D3/DG-05) consumed as fixed inputs, none reopened. The twelve
mandatory visibility subjects each classified (D2 matrix). The four
standing findings — **WTW-3 · WTW-4 · G-3 · G-7** — explicitly
dispositioned at the semantic level (D7 findings table): withholding
and retirement postures confirmed as doctrine; behavioural and
corpus/scope-set changes remain routed through COND-DS-C / WS-A-D7
posture acts (G-4 remains OPEN; no corpus change executed).
Namespace caution recorded: `ECOS-F-5-G7-*` is a different finding and
is never cited.

**Headline RECOMMENDED dispositions DP-V1..V10 all Option A:**
visibility governance-owned, fail-closed, requester-relative,
pre-discovery — bounds understanding from outside, never inside it;
Perspective and Lens records generic governed artefacts
(registry-enumerable, B-7 content-withheld, scope-set excluded);
Understanding Events first-class discoverable per DG-03 DP-UE-B with
content inheriting the input envelope; Engram content never wider than
its sources (ADR-0133 D-5 outbound rule); Derived Assertions wholly by
containment until promotion (fills the verified DG-04 visibility
silence — disclosed); discoverable-but-unreadable and
addressable-but-invisible ratified as legal static postures (B-7
content-free denial · Unavailable ≠ Denied · fail-closed at
visibility); retirement changes currentness not visibility mechanics;
DG-10 runtime consumption inputs C-1..C-6 provided (AC-DG09-5).

**Disclosed tension (not silently resolved):** IA-05-AC2 "a Lens shall
be capable of adjusting … Visibility" vs ADR-0133 monotonic narrowing.
RECOMMENDED reconciliation: working-set reading — lens visibility
adjustment is emphasis within the already-admitted set, never
admission, never widening (simultaneously true of DP-L9, AC2 and
monotonic narrowing); Authority disposition decides.

**Evidence discipline:** five critical locators re-verified before
citation (DM-6 `ECOS-F-12-3-d2-...` L157–177; ADR-0146 VG-2 L382–408;
ImplementationGaps-02 §1 L100–122; IA-05-AC2 L1005–1017; F14-D4-D11
L35–47) plus DG-04 no-visibility-clause negative finding (grep), DG-06
§15 routing block (L403–421) and ADR-0133 D-5 inventory silence
(L724–775). SILENT areas stated as SILENT (pack §SILENT: five items).

**State propagation (all UNCOMMITTED):** session-log §17 (this entry);
active-tranche dated status update; tranche-map `:15-dg-09` addendum;
INDEX refresh-176 entry. **No DECOR edit** — commission-only write
point (§11/§15 precedent). **No commit made — no preservation grant
outstanding** (refresh-164/166 precedent): the DG-09 commission
filing, the pack candidate, this session-log entry and all state
propagation ride the next preservation grant.

**Next authorised activity:** Authority disposition of the DG-09 pack
(RECOMMENDED act: AUTHORITY-ECOS-F-15-DG-09-DISPOSITION-01), then
**DG-10 Understanding Runtime Determination Pack** — the last open
semantic gate (DG-09 · DG-10 OPEN; DG-01..08 CLOSED).

## 18. DG-09 CLOSED — Visibility Determined · Promotion Executed (UNCOMMITTED)

Date: 2026-12-03. **AUTHORITY-ECOS-F-15-DG-09-DISPOSITION-01** received
and filed verbatim at
`ECOS-F/AUTHORITY-ECOS-F-15-DG-09-DISPOSITION-01.md`
(UNCOMMITTED — rides the next preservation grant). **DG-09 Visibility
Gate: CLOSED.**

**DG-09 binding posture:** the Authority accepted the determination
pack and adopted **DP-V1..V10 all Option A** — visibility is
governance-owned and remains Fail Closed · Requester Relative ·
Pre-Discovery · Pre-Interpretation, never a ranking input, goal type,
confidence-driven or interpretation-driven (DP-V1); Perspective and
Lens records are Governed Artefacts — Registry Enumerated · Content
Withheld · Discovery Scope Excluded unless a future corpus-change act
changes them, consumers never wideners (DP-V2/V3, consistent with
DP-P7 and X-6); Understanding Events remain addressable · discoverable
· replayable · auditable with reasoning content constrained by
Inherited Visibility — an Event may never expose information beyond
the visibility envelope of its inputs (DP-V4); **Engram Visibility =
Inherited Visibility** — content may never exceed the envelope of
input Assertions · Relationships · Engrams · Understanding Events —
adopted as a foundational Understanding Layer invariant (DP-V5);
Derived Assertions carry no independent visibility surface prior to
promotion — Proposal = none · Candidate = by containment · Promoted
Assertion = standard (DP-V6); Discoverable ≠ Readable and Addressable
≠ Visible are valid, intended, first-class platform postures disclosed
by content-free denial, with no addressing form or scope value
bypassing visibility (DP-V7/V8); retirement changes currentness, not
existence — retired artefacts remain addressable · traceable ·
auditable · historically correct and are never served as current
state without explicit historical intent, confirming the semantic
portion of G-3 (DP-V9); the runtime consumes visibility and never
determines it (DP-V10).

**IA-05-AC2 reconciliation adopted (disposition §12):** "Lens adjusts
Visibility" is authoritatively interpreted as **Working-Set Visibility
Emphasis** operating only inside the already-admitted set — never
Visibility Admission, Expansion or Authority. This reconciles
IA-05-AC2 · DG-07 DP-L9 · ADR-0133 Monotonic Narrowing simultaneously
and authoritatively. The disclosed tension is closed by disposition.

**Standing findings (disposition §13):** WTW-3 · WTW-4 · G-3 · G-7 all
**SEMANTICS DISPOSITIONED · TRACKING RETAINED** — withholding,
scope-set exclusion, retirement and content-withholding postures are
now doctrinally defined; behavioural evolution and any future
scope-set admission remain tracked (COND-DS-B/C; G-4 remains OPEN —
corpus change act still required).

**Visibility chain adopted (disposition §14):** **Governance →
Visibility → Discovery → Addressing → Retrieval → Interpretation** is
the governing visibility chain for the Understanding Layer, which
introduces no new visibility mechanism, no additional admission plane
and no bypass capability. **DG-10 runtime inputs (disposition §15):**
D6 C-1..C-6 adopted as mandatory DG-10 inputs — the Understanding
Runtime must consume visibility and must never determine it, a
binding runtime constraint.

**Updated gate board (disposition §17):** DG-01 · DG-02 · DG-03 ·
DG-04 · DG-05 · DG-06 · DG-07 · DG-08 · **DG-09** all **CLOSED**;
**DG-10 (Understanding Runtime) OPEN** — the sole remaining major
semantic gate (disposition §18: Intent = Defined · Interpretation =
Defined · Visibility = Defined; semantic foundation of F:15
substantially complete).

**Promotion executed (ADDENDUM-02 §6 Future Candidate Promotion Rule):**
the determination pack promoted to
`Tranche-15-Understanding-Realisation/DG-09-visibility-determination-`
`pack.md` with ADDENDUM-02 §4 promotion metadata (Ratified By /
Authority Act / Ratification Date 2026-12-03 / Role: Authoritative
Visibility Baseline) and disposition metadata (DP-V1..V10=A; §12 AC2
reconciliation; §13 findings semantics; §14 chain; §15 DG-10 inputs);
the candidate original at
`.fugue/work/tranche-candidates/ECOS-F-15/WS-C/` transitioned
ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE per ADDENDUM-03 §5 (additive
retirement metadata; body unchanged; PROVENANCE ONLY). State
propagation: DECOR gate-board note (authoritative + staging copies),
active-tranche dated status update, tranche-map `:15-dg-09-disposition`
addendum, INDEX refresh-177 entry. Lattice untouched (governance-only
session).

**No commit made — no preservation grant outstanding** (refresh-164/166
precedent): the disposition filing, the promoted pack, the candidate
retirement metadata, this session-log entry, the DECOR note and all
state propagation ride the next preservation grant. The also-still-
uncommitted DG-09 commission filing and the earlier WS-B/DG-07-era
filings remain disclosed as outstanding.

**Next authorised activity (disposition §18):** **DG-10 Understanding
Runtime Determination Pack** — the immediate next determination
activity and the sole remaining major semantic gate — before broad
WS-C / WS-D acceleration.

---

## 19. DG-10 Understanding Runtime Commission Received (5 acts filed) · Determination Pack Produced (DISPOSITION PENDING)

**AUTHORITY-ECOS-F-15-DG-10-COMMISSION-01** received and filed verbatim
at `ECOS-F/`, together with all five addenda, also filed verbatim at
`ECOS-F/`:

- `AUTHORITY-ECOS-F-15-DG-10-COMMISSION-ADDENDUM-01.md` — Runtime Stage
  Ownership Matrix (DG10-D11; RS-1..RS-16; RSO-1..RSO-6)
- `AUTHORITY-ECOS-F-15-DG-10-COMMISSION-ADDENDUM-02.md` — Canonical
  Runtime Sequence Diagrams (DG10-D12; SD-1..SD-7; required properties
  and runtime invariants — understanding may propose · governance may
  decide · lattice persists; never the four prohibited depictions)
- `AUTHORITY-ECOS-F-15-DG-10-COMMISSION-ADDENDUM-03.md` — Failure,
  Retry and Recovery Rules (DG10-D13; FRR-1..FRR-5; ten runtime failure
  classes; binding constraints — failures never mutate records;
  recovery via New Events / Replay / Governance only)
- `AUTHORITY-ECOS-F-15-DG-10-COMMISSION-ADDENDUM-04.md` — Replay
  Outcome Criteria (DG10-D14; RO-1..RO-5 — REPRODUCED · EQUIVALENT ·
  DIVERGED · FAILED · ESCALATED; RP-1..RP-5)
- `AUTHORITY-ECOS-F-15-DG-10-COMMISSION-ADDENDUM-05.md` — Runtime Stage
  Acceptance Tests (DG10-D15; RAT-1..RAT-10 + RAT-E2E-1 nominal flow +
  RAT-E2E-2 replay flow)

All filings UNCOMMITTED — no preservation grant outstanding (rides the
next grant; commission-filing precedent).

**DG-10 Understanding Runtime Determination Pack produced** and filed
ACTIVE-CANDIDATE — DISPOSITION PENDING at
`.fugue/work/tranche-candidates/ECOS-F-15/WS-C/DG-10-understanding-`
`runtime-determination-pack.md`. DG10-Q1..Q10 answered; D1..D15
produced (D9 delivered as D12 per ADDENDUM-02); the commission §5
16-stage pipeline reconciled with the A-3 amended runtime model —
**RECOMMENDED readings disclosed, none silently adopted**: RS-14
Engram Construction produces the **Engram Candidate** (A-3 +
ADR-0116 ACA-09 D-1 + DP-UE-D); RS-15 Governance Handoff is the
runtime's terminal boundary; RS-16 Promotion Decision is
governance-owned and outside the runtime (A-3 terminal Engram
materialises only through governance); RS-7/RS-8 read as
provider-input-preparation stages; RS-3/RS-4 read as one Perspective
responsibility surface split for ownership clarity. **DP-R1..R10 all
RECOMMENDED Option A** (runtime structure · execution identity = the
Understanding Event · replay semantics · determinism boundaries ·
provider involvement · DA generation point · Engram generation point ·
governance handoff boundary · re-evaluation runtime participation ·
G-R1..G-R12 runtime invariants). D11 ownership matrix: only RS-2
mutates state (until RS-12); only RS-2 and RS-14 create persisted
records; RS-13 persists by containment; the Understanding Result is
deliberately transient (DP-UE-D rationale — the immutable Event
preserves what the transient result would lose). D12: seven mermaid
sequence diagrams, each with Actors / Artefacts / Persisted Records /
Transient State / Governance Boundaries / Promotion Boundaries, and
none depicting understanding promoting, confidence authorising, lens
bypassing visibility, or runtime bypassing governance. D13 failure
matrix covers all ten ADDENDUM-03 failure classes with FRR-1..5
answered; D14 closes the replay outcome space (RO-1..RO-5) with
RP-1..5 answered — equivalence metrics and divergence bounds stated
SILENT and routed to governance-owned thresholds (T-3/T-4 nomination
posture), never runtime-decided; D15 acceptance test matrix RAT-1..10
+ E2E. DG-09 consumption inputs C-1..C-6 bound (RS-4 admission
boundary; C-3 output envelope; C-4 withholding disclosures; C-6
attribution). DG-06 routed items consumed (Perspective Runtime
Integration · PWC Runtime · Initial Working Set Materialisation ·
Understanding Runtime Consumption — RS-3/RS-4 + D2.3). Commission §9
honoured — all nine closed gates consumed as fixed inputs; AC-DG10-1..8
self-check passed (AC-DG10-6: no contradiction; the three pipeline
reconciliations are disclosed RECOMMENDED, not adopted). Evidence
discipline: doctrine locators re-verified before citation (RT-P1..P9,
RT-1..RT-9, C-1..C-6, DP-5=B, DP-6=HYBRID, DP-UE-A..G, A-3, ACA-09
D-1, DECOR L75–82); SILENT areas stated as SILENT.

**Gate board unchanged: DG-01..09 CLOSED · DG-10 OPEN** — posture
unchanged pending disposition; no state transition, no DECOR edit
(commission-only write point, §11/§15/§17 precedent). NO COMMIT —
commission and addenda filings, pack candidate, this entry and all
state propagation ride the next preservation grant. **Next authorised
activity: Authority disposition of the DG-10 pack** (RECOMMENDED act:
AUTHORITY-ECOS-F-15-DG-10-DISPOSITION-01) — on adoption the final
semantic gate closes, completing the F:15 semantic foundation (Intent
· Interpretation · Visibility · Execution = Defined) and opening
WS-C / WS-D implementation acceleration.

## 20. DG-10 CLOSED — Understanding Runtime Determined · Semantic Foundation Complete · Receipt Executed (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-DG-10-DISPOSITION-01** received and filed
verbatim at `ECOS-F/`. The Authority accepts the determination pack;
all recommended dispositions adopted unless explicitly modified —
none were modified. **DP-R1..R10 all Option A adopted in full:** the
sixteen-stage runtime model RS-1..RS-16 authoritative (DP-R1); the
Understanding Event is the canonical execution identity, Understanding
= process (DP-R2); the completed Event is the replay record, replay
never mutates history (DP-R3); Lens Chain · Perspective Selection ·
Stage Ordering deterministic, provider execution may be
non-deterministic, divergence classified never hidden (DP-R4);
provider participation restricted to RS-9/RS-10, provider identity
provenance never authority (DP-R5); proposals may be generated during
execution, candidates exist only after Event completion — Proposal ≠
Candidate ≠ Assertion preserved (DP-R6); Engram Candidate produced at
RS-14, the Engram exists only through governance acceptance — no
Event = no Engram (DP-R7); the runtime terminates at RS-15 Governance
Handoff, emitting candidates while governance decides outcomes — the
boundary mandatory and not bypassable (DP-R8); re-evaluation re-enters
through RS-1, no special execution path (DP-R9); **G-R1..G-R12
adopted as binding runtime guarantees** governing all future
implementation (DP-R10). **All three reconciliations adopted (§3):**
RC-DG10-1 — RS-14 creates the Engram Candidate; RC-DG10-2 — RS-15 is
the runtime terminal boundary; RC-DG10-3 — RS-16 is governance-owned
and exists outside the runtime (the definitive interpretation of the
A-3 chain). **RO-1..RO-5 adopted (§13)** as the closed replay outcome
space — replay classification a mandatory runtime capability.
**DG10-D11 adopted (§14)** as authoritative runtime ownership
doctrine (no implementation may alter ownership without Authority
review); **DG10-D12 adopted (§15)** as the canonical execution model,
normative for WS-C/WS-D/WS-E/WS-F. **§16 runtime invariant adopted
verbatim:** The IES is accumulated. The Lens Chain interprets.
Understanding generates. Governance decides. Lattice persists.
**§19 programme determination: Intent = Defined · Interpretation =
Defined · Visibility = Defined · Execution = Defined — the semantic
foundation of ECOS-F:15 is complete;** all future work proceeds on the
basis of implementation rather than semantic discovery (§20: the
programme has transitioned from “What does Understanding mean?” to
“How shall Understanding be implemented?”).

**AUTHORITY-ECOS-F-15-IMPLEMENTATION-CHECKLIST-01** received and
filed verbatim at `ECOS-F/` — **ACTIVE IMPLEMENTATION BASELINE,
WS-B → WS-F.** WS-B-1 Confidence Formalisation complete (IA-07-O2
discharged; computation · evolution · threshold models, representation
audit and formalisation report all ✅) with **RA-C1..RA-C5 remaining**
as active implementation obligations; full required/acceptance
checklists recorded for WS-B-2 Identity & Attribution · WS-B-3 Roles &
Permissions · WS-B-4 Understanding Event Materialisation · WS-B-5
Engram Contract Completion · WS-C-1 Perspective Execution (consumes
DG-06) · WS-C-2 Lens Execution (consumes DG-07) · WS-D-1 Runtime
Realisation (consumes DG-10) · WS-D-2 Provider Integration · WS-D-3
Engram Production · WS-E Behaviour Realisation · WS-F Services &
Surfaces.

**DG-10 Runtime Mapping — Workstream Ownership Matrix** received and
filed at `ECOS-F/AUTHORITY-ECOS-F-15-DG-10-RUNTIME-MAPPING.md` — the
Authority issued **no Act ID** for this instrument, so the file carries
a provenance note recording exactly that (no identifier invented);
content filed verbatim including the run-together first table line.
Mapping: RS-1→WS-F · RS-2, RS-12→WS-B-4 · RS-3, RS-4→WS-C-1 ·
RS-5, RS-6→WS-C-2 · RS-7, RS-8→WS-D-1 · RS-9, RS-10→WS-D-2 · RS-11,
RS-13, RS-14, RS-15→WS-D-3 · RS-16→Governance Boundary outside the
runtime. Authority observation: WS-B creates execution records ·
WS-C creates interpretation state · WS-D creates understanding
outputs · WS-E creates evolution behaviour · WS-F exposes
understanding services — together implementing the complete DG-10
runtime contract.

**Pack promoted:** candidate copied to
`Tranche-15-Understanding-Realisation/DG-10-understanding-runtime-`
`determination-pack.md` with promotion and disposition metadata blocks
(Role: DG-10 Decision Record — Authoritative Understanding Runtime
Baseline); header Gate→CLOSED, Status→DISPOSITIONED. **Candidate
retired:** original at
`.fugue/work/tranche-candidates/ECOS-F-15/WS-C/` header Gate→CLOSED,
Status→DISPOSITIONED plus disposition and retirement metadata blocks
(ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE, Superseded By the promoted
copy, PROVENANCE ONLY) per ADDENDUM-03 §5 — content unchanged.

**Propagation:** DECOR authoritative copy refreshed (gate-board note,
refresh 180) and staging copy `.fugue/state/ecos/tranche-decor.md`
updated identically (both copies verified aligned); INDEX refresh-180
entry written; `active-tranche.md` and `tranche-map.md` updated
(see below).

**Gate board complete: DG-01..DG-10 ALL CLOSED.** The F:15 semantic
foundation is complete — Intent (DG-06) · Interpretation (DG-07) ·
Visibility (DG-09) · Execution (DG-10) all defined; no tranche
transition occurs on receipt (ECOS-F:15 remains OPEN · ACTIVE ·
UNDERSTANDING REALISATION).

**Preservation-grant disclosure (lossless):** the disposition receipt
message carried a preservation grant bearing the DG-09 grant ID, scope
and commit message (AUTHORITY-ECOS-F-15-DG-09-PRESERVATION-GRANT-01 —
already executed at refresh 178, commit `9baf059e`), followed by the
new DG-10 Runtime Mapping section. Treated as a duplicate/template
carry-over conferring **no new commit authorisation for the DG-10
estate** — committing under the stale DG-09 grant would violate
grant-scope discipline. **NO COMMIT —** the disposition act,
checklist act, mapping file, pack promotion, candidate retirement,
this entry, the DECOR note (both copies), active-tranche, tranche-map
addendum and INDEX refresh 179 + 180 all remain uncommitted pending
an unambiguous DG-10 preservation grant (scope to include: DG-10
commission + ADDENDA-01..05 + disposition + checklist + mapping acts,
promoted pack, retired candidate, session-log §19–§20, DECOR note,
active-tranche, tranche-map, INDEX 179 + 180; recommended commit
message: `ECOS-F-15 DG-10 understanding runtime determination`). The
Authority will be asked to confirm the no-commit reading or issue the
explicit grant.

**Next authorised activity:** DG-10 Preservation (on explicit grant),
then accelerated **WS-C / WS-D implementation** against the now-
complete Understanding Runtime contract (WS-B-4 Understanding Event
Materialisation blocks Perspective Execution).

## 21. WS-B-4 Understanding Event Materialisation Commission Received (2 acts filed) · First Implementation Workstream Commissioned

**AUTHORITY-ECOS-F-15-WS-B-4-COMMISSION-01** received and filed
verbatim at `ECOS-F/`, together with ADDENDUM-01 (Implementation
Deliverables, Milestones and Sign-Off Criteria), also filed verbatim.
The Authority commissions **WS-B-4 — Understanding Event
Materialisation**, the **first implementation workstream that
directly materialises the Understanding Layer**: transform the
ratified Understanding Event doctrine (DG-03 DP-UE-A..G · DG-08
DP-ID-A..H · DG-10 RS-2/RS-12) into a persisted, replayable, auditable
execution artefact — **No Understanding Event = No Understanding
Runtime · No Understanding Event = No Engram (DP-UE-F)**. Dependency
gates all CLOSED and binding: DG-03 (DP-UE-A..G) · DG-08 (DP-ID-A..H)
· DG-01 (Understanding Confidence carriage, confidence authority
rules) · DG-04 (identity-by-containment candidate construction) ·
DG-10 (runtime execution contract). Scope: Event persistence ·
identity · attribution · replay support · signal carriage (DP-UE-C ·
SIG-12 — no signal taxonomy changes) · confidence carriage (DP-UE-D:
Event copy authoritative · Engram Candidate copy consumptive) ·
completion boundary (RS-12, immutable-completion rule) · placeholder
retirement (DP-UE-E/F — retire `fa-understanding-event-000` from
active execution paths). Deliverables D1..D7 (Contract · Persistence ·
Signal Carriage · Confidence Carriage · Completion Boundary · Replay
Foundation · Placeholder Retirement); risks R-B4-1..R-B4-5
(contract drift · hidden mutation · confidence duplication drift ·
replay incompleteness · placeholder persistence) each with mandated
mitigation; acceptance tests RAT-B4-1..7.

**ADDENDUM-01 milestone discipline adopted:** Contract First ·
Implementation Second · Verification Third · Acceptance Fourth.
Implementation deliverables IMP-D1..D7; milestone plan **M-B4-1
Contract Complete → M-B4-2 Persistence Complete → M-B4-3 Signal and
Confidence Complete → M-B4-4 Completion Boundary Complete → M-B4-5
Replay Complete → M-B4-6 Runtime Cutover Complete**, each with a
named Authority Output (Milestone Receipt · Persistence Verification
· Signal/Confidence Verification · Boundary Verification · Replay
Readiness Verification · Cutover Verification); workstream E2E tests
B4-E2E-1..7; Technical / Runtime / Governance sign-off criteria; the
**Authority Acceptance Gate** — WS-B-4 may only be marked COMPLETE ·
ACCEPTED when M-B4-1..6, B4-E2E-1..7 and all sign-off criteria are
satisfied. Implementation proceeds **milestone-by-milestone with
explicit verification and acceptance evidence**, not as a single
monolithic delivery.

**Authority intent recorded:** No redesign · No rediscovery · No
semantic reinterpretation — WS-B-4 faithfully implements DG-03 ·
DG-08 · DG-10 and produces the first operational Understanding Event
capability upon which all later F:15 implementation depends.

Filing UNCOMMITTED — rides the next preservation grant
(commission-filing precedent). Next authorised activity: **WS-B-4
implementation begins at M-B4-1 (IMP-D1 — Understanding Event
Contract Realisation: FA-UNDERSTANDING-EVENT contract fields,
validation and construction helpers, contract-first per R-B4-1)**,
grounded in the existing codebase; each milestone closes with its
Authority Output for review before the next opens.

## 22. WS-B-4 M-B4-1 EXECUTED — Contract Amendment Applied · Register Regenerated · IMP-D1 Contract Realisation Complete (UNCOMMITTED)

**Authority contract direction received and filed** verbatim at
`ECOS-F/AUTHORITY-ECOS-F-15-WS-B-4-CONTRACT-DIRECTION.md` (no Act ID
issued by the Authority — provenance header records exactly that, none
invented). Two determinations executed as directed:

- **Q1 — Signal Carriage & Understanding Confidence carriage: PROCEED
  NOW.** The FA-UNDERSTANDING-EVENT contract amendment was completed at
  M-B4-1, before any implementation helpers, builders or persistence
  code — preserving the F:14/F:15 discipline Authority → Contract →
  Generated Types → Implementation → Tests.
- **Q2 — generation status: `generation: active` WINS.** Reconciled by
  register maintenance (family-header reconciliation comment +
  `deferral_note` reconciliation appended); the deferred posture
  remains historically true and is no longer current (DP-UE-G=A,
  non-destructive, no history rewriting).

**Contract amendment (five additive edits to
`contracts/families/fa-knowledge.yaml`, FA-UNDERSTANDING-EVENT):**

1. **Signal Carriage** field (DP-UE-C=A; SIG-12 structural-gap routing,
   not a taxonomy change, DG-05 SIG-1..12; SIG-11 content governance —
   IA-05 + ACA-09 D-2; never Metadata, ADR-0140 D-2) —
   `Sequence/StructuredRecord, zero-or-more, required: true`, positioned
   between External Context and Input State Reference.
2. **Understanding Confidence** field (DP-UE-D=C — Event copy
   authoritative, Engram Candidate copy consumptive, construction-time
   copy per D1 DP-E; RS-10 → RS-12 write; INV-5) —
   `ConfidenceValue, zero-or-one, required: true`, positioned between
   Candidate Outputs and Determinism Profile; exactly one where the
   Event completed with a materialised Understanding Result, absent
   where execution aborted/failed before a result (RS-9 Confidence
   Failure posture — absence is doctrinally possible, hence zero-or-one,
   mirroring Output Engram's absent-under-Abort precedent).
3. **Lens Chain value_rule additive clarification** — provenance carries
   execution ordering, versions, composition modes **and the declared
   flow type** (DG-07 DP-L5 six-type set, declared never inferred —
   D5.2; DG-10 D4). **No new top-level Flow Type field** — DP-UE-A=A
   permits amendments only for the two routed gaps; flow type rides in
   Lens Chain provenance. Flagged for Authority ratification (finding
   F-MB41-C below).
4. Family-header generation reconciliation comment (Q2).
5. `deferral_note` reconciliation appended (Q2).

**Regeneration executed:** `go run ./cmd/registergen` — generated
contract layer, 14 `fa-understanding-event` fixtures and the generated
contract documentation all updated mechanically; verify gate **PASS**
(byte-stable); FA-ASSERTION fixtures untouched (WP-04 byte-stability
holds). Generated struct gains `SignalCarriage []map[string]any` and
`UnderstandingConfidence string` in contract field order.

**WS-B-4-IMP-D1 — Understanding Event Contract Realisation —
implemented** at `internal/understandingevent/` (lattice repo):

- `event.go` — package doctrine doc (DP-UE-A..G · DP-ID-A..H · DP-L5/
  D5.2 · RS-2/RS-12; milestone-scope exclusions M-B4-2..6 disclosed);
  `FA-UNDERSTANDING-EVENT` class constant; closed 7-state lifecycle set
  (ADR-0123 D-8); closed six-type flow-type set (DG-07 DP-L5);
  `PlaceholderIdentity` retirement constant (DP-UE-E/F); mechanical
  envelope render/decode (ET-1 typed refusals, closed envelope keys);
  thin `ValidateDocument` over the generated layer-1 validator (ADR-0140
  D-5: Schema != Governance — nothing added, nothing removed).
- `construct.go` — construction surface: `Attribution` (DP-ID-E four
  roles, no anonymous execution), `LensEntry` (declared per-stage
  flow-type carriage per D5.2, composition mode carried only where
  declared), `NewEvent` (identity by declaration DP-ID-A, placeholder
  refused, full 21-field admission shape, Created lifecycle), builder
  functions for every contract field (signals pass through uninterpreted
  — no invented signal shape, M-B4-3 owns carriage behaviour), and
  `ValidateConstruction` (construction-level contract floor; never a
  substitute for the generated layer-1 validator).
- `event_test.go` — stdlib-only tests mirroring the understanding-path
  posture: amended contract definitions (field count 21, amendment
  positions, flow-type clarification text, closed vocabularies,
  generation reconciliation, canonical identity derivation);
  regenerated-fixture carriage (positive fixtures accepted, negative
  fixtures rejected by contracted rule — 12 `fa-understanding-event`
  negative fixtures); construction round-trip through the envelope;
  19-subtest construction-floor table (every defect ET-1 typed,
  fail-closed); vocabulary membership; typed decode refusals; and the
  pinned fidelity-gap test (below).

**Verification:** `go build ./...` clean; `go test ./...` **all green**
across the full Lattice suite — including the F:13:2 structural-absence
gate (AB-1..AB-4) after one execution-time correction recorded below.

**Disclosed findings for Authority disposition (M-B4-1 receipt):**

- **F-MB41-A — singular-RecordReference derivation gap.** The generated
  Go carriage for the two singular zero-or-one RecordReference fields
  (Driving Perspective, Output Engram) is the scalar-string derivation
  (`internal/registergen` GoType maps singular RecordReference to
  string): no struct-rendered event envelope passes layer-1 validation
  (E-REF-TYPING) while the gap stands. The gap is **pinned by test**
  (`TestDisclosedFidelityGapPinned`), clearly commented as evidencing a
  known gap, not intended behaviour. The minimal derivation repair
  (structured/pointer reference carriage) was evaluated and **breaks
  the certified reeval TriggerOrigin string carriage** (internal/reeval
  REQ-9-08 replay pinning; 7 compile errors), so the repair is an
  **Authority-dispositioned item**, recommended as an M-B4-2
  prerequisite decision. Until dispositioned, document-level validation
  consumes the generated fixtures and the register; construction
  validation is construction-level only.
- **F-MB41-B — zero-or-one scalar null absence.** The generated layer-1
  validator is cardinality-blind for required scalars (present +
  non-empty), so the `UnderstandingConfidence string` carriage cannot
  express explicit null absence: an Event that failed before a result
  (RS-9 Confidence Failure — UC doctrinally absent) cannot be rendered
  as a layer-1-valid document either. Same derivation-family concern as
  F-MB41-A; grouped for the same Authority disposition.
- **F-MB41-C — Flow Type placement.** Declared flow type rides in Lens
  Chain provenance (no new top-level field) under the DP-UE-A=A
  amendment constraint; recorded here for ratification.
- **F-MB41-D — flow-type vocabulary value-only carriage.** Execution
  finding: the DG-07 DP-L5 flow-type vocabulary **cannot be carried as
  Go identifiers** — the F:13:2 structural-absence gate (ADR-0150
  LD-3.1, check AB-3) excludes the `federat` stem from realised
  identifiers, and the Federated flow type (a DG-07 lens-composition
  flow, not the excluded F:12 federation plane) trips it. The vocabulary
  is therefore carried as **declared string values only** (`FlowTypes()`
  / `IsFlowType()`), uniformly — no per-type constants (a partial
  constant set would be an inconsistent half-posture). Initial attempt
  with a `FlowFederated` constant was tripped by the gate and corrected
  at execution; posture disclosed here for ratification.

**Milestone posture:** M-B4-1 closes with this receipt as its Authority
Output. Persistence (M-B4-2), signal/confidence carriage behaviour
(M-B4-3), completion boundary (M-B4-4), replay foundation (M-B4-5) and
runtime cutover (M-B4-6) remain deliberately unstarted; the
`craft.go` placeholder (`fa-understanding-event-000`) is untouched
(M-B4-6 cutover target).

Filing UNCOMMITTED — rides the next preservation grant. Next
authorised activity: **Authority disposition of F-MB41-A/B
(derivation repair as M-B4-2 prerequisite) · ratification of
F-MB41-C/D**, then **M-B4-2 Persistence Complete (IMP-D2)** per the
ADDENDUM-01 milestone plan.

## 23. WS-B-4 M-B4-1 DISPOSITIONED — PASS WITH CONDITIONS · M-B4-2 Entry AUTHORISED · ADDENDUM-02 Received (2 acts filed) (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-4-M-B4-1-DISPOSITION-01** received and
filed verbatim at `ECOS-F/`. Disposition: **M-B4-1 PASS WITH
CONDITIONS — COMPLETE**, progression to **M-B4-2 Persistence
Complete AUTHORISED**. Finding dispositions: **F-MB41-A**
(RecordReference typing gap, MODERATE) — CARRIED FORWARD, fidelity
loss accepted, **no workaround authorised**; resolution path fixed as
**M-B4-2 prerequisite review → Register/contract correction →
Regeneration → Retest**; the pinned test shall remain active.
**F-MB41-B** (Understanding Confidence nullability, MODERATE) —
CARRIED FORWARD; the Authority determines Understanding Confidence
must represent **Present · Absent · Unknown** — a mandatory value
would contradict RS-9 Provider Failure · RO-4 Failed Replay · Partial
Runtime Outcomes; the contract shall support explicit absence;
**implementation proposal shall return during M-B4-2**.
**F-MB41-C** (flow-type placement, MINOR) — **RATIFIED**: flow type
as provenance carried through Lens Chain execution metadata,
consistent with DG-07 · DG-10 · replay provenance. **F-MB41-D**
(federated vocabulary alignment, INFORMATIONAL) — **ACCEPTED**,
consistent with ADR-0150 · AB-3 · Authorised-Absent Federation
posture; no further action. Authority determination: contract
baseline exists · signal carriage exists · Understanding Confidence
carriage exists · placeholder retirement path exists · generation
status reconciled — **WS-B-4 is Implementation Ready**. Carried
findings F-MB41-A/F-MB41-B **must be reviewed before acceptance of
M-B4-2**. Authority observation: the first F:15 implementation
milestone moving the Understanding Layer from **Doctrine** to
**Executable Contract** — the next major concern is maintaining
**contract fidelity** as persistence, replay and event lineage become
real implementation.

**AUTHORITY-ECOS-F-15-WS-B-4-COMMISSION-01 ADDENDUM-02** (M-B4-2
Persistence Complete) received and filed verbatim at `ECOS-F/`. The
milestone transforms the completed contract into a fully persisted
runtime artefact — **Contract → Persistence → Resolution → Replay
Readiness** — introducing no new semantics, fields or lifecycle rules
(all fixed by DG-03 · DG-08 · DG-10). Checklist: Persist · Resolve ·
Query · Enumerate · Reload FA-UNDERSTANDING-EVENT with **Filesystem ·
SQLite · PostgreSQL provider coverage** producing **Equivalent Event
Behaviour**; signal carriage persisted/reloaded/replayable with
lineage intact; confidence persisted/reloadable with the Event copy
remaining authoritative; full attribution and replay-input
persistence; **Replay Readiness — Event load sufficient for replay,
no external reconstruction required, the Event acts as replay
anchor**; placeholder prohibited with runtime assertions and
regression tests enforcing prohibition. **§3 Explicit Absence Model
(ACM-1..ACM-6, Authority clarification expanding DP-UE-D):**
Understanding Confidence is represented as **Present · Absent**
before any future maturity models; the canonical persistence model
supports Present and Absent **without coercion**; prohibited: null
replacement by 0.0 / 1.0 / defaults, silent confidence fabrication;
**0.0 = confidence exists and is extremely low · Absent = no
confidence judgement exists — distinct states**; replay preserves
Present/Absent exactly and must never infer confidence; events
created through Provider Failure · Partial Understanding · Confidence
Failure may legitimately carry UC Absent provided all DG-10
provenance remains complete. Acceptance tests **RAT-B4-2-1..10**
(persist · reload · signal persistence · confidence persistence ·
confidence-absence persistence · provider equivalence · replay input
completeness · placeholder refusal · attribution completeness ·
round-trip fidelity with no contract information lost); sign-off
criteria Technical/Runtime/Governance; the Authority Acceptance Gate
requires all checklist items, all RAT-B4-2-* tests, all sign-off
criteria **and no unresolved persistence fidelity gaps left
unreviewed**.

Filing UNCOMMITTED — rides the next preservation grant. Next
authorised activity: **WS-B-4 M-B4-2 begins with the F-MB41-A/B
prerequisite review** (register/contract correction → regeneration →
retest per the disposition resolution path), then the persistence
layer (IMP-D2) across the three certified providers with the
Explicit Absence Model honoured.

## 24. WS-B-4 PREREQUISITE DISPOSITIONED (OPTION B APPROVED) · Prerequisite Repair Executed · M-B4-2 Persistence Complete IMPLEMENTED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-4-PREREQUISITE-DISPOSITION-01** received
and filed verbatim at `ECOS-F/`. Disposition: **OPTION B —
Cardinality-Scoped Repair APPROVED**; the broader Option A alignment
is **explicitly rejected for WS-B-4** and recorded as
**F15-FC-REF-01** (Full Reference-Carriage Alignment) — no work
toward it authorised during WS-B-4. Determinations: **F-MB41-A
RESOLVED** — singular RecordReference → `*RecordReference` ONLY for
non-ExactlyOne cardinalities; ExactlyOne retains the canonical
string carriage for all operational replay, lifecycle and
re-evaluation paths; **F-MB41-B RESOLVED** — Explicit Absence Model
approved exactly as proposed (Present and Absent valid states;
`0.0` = confidence exists and is extremely low · Absent = no
confidence judgement exists; validator rule Non-ExactlyOne scalar +
explicit null = Valid, Non-ExactlyOne StructuredRecord + explicit
null = Valid, ExactlyOne + null = Invalid; replay rule Absent
replays as Absent with no invention, coercion or defaulting).
Approved implementation sequence: registergen model repair →
validator explicit-absence → registergen → verify gate →
constructor updates → positive round-trip tests → M-B4-2
persistence implementation — **no deviation authorised**. Constraint
**PR-1 Reference-Carriage Preservation** added: canonical digest
input, replay identity, REQ-9-08 obligations and idempotency
semantics preserved for all ExactlyOne reference fields; no
optimisation may weaken replay guarantees.

**Prerequisite repair executed per the approved sequence** at
lattice `internal/registergen/`: `model.go` — singular
RecordReference non-exactly-one derives `*RecordReference`;
`ConfidenceValue` zero-or-one derives `*string` (UC is the
register's only zero-or-one ConfidenceValue; nullable carriage is
required because a zero-value string renders `""`, an invalid empty
scalar — the ACM-2 null carriage). Exactly-one derivation untouched
(PR-1). `generate.go` validator template — explicit-null node valid
for non-ExactlyOne scalars and StructuredRecord/Metadata carriage;
ExactlyOne keeps null rejection. **Regeneration executed**
(`go run ./cmd/registergen`): verify gate **PASS** (byte-stable, no
fixture churn). Constructor updates in
`internal/understandingevent/construct.go`:
`WithDrivingPerspective`/`WithOutputEngram` now typed-target
(`*gen.RecordReference`, ET-1 refusals FA-PERSPECTIVE/FA-ENGRAM);
`WithUnderstandingConfidence` sets `*string`, refuses empty (ACM-3);
`ValidateConstruction` — nil UC = Absent, typed-target floor checks;
**`WithReplayMetadataNonEmpty` added** (ET-1 on empty while finding
F-MB42-A stands). Positive round-trip tests: the pinned fidelity-gap
test replaced by **`TestStructRenderedEnvelopeValidates`** (carried
references validate and round-trip; explicit-None/absent-UC renders
`!!null` and validates; `"0.0"` Present ≠ Absent, ACM-4; wrong
typed targets refused). **Full suite ALL GREEN** (`go test ./...`)
including reeval · lifecycle · postgres · registergen verify gate —
**PR-1 verified: reeval and lifecycle compile and pass untouched**.

**M-B4-2 persistence layer implemented** (WS-B4-IMP-D2) at
`internal/understandingevent/persistence.go`: provider-agnostic
surface over `store.Store` (IA-01 §14) — `Persist` (fail-closed
chain: nil provider · ValidateConstruction floor · RenderEnvelope ·
provider admission pipeline), `Resolve` (ET-2 absence surfaced
unchanged), `Query`, `Enumerate`, shared `eventRef` guard
(**placeholder `fa-understanding-event-000` refused on every
operation — DP-UE-E/DP-UE-F typed ET-1, nothing persisted**),
`ReplayPrepare` → `ReplayInputs` (replay-anchor projection,
Addendum-02 §2: every replay input recoverable from the Event record
alone; absent UC legitimate per ACM-6 and never fails preparation),
`CandidateConfidenceCopy` (DP-UE-D=C consumptive by-value copy,
absent derives as absent). Package doc records the RS-12 record-surface
interpretation (completion-boundary enforcement is M-B4-4).

**RAT-B4-2-1..10 implemented** as `persistence_test.go`
(`TestRATB422ProviderEquivalence`, suite parameterised over
Filesystem · SQLite · PostgreSQL — RAT-B4-2-6 evidenced structurally
by the identical suite passing per provider; PostgreSQL skip posture
ECOS-F:2:3 AC29): persist/resolve identity stability; reload across
a freshly opened provider (fs/sqlite — true persistence proof;
postgres re-Resolve over the same provisioned database, **reload
posture disclosed**: fresh reopen would require pgx DSN rewriting
outside the provider surface); signal lineage preserved (nil-safe
absent-carriage comparison); confidence persistence with
authoritative-copy enforcement (candidate copy is by value — alias
and mutation checks); **absence persistence — absent stays absent,
`0.0` stays Present (ACM-2/ACM-4/ACM-5, no fabrication)**;
provider-independent behaviour contract (query semantics · ET-2
unknown · enumerate set); replay-input completeness incl. lens-chain
per-stage carriage and absent-confidence replayability (ACM-6);
**placeholder refusal on Persist (construction floor) · Resolve ·
Query with enumerate-proven non-persistence**; attribution
completeness (DP-ID-E); **round-trip fidelity** — ReplayPrepare
projections equal across persist/reload with every field compared.

**Verification:** `go build` clean; `go test ./...` **ALL GREEN**
(37 packages, zero failures, postgres provisioned); `go run
./cmd/registergen -verify` **PASS** (empty diff).

**DISCLOSED FINDING (pending Authority disposition, NOT fixed):**
**F-MB42-A** — FA-UNDERSTANDING-EVENT `Replay Metadata` register
`value_rule` declares "mapping; may be empty" while the generated
layer-1 validator requires all exactly-one StructuredRecord carriage
non-empty: contract-permitted empty replay-metadata carriage is
rejected at layer 1. No validator or register change is authorised
within M-B4-2; surfaced only because the persistence tests now assert
full layer-1 validity. Disclosed in the M-B4-2 milestone receipt for
Authority disposition.

Filing UNCOMMITTED — rides the next preservation grant. Next
authorised activity: **M-B4-2 milestone receipt** (persistence,
replay-input integrity and absence-model verification evidence, with
the F-MB42-A disclosure and the RS-12/postgres-posture
interpretations), then **M-B4-3 Signal and Confidence Complete**
(IMP-D3/IMP-D4).

## 25. F-MB42-A RESOLUTION AUTHORISED — Contract Fidelity Correction Plan Received · CP-1..CP-6 Verified · FCA-1..FCA-8 PASS (1 act filed) (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-4-CORRECTION-PLAN-01** received and filed
verbatim at `ECOS-F/`. The Authority classifies F-MB42-A as a
**Contract Fidelity Correction** — not Semantic Discovery, not an
Authority Determination, not an Architecture Change — existing solely
to align generated implementation behaviour with previously ratified
contract semantics. Scope: registergen model + generated type
derivation + Understanding Event construction/validation/test/replay
layers; excluded as fixed inputs: REQ-9-08 semantics · lifecycle ·
governance · digest algorithms · identity model · signal model ·
confidence model. Authority determination: **F-MB42-A RESOLUTION
AUTHORISED**.

**Correction sequence verification** — the plan ratifies the repair
already executed under the prerequisite disposition; each step
verified against its success condition:

**CP-1 Cardinality-Aware RecordReference Support — VERIFIED.**
Singular RecordReference + cardinality ≠ ExactlyOne →
`*RecordReference`; ExactlyOne canonical carriage unchanged.
Success condition met: Driving Perspective (`*RecordReference`),
Output Engram (`*RecordReference`), and **Perspective Identity**
(FA-ENGRAM zero-or-one RecordReference → `*RecordReference` in the
generated `Engram` struct) all support explicit null representations.

**CP-2 Explicit Absence Validation — VERIFIED.** Null valid for
non-ExactlyOne scalars and zero-or-one StructuredRecord; ExactlyOne
null rejection preserved (and thereby the exactly-one non-empty
StructuredRecord posture, incl. Replay Metadata carriage, is the
ratified behaviour — the `WithReplayMetadataNonEmpty` refusal now
cites CP-2 as its ratified basis rather than a standing finding).
Validator matches ACM-1..6: Present/Absent without coercion (ACM-1/2,
test-verified), no fabrication (ACM-3), `0.0` ≠ Absent (ACM-4,
test-verified), replay preserves carriage exactly (ACM-5,
persistence-test-verified), absent UC replayable under complete
provenance (ACM-6, persistence-test-verified).

**CP-3 Regeneration — VERIFIED.** `go run ./cmd/registergen` succeeds;
**verify gate PASS (empty diff)** — fixture integrity preserved.

**CP-4 Understanding Event Alignment — VERIFIED.** `*RecordReference`
construction paths for Driving Perspective / Output Engram with
typed-target ET-1 refusals (FA-PERSPECTIVE/FA-ENGRAM); Explicit None
is a valid, layer-1-validating contract state
(`TestStructRenderedEnvelopeValidates`).

**CP-5 Positive Fidelity Tests — VERIFIED.**
`TestDisclosedFidelityGapPinned` previously replaced by
`TestStructRenderedEnvelopeValidates`; all five required cases
present and passing: Reference Present (carried refs validate +
round-trip) · Reference Absent (explicit-None `!!null` renders +
validates) · Confidence Present (`"0.0"` carried, ACM-4) ·
Confidence Absent (absent-UC `!!null`, ACM-1/2) · Typed Refusal
(wrong typed targets ET-1).

**CP-6 Replay Integrity Verification — VERIFIED.** RAT-B4-2-2/3/4/5/10
plus the replay-input completeness suite: Replay Inputs · Identity ·
Attribution · Confidence · Signals survive Persist → Reload →
ReplayPrepare without coercion (round-trip projection equality field
by field).

**Acceptance criteria:** **FCA-1** no contract drift (verify gate
byte-stable; no register edits) · **FCA-2** no digest drift (reeval +
lifecycle suites pass untouched) · **FCA-3** no REQ-9-08 behaviour
change (same suites) · **FCA-4** Absent ≠ `0.0` (test-asserted) ·
**FCA-5** Explicit None round-trips (test-asserted) · **FCA-6** all
generated fixtures valid (fixture suites pass) · **FCA-7**
`registergen -verify` PASS · **FCA-8** `go test ./...` ALL GREEN
(37 packages, zero failures). **F-MB42-A: RESOLVED.**

**F-MB42-A Resolution Note (verbatim, to be appended to the next
milestone evidence package — the M-B4-3 receipt):**

> F-MB42-A was identified during M-B4-2 prerequisite review as a
> contract fidelity issue affecting: Singular RecordReference
> derivation; Explicit absence handling for non-ExactlyOne fields.
> The Authority classified the issue as a **Contract Fidelity
> Correction** rather than a semantic or architectural concern.
> Resolution adopted: **Option B** — cardinal-aware derivation
> (Non-ExactlyOne RecordReference → `*RecordReference`; ExactlyOne
> RecordReference → existing canonical carriage) and validator
> support for Present/Absent states on non-ExactlyOne scalar and
> structured values. The correction introduced no doctrinal, identity,
> replay-model or governance change and exists solely to align
> generated implementation behaviour with previously ratified contract
> semantics. The finding is therefore considered **RESOLVED** upon
> successful completion of CP-1 through CP-6 and FCA-1 through FCA-8.

Filing UNCOMMITTED — rides the next preservation grant. Next
authorised activity: **WS-B-4 M-B4-3 Signal and Confidence Complete**
(IMP-D3/IMP-D4), with the Resolution Note appended to its evidence
package.

## 26. WS-B-4 ADDENDA-03..06 RECEIVED AND FILED (4 acts) · M-B4-3 SIGNAL AND CONFIDENCE COMPLETE EXECUTED — Stimulus Surface Package Split · Signal Carriage + Understanding Confidence Runtime Operational · RAT-B4-3-1..21 PASS · D6/D8/D9/D10 Conformance Docs Written (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-4-COMMISSION-ADDENDUM-03/-04/-05/-06**
received and filed verbatim at `ECOS-F/` (4 acts): **ADDENDUM-03**
M-B4-3 Signal and Confidence Complete (incl. §8 receipt template);
**ADDENDUM-04** Signal Runtime, Concurrency and Handler Model
(SRP-1..4 · CONC-1..4 · CXL-1..3 · RET-1..4 · HM-1..4 · RAT-B4-3-11..16);
**ADDENDUM-05** Stimulus Surface Conformance (IA-06 binding posture,
ownership boundary, RAT-B4-3-17..21); **ADDENDUM-06** IA-06 Stimulus
Surface Traceability, Conformance and Reconciliation (WS-B-4-D8
Conformance Matrix · D9 Unsupported Claim Report · D10 Reconciliation
Register · AC-STIM-1..6).

**M-B4-3 executed** per ADDENDUM-03, honouring ADDENDUM-04/-05/-06:

**Stimulus Surface package split** (Authority direction): signals are
not an Understanding-owned subsystem — `internal/stimulus/`
established as a source-agnostic, emitter-agnostic surface
(IA-06 casts a wider net; Understanding is one first-class emitter
among many). `stimulus/envelope.go`: package doctrine, source kinds
(Historical/Replay), categories Usage/Interpretation/Lifecycle/Review/
Runtime (no Evolution — IA-07-owned), Runtime-family types,
`SignalEnvelope` (IA-06 §4 fields + DG-08 attribution) with clone
isolation, `SignalHandler`/`HandlerFunc`, bounded handler-level
`RetryHandler` (RET-1..4). `stimulus/dispatch.go`: source-agnostic
`Dispatcher` interface + default concurrent dispatcher — bounded
parallelism (CONC-1), per-envelope deterministic outcome order
(CONC-4), no silent drops (CONC-2 typed ET-1 refusals), per-handler
clone isolation (CONC-3), cancellation honoured (CXL-1..3), Serial
mode as explicit configuration (SR-4, zero-goroutine registration
order). `understandingevent/signals.go`: lossless carriage →
envelope projection (DP-UE-C — carriage verbatim, uninterpreted,
no taxonomy expansion, never infers routing). 
`understandingevent/confidence.go`: `ConfidenceOf` view — Present/
Absent without coercion (ACM-1..6), `RequireValue` typed refusal
on Absent; Event copy authoritative, `CandidateConfidenceCopy`
consumptive (DP-UE-D).

**Acceptance tests RAT-B4-3-1..21 implemented and passing**:
signal persist/reload/replay-prepare and lineage (ER-S1/S2),
multi-handler execution and failure isolation incl. panic
(RAT-4/5/14), ordering within an Event (RAT-11, RAT-15 replay
reproduces delivery order), cancellation honoured and persisted
records unchanged (RAT-12 + CXL-2/3), bounded concurrency atomically
observed (RAT-13), retry exactly-bounded with no duplicate artefacts
(RAT-16), per-handler mutation isolation (RAT-17), zero/one/many
consumers with a non-Understanding source routing through the same
surface (RAT-19), loss tolerance under duplicate delivery (RAT-18),
observation-only posture proven (RAT-20 — dispatcher touches no
knowledge), multi-subject envelope (RAT-21), stimulus immutability
(RAT-17/20). Confidence: persist/reload, Absent persists, `0.0` ≠
Absent across Persist/Reload/ReplayPrepare, authority copy verified
(RAT-6/7/8/9/10, ER-C1..C4). Provider parity: filesystem · sqlite ·
postgres (umbrella equivalence suite; postgres skip posture
ECOS-F:2:3 AC29).

**Verification:** `go test -race ./internal/understandingevent/
./internal/stimulus/` PASS; `go test ./...` 37 packages ALL GREEN;
`registergen -verify` PASS (empty diff — no register edits in
M-B4-3).

**Conformance documents written** at lattice
`tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`:
**WS-B-4-M3-D6** Signal/Confidence Audit Report (deliverables
M3-D1..D6 PASS, evidence register ER-S1..S3/ER-C1..C4, §5
interpretation disclosures — incl. the Concurrent/Asynchronous/
Deterministic reconciliation: synchronous-per-envelope + bounded
intra-envelope concurrency; Serial = explicit configuration;
F-MB42-A Resolution Note appended verbatim); **WS-B-4-D8** IA-06
Stimulus Conformance Matrix (IA-06.1..14 + AC1..AC23 — PARTIAL:
AC5 label-based composition, AC7/AC16 interpretation-family
emissions deferred to WS-D/WS-E; everything else IMPLEMENTED);
**WS-B-4-D9** Unsupported Claim Report (C-1..C-8 — Signal Replay
UNSUPPORTED by IA-06 = F:15 extension; stimulus persistence
IMPLICIT/PARTIAL; no CONTRADICTED claims); **WS-B-4-D10** Stimulus
Reconciliation Register (R-1..R-8, register-only).

**Findings:** resolved — F-MB42-A (with verbatim Resolution Note
appended to the evidence package); new — **F-MB43-A** (MINOR):
initial serial-mode dispatcher spawned goroutines breaking
registration order and actual seriality; caught by RAT-4 and
RAT-B4-3-12, closed in-milestone. Carried: none.

**Recommendation: PASS WITH CONDITIONS** — conditions: Authority
ratification of the D6 §5 interpretation disclosures (esp. the
Concurrent/Asynchronous/Deterministic reconciliation) and optional
D10 R-6 determinism-scope clarification.

Filing UNCOMMITTED — rides the next preservation grant. Next
authorised activity: **WS-B-4 M-B4-3 milestone receipt disposition**
by the Authority, then **M-B4-4 Completion Boundary Complete**
(IMP-D5). No tranche transition — ECOS-F:15 remains OPEN ·
ACTIVE · UNDERSTANDING REALISATION.

## 27. DG-09/DG-10 PRESERVATION GRANT RECEIVED — Scope Verified Already Preserved · NO NEW COMMIT REQUIRED · M-B4-3 RATIFICATION REQUEST FILED · FAR-1..3 Registered (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-DG-09-DG-10-PRESERVATION-01** received — a
combined preservation grant covering the DG-09 Visibility and DG-10
Understanding Runtime determination estates under commit message
`ECOS-F-15 DG-09 and DG-10 semantic foundations`.

**Preservation verification executed — scope already fully
preserved.** Every named artefact verified on disk and in git
history:

- **Acts committed**: DG-09 COMMISSION-01 · DG-09-DISPOSITION-01 ·
  DG-10 COMMISSION-01 · COMMISSION-ADDENDA-01..05 ·
  DG-10-DISPOSITION-01 · IMPLEMENTATION-CHECKLIST-01 ·
  DG-10-RUNTIME-MAPPING.md — all tracked at `ECOS-F/`, unmodified
  since commit `b04b324b`.
- **Determination packs**: promoted authoritative copies at
  `Tranche-15-Understanding-Realisation/DG-09-visibility-determination-pack.md`
  and `DG-10-understanding-runtime-determination-pack.md` —
  tracked, unmodified.
- **Candidate retirement**: both WS-C candidates carry
  `<!-- Status: HISTORICAL-CANDIDATE (ACTIVE-CANDIDATE →
  HISTORICAL-CANDIDATE) -->` markers per ADDENDUM-03 — content
  unchanged, provenance preserved, committed.
- **Commits**: `9baf059e ECOS-F-15 DG-09 visibility determination`
  (refresh 178 execution) and `b04b324b ECOS-F-15 DG-10
  understanding runtime determination` (refresh 181 execution).
- **Session-log/state/INDEX propagation**: refreshes 176–181 entries
  present in committed INDEX history; §18/§20 receipt sections
  committed; gate-board and tranche-map addenda committed.

The grant's commit message therefore applies to **no new content**:
issuing a further commit would duplicate already-preserved history
and breach the no-retroactive-renumbering discipline (refresh-180
disclosure precedent). The grant is recorded as a **verification
receipt — preservation confirmed, no new commit issued**. The
previously separate item (c) — Tranche-14 estate + WS-B candidates —
was independently executed at refresh 182 (commit `f73cf757 ECOS-F
Tranche-14 estate and WS-B candidate preservation`).

**AUTHORITY-ECOS-F-15-WS-B-4-M-B4-3-RATIFICATION-REQUEST-01**
received and filed verbatim at `ECOS-F/`: ratification package for
the M-B4-3 implementation interpretations — **RAT-A**
Concurrent/Asynchronous/Deterministic dispatch reconciliation,
**RAT-B** Stimulus Replay extension (Historical/Replay observation
sources), **RAT-C** label-based family model — determinations
(Approve/Modify/Reject) **awaiting the Authority**. FAR-1..3
(Stimulus Replay Doctrine · Family Hierarchy Shape · Deterministic
Ordering Scope, sourced from D10 R-2/R-5/R-6) registered in the
lattice D10 Reconciliation Register's new **Future Authority Review
Register (FAR)** section — non-blocking for F:15 execution.

Filing UNCOMMITTED (rides the next preservation grant). Next
authorised activity: **Authority RAT-A/B/C determinations** →
M-B4-3 receipt disposition, then **M-B4-4 Completion Boundary
Complete** (IMP-D5). No tranche transition — ECOS-F:15 remains
OPEN · ACTIVE · UNDERSTANDING REALISATION.

## 28. M-B4-3 RATIFICATION DISPOSITIONED — RAT-A/B/C ALL APPROVED · M-B4-3 COMPLETE · ACCEPTED · FAR-1..3 Adopted as Standing Review Items · M-B4-4 Entry AUTHORISED (1 act filed) (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-4-M-B4-3-RATIFICATION-DISPOSITION-01**
received and filed verbatim at `ECOS-F/`. Disposition:
**PASS WITH CONDITIONS**, all conditions now discharged by
ratification:

- **RAT-A APPROVED** — synchronous-per-envelope · bounded
  concurrent handlers · deterministic event ordering adopted as the
  governing F:15 stimulus execution posture; per-event ordering
  **Guaranteed**, cross-event ordering **Not Guaranteed** — a
  runtime implementation constraint, no IA-06 modification.
- **RAT-B APPROVED** — replayable stimulus behaviour accepted as a
  legitimate **F:15 Extension** to IA-06; Historical vs Replay
  Observation mandatory distinctions; replay never rewrites
  historical observation; replay remains Auditable · Classifiable ·
  Traceable through the DG-10 replay model.
- **RAT-C APPROVED** — composition + typed labels satisfy IA-06
  family hierarchy requirements; no inheritance hierarchy required;
  R-5 Family Hierarchy Shape preserved for future review.

**FAR-1..3 adopted as standing OPEN future review items** with
ownership assigned (FAR-1 → Future IA-06 Reconciliation · FAR-2 →
Future Stimulus Architecture Review · FAR-3 → Future Runtime
Review); adoption note recorded in the lattice D10 register.

**M-B4-3 determined COMPLETE · ACCEPTED.** Authority observation
records the estate's implementation of signal carriage ·
persistence · replay · confidence · confidence absence · bounded
concurrency · failure isolation · stimulus conformance while
preserving Observation ≠ Interpretation ≠ Evolution ≠ Governance.

**Next authorised activity: M-B4-4 Completion Boundary Complete**
(IMP-D5 — mutable before completion, immutable after completion,
negative tests, replay verification), then M-B4-5 Replay Complete
and M-B4-6 Runtime Cutover Complete; the WS-B-4 stream continues
without additional semantic review.

Filing UNCOMMITTED (rides the next preservation grant). No tranche
transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING
REALISATION.

## 29. OPENING-COMMISSION-ADDENDUM-07 RECEIVED — Future Concern Review Criteria Extension · FC-R1..R8 Appended to D10 Register Entries (1 act filed) (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-07** received and
filed verbatim at `ECOS-F/`: future concerns shall record not only
what remains unresolved but **when review occurs, what evidence is
required and what would constitute closure** — preventing future
concerns becoming permanent placeholders.

**Applied per the Authority directive** (criteria appended to the
existing register entries, not a separate register): the lattice
**WS-B-4-D10 Stimulus Reconciliation Register** now carries a
**Review Criteria** section extending each R-1..R-8 row in place
with Concern · Owner · Review Trigger · Review Questions · Closure
Evidence (FC-R1 → R-1 … FC-R8 → R-8), plus a FAR cross-reference
note (FAR-1 ↔ FC-R2 · FAR-2 ↔ FC-R5 · FAR-3 ↔ FC-R6). Register-only
change; no implementation code touched by this addendum.

Filing UNCOMMITTED (rides the next preservation grant). No tranche
transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING
REALISATION.

## 30. M-B4-4 COMPLETION BOUNDARY COMPLETE EXECUTED — RS-12 boundary operational · mutability prohibited · negative tests pass · replay verification provider-parity (UNCOMMITTED)

**WS-B-4 milestone M-B4-4 executed** in lattice per ADDENDUM-01
(IMP-D5): the completion boundary is now enforced at the construction
surface.

**`internal/understandingevent/completion.go` (new):** `Complete` is
the RS-12 boundary operation — only a Created or Executing event may
complete (any other source state is a typed ET-1 refusal); completion
is total and fixes the carriage exactly as constructed (no confidence
insertion, coercion or default — ACM-3/ACM-5; signal carriage never
rewritten); `IsCompleted` reports boundary passage; `guardMutable` is
the shared post-completion refusal (typed ET-1 naming the field).
**`construct.go`:** every mutating `With*` constructor now begins with
`guardMutable` (the nine formerly no-error constructors converted to
error-returning signatures; seven incomplete `return e` conversions
completed); `WithLifecycle` refuses both a Completed carriage target
(Completed is reachable **only through Complete** — never bypassed)
and any move out of Completed (ADR-0123 D-8 INV-5: rebuild through a
new Event referencing the original, never through mutation).
**Doctrine anchors:** DG-10 D3/D4 ("Persisted — mutable until RS-12,
immutable after"; RS-12 "immutable after this stage"); INV-5 /
ADR-0123 D-8.

**`completion_test.go` (new):** RAT-B4-5 boundary suite — complete
from Created ✓ and Executing ✓; refused from Failed, Superseded,
Archived, Retired and on re-completion; completion alters nothing
beyond the lifecycle (DeepEqual proof); **post-completion mutation
sweep** over all 21 constructors (typed ET-1); lifecycle reachability
(no Completed carriage in, no moves out); pre-completion mutation
allowed; **replay verification** with filesystem · SQLite ·
PostgreSQL parity — completed events (Present and Absent confidence)
persist → reload → `ReplayPrepare` with `Lifecycle == Completed`,
round-trip fidelity preserved, Absent replays as Absent (ACM-5),
the reloaded record still refuses mutation (immutability is carried
in the record, not only in memory), and a duplicate Persist of the
completed identity is refused by the insert-only provider admission
(single-write backstop: the one Persist of the completed record is
terminal by construction).

**Disclosed postures (milestone receipt):** (a) the **Failed
lifecycle is outside the completion boundary** commissioned by this
milestone — a distinct terminal posture (DG-10 RS-9 Provider
Failure; RO-4); no symmetric failure boundary was commissioned; (b)
**Output Engram write timing** — the field is zero-or-one, "absent
under Abort" (DG-03 §49) and is written when the Engram Candidate
exists (RS-14 posture, DP-UE-F); no post-completion write path
exists, so linkage can live on the Candidate pointing at the Event;
(c) **single-write persistence posture** — the store is insert-only
per (class, id); revision is envelope metadata, so a persisted event
identity can never be re-written. Standing interpretation note (from
M-B4-2): RS-12 "operational" = record-surface operational.

**Verification:** `go test -race` on `internal/understandingevent`
and `internal/stimulus` PASS · `go test ./...` **38 packages ALL
GREEN** (zero failures) · `registergen -verify` **PASS (empty
diff — no register edits in M-B4-4)**. Docs updated: milestone-scope
notes in `event.go`, `persistence.go`, `construct.go` now reflect
M-B4-4 live; ReplayPrepare doc clarifies boundary enforcement lives
at the construction surface. Findings: **none new**; carried: none.

Filing UNCOMMITTED (rides the next preservation grant). Next
authorised activity: **Authority M-B4-4 milestone disposition**, then
M-B4-5 Replay Complete and M-B4-6 Runtime Cutover Complete. No
tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING
REALISATION.

## 31. M-B4-4 DISPOSITIONED · PASS · M-B4-4 COMPLETE · ACCEPTED · RS-2 and RS-12 OPERATIONAL · F-MB42-A/B CLOSED · F-MB44-A/B accepted · M-B4-5 entry AUTHORISED (1 act filed) (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-4-M-B4-4-DISPOSITION-01 received and
filed verbatim** at `ECOS-F/` — **PASS; M-B4-4 COMPLETE · ACCEPTED.**
All acceptance-test assessments PASS (RAT-B4-5 completion boundary ·
post-completion mutation sweep · pre-completion mutation · replay
verification fs/SQLite/Postgres with no observed drift · duplicate
persist protection confirming the insert-only posture). **F-MB42-A
CLOSED** and **F-MB42-B CLOSED** (confidence absence handling
verified compliant with ACM-1..6). **F-MB44-A (Failed Lifecycle
Posture) INFORMATIONAL — interpretation accepted;** **F-MB44-B
(Output Engram Write Timing) INFORMATIONAL — accepted: the Event
remains Execution Record, the Engram Candidate remains Derived
Construction Output, no reverse mutation path authorised.**

**Authority determination: RS-2 Understanding Event Creation and
RS-12 Understanding Event Completion are OPERATIONAL for the first
time within the F:15 implementation estate.** The Understanding Event
now possesses identity · persistence · attribution · signal carriage
· confidence carriage · replay inputs · completion boundary ·
immutability as realised capabilities. Technical · Runtime ·
Governance sign-off all SIGNED OFF. Preservation alignment: the
disposition rides the next **WS-B Foundation Preservation Package**
(with M-B4-3, M-B4-4, DG-09, DG-10 and associated execution
records).

Filing UNCOMMITTED (rides that preservation package). Next
authorised activity: **M-B4-5 Replay Complete** (IMP-D6), then
M-B4-6 Runtime Cutover Complete — no further semantic review
required. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE ·
UNDERSTANDING REALISATION.

## 32. M-B4-5 REPLAY COMPLETE EXECUTED — replay loading · reconstruction · provenance operational · RO-1..RO-5 vocabulary established · provider parity fs/SQLite/Postgres (UNCOMMITTED)

**WS-B-4 milestone M-B4-5 executed** in lattice per ADDENDUM-01
(IMP-D6) — the replay foundation, **without full replay execution**
(WS-D owns stage re-execution and outcome assignment):

**`internal/understandingevent/replay.go` (new):** **Replay loading**
— `ReplayLoad(provider, id)` resolves the replay record and enforces
the **DP-R3 gate**: the replay record is the completed Understanding
Event; every non-Completed lifecycle (Created, Executing, Failed,
Superseded, Archived, Retired) is typed-refused. **Replay
reconstruction** — `Reconstruct(inputs)` → `ReplayContext` with the
**DP-R4 determinism boundary explicit**: deterministic surfaces
(ordering-verified lens chain — contiguous declared positions 0..n-1
— and stage ordering, flow types) separated from the
non-deterministic provider surface (DP-R5: provider identity remains
provenance, never authority); reconstruction is a pure projection —
no writes, no Event creation (DP-R9), history never mutated (proved
by enumeration before/after loads). **Replay provenance** —
`ReplayProvenanceOf` → identity · attribution · lens chain ·
per-stage flow types · provider · determinism profile · signal
lineage source (**Historical Observation**, RAT-B/ADDENDUM-05 §10;
replay execution stamps Replay Observation via the existing
`SignalEnvelopes(e, stimulus.SourceReplay)` surface and never
rewrites history) · confidence carriage Present/Absent exactly
(ACM-5) · **unassigned ReplayOutcome**. **RO-1..RO-5 closed replay
outcome vocabulary** established (DG-10 §13): Reproduced · Equivalent
· Diverged · Failed · Escalated — assignment only at replay execution
(WS-D), never fabricated at the record surface.

**Acceptance evidence (`replay_test.go`):** RAT-B4-6 / B4-E2E-6 —
replay contract complete per provider (fs · SQLite · Postgres):
perspective, lens chain, flow types, confidence, signals and
attribution recoverable from the record alone; absent confidence
replays as Absent; DP-R3 gate proven negatively against persisted
Created/Executing/Failed records; unknown identity typed ET-2;
ReplayLoad never mutates the record estate; construction-time vs
reloaded provenance identical. `TestMB45ReconstructRefusals` —
non-completed inputs, empty identity and non-contiguous stage
orderings typed-refused. Fixtures: completed Present/Absent-confidence
records (105/106) + pre-boundary records (107/108/109).
**Replay Readiness Verification** written at `tests/results/ECOS/
ECOS-F/Tranche-15-Understanding-Realisation/WS-B-4-M-B4-5-replay-
readiness-verification.md` with five interpretation disclosures.

**Disclosed postures:** (a) Completed-only replay sources — Failed
records are not commissioned replay sources (F-MB44-A); post-mortem
replay would require an Authority determination (candidate future
concern); (b) outcome assignment deferred to WS-D; (c) Replay
Observation stamping pre-wired but not exercised in WS-B-4; (d)
stage-ordering strictness — contiguous 0..n-1 enforced; sparse
positions would be a doctrine clarification; (e) no register or
contract changes.

**Verification:** `go test -race` on understandingevent + stimulus
PASS · `go test ./...` **38 packages ALL GREEN** · `registergen
-verify` **PASS (empty diff — no register edits in M-B4-5)**.
Findings: **none new**; carried: none.

Filing UNCOMMITTED (rides the next preservation grant). Next
authorised activity: **Authority M-B4-5 milestone disposition**, then
**M-B4-6 Runtime Cutover Complete** (IMP-D7 — placeholder retired,
real Event references only, no legacy path executed). No tranche
transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING
REALISATION.

## 33. M-B4-5 DISPOSITIONED · PASS · M-B4-5 COMPLETE · ACCEPTED · RAT-A/B/C FORMALLY RATIFIED · replay loading/reconstruction/provenance OPERATIONAL · F-MB45-C carried to FAR-3 · M-B4-6 commanded (1 act filed) (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-4-M-B4-5-DISPOSITION-01 filed verbatim**
— **PASS; M-B4-5 COMPLETE · ACCEPTED.** All acceptance-test
assessments PASS: RAT-B4-6 / B4-E2E-6 replay contract completeness
(perspective · lens chain · flow type · signals · confidence ·
attribution recovered from the persisted record alone — the
Understanding Event confirmed as the DG-10 replay anchor); replay
lifecycle validation (Created · Executing · Failed · Superseded ·
Archived · Retired all invalid replay sources — replay authority
restricted to Completed Events); confidence replay validation
(Present remains Present · Absent remains Absent — no coercion,
fabrication or inference); stage ordering (contiguous 0..n-1
accepted as implementation behaviour, not yet doctrine);
provenance reconstruction (provider identity provenance-only,
DG-08/DG-10); replay outcome vocabulary (closed set RO-1..RO-5
correctly established and carried).

**Findings:** F-MB45-A (Completed-only replay source) INFORMATIONAL
ACCEPTED — Failed events are not replay sources under the ratified
model; any post-mortem replay capability would require a separate
Authority act. F-MB45-B (Replay Observation extension)
INFORMATIONAL ACCEPTED — remains a valid F:15 extension under RAT-B,
recorded under FAR-1 Stimulus Replay Doctrine. F-MB45-C
(Deterministic Ordering Scope) MINOR — **CARRIED FORWARD**, referred
to **FAR-3** for future review.

**Ratifications:** the Authority formally ratified the M-B4-3
implementation interpretations — **RAT-A RATIFIED** (concurrent,
async, deterministic per-event delivery remains the approved
execution model) · **RAT-B RATIFIED** (Replay Observation remains an
accepted F:15 extension) · **RAT-C RATIFIED** (label-based family
model remains accepted).

**Runtime assessment:** Replay Loading = Operational · Replay
Reconstruction = Operational · Replay Provenance Retrieval =
Operational. The Understanding Runtime now possesses Identity ·
Persistence · Completion · Immutability · Replay as realised
capabilities. Authority observation: Understanding Events are now
sufficient to reconstruct execution history — the first F:15
milestone where replay is a real capability rather than a
contractual obligation.

Sign-off: Technical · Runtime · Governance — all SIGNED OFF.
Preservation alignment: rides the WS-B Foundation Preservation
Package (with M-B4-3 · M-B4-4 · DG-09 · DG-10 and supporting
artefacts). Next authorised activity: **M-B4-6 Runtime Cutover
Complete** (placeholder elimination · exclusive real-event
operation · legacy-path retirement · full runtime cutover —
concluding WS-B-4). Filing UNCOMMITTED (rides the WS-B Foundation
Preservation Package). No tranche transition — ECOS-F:15 remains
OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: filed act
AUTHORITY-ECOS-F-15-WS-B-4-M-B4-5-DISPOSITION-01.

## 34. M-B4-6 RUNTIME CUTOVER COMPLETE EXECUTED — placeholder retired from every active execution path · craft-path legacy emission removed · real Event references only · regression suites green · receipt awaiting Authority disposition (UNCOMMITTED)

**WS-B-4 milestone M-B4-6 executed** (IMP-D7 — Placeholder Retirement:
DP-UE-E/DP-UE-F; required outputs migration checks · runtime checks ·
regression tests).

**Legacy craft-path retirement** (`internal/operator/craft.go`): the
operator engram craft path was the last runtime emission point of
`fa-understanding-event-000`. Post-cutover `CreateRequest`
carries `UnderstandingEvent`; engram craft **requires** a real event
reference — empty refused disclosing DP-UE-F, the retired placeholder
refused disclosing DP-UE-E — and `craftObject` emits the
caller-supplied real identity, never a craft default. The
`fa-perspective-000`/`fa-assertion-000` fallbacks are retained
(reference-lattice corpus placeholders, not the event placeholder).
**Tombstone provenance** (`session.go`): `CraftTombstone` gained an
event-reference parameter; `Session.Retire` extracts the target
record's own recorded event reference from the stored document
(shape-tolerant decode) and the tombstone carries that same real
reference — retirement preserves the record's event provenance,
never fabricated, never the placeholder. **CLI**:
`lattice engram create|update` gained the required `--event` flag.
**Runtime checks**: `SignalEnvelopes` now refuses a
placeholder-carrier before any stimulus projection — the placeholder
cannot reach the Stimulus Surface through any path.

**Regression tests**: `internal/understandingevent/cutover_test.go`
— placeholder refusal sweep over every surface (construction ·
validation · persist · resolve · query · replay-prepare ·
replay-load · replay-record · signal-projection, all typed ET-1) +
exclusive real-event operation end-to-end (create → persist →
resolve → query → replay load → replay record → provenance → signal
projection; every identity stamp carries the real id; the estate
enumerates only real identities). `internal/operator/cutover_test.go`
— craft refusals (absent → DP-UE-F · placeholder → DP-UE-E, nothing
persisted) + real reference accepted with the stored document
carrying `FA-UNDERSTANDING-EVENT/<real id>` + tombstone provenance +
non-engram retirement regression. Updated callers: session,
lifecycle-integration, end-to-end (E2E-1 all three providers),
scenarios LS-1/LS-5/LS-6/LS-7, CLI golden + equivalence tests
(`--event`).

**Disclosed postures** (Cutover Verification doc, 5 disclosures):
(a) generated engram contract fixtures carry generator-synthesised
reference ids under the generic `kebab(target)+"-000"` convention
(same as `fa-perspective-000`) — synthetic validation-corpus
identities, not runtime placeholders; changing the generator
convention was not commissioned in WS-B-4; (b) tombstones carry the
retired record's own recorded provenance — history never rewritten;
(c) no data migration commissioned — pre-cutover estates keep their
recorded references (migration checks = the refusal sweep; a
migration pass would be a separate Authority act); (d) CLI breaking
change — `engram create|update` without `--event` fails (commissioned
posture: no anonymous Engram); (e) no register/contract/digest
change — PR-1 preserved.

**Verification:** `go test -race` on understandingevent + stimulus +
operator PASS · `go test ./...` **38 packages ALL GREEN** ·
`registergen -verify` **PASS (empty diff — no register edits in
M-B4-6)**. Runtime source contains the placeholder only inside
`internal/understandingevent` as the named prohibition constant and
doctrine docs. **Cutover Verification** written at
`tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-4-M-B4-6-cutover-verification.md`.
Findings: **none new**; carried: none. Receipt-only write point —
**no DECOR edit** (precedent). Propagation: session-log §34,
active-tranche dated entry, tranche-map `:15-ws-b-4-mb4-6` addendum,
INDEX refresh-196. **UNCOMMITTED DISCLOSURE:** the M-B4-6 estate and
this propagation ride the next preservation grant. No tranche
transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING
REALISATION. Next authorised activity: **Authority M-B4-6 milestone
receipt disposition** — M-B4-6 concludes WS-B-4, making the
workstream ready for the Authority workstream determination. Source:
execution record (this session).

## 35. M-B4-5 REVIEW DISPOSITION FILED · PASS · M-B4-5 COMPLETE · ACCEPTED re-affirmed at review grade · RS-12 → RS-14 → Replay accepted as the first fully realised replay chain · F-MB45-C transferred unchanged into FAR-3 · FAR-1/2/3 adopted NON-BLOCKING · receipt awaiting M-B4-6 disposition (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-4-M-B4-5-REVIEW-DISPOSITION-01 filed
verbatim** at
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` — a **distinct act**
from the already-filed `AUTHORITY-ECOS-F-15-WS-B-4-M-B4-5-DISPOSITION-01`,
issued after the WS-B Foundation Preservation Package (refresh-195);
its preservation-alignment clause directs inclusion in the next WS-B
Foundation Preservation Package together with M-B4-3/M-B4-4/M-B4-5/
FAR-1/FAR-2/FAR-3, so this act rides the next preservation grant
alongside the M-B4-6 estate.

**Determinations.** Disposition **PASS — M-B4-5 COMPLETE · ACCEPTED**
re-affirmed at review grade. Acceptance assessment: **Replay Loading
PASS** (Understanding Event demonstrated as a valid replay anchor;
event records sufficient to recover Perspective · Lens Chain · Flow
Type · Signals · Confidence · Attribution without dependency upon
external reconstruction) · **Replay Reconstruction PASS** (RS-3
through RS-15 reconstruction capability using recorded runtime state)
· **Replay Provenance PASS** (Identity · Attribution · Confidence ·
Lineage · Signals · Provider Provenance preserved without mutation)
· **Outcome Model PASS** (RO-1 Reproduced · RO-2 Equivalent · RO-3
Diverged · RO-4 Failed · RO-5 Escalated as the closed replay outcome
vocabulary).

**Findings.** F-MB45-A (Completed-only Replay Source) **ACCEPTED** —
Completed Understanding Events are the sole replay source under the
current doctrine; future post-mortem replay remains a future concern
not required by WS-B-4. F-MB45-B (Replay Observation Extension)
**ACCEPTED** — implementation remains compatible with the previously
ratified RAT-B and preserves Historical Observation / Replay
Observation as distinct source categories. F-MB45-C (Deterministic
Ordering Scope) **CARRIED FORWARD — transferred unchanged into FAR-3**;
implementation behaviour accepted, future doctrinal review remains
open.

**RAT-A/RAT-B/RAT-C re-ratified** (concurrent, asynchronous and
deterministic per-event delivery posture · Replay Observation
extension · label-based Stimulus family model).

**Runtime position.** Replay Loading · Replay Reconstruction · Replay
Provenance **OPERATIONAL**; the Authority accepts **RS-12
(Understanding Event Completion) → RS-14 (Engram Candidate
Construction) → Replay** as the first fully realised replay chain
within the Understanding Layer.

**Workstream position.** M-B4-1 through M-B4-5 COMPLETE · ACCEPTED;
final milestone remaining M-B4-6 (already executed this session,
receipt delivered, awaiting Authority disposition).

**Future Review Register Adoption.** FAR-1 (Stimulus Replay
Doctrine) · FAR-2 (Stimulus Family Hierarchy) · FAR-3 (Deterministic
Ordering Scope) accepted as valid programme concerns, **NON-BLOCKING
· NON-TRANCHE-SHAPING**, recorded within the existing future-concerns
estate rather than a separate register (lattice D10 reconciliation
register already carries the FC-R2/FC-R5/FC-R6 review criteria per
OPENING-COMMISSION-ADDENDUM-07 — consistent).

Receipt-only write point — **no DECOR edit** (precedent).
Propagation: session-log §35, active-tranche dated entry, tranche-map
`:15-ws-b-4-mb4-5-review-disposition`, INDEX refresh-197.
**UNCOMMITTED DISCLOSURE:** this act and its propagation ride the
next preservation grant. No tranche transition — ECOS-F:15 remains
OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity:
**Authority M-B4-6 milestone receipt disposition** — M-B4-6 concludes
WS-B-4, making the workstream ready for the Authority workstream
determination. Source: session-log §35 (filing record, this session).

## 36. M-B4-6 DISPOSITION FILED · PASS · M-B4-6 COMPLETE · ACCEPTED · WS-B-4 COMPLETE · ACCEPTED · authority chain completed before preservation (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-4-M-B4-6-DISPOSITION-01 issued and filed
verbatim** at
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` per explicit
Authority direction: the disposition was materialised strictly from
the delivered M-B4-6 Milestone Receipt evidence and the Authority's
Assessment (IMP-D7 PASS · RAT-B4-7 PASS · B4-E2E-7 PASS · no carried
findings) so that the authority chain — Commission → Execution →
Review → Disposition → Preservation — remains unbroken before
preservation execution.

**Determinations.** Disposition **PASS**; **M-B4-6 Runtime Cutover
Complete COMPLETE · ACCEPTED**; **WS-B-4 Understanding Event
Materialisation COMPLETE · ACCEPTED** — the full milestone chain
M-B4-1..M-B4-6 accepted and the complete commissioned deliverable set
realised (contract · persistence · signal carriage · confidence
carriage · completion boundary · replay foundation · IA-06
conformance estate D8/D9/D10 · placeholder retirement).

**Acceptance assessment.** RAT-B4-7 PASS (placeholder refused on
every active execution path) · B4-E2E-7 PASS (every downstream
identity stamp carries the real id; estate enumerates only real
identities) · IMP-D7 PASS (nine-surface typed refusal sweep · runtime
checks · regression suites; gates `go test -race` PASS ·
`go test ./...` 38 packages ALL GREEN · `registergen -verify` PASS
empty-diff). Findings: none new, none carried (F-MB42-A/B closed at
M-B4-4). All five disclosed postures accepted (generator-fixture
`-000` corpus convention · tombstone provenance · no data migration
commissioned · CLI breaking change · no register/contract/digest
change).

**Runtime determination.** RS-2 and RS-12 OPERATIONAL (record-surface,
standing note); DP-UE-E and DP-UE-F enforced by typed refusal on the
craft and stimulus-projection paths. The Understanding Event
possesses exclusive real-event operation as a realised capability.

**Preservation alignment.** Act directs inclusion in the WS-B
Foundation Preservation Package (AUTHORITY-ECOS-F-15-WS-B-FOUNDATION-PRESERVATION-01)
with the M-B4-6 Evidence and propagation records; package commits at
refresh 198 under `ECOS-F-15 WS-B foundations realised`.

**Next authorised activity.** WS-B-2 Identity & Attribution
Implementation · WS-B-3 Roles & Permissions Implementation · WS-B-5
Engram Contract Completion (parallel where dependencies permit);
WS-C Perspective Execution preparation may begin.

Receipt-only write point — **no DECOR edit** (precedent).
Propagation: session-log §36, active-tranche dated entry, tranche-map
`:15-ws-b-4-mb4-6-disposition`, INDEX refresh-198 (combined with the
preservation point). No tranche transition — ECOS-F:15 remains OPEN ·
ACTIVE · UNDERSTANDING REALISATION. Source: session-log §36 (filing
record, this session).