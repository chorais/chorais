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

## 37. WS-B-2 COMMISSION ADDENDUM-01 FILED · milestone structure M-B2-1..M-B2-6 recorded · parent act UNFILED — disclosed dangling-parent exception (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-ADDENDUM-01 filed verbatim**
at
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`
(AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-ADDENDUM-01.md).

**Disclosed exception.** The parent act
`AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-01` was surfaced as UNFILED
before this filing (executor verification: 0 matches in the ECOS-F
act estate); the addendum was re-issued by the Authority without the
parent text. Applying the visible-gap posture (precedent: the
M-B4-6 disposition-before-preservation direction), the addendum is
filed with the dangling parent **disclosed in a Filing Note on the
act itself** rather than resolved by reconstruction. No parent-act
content has been assumed, inferred or fabricated; the parent shall
be filed when issued and the exception remains visible until then.

**Milestone structure adopted for execution planning** (WS-B-2
Identity & Attribution Implementation): M-B2-1 Identity
Infrastructure Complete (WS-B-2-D1; RAT-B2-1/1A/1B) → M-B2-2
Attribution Capture Complete (WS-B-2-D2; RAT-B2-2/2A/2B) → M-B2-3
Runtime Enforcement Complete (WS-B-2-D4; RAT-B2-3/3A/3B) → M-B2-4
Provider Integration Complete (WS-B-2-D5; RAT-B2-4/4A) → M-B2-5
Replay Attribution Complete (WS-B-2-D3; RAT-B2-5/5A/5B/5C) → M-B2-6
Estate Acceptance (RAT-B2-E2E-1..4). Acceptance gate: WS-B-2
COMPLETE · ACCEPTED requires all milestones, all RAT-B2-* tests, all
checklist items and all three sign-offs.

**Scope grounding.** With the parent unfiled, implementation scope
is grounded exclusively in: (a) the binding DG-08 doctrine —
DP-ID-A Identity by Declaration (no issuance authority in F:15),
DP-ID-B System Invocation as attribution information (no
SYSTEM-INVOCATION record class), DP-ID-C Provider execution identity
as Provenance not Registry Identity, DP-ID-D Derived Assertions as
Identity by Containment until DG-04-governed promotion, DP-ID-E six
mandatory attribution fields (Requested By · Executed By · Reviewed
By · Approved By · Provider Identity · Determinism Profile — no
anonymous interpretation-capable surface), DP-ID-F principal classes
(Operator · System Actor · Governance/Authority · Provider), DP-ID-G
permissions bound to Surfaces/Operations, DP-ID-H AUTH-HOLD-01
minimum-model-from-existing-evidence; (b) the DG-08 identity
determination (Understanding = process without identity ·
Understanding Event = identity-bearing execution artefact · Engram =
identity-bearing understanding artefact · Derived Assertion =
identity-by-containment until promoted); and (c) this addendum's
milestone structure. No register or contract change is implied by
filing alone.

Filing-only write point — **no DECOR edit** (precedent).
Propagation: session-log §37, active-tranche dated entry, tranche-map
`:15-ws-b-2-addendum-01`, INDEX refresh-199. Filing UNCOMMITTED
(rides the next preservation grant). No tranche transition —
ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next
authorised activity: **WS-B-2 M-B2-1 Identity Infrastructure
Complete** — executor to survey the existing identity estate and
deliver the milestone. Source: session-log §37 (filing record, this
session).

## 38. WS-B-2 COMMISSION-01 FILED · dangling-parent exception RESOLVED · M-B2-1 Identity Infrastructure Complete EXECUTED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-01 filed verbatim** at
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` with ADDENDUM-01
attached as transmitted together by the Authority. The refresh-199
dangling-parent exception is now **RESOLVED**: the parent exists in
the record, filed after the addendum but before any WS-B-2
implementation execution; the addendum's Filing Note remains as the
historical disclosure (no retroactive edit). Chain: Commission →
Execution → Review → Disposition → Preservation intact.

**Commission scope confirmed:** WS-B-2 realises DG-08 (DP-ID-A..H)
across DG-03/DG-06/DG-07/DG-10 consumption; objectives no anonymous
interpretation/execution/governance interaction; out of scope:
identity issuance, external identity providers, federated identity,
authority evaluation, governance policy. Deliverables D1 identity
model realisation · D2 attribution subsystem · D3 provenance model ·
D4 runtime attribution enforcement · D5 provider identity
integration (provenance only) · D6 attribution verification estate.
Milestone plan M-B2-1..M-B2-6 per ADDENDUM-01.

**M-B2-1 Identity Infrastructure Complete EXECUTED** (WS-B-2-D1 —
implementation detail record). Estate: the identity policy package
(`internal/identity`, IA-01 §2) gained the declared-identity layer:
`internal/identity/declared.go` defines `RetiredUnderstandingEventPlaceholder`
(canonical `fa-understanding-event-000` constant, single-sourced from
`understandingevent.PlaceholderIdentity`, which now aliases it — no cycle;
identity imports store only), `DeclaredIdentity{Class,ID}`, `Declare` with
typed `ET-1("declare-identity", …)` refusals for empty class,
empty/whitespace-only id and the retired placeholder, and `Ref()`/`String()`
mapping to `store.RecordRef`. No structure policing: identifiers are opaque
(DP-ID-A; ADR-0146 AM-1) — canonical ULID and kebab-case corpus forms are
equally valid; ambiguity refusal remains M-B2-3 scope. Operator craft paths
validate the declared identity at entry — `CraftCreate` (r.ID),
`CraftSuccessor` (successorID, not r.ID which is content-only there),
`CraftTombstone` (tombstoneID) — returning the typed ET-1 error directly.
Derived-assertion identity-by-containment (DP-ID-D) requires no constructor:
promotion remains DG-04-governed. Verification estate:
`identity/declared_test.go` (acceptance matrix incl. ULID/kebab, refusal
matrix incl. whitespace/tab, Ref/String), `understandingevent/identity_test.go`
(RAT-B2-1 event half: declared acceptance + typed refusals + placeholder
single-sourcing; RAT-B2-1A resolution + RAT-B2-1B stability across
certified providers via Persist/Resolve/Query/Enumerate/ReplayLoad with
reload round-trip; ids fa-understanding-event-300..302),
`operator/identity_test.go` (RAT-B2-1 engram half via craft session:
ref.ID == declared id, Retrieve by declared identity, empty-id refusals at
CraftCreate/CraftSuccessor/CraftTombstone typed ET-1 with DP-ID-A
disclosure, retired-placeholder craft refusal not persisted).
Gates: `go test -race` (identity · understandingevent · operator) PASS ·
`go test ./...` **38 packages ALL GREEN** · `registergen -verify` **PASS
(empty diff)** — no register, contract or digest change; M-B2-1 adds no
record class, field or algorithm. Milestone receipt + evidence filed at
`lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/
WS-B-2-M-B2-1-identity-verification.md` (status COMPLETE · REVIEW-READY;
recommendation PASS; five disclosed postures; no new, resolved or carried
findings).

Filing-only write point for the act — **no DECOR edit** (precedent).
Propagation: session-log §38, active-tranche dated entry, tranche-map
`:15-ws-b-2-commission-01`, INDEX refresh-200. UNCOMMITTED (rides
the next preservation grant). No tranche transition — ECOS-F:15
remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised
activity: **M-B2-1 milestone receipt** → Authority disposition →
M-B2-2. Source: session-log §38 (filing + execution record, this
session).

## 39. M-B2-1 DISPOSITION-01 FILED · PASS · M-B2-1 COMPLETE · ACCEPTED · WS-B-2 ADDENDUM-02 FILED · M-B2-2 Attribution Capture Complete EXECUTED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-2-M-B2-1-DISPOSITION-01 filed verbatim** at
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` (parent
WS-B-2-COMMISSION-01 exists in the record; clean chain). Disposition
**PASS**; **M-B2-1 Identity Infrastructure Complete COMPLETE ·
ACCEPTED**. RAT-B2-1/1A/1B all PASS; findings M-B2-1-F1 opaque
identifier posture ACCEPTED, M-B2-1-F2 placeholder-refusal typed ET-1
posture ACCEPTED, M-B2-1-F3 deriveID compatibility ACCEPTED (no
migration). Technical determination: Identity Infrastructure =
Operational (construction · validation · persistence · replay).
Technical/Runtime/Governance SIGNED OFF. Preservation alignment: next
WS-B Identity & Attribution Preservation Package with M-B2-1 evidence
+ identity verification report.

**AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-ADDENDUM-02 filed verbatim**
(transmitted together with the disposition): M-B2-2 Attribution
Capture Complete commissioned — realise DP-ID-E (Requested By ·
Executed By · Reviewed By · Approved By · Provider Identity ·
Determinism Profile) as Persisted · Validated · Replayable ·
Auditable throughout the Understanding Layer. Deliverables M2-D1
attribution data model · M2-D2 attribution persistence · M2-D3
provider provenance layer · M2-D4 determinism profile · M2-D5 replay
attribution validation · M2-D6 attribution audit report. Evidence
ER-A1..A5; acceptance tests RAT-B2-2-1..13; risks R-B2-M2-1..4.
Out of scope: role evaluation, permission evaluation, authority
decisions, governance decisions (attribution ownership only).

**M-B2-2 Attribution Capture Complete EXECUTED** — implementation
detail record. Estate survey: the Understanding Event already carries
the DP-ID-E `Attribution` model end-to-end (construction floor,
persistence round-trip, replay inputs, completion boundary — WS-B-4
foundation estate, DG-08-disposed). M-B2-2 therefore closes the
attribution gap on the remaining surfaces: (a) the operator
engram-candidate path (RS-14 chain Event → Candidate → Engram) now
carries and persists attribution; (b) attribution refusal posture
(ER-A4 / RAT-B2-2-9) at the operator session craft path — anonymous
executed-by and provider-identity-never-authority are enforced at
the points where candidates become persisted records.

Verification estate: `operator/attribution_test.go` (RAT-B2-2-1..13
operator half: six DP-ID-E fields on the candidate→engram path,
continuity Event→Candidate→Engram, anonymous refusal, provider
provenance-only) · `understandingevent/attribution_test.go`
(event half: six-field persist/reload/replay proof across certified
providers, event attribution == replay attribution, anonymous
construction refusal).

Gates: `go test -race` (understandingevent · operator) PASS ·
`go test ./...` 38 packages ALL GREEN · `registergen -verify` PASS
empty-diff. Milestone receipt + evidence filed at
`lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/
WS-B-2-M-B2-2-attribution-verification.md` (status COMPLETE ·
REVIEW-READY; recommendation PASS; disclosed postures; findings
explicitly listed).

Filing + execution write points — **no DECOR edit** (precedent).
Propagation: session-log §39, active-tranche dated entries, tranche-map
`:15-ws-b-2-mb2-1-disposition` + `:15-ws-b-2-addendum-02`, INDEX
refresh-201. UNCOMMITTED (rides the next preservation grant). No
tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING
REALISATION. Next authorised activity: **M-B2-2 milestone receipt** →
Authority disposition → M-B2-3 Runtime Enforcement Complete. Source:
session-log §39 (filing + execution record, this session).

## 40. M-B2-2 DISPOSITION-01 FILED · PASS · M-B2-2 COMPLETE · ACCEPTED · M-B2-3 Runtime Enforcement Complete OPENED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-2-M-B2-2-DISPOSITION-01 filed verbatim**
(at `ECOS-F/`; single-act transmission — no addendum). Disposition
**PASS**; M-B2-2 Attribution Capture Complete **COMPLETE ·
ACCEPTED**. Deliverable dispositions M2-D1 attribution data model ·
M2-D2 attribution persistence · M2-D3 provider provenance (DP-ID-C
provenance-never-authority confirmed) · M2-D4 determinism profile ·
M2-D5 replay attribution validation — all PASS. RAT-B2-2-1..13 all
PASS. Findings all ACCEPTED: F1 tombstone craft exemption (explicit
workstream boundary; future governance attribution expansion
permissible, not required) · F2 refusal precedence Identity → Event →
Attribution (correct evaluation posture) · F3 event-side estate reuse
(verified, not duplicated) · F4 lineage-bound continuity
Event → Candidate → Engram. Identity & Attribution determination:
Identity = Who Is This? · Attribution = Who Did This? — M-B2-2
realises the second half. Runtime position: Identity Infrastructure ·
Attribution Capture · Provider Provenance · Determinism Provenance ·
Replay Attribution — all OPERATIONAL. Technical/Runtime/Governance
SIGNED OFF. Authority authorises progression to **M-B2-3 Runtime
Enforcement Complete** (Anonymous Refusal · Ambiguous Identity
Refusal · Missing Attribution Refusal).

**M-B2-3 Runtime Enforcement Complete OPENED** — WS-B2-D4
(RAT-B2-3/3A/3B). Write point recorded at session-log §40; UNCOMMITTED
(rides the next preservation grant). No tranche transition — ECOS-F:15
remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: session-log
§40 (filing + execution record, this session).

**M-B2-3 Runtime Enforcement Complete EXECUTED** — implementation
detail record. The anonymous and missing-attribution refusal surfaces
realised in M-B2-2 are pinned as milestone evidence; the milestone's
new enforcement is **ambiguous identity refusal**:
`operator.Session.requireUnownedIdentity` refuses a craft whose
declared identity is already owned by an existing record — typed ET-1
(`identity-ambiguity`) disclosing competing ownership before any craft
or admission work; the owning record is byte-for-byte unchanged after
the refused rival craft (R-B2-2 multiple identities competing for
ownership; IA-01 §9.3 duplicate discipline; ADR-0133 D-9 ambiguous
determinations deny). Blank principals (whitespace-only attribution
values) are refused as unaccountable with the role named. Anonymous,
missing and blank refusals all verified across operator AND event
runtime surfaces (RS-2 ValidateConstruction floor refuses unattributed
events). Enforcement ordering preserved: identity ownership →
identity declaration (DP-ID-A) → DP-UE event checks → DP-ID-E
attribution — the ownership check defers to the DP-ID-A declaration
refusal for ill-formed identities so M-B2-1 refusal disclosures are
unchanged, and the M-B4-6 cutover precedence is untouched. Import
(CreateDocument) intentionally untouched: PRESENT-IDENTICAL idempotency
is the E2E-10 import round-trip contract, not a craft path.
Verification estate: `operator/enforcement_test.go`
(TestMB23AnonymousRefusal · TestMB23AmbiguousIdentityRefusal ·
TestMB23MissingAttributionRefusal — six-path missing matrix) ·
`understandingevent/enforcement_test.go`
(TestMB23RuntimeAnonymousRefusal ·
TestMB23RuntimeMissingAndBlankRefusals). Milestone receipt + evidence
filed at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/
WS-B-2-M-B2-3-enforcement-verification.md` (status COMPLETE ·
REVIEW-READY; recommendation PASS). Gates: `go vet` clean ·
`go test -race` (identity · understandingevent · operator) PASS ·
`go test ./...` 38 packages ALL GREEN · `registergen -verify` PASS
empty-diff (enforcement is refusal posture only; no register, contract
or digest change). Filing + execution UNCOMMITTED (rides the next
preservation grant). Next authorised activity: **M-B2-3 milestone
receipt** → Authority disposition → M-B2-4 Provider Integration
Complete.

## 41. M-B2-3 DISPOSITION-01 FILED · PASS · M-B2-3 COMPLETE · ACCEPTED · M-B2-4 Provider Integration Complete OPENED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-2-M-B2-3-DISPOSITION-01 filed verbatim**
(at `ECOS-F/`; single-act transmission — no addendum). Disposition
**PASS**; M-B2-3 Runtime Enforcement Complete **COMPLETE · ACCEPTED**.
Deliverable dispositions all PASS: D4 anonymous refusal (operator
gruntime · event runtime · CLI surface — no anonymous craft, event
creation or understanding execution reaches persistence) · D4
ambiguous identity refusal (**"One Identity, One Owner" adopted
operationally** for craft-time ownership evaluation; clarification
accepted: cross-class identity reuse ≠ identity ambiguity) · D4
missing attribution refusal (six DP-ID-E fields mandatory where
required by the runtime surface). RAT-B2-3/3A/3B all PASS. Findings
all ACCEPTED: F1 enforcement ordering (Identity Ownership → Identity
Declaration → Event Validation → Attribution Validation) · F2
ownership scope correctly bounded · F3 whitespace-only principals =
missing attribution (every execution must answer Who did this?).
Runtime determination: Anonymous Execution Refusal · Identity
Ambiguity Refusal · Missing Attribution Refusal — all OPERATIONAL;
**the enforcement layer of DG-08 is realised**. Technical/Runtime/
Governance SIGNED OFF. Authority authorises progression to **M-B2-4
Provider Integration Complete** (Provider Identity · Provider
Provenance · Determinism Provenance).

**M-B2-4 Provider Integration Complete OPENED** — WS-B2-D5
(RAT-B2-4/4A). Write point recorded at session-log §41; UNCOMMITTED
(rides the next preservation grant). No tranche transition — ECOS-F:15
remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: session-log
§41 (filing + execution record, this session).

**M-B2-4 Provider Integration Complete EXECUTED** — WS-B2-D5
(RAT-B2-4 Provider Provenance · RAT-B2-4A Provider Replay). The
provider surfaces, already realised within the governed WS-B-4 and
WS-B-2 M-B2-2 estates, are pinned as milestone evidence by explicit
verification (verify-not-duplicate posture, consistent with accepted
M-B2-2-F3). Event half (`internal/understandingevent/provider_test.go`):
TestMB24ProviderProvenanceEquivalence — per certified provider
(filesystem · sqlite · postgres), a completed DP-ID-E event persists →
resolves → its rendered envelope carries the provider value exactly
once (Understanding Provider block) and the determinism value exactly
once (Determinism Profile block), with a struct-level leak sweep over
Attribution · Provenance · Replay Metadata · Metadata · Conflict
Record · Reasoning Goal · Understanding Strategy · Lens Chain · Signal
Carriage clean (DP-ID-C provenance-only); TestMB24ProviderReplay —
ReplayLoad provider/determinism DeepEqual the persisted record, with
the execution identity (Executed By) carried in replay attribution.
Operator half (`internal/operator/provider_test.go`):
TestMB24ProviderProvenanceRecorded — attributed engram craft → stored
document (envelope decode) → Provenance carries "Provider Identity" ·
"Determinism Profile"; whole-object single-occurrence scan (provider
value and determinism value each appear exactly once in the stored
document); explicit leak check over Authority · Attribution ·
Metadata · Lineage clean; TestMB24ProviderReplayCraftProvenance —
engram crafted against a real persisted event keeps its own craft
provenance intact ("provider-lattice" · "deterministic-replay") while
the event's execution provider/profile ("test-provider" ·
"deterministic-lens-chain") survive Resolve + ReplayLoad DeepEqual —
value sets distinct by design; no cross-surface equality asserted. No
provider authority surface exists (commission §3; DP-ID-C). Milestone
receipt filed at `lattice/tests/results/ECOS/ECOS-F/
Tranche-15-Understanding-Realisation/WS-B-2-M-B2-4-provider-verification.md`
(status COMPLETE · REVIEW-READY; recommendation PASS). Gates:
`go vet` clean · `go test -race` (understandingevent · operator) PASS
· `go test ./...` 38 packages ALL GREEN · `registergen -verify` PASS
empty-diff (provider identity and determinism profile are existing
contract mappings; no register, contract or digest change). Filing +
execution UNCOMMITTED (rides the next preservation grant). Next
authorised activity: **M-B2-4 Authority disposition** → M-B2-5 Replay
Attribution Complete.

## 42. M-B2-4 DISPOSITION-01 FILED · PASS · M-B2-4 COMPLETE · ACCEPTED · M-B2-5 Replay Attribution Complete OPENED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-2-M-B2-4-DISPOSITION-01 filed verbatim**
(at `ECOS-F/`; single-act transmission — no addendum). Disposition
**PASS**; M-B2-4 Provider Integration Complete **COMPLETE ·
ACCEPTED**. Deliverable dispositions all PASS: D5 Provider Identity
(captured · persisted · replayable · auditable across Filesystem ·
SQLite · PostgreSQL execution paths) · D5 Provider Provenance
(provider identity appears exactly once within the intended
provenance surface; no provider attribution leakage identified) ·
D5 Provider Determinism (persisted · recovered · replayable ·
auditable; remains distinct from provider identity). RAT-B2-4
Provider Provenance PASS (provider provenance parity across supported
providers) · RAT-B2-4A Provider Replay PASS (replay preservation of
Provider Identity · Determinism Profile · Execution Attribution
without observed drift). Findings all ACCEPTED: F1 Provider Authority
Separation (Provider ≠ Authority; absence-proof approach accepted;
DP-ID-C aligned) · F2 Provenance Separation (distinct Craft
Provenance / Execution Provenance accepted; no unification required)
· F3 Determinism Preservation (determinism data as provenance, not
execution authority). Runtime determination: Provider Identity ·
Provider Provenance · Determinism Provenance · Replay Provenance —
all OPERATIONAL within the Understanding Layer. Technical/Runtime/
Governance SIGNED OFF. Authority observation: the programme can now
answer Who requested this? · Who executed this? · Which provider
participated? · Under what determinism posture? · How was this
replayed? through persisted evidence — **the provider attribution
portion of the DG-08 implementation estate is complete**.
Preservation: rides the next WS-B Identity & Attribution Preservation
Package (M-B2-1..M-B2-4 evidence, verification artefacts and
propagation records). Filing + execution UNCOMMITTED (rides the next
preservation grant). No tranche transition — ECOS-F:15 remains OPEN ·
ACTIVE · UNDERSTANDING REALISATION. Next authorised activity:
**M-B2-5 Replay Attribution Complete OPENED** — WS-B2-D3 (RAT-B2-5
Replay Attribution · RAT-B2-5A Perspective Provenance · RAT-B2-5B
Lens Provenance · RAT-B2-5C Promotion Provenance). Write point
recorded at session-log §42; UNCOMMITTED. Source: session-log §42
(filing record, this session).

## 43. WS-B-2 COMMISSION ADDENDA-03/04 FILED · M-B2-5 Replay Attribution Complete COMMISSIONED · EXECUTION OPENED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-ADDENDUM-03 and -04 filed
verbatim** (at `ECOS-F/`; transmitted together as one act package).
ADDENDUM-03 commissions **M-B2-5 Replay Attribution Complete**
(WS-B2-D3): prove attribution survives the complete Understanding
chain Event → Replay → Candidate → Engram Candidate → Promotion
Boundary without loss, corruption, reassignment or fabrication;
explicitly verify-trace-prove / do-not-duplicate focused — provenance
continuity, not new attribution mechanisms. No new identity classes ·
no new attribution classes · no new governance surfaces authorised.
Deliverables M5-D1 Provenance Trace Matrix (PT-1..PT-6: Understanding
Event · Replay Context · Derived Assertion Candidate · Engram
Candidate · Promotion Request · Promotion Decision) · M5-D2 Replay
Provenance Audit · M5-D3 Perspective Provenance Verification ·
M5-D4 Lens Provenance Verification · M5-D5 Promotion Provenance
Verification · M5-D6 Replay Attribution Verification Report.
Evidence ER-P1..P6. Acceptance tests: Golden RAT-B2-5/5A/5B/5C/5D ·
Dark-path RAT-B2-5D-1..4 · Failure RAT-B2-5F-1..4. ADDENDUM-04
constrains provenance behaviour with invariants PI-1..PI-8
(provenance never invented · replayable · chainable · immutable ·
Provider is Provenance · Determinism is Provenance · promotion
provenance mandatory · identity stable), non-goals NG-1..NG-10, and
adds Failure tests RAT-B2-5F-5..8 (fabrication refusal · mutation
refusal · provider authority leakage · determinism authority
leakage) plus the M5-D7 Verification Checklist. Acceptance gate: all
Golden + Dark + Failure tests, all checklist items and all invariants
simultaneously. Filing UNCOMMITTED (rides the next preservation
grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE ·
UNDERSTANDING REALISATION. Next authorised activity: **M-B2-5
EXECUTION** (verify-not-duplicate posture). Source: session-log §43
(filing record, this session).

## 44. M-B2-5 EXECUTED · receipt REVIEW-READY · M-B2-5 DISPOSITION-01 FILED · PASS · M-B2-5 COMPLETE · ACCEPTED · M-B2-6 OPENED (UNCOMMITTED)

**M-B2-5 Replay Attribution Complete EXECUTED** — WS-B2-D3
(ADDENDUM-03 commission + ADDENDUM-04 invariants; verify-trace-prove,
do-not-duplicate posture). Three verification estates, no production
code change. Event half
(`internal/understandingevent/provenance_test.go`):
TestMB25ProvenanceEquivalence — per certified provider (filesystem ·
sqlite · postgres), a completed event with full interpretive
provenance (driving perspective · perspective contributors · two-stage
lens chain) persists → reloads → ReplayLoad → ReplayProvenanceOf with
attribution, perspective, lens chain/ordering/versions/flow-types,
provider and determinism carriage DeepEqual-exact; post-completion
rewrite paths (WithAttribution · WithProvenance ·
WithDrivingPerspective · WithLensChain) all refused typed (PI-4);
TestMB25ProvenanceDarkPaths — explicit-None perspective survives
replay without fabrication (PI-1; ratified doctrine), lens identity
(DP-L3) and version (DP-L10) refusal at ReplayPrepare, non-contiguous
ordering aborts Reconstruct (RAT-B2-5F-2; DP-R4), construction floor
refuses provider-less and determinism-less events (RAT-B2-5D-3/4),
conflicting attribution refused (5F-1), unknown identity and retired
placeholder refused (5F-4), fabricated attribution set refused
(5F-5); TestMB25ProvenanceIntegrity — replay provenance surface
carries provider/determinism values only in their own provenance
surfaces, no authority field by construction (PI-5/PI-6).
Operator half (`internal/operator/engram_provenance_test.go`):
TestMB25EngramCandidateProvenance — RAT-B2-5D golden path, real
persisted event (fa-understanding-event-420) bound into a crafted
candidate carrying FA-UNDERSTANDING-EVENT class+identifier reference,
four DP-ID-E roles, Provider Identity/Determinism Profile
provenance-only (Authority leak scan clean), Engram Confidence
"0.91", producing event untouched (PI-4);
TestMB25ProvenanceFabricationRefusals — missing event anchor
(DP-UE-F) · retired placeholder anchor (M-B4-6 cutover) · missing
provider identity · missing determinism profile, all refused with
nothing persisted (PI-1); TestMB25CraftDefaultProvenanceDisclosure —
F-MB25-A evidence pinned verbatim (certified corpus defaults
fa-perspective-000 / fa-assertion-000 when references unset).
Behaviour half (`internal/behaviour/provenance_test.go`):
TestMB25PromotionProvenance — RAT-B2-5C, FS-PROMOTION-LAWFUL outcome
detail carries actor "human-reviewer" · reason · "Evidenced →
Authorised" (PI-7 reconstructable from persisted evaluation records
alone); LADDER-PROMOTION proposal Subject = record identity,
Governance = true (NG-7: proposes, never decides);
TestMB25PromotionWithoutProvenanceRefused — RAT-B2-5F-3, missing
reason → FS-PROMOTION-REASON violation, no promotion proposal emitted
(blocked, not silently completed). Deliverables filed at
`lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`:
WS-B-2-M5-D1-provenance-trace-matrix.md (PT-1..PT-6 with disclosed
lineage-bound/reserved postures) · WS-B-2-M-B2-5-replay-attribution-
verification.md (receipt, COMPLETE · REVIEW-READY, recommendation
PASS). Gates: `go vet` clean · `go test -race`
(understandingevent · operator · behaviour) PASS · `go test ./...`
38 packages ALL GREEN · `registergen -verify` PASS empty-diff (no
field, class, record type or algorithm added).

**AUTHORITY-ECOS-F-15-WS-B-2-M-B2-5-DISPOSITION-01 filed verbatim**
(at `ECOS-F/`; single-act transmission). Disposition **PASS**; M-B2-5
Replay Attribution Complete **COMPLETE · ACCEPTED**. Deliverable
dispositions all PASS (M5-D1 Provenance Trace Matrix — chain
Understanding Event → Replay Context → Derived Assertion Candidate →
Engram Candidate → Promotion Boundary complete and reconstructable ·
M5-D2 Replay Provenance Audit · M5-D3 Perspective Provenance · M5-D4
Lens Provenance · M5-D5 Promotion Provenance · M5-D6 Replay
Attribution Verification). Acceptance tests all PASS: RAT-B2-5/5A/5B/
5C/5D golden · RAT-B2-5D-1..4 dark-path · RAT-B2-5F-1..8 failure-path.
Provenance invariants PI-1..PI-8 confirmed — no violation observed.
Finding F-MB25-A (MINOR, Craft Default Provenance Fabrication)
**CARRIED FORWARD**: behaviour accepted as Disclosed · Pinned ·
Tested (not silent fabrication); to be reviewed during **WS-B-5
Engram Contract Completion**; no immediate correction required.
Runtime determination: Event · Replay · Perspective · Lens ·
Promotion Provenance — all OPERATIONAL. Authority observation: **the
first complete attribution chain within the Understanding Layer** —
who requested · who executed · which Perspective · which Lens Chain ·
which Provider · which Governance Decision — answerable using
persisted records and replay alone, no external reconstruction.
Preservation: rides the next WS-B Identity & Attribution Preservation
Package (M-B2-1..M-B2-5 evidence, verification reports, provenance
matrices, replay-audit artefacts). Filing + execution UNCOMMITTED
(rides the next preservation grant). No tranche transition — ECOS-F:15
remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised
activity: **M-B2-6 Identity & Attribution Acceptance** — final
workstream-level acceptance milestone for WS-B-2. Write point
recorded at session-log §44. Source: session-log §44 (execution +
filing record, this session).

## 45. WS-B-2 COMMISSION ADDENDUM-05 FILED · M-B2-6 Identity & Attribution Acceptance COMMISSIONED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-ADDENDUM-05 filed verbatim**
(at `ECOS-F/`). **M-B2-6 Identity & Attribution Acceptance**
commissioned as the WS-B-2 acceptance milestone — no new
implementation capability; proves M-B2-1..M-B2-5 operate together as
a single coherent runtime capability. Acceptance deliverables
M6-D1 Identity Traceability Report · M6-D2 Attribution Coverage
Report · M6-D3 Replay Attribution Validation Report · M6-D4 Provider
Provenance Validation Report · M6-D5 Identity & Attribution Audit
Report · M6-D6 Workstream Closure Assessment. Verification
checklist: Identity (exists · survives persistence · survives replay
· immutable) · Attribution (six DP-ID-E fields end-to-end) · Runtime
Enforcement (anonymous/ambiguous/missing impossible; typed refusals)
· Provenance (perspective · lens · event · provider · governance) ·
Replay (attribution · identity · provenance · deterministic context
complete) · Promotion Boundary (provenance reconstructable ·
authority traceable · lineage complete · governance handoff
traceable). Golden-path tests RAT-B2-E2E-1 Nominal Understanding
Trace (Invocation → Event → Replay) · E2E-2 Candidate Trace (Event →
Candidate → Replay) · E2E-3 Engram Trace (Event → Candidate → Engram
Candidate) · E2E-4 Promotion Trace. Dark-path tests RAT-B2-D-1..4
(identity missing · attribution missing · provider missing · replay
provenance incomplete — all refused/explicit). Failure tests
RAT-B2-F-1..4 (replay after corruption · provider authority leakage
· attribution mutation · identity reassignment — all refused).
Workstream acceptance criteria AC-B2-1..AC-B2-8 gate WS-B-2
COMPLETE · ACCEPTED (Authority review must confirm Identity =
Realised · Attribution = Realised · Replay Provenance = Realised).
Preservation-package checklist: no accepted milestone may remain
outside the committed audit chain. Filing UNCOMMITTED (rides the
next preservation grant). No tranche transition — ECOS-F:15 remains
OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity:
**M-B2-6 EXECUTION** (acceptance estate — verify the whole chain,
add no capability). Source: session-log §45 (filing record, this
session).

## 46. WS-B-2 M-B2-6 Identity & Attribution Acceptance EXECUTED · receipt COMPLETE · REVIEW-READY (UNCOMMITTED)

M-B2-6 EXECUTED as the WS-B-2 acceptance milestone (ADDENDUM-05): no
new implementation capability — three integration estates prove that
M-B2-1 Identity Infrastructure · M-B2-2 Attribution Capture · M-B2-3
Runtime Enforcement · M-B2-4 Provider Integration · M-B2-5 Replay
Attribution operate together as one coherent runtime capability. No
production code change, no register or contract change (registergen
empty-diff). The single ADDENDUM-05 §12 question — can every
Understanding artefact explain who created it, who executed it, who
approved it, and how it came to exist? — is answered YES through
persisted and replayable evidence.

Estates. Event half internal/understandingevent/acceptance_test.go:
TestMB26E2ENominalUnderstandingTrace (RAT-B2-E2E-1 Invocation →
Event → Replay: declared identity · full DP-ID-E attribution ·
driving perspective · lens chain · provider/determinism provenance ·
confidence carriage preserved through construction → Complete()
(RS-12) → Persist → Resolve → ReplayLoad → ReplayPrepare →
Reconstruct); TestMB26DarkPathsEventSide (RAT-B2-D-1/2/3: identity
missing · attribution missing · provider missing — all refused
typed); TestMB26FailureEventSide (RAT-B2-F-1 corrupted lens stage
aborts reconstruction typed; RAT-B2-F-3 post-completion
WithAttribution refused — PI-4). Operator half
internal/operator/acceptance_test.go:
TestMB26E2ECandidateAndEngramTraces (RAT-B2-E2E-2 Candidate Trace +
E2E-3 Engram Trace: real persisted event fa-understanding-event-540
bound into crafted candidate engram-acc-540 with class+identifier
lineage anchor, four DP-ID-E roles, Provider Identity/Determinism
Profile provenance-only, Engram Confidence 0.88, replay leg intact);
TestMB26DarkPathsOperatorSide (D-1 craft without declared identity
refused · D-3 roles-without-provider refused ET-1);
TestMB26FailureOperatorSide (F-2 Authority leak scan clean —
provider never lands in Authority · F-4 duplicate-identity craft
refused "already owned" — one identity one owner). Behaviour half
internal/behaviour/acceptance_test.go: TestMB26E2EPromotionTrace
(RAT-B2-E2E-4 Promotion Trace: governance-reviewer PROMOTE lawful
with actor · reason · "Evidenced → Authorised" reconstructable from
persisted records alone (PI-7); LADDER-PROMOTION proposal
Governance=true Subject=record identity — runtime proposes, never
decides (NG-7); system-process PROMOTE refused FS-PROMOTION-AUTHORITY
with no proposal emitted — authority boundary enforced, not
assumed).

Deliverables M6-D1..D6 all COMPLETE. Acceptance tests: Golden
E2E-1..4 PASS · Dark D-1..4 PASS (D-4 satisfied through the M-B2-5
dark/failure estate — 5F-4/5F-5/5D-3/5D-4 — rather than a duplicate
refusal path) · Failure F-1..4 PASS. ADDENDUM-05 §4 verification
checklist verified item-by-item, all [x]. Workstream acceptance
criteria AC-B2-1..AC-B2-8 all SATISFIED. New findings: none.
Carried: F-MB25-A (MINOR, CARRIED FORWARD to WS-B-5 Engram Contract
Completion — pinned by TestMB25CraftDefaultProvenanceDisclosure; no
action in M-B2-6). Milestone receipt filed at
lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-2-M-B2-6-identity-attribution-acceptance.md
— COMPLETE · REVIEW-READY, recommendation PASS. Gates: go vet ·
go test -race (understandingevent · operator · behaviour) ·
go test ./... 38 packages ALL GREEN · registergen -verify PASS
empty-diff.

Doctrine compliance: DG-08 (DP-ID-A · DP-ID-C · DP-ID-E) · DG-03
(DP-UE-F no candidate without an event · DP-UE-E placeholder
retired) · DG-07 lens provenance · DG-10 (DP-R4 · RS-2 · RS-12 ·
RS-14). Provenance invariants PI-1..PI-8 hold. WS-B-2 stands
COMPLETE · REVIEW-READY for the Authority acceptance gate
(ADDENDUM-05 §10): Identity = Realised · Attribution = Realised ·
Replay Provenance = Realised. Preservation: ADDENDUM-05 §11
checklist — rides the next WS-B Identity & Attribution Preservation
Package (M-B2-1..M-B2-6 evidence; the package is incomplete if any
accepted milestone remains outside the committed audit chain).
Filing + execution UNCOMMITTED (rides the next preservation grant).
No tranche transition — ECOS-F:15 remains OPEN · ACTIVE ·
UNDERSTANDING REALISATION. Next authorised activity: **M-B2-6
Authority disposition** (AUTHORITY-ECOS-F-15-WS-B-2-M-B2-6-DISPOSITION-01)
→ WS-B-2 COMPLETE · ACCEPTED. Source: session-log §46 (execution
record, this session).

## 47. WS-B-2 M-B2-6 DISPOSITION FILED · PASS · WS-B-2 Identity & Attribution Realisation COMPLETE · ACCEPTED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-2-M-B2-6-DISPOSITION-01 filed verbatim** at
ECOS-F/. Disposition **PASS**; **M-B2-6 COMPLETE · ACCEPTED**.
Acceptance gate AC-B2-1..AC-B2-8 all SATISFIED: no anonymous
execution path (across Event · Candidate · Engram Candidate ·
Replay surfaces) · no ambiguous ownership path (deterministic
ownership) · provider provenance replayable without drift ·
determinism provenance replayable · promotion provenance
reconstructable from persisted records alone · identity and
attribution replay-stable · Provider ≠ Authority with no leakage ·
DG-08 obligations complete within WS-B-2 scope. Acceptance tests:
Golden RAT-B2-E2E-1..4 all PASS (Nominal Understanding · Candidate ·
Engram · Promotion traces accepted); Dark-Path Suite PASS; Failure
Suite PASS (explicit · attributable · auditable). Workstream
assessment: M-B2-1..M-B2-6 all COMPLETE · ACCEPTED. Workstream
determination: **WS-B-2 Identity & Attribution Realisation COMPLETE
· ACCEPTED**. Authority observation: the Understanding Layer now
answers who requested · who executed · who reviewed · who approved ·
which provider · what determinism posture · how this reached
promotion — a complete attribution chain spanning Event → Replay →
Candidate → Engram → Promotion without external reconstruction.
Carried finding F-MB25-A: CARRIED FORWARD (MINOR · DISCLOSED ·
TEST-PINNED) to WS-B-5 Engram Contract Completion — no corrective
action required for WS-B-2 acceptance. Authority determination:
**Identity = Realised · Attribution = Realised · Replay Provenance =
Realised** for the Understanding Layer. Authorised progression:
**WS-B-3 Roles & Permissions Realisation** · **WS-B-5 Engram
Contract Completion** · preparation of **WS-C Perspective Execution
Realisation**. Preservation: rides the next WS-B Identity &
Attribution Preservation Package together with M-B2-1..M-B2-6
implementation evidence, replay audits, provenance matrices,
verification reports and propagation records. Filing UNCOMMITTED
(rides the next preservation grant). No tranche transition —
ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next
authorised activity: await Authority commission for **WS-B-3 /
WS-B-5** (or WS-C preparation direction). Source: session-log §47
(filing record, this session).

## 48. WS-B-5 COMMISSION-01 FILED · Engram Contract Completion COMMISSIONED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-01 filed verbatim** at ECOS-F/.
WS-B-5 commissioned as the Foundation Contract Completion Workstream:
complete the Engram contract and align the realised implementation
with the accepted Understanding architecture. The Authority
determines the Engram is no longer conceptual — it is a Persisted ·
Addressable · Attributed · Replayable · Governed runtime artefact.
Objective: resolve the final contract-level gap between Understanding
Runtime and Engram Representation; every Engram must fully represent
how understanding occurred · what was proposed · what was accepted ·
what evidence existed · what visibility applied · what confidence
existed. Dependency gates: DG-03 (DP-UE-A..G) · DG-04 (DP-DA-A..H) ·
DG-08 (DP-ID-A..H) · DG-10 (RS-1..16 · DP-R1..10) — all CLOSED.
Mandatory deliverables: WS-B-5-D1 Lens Reference Contract Completion
(chain references · versions · ordering · composition modes · flow
types) · D2 Evidence Reference Contract Completion (evidence
references · supporting artefacts · input provenance · source
lineage) · D3 Derived Assertion Candidate Representation (DG-04
model; proposal · candidate · promotion lineage; no new record
classes) · D4 Understanding Confidence Completion (Event Copy
authoritative · Engram Copy consumptive) · D5 Engram Provenance
Completion (event · perspective · lens · provider · governance
lineage) · D6 Contract Fidelity Review (Engram Contract Completion
Report). **F-MB25-A review owned by this workstream** (§5): shall
provenance defaults (fa-perspective-000 · fa-assertion-000) remain
lawful placeholder behaviour, or should provenance become
Refuse-And-Require only? Required output WS-B-5-FMB25A-Review with
explicit recommendation; **no silent behavioural change is
authorised**. Acceptance tests RAT-B5-1..10 · dark paths
RAT-B5-D1..4 · failure tests RAT-B5-F1..4 (F4: F-MB25-A
provenance-default violation must be explicit, never silent).
Milestones: M-B5-1 Lens & Evidence References Complete · M-B5-2
Derived Assertion Representation Complete · M-B5-3 Understanding
Confidence Completion · M-B5-4 Engram Provenance Completion ·
M-B5-5 F-MB25-A Determination · M-B5-6 Contract Fidelity Review ·
M-B5-7 Engram Contract Acceptance. Acceptance criteria: technical
(all RAT-B5-* pass · replay fidelity · contract fidelity · no
register drift) · runtime (DG-03/04/08/10 honoured) · governance
(promotion traceable · provenance complete · no authority leakage).
Acceptance gate: all milestones completed · all tests pass ·
F-MB25-A dispositioned · contract review completed · no unresolved
Engram contract gaps remain. Filing UNCOMMITTED (rides the next
preservation grant). No tranche transition — ECOS-F:15 remains OPEN
· ACTIVE · UNDERSTANDING REALISATION. Next authorised activity:
**M-B5-1 Lens & Evidence References Complete**. Source: session-log
§48 (filing record, this session).
## 49. WS-B-5 M-B5-1 Lens & Evidence References Complete EXECUTED · receipt COMPLETE · REVIEW-READY (UNCOMMITTED)

**M-B5-1 EXECUTED** (WS-B-5-D1 lens reference contract completion ·
WS-B-5-D2 evidence reference contract completion;
AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-01). Register change:
`lattice/contracts/families/fa-knowledge.yaml` FA-ENGRAM gains five
fields after Understanding Event, in declared order — Lens Chain
(Sequence/StructuredRecord, zero-or-more, required) · Evidence
References (RecordReferenceSet, untyped, zero-or-more, required) ·
Supporting Artefacts (RecordReferenceSet, untyped, zero-or-more,
required) · Input Provenance (StructuredRecord, zero-or-one, required,
empty-ok) · Source Lineage (StructuredRecord, zero-or-one, required,
empty-ok). INV-1 (no embedding) extended over the new reference
carriage; derivation sources cite WS-B-5-COMMISSION-01 D1/D2. Generated
layer (structs · validator tables) and all 15 fa-engram fixtures
regenerated mechanically via registergen — no hand-edited fixture; no
new record classes; no new identity classes; no new governance
surfaces; internal/addressing untouched.

Design postures disclosed for disposition: (1) the Engram Lens Chain is
**runtime-consumed** — a session-resolved, DeepEqual-verbatim copy of
the producing Understanding Event's declared Lens Chain taken at craft
(Create and Successor paths); the Event copy is authoritative, the
Engram copy consumptive (DP-UE-D Option C posture); the runtime never
derives, repairs or fabricates stages (PI-1); craft requests carry no
lens-chain input. (2) **Dangling event posture unchanged (FF-4)** — an
unresolvable event reference yields a present-but-empty Lens Chain,
admitted, disclosed verbatim, failing typed at use; never fabricated,
never repaired; no event-existence refusal introduced (preserves the
WS-B-2 estate's craft-against-unpersisted-event posture and the
retirement-tombstone path). (3) Evidence carriage is
**operator-supplied, empty-defaulted** — fields arrive through the
operator craft request, persist verbatim (INV-1), default
present-but-empty; zero-or-more fields present at admission, never
absent; no silent provenance defaulting on new carriage (F-MB25-A
lesson honoured at design time, determination still owned by M-B5-5).
(4) CLI surface unchanged — no flags added; operator API carriage is
complete. (5) Tombstone posture preserved — tombstones carry the new
fields present-but-empty; the M-B2-2-F1 attribution exemption stands,
unextended.

Acceptance estate `internal/operator/contractcompletion_test.go`:
TestMB51LensLineageConsumed — RAT-B5-1 event lineage recoverable +
RAT-B5-3 lens lineage recoverable (completed event with declared
two-stage DG-07 DP-L5 lens chain persists through its own layer; crafted
engram resolves the chain through session state DeepEqual-verbatim;
event copy re-resolved and confirmed unmutated by the consumptive copy,
PI-2); TestMB51EvidenceCarriage — WS-B5-D2 verbatim persistence of
operator-supplied Evidence References (FA-ASSERTION · FA-RELATIONSHIP
targets) · Supporting Artefacts (FA-ENGRAM target) · Input Provenance ·
Source Lineage through Persist → Retrieve → decode, no rewriting, no
embedding (RAT-B5-9 M-B5-1 portion); TestMB51DarkDanglingEventEmptyChain
— RAT-B5-D3 groundwork (dangling event reference admitted with
present-but-empty Lens Chain, reference disclosed verbatim, nothing
fabricated) + present-but-empty rendering of all four evidence fields at
admission. Dark/failure postures RAT-B5-D1/F1 remain pinned by the
WS-B-2 estate and re-run green.

Gates: go build · gofmt clean on edited files · go vet ./internal/... ·
go test -race (operator) · go test ./... ALL PACKAGES GREEN ·
registergen -verify PASS empty-diff. Milestone receipt filed at
`lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-5-M-B5-1-lens-evidence-verification.md`
— COMPLETE · REVIEW-READY, recommendation PASS. Filing + execution
UNCOMMITTED. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE ·
UNDERSTANDING REALISATION. Next authorised activity: **M-B5-1 Authority
disposition** (AUTHORITY-ECOS-F-15-WS-B-5-M-B5-1-DISPOSITION-01), then
M-B5-2 Derived Assertion Representation Complete. Source: session-log
§49 (execution record, this session).
## 50. WS-B-5 M-B5-1 DISPOSITION FILED · PASS · M-B5-1 COMPLETE · ACCEPTED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-5-M-B5-1-DISPOSITION-01 filed verbatim** at
ECOS-F/. Disposition **PASS**; **M-B5-1 COMPLETE · ACCEPTED**.
Deliverable dispositions: WS-B-5-D1 Lens Reference Contract Completion
PASS (Lens Chain · Lens Versions · Lens Ordering · Composition Modes ·
Flow Types accepted within the Engram contract; the distinction
Understanding Event = Authoritative Lens Source / Engram = Consumptive
Lens Copy is accepted) · WS-B-5-D2 Evidence Reference Contract
Completion PASS (Evidence References · Supporting Artefacts · Input
Provenance · Source Lineage accepted; INV-1 no-embedding preserved;
reference-oriented). Acceptance tests: RAT-B5-1 Event Lineage
Recoverable PASS · RAT-B5-3 Lens Lineage Recoverable PASS (ordering ·
versions · flow types · composition modes intact) · RAT-B5-9 No
Contract Information Loss PASS · RAT-B5-D3 Groundwork PASS (dangling-
event handling explicitly disclosed and reproducible, never silently
healed or fabricated). Findings: M-B5-1-F1 Lens Chain Consumption Model
ACCEPTED (Event authoritative / Engram consumptive is the governing
posture; no alternative Lens source authorised) · M-B5-1-F2 Dangling
Event Posture ACCEPTED (FF-4 stands — present-but-empty disclosure
preferred over silent repair; no expansion of refusal surfaces
authorised within this milestone; **revisit during M-B5-6 Contract
Fidelity Review** before final workstream closure) · M-B5-1-F3 CLI
Deferral ACCEPTED (operator/API carriage sufficient). Carried finding
F-MB25-A CARRIED FORWARD — routing confirmed WS-B-5 → M-B5-5 F-MB25-A
Determination; remains MINOR · DISCLOSED · TEST-PINNED · traceable; no
behavioural change authorised. Authority observation: the Engram
transforms from Understanding Outcome into **Understanding Record** —
it can now explain which Event produced it · which Lens Chain shaped it
· which evidence supported it, through persisted contract data alone.
Authorisation: progression to **M-B5-2 Derived Assertion
Representation Complete** and **M-B5-3 Understanding Confidence
Completion** in commissioned milestone order. Preservation: future
WS-B-5 Preservation Package (M-B5-1 evidence · contract amendments ·
generated artefacts · verification reports · propagation records).
Filing UNCOMMITTED. No tranche transition — ECOS-F:15 remains OPEN ·
ACTIVE · UNDERSTANDING REALISATION. Source: session-log §50 (filing
record, this session).
## 51. WS-B-5 COMMISSION ADDENDUM-01 FILED · M-B5-2 Derived Assertion Representation Complete COMMISSIONED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-ADDENDUM-01 filed verbatim** at
ECOS-F/. **M-B5-2 commissioned**: realise the DG-04 determination within
the Engram contract and runtime representation layer — Proposal ·
Candidate · Promotion Lineage representable, replayable and attributable
**without new record classes**; preserve Proposal ≠ Candidate ≠
Assertion and the No-New-Record-Class constraint. Mandatory
deliverables: WS-B-5-M2-D1 Derived Assertion Candidate Model · M2-D2
Candidate Persistence Model · M2-D3 Candidate Lineage Model · M2-D4
Promotion Linkage Model · M2-D5 Replay Representation Verification ·
M2-D6 Derived Assertion Audit Report. Implementation checklist: candidate
represented · attributable · replayable · addressable-by-containment;
lineage (Understanding Event · Engram · Evidence · Confidence);
promotion (request link · decision link · assertion link · governance
lineage); replay (candidate · candidate lineage · promotion trace).
Provenance requirements — every candidate shall answer: What produced
me? What evidence supported me? Which Event generated me? Which Engram
contains me? What confidence accompanied me? — without external
reconstruction. Acceptance tests RAT-B5-2-1..8 (lineage complete ·
attributable · Event → Candidate trace · Candidate → Engram trace ·
Candidate → Promotion trace · replay preserves candidate structure ·
candidate never becomes Assertion without governance · no identity-class
expansion). Dark paths RAT-B5-2D-1..3 (missing event lineage → typed
refusal · missing confidence lineage → disclosed and recoverable ·
broken promotion linkage → replay incomplete). Failure tests
RAT-B5-2F-1..3 (candidate fabrication refused · promotion without
candidate refused · assertion without governance refused). Acceptance
gate: all deliverables complete · all tests pass · lineage complete ·
promotion linkage complete · candidate representation replayable and
auditable without external state. Filing UNCOMMITTED. No tranche
transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING
REALISATION. Next authorised activity: **M-B5-2 EXECUTION**. Source:
session-log §51 (filing record, this session).

## 52. WS-B-5 M-B5-2 Derived Assertion Representation Complete EXECUTED · receipt COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **M-B5-2 EXECUTED** (WS-B-5-D3; ADDENDUM-01; DG-04
realisation). Register change: `lattice/contracts/families/fa-knowledge.yaml`
FA-ENGRAM gains `Derived Assertions` (Sequence/StructuredRecord, zero-or-more,
required) inserted after Source Lineage, before Provenance; value_rule declares
the DP-DA-E=A candidate shape — Content (required) · Status class (required) ·
Producer Confidence Recommendation (optional; disclosed absence lawful,
DP-DA-G) · Lineage mapping (source Understanding Event required · Produced By
producer attribution required · Evidence References optional reference list).
New invariants **INV-7** (a candidate never becomes an Assertion except through
governed promotion into a standard FA-ASSERTION record — no new record class;
DP-DA-B=A · DP-DA-C=A) and **INV-8** (promotion never mutates the engram or its
contained candidate copies — DP-DA-D=A; contained copy remains; engram-side
promotion record accrues only via a new Event); derivation_source cites
ADDENDUM-01 WS-B-5-D3. Generated layer and all 15 fa-engram fixtures
regenerated mechanically via registergen; no hand-edited fixture; no new
identity classes; no new governance surfaces; `internal/addressing` untouched.

Implementation: `internal/operator/craft.go` — `engramObject` and
`CreateRequest` gain `DerivedAssertions []map[string]any` (operator-supplied at
construction; runtime never fabricates, repairs, defaults or infers candidate
content, PI-1); `craftObject` populates with `nonNilStages` (present-but-empty
at admission); `validateDerivedAssertions()` enforces the declared shape with
typed ET-1 refusals disclosing the failing requirement (non-mapping entry ·
missing Content · missing Status · malformed present-but-empty recommendation ·
missing/non-mapping Lineage · missing source Understanding Event RAT-B5-2D-1 ·
missing producer attribution · malformed evidence references), whitespace-only
values treated as absent (M-B2-3-F3 posture); wired into `craftObject`, shared
by CraftCreate and CraftSuccessor — validation holds across create and
successor paths.

Acceptance estate: `internal/operator/derivedassertion_test.go` —
TestMB52CandidateEncapsulation (RAT-B5-2-1/-2/-3/-4/-6: fully-formed candidate
persists DeepEqual-verbatim through Persist → Retrieve → re-Retrieve; source
event resolvable from recorded session state; producer attribution carried;
containment answers which-Engram-contains-me, DP-DA-B) ·
TestMB52ConfidenceAbsenceDisclosed (RAT-B5-2D-2: absent recommendation
disclosed by the key's literal absence, never fabricated) ·
TestMB52EmptyCandidateCarriagePresentButEmpty (present-but-empty rendering at
admission) · TestMB52DarkMissingEventLineage (RAT-B5-2D-1: typed ET-1 refusal,
nothing persisted) · TestMB52FailureFabricationRefusals + NonMappingCandidate
(RAT-B5-2F-1: 11 fabrication-by-incompleteness cases, all typed refusals
disclosing the failing requirement, nothing persisted).
`internal/behaviour/derivedassertion_test.go` — TestMB52PromotionWithoutCandidate
Refused (RAT-B5-2F-2: PROMOTE against a FA-ENGRAM container refused
BEHAVIOUR-GATE-ACTION fail-closed; contained candidates are not addressable
promotion subjects) · TestMB52CandidateNeverSelfPromotes (RAT-B5-2F-3 +
RAT-B5-2-7: synthesis actor promotion refused FS-PROMOTION-AUTHORITY, no
LADDER-PROMOTION proposal emitted) · TestMB52NoIdentityClassExpansion
(RAT-B5-2-8 absence-proof: document declaring type FA-DERIVED-ASSERTION refused
at admission — layer-1 discloses "unknown contract class"; gate ordering places
layer-1 conformance before the known-class gate).

Gates: go build · gofmt clean on edited files · go vet ./internal/... ·
go test -race (operator · behaviour) · go test ./... 38 PACKAGES GREEN ·
registergen -verify PASS empty-diff. Register drift disclosure: INV-7/INV-8
raise the semantic-corpus invariant count 319 → 321 and DOCTRINE-BOUND
classification 269 → 271; pinned corpus-continuity expectations updated to the
new mechanical truth (behaviour/integration_test.go · semantic/engine_test.go)
— the only test-side drift.

Milestone receipt filed at
`lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-5-M-B5-2-derived-assertion-verification.md`
— COMPLETE · REVIEW-READY, recommendation PASS. Disclosures for disposition:
(1) candidate sub-structure enforced at craft, not by layer-1 register
validation — the register types the sequence as opaque structured carriage;
the runtime refuses structurally incomplete candidates at their entry point.
(2) fabrication attempt = structurally incomplete candidate (cannot answer the
declared provenance questions); no content-truth evaluation performed.
(3) **M-B5-2 pins the promotion BOUNDARY, not the promotion executor** — the
candidate → assertion promotion machinery is WS-E scope (DP-DA-B/C/D); this
milestone pins gate refusals, producer authority refusals and the INV-7/INV-8
constraints the executor must honour. (4) recommendation absence is disclosed
absence; the DP-DA-G flagged sub-choice stands open, untouched. (5) "which
Engram contains me" answered by containment, not a minted candidate identity.
Carried finding F-MB25-A remains disclosed, pinned
(TestMB25CraftDefaultProvenanceDisclosure), routed to M-B5-5 — untouched.
Filing + execution UNCOMMITTED (rides the next WS-B-5 preservation grant).
No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING
REALISATION. Next authorised activity: **AUTHORITY-ECOS-F-15-WS-B-5-M-B5-2-DISPOSITION-01**
(Authority disposition), then M-B5-3 Understanding Confidence Completion.
Source: session-log §52 (execution record, this session).

## 53. WS-B-5 M-B5-2 DISPOSITION FILED · PASS · M-B5-2 COMPLETE · ACCEPTED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-5-M-B5-2-DISPOSITION-01
filed verbatim** at `ECOS-F/`. Disposition **PASS**; **M-B5-2 COMPLETE ·
ACCEPTED**. Deliverable dispositions: WS-B-5-D3 Derived Assertion Candidate
Representation PASS (Proposal ≠ Candidate ≠ Assertion preserved; DG-04
aligned) · Candidate Persistence Model PASS (persisted · replayable ·
contained; no new record class) · Candidate Lineage Model PASS
(Understanding Event Lineage · Producer Attribution · Evidence Lineage as
mandatory components) · Promotion Linkage Model PASS (promotion linkage
established without promotion execution; Candidate / Governed Assertion
boundary preserved). Acceptance tests: RAT-B5-2-1 Candidate Lineage Complete
PASS · RAT-B5-2-2 Candidate Attributable PASS · RAT-B5-2-3 Event → Candidate
Trace PASS · RAT-B5-2-4 Candidate → Engram Trace PASS (containment model
verified) · RAT-B5-2-6 Replay Preservation PASS (no mutation) · RAT-B5-2-7
Candidate Never Self-Promotes PASS (Governance Required accepted as the only
path to assertion standing) · RAT-B5-2-8 No New Identity Class PASS
(absence-proof accepted — no FA-DERIVED-ASSERTION class exists, none
authorised). Dark paths: RAT-B5-2D-1 PASS (typed refusal correct) ·
RAT-B5-2D-2 PASS (disclosed absence accepted). Failure tests: RAT-B5-2F-1
PASS · RAT-B5-2F-2 PASS (boundary preserved) · RAT-B5-2F-3 PASS (governance
requirement preserved). Findings: M-B5-2-F1 Layer-1 vs Runtime Validation
Split ACCEPTED (Layer-1 = structural carriage · Runtime = candidate
integrity — implementation choice, not doctrinal divergence; split shall
remain visible and documented) · M-B5-2-F2 Candidate Fabrication
Interpretation ACCEPTED (Structural Incompleteness = Fabrication Attempt for
milestone purposes; no semantic evaluation introduced) · M-B5-2-F3 Promotion
Boundary ACCEPTED (Promotion Executor remains WS-E scope; WS-B-5 correctly
stops at representation and lineage). Runtime determination: Derived
Assertion Candidate Representation = OPERATIONAL; Candidate Identity =
Containment · Candidate Provenance = Operational · Candidate Replay =
Operational · Candidate Promotion Boundary = Operational. Workstream
position: M-B5-1 and M-B5-2 COMPLETE · ACCEPTED within WS-B-5 Engram
Contract Completion. Authority observation: the milestone answers "What does
Understanding produce?" with a concrete representation — Derived Assertion
Candidates that are Traceable · Replayable · Attributable · Governable
without becoming authoritative knowledge by themselves; a significant
milestone in separating Understanding and Knowledge. Carried finding F-MB25-A
CARRIED FORWARD, no change; routing remains M-B5-5 F-MB25-A Determination.
Authorisation: progression to **M-B5-3 Understanding Confidence Completion**
followed by **M-B5-4 Engram Provenance Completion**. Preservation: future
WS-B-5 Preservation Package (M-B5-1 · M-B5-2 contract changes, generated
artefacts, verification reports, replay evidence, propagation records).
Filing UNCOMMITTED. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE ·
UNDERSTANDING REALISATION. Next authorised activity: **M-B5-3 commissioning**
(Authority addendum), then M-B5-3 execution. Source: session-log §53 (filing
record, this session).

## 54. WS-B-5 PRESERVATION CHECKLIST-01 FILED · Engram Contract Completion Preservation Checklist ACTIVE (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-CHECKLIST-01
filed verbatim** at `ECOS-F/`. Status: ACTIVE CHECKLIST. Purpose: WS-B-5
modifies FA-ENGRAM · Generated Contracts · Replay Surfaces · Derived
Assertion Representation · Confidence Carriage · Provenance Carriage — one
of the highest-risk contract workstreams within F:15; the checklist ensures
Contract Integrity · Replay Integrity · Lineage Integrity · Governance
Integrity remain demonstrably intact. Nine checklist domains: **Governance**
(all milestone acts filed · all dispositions filed · all acceptance evidence
filed · all findings dispositioned or carried · F-MB25-A disposition
recorded · no unreviewed contract amendment) · **Contract** (register
amendments · regenerations · generated artefacts preserved · registergen
-verify PASS recorded · no unreconciled drift) · **Derived Assertion**
(proposal · candidate · candidate lineage · promotion linkage preserved · no
new record class · DG-04 obligations satisfied) · **Confidence**
(Understanding Confidence preserved · Event copy authoritative · Engram copy
consumptive · replay fidelity · absent confidence preserved) · **Lens &
Evidence** (lens lineage · flow types · composition modes · evidence
references · supporting artefacts) · **Provenance** (event · perspective ·
lens · provider · promotion · replay) · **Replay** (tests · reports ·
matrices preserved · no outstanding loss-of-lineage findings) ·
**Acceptance** (M-B5-1..M-B5-6 accepted). All checklist items must hold
before **WS-B-5 COMPLETE · ACCEPTED** may be preserved. Filing UNCOMMITTED.
No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING
REALISATION. Source: session-log §54 (filing record, this session).

## 55. WS-B-5 COMMISSION ADDENDUM-02 FILED · M-B5-3 Understanding Confidence Completion COMMISSIONED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-ADDENDUM-02
filed verbatim** at `ECOS-F/`. **M-B5-3 commissioned**: complete the
Understanding Confidence implementation inside the Engram contract — realise
DP-UE-D · D13 · M-B5 Confidence Carriage completely and verify
Authoritative Event Copy · Consumptive Engram Copy · Replay Fidelity ·
Lineage across all Understanding artefacts. Scope: implement and verify
Understanding Confidence · Event Confidence · Engram Confidence · Confidence
Lineage · Confidence Replay; the milestone does not evaluate, modify,
promote or govern confidence (outside scope). Deliverables M3-D1
Understanding Confidence Contract Completion · M3-D2 Engram Confidence
Representation · M3-D3 Confidence Replay Verification · M3-D4 Confidence
Lineage Matrix (minimum chain: Understanding Event → Understanding
Confidence → Engram Candidate → Promotion Boundary → Replay) · M3-D5
Confidence Audit Report. Implementation checklist: representation (present ·
absent · 0.0 distinct from absent · Event copy authoritative · Engram copy
consumptive); persistence (persists · reloads · survives replay · survives
promotion lineage); provenance (source event identifiable · source
confidence identifiable · lineage reconstructable); replay (Present remains
Present · Absent remains Absent · 0.0 remains 0.0 · no fabrication).
Acceptance tests RAT-B5-3-1..7; dark paths RAT-B5-3D-1..3 (missing
confidence → disclosed absence · broken lineage → replay incomplete ·
multiple confidence sources → conflict surfaced); failure tests
RAT-B5-3F-1..4 (fabrication refused · mutation after replay refused ·
authority leakage refused · confidence replaces governance refused).
Acceptance criteria: technical (representation · replay fidelity · lineage
complete · no register drift) · runtime (D13 · DP-UE-D honoured · Event copy
authoritative · Engram copy consumptive) · governance (**confidence never
decides · never promotes · never authorises · never governs**). Authority
intent: Confidence participates · influences · proposes · **never decides**;
the milestone succeeds when replay can answer What confidence existed? Where
did it come from? How did it reach this Engram? — without inventing
information, reconstructing state externally or violating the
authoritative/consumptive copy model established by DG-03 and D13. Filing
UNCOMMITTED. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE ·
UNDERSTANDING REALISATION. Next authorised activity: **M-B5-3 EXECUTION**.
Source: session-log §55 (filing record, this session).
## 56. WS-B-5 M-B5-3 Understanding Confidence Completion EXECUTED · receipt COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **M-B5-3 EXECUTED** (WS-B-5-M3; ADDENDUM-02; DP-UE-D
Option C · D13 DP-5=B realisation). Register change:
`lattice/contracts/families/fa-knowledge.yaml` FA-ENGRAM gains
`Understanding Confidence` (ConfidenceValue, zero-or-one, required) inserted
after Derived Assertions, before Provenance; value_rule declares the
consumptive copy posture — nil = Absent (ACM-1..6); where present the
verbatim consumptive copy of the producing Event's authoritative
Understanding Confidence; a carried "0.0" is a judgement, never absence
(ACM-4); runtime-consumed at craft — never operator-supplied, never
fabricated, never repaired (PI-1); immutable after admission; distinct from
Engram Confidence (ADR-0122 D-5 Trust Metadata sub-field) and from candidate
Producer Confidence Recommendation (DP-DA-G); no additional confidence class
introduced (DP-UE-D); no confidence evaluation, promotion or governance
surface authorised. derivation_source cites ADDENDUM-02 WS-B-5-M3. Generated
layer (`Engram.UnderstandingConfidence *string` after DerivedAssertions) and
all 15 fa-engram fixtures regenerated mechanically via registergen; no
hand-edited fixture; no new invariant — corpus invariant count remains 321
and DOCTRINE-BOUND 271 (pinned expectations unchanged, re-run green).

Implementation: `internal/operator/session.go` —
`engramUnderstandingConfidence(eventID)` resolves the producing event
document beside `engramLensChain` (Event copy authoritative; Engram copy
consumptive; absent event or absent carriage yields nil disclosed absence,
never fabricated; store errors propagate); wired into `Session.Create` and
`Session.Update` exactly like the lens-chain block — the copy is
runtime-consumed, never operator-supplied (M-B5-1 lens-chain posture
mirrored). `internal/operator/craft.go` — `CreateRequest.Understanding
Confidence *string` (runtime-supplied doc comment; no operator surface to
fabricate) · `engramObject.UnderstandingConfidence *string` ("Understanding
Confidence") · `craftObject` populates verbatim (nil renders present-but-null
disclosed absence; zero-or-one required carriage).

Acceptance tests (operator): TestMB53ConsumptiveCopy (RAT-B5-3-1/-4/-5 ·
RAT-B5-3F-1 fabrication-independence: Confidence "0.5" requested against
event-authoritative "0.86" — the copy is the event value and Engram
Confidence stays "0.5"; the two confidences never conflate) ·
TestMB53AbsentAndZero (RAT-B5-3-2/-3 · RAT-B5-3D-1: present-key/null
disclosed absence; "0.0" copied verbatim — states distinguishable, ACM-4) ·
TestMB53ReplayFidelity (RAT-B5-3-6 · RAT-B5-3F-2: DeepEqual stability across
retrievals; fresh craft against the same event re-consumes the identical
copy; the historical record is unmutated — FA-ENGRAM declares no Supersedes
binding (UPS-9), so re-consumption is pinned via fresh craft) ·
TestMB53LineageReconstructable (RAT-B5-3-7: source identifiable from
persisted records alone via the Understanding Event reference +
ConfidenceOf) · TestMB53DarkDanglingEvent (RAT-B5-3D-2 groundwork; FF-4
present-null disclosed absence) · TestMB53DarkSingleSource (RAT-B5-3D-3
groundwork; single-source propagation by construction; divergent-state
conflict surfacing remains WS-D replay interpretation). Behaviour:
TestMB53ConfidenceNeverDecides (RAT-B5-3F-3/-4 absence-proof: FA-ASSERTION
docs identical except Canonical Confidence "0.10" vs "0.98" produce
identical PROMOTE outcomes — the ladder reads Fact Status and promotion
authority (ADR-0117 · ADR-0118 D-4) and contains no confidence rule;
confidence never decides · promotes · authorises · governs).

`completedAttributedEvent` helper extended with optional pre-completion
modifiers (confidence carriage is guardMutable-refused post-completion).
Confidence Lineage Matrix (WS-B-5-M3-D4) and Confidence Audit Report
(WS-B-5-M3-D5) embedded in the receipt. Disclosures: consumptive copy
runtime-consumed not operator-supplied · the Confidence request param
affects only Engram Confidence, never the consumptive copy · "0.0 ≠ absent"
pinned end-to-end · RAT-B5-3D-3 and the full RAT-B5-3D-2 refusal surfaces
are WS-D replay-interpretation groundwork (disclosed, consistent with the
M-B5-1 RAT-B5-D3 groundwork posture) · register field placement after
Derived Assertions (adjacency to the other DP-UE-D consumptive copies) ·
F-MB25-A untouched (routed M-B5-5) · M-B5-4 / M-B5-6 / M-B5-7 untouched ·
`internal/addressing` untouched · tombstone carriage present-but-null via
regeneration (M-B2-2-F1 exemption untouched).

Gates: go build ./... PASS · gofmt (edited files) CLEAN · go vet
./internal/... PASS · go test ./internal/operator/ -race PASS · go test
./internal/behaviour/ -race PASS · go test ./... (38 packages) PASS ·
registergen -verify PASS (empty diff). Receipt filed at
`tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-5-M-B5-3-confidence-verification.md`
— **M-B5-3 COMPLETE · REVIEW-READY**, submitted for
AUTHORITY-ECOS-F-15-WS-B-5-M-B5-3-DISPOSITION-01. Execution UNCOMMITTED
(rides the next WS-B-5 preservation grant). No tranche transition — ECOS-F:15
remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity:
**M-B5-3 DISPOSITION**. Source: session-log §56 (execution record, this session).
## 57. WS-B-5 M-B5-3 DISPOSITION FILED · PASS · M-B5-3 COMPLETE · ACCEPTED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-5-M-B5-3-DISPOSITION-01
filed verbatim** at `ECOS-F/`. Disposition **PASS**; **M-B5-3 COMPLETE ·
ACCEPTED**. Deliverable dispositions: WS-B-5-M3-D1 Understanding Confidence
Contract Completion PASS (consistent with DG-03 · DP-UE-D · D13 · ACM-1..6;
no new confidence class) · M3-D2 Engram Confidence Representation PASS
(Understanding Confidence ≠ Engram Confidence ≠ Producer Confidence
Recommendation preserved as three distinct concepts) · M3-D3 Confidence
Replay Verification PASS (Present · Absent · 0.0 states preserved without
coercion or inference) · M3-D4 Confidence Lineage Matrix PASS (mandatory
chain Understanding Event → Understanding Confidence → Engram Candidate →
Promotion Boundary → Replay traceable from persisted records) · M3-D5
Confidence Audit PASS (no fabrication · no authority leakage · no governance
leakage · no confidence mutation). Acceptance tests: RAT-B5-3-1 PASS (verbatim
carriage) · RAT-B5-3-2 PASS (explicit absence preserved) · RAT-B5-3-3 PASS
(0.0 and Absent remain distinct states, ACM-4 confirmed) · RAT-B5-3-4 PASS
(Event remains authoritative) · RAT-B5-3-5 PASS (Engram copy remains
derived) · RAT-B5-3-6 PASS (replay behaviour accepted) · RAT-B5-3-7 PASS
(source confidence reconstructable). Dark paths: RAT-B5-3D-1 PASS (disclosed
absence accepted) · RAT-B5-3D-2 PASS (groundwork accepted) · RAT-B5-3D-3
PASS (single-source posture accepted). Failure tests: RAT-B5-3F-1..4 PASS
(no fabrication · no mutation · no authority leakage · no governance
substitution). Findings: M-B5-3-F1 Consumptive Copy Model ACCEPTED
(runtime-consumed, non-operator-supplied; only the producing Event may
supply the authoritative value) · M-B5-3-F2 Confidence Distinction ACCEPTED
(Understanding Confidence / Engram Confidence / Producer Confidence
Recommendation separation to remain explicit in future work) · M-B5-3-F3
WS-D Groundwork Postures ACCEPTED (dark-path disclosures correctly routed
to WS-D; no additional action required). Runtime determination:
Understanding Confidence = OPERATIONAL · Confidence Replay = OPERATIONAL ·
Confidence Lineage = OPERATIONAL within the Understanding Layer. Workstream
position: M-B5-1 · M-B5-2 · M-B5-3 COMPLETE · ACCEPTED within WS-B-5 Engram
Contract Completion. Authority observation: the most important outcome is
not confidence persistence but **confidence provenance** — the programme can
now answer What confidence existed? Where did it originate? How did it reach
this Engram? using persisted and replayable records alone; that completes
the confidence-carriage obligations of DG-03 · DP-UE-D · D13 · ACM-1..6.
Authority determination: Understanding Confidence = Realised · Confidence
Replay = Realised · Confidence Lineage = Realised for the Engram contract.
Authorisation: progression to **M-B5-4 Engram Provenance Completion**
followed by **M-B5-5 F-MB25-A Determination** · **M-B5-6 Contract Fidelity
Review** in the commissioned order. Preservation: future WS-B-5 Preservation
Package (M-B5-1 · M-B5-2 · M-B5-3 contracts, generated artefacts,
verification reports, confidence lineage matrices, propagation records).
Filing UNCOMMITTED. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE ·
UNDERSTANDING REALISATION. Next authorised activity: **M-B5-4 EXECUTION**
(commissioning check: M-B5-4 scope is Engram Provenance Completion per the
original commission §10 milestones; no additional addendum required —
ADDENDUM-02 covered M-B5-3 only, so await Authority instruction or commission
interpretation before execution). Source: session-log §57 (filing record,
this session).

## 58. WS-B-5 COMMISSION ADDENDUM-03 FILED (UNCOMMITTED)

**Date: 2026-12-04.**

**AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-ADDENDUM-03** filed verbatim at
`ECOS-F/AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-ADDENDUM-03.md` (single-act
transmission; parent AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-01; chain clean).
Addendum issued **before implementation begins**; commissions **M-B5-4 Engram
Provenance Completion**. Purpose: the Engram shall explain Why it exists · How
it was produced · What evidence contributed · Which interpretation path
existed · What governance occurred — without consulting external state.
Scope: implement and verify Event Lineage · Perspective Lineage · Lens
Lineage · Provider Lineage · Promotion Provenance · Signal Provenance
Carriage · Confidence Lineage; posture **verify · trace · prove · do not
duplicate** — existing governed carriage from M-B5-1 · M-B5-2 · M-B5-3 ·
WS-B-2 shall be verified against the mandatory chain, not re-implemented.
Exclusions: no promotion execution (WS-E) · no replay interpretation or
conflict surfacing (WS-D) · no new record classes · no new attribution
classes · no new governance surfaces. Deliverables **M4-D1 Engram Provenance
Contract · M4-D2 Perspective Lineage Verification · M4-D3 Lens Lineage
Verification · M4-D4 Provider Lineage Verification · M4-D5 Promotion
Provenance Verification · M4-D6 Engram Provenance Matrix · M4-D7 Engram
Provenance Audit Report**. Provenance Trace Matrix mandatory chain (every hop
reconstructable): Understanding Event → Perspective → Lens Chain → Signals →
Derived Assertion Candidates → Understanding Confidence → Engram Candidate →
Promotion Boundary → Replay. Core invariants **PI-E1 No Provenance
Fabrication · PI-E2 No Provenance Loss · PI-E3 No Provenance Rewrite · PI-E4
No Promotion Without Provenance · PI-E5 Replay Uses Provenance Not
Reconstruction · PI-E6 Governance Provenance Preserved**. Acceptance tests:
Golden RAT-B5-4-1..5 (Event→Engram · Event→Candidate→Engram ·
Perspective→Event→Engram · Lens Chain→Event→Engram · Promotion→Engram→Replay);
Dark RAT-B5-4D-1..5 (Missing Perspective · Missing Lens Lineage · Missing
Event Lineage · Broken Promotion Chain · Missing Signal Provenance); Failure
RAT-B5-4F-1..5 (Fabricated · Conflicting · Mutated Provenance · Provider
Authority Leakage · Governance Provenance Loss). **Acceptance question**
(recorded verbatim): Can an Engram explain — Why it exists? How it was
produced? What evidence contributed? Which interpretation path existed? What
governance occurred? — without consulting external state? If the answer is
Yes then M-B5-4 passes. Acceptance gate: all deliverables complete · chain
reconstructable at every hop · all golden/dark/failure paths pass · all
invariants PI-E1..E6 hold simultaneously. Authority intent: every Engram
shall stand alone as an auditable historical record; M-B5-4 completes the
provenance carriage obligations of the Engram contract and establishes the
full provenance chain required by M-B5-6 Contract Fidelity Review. Propagation:
active-tranche dated entry, tranche-map `:15-ws-b-5-mb54-addendum`, INDEX
refresh-221, this entry. Filing UNCOMMITTED (rides the next WS-B-5
preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE
· UNDERSTANDING REALISATION. Next authorised activity: **M-B5-4 EXECUTION**
against ADDENDUM-03. Source: session-log §58 (filing record, this session).

## 59. WS-B-5 M-B5-4 EXECUTED (UNCOMMITTED)

**Date: 2026-12-04.**

**M-B5-4 Engram Provenance Completion EXECUTED** against
**AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-ADDENDUM-03** (filed verbatim this
session, §58). Posture **verify · trace · prove · do not duplicate** — a
verification milestone: no register change, no contract change, no new
record/attribution/governance class; `registergen -verify` PASS empty-diff;
corpus invariants remain 321 / DOCTRINE-BOUND 271 (pinned expectations
re-run green). Deliverables: **M4-D1 Engram Provenance Contract** satisfied
by verification of the existing contract surface (event lineage WS-B-4
M-B4-6 · lens chain/evidence M-B5-1 · candidates/promotion linkage M-B5-2 ·
confidence M-B5-3 · attribution/provider WS-B-2) — verified, not extended ·
**M4-D2 Perspective Lineage Verification · M4-D3 Lens Lineage Verification ·
M4-D4 Provider Lineage Verification · M4-D5 Promotion Provenance
Verification** · **M4-D6 Engram Provenance Matrix** (mandatory chain
Event → Perspective → Lens Chain → Signals → Derived Assertion Candidates →
Understanding Confidence → Engram Candidate → Promotion Boundary → Replay —
every hop reconstructable from persisted records alone, hop-by-hop evidence
mapping embedded in the receipt) · **M4-D7 Engram Provenance Audit Report**
(embedded; PI-E1..PI-E6 invariant audit + dark/failure path audit).
Verification estate: `lattice/internal/operator/engramlineage_test.go`
(TestMB54GoldenFullChain RAT-B5-4-1..-4 · TestMB54DarkMissingPerspective
RAT-B5-4D-1 · TestMB54DarkMissingLensLineage RAT-B5-4D-2 ·
TestMB54DarkMissingEventLineage RAT-B5-4D-3 ·
TestMB54DarkMissingSignalProvenance RAT-B5-4D-5 ·
TestMB54FailureFabricatedProvenance RAT-B5-4F-1 ·
TestMB54FailureConflictingProvenance RAT-B5-4F-2 groundwork ·
TestMB54FailureMutatedProvenance RAT-B5-4F-3 ·
TestMB54FailureProviderAuthorityLeakage RAT-B5-4F-4 ·
TestMB54FailureGovernanceProvenanceLoss RAT-B5-4F-5) and
`lattice/internal/behaviour/engramlineage_test.go`
(TestMB54DarkBrokenPromotionChain RAT-B5-4D-4). Key results: fabricated
Lens Chain/Understanding Confidence injected via craft request is
neutralised at the session boundary — event-authoritative values persisted
(RAT-B5-4F-1; PI-E1); second craft never rewrites the historical record
(RAT-B5-4F-3; PI-E3); fresh craft re-consumes from the event, never from
the prior engram (PI-E5); provider identity appears **exactly once** in the
persisted record — Provenance mapping only, absent from Attribution and
Authority (RAT-B5-4F-4; DP-ID-C absence-proof); governance attribution plus
provider/determinism provenance complete and DeepEqual-stable across
retrievals (RAT-B5-4F-5; PI-E6); PROMOTE against the candidate container
fails closed with no LADDER-PROMOTION proposal (RAT-B5-4D-4; PI-E4).
Disclosed postures (receipt): **D1** Signal provenance is EVENT-SIDE
carriage (DP-UE-C=A) — the Signals hop reconstructs through the engram's
event reference; no engram-side signal surface added · **D2** Promotion
Boundary hop is linkage not execution (WS-E; M-B2-5 promotion estate
verified, not duplicated) · **D3** cross-chain conflict surfacing remains
WS-D (RAT-B5-4F-2 pinned as single-source groundwork) · **D4** F-MB25-A
placeholder posture unchanged — disclosed default fa-perspective-000
re-asserted under RAT-B5-4D-1, determination routed to **M-B5-5** · **D5**
provider provenance exactly-once, determinism distinct and provenance-only.
**Acceptance question answered YES**: the Engram explains Why it exists ·
How it was produced · What evidence contributed · Which interpretation path
existed · What governance occurred — from persisted records alone, without
consulting external state (demonstrated by TestMB54GoldenFullChain).
Receipt filed at
`lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-5-M-B5-4-engram-provenance-verification.md`
(**COMPLETE · REVIEW-READY**; recommendation PASS). Gates: `gofmt` edited
files clean · `go vet` clean · `go test -race` (operator · behaviour) PASS ·
`go test ./...` 38 packages ALL GREEN · `registergen -verify` PASS
empty-diff. Propagation: active-tranche dated entry, tranche-map
`:15-ws-b-5-mb54-receipt`, INDEX refresh-222, this entry. Filing + execution
UNCOMMITTED (rides the next WS-B-5 preservation grant). No tranche
transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION.
Next authorised activity: **M-B5-4 Authority disposition** → M-B5-5 F-MB25-A
Determination. Source: session-log §59 (execution record, this session).

## 60. FOUNDATION VALIDATION COMMISSION FILED (UNCOMMITTED)

**Date: 2026-12-04.**

**AUTHORITY-ECOS-F-15-FOUNDATION-VALIDATION-COMMISSION-01** filed verbatim at
`ECOS-F/AUTHORITY-ECOS-F-15-FOUNDATION-VALIDATION-COMMISSION-01.md`
(single-act transmission; chain clean). **Understanding Foundation
Verification Sweep** commissioned — a **Foundation Alignment Verification**,
not a tranche review and not a closure review, answering: *Did we implement
what we determined?* Foundation layer in scope: DG-01..DG-10 · WS-B-1 ·
WS-B-2 · WS-B-4 · completed WS-B-5 milestones — reviewed against Authority
Determinations · Contracts · Generated Artefacts · Runtime Behaviour ·
Acceptance Tests. Non-goals: no re-opening of closed DG determinations, D13
confidence doctrine or DG-10 runtime doctrine; no new semantics; no changed
acceptance criteria — verification, not redesign. Verification questions
**FV-1..FV-8**; categories **A Contract Verification · B Identity &
Attribution Verification (M-B2-1..5) · C Understanding Event Verification
(M-B4-1..6) · D Replay Verification (RO-1..RO-5) · E Confidence Verification
(DG-01 · WS-B-1 · M-B5-3)**; each category verified through **Golden · Dark ·
Failure · Integration** suites. Deliverables **FV-D1 Contract Alignment
Matrix · FV-D2 Identity & Attribution Verification Report · FV-D3
Understanding Event Verification Report · FV-D4 Replay Verification Report ·
FV-D5 Confidence Verification Report · FV-D6 Golden Test Matrix · FV-D7 Dark
Test Matrix · FV-D8 Failure Test Matrix · FV-D9 Integration Test Matrix ·
FV-D10 Foundation Validation Summary**. Findings register: every finding
classified exactly one of **IMPLEMENTATION DEFECT · CONTRACT DEFECT ·
GENERATION DEFECT · SEMANTIC DRIFT · DOCUMENTATION DRIFT · DISCLOSED
ACCEPTABLE DIFFERENCE** — no ambiguous classification. Acceptance criteria
**AC-FV-1..AC-FV-10** (all DG dispositions trace to executable evidence ·
critical replay paths pass · no anonymous execution paths · no provenance
fabrication · no confidence fabrication · no placeholder execution path · no
unreviewed contract divergence · Understanding Event replayable and
attributable · identity/attribution/replay/confidence mutually consistent ·
foundation suitable for accelerated WS-C and WS-D work). Authority intent:
determine whether the foundations are Correct · Aligned · Traceable ·
Auditable · Replayable before substantial Perspective Execution and
Understanding Generation work proceeds — discover defects now while they
remain foundation issues. Propagation: active-tranche dated entry,
tranche-map `:15-foundation-validation-commission`, INDEX refresh-223, this
entry. Filing UNCOMMITTED (rides the next WS-B-5 preservation grant). No
tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING
REALISATION. Next authorised activity: **FOUNDATION VALIDATION EXECUTION**
(sweep against the lattice implementation estate, deliverables FV-D1..D10,
findings register, receipt) → Authority disposition. Source: session-log §60
(filing record, this session).

## 61. FOUNDATION VALIDATION EXECUTED (UNCOMMITTED)

**Date: 2026-12-04.**

**AUTHORITY-ECOS-F-15-FOUNDATION-VALIDATION-COMMISSION-01 EXECUTED** — the
Understanding Foundation Verification Sweep ("Did we implement what we
determined?") is COMPLETE · REVIEW-READY. Posture: verification, not redesign —
nothing implemented, no contract amended, no semantics introduced, no
acceptance criteria changed, no new tests written (none required: every
verification question was already covered by a governed, test-pinned estate).

Fresh gate evidence (this session): `gofmt -l internal` only the two
pre-existing flags (latticecontracts_gen.go, harness.go) · `go vet
./internal/...` clean · `go test ./...` ALL GREEN (38 packages + tests) ·
`go test -race` operator + behaviour ok · `registergen -verify` PASS empty-diff
· corpus invariants pinned 321 / DOCTRINE-BOUND 271 (stable across WS-B-2..5)
· FA-UNDERSTANDING-EVENT field count pinned 21.

Deliverables filed at
`lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`:
**FV-D1 Contract Alignment Matrix** (Category A: contract → generated types →
validator → runtime aligned; engramObject mirror; no FA-ENGRAM Supersedes
binding, UPS-9) · **FV-D2 Identity & Attribution Verification** (M-B2-1..5
estates green; identity stable; attribution complete; provider-leakage
absence-proof; no anonymous paths) · **FV-D3 Understanding Event Verification**
(M-B4-1..6 estates green; placeholder retired via cutover sweep; signal +
confidence carriage valid) · **FV-D4 Replay Verification** (closed RO-1..RO-5
vocabulary; ReplayLoad/ReplayProvenanceOf use recorded provenance only; no
replay fabrication or mutation; provider parity) · **FV-D5 Confidence
Verification** (0.0 ≠ Absent per ACM-4; Event copy authoritative; Engram copy
consumptive; confidence never decides — absence-proof) · **FV-D6 Golden /
FV-D7 Dark / FV-D8 Failure / FV-D9 Integration Test Matrices** (34/22/30/24
rows respectively, all PASS) · **FV-D10 Foundation Validation Summary** (FV-1..8
all YES; AC-FV-1..10 all SATISFIED) · execution receipt
**WS-FV-foundation-validation-verification.md**.

Findings register: **no** IMPLEMENTATION DEFECT · CONTRACT DEFECT · GENERATION
DEFECT · SEMANTIC DRIFT identified; no new DOCUMENTATION DRIFT. Eight
registered items, all **DISCLOSED ACCEPTABLE DIFFERENCE** (previously
dispositioned, still test-pinned): F-MB25-A craft defaults → M-B5-5 · FF-4
dangling posture → M-B5-6 · tombstone craft attribution exemption → future
governance attribution (optional) · Layer-1/runtime validation split →
documented · event-side signal carriage (DP-UE-C=A) → WS-D if ever needed ·
confidence-blind ladder (doctrine-aligned, no routing) · promotion executor →
WS-E · replay interpretation → WS-D (Commission NG-10).

Recommendation to the Authority: **PASS** — the foundation is Correct ·
Aligned · Traceable · Auditable · Replayable, and suitable for accelerated
WS-C and WS-D work under AC-FV-10. Boundaries observed: no re-opening of closed
DG determinations, D13 or DG-10; no pre-emption of pending WS-B-5
determinations (M-B5-4 disposition and M-B5-5/-6/-7 remain with the Authority);
sweep routes, does not resolve. Execution UNCOMMITTED (rides the next WS-B-5
preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE ·
UNDERSTANDING REALISATION. Next authorised activity: **FOUNDATION VALIDATION
DISPOSITION** → M-B5-5 F-MB25-A Determination. Source: session-log §60
(commission filing record) and the lattice verification estate.

## 62. M-B5-3 DISPOSITION (RE-ISSUED) + FOUNDATION VALIDATION DISPOSITION FILED (UNCOMMITTED)

**Date: 2026-12-04.**

Two Authority acts filed verbatim at `ECOS-F/` (single-act transmissions; chain
clean):

1. **AUTHORITY-ECOS-F-15-WS-B-5-M-B5-3-DISPOSITION-01 — RE-ISSUED.** The Authority
   re-transmitted the M-B5-3 disposition under the same Act ID with amendments;
   the filed text was updated verbatim to the latest issuance. Disposition
   unchanged: **PASS — M-B5-3 COMPLETE · ACCEPTED**. Amendments accepted into
   the record: (a) §2 D1 confirms alignment now also with **DG-10** (alongside
   DG-03 · DP-UE-D · D13); (b) §2 D2 **adopts the three-way confidence
   distinction (Understanding Confidence ≠ Engram Confidence ≠ Producer
   Confidence Recommendation) as a permanent Engram contract requirement**;
   (c) §4 F2 elevates the separation to **foundational** — future work shall
   not collapse the three concepts; (d) §4 F3 reworded as **WS-D Groundwork
   Items** (replay interpretation and confidence-conflict surfaces remain
   routed to WS-D; no action within WS-B-5). No runtime or register impact:
   the re-issue adopts postures already implemented and test-pinned
   (TestMB53* estates, FV-D5); no implementation change is authorised or
   required.

2. **AUTHORITY-ECOS-F-15-FOUNDATION-VALIDATION-DISPOSITION-01 — FILED.** The
   Authority **accepts the Foundation Validation execution in full — PASS**.
   FV-1 YES · FV-2 NO DRIFT DETECTED · FV-3 ALIGNED · FV-4..FV-8 VERIFIED.
   AC-FV-1..10 accepted as **SATISFIED** (particular note: AC-FV-3 no
   anonymous paths · AC-FV-4 no provenance fabrication · AC-FV-5 no confidence
   fabrication · AC-FV-8 Event replayable+attributable · AC-FV-10 accelerated
   WS-C/WS-D readiness — all explicitly evidenced). Findings register
   accepted: zero defects of any class; the eight disclosed items are
   **explicitly retained** as DISCLOSED ACCEPTABLE DIFFERENCE with fixed
   routes — **FD-1** F-MB25-A → M-B5-5 · **FD-2** FF-4 → M-B5-6 · **FD-3**
   tombstone attribution exemption → future governance review · **FD-4**
   Layer-1/runtime split → retained and documented · **FD-5** signals
   event-side only → WS-D if expansion ever required · **FD-6**
   confidence-blind ladder → doctrine-aligned · **FD-7** promotion executor →
   WS-E · **FD-8** replay interpretation → WS-D. Formal determination:
   **Identity · Attribution · Replay · Confidence · Understanding Event ·
   Provenance = VALIDATED** across the F:15 foundation estate; **F:15
   Foundation Layer = VALIDATED** (distinct from implemented · accepted ·
   preserved). Programme may move from **Foundation Establishment** to
   **Understanding Behaviour Realisation**; accelerated **WS-C
   (Perspective Execution)** and **WS-D (Understanding Generation)** work
   authorised without another foundation review.

Position note recorded: the disposition's §7 authorises "continuation of
WS-B-5 M-B5-4..M-B5-7" — M-B5-4 is already EXECUTED · COMPLETE · REVIEW-READY
(session-log §59) and remains **awaiting its own Authority disposition**;
M-B5-5/-6/-7 follow in the commissioned order. Filing UNCOMMITTED (rides the
next WS-B-5 preservation grant). No tranche transition — ECOS-F:15 remains
OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity:
**M-B5-4 Authority disposition** → M-B5-5 F-MB25-A Determination (FD-1). Source:
session-log §61 (execution record, this session).

## 63. M-B5-4 DISPOSITION FILED + WS-B-5 ADDENDUM (M-B5-5 F-MB25-A DETERMINATION) FILED (UNCOMMITTED)

**Date: 2026-12-04.**

Two Authority acts filed verbatim at `ECOS-F/` (single-act transmissions; chain
clean):

1. **AUTHORITY-ECOS-F-15-WS-B-5-M-B5-4-DISPOSITION-01 — FILED.** **PASS — M-B5-4
   Engram Provenance Completion · COMPLETE · ACCEPTED.** Deliverables PASS:
   Engram Provenance Completion (Event · Perspective · Lens · Provider ·
   Governance Lineage) · Provenance Reconstructability (full chain
   Event → Perspective → Lens Chain → Signals → Derived Assertion Candidates →
   Understanding Confidence → Engram Candidate → Promotion Boundary → Replay
   reconstructable from persisted records alone) · Lineage Integrity (no loss,
   rewrite, fabrication or silent reconciliation identified). RAT-B5-4-1..-8
   all PASS; dark paths (missing perspective/lens/event lineage, missing
   signal provenance) PASS; failure paths (fabricated/conflicting/mutated
   provenance, provider authority leakage, governance provenance loss) PASS.
   Findings accepted: M-B5-4-F1 the Engram can explain why it exists · how it
   was produced · what evidence existed · which interpretation path occurred ·
   what governance occurred, from persisted artefacts; M-B5-4-F2 replay no
   longer depends on external provenance reconstruction. Runtime determination:
   Event · Perspective · Lens · Signal · Provider · Promotion · Replay
   Provenance all OPERATIONAL. **Engram Provenance = Realised**; the Engram is
   now a Replayable · Attributable · Explainable · Auditable Understanding
   Record. WS-B-5 position: M-B5-1..M-B5-4 all COMPLETE · ACCEPTED.

2. **WS-B-5 COMMISSION ADDENDUM (M-B5-5 F-MB25-A Determination) — FILED.**
   ⚠️ **Numbering collision disclosed:** the transmitted header read
   "ADDENDUM-03", but **ADDENDUM-03 already exists in the chain as the M-B5-4
   commission** (EXECUTED session-log §59, now DISPOSITIONED PASS per act 1
   above). To avoid two distinct active commissions sharing one Act ID, the
   addendum is filed verbatim as **ADDENDUM-04** (next sequential number);
   flagged to the Authority for confirmation or correction. Content:
   M-B5-5 exists to disposition **F-MB25-A Craft Default Provenance** — the
   last explicitly carried provenance finding in the WS-B foundation estate —
   by determining whether provenance defaults remain lawful or provenance must
   become entirely explicit. Scope: fa-perspective-000 · fa-assertion-000 ·
   default lineage values · default provenance values · craft-generated
   provenance. Mandatory questions DA-25-1..5 (architectural justification ·
   PI-1 violation · provenance-or-placeholder · remain/remove/govern/limit ·
   migration implications). Deliverables **M5-D1 Craft Default Provenance
   Survey · M5-D2 Provenance Default Usage Matrix · M5-D3 PI-1 Impact
   Assessment · M5-D4 Migration Impact Assessment · M5-D5 Authority
   Determination Proposal**. Acceptance **AC-25-1..6** (all defaults located ·
   classified · replay impacts understood · migration impacts understood · no
   hidden default paths · Authority can adopt/amend/remove without ambiguity).
   Authority intent: provenance defaults become an explicit programme decision
   rather than a long-term inherited behaviour. No silent behavioural change is
   authorised (WS-B-5 commission §5).

Next authorised activity: **M-B5-5 EXECUTION** (F-MB25-A evidence package:
survey, usage matrix, PI-1 impact, migration impact, determination proposal)
→ Authority determination. Filing UNCOMMITTED (rides the next WS-B-5
preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE ·
UNDERSTANDING REALISATION. Source: session-log §62 (foundation validation
disposition).

## 64. WS-B-5 M-B5-5 EXECUTED — F-MB25-A DETERMINATION PACKAGE COMPLETE (UNCOMMITTED)

**Date: 2026-12-04.**

**M-B5-5 EXECUTED** against ADDENDUM-04 (filed this session, §63). Status:
**COMPLETE · REVIEW-READY** — the F-MB25-A determination package is delivered
for the Authority's decision. **No behavioural change, no register amendment,
no contract change, no test re-pin** — the defaults remain lawful, disclosed,
test-pinned carried behaviour until the Authority determines otherwise (no
silent behavioural change — WS-B-5 commission §5).

Evidence base (fresh investigation, this session): exhaustive repository grep
confirms the production defaults are exactly two sites —
`internal/operator/craft.go:462` (PerspectiveRef == "" → constant
fa-perspective-000 → PerspectiveContributors[0]) and `craft.go:466`
(KnowledgeRef == "" → constant fa-assertion-000 → SourceKnowledge[0]) — a
single choke point (Session.Create Engram craft; Session.Update closed by
UPS-9; CLI `--perspective`/`--knowledge` optional flags flow into it,
cmd/lattice/lifecycle.go:112-113). The DP-ID-E provenance set (Provider
Identity · Determinism Profile) is refusal-gated (craftProvenanceOf ET-1) and
cannot be defaulted by construction. Adjacent surface classified: placeholder
note maps (craft.go:489-490), empty lineage maps (craft.go:431,448), retired
identity placeholder (out of scope, M-B4-6), and non-production sample
occurrences (restart seeds, behaviourgen edit base, generated fixtures, test
corpora). Test pins: TestMB25CraftDefaultProvenanceDisclosure
(engram_provenance_test.go:199-208, pins labelled "F-MB25-A evidence");
engramlineage_test.go:305-310 (default carriage + dangling-by-design
Store.Exists == false, RAT-B5-4D-1); explicit-ref posture already proven
in-repo (engramlineage_test.go:101).

Deliverables filed at
`lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`:
**M5-D1 Craft Default Provenance Survey** (PL-1..PL-10 location inventory +
classification; no hidden default path — AC-25-5) · **M5-D2 Provenance Default
Usage Matrix** (U-1..U-5 surfaces × values × mechanisms × test pins;
migration-relevant test-estate enumeration) · **M5-D3 PI-1 Impact Assessment**
(DA-25-2: no violation as disclosed — explicit attributable governance
carve-out satisfied, residual per-act-vs-per-artefact tension identified ·
DA-25-3: placeholders, not provenance · audit ambiguity: persisted records
cannot distinguish declared from defaulted references) · **M5-D4 Migration
Impact Assessment** (options A Remain / B Refuse-And-Require / C Govern-Limit
across replay, contract, migration, audit, risk; B: zero contract change,
zero new semantics, minimal migration — no persisted estate exists, cost at
lifetime minimum) · **M5-D5 Authority Determination Proposal** (DA-25-1..5
answered; **recommendation: REMOVE the craft defaults — refuse-and-require**,
typed ET-1 on empty PerspectiveRef/KnowledgeRef, consistent with the DG-08
refusal posture and the M-B4-6 cutover precedent; implementation only after
the Authority's determination act) · receipt **WS-B-5-M-B5-5-fmb25a-determination-review.md**.

Acceptance: **AC-25-1..6 all SATISFIED** — all defaults located · classified ·
replay impacts understood (machinery unchanged; RAT-B5-4D-1 re-pin disclosed)
· migration impacts understood · no hidden default paths · the Authority can
adopt/amend/remove without ambiguity.

Recommendation to the Authority: **REMOVE (refuse-and-require)**, or, if
ergonomics are to be preserved, GOVERN/LIMIT with contract marker cost
disclosed; REMAIN assessed as leaving the only carried provenance finding
permanently unresolved. Until determined: F-MB25-A remains MINOR · DISCLOSED ·
TEST-PINNED, carried.

Execution UNCOMMITTED (rides the next WS-B-5 preservation grant). No tranche
transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next
authorised activity: **M-B5-5 Authority determination** → M-B5-6 Contract
Fidelity Review (FF-4 posture revisit) → M-B5-7 Engram Contract Acceptance.
Source: session-log §63 (M-B5-4 disposition + addendum filing record).
## 65. M-B5-5 DISPOSITION FILED — F-MB25-A RESOLVED · OPTION B REFUSE-AND-REQUIRE ADOPTED (UNCOMMITTED)

**Date: 2026-12-04.**

**AUTHORITY-ECOS-F-15-WS-B-5-M-B5-5-DISPOSITION-01 filed verbatim — PASS;
F-MB25-A RESOLVED; OPTION B (REFUSE-AND-REQUIRE) ADOPTED.** The carried
provenance finding is fully closed: the runtime shall no longer substitute
fa-perspective-000 / fa-assertion-000 — PerspectiveRef / KnowledgeRef must be
supplied explicitly; absence results in a **typed ET-1 refusal**; no third
path is authorised (DA-25-4 ADOPTED).

Authority determinations: **DA-25-1** JUSTIFICATION EXPIRED (superseded by
DG-08 Runtime Enforcement · M-B2-3 Refusal Posture · M-B4-6 Cutover
Discipline · M-B5-4 Provenance Completion) · **DA-25-2** NO CURRENT VIOLATION
(disclosed · governed · pinned · reviewed) but the residual governance-
exemption tension "shall now be removed" · **DA-25-3** PLACEHOLDER, not
provenance · **DA-25-5** NO MIGRATION REQUIRED (no persisted programme
estate). Mandatory implementation outcomes: **CA-25-1** no runtime provenance
defaults · **CA-25-2** missing PerspectiveRef refused · **CA-25-3** missing
KnowledgeRef refused · **CA-25-4** no fabricated lineage · **CA-25-5** replay
behaviour unchanged · **CA-25-6** no contract amendment required.
F-MB25-A = CLOSED; no further review required.

Authorisation: implementation of Option B under WS-B-5, completed **before
M-B5-6 Contract Fidelity Review commences**. Runtime determination: default
provenance generation no longer permitted — Explicit Provenance or Typed
Refusal only. Authority observation: the transition from Placeholder
Provenance to Explicit Provenance — every lineage-bearing reference
intentionally supplied rather than silently substituted, consistent with
DG-08 · M-B2-3 · M-B4-6 · M-B5-4. Preservation alignment: disposition to be
included in the WS-B-5 Preservation Package with M-B5-1..M-B5-5 evidence.

Filed at
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-WS-B-5-M-B5-5-DISPOSITION-01.md`.
Filing UNCOMMITTED (rides the next WS-B-5 preservation grant). No tranche
transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION.
Next authorised activity: **Option B IMPLEMENTATION** (refuse-and-require,
typed ET-1, CA-25-1..6) → verification receipt → M-B5-6 Contract Fidelity
Review. Source: session-log §64 (M-B5-5 determination package filing record).
## 66. WS-B-5 M-B5-5 OPTION B IMPLEMENTED — REFUSE-AND-REQUIRE VERIFIED (UNCOMMITTED)

**Date: 2026-12-04.**

**Option B (REFUSE-AND-REQUIRE) implemented and verified** under
AUTHORITY-ECOS-F-15-WS-B-5-M-B5-5-DISPOSITION-01 (filed §65). The runtime no
longer substitutes a lineage-bearing reference: engram craft without an
explicit PerspectiveRef / KnowledgeRef is refused **typed ET-1** with the
retired placeholder disclosed (CA-25-2/3). The two production substitution
sites (`internal/operator/craft.go` PL-1/PL-2) are removed — exhaustive grep
confirms no production substitution of fa-perspective-000 / fa-assertion-000
remains (residual hits are the refusal disclosures themselves, restart seed
sample IDs and behaviourgen fixture edit bases, classified out-of-scope in
M5-D1).

Implementation estate: `requireEngramLineageRefs`
(internal/operator/attribution.go) — the explicit-provenance floor, running
**after** the DP-ID-E attribution mandate so the established refusal
precedence is preserved (identity → DP-UE-F/DP-UE-E event → DP-ID-E
attribution → lineage references; precedence choice disclosed in the
receipt §5). Tombstone path (the only secondary consumer of the retired
defaults) now carries the retired record's **own recorded** Perspective
Contributor / Source Knowledge references, extracted from the stored
document (`session.Retire` → `engramRecordedProvenanceOf`) — provenance
preserved, never substituted (CA-25-1/CA-25-4, PI-E2/E3); a tombstone of a
record without recorded lineage is refused typed. `CraftTombstone` signature
extended. CLI: `--perspective`/`--knowledge` help text marks them required;
the typed refusal propagates to the CLI surface. Test helpers
(`attributedRequest`, both copies) supply explicit lineage-bearing
references (`test-perspective-811` / `test-assertion-811`,
dangling-by-design) — test provenance is now intentionally supplied.

Re-pins: **TestMB25CraftDefaultProvenanceDisclosure →
TestMB55CraftRefusesDefaultProvenance** (missing-ref subtests, typed ET-1,
nothing persisted); **TestMB54DarkMissingPerspective** re-pinned (event
explicit-None posture retained; engram craft without PerspectiveRef refused;
no FA-PERSPECTIVE record fabricated); **TestMB46EngramTombstone…** extended;
**TestLifecycleDarkCorpus** extended (CLI engram create without
`--perspective`/`--knowledge` exits 1, placeholder disclosed);
**FV-D7/FV-D8 matrix rows amended** with dated amendment notes (stale
disclosure row superseded). FD-3 tombstone attribution exemption unchanged.

**Gates (fresh):** gofmt only the 2 pre-existing flags · vet clean ·
`go test ./...` ALL GREEN 38 pkgs · `go test -race` operator/behaviour/tests/
cmd·lattice ok · `registergen -verify` **PASS empty-diff (CA-25-6)**.
CA-25-1..6 all SATISFIED (receipt §2). **F-MB25-A CLOSED.**

Verification receipt filed:
`lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-5-M-B5-5-refuse-and-require-verification.md`
(COMPLETE · VERIFIED · REVIEW-READY). Execution UNCOMMITTED (rides the next
WS-B-5 preservation grant). No tranche transition — ECOS-F:15 remains OPEN ·
ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **M-B5-6
Contract Fidelity Review** (FF-4 dangling-event posture revisit per
M-B5-1-F2; Engram Contract Completion Report WS-B-5-D6) → M-B5-7 Engram
Contract Acceptance → WS-B-5 Preservation Package. Source: session-log §65.

## 67. WS-B-5 COMMISSION ADDENDUM-05 FILED — M-B5-6 CONTRACT FIDELITY REVIEW COMMISSIONED (UNCOMMITTED)

**Date: 2026-12-04.**

**AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-ADDENDUM-05 filed verbatim** at `ECOS-F/` (Act-ID slot verified free — ADDENDUM-01..04 exist for WS-B-5-COMMISSION, ADDENDUM-05 did not; no collision, no filing note required). Commission: **M-B5-6 Contract Fidelity Review** — a review-only fidelity milestone, the final integrity check before M-B5-7 Engram Contract Acceptance. Not an implementation milestone; may recommend, **may NOT alter behaviour**.

Scope: review all accepted WS-B-5 estates (**M-B5-1** Lens & Evidence References · **M-B5-2** Derived Assertion Representation · **M-B5-3** Understanding Confidence · **M-B5-4** Engram Provenance) against **DG-03 · DG-04 · DG-08 · DG-10 · D13 · MUT-8** and all related dispositions. Primary questions **CF-1..5**: does the Engram contract accurately represent Understanding output; can an Engram explain Why it exists · How it was produced · What evidence contributed · What confidence existed · What governance occurred — without external reconstruction; is every persisted field whose meaning implies lineage actually traceable; does the contract faithfully implement Proposal ≠ Candidate ≠ Assertion; does replay preserve all contract meaning. Mandatory fidelity reviews **CFR-1..5** (Lens · Evidence · Derived Assertion · Confidence · Provenance). Mandatory carried-finding review: **F-MB25-A** (RESOLVED — verify Option B implemented correctly: any runtime substitutions remain? any hidden defaults remain? any migration instability remain?) and **FF-4** (OPEN — dangling-event posture: is present-but-empty disclosure still the preferred contract behaviour, or should future action recommend Refusal · Repair · Governed Resolution? Required output: **FF-4 Determination Recommendation**; the review may recommend, may not alter behaviour). Verification checklist: contract (no contract/register/generation/fixture drift) · lineage (event/perspective/lens/confidence/promotion complete) · replay (complete · auditable · deterministic where required · reconstructable) · governance (no authority leakage · promotion traceable · confidence never decides · provider never decides). Golden verification (Event → Candidate → Engram → Promotion Boundary → Replay — every contract field meaningful); Dark verification (Explicit None · Absent Confidence · Dangling Event · Missing Perspective · Missing Evidence — disclosed absences remain disclosed); Failure verification (Fabrication · Mutation · Authority Leakage · Lineage Loss · Provenance Corruption — fail-closed posture). Deliverables **M-B5-6-D1 Engram Contract Fidelity Matrix · D2 Lineage Completeness Review · D3 Replay Fidelity Review · D4 FF-4 Assessment · D5 F-MB25-A Closure Verification · D6 Engram Contract Completion Report**. Acceptance **AC-CF-1..8**; gate: milestone may only be marked **COMPLETE · REVIEW-READY** when all deliverables complete, all verification categories complete, FF-4 reviewed, F-MB25-A verified and AC-CF-1..8 satisfied simultaneously (Authority gates ACCEPTED).

Filing UNCOMMITTED (rides the next WS-B-5 preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **M-B5-6 EXECUTION** (fidelity review · D1..D6 · FF-4 recommendation) → Authority disposition → M-B5-7 Engram Contract Acceptance → WS-B-5 Preservation Package. Source: ADDENDUM-05 transmission.

## 68. WS-B-5 M-B5-6 EXECUTED — CONTRACT FIDELITY REVIEW COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.**

**M-B5-6 Contract Fidelity Review EXECUTED** against ADDENDUM-05 (filed §67) in the lattice implementation estate. Review-only fidelity milestone: **nothing implemented, no contract amended, no register changed, no test re-pinned, no behaviour modified** (the review may recommend, may NOT alter behaviour — ADDENDUM-05 §5). All gates run fresh: gofmt 2 pre-existing flags only · vet clean · `go test ./...` ALL GREEN 38 pkgs · `-race` ok · `registergen -verify` **PASS empty-diff** · invariants **321** / DOCTRINE-BOUND **271** stable.

**Fidelity verdicts (CFR-1..5 all PASS):** Lens (event authoritative / engram consumptive), Evidence (INV-1 preserved, reference-oriented), Derived Assertion (Proposal ≠ Candidate ≠ Assertion, containment, no new class), Confidence (three-way separation foundational; 0.0 ≠ Absent; Present/Absent/0.0 replay-stable), Provenance (complete · immutable · chainable — full chain Event → Perspective → Lens Chain → Signals → Derived Assertion Candidates → Understanding Confidence → Engram Candidate → Promotion Boundary → Replay reconstructable from persisted records alone). Primary questions **CF-1..5 all YES**. Lineage completeness: no gaps — every hop traced to persistence surface and executable pin (TestMB51/52/53/54/55, TestMB46, TestLifecycleDarkCorpus estates, all green). Replay fidelity: RO-1..RO-5 closed vocabulary, recorded-provenance-only replay (PI-E5), deterministic context, dark disclosures preserved, fail-closed posture — no undocumented divergence.

**F-MB25-A closure verified (AC-CF-7 SATISFIED):** fresh full-repo grep — the two production substitution sites remain removed; `requireEngramLineageRefs` typed ET-1 refusals intact (CA-25-2/3); tombstone carries the retired record's own recorded refs, lineage-less target refused (CA-25-1); CLI flags required with propagation. All residual fa-perspective-000 / fa-assertion-000 hits are refusal disclosures, doc comments, restart seeds (`determination.go:110-132`) or behaviourgen sample edit base (`generate.go:407`) — out of scope per M5-D1. No hidden defaults; no migration instability; CA-25-1..6 remain satisfied; **F-MB25-A remains RESOLVED · CLOSED** (FD-1 discharged).

**FF-4 reviewed explicitly (AC-CF-6 SATISFIED) — RECOMMENDATION ISSUED (recommend-only):** current present-but-empty dangling-event disclosure is honest (PI-1 satisfied) but is now an anachronism: after the M-B4-6 event-placeholder cutover and the M-B5-5 refuse-and-require cutover it is the only lineage-bearing reference admitted without resolution; the runtime already performs the `Store.Exists` lookup at craft; no lawful reverse-order producer path exists; no dangling references exist in the persisted estate (lifetime-minimum migration cost). **RECOMMEND: typed refusal at engram craft of an unresolvable Understanding Event reference** (Store.Exists == false → typed ET-1), present-but-empty retained only as a defensive replay-side disclosure for pre-cutover records (none exist); repair (fabrication, PI-1) and governed resolution (new governance surface, unauthorised) rejected. **No behaviour altered** — awaiting Authority determination. Consequences if adopted: no contract amendment, no register change, dark-path pins re-pin from disclosed-empty-chain to typed refusal, replay/CLI behaviour unchanged.

**Deliverables filed** at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`: **WS-B-5-M6-D1** engram-contract-fidelity-matrix · **D2** lineage-completeness-review · **D3** replay-fidelity-review · **D4** ff4-assessment · **D5** fmb25a-closure-verification · **D6** engram-contract-completion-report + receipt **WS-B-5-M-B5-6-contract-fidelity-review.md**. **AC-CF-1..8 all SATISFIED**; verification checklist (contract · lineage · replay · governance) all SATISFIED. Remaining contract gaps: **NONE within WS-B-5 scope** (routed: promotion executor → WS-E FD-7; replay interpretation/conflict surfacing → WS-D FD-5/FD-8; CLI deferral stands M-B5-1-F3; FD-3 → future governance review; FF-4 determination pending Authority).

Milestone status: **COMPLETE · REVIEW-READY** (ADDENDUM-05 §12 gates COMPLETE · ACCEPTED to the Authority). Execution UNCOMMITTED (rides the next WS-B-5 preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **M-B5-6 AUTHORITY DISPOSITION** (incl. FF-4 determination) → **M-B5-7 Engram Contract Acceptance** → WS-B-5 Preservation Package. Source: M-B5-6 execution.

## 69. M-B5-6 DISPOSITION FILED — PASS · FF-4 TYPED REFUSAL DETERMINED (UNCOMMITTED)

**Date: 2026-12-04.**

**AUTHORITY-ECOS-F-15-WS-B-5-M-B5-6-DISPOSITION-01 filed verbatim** at `ECOS-F/` (Act-ID slot verified free — no collision). **PASS; M-B5-6 Contract Fidelity Review · COMPLETE · ACCEPTED.** CF-1..5 all **YES** (contract accurately represents Understanding output; Engram explains Why/How/Evidence/Confidence/Governance from persisted contract state alone; every lineage-bearing field traceable/replayable/auditable, no gaps; Proposal ≠ Candidate ≠ Assertion preserved, no collapse; replay preserves contract meaning, no fabrication/mutation path). **CFR-1..5 all PASS** (Lens fidelity consistent with DG-07 · Evidence contract-faithful · Derived Assertion distinct and replayable · Confidence three-way separation confirmed · Provenance complete/immutable/chainable). **F-MB25-A CLOSED** — Option B verified correctly implemented: no runtime substitutions remain · no hidden default lineage remains · no migration required · no contract change required. **FF-4 REVIEWED — determination issued**: the Authority **accepts the review recommendation** — future posture **TYPED REFUSAL** for new engram craft against an unresolvable Understanding Event reference; **present-but-empty remains acceptable ONLY as Historical Replay Disclosure** for already-admitted records and **shall not remain the preferred creation-time behaviour**. AC-CF-1..8 all SATISFIED. Workstream position: **M-B5-1..M-B5-6 all COMPLETE · ACCEPTED** within WS-B-5. Authority observation: **no gap remains between the Understanding Model and Engram Representation** — the contract represents Intent · Interpretation · Confidence · Evidence · Lineage · Governance without semantic loss; Engram Contract = Faithful · Traceable · Replayable · Auditable.

Authorisation: progression to **M-B5-7 Engram Contract Acceptance** — the final milestone of WS-B-5. Filing UNCOMMITTED (rides the next WS-B-5 preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **FF-4 TYPED-REFUSAL IMPLEMENTATION** under WS-B-5 (per the M-B5-5 determination→implementation precedent) → **M-B5-7 Engram Contract Acceptance**. Source: disposition transmission.

## 70. WS-B-5 M-B5-6 FF-4 TYPED-REFUSAL IMPLEMENTED — COMPLETE · VERIFIED · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.**

FF-4 implemented per the M-B5-6 disposition (AUTHORITY-ECOS-F-15-WS-B-5-M-B5-6-DISPOSITION-01 §5 — future posture TYPED REFUSAL). `Session.engramLensChain` and `Session.engramUnderstandingConfidence` (lattice `internal/operator/session.go`) now refuse typed ET-1 ("engram-craft", "Understanding Event") when the event reference is non-blank, non-placeholder and does not resolve in the estate — "present-but-empty is no longer an admissible creation posture (FF-4 typed refusal; WS-B-5 M-B5-6 disposition)". Blank eventID defers to the craftObject DP-UE-F refusal; the retired placeholder anchor skips the resolution check and keeps its precise DP-UE-E refusal (retired-placeholder pin preserved); the Tombstone path untouched (FD-3 exemption unchanged). Present-but-empty retained only as historical replay disclosure for already-admitted records; no creation path produces it. Covers Session.Create and Session.Update engram branches (lens chain resolved before confidence in both).

**Refusal-precedence change disclosed** (implementation choice, recorded in receipt §3): identity ownership (requireUnownedIdentity) → **event resolution (NEW)** → event content (DP-UE-F / DP-UE-E) → identity declaration → attribution (DP-ID-E) → lineage references (CA-25-2/3).

Test estate re-pinned onto persisted real events (completedAttributedEvent + understandingevent.Persist into s.Store): operator files attribution/session/identity/provider/enforcement/engram_provenance/acceptance/derivedassertion/cutover updated; **TestMB51DarkDanglingEventEmptyChain → TestMB56DarkDanglingEventRefused** (engram-b56-620); **TestMB53DarkDanglingEvent → TestMB56DarkDanglingEventConfidenceRefused** (engram-b56-720); **TestMB54DarkMissingLensLineage re-pinned** (real event fa-understanding-event-820 without Lens Chain — present-but-empty chain + nil confidence disclosed on a resolvable event). CLI/root estates persist events **programmatically** (no `event` subcommand exists — M-B5-1-F3 CLI deferral honoured): new `tests/eventfixture_test.go` persistUnderstandingEvent helper; endtoend/lifecycle_integration/scenarios persist ue-* events; `cmd/lattice/lifecycle_test.go` persistEstateEvent helper wired into golden/dark-corpus (ue-dark-001 so CA-25-2/3 missing-flag refusals keep firing after resolution)/provider-equivalence estates.

**FV-D7 / FV-D8 matrices amended** with dated UNCOMMITTED amendment notes for the three re-pinned rows, the new precedence order, the placeholder skip and the CLI programmatic-persist disclosure. Receipt filed: `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-5-M-B5-6-ff4-implementation.md`.

Gates fresh ALL GREEN: gofmt 2 pre-existing flags · vet clean · `go test ./...` zero failures (incl. cmd/lattice + tests after CLI re-pinning) · `-race` ok (operator/behaviour/tests/cmd) · `registergen -verify` **PASS (empty diff)** — no contract, register or replay change. Filing UNCOMMITTED (rides the next WS-B-5 preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **M-B5-7 Engram Contract Acceptance** (final WS-B-5 milestone) → WS-B-5 Preservation Package. Source: implementation receipt.

## 71. WS-B-5 ADDENDUM-06 FILED · M-B5-7 Engram Contract Acceptance COMMISSIONED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-ADDENDUM-06 filed verbatim** at `ECOS-F/` (slot verified free — no WS-B-5 ADDENDUM-06 collision; the existing ADDENDUM-06 is WS-B-4's). **M-B5-7 Engram Contract Acceptance** commissioned — the **final acceptance milestone for WS-B-5**; introduces **no new implementation**. Review scope: integrate M-B5-1..M-B5-6 (Lens & Evidence References · Derived Assertion Representation · Understanding Confidence · Engram Provenance · F-MB25-A Determination · Contract Fidelity Review). Acceptance questions **EA-1..7** (Engram explains how/why understanding occurred, what evidence participated, what confidence existed, what governance occurred; replays its own lineage; auditable without external reconstruction). Deliverables **M7-D1..D5** (Engram Acceptance Review · Auditability Assessment · Replayability Assessment · Explainability Assessment · Engram Contract Closure Report). Verification matrix: Explainability (Event/Perspective/Lens/Confidence/Evidence/Promotion lineage recoverable) · Replayability (replay/provenance/confidence/lineage complete) · Auditability (audit chain/attribution/governance/identity complete) · Fidelity (no unresolved contract/lineage/provenance/replay gaps). Acceptance tests **RAT-B5-7-1..8** (complete replay · audit · lineage reconstruction · confidence reconstruction · governance reconstruction · explainability review · cross-provider equivalence · contract completeness). Exit criteria: M-B5-1..6 accepted + **no unresolved contract-level concerns remain** → WS-B-5 COMPLETE · REVIEW-READY. Authority acceptance criteria **AC-EA-1..8** gate WS-B-5 **COMPLETE · ACCEPTED**. Authority intent: the Engram is intended to become the canonical **Understanding Record**; if accepted, WS-B-5 closes and the programme proceeds into Understanding Behaviour Realisation. Preservation note: **AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-CHECKLIST-01** remains ACTIVE (filed §54); per its §8 gate the preservation package executes only after WS-B-5 is recorded COMPLETE · ACCEPTED by Authority act. Filing UNCOMMITTED (rides the next WS-B-5 preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **M-B5-7 EXECUTION** (review-only) → Authority disposition → WS-B-5 Preservation Package. Source: act transmission.

## 72. WS-B-5 M-B5-7 EXECUTED — Engram Contract Acceptance · COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **M-B5-7 Engram Contract Acceptance EXECUTED** against ADDENDUM-06 (§71) — review-only final acceptance milestone: **no new implementation, no contract amendment, no test re-pin**. Deliverables **M7-D1..D5 + receipt** filed at `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`: Engram Acceptance Review (integrates M-B5-1..M-B5-6; EA-1..7 all YES; RAT-B5-7-1..8 mapped to executable evidence) · Engram Auditability Assessment (audit chain · attribution · governance · identity complete from persisted records alone) · Engram Replayability Assessment (replay/provenance/confidence/lineage complete; PI-E5 recorded-provenance-only) · Engram Explainability Assessment (EA-1..5 explainable from persisted contract state; routed WS-D/WS-E consumption surfaces identified as non-gaps) · Engram Contract Closure Report (verification matrix fully SATISFIED; exit criteria MET; AC-EA-1..8 evidence position recorded). **RAT-B5-7-1..8 all PASS** (complete replay · audit · lineage/confidence/governance reconstruction · explainability · cross-provider equivalence incl. filesystem/SQLite/Postgres · contract completeness). Integration includes both post-M-B5-6 implementation estates: M-B5-5 Option B (F-MB25-A CLOSED) and **FF-4 typed refusal (implemented · verified)** with disclosed precedence. Findings posture: F-MB25-A RESOLVED · CLOSED; FF-4 DISPOSITIONED · IMPLEMENTED; routed items FD-3/-4/-5/-6/-7/-8 + M-B5-1-F3 CLI deferral — **no unresolved WS-B-5 blocker remains** (PRESERVATION-CHECKLIST-01 §7 met; §4 contract-preservation posture met). Gates fresh ALL GREEN: gofmt 2 pre-existing baseline flags · vet clean · `go test ./...` zero failures · `-race` ok · `registergen -verify` **PASS empty-diff** · invariants **321** / DOCTRINE-BOUND **271** stable — no register drift. Workstream exit criteria (ADDENDUM-06 §7) **MET** → WS-B-5 stands **COMPLETE · REVIEW-READY**; the Authority acceptance gate (**AC-EA-1..8** → **COMPLETE · ACCEPTED**) rests with the Authority. Preservation: AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-CHECKLIST-01 (ACTIVE, filed §54) — per its §8 gate the WS-B-5 Preservation Package executes only after the Authority act records COMPLETE · ACCEPTED. Filing UNCOMMITTED (rides the next WS-B-5 preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **M-B5-7 AUTHORITY DISPOSITION** → (on COMPLETE · ACCEPTED) **WS-B-5 Preservation Package**. Source: execution receipt.

## 73. WS-B-5 M-B5-7 DISPOSITION FILED · PASS · WS-B-5 COMPLETE · ACCEPTED · PRESERVATION PACKAGE ADDENDA FILED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-5-M-B5-7-DISPOSITION-01 filed verbatim** at `ECOS-F/` — **PASS**; EA-1..7 all **YES** (Engram explains how/why understanding occurred, what evidence participated, what confidence existed, what governance occurred; replays its own lineage; auditable without external reconstruction). **AC-EA-1..8 all SATISFIED.** M-B5-1..M-B5-6 all ACCEPTED (Option B REFUSE-AND-REQUIRE implemented and verified; FF-4 reviewed and future posture established). **WS-B-5 Engram Contract Completion → COMPLETE · ACCEPTED.** WS-B position: **WS-B-1 · WS-B-2 · WS-B-4 · WS-B-5 all COMPLETE · ACCEPTED** — the WS-B foundation programme is substantially realised. The Engram is now the authoritative **Understanding Record** for ECOS-F:15. Authorisation: **WS-B-5 Preservation Package** preparation and execution; acceleration of **WS-C Perspective Execution Realisation** and **WS-D Understanding Generation Realisation** on the completed Foundation Layer.

**Preservation package addenda filed verbatim** at `ECOS-F/`: **AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-PACKAGE-ADDENDUM-01** (Preservation Commit Manifest — preservation scope: authority acts · review/determination estate · runtime evidence incl. all WS-B-5 acceptance reports under `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`; candidate transition M-B5-1..7 ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE; state propagation §§49–72 + active-tranche + tranche-map + INDEX refreshes 212/215/220/226–231/234/235; commit message prescribed; **refresh 236 approved for package execution**) and **ADDENDUM-02** (Execution Receipt Template). Disclosure: the parent act AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-PACKAGE-01 was **not transmitted** and is therefore not filed by this execution — the two addenda are filed as received; the ACTIVE checklist AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-CHECKLIST-01 (§54) governs package scope. Manifest deltas disclosed for the receipt: (a) manifest session-log scope **§§49–72** is necessarily extended to **§§49–74** — the M-B5-7 disposition and package execution are filed within the same execution window; (b) manifest lists ADDENDA-01/02/04/05 in authority-acts scope (ADDENDUM-03 exists as the M-B5-2 addendum, already filed); (c) candidate transition scope is satisfied **vacuously** — no candidate-class artefacts exist for M-B5-1..7 anywhere in `.fugue/work/tranche-candidates/` (M-B5 milestones were executed directly as verification records, never ACTIVE-CANDIDATE); recorded per the §27 precedent. **Preservation package execution follows in §74.** Filing UNCOMMITTED pending the package commit. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **WS-B-5 PRESERVATION PACKAGE EXECUTION** (refresh 236). Source: act transmissions.

## 74. WS-B-5 PRESERVATION PACKAGE EXECUTED — COMPLETE · ACCEPTED · PRESERVED (UNCOMMITTED)

**Date: 2026-12-04.** **WS-B-5 Preservation Package EXECUTED** under PRESERVATION-PACKAGE-01 ADDENDUM-01 (Commit Manifest — **refresh 236 approved**) against ADDENDUM-02 (Receipt Template), governed by the ACTIVE checklist AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-CHECKLIST-01 (§54). **Commits created in both estates** with the manifest commit message preserved verbatim (including its spelling — "enggram"): **chorais `ce52f5c4`** (36 files · 13,525 insertions — all WS-B-2/WS-B-5/Foundation-Validation authority acts, dispositions, preservation checklist, package addenda, filled execution receipt, session-log §§49–73, active-tranche catch-up, tranche-map addenda, INDEX refreshes through 236) and **lattice `beaf4c5`** (99 files · 10,260 insertions — the F:15 foundation-era implementation estate: operator/event/identity runtime, FA-ENGRAM contract + regen outputs, full acceptance-test corpora, and ALL acceptance reports under `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`). Lattice working tree clean post-commit; chorais scratch files (AUDIT_SUMMARY.txt, _diag_golden.py, activate.sh, etc.) deliberately excluded from the package commit.

**Filled execution receipt filed**: `ECOS-F/AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-PACKAGE-RECEIPT-01.md` — **all categories PASS**: Authority Acts · Dispositions · Review Records · Runtime Evidence · Candidate Retirement (**vacuously satisfied** — no candidate-class M-B5-1..7 artefacts exist anywhere under `.fugue/work/tranche-candidates/`; M-B5 milestones were executed directly as verification records, never ACTIVE-CANDIDATE; §27 precedent) · Propagation (session-log / active-tranche / tranche-map / INDEX all verified; manifest-listed refreshes 212/215/220/226–231/234/235 verified present) · Verification (fresh 2026-12-04: gofmt 2 pre-existing baseline flags · vet clean · `go test ./...` 38 pkgs zero failures · `-race` ok · `registergen -verify` PASS empty-diff · invariants **321** / DOCTRINE-BOUND **271** stable). **Contract preservation PASS** (Lens Lineage · Evidence References · Derived Assertion Representation · Understanding Confidence · Engram Provenance · Contract Fidelity). **Findings closure**: F-MB25-A PRESERVED · RESOLVED (M-B5-5); FF-4 PRESERVED · REVIEWED (M-B5-6) — implemented · verified per the ff4 receipt, disclosed. Execution disclosures recorded in the receipt: parent act PRESERVATION-PACKAGE-01 not transmitted (addenda filed as received); commit message verbatim; manifest session-log scope §§49–72 necessarily extended to §§49–74; chorais propagation script `tmp-wsb5-preserve/propagate.py` captured with the estate and retained as a propagation record.

**Determination**: **WS-B-5 Engram Contract Completion → COMPLETE · ACCEPTED · PRESERVED.** M-B5-1..M-B5-7 all COMPLETE · ACCEPTED. The Engram is the canonical, authoritative **Understanding Record** for ECOS-F:15 — replayable, attributable, explainable, auditable. This commit establishes the stable baseline for Understanding Behaviour Realisation. Post-commit propagation records (this §74 + tranche-map addendum) ride the NEXT preservation grant per standing practice. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity (M-B5-7 disposition §8): **WS-B-3 Roles & Permissions Realisation** and/or accelerated **WS-C Perspective Execution Realisation / WS-D Understanding Generation Realisation** on the completed Foundation Layer — sequencing rests with the Authority. Source: package execution + receipt.

## 75. WS-B-5 REVIEW-01 + PRESERVATION-PACKAGE-01 PARENT COMMISSION FILED (UNCOMMITTED)

**Date: 2026-12-04.** **Two acts filed verbatim** at `ECOS-F/` (both slots verified free — the preservation addenda/receipt used suffixed names, so the parent slot `AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-PACKAGE-01.md` was vacant): **AUTHORITY-ECOS-F-15-WS-B-5-REVIEW-01** (Engram Contract Completion Review — Status REVIEW EXECUTION AUTHORISED; outcome authority PASS / PASS WITH CONDITIONS / RETURN FOR AMENDMENT / REJECT; review questions **B5-RQ-1..5**; mandatory review areas **Sections A–G** (Lens & Evidence · Derived Assertion · Confidence · Provenance · Replay · F-MB25-A closure · FF-4 posture); acceptance criteria — no unresolved contract/lineage/provenance/confidence/replay gaps; deliverable **WS-B-5 Review Report** (Executive Summary · Question Responses · Section Assessments · Findings Register · Acceptance Recommendation)) and **AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-PACKAGE-01** (the parent Preservation Package Commission — required scope: authority acts incl. ADDENDA-01/02/04/05/06, M-B5-1..7 dispositions, WS-B-5 Review + Review Disposition, runtime evidence, state records; candidate transitions where applicable; **commit message "ECOS-F-15 WS-B-5 engram contract realised"; refresh 236+**).

**Sequencing disclosures (recorded, no rewrite authorised):** (a) the parent commission was transmitted **after** its addenda were filed and the package executed (commits chorais `ce52f5c4` / lattice `beaf4c5`, §74) — the parent act's own gate ("package may be executed only after the WS-B-5 Review Disposition has accepted the workstream") is therefore being satisfied **retrospectively**: the review is executed now (§76) and the Review Disposition will close the sequence; (b) the parent act prescribes commit message **"ECOS-F-15 WS-B-5 engram contract realised" / refresh 236+**, which diverges from the **executed** manifest message **"ECOS-F-15 WS-B-5 enggram contract completed"** (ADDENDUM-01, verbatim incl. typo, refresh 236) — the commits are not rewritten; the divergence is disclosed and traceable. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **WS-B-5 REVIEW EXECUTION** (§76). Source: act transmissions.

## 76. WS-B-5 REVIEW EXECUTED — REPORT ISSUED · RECOMMENDATION PASS · AWAITING REVIEW DISPOSITION (UNCOMMITTED)

**Date: 2026-12-04.** **WS-B-5 Engram Contract Completion Review EXECUTED** against AUTHORITY-ECOS-F-15-WS-B-5-REVIEW-01 — review-only across the complete M-B5-1..M-B5-7 estate; **nothing implemented, no contract/register/test change**. **Deliverable filed**: `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-5-review-report.md` (Executive Summary · Question Responses · Section Assessments · Findings Register · Acceptance Recommendation).

**B5-RQ-1..5 all YES** (Engram faithfully represents the Understanding Model; explains Why/How/Evidence/Confidence/Governance through persisted records alone; DG-03/DG-04/DG-08/DG-10 obligations represented; replay·provenance·confidence·lineage mutually consistent; **no unresolved contract-level concern remains**). **Sections A–G all PASS**, with live code evidence: Option B refuse-and-require verified at `requireEngramLineageRefs` (`internal/operator/attribution.go`) wired at `CraftCreate` + tombstone (CA-25-1..4; CLI dark pins CA-25-2/3 passing); FF-4 typed refusal verified at `Session.engramLensChain` / `engramUnderstandingConfidence` (`internal/operator/session.go`) with disclosed refusal precedence; provenance chain Event → Perspective → Lens → Signals → Candidate → Confidence → Engram → Promotion → Replay reconstructable from persisted records; no `FA-DERIVED-ASSERTION` class in the register (absence re-verified). **Findings register**: F-MB25-A CLOSED · VERIFIED; FF-4 DISPOSITIONED · IMPLEMENTED · VERIFIED; FD-3/-5/-7/-8, M-B5-1-F3, M-B5-2-F1 correctly routed outside WS-B-5; **new process observation G-1** (parent-commission sequencing + commit-message divergence — process matter, **not a contract gap**); no IMPLEMENTATION / CONTRACT / GENERATION / SEMANTIC-DRIFT findings.

**Gates fresh ALL GREEN during review**: gofmt 2 pre-existing baseline flags · vet clean · `go test ./...` 38 pkgs zero failures · `-race` ok · `registergen -verify` **PASS empty-diff** · invariants **321** / DOCTRINE-BOUND **271** stable. **Acceptance Recommendation: PASS** — all five acceptance conditions satisfied simultaneously (no contract/lineage/provenance/confidence/replay gaps). **Outcome authority remains with the Authority** (PASS / PASS WITH CONDITIONS / RETURN FOR AMENDMENT / REJECT) via the WS-B-5 Review Disposition. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **WS-B-5 REVIEW DISPOSITION** (Authority act) → WS-B-5 Review closed → WS-B foundation layer fully closed. Source: review execution + report.

## 77. WS-B-5 REVIEW DISPOSITION FILED — PASS · REVIEW-CLOSED · WS-B-5 COMPLETE · ACCEPTED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-5-REVIEW-DISPOSITION-01 filed verbatim** at `ECOS-F/` — **PASS; WS-B-5 Review PASS.** B5-RQ-1..4 all **YES · Accepted**; B5-RQ-5 **NO unresolved contract concern · Accepted**. **Findings register**: F-MB25-A **CLOSED** (Option B REFUSE-AND-REQUIRE implemented and verified); FF-4 **CLOSED** (typed refusal implemented; restricted historical replay disclosure); FD-3 ROUTED (future governance review); FD-5 ROUTED (WS-D); FD-7 ROUTED (WS-E); FD-8 ROUTED (WS-D); **G-1 ACCEPTED — informational only**: sequencing observation recorded, no remediation, no history rewrite, no contract/replay/lineage risk. **Workstream determination**: M-B5-1..M-B5-7 all COMPLETE · ACCEPTED → **WS-B-5 Engram Contract Completion COMPLETE · ACCEPTED**. **Authority determination**: Engram Contract = COMPLETE · ACCEPTED · **REVIEW-CLOSED**; the Engram is accepted as the authoritative **Understanding Record** for ECOS-F:15. **WS-B position**: WS-B-1 · WS-B-4 COMPLETE · ACCEPTED · PRESERVED; WS-B-2 · WS-B-5 COMPLETE · ACCEPTED; the only substantial workstream remaining under the original WS-B charter is **WS-B-3 Roles & Permissions**. **Authorisation**: WS-B-5 Preservation Package **completion and execution** — i.e. the commit of the outstanding UNCOMMITTED records (§§74–76 era + this disposition), closing the review sequence opened by REVIEW-01; commit to carry the parent commission's prescribed message **"ECOS-F-15 WS-B-5 engram contract realised"** (unspent; closes the G-1 commit-message divergence by adoption). Thereafter: review WS-B-3 scope or commission WS-B-3 at Authority discretion. Authority observation: the Foundation Layer is now **Implemented · Verified · Validated · Accepted** — a coherent model (Event + Replay + Confidence + Lineage + Governance Provenance), materially de-risking Understanding Behaviour Realisation. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **PRESERVATION COMPLETION COMMIT** → then WS-B-3 scope review / commission (Authority discretion). Source: act transmission.

## 78. WS-B-3 ARCHITECTURE-REVIEW-01 FILED · Identity, Authentication, Authorisation and Trust Review COMMISSIONED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-3-ARCHITECTURE-REVIEW-01 filed verbatim** at `ECOS-F/` (slot verified free). **Classification: Architecture Review and Scope Determination** — WS-B-3 Roles & Permissions can no longer be treated as an isolated implementation workstream; completion of DG-08/WS-B-2/DG-10 exposed wider architectural concerns (Identity Providers · Authentication · Authorisation · Delegation · Trust Relationships · Service/System Identity · Encryption Boundaries). Review scope: DG-08 · WS-B-2 · DG-10 · Foundation Validation · Chorais integration model · Lattice runtime model. Core questions **AR-1..8** (identity provider model · authentication model · delegation model · system identity · authorisation model · role model · trust model · encryption boundaries); **central question (§4)**: can Roles and Permissions be implemented now as a stable foundation while authentication, user providers, system providers and trust models remain pluggable and deferred. Deliverables **AR-D1..D9** (Identity · Authentication · Delegation · Service Identity · Roles & Permissions Foundation · Trust & Encryption · Future Workstream Boundary Matrix · Recommended WS-B-3 Scope · Architecture Roadmap); §6 Foundation/Deferred/Optional/Future-Concern classifications; **§7 decision matrix A (full) / B (reduced) / C (foundation-only) / D (merged)** with evidence. Authority intent: no user system, no authentication system, no security framework designed prematurely — architectural clarity before commissioning WS-B-3 implementation. Review execution authorised by transmission. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **WS-B-3 ARCHITECTURE REVIEW EXECUTION** (§79). Source: act transmission.

## 79. WS-B-3 ARCHITECTURE REVIEW EXECUTED — REPORT ISSUED · RECOMMENDATION: OPTION C FOUNDATION-ONLY · AWAITING AUTHORITY DETERMINATION (UNCOMMITTED)

**Date: 2026-12-04.** **WS-B-3 Architecture Review EXECUTED** against ARCHITECTURE-REVIEW-01 — review/scope-determination only; **nothing implemented, no contract/register/runtime change**. **Deliverable filed**: `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-3-architecture-review.md` (AR-D1..D9, evidence table E1–E11, findings F1–F7). **Central question (§4) answered YES**: roles and permissions CAN be built now as a stable foundation while authentication, user/system providers, trust models and encryption remain pluggable and deferred — because the runtime **never authenticates and holds no issuance authority**; its authority model terminates at declared opaque identity (DP-ID-A, `internal/identity/declared.go`) + attributed provenance (DP-ID-C/E) + governance-configured evaluated constraints (ladder ADR-0117 · visibility ADR-0133 · DM-9 ADR-0146 governance-first access doctrine, ACA-1..6 enforced by `tests/dm9_access_alignment_test.go`). Deferral creates **no structural debt**; deferring the **role vocabulary** would (WS-C/WS-D attribution churn).

**Key determinations**: AR-1 identity providers — declared identity is the foundation; user stores deferred; federated providers future concern; pluggable shape = Principal **Attestation** seam (doctrine note only). AR-2 authentication — **nothing to build, deferred in full**; provider-supplied identity enters later as attestation-as-provenance, never authentication-as-authority. AR-3 delegation — the DP-ID-E attribution chain is the chain-of-custody foundation; Acting-As/Acting-Through deferred. AR-4 system identity — declared system principals + provider-as-provenance exist; system-to-system channels **do not exist** (registry seam forbids remote consultation/federation); capability tokens are grant-shaped and doctrine-sensitive (ZeroGrant; designation ≠ grant). AR-5/AR-6 — operation-level permissioning already real in the ladder (FS-PROMOTION-AUTHORITY); Role = declared, attributed, governance-plane vocabulary term; static roles Foundation; dynamic/composition deferred; capability-based future concern. AR-7 trust — Foundation in place (FB-TRUST-POSTURE-RECORD declared context + authoritytrust lineage gate PR-1 + designation ≠ grant); evolution deferred. AR-8 encryption — **Future Concern in full**; one retrofit-avoidance doctrine note: ciphertext must remain opaque to replay.

**Decision matrix: Option C — FOUNDATION-ONLY RECOMMENDED** (A rejected — premature mechanism design; B rejected — speculative groundwork without consumer; D rejected — deferring role vocabulary past WS-C/WS-D creates the exact retrofit §1 warns against). **Recommended WS-B-3 scope (AR-D8)**: declared governance role records (identity by declaration, no issuance) · attributed role assignment (provenance-bearing) · governance-action authority binding backward-compatible with actor strings · surface bindings per DP-ID-E pattern · interpretation surface protection (**roles never decide meaning** — enforced analogue of confidence-never-decides) · pluggable-boundary doctrine notes. Non-goals: no user store · no authn surface · no credentials · no encryption · no requester-evaluated access · no federation · no capability grants. Doctrine-compatibility constraint: new role surfaces stay out of the DM-9 access-path package set (ACA-3 preserved; D8-AC-3). **AR-D9 roadmap**: WS-B-3 foundation → WS-C/WS-D consume role attribution → future attestation/deployment-security/trust-exchange stages with **zero forward dependency** from the foundation. Original charter recovery: the WS-B-3 checklist (Role model · Permission model · Surface bindings · Interpretation surface protection · Governance boundary enforcement; acceptance "permissions attach to operations / do not attach to meaning") aligns exactly with the recommended boundary (finding F4). No IMPLEMENTATION/CONTRACT/GENERATION/SEMANTIC-DRIFT findings (F1–F7 all architectural facts, boundary/constraint records or doctrine-alignment notes). Outcome authority remains with the Authority (determination on the recommendation or return for amendment). Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **WS-B-3 ARCHITECTURE REVIEW DETERMINATION** (Authority) → WS-B-3 commission per determined scope. Source: review execution + report.

## 80. WS-S SCOPING DECLARATION + WS-B-3 COMMISSION FILED — WS-B-3 IMPLEMENTATION COMMISSIONED · OPTION C FOUNDATION-ONLY ADOPTED (UNCOMMITTED)

**Date: 2026-12-04.**

Two acts filed verbatim at `ECOS-F/` (slots verified free):

- **AUTHORITY-ECOS-F-15-WS-S-SCOPING-DECLARATION-01** — declares **WS-S (Security, Identity and Trust)** as a recognised future workstream family, outside F:15's WS-B-3 scope. Explicitly assigned to WS-S: identity providers · authentication (passwords, API keys, OAuth, OpenID, certificates, mTLS, tokens) · delegation (acting-as/acting-through/delegation chains) · system trust (trust exchange, lattice-to-lattice, provider trust) · security (credential storage, encryption, secrets, transport, sessions) · attestation (principal/provider/system). **Foundation constraint adopted**: Identity = Declared · Attribution = Recorded · Authority = Governance Evaluated; any future authentication mechanism shall **attest, never grant authority**. **Retrofit prevention rule**: WS-S consumes Declared Principal · Role Assignment · Authority Binding from WS-B-3 with no breaking contract, identity, replay or Engram rewrites. WS-S is not part of WS-B-3 unless recommissioned by future Authority act.
- **AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01** — **WS-B-3 Roles & Permissions Foundation Realisation COMMISSIONED**, adopting **Option C Foundation-Only** from the architecture review. Scope: Role Definitions · Role Records · Role Assignment Records · Role Attribution · Authority Bindings · Governance Operation Permissions · Replayable Role Lineage. **Explicit non-goals**: user stores, authentication, passwords, tokens, API keys, certificates, mutual TLS, delegation, capability tokens, encryption, trust exchange, provider discovery — all WS-S. Foundational principles **BP-1..4**: roles are *declared, not issued, not credential-bearing*; role assignment is an *attributed, replayable, auditable governance fact*; **permissions attach to operations, never meaning** (hard boundary — never to interpretation/confidence/truth/visibility); *roles never decide meaning* (may permit/deny/review/approve, never interpret/classify/promote/modify). Acceptance **AC-B3-1..10** (declared/addressable/replayable roles; attributed/auditable/replayable assignments; governance operations consult role standing; **no requester-evaluated ACL**; **no role identifier in the DM-9 protected access-path package set**; no authentication surface; no user store; roles never influence confidence/interpretation/visibility/meaning; authority and attribution separable; role information survives replay). Deliverables **WS-B3-D1..D6**. Milestones **M-B3-1** Declared Role Records → **M-B3-2** Role Assignment Records → **M-B3-3** Authority Bindings → **M-B3-4** Operation Permissions → **M-B3-5** Replay & Audit Verification → **M-B3-6** Roles & Permissions Acceptance. Authority intent: role vocabulary, attribution and governance in place *before* WS-C/WS-D generate large volumes of attributed interpretive activity, with all security concerns future-pluggable through WS-S.

M-B3-1 execution authorised and commenced (implementation estate pending verification report). Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: the two filed acts.

## 81. WS-B-3 M-B3-1 DECLARED ROLE RECORDS EXECUTED — VERIFICATION REPORT ISSUED · COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **M-B3-1 Declared Role Records EXECUTED** against AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01 (Option C Foundation-Only; deliverable WS-B3-D1). Verification report filed at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-3-M-B3-1-role-records-verification.md`. **Contract amendment**: new class **FB-GOVERNANCE-ROLE** in `contracts/families/fb-governance-trust-bridge.yaml` (derived-doctrine; owning ADR-0124 role model F:7 §5 + WS-B-3 Commission; fields Id / Role [closed ADR-0124 enum: Knowledge Curator · Reviewer · Approver · Collection Owner · Governance Officer · Administrator] / Declared Basis [StructuredRecord, mandatory] / Declared At [TemporalInstant] / Metadata; invariants INV-1..6 transcribing BP-1..BP-4; family class_count_declared 7→8) with full class derivation traceability. **Register revision 14→15** (contracts/register.yaml; registergen -verify PASS empty diff; 8 generated fixtures via registergen; no hand-edited generated fixture). **Operator surface**: ClassGovernanceRole + craftGovernanceRole — typed ET-1 refusals for empty role, role outside the closed set (E-ENUM-MEMBERSHIP), missing Declared Basis (unattributed governance act); DeclaredAt defaults to canonical corpus instant (deterministic craft, never wall-clock); duplicate declared identity refused (one identity, one owner — WS-B-2 M-B2-3 posture); retired UE placeholder identity refused (DP-UE-E/F); role craft carries **no attribution mandate** — supplied attribution fields never reach the persisted document (AC-B3-9; assignment attribution is M-B3-2 scope, BP-2); Update/Supersedes refused via UPS-9 typed path; Session.Retire fails typed (role lifecycle not commissioned at M-B3-1 — disclosed honest-refusal posture). **Verification matrix**: 9 pinned tests (golden: declared/addressable/replayable AC-B3-1 + deterministic craft; dark: unknown role, empty role, missing basis, duplicate identity, retired placeholder — all typed ET-1, nothing persisted; failure: attribution-separation proof AC-B3-9 + no authority-bearing content BP-1). **Absence proofs**: AC-B3-4 no ACL model exists (structural absence); AC-B3-5 DM-9 boundary — role identifiers operator-plane only, verified by tests/dm9_access_alignment_test.go AST scan (all subtests PASS); AC-B3-6 no authentication surface; AC-B3-7 no user store; AC-B3-8 roles never influence confidence/interpretation/visibility/meaning (no consumption path exists). AC-B3-10 round-trip verified at the declared-record surface (full replay/audit is M-B3-5). **Revision-15 sweep disclosed**: RegisterRevision consts ×8 packages + understanding evidence pin + behaviourgen corpus regen (behaviourgen -verify PASS empty diff) + hand-authored repository fixtures →15 (stale-revision dark doc retained at 13 by design) + 6 corpus index pins + 6 corpus_test pins + semantic corpus re-derivation (classes 47 · implemented 46 · invariants 321→327 · DOCTRINE-BOUND 271→276 · IDENTITY 36→37 · direct-evaluated 50→51 · matrix rows 327) + addressing IDENTITY 7→8 + disclosure prose pins → Revision 15; "register-baseline-14" corpus labels retained as stable baseline identifiers (disclosed). **Gates ALL GREEN**: gofmt (2 pre-existing flags unchanged), go vet clean, go test ./... all 38 packages PASS, go test -race (operator/behaviour/tests/cmd/lattice) PASS, registergen -verify PASS, behaviourgen -verify PASS. **Status: M-B3-1 COMPLETE · REVIEW-READY — awaiting Authority disposition before M-B3-2 Role Assignment Records (attributed governance facts, BP-2).** Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: Authority disposition on M-B3-1. Source: implementation + verification report.

## 82. M-B3-1 DISPOSITION FILED — PASS · COMPLETE · ACCEPTED · M-B3-2 COMMISSIONED VIA ADDENDUM-02 (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-3-M-B3-1-DISPOSITION-01 filed verbatim** at `ECOS-F/` (slot verified free) — **PASS; M-B3-1 COMPLETE · ACCEPTED.** WS-B3-D1 Declared Role Model PASS: FB-GOVERNANCE-ROLE accepted as a declared governance vocabulary record establishing Role / Role Identity / Role Declaration / Role Basis / Role Replayability without introducing Authentication · Authorisation · User Identity · Identity Issuance · Credential Surfaces. Acceptance criteria **AC-B3-1 · AC-B3-4..AC-B3-10 all SATISFIED**. **Strong Acceptance Caveats recorded as binding**: **C-B3-1** roles are not credentials (not authentication/credential/capability token/grant — violations require new Authority review); **C-B3-2** roles never decide meaning (may govern operations/review/approval/governance actions; may never govern confidence/interpretation/truth/meaning/visibility — hard workstream boundary); **C-B3-3** roles may be attributed, never authenticated (runtime may answer "who held this role?" but never "did this principal authenticate?"); **C-B3-4** no issuance authority (any future provider may only attest, never mint). Authority observation: the formal separation of Role · Identity · Authentication · Authority into independent concerns is the milestone's most important outcome. **AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01 ADDENDUM-02 filed verbatim** — **M-B3-2 Role Assignment Records COMMISSIONED**: transform Declared Governance Roles into **Attributed Governance Facts**; scope: Role Assignment Records · Assignment Attribution · Assignment Replay · Assignment Lineage (non-goals: permission evaluation · authentication · identity providers · delegation · capability grants); principles **BP-2** (assignment is a Governance Fact) · **BP-2A** (attributed · replayable · auditable) · **BP-2B** (who assigned / who received / why / on what basis — through persisted state alone); deliverables **M-B3-2-D1..D6** (contract · attribution model · persistence · replay · lineage matrix · audit report); acceptance **AC-B3-2-1..10** (attributable · replayable · auditable · identity consistency · role consistency · never creates authority automatically · never authenticates · never issues identities · lineage survives replay · no requester-evaluated access path); golden (Role Declared → Assigned → Persisted → Replayed with full attribution) · dark (Role Missing · Role Retired · Duplicate Assignment · Unknown Role — explicit and attributable) · failure (Authority Leakage · Identity Issuance · Authentication Behaviour · Role Fabrication — refused) test suites mandated. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **M-B3-2 Role Assignment Records execution** (§83). Source: act transmission.

## 83. WS-B-3 M-B3-2 ROLE ASSIGNMENT RECORDS EXECUTED — VERIFICATION REPORT ISSUED · COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **M-B3-2 Role Assignment Records EXECUTED** under AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01 ADDENDUM-02 (Option C Foundation-Only) — Declared Governance Roles transformed into **Attributed Governance Facts** (BP-2 · BP-2A · BP-2B). Contract amendment: **FB-GOVERNANCE-ROLE-ASSIGNMENT** class added (`fb-governance-trust-bridge.yaml`, family 8→9; INV-1..7 = BP-2/2A/2B + governance-record discipline; staging CCR-STAGE-44; derived-doctrine ADR-0124 + ADR-0136 D-3/D-4/D-11) with **Register revision 15→16** (9 generated fixtures `fb-governance-role-assignment-*.yaml`; registergen/behaviourgen regen both OK). Operator surface: `craftGovernanceRoleAssignment` with typed ET-1 refusals — empty Role · role outside the closed ADR-0124 set (E-ENUM-MEMBERSHIP) · empty Assignee · empty AssignedBy · nil/empty AssignmentBasis · empty Declared Role ref — plus deterministic `AssignedAt` (canonical instant, never wall-clock). Session guard: **Role Missing** (blank RoleRef → craft; unresolvable ref → FF-4 typed refusal "does not resolve in the estate") · **Role Retired** (DEL-3 defence-in-depth, disclosed unreachable — role retirement not commissioned) · **role consistency** (assignment doc's `Object.Role` must match the role record, AC-B3-2-5) · **duplicate assignment refused** (one ACTIVE chain per Assignee+Role, ADR-0133 D-9 posture). Faithful carriage via local `roleAssignmentObject` (engramObject precedent — the generated type renders RecordReference as scalar string, which fails admission E-REF-TYPING; registergen GoType posture unchanged). UPS-9 Update refusal pinned (assignments immutable once persisted). Verification report filed (lattice `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-3-M-B3-2-role-assignment-verification.md`) with deliverables **M-B3-2-D5 assignment-lineage-matrix.md** and **M-B3-2-D6 assignment-audit-report.md**: 10 pinned tests golden/dark/failure ALL PASS; absence proofs AC-B3-2-6..10 (no authority created automatically · no authentication · no identity issuance · lineage survives replay · DM-9 AST scan PASS). Revision-16 sweep disclosed in full (8 package pins · 6 corpus indexes · hand-authored fixture docs · inline test docs · prose pins · semantic re-derivation invariants 327→334 · behaviour corpus regen). **Gates ALL GREEN** (38 pkgs PASS · -race PASS · vet clean · gofmt 2 pre-existing baseline flags · `registergen -verify` PASS empty-diff · `behaviourgen -verify` PASS empty-diff · DM-9 test PASS). **M-B3-2 COMPLETE · REVIEW-READY — awaiting Authority disposition before M-B3-3 Authority Bindings.** Filing UNCOMMITTED. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: session-log §83.

## 84. M-B3-2 DISPOSITION FILED — PASS · COMPLETE · ACCEPTED · M-B3-3 AUTHORISED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-3-M-B3-2-DISPOSITION-01 filed verbatim** at `ECOS-F/` — **PASS**; **M-B3-2 Role Assignment Records COMPLETE · ACCEPTED.** **WS-B3-D2 Role Assignment Model PASS** — assignments accepted as **Attributed Governance Facts**, not Authentication/Credential/Identity Facts, fully aligned with BP-2 · BP-2A · BP-2B and the Architecture Review Option-C determination. Attribution · Persistence · Replay all **PASS** — who assigned / who received / why / on what basis answerable through persisted state and replay alone, without attribution loss, as first-class governance history (not transient runtime state). **AC-B3-2-1..10 all SATISFIED** (attributable · replayable · auditable · identity-consistent · role-consistent · no automatic authority · no authentication · no issuance · lineage survives replay · no requester-evaluated access path). **Golden · Dark · Failure suites all PASS** (declaration→assignment→persistence→replay verified; missing/retired/duplicate/unknown-role explicit and attributable; identity issuance, role fabrication, authority leakage, authentication behaviour all refused). **Findings**: M-B3-2-F1 Governance-Fact Posture ACCEPTED (no credential semantics); M-B3-2-F2 Replayability ACCEPTED; M-B3-2-F3 No Authentication Leakage ACCEPTED — the WS-S boundary remains intact. Workstream position: **M-B3-1 · M-B3-2 both COMPLETE · ACCEPTED** within WS-B-3 Roles & Permissions Foundation Realisation. Authority observation: M-B3-1 answered *What roles exist?*; M-B3-2 answered *Who currently holds them?* — the first complete governance-role vocabulary and assignment model within the Understanding Layer, with **Role ≠ Credential ≠ Authentication ≠ Authority preserved**. Determination recorded: **Role Records = Realised · Role Assignment = Realised** for the Understanding Layer. **Authorisation: M-B3-3 Authority Bindings** — where role assignment begins to connect to governance operations (execution awaits the M-B3-3 commissioning addendum per standing pattern). Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: act transmission.

## 85. WS-B-3 COMMISSION ADDENDUM-03 FILED — M-B3-3 AUTHORITY BINDINGS COMMISSIONED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01 ADDENDUM-03 filed verbatim** at `ECOS-F/` (slot verified free) — **M-B3-3 Authority Bindings COMMISSIONED.** Purpose: bind Declared Governance Roles and Attributed Role Assignment Records to governing operational authority — answering *What may a role do?* without answering *Who authenticated / Who logged in / How was identity verified?* (WS-S concerns, explicitly out of scope). Core principle adopted: **Authority = Governance Constraint**, not Credential Possession — continuing the established pattern Provider ≠ Authority · Confidence ≠ Authority · Identity ≠ Authority · Role ≠ Authority; authority exists only after **Governance Evaluation**. Authority Binding Model: a binding answers *Which role may perform which operation?* and nothing more — it shall not answer who may see information, who is authenticated, who is trusted, or who owns identity. **Scope**: Authority Bindings · Governance Operation Bindings · Role Standing Evaluation · Replayable Authority Decisions; non-scope: authentication · authorisation tokens · user stores · credentials · session management · delegation · capability grants. **Deliverables WS-B3-M3-D1..D6**: Governance Operation Catalogue · Role Authority Binding Matrix · Authority Evaluation Rules · Replayable Authority Decision Model · Authority Audit Report · Authority Binding Verification Report. **§6 Operation Categories** requiring explicit classification: Governance Operations (Review · Approve · Promote · Reject · Retire · Escalate) · Runtime Operations (Create Event · Create Candidate · Create Engram Candidate · Replay · Re-Evaluate) · Administrative Operations (Role Assignment · Role Revocation · Role Retirement). **Explicit non-goals**: no permission grants · access tokens · capability tokens · ACL models · requester-evaluated access · authentication decisions. **Acceptance AC-B3-3-1..10** (bindings replay correctly · attributable · auditable · role assignment distinct from authority · authority distinct from authentication and trust · provider identity never becomes authority · confidence never becomes authority · authority decisions reconstructable from persisted records · no requester-evaluated access path). **Test suites mandated**: Golden RAT-B3-3-1..5 (valid governance operation · valid review decision · valid promotion decision · authority replay · audit reconstruction); Dark RAT-B3-3D-1..3 (role exists no binding → refused · binding exists assignment missing → refused · historic authority replay → decision replayed); Failure RAT-B3-3F-1..4 (provider/confidence/authentication authority leakage refused · capability-grant behaviour not implemented). Authority intent: M-B3-1 answered *What roles exist?*; M-B3-2 answered *Who holds them?*; M-B3-3 answers *Which governance actions may those roles participate in?* — governance authority to become Declared · Attributed · Replayable · Auditable without roles, authentication, trust, confidence or provider identity collapsing into one another. Filing UNCOMMITTED (rides the next preservation grant). **M-B3-3 execution authorised — implementation commenced.** No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: act transmission.

## 86. WS-B-3 M-B3-3 AUTHORITY BINDINGS EXECUTED — VERIFICATION REPORT ISSUED · COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **M-B3-3 Authority Bindings EXECUTED** under AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01 ADDENDUM-03 — Declared Governance Roles + Attributed Role Assignment Records bound to governing operational authority under the adopted core principle **Authority = Governance Constraint, never Credential Possession**, continuing Provider ≠ Authority · Confidence ≠ Authority · Identity ≠ Authority · Role ≠ Authority. Contract amendment: **FB-GOVERNANCE-AUTHORITY-BINDING** class added (`fb-governance-trust-bridge.yaml`, family 9→10; INV-1..7 = declared governance constraint · consistency · constraint-only · distinction preservation · roles never decide meaning · lineage survives replay · IR-1; staging CCR-STAGE-45; derived-doctrine ADR-0124 + ADR-0136 D-3/D-4/D-11) with **Register revision 16→17** (9 generated fixtures `fb-governance-authority-binding-*.yaml`; registergen/behaviourgen regen both OK). Contract design decision: **NO Operation-Category contract field** — the ADDENDUM-03 §6 category classification (Governance/Runtime/Administrative) is carried by the governance operation catalogue and prose; the binding answers *Which role may perform which operation?* and nothing more (§4). Operator surface: `craftGovernanceAuthorityBinding` with typed ET-1 refusals in disclosed precedence order — empty Role · role outside the closed ADR-0124 set (E-ENUM-MEMBERSHIP) · empty Operation · operation outside the **closed 14-operation catalogue** transcribed verbatim from ADDENDUM-03 §6 (Review · Approve · Promote · Reject · Retire · Escalate · Create Event · Create Candidate · Create Engram Candidate · Replay · Re-Evaluate · Role Assignment · Role Revocation · Role Retirement) · **non-empty ProviderIdentity refused (RAT-B3-3F-1)** · **non-empty Confidence refused (RAT-B3-3F-2)** — leakage checks deliberately precede the RoleRef carriage check so the leak itself is the refused condition — then empty BoundBy · empty BindingBasis · empty Declared Role ref; deterministic `BoundAt` (declaredRoleCanonicalInstant, never wall-clock). Faithful carriage via local `authorityBindingObject` (engramObject/roleAssignmentObject precedent — generated type renders RecordReference as scalar string). Session guard: `authorityBindingGuard` after the role-assignment block — blank RoleRef defers to craft · unresolvable Declared Role ref → FF-4 typed refusal · Role Retired (DEL-3 defence-in-depth, disclosed unreachable — role retirement not commissioned) · role consistency divergence (INV-2) · `requireNoActiveDuplicateBinding` — one ACTIVE binding per (Role, Operation) pair (ADR-0133 D-9; pair-scoped positive control pinned). **Authority evaluation surface (`internal/operator/authority.go`)**: `EvaluateAuthority(assignee, operation)` — unknown op → ET-1 · no active assignment → REFUSED (RAT-B3-3D-2) · assignment without ACTIVE binding → REFUSED (RAT-B3-3D-1) · else AUTHORISED disclosing consulted AssignmentRef + BindingRef; **AuthorityDecision is timestamp-free and pure over the persisted estate** — authorised and refused decisions both replay byte-identically from persisted records alone (AC-B3-3-9; INV-6; D4 deliverable). UPS-9 Update refusal pinned with a fully well-formed request (bindings immutable once persisted). Verification report filed (lattice `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-3-M-B3-3-authority-binding-verification.md`) with deliverables **M-B3-3-D5 authority-audit-report.md** and **M-B3-3-D6 authority-binding-verification-report.md** (M-B3-2 precedent: D1 catalogue · D2 binding matrix · D3 evaluation rules · D4 decision model documented in-receipt): **17 pinned tests** golden/dark/failure ALL PASS — RAT-B3-3-1..5 (governance operation · review decision · promotion decision incl. unbound-operation scope refusal · authority replay ×3 · audit reconstruction from a fresh session) · RAT-B3-3D-1..3 (no-binding refused · no-assignment refused · refused decision replays identically) · RAT-B3-3F-1..4 (provider leakage refused · confidence leakage refused · authentication content absent · capability-grant not implemented); absence proofs AC-B3-3-5..10 (no authentication surface · no trust verdict · provider/confidence never authority · DM-9 AST scan PASS unchanged). Revision-17 sweep disclosed in full (9 RegisterRevision pins incl. the layer_test test-local pin · 6 corpus indexes ×3 enforced surfaces · hand-authored rep-doc fixtures 16→17 with stale-revision doc retained at 13 · inline test literals · semantic counts re-derived from failure messages: classes 48→49 · implemented 47→48 · invariants 334→341 · DOCTRINE-BOUND 282→288 · IDENTITY 38→39 · direct-eval 52→53 · matrix rows 334→341 · behaviour corpus continuity 49/48/1 · prose pins across lifecycle/understanding/reeval/fidelity/assessment/determination/registry/addressing/operator-exportimport/registergen/cmd surfaces). **Gates ALL GREEN** (38 pkgs PASS · full `-race` PASS · vet clean · gofmt 2 pre-existing baseline flags · `registergen -verify` PASS empty-diff · `behaviourgen -verify` PASS empty-diff 0 orphans · DM-9 test PASS). **M-B3-3 COMPLETE · REVIEW-READY — awaiting Authority disposition before M-B3-4 Operation Permissions.** Filing UNCOMMITTED. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: session-log §86.

## 87. M-B3-3 DISPOSITION FILED — PASS · COMPLETE · ACCEPTED · M-B3-4 AUTHORISED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-3-M-B3-3-DISPOSITION-01 filed verbatim** at `ECOS-F/` — **PASS**; **M-B3-3 Authority Bindings COMPLETE · ACCEPTED.** **Deliverables D1..D6 all PASS** — Governance Operation Catalogue (compliant with **Option C Foundation-Only Implementation**, consistent with the governance-first architecture review); Role Authority Binding Matrix (Declared · Attributed · Replayable · Auditable — governance records, never authentication artefacts); Authority Evaluation Rules (**Authority = Governance Evaluation, not Role Possession** — roles participate in governance evaluation, never become authority themselves); Replayable Authority Decisions (reconstructable from persisted records and governance lineage); Authority Audit Report (no authority fabrication, mutation or leakage); Authority Binding Verification (all acceptance and replay requirements verified). **AC-B3-3-1..10 all SATISFIED** (replay correctly · attributable · auditable · role assignment distinct from authority · authority distinct from authentication · authority distinct from trust · provider identity never authority · confidence never authority · decisions reconstructable · no requester-evaluated access path). **RAT-B3-3-1..5 golden · RAT-B3-3D-1..3 dark · RAT-B3-3F-1..4 failure all PASS** (authority/confidence/authentication leakage and capability-grant behaviours correctly refused). **Findings**: M-B3-3-F1 Governance Constraint Model ACCEPTED (Governance Constraint, not Credential Possession); M-B3-3-F2 Separation Preservation ACCEPTED (Role · Identity · Trust · Confidence · Authority · Authentication preserved as separate concerns); M-B3-3-F3 WS-S Boundary ACCEPTED (no authentication, identity-provider, delegation or encryption functionality entered the runtime). **Runtime determination**: Declared Roles = Operational · Role Assignment = Operational · Authority Binding = Operational · Authority Replay = Operational within the governance plane of the Understanding Layer. Workstream position: **M-B3-1 · M-B3-2 · M-B3-3 all COMPLETE · ACCEPTED** within WS-B-3. Authority observation: M-B3-3 answers the third foundational question — *Which governance actions may they participate in?* — without authentication, identity issuance, trust evaluation or authorisation-token semantics; **the Option-C architecture review recommendation is confirmed correct**. Determination recorded: **Role Records = Realised · Role Assignment = Realised · Authority Bindings = Realised**. **Authorisation: M-B3-4 Operation Permissions** — governance-authority bindings become concrete operational permissions. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: act transmission.

## 88. WS-B-3 COMMISSION ADDENDUM-04 FILED — M-B3-4 OPERATION PERMISSIONS COMMISSIONED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01 ADDENDUM-04 filed verbatim** at `ECOS-F/` (slot verified free) — **M-B3-4 Operation Permissions COMMISSIONED**: the final foundational element of the WS-B-3 Option-C model — **Role → Role Assignment → Authority Binding → Operation Permission** — establishing *What governance operations a role may participate in* using the already-realised Role Records · Role Assignments · Authority Bindings estate, without establishing authentication · trust · identity providers · user stores · delegation · capability grants (WS-S concerns). **Core constraint re-adopted as a hard implementation rule**: **Permissions attach to operations; permissions never attach to meaning** — permissible operations include Review · Approve · Promote · Reject · Assign Role · Retire Role · Escalate; impermissible surfaces include Interpret · Classify Truth · Alter Confidence · Change Meaning · Change Visibility. **Permission model**: a permission answers *May this assigned role participate in this governance operation?* — nothing more; Declared · Attributed · Replayable · Auditable and never Credential-Based · Session-Based · Authentication-Based. **Deliverables WS-B-3-M4-D1..D6**: Operation Permission Catalogue · Role → Permission Matrix · Permission Evaluation Rules · Permission Replay Model · Permission Audit Report · Permission Verification Report. **§6 Operation Categories** to classify against: Governance Operations (Review · Approve · Promote · Reject · Escalate · Retire) · Administration Operations (Create Role · Assign Role · Revoke Role · Retire Role) · Runtime Operations (Replay · Re-Evaluate · Candidate Creation · Engram Construction · Understanding Generation) — where appropriate. **Explicit non-goals**: no ACLs · capability tokens · authentication checks · passwords · user directories · API keys · OAuth · OpenID · trust scores. **Acceptance AC-B3-4-1..10** (replayable · attributable · auditable · operation-scoped · never influence meaning/confidence/interpretation · separate from authentication · separate from trust · no requester-evaluated access path). **Test suites mandated**: Golden RAT-B3-4-1..5 (role with permission may participate · replay reproduces permission assignment · audit reconstructs permission lineage · authority binding and permission remain consistent · operation trace reconstructable); Dark RAT-B3-4D-1..3 (role exists but no permission → participation refused · permission exists but role assignment absent → participation refused · historic permission replay → permission state reproduced); Failure RAT-B3-4F-1..5 (influence confidence → refused · influence interpretation → refused · authenticate → refused · capability-token behaviour → refused · **permission grants authority directly → refused — authority remains governance-evaluated**). **§12 Verification checklist**: Governance (role bindings replay · permission bindings replay · audit chain complete · no authority fabrication) · Runtime (permissions operation-scoped · meaning untouched · confidence untouched · interpretation untouched) · Architecture (WS-S boundary preserved · no authentication · no trust mechanism · no identity-provider dependency). Authority intent: M-B3-1 answered *What roles exist?* · M-B3-2 answered *Who holds them?* · M-B3-3 answered *Which governance actions may they participate in?* · **M-B3-4 answers *How is participation recorded and constrained?*** — permissioning to become Declared · Attributed · Replayable · Auditable without becoming authentication, trust, capability grants or governance authority itself; the outcome completes the operation-level permission foundation required before final WS-B-3 acceptance. Filing UNCOMMITTED (rides the next preservation grant). **M-B3-4 execution authorised — implementation commenced.** No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: act transmission.

## 89. WS-B-3 M-B3-4 OPERATION PERMISSIONS EXECUTED — VERIFICATION REPORT ISSUED · COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **M-B3-4 Operation Permissions EXECUTED** under AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01 ADDENDUM-04 — completing the final foundational element of the WS-B-3 Option-C model **Role → Role Assignment → Authority Binding → Operation Permission** under the hard implementation rule **Permissions attach to operations; permissions never attach to meaning** (BP-3/BP-4). Contract amendment: **FB-GOVERNANCE-OPERATION-PERMISSION** class added (`fb-governance-trust-bridge.yaml`, family 10→11; INV-1..7 = declared governance fact · consistency · constraint-only · distinction preservation · permissions never decide meaning · lineage survives replay · IR-1; staging CCR-STAGE-46) with **Register revision 17→18** (9 generated fixtures `fb-governance-operation-permission-*.yaml`; registergen then behaviourgen regen, both OK). Catalogue vocabulary mapping disclosed: ADDENDUM-04 §6 names Administration as "Create Role · Assign Role · Revoke Role · Retire Role" — the **ratified closed 14-operation catalogue wins** (those administrative acts carried by Role Assignment · Role Revocation · Role Retirement), disclosed rather than silent. Operator surface: `craftGovernanceOperationPermission` with typed ET-1 refusals in disclosed precedence order — empty Role · role outside the closed ADR-0124 set · empty Operation · operation outside the closed catalogue · **non-empty ProviderIdentity refused ("never a provider authority grant")** · **non-empty Confidence refused ("permissions never influence")** — leakage checks deliberately precede the RoleRef/BindingRef carriage checks so the leak itself is the refused condition — then empty PermittedBy · empty PermissionBasis · empty Declared Role ref · empty Authority Binding ref; deterministic `PermittedAt` (canonical corpus instant, never wall-clock — ADR-0136 D-11). Faithful carriage via local `permissionObject`. Session guard: `operationPermissionGuard` — unresolvable Declared Role / Authority Binding refs → typed refusals · role consistency at **two hops** (permission Role checked against the declared role record AND the referenced binding's Role; Operation against the binding's Operation — both hops exercised) · `requireNoActiveDuplicatePermission` — one ACTIVE permission per (declared role, operation) pair (ADR-0133 D-9; pair-scoped positive control pinned); retired-chain refusals (DEL-3) defence-in-depth, disclosed unreachable (role/binding retirement not commissioned). **Participation evaluation surface (`internal/operator/permission.go`)**: `EvaluateParticipation(assignee, operation)` — unknown op → ET-1 · no active role assignment → REFUSED (RAT-B3-4D-2) · no ACTIVE permission realising an ACTIVE binding for the pair → REFUSED (RAT-B3-4D-1) · else AUTHORISED disclosing consulted AssignmentRef + BindingRef + PermissionRef; **ParticipationDecision is timestamp-free and pure over the persisted estate** — authorised and refused decisions both replay byte-identically from persisted records alone (AC-B3-4-1; INV-6). **EvaluateAuthority deliberately unchanged (M-B3-3 pinned)**: a permission grants no authority directly — both evaluations refuse without an active assignment (RAT-B3-4F-5). UPS-9 Update refusal pinned with a fully well-formed request (permissions immutable once persisted). Verification report filed (lattice `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-3-M-B3-4-operation-permission-verification.md`) with deliverables **M-B3-4-D5 permission-audit-report.md** (audit determinations A1..A10: no fabrication · no mutation · no evaluation fabrication · no decision mutation · no provider leakage · no confidence leakage · no authentication/capability · no duplicate ambiguity · no meaning authority · lineage integrity) and **M-B3-4-D6 permission-verification-report.md** (§12 checklist · RAT matrix · AC disposition · gates · generated-layer verification · DEL-3 disclosure) — D1 catalogue · D2 matrix · D3 evaluation rules · D4 decision model documented in-receipt per M-B3-2/M-B3-3 precedent: **19 pinned tests** golden/dark/failure ALL PASS — RAT-B3-4-1..5 (participation · replay ×3 · audit reconstruction from a fresh session · two-hop binding-permission consistency · operation trace) · RAT-B3-4D-1..3 (no permission refused · permission-without-assignment refused · refused decision replays identically) · RAT-B3-4F-1..5 (confidence influence refused · no interpretation influence · authentication content absent · capability-token not implemented · **permission grants no authority directly**); supplementary dark pins: unknown operation · missing RoleRef/BindingRef · 10-case carriage/leakage table · duplicate-permission refusal. Revision-18 sweep disclosed in full (9 RegisterRevision pins incl. the layer_test test-local pin · 6 corpus indexes ×3 enforced surfaces, 5 headers intentionally retain baseline prose · hand-authored rep-doc fixtures 17→18 with stale-revision doc retained at 13 · inline test literals · semantic counts re-derived from failure messages: classes 49→50 · implemented 48→49 · invariants 341→348 · DOCTRINE-BOUND 288→294 · IDENTITY 39→40 · direct-eval 53→54 · behaviour corpus continuity 50/49/1). **Gates ALL GREEN** (38 pkgs PASS · full `-race` PASS · vet clean · gofmt 2 pre-existing baseline flags · `registergen -verify` PASS empty-diff · `behaviourgen -verify` PASS empty-diff 0 orphans · DM-9 test PASS). **M-B3-4 COMPLETE · REVIEW-READY — awaiting Authority disposition before M-B3-5 Replay & Audit Verification.** Filing UNCOMMITTED. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: session-log §89.

## 90. M-B3-4 DISPOSITION FILED — PASS · COMPLETE · ACCEPTED · M-B3-5 AUTHORISED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-3-M-B3-4-DISPOSITION-01 filed verbatim** at `ECOS-F/` — **PASS**; **M-B3-4 Operation Permissions COMPLETE · ACCEPTED.** **Deliverables D1..D6 all PASS** — Governance Operation Catalogue (closed governance-operation vocabulary realised; permissions attach to Review · Approve · Promote · Reject · Retire · Escalate · Administrative Operations · Runtime Operations, operation-scoped as commissioned); Role → Permission Matrix (Declared · Attributed · Replayable · Auditable, bounded by authority bindings); Permission Evaluation Rules (**Assignment + Binding + Permission = Participation** — consultative · replayable · deterministic); Permission Replay Model (participation decisions replayable from persisted records alone); Permission Audit Report (no authority fabrication · provider leakage · confidence leakage · authentication leakage · capability behaviour); Permission Verification (all mandated acceptance criteria and verification categories satisfied). **AC-B3-4-1..10 all SATISFIED** (replay correctly · attributable · auditable · operation-scoped · never meaning/confidence/interpretation · separate from authentication · separate from trust · no requester-evaluated access path). **Golden RAT-B3-4-1..5 · Dark RAT-B3-4D-1..3 · Failure RAT-B3-4F-1..5 all PASS.** **Findings**: M-B3-4-F1 Operation-Scoped Permissioning ACCEPTED (permissions attach to operations, not meaning); M-B3-4-F2 Governance Constraint Model ACCEPTED (Governance Constraint, never Credential/Grant/Capability Token); M-B3-4-F3 WS-S Separation ACCEPTED (no authentication, identity-provider, trust or encryption entered the runtime). **Runtime determination**: Role Records = Operational · Role Assignment = Operational · Authority Binding = Operational · Operation Permissions = Operational within the governance plane. Authority observation: M-B3-4 completes the final operational layer of the Option-C model — M-B3-1 *What roles exist?* · M-B3-2 *Who holds them?* · M-B3-3 *Which governance actions may they participate in?* · M-B3-4 *How is that participation constrained and evaluated?* — without authentication, trust evaluation, capability grants or requester-evaluated access. Determination: **Role Records = Realised · Role Assignment = Realised · Authority Binding = Realised · Operation Permissions = Realised** for the governance foundation layer. **M-B3-1 · M-B3-2 · M-B3-3 · M-B3-4 all COMPLETE · ACCEPTED** within WS-B-3. **Authorisation: M-B3-5 Replay & Audit Verification** — the final technical verification milestone before workstream acceptance. Filing UNCOMMITTED. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: session-log §90.

## 91. WS-B-3 COMMISSION ADDENDUM-05 FILED — M-B3-5 REPLAY & AUDIT VERIFICATION COMMISSIONED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01 ADDENDUM-05 filed verbatim** at `ECOS-F/` (slot verified free) — **M-B3-5 Replay & Audit Verification COMMISSIONED**, the final technical verification milestone of WS-B-3. Purpose: not new capability — prove that the complete **Role · Assignment · Authority Binding · Operation Permission** estate is **Replayable · Auditable · Attributable · Deterministic · Governable** using persisted records alone. **Scope**: review and verify M-B3-1 · M-B3-2 · M-B3-3 · M-B3-4 collectively; **introduces No New Contract · No New Runtime Behaviour · No New Governance Mechanism.** **Core questions B35-Q1..Q6**: role lineage replayed? · assignment lineage replayed? · authority lineage replayed? · permission lineage replayed? · participation decisions reconstructed from persisted records alone? · entire governance chain audited without external state? **Deliverables WS-B-3-M5-D1..D7**: Role Replay Verification Report · Role Assignment Replay Verification Report · Authority Binding Replay Verification Report · Permission Replay Verification Report · Governance Chain Audit Matrix · WS-B-3 Replay & Audit Report · **Role & Permission Reference Catalogue (D7 — mandatory input to future workstreams)**. **Governance Trace Matrix**: Role → Assignment → Authority Binding → Operation Permission → Participation Decision for every replay example, each hop identifying Identity · Attribution · Timestamp · Lineage · Source Determination where available. **Golden RAT-B3-5-1..8** (role replay · assignment replay · authority binding replay · permission replay · participation decision replay · governance chain replay · cross-provider replay equivalence · governance lineage reconstruction) · **Dark RAT-B3-5D-1..4** (retired role replay · retired assignment replay · refused participation replay · missing governance link replay) · **Failure RAT-B3-5F-1..5** (lineage corruption → replay refuses · authority fabrication → detected · permission mutation → detected · role assignment mutation → detected · authentication semantics appear → refused). **AC-B3-5-1..10** (role/assignment/authority/permission replay complete · participation decisions replayable · governance chain auditable · no lineage gaps · no authority fabrication · no requester-evaluated access path · WS-S boundary intact). **D7 Reference Catalogue required sections**: A Governance Roles (Role · Purpose · Governing Determination · Typical Use — Knowledge Curator · Reviewer · Approver · Collection Owner · Governance Officer · Administrator plus any additional realised roles) · B Operation Permissions (Permission · Operation · Description · Governance Impact — every catalogue operation) · C Role → Permission Matrix (Granted · Denied · Conditional where applicable) · D **New Role Creation Guide** (how is a new role defined/assigned/bound/permissioned; what must be replayable and auditable — future programme work shall introduce new governance roles **without modifying foundational contracts**). Acceptance gate: all deliverables + all RAT-B3-5-* + Dark + Failure tests pass + catalogue and role-creation guide complete + governance chain fully replayable and auditable. Authority intent: on M-B3-5 completion the programme can answer *What roles exist? Who holds them? What may they do? Why may they do it? How can their actions be audited?* — the catalogue to become the canonical reference for WS-C · WS-D · WS-E · WS-S. **M-B3-5 execution authorised — implementation commenced.** Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: act transmission.

## 92. WS-B-3 M-B3-5 REPLAY & AUDIT VERIFICATION EXECUTED — COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **WS-B-3 M-B3-5 Replay & Audit Verification EXECUTED** under AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01 ADDENDUM-05 — the final technical verification milestone of WS-B-3, introducing **No New Contract · No New Runtime Behaviour · No New Governance Mechanism** (verification only; register remains at revision 18; no registergen/behaviourgen regeneration required or performed). The complete Option-C governance chain **Role → Role Assignment → Authority Binding → Operation Permission → Participation Decision** proven **Replayable · Auditable · Attributable · Deterministic · Governable** using persisted records alone. Test estate `lattice/internal/operator/governance_replay_audit_test.go` — **17 test functions, one per mandated acceptance test, ALL PASS**: Golden RAT-B3-5-1..8 (role · assignment · authority binding · permission · participation decision · governance chain · **cross-provider replay equivalence** — provider identity refused at authority-bearing craft surfaces, never in the attribution carriage (byte-identical role/assignment crafts modulo declared identity), filesystem → sqlite import replays the decision identically · **governance lineage reconstruction** — hop-by-hop from persisted documents alone) · Dark RAT-B3-5D-1..4 (retired role replay + DEL-3 refusal · retired assignment replay + refused participation · refused participation replay (RAT-B3-4D-1 posture) · missing governance link — retired binding severs the permission's link, refusal replays, DEL-3 refusal against new permissions) · Failure RAT-B3-5F-1..5 (**lineage corruption** — two retirement records binding one identity seeded through the raw certified store (TestReadPathConflictDetection precedent), detected at two tiers: session construction (topology enumeration) AND the read path (repository Layer.CurrentOf) both refuse typed F11-DEL-CONFLICT (INV-11-3), replay never resolves arbitrarily · authority fabrication — binding update without Supersedes refused, UPS-9 · permission mutation — UPS-9 · assignment mutation — UPS-9 · **authentication semantics** — no forbidden authentication/credential/capability content in any persisted governance document; ProviderIdentity leak refused; Confidence leak refused at the permission surface). **Core questions answered**: B35-Q1..Q4 YES (per-class lineage replays byte-identically from persisted records alone, including retirement and refusal states — D1..D4) · B35-Q5 YES (authorised AND refused ParticipationDecisions struct-equal across fresh sessions and across store providers; consulted AssignmentRef/BindingRef/PermissionRef disclosed and verified against the persisted chain) · B35-Q6 YES (entire chain audited without external state — D5 Governance Chain Audit Matrix: every hop discloses Identity · Attribution · Timestamp · Lineage · Source Determination; chain-level invariants determinism · provider invariance · refusal auditability · fail-closed corruption detection · immutability via UPS-9). **AC-B3-5-1..10 all SATISFIED.** Deliverables filed (lattice `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`): milestone receipt + **D1..D4 replay verification reports** (per-class, incl. retirement and failure postures) + **D5 governance-chain-audit-matrix.md** + **D6 replay-and-audit-report.md** + **D7 role-permission-reference-catalogue.md** — Sections A Governance Roles (closed ADR-0124 set: Knowledge Curator · Reviewer · Approver · Collection Owner · Governance Officer · Administrator) · B Operation Permissions (closed 14-op catalogue) · C Role → Permission Matrix (**disclosed posture: bindings + permissions are per-pair governance records authored by governance acts, not static configuration — the runtime declares no default matrix, invents no binding surface, grants no authority**) · D **New Role Creation Guide** — roles are a CLOSED vocabulary (E-ENUM-MEMBERSHIP pinned): a new role enters only via register revision under commissioned governance, then declare → assign → bind → permission, inheriting the mandatory replay/audit surfaces; future WS-C/D/E/S work introduces roles **without modifying foundational contracts**. **Disclosures**: (1) RAT-B3-5D-1/-2 retirement exercises the repository tombstone carrier (Layer.Retire) with the target class's full governance carriage at test level — the operator retire surface still does not supply governance carriage for governance classes (M-B3-1 D4 disclosure stands); existing runtime surface, no new runtime behaviour. (2) RAT-B3-5F-1 seeds corruption through the raw certified store surface — the layer's admission surface refuses retirement markers (DEL carrier rule); the raw/layer asymmetry is exactly what read-path conflict detection exists to catch. **Gates ALL GREEN**: 17/17 M-B3-5 tests PASS · `go vet ./...` clean · gofmt 2 pre-existing baseline flags · `go test ./...` 38 pkgs PASS · full `-race` PASS · DM-9 PASS · `registergen -verify` PASS empty-diff · `behaviourgen -verify` PASS empty-diff 0 orphans. **M-B3-5 COMPLETE · REVIEW-READY — awaiting Authority disposition before M-B3-6 Roles & Permissions Acceptance.** Filing UNCOMMITTED. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: session-log §92.

## 93. M-B3-5 DISPOSITION FILED — PASS · COMPLETE · ACCEPTED · M-B3-6 AUTHORISED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-3-M-B3-5-DISPOSITION-01 filed verbatim — PASS**; **M-B3-5 Replay & Audit Verification COMPLETE · ACCEPTED.** Deliverables D1..D7 all PASS — Role Replay Verification · Role Assignment Replay Verification · Authority Binding Replay Verification (bindings replay correctly and preserve governance intent without mutation) · Permission Replay Verification (evaluations replay identically from persisted records, operation-scoped behaviour preserved) · Governance Chain Audit Matrix (**Role → Assignment → Authority Binding → Operation Permission → Participation Decision** reconstructable and auditable) · Replay & Audit Report (consistency across persistence, replay and governance evaluation surfaces) · **D7 Role & Permission Reference Catalogue — accepted as the canonical WS-B-3 reference baseline** (role catalogue · permission catalogue · governance mapping · new-role creation guide). **AC-B3-5-1..10 all SATISFIED** — role/assignment/authority/permission replay complete; participation decisions replay correctly; governance chain auditable; no lineage gaps; no authority fabrication; no requester-evaluated access path; WS-S boundary preserved. Findings: F1 Replay Fidelity (governance replay model deterministic and replay-faithful) · F2 Auditability (complete governance chain reconstructable from persisted records) · F3 WS-S Boundary Preservation (no authentication, trust, delegation or encryption concerns entered the estate) — all ACCEPTED. **Runtime determination: Role Replay = Operational · Assignment Replay = Operational · Authority Replay = Operational · Permission Replay = Operational · Governance Audit = Operational** for the governance foundation layer. **M-B3-1 · M-B3-2 · M-B3-3 · M-B3-4 · M-B3-5 all COMPLETE · ACCEPTED** within WS-B-3. **Authority observation: the most important result of M-B3-5 is not replay — it is reconstructability**: the governance layer now answers **What role existed? Who held it? What authority existed? What permissions existed? Why was participation allowed?** through persisted records alone — the same architectural pattern successfully established for Identity · Attribution · Confidence · Understanding Events · Engrams earlier in F:15. **Authorisation: M-B3-6 Roles & Permissions Acceptance** — the final milestone of WS-B-3. Preservation alignment: future WS-B-3 Preservation Package (M-B3-1..M-B3-5 verification reports, governance matrices, audit reports, replay evidence and authority-binding artefacts). Filing UNCOMMITTED. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: session-log §93.

## 94. WS-B-3 COMMISSION ADDENDUM-06 + ADDENDUM-07 FILED — M-B3-6 ROLES & PERMISSIONS ACCEPTANCE COMMISSIONED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01 ADDENDUM-06 and ADDENDUM-07 filed verbatim** — commissioning **M-B3-6 Roles & Permissions Acceptance**, the final acceptance milestone of WS-B-3. ADDENDUM-06: **No new implementation · No new contract classes · No new governance mechanisms** — review and integrate M-B3-1..M-B3-5 collectively and determine whether the completed estate forms a coherent and replayable governance foundation. Acceptance questions **B36-Q1..Q6** — what roles exist / who holds a role / which governance actions may a role participate in / why was participation allowed, all from persisted records alone; can the entire governance chain be replayed and audited; has the WS-S boundary been preserved. Deliverables **M-B3-6-D1** Roles & Permissions Acceptance Review · **D2** Governance Explainability Assessment · **D3** Governance Replayability Assessment · **D4** Governance Auditability Assessment · **D5** WS-B-3 Closure Report · **D6** Roles & Permission Estate Reference (consolidated reference for WS-C · WS-D · WS-E · WS-S consumers). Governance Chain Matrix — **Role → Role Assignment → Authority Binding → Operation Permission → Participation Decision**, every hop Addressable · Attributed · Replayable · Auditable. **AC-B3-6-1..10** (chain replayable/auditable/attributable; no requester-evaluated access path; no authority fabrication; no authentication/user-provider/trust-exchange functionality; roles separate from authority; estate suitable for WS-C and WS-D consumption). ADDENDUM-07 mandates the four-category acceptance matrix: **Golden RAT-B3-6-G1..G5** (complete governance chain · cross-provider equivalence filesystem/sqlite/postgresql · governance audit reconstruction · participation trace · replay equivalence) · **Dark RAT-B3-6-D1..D5** (retired role · retired assignment · refused participation · explicit-none surfaces · historical governance chain) · **Failure RAT-B3-6-F1..F8** (role/assignment/authority/permission fabrication typed refusals · authentication behaviour · trust injection · provider authority leakage · confidence authority leakage) · **Integration RAT-B3-6-I1..I5** (full governance lifecycle · Understanding Event linkage · promotion boundary · multi-actor governance · end-to-end auditability) plus the **Verification Trace Matrix** mapping every acceptance criterion to a covering category. Workstream exit: Role Vocabulary · Role Assignment · Authority Bindings · Operation Permissions · Replay & Audit all **= Realised** with no unresolved governance-foundation concerns, placing WS-B-3 in position for formal workstream acceptance and preservation. Filing UNCOMMITTED. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: session-log §94.

## 95. M-B3-6 EXECUTED — 23-TEST ACCEPTANCE ESTATE PASS · D1..D6 FILED · COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **M-B3-6 Roles & Permissions Acceptance executed and filed** — the complete acceptance test estate `lattice/internal/operator/governance_acceptance_test.go` (**23 tests, all PASS**) validating the full Option-C governance foundation **Role → Role Assignment → Authority Binding → Operation Permission → Participation Decision** as a coherent whole per ADDENDUM-07: **Golden RAT-B3-6-G1..G5** — complete governance chain (every hop replayable as ACTIVE current record, attributable, auditable) · **cross-provider equivalence** (Filesystem + SQLite + PostgreSQL legs all executed, identical participation decision, no skip precondition recorded) · governance audit reconstruction (Role, Assignment, Binding, Permission, Decision all recoverable from persisted records alone) · participation trace (decision reason discloses principal · role · operation · assignment/binding/permission references; reproduces struct-identically in a fresh session) · replay equivalence (authorised AND refused decisions replay struct-identically). **Dark RAT-B3-6-D1..D5** — retired role replay (retirement disclosed, DEL-3 refusals surface) · retired assignment replay (historical context preserved, current participation refuses) · refused participation replay (rationale preserved and replaying) · explicit-none surfaces (absence preserved, no fabricated references) · historical governance chain replay (same hop lineage, same decision). **Failure RAT-B3-6-F1..F8** — role/assignment/authority/permission fabrication all **typed refusals**; authentication behaviour **refused** (no credential-like surface in any persisted governance document; evaluation never authenticates); trust injection **refused** (outcome derives exclusively from persisted governance records); provider authority leakage **refused** (provider identity refused outright at binding/permission craft surfaces); confidence authority leakage **refused** (no confidence carriage in any document). **Integration RAT-B3-6-I1..I5** — full governance lifecycle reconstructable after session close · Understanding Event/Engram Candidate/Replay linkage retains the governance chain · promotion boundary complete (Promote carries full chain; promoted record's Reviewed By / Approved By carriage persisted) · multi-actor governance (requester/reviewer/approver co-exist, attribution survives replay) · end-to-end auditability (accepted operation walked hop-by-hop with identity · attribution · timestamp · lineage). **Gates all PASS**: go vet ./... clean · gofmt (2 baseline flags only) · go test ./... · go test -race ./... · DM-9 ACA-3 scan (5 access-path surfaces, 0 governance-first identifiers) · registergen -verify PASS (empty diff) · behaviourgen -verify PASS (empty diff, 0 orphans). **Register remains revision 18 — no contract amendment, no regeneration, no generated fixture hand-edited; M-B3-6 introduces no new implementation, no new contract classes, no new governance mechanisms.** Deliverables filed in `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`: milestone receipt **WS-B-3-M-B3-6-acceptance.md** · **D1** Acceptance Review (governance chain matrix + Verification Trace Matrix covering every AC-B3-6-* criterion across Golden/Dark/Failure/Integration) · **D2** Governance Explainability Assessment (SATISFIED) · **D3** Governance Replayability Assessment (SATISFIED) · **D4** Governance Auditability Assessment (SATISFIED) · **D5** WS-B-3 Closure Report · **D6** Roles & Permission Estate Reference (consolidated for WS-C/D/E/S consumption). **B36-Q1..Q6 all YES**; **AC-B3-6-1..10 all SATISFIED**; WS-S boundary verified at every category. **M-B3-6 COMPLETE · REVIEW-READY — awaiting Authority disposition**; on acceptance WS-B-3 reaches COMPLETE · ACCEPTED and becomes eligible for the WS-B-3 Preservation Package. Filing UNCOMMITTED. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: session-log §95.

## 96. M-B3-6 DISPOSITION FILED — PASS · COMPLETE · ACCEPTED · WS-B-3 COMPLETE · ACCEPTED · WS-B FOUNDATION PROGRAMME COMPLETE · ACCEPTED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-3-M-B3-6-DISPOSITION-01 filed verbatim**
## 97. WS-B-3 PRESERVATION PACKAGE FILED + EXECUTED — WS-B-3 COMPLETE · ACCEPTED · PRESERVED · COMMIT `ECOS-F-15 WS-B-3 governance foundation realised` (lattice d165421) (COMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-3-PRESERVATION-01 filed verbatim** at `ECOS-F/` (slot verified free; APPROVED) and **executed** — receipt **AUTHORITY-ECOS-F-15-WS-B-3-PRESERVATION-RECEIPT-01** (EXECUTED · PASS) filed at `ECOS-F/`. Preservation scope executed in full: 7 authority acts (ARCHITECTURE-REVIEW-01 · M-B3-1..M-B3-6 dispositions) + commissioning addenda preserved; runtime evidence estates (M-B3-1 verification · M-B3-2 assignment · M-B3-3 authority binding · M-B3-4 permission verification + D5 audit + D6 verification · M-B3-5 replay & audit · M-B3-6 acceptance · M6-D6 Estate Reference) preserved at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`; governance reference artefacts (Role Catalogue · Role Assignment Model · Authority Binding Model · Operation Permission Catalogue · Governance Chain Matrix · Verification Trace Matrix) preserved. **Candidate transition ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE satisfied vacuously** — no M-B3/WS-B-3 candidate artefacts exist under `.fugue/work/tranche-candidates/ECOS-F-15/` (verified; disclosed per §27/WS-B-5 receipt precedents). **Fresh gates as preservation evidence (2026-12-04):** go vet PASS · go test ./... PASS (38 packages, zero failures) · registergen -verify PASS (empty diff) · behaviourgen -verify PASS (empty diff, 0 orphans); register remains revision 18. **Commit executed in both estates with the granted message verbatim — `ECOS-F-15 WS-B-3 governance foundation realised`: lattice d165421 (tree-wide whole-estate commit: 602 modified + 73 untracked — WS-B-3 implementation/fixture estate + register-revision-18 regeneration + WS-B-2 verification updates; refresh-236 whole-estate precedent, choice disclosed in receipt) and chorais (same message).** Preservation point refresh 258 per grant §6; manifest refreshes 240/241/243/245/246/248/251/254/255/257 verified present in the INDEX refresh log. Disclosure: this §97, the receipt, and §98 ride the same chorais commit (completeness beyond the grant's §§78–95 manifest list, which is preserved intact; WS-B-5 receipt precedent). **Determination recorded per grant §7: WS-B-3 Roles & Permissions Foundation Realisation — COMPLETE · ACCEPTED · PRESERVED.** No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: this entry; receipt.

## 98. WS-B CLOSURE REVIEW COMMISSIONED + EXECUTED — BR-D1..D5 PRODUCED · RECOMMENDATION: CLOSE WS-B · DISPOSITION RESERVED TO AUTHORITY (COMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-CLOSURE-REVIEW-01 filed verbatim** at `ECOS-F/` (slot verified free; COMMISSIONED; Foundation Review) and **executed** as review activity — report **`lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-B-closure-review-report.md`** filed with all five deliverables: **BR-D1 Foundation Capability Matrix** — eleven capabilities all **Realised** (Confidence · Identity · Attribution · Understanding Events · Replay · Engram Contract · Roles · Assignments · Authority Bindings · Operation Permissions · Governance Replay), shared Replayability · Auditability · Traceability properties, Option-C architecture, WS-S boundary preserved. **BR-D2 Dependency Closure Matrix** — **DG-01..DG-10 all CLOSED** (dispositions cited per gate; gate boards session-log §§1072/1211 region; DG-10 closed refresh 180). **BR-D3 Outstanding Concerns Register** — **no foundation blocker**; eleven non-blocking items recorded and routed: OC-1 COND-B1-A (RA-C1..C5 active, Authority-controlled) · OC-2/OC-3 COND-B1-B/C standing · OC-4 COND-B1-D (F-1..F-11 traceable until dispositioned) · OC-5 FAR-1..3 standing OPEN · OC-6 G-4 OPEN (corpus change act required) · OC-7 **WS-B-2 preservation completion pending** (records act, covered by the authorised WS-B Preservation Completion activity) · OC-8 WTW-3/WTW-4/G-3/G-7 semantics dispositioned · tracking retained · OC-9 routed FD items (FD-3/FD-5/FD-8/FD-7, CLI deferral) · OC-10 registry posture-cell staleness (disclosed, not self-healed) · OC-11 revision-18 standing rule. **BR-D4 WS-B Closure Assessment** — BR-1 YES (all five workstreams COMPLETE · ACCEPTED; Foundation Validation PASS FV-1..FV-6) · BR-2 YES (DG-06/07/09/10 closed; Engram contract complete; AC-B3-6-10 finds foundation suitable for WS-C/D/E/S consumption) · BR-3 YES (10/10 gates) · BR-4 no blocker · BR-5 YES with two disclosures (OC-7 preservation act; standing items must not be silently resolved). **BR-D5 Authority Recommendation: CLOSE WS-B** — all seven §5 closure predicates hold (Identity · Attribution · Roles · Permissions · Understanding Events · Replay · Engram Contract = Realised; no unresolved foundation blocker); recommended sequence: disposition → complete WS-B preservation → transition to **Understanding Behaviour Realisation** with WS-C dominant; WS-S planning artefacts per WS-S-SCOPING-DECLARATION-01 without affecting WS-C sequencing. **The recommendation is advisory — determination, closure and preservation of WS-B remain reserved to the ECOS Authority.** Report committed with the lattice estate under the preservation commit (d165421). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: this entry; closure review report.

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-3-M-B3-6-DISPOSITION-01 filed verbatim** at `ECOS-F/` (slot verified free; parent WS-B-3-COMMISSION-01; chain clean) — **PASS; M-B3-6 Roles & Permissions Acceptance COMPLETE · ACCEPTED.** **B36-Q1..Q6 all YES** — what roles exist (Declared Governance Roles persisted · replayable · attributable) · who holds a role (Role Assignment records — replayable governance-fact lineage) · which governance actions a role may participate in (Authority Bindings + Operation Permissions) · why participation was allowed (the complete **Role → Assignment → Authority Binding → Permission → Participation Decision** chain reconstructable) · the chain replayable and auditable · **the WS-S boundary preserved** (no authentication, identity-provider, trust-exchange, delegation or encryption functionality entered the implementation estate — fully aligned with **WS-S-SCOPING-DECLARATION-01** and the Architecture Review Option-C determination). **AC-B3-6-1..10 all SATISFIED** (chain replayable · auditable · attributable · no requester-evaluated access path · no authority fabrication · no authentication · no user-provider · no trust-exchange functionality · roles separate from authority · foundation suitable for consumption by WS-C/WS-D/WS-E/WS-S). Acceptance suites **Golden/Dark/Failure/Integration all PASS** (23-test estate, §95). Workstream position: **M-B3-1..M-B3-6 all COMPLETE · ACCEPTED → WS-B-3 Roles & Permissions Foundation Realisation COMPLETE · ACCEPTED.** Authority observation: the governance foundation exhibits the same **Replayability · Auditability · Traceability** properties already established for Identity · Attribution · Understanding Events · Confidence · Engrams within the Foundation Layer. **WS-B determination: WS-B-1 · WS-B-2 · WS-B-3 · WS-B-4 · WS-B-5 all COMPLETE · ACCEPTED → WS-B FOUNDATION PROGRAMME COMPLETE · ACCEPTED** (Roles = Realised · Assignments = Realised · Authority Bindings = Realised · Operation Permissions = Realised · Governance Replay = Realised for the Understanding Layer). **Authorisation received (disposition §9):** (1) **WS-B Closure Review**; (2) **WS-B Preservation Completion**; (3) **WS-C Perspective Execution Realisation preparation**; (4) **WS-S Security, Identity & Trust future planning artefacts preparation** as declared by WS-S-SCOPING-DECLARATION-01 — without affecting WS-C sequencing. Preservation alignment: this disposition joins the future WS-B-3 Preservation Package alongside M-B3-1..M-B3-6 review reports, governance matrices, replay evidence, authority-binding verification and role reference documentation. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **WS-B Closure Review → WS-B Preservation Completion; WS-C preparation; WS-S planning artefacts.**

## 99. WS-B CLOSURE DISPOSITION FILED — PASS · CLOSE WS-B ADOPTED · FOUNDATION ESTABLISHMENT CLOSED · UNDERSTANDING BEHAVIOUR REALISATION ADOPTED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-CLOSURE-DISPOSITION-01 filed verbatim** at `ECOS-F/` (slot verified free; parent review AUTHORITY-ECOS-F-15-WS-B-CLOSURE-REVIEW-01; chain Commission §96 → Review §98 → Disposition §99 unbroken) — **PASS; the Authority adopts the recommendation: CLOSE WS-B.** **Closure predicates all REALISED** (Identity · Attribution · Roles · Permissions · Understanding Events · Replay · Engram Contract). **Workstream disposition:** WS-B-1 COMPLETE · ACCEPTED · PRESERVED · WS-B-2 COMPLETE · ACCEPTED · WS-B-3 COMPLETE · ACCEPTED · WS-B-4 COMPLETE · ACCEPTED · PRESERVED · WS-B-5 COMPLETE · ACCEPTED · PRESERVED → **WS-B FOUNDATION PROGRAMME COMPLETE · ACCEPTED.** **Outstanding items:** OC-1..OC-11 accepted as **NON-BLOCKING**; all remain routed exactly as recorded (BR-D3 register unchanged). **Preservation direction (§5):** complete **WS-B Preservation Completion** — WS-B-2 Preservation · WS-B-3 Preservation (already executed under AUTHORITY-ECOS-F-15-WS-B-3-PRESERVATION-01, lattice d165421 / chorais 54cb32d1) · remaining propagation estate — under the appropriate preservation grants; **records activities, not foundation implementation activities.** Execution note: WS-B-2 preservation has **no preservation grant on record** — per commit discipline it awaits an Authority-issued WS-B-2 preservation grant (commit message granted at that point); this §99 and the closure-disposition act ride that grant. **Programme transition (§6):** **WS-B — Foundation Establishment — CLOSED**; **Understanding Behaviour Realisation adopted as the dominant phase of ECOS-F:15.** **Authorisation (§7):** **WS-C Perspective Execution Realisation** as the primary implementation workstream; WS-D Understanding Generation · WS-E Behaviour Realisation · WS-S Security, Identity & Trust confirmed as valid future programme activities (WS-S per WS-S-SCOPING-DECLARATION-01, companion-stream posture per Authority recommendation — future planning, not a WS-C blocker). **Authority observation:** the programme possesses Identity · Attribution · Replay · Understanding Events · Engrams · Roles · Permissions · Governance Participation as realised, accepted foundations; the principal question shifts from *How do we store understanding?* to *How do we execute understanding?* **WS-B — FOUNDATION LAYER — COMPLETE · ACCEPTED · CLOSED.** No tranche transition — ECOS-F:15 remains OPEN · ACTIVE; dominant phase now Understanding Behaviour Realisation. Next authorised activities: **WS-B-2 preservation grant (Authority) → WS-B preservation completion (executor)**; **WS-C commissioning preparation** (Authority act awaited). Filing UNCOMMITTED (rides the WS-B-2 preservation grant). Source: this entry; disposition act.

## 100. WS-B-2 PRESERVATION GRANT FILED + EXECUTED — WS-B-2 COMPLETE · ACCEPTED · PRESERVED · OC-7 CLEARED · COMMIT `ECOS-F-15 WS-B-2 identity and attribution realised` (COMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-2-PRESERVATION-01 filed verbatim** at `ECOS-F/` (slot verified free; APPROVED) and **executed** — receipt **AUTHORITY-ECOS-F-15-WS-B-2-PRESERVATION-RECEIPT-01** (EXECUTED · PASS) filed at `ECOS-F/`. Scope executed: authority acts (WS-B-2-COMMISSION-01 · ADDENDA-02..05 · M-B2-1..M-B2-6 dispositions) preserved; verification estates (identity · attribution · runtime enforcement · provider integration · replay attribution · acceptance — with all acceptance evidence and replay artefacts) preserved at lattice `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`; runtime evidence (implementation estates + supporting reports) preserved; state records (session-log · active-tranche · tranche-map · INDEX chain) preserved. **Candidate transition already satisfied** — both WS-B-2-related candidates (`DG-08-identity-attribution-determination-pack.md` · `WS-B-foundations-commission-draft.md`) already carry HISTORICAL-CANDIDATE retirement metadata; M-B2 estates were never ACTIVE-CANDIDATE (disclosed). **Fresh gates (2026-12-04):** go vet PASS · go test ./... PASS (38 packages, zero failures) · registergen -verify PASS empty-diff · behaviourgen -verify PASS empty-diff; register remains revision 18. **Commit `ECOS-F-15 WS-B-2 identity and attribution realised` (granted message verbatim) executed on chorais** — includes the pending §99 closure-disposition propagation estate (rode uncommitted per standing practice) plus this receipt; **lattice required no new commit** — the WS-B-2 implementation/verification/acceptance estates were already committed tree-wide at **d165421** (disclosed). **OC-7 (WS-B-2 preservation pending) CLEARED** — the final preservation debt from the WS-B Closure Review is removed. **Determination recorded per grant: WS-B-2 Identity & Attribution — COMPLETE · ACCEPTED · PRESERVED.** Disclosure: the grant's Programme Position lists WS-B-3 as the remaining preservation action — **WS-B-3 preservation is already executed** (AUTHORITY-ECOS-F-15-WS-B-3-PRESERVATION-01, lattice d165421 / chorais 54cb32d1, refresh 259); grant recommendation step 2 therefore already complete. No tranche transition. Source: this entry; receipt.

## 101. FINAL WS-B CLOSURE PRESERVATION RECEIPT ISSUED — WS-B FOUNDATION LAYER COMPLETE · ACCEPTED · CLOSED · PRESERVED (COMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-CLOSURE-PRESERVATION-RECEIPT-01** (EXECUTED · PASS) issued at `ECOS-F/` per the Authority's recommendation step 3 (AUTHORITY-ECOS-F-15-WS-B-2-PRESERVATION-01) and the Preservation Direction (AUTHORITY-ECOS-F-15-WS-B-CLOSURE-DISPOSITION-01 §5). **Foundation Layer preservation posture recorded:** WS-B-1 COMPLETE · ACCEPTED · PRESERVED · **WS-B-2 COMPLETE · ACCEPTED · PRESERVED** · **WS-B-3 COMPLETE · ACCEPTED · PRESERVED** · WS-B-4 COMPLETE · ACCEPTED · PRESERVED · WS-B-5 COMPLETE · ACCEPTED · PRESERVED → **WS-B FOUNDATION LAYER COMPLETE · ACCEPTED · CLOSED · PRESERVED.** **No preservation debt remains** against the Foundation Layer; OC-1..OC-6 and OC-8..OC-11 remain open · non-blocking · routed exactly as recorded. Commit chain of record: lattice **d165421** (all WS-B implementation/verification/acceptance estates, tree-wide) · chorais **54cb32d1** (WS-B-3 acts/receipt/propagation) · chorais this commit (granted WS-B-2 message: §99 closure-disposition estate + WS-B-2 receipt + this receipt). Final verification: fresh gates all PASS (38 packages · vet · registergen/behaviourgen -verify empty-diff); register revision 18; foundation capabilities Identity · Attribution · Roles · Permissions · Understanding Events · Replay · Engram Contract all **REALISED** (closure disposition §2); **DG-01..DG-10 all CLOSED**. **Programme position: Foundation Establishment CLOSED — Understanding Behaviour Realisation is the dominant phase of ECOS-F:15.** Authorised next activity: **WS-C Perspective Execution Realisation** as primary implementation workstream — **awaiting the Authority's WS-C commission**; WS-D · WS-E · WS-S remain valid future activities (WS-S per WS-S-SCOPING-DECLARATION-01, companion-stream posture). This receipt is a records artefact and creates no authority. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE. Source: this entry; receipt.

## 102. WS-C COMMISSIONED — PERSPECTIVE EXECUTION REALISATION · COMMISSION-01 + ADDENDUM-01 (MILESTONE ACCEPTANCE GATES) + ADDENDUM-02 (VERIFICATION TEST MATRIX) FILED VERBATIM (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01** and its **ADDENDUM-01 (WS-C Milestone Acceptance Gates)** and **ADDENDUM-02 (WS-C Verification Test Matrix)** filed verbatim at `ECOS-F/` (slots verified free; COMMISSION COMMISSIONED / ADDENDA ACTIVE). This is the first behaviour workstream of ECOS-F:15, authorised by the WS-B Closure Disposition §7: the Foundation Layer has been implemented, verified, validated, accepted and preserved; WS-C transforms **Perspective = Why** from a determined concept into an executable runtime capability — the first operational interpretation surface of the Understanding Layer. **Foundations consumed as fixed doctrine:** DG-01 Confidence Behaviour · DG-03 Understanding Events · DG-06 Perspective Semantics · DG-07 Lens Semantics · DG-08 Identity & Attribution · DG-09 Visibility · DG-10 Understanding Runtime — no closed DG determination reopened. **WS-C owns RS-3 Perspective Execution and RS-4 Initial Working Set Construction** from the DG-10 runtime model. **Workstream objective:** realise Perspective Execution · Initial Working Set Formation · Perspective-Weighted Confidence · Perspective Runtime Participation · Perspective Replayability · Perspective Attribution · Perspective Explainability — and demonstrate that Perspective materially changes runtime outcomes within determined constraints. **Deliverables WS-C-D1..D7** (Perspective Runtime Model · Initial Working Set Model · Perspective-Weighted Confidence Model · Perspective Replay Model · Perspective Explanation Model · Perspective Verification Report · Verification Traceability Matrix per ADDENDUM-02 §6). **Milestones M-C1-1..M-C1-5** (Perspective Runtime Infrastructure → Initial Working Set Formation → Perspective Confidence Application → Perspective Replay & Audit → Perspective Acceptance), each gated by ADDENDUM-01 acceptance questions and criteria; **no milestone may transition to COMPLETE · ACCEPTED without Golden/Dark/Failure/Integration tests all passing** (ADDENDUM-01 §3). **Core constraints PC-1..PC-3:** perspectives may influence Intent · Working Set · Importance · Interpretive Weight · Vocabulary Posture only; may never mutate knowledge or canonical confidence, override visibility or governance, or create assertions; execution remains replayable, attributable, deterministic where required. **Success criteria SC-C-1..C-7**; acceptance questions answerable through executable evidence rather than doctrine alone. **Disclosure (formatting normalisation):** the three acts were filed with markdown formatting normalised only (line-flow and heading whitespace tidied per the M-B3-6 filing precedent); all Act IDs, statuses, section numbering, milestone/AC/RAT identifiers and doctrinal content are verbatim — no substantive text touched. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Next authorised activity: **M-C1-1 Perspective Runtime Infrastructure execution** (RS-3). Source: this entry; the three filed acts; WS-B closure disposition §7 chain.

## 103. WS-C M-C1-1 PERSPECTIVE RUNTIME INFRASTRUCTURE EXECUTED — RS-3 REALISED · 12-TEST RAT-C1 ESTATE PASS · VERIFICATION REPORT FILED · COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **M-C1-1 Perspective Runtime Infrastructure executed** under AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01 (ADDENDUM-01 gates; ADDENDUM-02 matrix; DG-10 RS-3 owner WS-C-1) — the first execution-time interpretive surface of the Understanding Layer. **Implementation estate (all UNCOMMITTED):** new package `lattice/internal/perspective/` — `runtime.go` (FA-PERSPECTIVE class constant; six-state lifecycle closed set per ADR-0121 D-7; `Loaded` record+typed-reference+revision; `Executable()` governance floor — **only an Active perspective executes** (ADR-0121 D-9 transitions are governance acts); `Validate()` contract-surface conformance incl. DP-ID-A identity, non-empty Configuration/GovernanceRules/Scope, E-ENUM-MEMBERSHIP lifecycle, INV-1 + PC-2 reserved-directive floors; `Load()` surfacing the provider's ET-2 absence unchanged; `Resolve()` with **explicit-None posture** — nil reference resolves nil,nil, nothing fabricated (DG-06 DP-P9; ADR-0123 D-6; RAT-C1-D1), typed/locator-free boundary enforcement INV-8-20); `invoke.go` (`Invocation` — DP-ID-E mandatory RequestedBy/ExecutedBy, provider designation as provenance-only carriage DG-08 DP-ID-C, mandatory knowledge-state replay pin, optional reasoning-goal pin DP-P8; `LensStep` ordered lens-chain carriage in declared composition order F:4.4; `Execution` — **a condition, never a record: Invoke performs no store writes**; `ReplayPin` + deterministic SHA-256 configuration/execution digests over sorted-key canonical rendering — identical inputs yield identical digests, PC-3); `perspective_test.go` (the executed M-C1-1 subset of the RAT-C1 matrix, 12 pinned tests). **Test estate ALL PASS:** Golden **G1** runtime resolution (incl. digest determinism + INV-8-20 locator refusal) · **G4** attribution; Dark **D1** explicit None · **D4** no weighting — canonical retained (execution estate byte-count unchanged) · **D5** historical replay — superseded context fully retained and **recoverable through a genuinely fresh provider open over the same storage** (fs.Open on the captured root, not a reused handle); Failure **F1** missing perspective typed refusal (ET-2, surfaced unchanged) · **F2** confidence-mutation refused · **F3** visibility-expansion refused · **F4** knowledge-creation refused · **F5** governance override refused (PC-2 reserved-directive scan at the earliest structural boundary — Load/Validate — with Load returning nil on refusal; refusal estate additionally asserted untouched); Integration **I1** perspective lineage reaches the Understanding Event (typed locator-free DrivingPerspective reference carried through the certified understandingevent surface, persisted, re-resolved); plus `TestRuntimeValidationContractConformance` (contract-conformance pin). **Deferred (disclosed, no partial failures):** G2/G5 → M-C1-2; G3 → M-C1-4; D2 → M-C1-2/3; D3 → M-C1-2; I2..I5 → M-C1-2..M-C1-4 — genuine behaviours of successor milestones (RS-4 working-set formation, M-C1-3 PWC, M-C1-4 full replay). **Design decisions disclosed (report D1..D8):** explicit-None at Resolve; only-Active-executable governance floor; Execution = condition not record (zero store writes); WeightingPresent false at M-C1-1 (no confidence surface exists; ratified action-scoped PWC is M-C1-3 scope; D4); reserved-directive token list is a conservative M-C1-1 floor {confidence · visibility · assertion · authority · fact-status · knowledge-state}, refinement only under Authority review (WS-C Commission §7; vocabulary deferred CAND-0118/0126); "Lens Chain" carriage key is an implementation posture, element keys mirror the certified LensEntry carriage; replay support is derived not recorded — pin and digest are canonical functions of the persisted record + invocation inputs alone (no timestamps, no ambient state). **Boundary proofs:** no authentication/identity-provider/trust-exchange/delegation/encryption functionality (WS-S boundary preserved); no requester-evaluated access path; runtime consumes visibility never determines it (DG-09); **no new contract classes — register revision 18 standing rule**; DM-9 AST scan (`tests/dm9_access_alignment_test.go`) PASS unchanged. **Gates ALL GREEN:** gofmt (internal/perspective clean; 2 pre-existing baseline flags only — latticecontracts_gen.go, harness.go) · go vet ./... clean · **go test ./... all 39 test packages PASS zero failures** (38 → 39 with the new package; 52 importable) · go test -race ./internal/operator/ ./internal/behaviour/ ./internal/perspective/ ./tests/ ./cmd/lattice/ PASS · go run ./cmd/registergen -verify PASS (empty diff) · go run ./cmd/behaviourgen -verify PASS (empty diff, 0 orphans) · go test ./tests/ -run TestDM9 PASS. Environmental disclosure: TestQueryCorpusProviderConformance/postgres fails only under concurrent suite execution against the shared postgres instance — passes in the solo sequential gate posture; pre-existing provider-test topology, not introduced by this milestone. **Verification report filed** (lattice `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-C-M-C1-1-perspective-runtime-verification.md`): milestone receipt posture COMPLETE · REVIEW-READY · UNCOMMITTED; Addendum-01 M-C1-1 acceptance criteria all SATISFIED (identity resolved · runtime loaded · provenance preserved · replay support present · no DG-06 prohibition violated); RAT-C1 trace matrix with deferral mapping; design-decision disclosures D1..D8; gate battery; boundary proofs. **M-C1-1 COMPLETE · REVIEW-READY — awaiting Authority disposition; on PASS, M-C1-2 Initial Working Set Formation (RS-4) is the next authorised milestone.** Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Source: this entry; the verification report; the perspective package estate.

## 104. WS-C M-C1-1 DISPOSITION FILED — PASS · M-C1-1 COMPLETE · ACCEPTED · PERSPECTIVE RUNTIME = REALISED · M-C1-2 AUTHORISED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-C-M-C1-1-DISPOSITION-01 filed verbatim** at `ECOS-F/` (slot verified free; parent workstream AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01; chain Commission §102 → M-C1-1 execution §103 → Disposition §104 unbroken) — **PASS; M-C1-1 Perspective Runtime Infrastructure COMPLETE · ACCEPTED.** **Milestone gate assessment all PASS:** Perspective Runtime Resolution (Perspective → Resolution → Loading → Runtime Participation operational) · Perspective Identity (resolved · persisted · replayable · attributable, DG-06-consistent) · Perspective Runtime Loading (Load · Resolve · Prepare · Replay without semantic drift) · Perspective Provenance (lineage survives persistence and replay). **Acceptance criteria all SATISFIED:** M-C1-1 Gate (Perspective Runtime exists as an executable capability) · Replay Support operational · Attribution Support intact · **DG-06 Compliance — no DG-06 prohibition violated during implementation.** **Findings all ACCEPTED:** MC11-F1 Explicit None (handled honestly — no substitution or fabrication) · MC11-F2 Active Perspective Floor (execution restricted to eligible records) · MC11-F3 Weighting Absent Posture (no premature confidence behaviour; weighting intentionally absent until M-C1-3) · MC11-F4 Derived Replay Posture (replay derived from persisted artefacts, creates no new records). **Runtime determination: Perspective Resolution = Operational · Perspective Loading = Operational · Perspective Attribution = Operational · Perspective Replay = Operational** within the Understanding Runtime. **Authority determination: Perspective Runtime = Realised — the first completed behavioural capability of WS-C.** Authority observation: the milestone answers the first practical Perspective question — *Can a Perspective participate in execution?* — now **Yes**; what remains is *How does it affect selection and interpretation?* (M-C1-2/M-C1-3 scope). **Authorisation received (disposition §8): progression to M-C1-2 Initial Working Set Formation, with the expectation of the first observable behavioural difference produced by differing Perspectives.** Preservation alignment: this disposition joins the future WS-C Perspective Execution Preservation Package alongside the M-C1-1 verification/replay evidence and propagation records. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Next authorised activity: **M-C1-2 Initial Working Set Formation (RS-4) execution.** Source: this entry; the disposition act.

## 105. WS-C ADDENDUM-03 FILED VERBATIM — M-C1-2 INITIAL WORKING SET FORMATION COMMISSIONED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01 ADDENDUM-03 (M-C1-2 Initial Working Set Formation) filed verbatim** at `ECOS-F/` (slot verified free; ACTIVE ADDENDUM; parent workstream AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01; chain Commission §102 → Addendum-01 → Addendum-02 → Addendum-03 §105 unbroken) — **M-C1-2 is the first behavioural milestone of ECOS-F:15: M-C1-1 demonstrated that a Perspective can execute; M-C1-2 must demonstrate that a Perspective matters.** Scope (§2): Initial Working Set Selection · Initial Working Set Attribution · Initial Working Set Replay · Selection Explanation · Perspective Selection Influence — realising DG-10 **RS-4** and proving that differing Perspectives may legitimately produce differing Initial Working Sets while remaining replayable, attributable, explainable and bounded, and compliant with DG-06, DG-09 and DG-10. The milestone does **not** implement lens execution, understanding generation, derived assertion production, confidence mutation, visibility expansion or governance decisions. **Core principle (§3): Perspective influences selection; Perspective does not create truth — the working set may change; the underlying record corpus may not.** Deliverables **WS-C-M2-D1..D6** (Initial Working Set Construction Model · Working Set Attribution Model · Working Set Replay Model · Selection Explanation Matrix · Perspective Selection Verification Report · Initial Working Set Audit Report); the Selection Explanation Matrix (§5) must answer *why is this item here? / why is this item absent?* without external reconstruction. Rules **IWS-1..4** adopted (Perspective-influenced not Perspective-created; selection universe = the pre-existing visible corpus; include/exclude/prioritise/weight within the admitted corpus; never expand visibility, create records, invent evidence or create knowledge). Acceptance criteria **AC-C1-2-1..10**; mandated test matrices — Golden RAT-C1-2-G1..G5 (including the first behavioural divergence: two Perspectives producing two different valid working sets), Dark RAT-C1-2-D1..D5 (Explicit None disclosed · competing perspectives explicit · empty working set no fabrication · weighting absent canonical retained · historical replay), Failure RAT-C1-2-F1..F5 (visibility/confidence/records/knowledge/governance all refused), Integration RAT-C1-2-I1..I5 (lineage · replay · attribution · future lens consumption · engram provenance only, no Engram creation). **Acceptance gate (§13): M-C1-2 may only be marked COMPLETE · ACCEPTED when all Golden, Dark, Failure and Integration tests pass and all AC-C1-2-* criteria are satisfied**, with the implementation demonstrating the first observable behavioural divergence caused by differing Perspectives. Authority intent (§14): this milestone is the first place in ECOS-F:15 where two Perspectives can produce two different outcomes without changing truth, visibility, confidence or governance — the beginning of true Understanding Behaviour Realisation. Disclosure: filed with markdown formatting normalisation only (M-B3-6 filing precedent) — Act IDs, statuses, section numbering, IWS/AC/RAT identifiers and doctrinal content verbatim. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Next authorised activity: **M-C1-2 execution (RS-4).** Source: this entry; the addendum act.

## 106. WS-C M-C1-2 EXECUTED — INITIAL WORKING SET FORMATION · RS-4 REALISED · FIRST BEHAVIOURAL DIVERGENCE DEMONSTRATED · 34-TEST ESTATE PASS · COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **M-C1-2 Initial Working Set Formation executed** under AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01 with ADDENDUM-01 (gates) · ADDENDUM-02 (matrix) · ADDENDUM-03 (commission, §105) — DG-10 **RS-4 Initial Working Set** realised (owner WS-C-1), the first behavioural milestone of ECOS-F:15. New stage `lattice/internal/perspective/workingset.go`: **selection carriage** ("Selection" Configuration key — implementation posture, vocabulary deferred CAND-0118/0126; closed surface {Effect, Class, Identifier} with closed effect set **{Include, Exclude, Prioritise}**; **Weight/Weighting refused typed citing M-C1-3/DP-P6** — no premature confidence behaviour; every rule carries ≥1 selector — an implicit whole-corpus rule would be an undisclosed override of the default posture); **first-applicable-rule-wins** selection over the caller-declared visible corpus; default posture = full corpus unprioritised in declared order (canonical behaviour retained); **explicit-None posture disclosed** (matrix rows carry the Explicit None disposition citing DG-06 DP-P9 / ADR-0123 D-6 — nothing fabricated); **zero store access — the working set is a condition, never a record** (MC11-F4 carried); WorkingSetItem · SelectionExplanation · WorkingSet · WorkingSetReplayPin · **SelectionMatrix()** (WS-C-M2-D4 — one row per declared corpus item, included AND excluded, declared order); canonical corpus + working-set SHA-256 digests (PC-3 — no timestamps, no ambient state). `invoke.go`: shared **invocationFloors** (DP-ID-E attribution / DP-ID-C provider provenance / knowledge-state pin) factored out for RS-4 reuse; **Execution.Configuration additive read-only carriage, deliberately NOT digested** — the M-C1-1 digest contract is unchanged (re-verified by the carried battery). **Executed RAT-C1-2 matrix — all 15 mandated tests PASS (ADDENDUM-03 §13 mandate):** **Golden G1 — the first behavioural divergence of ECOS-F:15: differing Perspectives produce different valid working sets over the same corpus** · G2 every inclusion explained · G3 replay determinism (identical items + digest) · G4 attribution preserved · G5 the Selection Explanation Matrix reconstructs every selection (why here / why absent answerable from the matrix alone). **Dark:** D1 explicit-None default posture disclosed · D2 competing perspectives — differences explicit · D3 empty working set explicit, no fabrication · D4 no-directive perspective — canonical behaviour retained · D5 historical replay — selection reproduced through a genuinely fresh provider open + superseded record retains its selection carriage (INV-3) while execution refused typed. **Failure (all refused typed, estate untouched):** F1 visibility expansion · F2 confidence mutation · F3 record creation (refused at the working-set boundary itself — the closed effect set structurally admits no creation surface) · F4 knowledge creation · F5 governance. **Integration:** I1 lineage (PerspectiveID/Version/execution digest reach the working set) · I2 full-pipeline replay · I3 end-to-end attribution · I4 future lens consumption (typed locator-free items, prioritised-first stable order; lens carriage stays on the Execution, never leaks into the working set) · I5 engram provenance only — FA-ENGRAM and FA-UNDERSTANDING-EVENT estates remain empty. Form-boundary floor pins: Weight/Weighting refusal · carriage not a sequence · rule not a mapping · rule without selectors · undeclared key · effect outside the closed set · corpus locator (INV-8-20) · untyped/anonymous corpus items · each missing invocation floor. **22 new tests + 12 carried M-C1-1 pins — all PASS** (the M-C1-1 G1 execution-digest determinism pin unaffected by the additive carriage). Deliverables **WS-C-M2-D1..D5 filed in-receipt** per the WS-B-3 precedent; **WS-C-M2-D6 audit report** filed alongside — both at lattice `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/` (`WS-C-M-C1-2-perspective-selection-verification.md` · `WS-C-M-C1-2-D6-initial-working-set-audit-report.md`). **AC-C1-2-1..10 all SATISFIED** (mapping in-receipt); disclosures D1..D11 in-receipt (zero-store-access construction · additive non-digested Configuration · closed-surface carriage posture · Weight floor · ≥1-selector rule · first-applicable-rule-wins · explicit-None disclosure in the matrix axis · canonical digests with declared corpus order as replay input · D5 reading offered for Authority confirmation · earliest-boundary refusal re-pin · carriage not token-scanned, PC-2 defence structural). Boundary proofs: WS-S boundary preserved · no requester-evaluated access path · visibility consumed never determined (DG-09) · **register revision 18 standing rule — no new contract classes** · DM-9 AST scan PASS unchanged. Fresh gates all PASS: gofmt (2 pre-existing baseline flags only) · go vet ./... clean · **go test ./... 39 test packages PASS zero failures** (solo sequential) · -race battery (operator/behaviour/perspective/tests/cmd) · registergen -verify empty-diff · behaviourgen -verify empty-diff · TestDM9 PASS. Environmental disclosure: postgres corpus-conformance test fails only under concurrent suite execution against the shared instance — passes solo sequential (pre-existing provider-test topology). Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. **Awaiting the Authority's M-C1-2 disposition; on PASS, M-C1-3 Perspective Confidence Application is the next authorised milestone.** Source: this entry; the verification report; the D6 audit report; the perspective package estate.

## 107. WS-C M-C1-2 DISPOSITION FILED — PASS · M-C1-2 COMPLETE · ACCEPTED · FIRST BEHAVIOURAL DIVERGENCE ACCEPTED · M-C1-3 AUTHORISED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-C-M-C1-2-DISPOSITION-01 filed verbatim** at `ECOS-F/` (slot verified free; parent workstream AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01; chain Commission §102 → Addendum-03 §105 → M-C1-2 execution §106 → Disposition §107 unbroken) — **PASS; M-C1-2 Initial Working Set Formation COMPLETE · ACCEPTED.** **Deliverable acceptance all PASS:** WS-C-M2-D1 Initial Working Set Construction Model (first-class runtime construct — Perspective-influenced · replayable · attributable · explainable, bounded by visibility and runtime constraints) · WS-C-M2-D2 Working Set Attribution (attributable to Perspective · Runtime Context · Selection Rules — no governance or confidence mutation) · WS-C-M2-D3 Working Set Replay (replay reproduces equivalent selection outcomes from persisted inputs) · WS-C-M2-D4 Selection Explanation Matrix (why selected / why excluded answerable from persisted runtime data) · WS-C-M2-D5 Perspective Selection Verification — **the first accepted F:15 milestone demonstrating Different Perspective = Different Runtime Outcome within the same underlying corpus.** **Acceptance criteria AC-C1-2-1..10 all SATISFIED** (divergence · explainable · replayable · attributable · visibility honoured · governance honoured · canonical confidence unchanged · no knowledge creation · no DG-09 bypass · no DG-10 bypass). **Test assessment all PASS:** Golden G1..G5 · Dark D1..D5 (explicit-None honest · competing perspectives distinguishable · empty set without fabrication · weighting-absent preserved · historical replay faithful) · Failure F1..F5 (visibility expansion · confidence mutation · record creation · knowledge creation · governance bypass — all correctly refused) · Integration I1..I5 (lineage, replay, attribution and provenance intact through the working-set lifecycle). **Findings all ACCEPTED:** MC12-F1 Explicit None Disposition (honest, no substitution) · MC12-F2 Weighting Deferral (intentionally absent until M-C1-3 — no premature confidence behaviour) · MC12-F3 Working Set As Condition (a runtime condition, not a persisted record — consistent with DG-10). **Runtime determination: Perspective Runtime · Initial Working Set Formation · Selection Explanation · Perspective Replay all = Operational** within the Understanding Runtime. **Authority determination: Perspective Runtime = Realised · Initial Working Set Formation = Realised · Selection Explanation = Realised.** Authority observation: M-C1-1 demonstrated *Perspective can execute*; M-C1-2 demonstrates *Perspective influences execution* — the first accepted behavioural milestone where two Perspectives produce two different outcomes over the same corpus, explainably, replayably and attributably. **Authorisation received (disposition §9): progression to M-C1-3 Perspective Confidence Application** — Perspective-weighted evaluation under the limits established by DG-06 and D13. Preservation alignment: this disposition joins the future WS-C Perspective Execution Preservation Package alongside M-C1-1/M-C1-2 runtime evidence, replay evidence, selection matrices and verification artefacts. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Next authorised activity: **M-C1-3 execution.** Source: this entry; the disposition act.

## 108. WS-C PRESERVATION CHECKLIST FILED VERBATIM — ACTIVE CHECKLIST GOVERNING THE FUTURE WS-C PRESERVATION PACKAGE (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-CHECKLIST-01 filed verbatim** at `ECOS-F/` (slot verified free; ACTIVE CHECKLIST) — the standing preservation checklist governing any future **WS-C Perspective Execution Preservation Package**, alongside the WS-B-5 checklist precedent. The Authority frames WS-C's preservation goal as distinct from WS-B: WS-C establishes **Perspective Behaviour · Working Set Behaviour · Perspective Confidence Behaviour · Perspective Replay · Perspective Explainability** — behaviour rather than structure — so preservation must keep that behaviour **Replayable · Explainable · Attributable · Deterministic where required**, with behavioural intent surviving preservation exactly. Checklist sections: §2 Governance (commission · addenda · milestone dispositions · acceptance/review reports · propagation records filed) · §3 Perspective Runtime · §4 Initial Working Set (model · selection logic · explanations · replay · attribution preserved) · §5 Perspective Confidence (weighted confidence preserved · **canonical confidence unchanged** · replayable · provenance recorded · action-scoped derivations preserved) · §6 Perspective Replay (historical · Explicit None · selection replay preserved) · §7 Explainability (Selection Explanation Matrix · working-set reasoning · perspective influence · exclusions and inclusions explained) · §8 Verification (Golden/Dark/Failure/Integration estates preserved — behaviour differences demonstrated, refusals preserved, Perspective→Event/Working Set/Replay/Attribution/Engram-Provenance chains preserved) · §9 Behaviour Integrity (Perspective influences behaviour but never creates truth or knowledge, never alters visibility or governance, never mutates canonical confidence) · §10 Replay Integrity (behaviour/perspective/selection/attribution replay reproducible · no replay fabrication). **Preservation acceptance gate (§11): a WS-C preservation package may only execute when all accepted milestones, replay evidence, explanation matrices, verification artefacts and behavioural invariants are preserved AND WS-C COMPLETE · ACCEPTED has been recorded by Authority act** — preservation cannot precede workstream acceptance. Authority intent (§12): WS-C is the first workstream where different inputs produce different outcomes through interpretation rather than storage; the goal is preservation of Behaviour · Explanation · Replayability · Auditability so future Understanding Generation work can rely on a stable and verified Perspective layer. Executor note (disclosed): at filing, M-C1-1 and M-C1-2 estates are complete and consistent with checklist sections §2 (partially — dispositions filed, workstream acceptance pending), §3, §4, §6, §7, §8 (executed subsets) and §9/§10; §5 (Perspective Confidence) is M-C1-3 scope and pending by design. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Source: this entry; the checklist act.

## 109. WS-C ADDENDUM-04 FILED VERBATIM — M-C1-3 PERSPECTIVE CONFIDENCE APPLICATION COMMISSIONED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01 ADDENDUM-04 (M-C1-3 Perspective Confidence Application) filed verbatim** at `ECOS-F/` (slot verified free; ACTIVE ADDENDUM; parent workstream AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01; chain Commission §102 → Addendum-01 → Addendum-02 → Addendum-03 §105 → Preservation Checklist §108 → Addendum-04 §109 unbroken) — **M-C1-3 realises the final major Perspective capability identified by DG-06 and DG-01/WS-B-1: Perspective Confidence Profiles · Perspective-Weighted Evaluation · Action-Scoped Confidence Derivation — while preserving Canonical Confidence unchanged.** **Core constraint (§2) reaffirmed verbatim: confidence participates · confidence influences · confidence proposes · confidence never decides (D13); Perspective amends confidence = Action-Scoped Derivation, not Stored Confidence Mutation.** Scope (§3): Perspective Confidence Profiles · Perspective-Weighted Evaluation · Selection Weighting · Evaluation Traceability · Confidence Replay — explicitly NOT confidence learning, decay, promotion, governance, mutation. Deliverables **WS-C-M3-D1..D6** (Profile Model · Weighted Evaluation Engine · Confidence Replay Model · Confidence Explanation Matrix · Verification Report · Audit Report). **§5 four-concept distinction adopted with no collapse authorised: Canonical Confidence · Perspective Confidence Profile · Perspective-Weighted Confidence · Understanding Confidence.** The Confidence Explanation Matrix (§6) must answer *why was this item preferred? / what effect did the Perspective have? / what effect did it not have?* Acceptance criteria **AC-C1-3-1..10** (profiles operational · weighted evaluation operational · canonical unchanged · weighting replayable/attributable/explainable · no mutation · no promotion · no governance · DG-06 and D13 satisfied); mandated matrices — Golden RAT-C1-3-G1..G5 (first replayable/attributable/explainable interaction between Perspective and Confidence), Dark RAT-C1-3-D1..D4 (Explicit None canonical ordering · zero-influence no drift · conflicting criteria disclosed · historical replay), Failure RAT-C1-3-F1..F5 (mutation · creation · promotion-through-confidence · governance bypass · record rewriting — all refused), Integration RAT-C1-3-I1..I5 (Working Set → Confidence evaluation · Replay · Explanation Matrix · future lens consumption · future engram provenance, no Engram mutation). **Acceptance gate (§13): all Golden/Dark/Failure/Integration tests pass and all AC-C1-3-* satisfied** — the implementation must demonstrate observable Perspective-driven evaluation differences without mutating underlying confidence records. Authority intent (§14): M-C1-2 demonstrated Perspective influences selection; M-C1-3 must demonstrate Perspective influences evaluation — the first interaction between Perspective and Confidence, preserving the doctrine that confidence never becomes authority, governance or truth. Disclosure: filed with markdown formatting normalisation only (M-B3-6 filing precedent) — Act IDs, statuses, section numbering, AC/RAT identifiers and doctrinal content verbatim (including the verbatim spelling "D13"). Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Next authorised activity: **M-C1-3 execution.** Source: this entry; the addendum act.

## 110. WS-C M-C1-3 EXECUTED — PERSPECTIVE CONFIDENCE APPLICATION · PERSPECTIVE-WEIGHTED EVALUATION REALISED · 54-TEST ESTATE PASS · COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **M-C1-3 Perspective Confidence Application executed** under AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01 with ADDENDUM-01 (gates) · ADDENDUM-02 (matrix) · ADDENDUM-04 (commission, §109) — **Perspective-Weighted Evaluation realised**: the first replayable, attributable and explainable interaction between Perspective and Confidence, with Canonical Confidence preserved unchanged (DG-01 D13; DG-06 DP-P6). New stage `lattice/internal/perspective/confidence.go`: **Perspective Confidence Profile carriage** ("Confidence Profile" Configuration key — implementation posture, vocabulary deferred CAND-0118/0126; closed surface **{Class, Identifier, Weight}**; every rule carries ≥1 selector — an implicit whole-corpus weight would be an undisclosed override of the unweighted posture; **weights are decimals in [0,1], single integer digit, ≤6 fractional digits — exact fixed-point over the 1e6 scale, derived product exact over the 1e12 scale, trailing-zero-trimmed, no rounding, no floating point anywhere**); **first-applicable-rule-wins weighting** with conflicts disclosed in the item explanation and matrix (D3 dark path); **EvaluateWorkingSet(ws, exec, canonical)** — lineage enforced RS-3 → RS-4 → evaluation (cross-perspective weighting refused typed; explicit-None working sets refuse executed evaluation and vice versa, both directions); canonical inputs validated (typed/identified/locator-free INV-8-20 · unique · FULL coverage of the admitted working set · no unanchored extras — an included item without a declared basis is refused: weighting cannot create confidence); **PWC = exact canonical × weight product — weight ≤ 1 ⇒ derived ≤ canonical ⇒ promotion structurally impossible (AC-C1-3-8 by construction)**; ordering = descending derived evaluation, ties stable in working-set order; **explicit-None retains the working-set order** (canonical ordering carried unweighted, DP-P9); **zero store access — the outcome is a condition, never a record** (MC11-F4 carried); **four-concept distinction in the type surface, never collapsed** (ADDENDUM-04 §5). `invoke.go`/`runtime.go`: the PC-2 reserved-token floor refined under ADDENDUM-04 review — **the "confidence" token remains ACTIVE; the exact normalised "Confidence Profile" carriage key alone is exempt in Configuration (mc13ProfileExemption), applied at BOTH the Validate/Load and Invoke boundaries; near-miss keys ("Confidence Profile Weights" etc.) and ALL confidence keys in Governance Rules remain refused** (F1/F4). Execution gained the additive **WeightingPresent** disclosure (profile != nil), reusing the existing M-C1-1 "weighting-present" digest line — **profile-less records keep the M-C1-1 digest byte-identical**; the profile is NOT carried on the Execution — the evaluation **re-derives the carriage from the persisted Configuration** (derived-replay posture MC11-F4). `workingset.go`: Weight-refusal message updated to the M-C1-3 posture — **weighting is realised through the profile carriage, not as a selection effect**; the selection Weight pin renamed TestRATC12WeightEffectRefusedProfileCarriage and still passing (D5/D6 disclosures in-receipt; interpretation offered for Authority confirmation). **Executed RAT-C1-3 matrix — all 19 mandated tests PASS (ADDENDUM-04 §13 mandate):** **Golden G1 — same corpus, different profiles → different evaluation ordering, every difference explained (the first Perspective/Confidence interaction)** · G2 weighting affects the evaluation ordering — visible behavioural difference (gamma demoted below alpha and beta) · G3 replay reproduces the weighted evaluation (identical digest, items, matrix) · G4 the Confidence Explanation Matrix reconstructs the weighting exactly from row values alone · G5 profile attribution preserved end-to-end. **Dark:** D1 explicit-None — canonical ordering retained unweighted · D2 zero-influence profile (all weights 1) — ProfileApplied disclosed, zero behavioural drift · D3 conflicting weighting criteria — resolved by declared order and disclosed · D4 historical replay — weighting reproduced through a fresh provider open, ReplayPin identical. **Failure (all refused typed, estate untouched):** F1 canonical-confidence mutation directives (every non-exempt confidence-named key, including near-miss profile keys) · F2 perspective creates new confidence (missing canonical basis + amplifying weight above 1) · F3 promotion through confidence (maximal canonical × maximal weight = zero drift, no promotion surface, no fabricated records) · F4 confidence bypasses governance (profile in Governance Rules; "Confidence Governance" directive) · F5 weighting rewrites persisted records (persistence directive inside a profile rule refused at the closed-surface carriage; zero store access; working-set digest untouched; declared bases carried verbatim). **Integration:** I1 Perspective → Working Set → Confidence evaluation (WeightingPresent posture carried; profile-less keeps the unweighted posture) · I2 Perspective → Confidence → Replay · I3 Perspective → Confidence → Explanation Matrix completeness (evaluated AND excluded rows) · I4 future lens consumption posture (the evaluation stays off the working set; lenses consume later, M-C1-4 scope) · I5 future engram provenance only — FA-ENGRAM and FA-UNDERSTANDING-EVENT estates remain empty, no Engram mutation. Carriage and input boundary pins: weight bound forms; precision boundaries (".5"/"00.5"/"1.0000001"/"2" refused; "1"/"1.0"/"1.000000"/"0.86"/"0.750000" parse exactly); locator-bearing input (INV-8-20); untyped/anonymous inputs; malformed canonical confidence; duplicate basis; input outside the admitted working set; missing coverage; lineage refusals both directions; each missing invocation floor on the evaluation stage. **20 new tests + 34 carried M-C1-1/M-C1-2 pins — 54 total, all PASS** (the M-C1-1 G1 execution-digest determinism pin unaffected by the additive WeightingPresent disclosure). Deliverables **WS-C-M3-D1..D4 filed in-receipt** per the WS-B-3 precedent; **WS-C-M3-D5 verification report** (`WS-C-M-C1-3-perspective-confidence-verification.md`) and **WS-C-M3-D6 audit report** (`WS-C-M-C1-3-D6-perspective-confidence-audit-report.md`) filed at lattice `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`. **AC-C1-3-1..10 all SATISFIED** (mapping in-receipt); disclosures D1..D11 in-receipt (four-concept distinction · exact-key floor exemption at both boundaries · weight-bound promotion impossibility · closed 6-dp precision · weighting-realised-as-evaluation-ordering · Weight-not-a-selection-effect · zero-store-access · canonical input boundary · lineage floor · digest contract stability · first-applicable-wins disclosure). Boundary proofs: WS-S boundary preserved · no requester-evaluated access path · **register revision 18 standing rule — no new contract classes; the gen.Assertion PerspectiveConfidenceProfiles field predates this milestone and is untouched** · DM-9 AST scan PASS unchanged. Fresh gates all PASS: gofmt (2 pre-existing baseline flags only) · go vet ./... clean · **go test ./... all packages PASS** (solo sequential) · **go test -race ./... full battery PASS** · registergen -verify empty-diff (register stays revision 18) · behaviourgen -verify empty-diff · TestDM9 PASS. Environmental disclosure: postgres corpus-conformance test fails only under concurrent suite execution against the shared instance — passes solo sequential (pre-existing provider-test topology, unchanged). Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. **Awaiting the Authority's M-C1-3 disposition; on PASS, M-C1-4 Perspective Replay & Audit is the next authorised milestone.** Source: this entry; the verification report; the D6 audit report; the perspective package estate.

## 111. WS-C M-C1-3 DISPOSITION FILED — PASS · M-C1-3 COMPLETE · ACCEPTED · PERSPECTIVE CONFIDENCE PROFILES/WEIGHTED EVALUATION/EXPLANATION = REALISED · M-C1-4 AUTHORISED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-C-M-C1-3-DISPOSITION-01 filed verbatim** at `ECOS-F/` (slot verified free; parent workstream AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01; chain Commission §102 → Addenda-01/02 → Addendum-03 → M-C1-2 disposition → Addendum-04 → M-C1-3 execution §110 → Disposition §111 unbroken) — **PASS; M-C1-3 Perspective Confidence Application COMPLETE · ACCEPTED.** **Deliverable assessment all PASS:** WS-C-M3-D1 Perspective Confidence Profile Model (distinct execution construct; separation of Canonical Confidence · Perspective Confidence Profile · Perspective-Weighted Confidence · Understanding Confidence preserved, no collapse of semantics) · WS-C-M3-D2 Perspective-Weighted Evaluation Engine (Selection Influence · Ordering Influence · Evaluation Influence — without Confidence Mutation/Promotion/Governance; weighting action-scoped and replayable) · WS-C-M3-D3 Confidence Replay Model (weighting survives replay, reproduces equivalent evaluation behaviour) · WS-C-M3-D4 Confidence Explanation Matrix (why preferred / what effect the Perspective had / what effect it did not have — from persisted state alone) · WS-C-M3-D5 Perspective Confidence Verification · WS-C-M3-D6 Perspective Confidence Audit (no Authority/Governance Leakage, Confidence Mutation or Replay Drift identified). **AC-C1-3-1..10 all SATISFIED** (profiles operational · weighted evaluation operational · canonical confidence unchanged · weighting replayable/attributable/explainable · no mutation · no promotion · no governance · DG-06 and D13 honoured). **All four RAT-C1-3 suites PASS** (Golden G1..G5 · Dark D1..D4 · Failure F1..F5 · Integration I1..I5). **Findings all ACCEPTED:** MC13-F1 Weighting As Evaluation Influence (**the Authority adopts the implementation interpretation: Weighting = Evaluation Influence, not Selection Creation** — the executor disclosure D5 confirmed) · MC13-F2 Weighting Is Not Selection (**Selection = M-C1-2 · Weighting = M-C1-3 — this distinction shall remain explicit** — the executor disclosure D6 confirmed) · MC13-F3 Fixed-Point Precision Posture (deterministic fixed-point accepted; replay reproducibility improved, no doctrinal concern) · MC13-F4 Derived Replay Posture (weighted results derived from persisted artefacts, never stored as independent records). **Runtime determination: Perspective Runtime = Operational · Working Set Formation = Operational · Perspective Confidence Profiles = Operational · Perspective-Weighted Evaluation = Operational · Perspective Replay = Operational** within the Understanding Layer. Authority observation: M-C1-1 demonstrated Perspective executes; M-C1-2 demonstrated Perspective influences selection; **M-C1-3 demonstrates Perspective influences evaluation while preserving Truth · Visibility · Canonical Confidence · Governance — the first milestone demonstrating confidence-aware interpretation without confidence mutation.** **Authorisation received (disposition §9): progression to M-C1-4 Perspective Replay & Audit** — replayability, explainability and auditability become the primary focus. Preservation alignment: disposition joins the future WS-C Perspective Execution Preservation Package alongside the M-C1-1/M-C1-2/M-C1-3 estates. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Source: this entry; the disposition act.

## 112. WS-C ADDENDUM-06 FILED VERBATIM — M-C1-4 PERSPECTIVE REPLAY & AUDIT COMMISSIONED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01 ADDENDUM-06 (M-C1-4 Perspective Replay & Audit) filed verbatim** at `ECOS-F/` (slot verified free; ACTIVE ADDENDUM; parent workstream AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01; chain Commission §102 → Addenda-01/02 → Addendum-03 → M-C1-2 disposition → Addendum-04 → M-C1-3 disposition §111 → Addendum-06 §112 unbroken; note ADDENDUM-05 was not issued for WS-C — the sequence 04 → 06 is the Authority's act numbering, filed as received) — **M-C1-4 exists to prove that Perspective behaviour is Replayable · Auditable · Attributable · Explainable when exercised through the realised WS-C execution path**: M-C1-1 established Perspective Runtime, M-C1-2 Initial Working Set Formation, M-C1-3 Perspective Confidence Application; M-C1-4 proves those capabilities can be replayed, audited and explained **without reconstructing state externally.** **Scope (§2): validate Perspective Runtime · Working Set Formation · Perspective Confidence Profiles · Perspective-Weighted Evaluation under replay and audit conditions — No new selection behaviour · No new confidence behaviour · No new runtime stages** (verification-only milestone; register revision 18 standing rule unaffected). Core questions **B14-Q1..Q5** (replayed faithfully? audited? selection decisions reconstructed? weighting decisions reconstructed? replay answers *why did this Perspective produce this outcome?*). Deliverables **WS-C-M4-D1..D6** (Perspective Replay Verification Report · Perspective Audit Verification Report · Selection Replay Matrix · Confidence Replay Matrix · Perspective Explanation Audit · Perspective Replay & Audit Completion Report). **§5 Perspective Replay Matrix** — Perspective → Working Set → Weighting → Replay for every verified path, each row answering What happened? / Why did it happen? / Can it be reconstructed? / Can it be replayed? **§6 Perspective Audit Matrix** — Perspective · Requested By · Executed By · Provider · Working Set Outcome · Weighting Outcome · Replay Outcome for every audited execution. Acceptance criteria **AC-C1-4-1..10** (replay complete across perspective/working-set/weighting · attribution complete · outcome explainable · audit chain reconstructable · no replay fabrication/mutation · no confidence drift · no governance leakage). Mandated test matrices — **Golden RAT-C1-4-G1..G5** (runtime/working-set/confidence/explanation replay · audit reconstruction) · **Dark RAT-C1-4-D1..D4** (Explicit-None replay · empty working set replay · zero-influence profile replay · historical perspective replay) · **Failure RAT-C1-4-F1..F5** (replay fabrication · replay mutation · confidence rewrite · replay creates knowledge · replay bypasses governance — all refused) · **Integration RAT-C1-4-I1..I5** (Perspective→Working Set→Replay · →Confidence→Replay · →Attribution→Replay · →Event Provenance→Replay · →Future Lens Consumption→Replay). **Acceptance gate (§13): M-C1-4 may only be marked COMPLETE · ACCEPTED when all four suites pass and all AC-C1-4-* criteria are satisfied and Perspective behaviour can be reconstructed, explained, audited and replayed from persisted records.** Authority intent (§14): M-C1-1 proved Perspective executes; M-C1-2 proved Perspective influences selection; M-C1-3 proved Perspective influences evaluation; **M-C1-4 exists to prove Perspective behaviour can be trusted** — a reviewer can inspect a historical execution and answer *why did this Perspective produce this outcome?* without hidden state, external reconstruction or implementation intuition. Disclosure: filed with markdown formatting normalisation only (M-B3-6 filing precedent) — Act IDs, statuses, section numbering, B14/AC/RAT identifiers and doctrinal content verbatim. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Next authorised activity: **M-C1-4 execution.** Source: this entry; the addendum act.

## 113. WS-C M-C1-4 EXECUTED — PERSPECTIVE REPLAY & AUDIT · BEHAVIOUR PROVEN TRUSTWORTHY · 19/19 RAT-C1-4 TESTS PASS · ZERO PRODUCTION CHANGES · COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **M-C1-4 Perspective Replay & Audit executed** under AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01 ADDENDUM-06 (§112) — verification-only milestone: the realised WS-C execution path (**RS-3 Perspective Runtime → RS-4 Initial Working Set Formation → Perspective-Weighted Evaluation**) validated under replay and audit conditions with **ZERO production code changes** (invoke.go / workingset.go / confidence.go / runtime.go untouched; register stays **revision 18**; registergen -verify and behaviourgen -verify both empty-diff). New test estate `lattice/internal/perspective/replayaudit_test.go` — **all 19 mandated RAT-C1-4 tests PASS** (ADDENDUM-06 §8–§11). **Golden:** G1 runtime replay (digest + ReplayPin + LensChain + WeightingPresent + ConfigurationDigest reproduced byte-for-byte) · G2 working-set replay (digest + items + SelectionMatrix + WorkingSetReplayPin reproduced) · G3 confidence replay (digest + items + ExplanationMatrix + EvaluationReplayPin reproduced) · **G4 explanation replay — B14-Q5 answered: the selection and confidence explanation matrices are byte-equal across runs and alone answer *why did this Perspective produce this outcome?* — every inclusion, exclusion and weighting explained from persisted records** · G5 audit reconstruction (ADDENDUM-06 §6 audit matrix complete over weighted+selection · profile-less · explicit-None postures; lineage chain reconstructs in both runs: exec.Digest == ws.PerspectiveExecutionDigest == ev.PerspectiveExecutionDigest and ws.Digest == ev.WorkingSetDigest). **Dark:** D1 explicit-None replay (both stage digests reproduced, posture disclosed, canonical ordering retained, all items unweighted) · D2 empty working-set replay (0 items, empty matrices, non-empty digests, reproduced — nothing fabricated into the emptiness) · D3 zero-influence profile replay (weights all 1 → ProfileApplied disclosed, zero behavioural drift vs the profile-less run, digest + pin reproduced — RAT-C1-3-D2 posture replayed) · **D4 historical replay — a genuinely fresh provider open over a captured storage root re-derives the full three-stage chain from the persisted record alone, all stage digests identical**. **Failure (all refused typed, estate untouched):** F1 replay fabrication (missing perspective → ET-2; cross-perspective evaluation → ET-1 lineage; fabricated working-set execution lineage → ET-1) · F2 replay mutation (mutated execution digest → ET-1 lineage; locator-bearing corpus → ET-1 INV-8-20) · F3 confidence rewrite (locator-bearing canonical → ET-1 INV-8-20; duplicated basis → ET-1; input outside admitted set → ET-1; **mutated canonical value disclosed by divergence — different CanonicalInputsDigest + evaluation digest, never absorbed**) · F4 replay creates knowledge (full battery fabricates no FA-ENGRAM and no FA-UNDERSTANDING-EVENT; perspective estate unchanged — replay is a condition, never a record; MC11-F4 carried) · F5 replay bypasses governance (Superseded perspective loads with full context retained but execution refused ET-1 per ADR-0121 D-9; PC-2 visibility-expansion directive refused ET-1 at the Load floor). **Integration:** I1 Perspective→WorkingSet→Replay · I2 →Confidence→Replay (ws/ev lineage holds both runs) · **I3 attribution is replay identity — all three ReplayPins struct-equal across identical replay; different RequestedBy → different execution digest; DP-ID-E anonymous execution refused on Invoke AND FormInitialWorkingSet** · **I4 event provenance is a complete replay anchor — the Understanding Event carries the executed perspective as Driving Perspective and inside replay metadata; after persistence and re-resolution the perspective re-resolved from the event's provenance re-invokes to the exact digest the event carries** · I5 lens-chain consumption (2-step declared chain carried with positions preserved across replay; leaks nothing into items/matrices — evaluation byte-equal to the chain-free run; no lens execution surface, no records fabricated — ADDENDUM-06 §2 no-new-runtime-stages verified directly). **Acceptance criteria AC-C1-4-1..10 all SATISFIED** (mapping in-receipt in the completion report). **Deliverables filed** at lattice `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`: `WS-C-M-C1-4-perspective-replay-verification.md` (**WS-C-M4-D1**, carrying **D3 Selection Replay Matrix** and **D4 Confidence Replay Matrix** in-receipt per the WS-B-3/M-C1-2/M-C1-3 precedent) · `WS-C-M-C1-4-perspective-audit-verification.md` (**WS-C-M4-D2**, carrying **D5 Perspective Explanation Audit** in-receipt) · `WS-C-M-C1-4-replay-audit-completion-report.md` (**WS-C-M4-D6** — AC mapping, B14-Q1..Q5 answers, full RAT trace, gates, disclosures). Disclosures: ADDENDUM-05 not issued for WS-C (04 → 06 — Authority numbering, §112) · LensStep.Position is the 0-based declared order index (implementation posture) · test helper mc14AdmittedCanonical filters the declared canonical basis to the admitted working set (IWS-3 posture, mirrors mc13Evaluated — test-only). Fresh gates all PASS: gofmt (2 baseline flags only) · go vet ./... clean · **go test ./... PASS (solo sequential)** · **go test -race ./... PASS (full)** · registergen -verify empty-diff · behaviourgen -verify empty-diff (0 orphans) · TestDM9 all six protections PASS. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. **Awaiting the Authority's M-C1-4 disposition; on PASS, M-C1-5 Perspective Acceptance (workstream acceptance milestone) is the remaining WS-C activity before the WS-C preservation package per AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-CHECKLIST-01.** Source: this entry; the three filed deliverable reports; the replayaudit_test.go estate.

## 114. WS-C M-C1-4 DISPOSITION FILED — PASS · M-C1-4 COMPLETE · ACCEPTED · PERSPECTIVE REPLAY & AUDIT = REALISED · FIRST COMPLETE BEHAVIOURAL CHAIN · M-C1-5 AUTHORISED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-C-M-C1-4-DISPOSITION-01 filed verbatim** at `ECOS-F/` (slot verified free; DISPOSITION ISSUED; parent workstream AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01; chain Commission §102 → Addenda-01/02 → Addendum-03 → M-C1-2 disposition → Addendum-04 → M-C1-3 disposition §111 → Addendum-06 §112 → M-C1-4 execution §113 → Disposition §114 unbroken) — **PASS; M-C1-4 Perspective Replay & Audit COMPLETE · ACCEPTED.** **Deliverable assessment all PASS:** WS-C-M4-D1 Perspective Replay Verification (Perspective Runtime · Initial Working Set · Perspective Confidence Application · Selection Outcomes reconstructed from persisted records without hidden state) · WS-C-M4-D2 Perspective Audit Verification (Which Perspective executed? / What Working Set was produced? / What weighting occurred? / Why the outcome occurred? — through persisted artefacts) · WS-C-M4-D3 Selection Replay Matrix (replayable · traceable · explainable, no replay drift) · WS-C-M4-D4 Confidence Replay Matrix (weighted confidence reproduces faithfully — no confidence fabrication, mutation or governance leakage) · WS-C-M4-D5 Perspective Explanation Audit (perspective-driven behaviour explained from persisted records alone) · WS-C-M4-D6 Replay & Audit Completion Report. **AC-C1-4-1..10 all SATISFIED** (perspective/working-set/weighting replay complete · attribution complete · outcome explainable · audit chain reconstructable · no replay fabrication/mutation · no confidence drift · no governance leakage). **All four RAT-C1-4 suites PASS** (Golden G1..G5 — replay, explanation and audit verification · Dark D1..D4 — all disclosed postures replay faithfully · Failure F1..F5 — fabrication, mutation, confidence rewrite, knowledge creation and governance bypass all correctly refused · Integration I1..I5 — perspective, attribution, replay, provenance and future-lens-consumption integrations verified). **Findings all ACCEPTED:** MC14-F1 Replay Sufficiency (replay reconstructs historical execution without external state) · MC14-F2 Explainability (replay answers *why did this Perspective produce this outcome?* directly from persisted artefacts) · MC14-F3 Behaviour Preservation (behavioural intent preserved across replay boundaries). **Runtime determination: Perspective Replay = Operational · Perspective Audit = Operational · Working Set Replay = Operational · Confidence Replay = Operational · Perspective Explainability = Operational** within the Understanding Runtime. **Authority observation (§8): the first complete behavioural chain within ECOS-F:15** — M-C1-1 demonstrated Perspective executes; M-C1-2 demonstrated Perspective influences selection; M-C1-3 demonstrated Perspective influences evaluation; **M-C1-4 demonstrates Perspective behaviour can be replayed, audited, explained and trusted.** **Authorisation received (disposition §9): progression to M-C1-5 Perspective Acceptance — the final acceptance milestone for WS-C-1 Perspective Execution Realisation.** Authority determination (§11): **Perspective Runtime = Realised · Perspective Selection = Realised · Perspective Confidence Application = Realised · Perspective Replay & Audit = Realised** for the Understanding Layer. Preservation alignment (§10): disposition joins the future WS-C Perspective Execution Preservation Package alongside the M-C1-1/M-C1-2/M-C1-3/M-C1-4 verification reports, replay matrices, audit matrices, explanation matrices and associated propagation records. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. **Awaiting the M-C1-5 commissioning act; M-C1-5 shall not be executed without its commission.** Source: this entry; the disposition act.

## 115. WS-C ADDENDA-07/08 FILED VERBATIM — M-C1-5 PERSPECTIVE ACCEPTANCE COMMISSIONED WITH ACCEPTANCE TEST MAPPING AND PASS THRESHOLDS (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01 ADDENDUM-07 (M-C1-5 Perspective Acceptance) and ADDENDUM-08 (M-C1-5 Acceptance Test Mapping and Pass Thresholds) filed verbatim** at `ECOS-F/` (slots verified free; ACTIVE ADDENDA; parent workstream AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01, ADDENDUM-08 parent milestone M-C1-5; chain Commission §102 → Addenda-01/02 → Addendum-03 → M-C1-2 disposition → Addendum-04 → M-C1-3 disposition §111 → Addendum-06 §112 → M-C1-4 execution §113 → M-C1-4 disposition §114 → Addenda-07/08 §115 unbroken) — **M-C1-5 is the final acceptance milestone for WS-C-1 Perspective Execution Realisation: No new implementation · No new runtime behaviour · No new interpretation model** — its purpose is to determine whether the realised Perspective estate forms a complete, replayable, attributable and explainable behavioural foundation. **Scope (§2): review and integrate M-C1-1..M-C1-4 collectively.** Acceptance questions **PA-1..PA-8** (execute? change behaviour/selection/evaluation? replayed? explained? audited? within DG-06 boundaries?). Deliverables **M-C1-5-D1..D7** (Perspective Acceptance Review · Behavioural Divergence Assessment · Replayability Assessment · Explainability Assessment · Auditability Assessment · WS-C Perspective Closure Report · Perspective Execution Reference Guide). **§5 Behaviour Verification Matrix** — Perspective → Working Set → Weighted Evaluation → Replay → Explanation for all verified executions, each row answering What changed? / Why did it change? / Could it replay? / Could it be explained? Acceptance criteria **AC-C1-5-1..12** (executes · influences selection · influences evaluation · replay complete · explanation complete · audit complete · no visibility expansion · no confidence mutation · no governance bypass · no knowledge creation · provenance complete · suitable for Lens consumption). Mandated test matrices — **Golden RAT-C1-5-G1..G7** (runtime executes · different Perspectives → different Working Sets · different evaluation orderings · replay reproduces outcomes · selection explanations reconstruct behaviour · confidence explanations reconstruct evaluation · audit chain reconstructable) · **Dark RAT-C1-5-D1..D5** (Explicit None · competing Perspectives · zero-influence profile · historical replay · empty working set) · **Failure RAT-C1-5-F1..F6** (visibility expansion · confidence mutation · knowledge creation · record creation · governance bypass · runtime-boundary bypass — all refused) · **Integration RAT-C1-5-I1..I6** (→Working Set · →Working Set→Confidence · →Replay · →Explanation · →Audit · →Future Lens Consumption). **Workstream exit criteria (§12): WS-C-1 may be marked COMPLETE · REVIEW-READY when M-C1-1..M-C1-4 remain accepted and all four suites pass and all AC-C1-5-* are satisfied simultaneously.** **Acceptance gate (§13): WS-C-1 may be marked COMPLETE · ACCEPTED when the Authority determines Perspective Execution is Replayable · Attributable · Explainable · Auditable · Behaviourally Distinct and can be safely consumed by WS-D Understanding Generation and WS-E Behaviour Realisation.** Authority intent (§14): WS-C began with *Can a Perspective participate in execution?* and concludes by answering *Can a Perspective meaningfully shape execution?* without changing Truth · Confidence · Visibility · Governance — Perspective behaviour demonstrably real, demonstrably bounded, demonstrably reproducible: the first complete behavioural layer of ECOS-F:15. **ADDENDUM-08 adds the acceptance mapping and pass thresholds:** acceptance must be based on **Evidence · Replay · Auditability · Behavioural Divergence — not merely successful completion of prior milestones**; §2 maps each AC-C1-5-* to its satisfying estates (execution → M-C1-1 + RAT-C1-G1/G3 at 100% · selection → M-C1-2 + RAT-C1-2-G1/G2/I1 with ≥2 Perspectives producing demonstrably different valid Working Sets over the same corpus · evaluation → M-C1-3 + RAT-C1-3-G1/G2/I1 with ≥2 Perspectives producing demonstrably different evaluation orderings · replay → all four milestones with no drift/fabrication/mutation · explainability → M-C1-2-D4 + M-C1-3-D4 + M-C1-4-D5 with 100% of Golden-path selection and weighting decisions explainable · auditability → M-C1-4 audit/replay matrices with every audited execution reconstructable from persisted records alone · visibility → RAT-C1-2-F1 + RAT-C1-4-F5 zero bypasses · confidence → RAT-C1-3-F1/F2/F5 zero mutations · governance → RAT-C1-3-F4 + RAT-C1-4-F5 zero bypasses · knowledge → RAT-C1-2-F4 + RAT-C1-4-F4 zero fabrication events · provenance → M-C1-1/M-C1-2/M-C1-4 lineage reconstructable for 100% of tested executions · lens readiness → RAT-C1-2-I4 + RAT-C1-4-I5 outputs consumable by the Lens layer without transformation). **§3 milestone-level thresholds: all four prior Golden suites (RAT-C1/2/3/4 G-series) 100% PASS no exceptions · all D-series 100% PASS with every posture Explicitly Disclosed · Replayable · Non-Fabricated · all F-series 100% PASS with any successful visibility bypass/confidence mutation/knowledge creation/governance bypass an automatic milestone failure · all I-series 100% PASS, no partial acceptance.** §4 automatic failure conditions: identity lost · attribution lost · replay drift · knowledge fabrication · confidence mutation · visibility expansion · governance bypass · perspective provenance loss — regardless of all other results. §5 Authority acceptance rule: COMPLETE · ACCEPTED only if all prior milestones remain accepted, all threshold tests pass, all AC-C1-5 criteria pass, and the evidence demonstrates genuine behavioural divergence while preserving Truth · Confidence · Visibility · Governance. Disclosure: filed with markdown formatting normalisation only (M-B3-6 filing precedent) — Act IDs, statuses, section numbering, PA/AC/RAT identifiers and doctrinal content verbatim. Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Next authorised activity: **M-C1-5 execution (acceptance/review milestone — no new implementation, no new runtime behaviour).** Source: this entry; the two addendum acts.

## 116. WS-C M-C1-5 EXECUTED — PERSPECTIVE ACCEPTANCE · 24-TEST ESTATE PASS · ADDENDA-07/08 THRESHOLDS MET · ZERO PRODUCTION CHANGES · COMPLETE · REVIEW-READY (UNCOMMITTED)

**Date: 2026-12-04.** **M-C1-5 Perspective Acceptance executed** under AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01 with ADDENDUM-07 (commission) · ADDENDUM-08 (acceptance test mapping and pass thresholds, §115) — the final acceptance milestone of WS-C-1: **no new implementation, no new runtime behaviour, no new interpretation model** (ADDENDUM-07 §1); M-C1-1..M-C1-4 integrated collectively via the acceptance estate `lattice/internal/perspective/acceptance_test.go` — **all 24 mandated RAT-C1-5 tests PASS** (Golden G1..G7 · Dark D1..D5 · Failure F1..F6 · Integration I1..I6), reusing the accepted M-C1-1..M-C1-4 estate helpers with the composed acceptance perspective `fa-perspective-c15-composed` (lens chain governance-lens v1 → certification-lens v1 · selection prioritise `fa-engram-001` · profile `asrt-beta-002` @ 0.9) carrying the full realised WS-C execution path in one record. **ADDENDUM-08 §3 thresholds satisfied by the carried-suite re-run:** the full package executes all four prior milestone estates plus the battery — **97 tests PASS · 0 FAIL · 0 SKIP** (24 RAT-C1-5 + 73 carried); disclosure: the session handoff estimated 92 carried tests, actual 73 — DOCUMENTATION DRIFT corrected in the deliverable. **ADDENDUM-08 §2 mapping: AC-C1-5-1..12 all SATISFIED** (execution 100% via M-C1-1 + RAT-C1-G1/G3 re-run · selection — two Perspectives produce demonstrably different valid Working Sets over the same corpus (g2a class-exclude → 1-item set; g2b prioritise → full ordered set; digests differ; matrices explain every row) · evaluation — two Perspectives produce different orderings (g3a demotes engram last; g3b demotes gamma last) · replay no drift/fabrication/mutation (G4/D4/I3, pins identity; fresh-provider historical replay) · explainability 100% Golden-path selection and weighting decisions (G5/G6/I4 — every included AND excluded item explained; derived = exact canonical × weight fixed-point product; matrix ranked by derived evaluation reconstructs the weighted ordering exactly) · auditability every audited execution reconstructable from persisted records alone (G7/I5) · zero visibility/confidence/governance bypasses and zero knowledge fabrication (F1..F6 all typed-refused, estate untouched, plus carried F-series) · provenance lineage 100% (I1/I2/G7, canonical basis pinned) · lens readiness without transformation (I6 — declared chain carried with 0-based positions, leaks nothing into selection/weighting, no lens execution surface fabricated)). **ADDENDUM-07 §6: PA-1..PA-8 all answered YES** on executable evidence. **ADDENDUM-08 §4 automatic failure conditions: none occurred.** **ADDENDUM-07 §5 Behaviour Verification Matrix complete** — four rows (Working Set · Weighted Evaluation · Replay · Explanation), each answering What changed? / Why? / Could it replay? / Could it be explained? (G7, I5). Deliverables **WS-C-M-C1-5-D1** (Perspective Acceptance Review, carrying D2 Behavioural Divergence + D3 Replayability + D4 Explainability + D5 Auditability assessments in-receipt, the AC mapping, the PA answers and the behaviour matrix), **WS-C-M-C1-5-D6** (WS-C-1 Perspective Closure Report) and **WS-C-M-C1-5-D7** (Perspective Execution Reference Guide — the consumption contract for WS-C-2/WS-D/WS-E) filed at lattice `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`. Findings MC15-F1..F6 disclosed (corpus-ordered matrices with reconstruction ranking · fixed-point scale semantics · LensStep.Position 0-based · mc14AdmittedCanonical test-only · carried-count correction · ADDENDUM-05 Authority-numbering skip). **Zero production code changes — register remains Revision 18.** Fresh gates all PASS: gofmt clean (2 pre-existing baseline flags only) · go vet ./... clean · go test ./... solo sequential PASS · go test -race ./... full PASS (39 packages) · registergen -verify empty-diff · behaviourgen -verify empty-diff · TestDM9 PASS. Environmental disclosure: postgres corpus-conformance requires solo sequential execution (pre-existing provider-test topology, unchanged). Boundary proofs carried: WS-S boundary preserved · DM-9 protections preserved · WS-C-1 workstream exit criteria (ADDENDUM-07 §12) met — **M-C1-5 EXECUTED · COMPLETE · REVIEW-READY. The WS-C-1 COMPLETE · ACCEPTED determination is the Authority's alone (ADDENDUM-07 §13; ADDENDUM-08 §5); this executor issues no disposition.** Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Source: this entry; the D1/D6/D7 deliverables; the perspective package estate.

## 117. WS-C M-C1-5 REVIEW-01 FILED VERBATIM + REVIEW EXECUTED — C5-D1..D6 PRODUCED · RECOMMENDATION PASS · DETERMINATION RESERVED TO THE AUTHORITY (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-C-M-C1-5-REVIEW-01 (Perspective Execution Acceptance Review) filed verbatim** at `ECOS-F/` (slot verified free; REVIEW EXECUTION AUTHORISED; parent workstream AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01, milestone M-C1-5; chain Commission §102 → Addenda → M-C1-4 disposition §114 → Addenda-07/08 §115 → M-C1-5 execution §116 → REVIEW-01 unbroken) — a closure review over M-C1-1..M-C1-4 collectively, answering: **does Perspective meaningfully and reproducibly change execution while remaining bounded by doctrine?** **The review was executed** against all §2 inputs (the four milestone evidence estates and their verification reports, replay/audit reports, both explanation matrices, supporting receipts and the M-C1-5 acceptance estate; integrated verification = the carried-suite re-run, 97 PASS / 0 FAIL / 0 SKIP). **Review questions C5-RQ-1..8 all YES** (executes · changes behaviour · changes selection · changes evaluation · replays · explains · audits · within DG-06). **Mandatory review areas §4 A–E all affirmative:** Runtime operational · Working Set behaviour materially Perspective-altered with the corpus never changed · Confidence influenced without mutation (zero-influence posture exact) · Replay trustworthy (identity across replay, historical replay from the persisted record alone) · Explainability complete from persisted state alone. **Behavioural validation (§5) demonstrated:** different Working Sets (g2a 1-item vs g2b full-ordered) and different evaluation outcomes (g3a vs g3b orderings) from different Perspectives over the same corpus — the §5 failure condition does not arise. **Constraint verification (§6): zero visibility expansions, zero confidence mutations, zero governance bypasses, zero knowledge creations, zero truth mutations across the entire WS-C estate** — the automatic RETURN FOR AMENDMENT condition does not arise. **AC-C1-5-1..12 reviewed, none skipped — all SATISFIED** (mapping per the D1 deliverable). **Findings C5-F1..F6 classified** (four DISCLOSED ACCEPTABLE DIFFERENCE · one DOCUMENTATION DRIFT corrected · one recorded Authority-numbering disclosure) — no IMPLEMENTATION/BEHAVIOURAL/REPLAY DEFECT and no SEMANTIC DRIFT found. **Deliverables C5-D1..D6 produced** in the single review report `WS-C-M-C1-5-review-report.md` (D1 Acceptance Review with D2 Divergence · D3 Replayability · D4 Explainability · D5 Auditability assessments in-receipt · D6 Closure Recommendation) at lattice `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`. **Acceptance recommendation (§10): PASS** — all prior milestones accepted, all threshold tests pass, all AC-C1-5 criteria pass, and the evidence demonstrates genuine behavioural divergence while preserving Truth · Confidence · Visibility · Governance (ADDENDUM-08 §5 rule satisfied); **the PASS determination and the WS-C-1 COMPLETE · ACCEPTED recording remain the ECOS Authority's alone.** Filing UNCOMMITTED (rides the next preservation grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. **Awaiting the Authority's M-C1-5 review disposition; on PASS + acceptance, the WS-C Preservation Package executes per the ACTIVE checklist (§11 gate: only after WS-C COMPLETE · ACCEPTED by Authority act), and WS-C-2 / WS-D commissioning follows.** Source: this entry; the REVIEW-01 act; the review report; the M-C1-5 deliverables.

---

## §118 — 2026-12-04 — WS-C M-C1-5 DISPOSITION FILED — PASS · M-C1-5 COMPLETE · ACCEPTED · WS-C-1 PERSPECTIVE EXECUTION REALISATION COMPLETE · ACCEPTED · FIRST FULLY REALISED BEHAVIOURAL CAPABILITY · WS-C PRESERVATION PACKAGE + WS-D PROGRESSION AUTHORISED

**AUTHORITY-ECOS-F-15-WS-C-M-C1-5-DISPOSITION-01 filed verbatim** at `ECOS-F/` (DISPOSITION ISSUED; slot verified free; parent workstream AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01; parent review AUTHORITY-ECOS-F-15-WS-C-M-C1-5-REVIEW-01; chain Commission §102 → Addenda → M-C1-4 disposition §114 → Addenda-07/08 §115 → M-C1-5 execution §116 → REVIEW-01 §117 → Disposition §118 unbroken) — **PASS; M-C1-5 Perspective Acceptance COMPLETE · ACCEPTED.**

**Acceptance questions PA-1..PA-8 all YES — Accepted:** Perspective Runtime Infrastructure operational (PA-1) · behavioural divergence demonstrated over the same underlying corpus (PA-2) · different Perspectives produce different valid Initial Working Sets (PA-3) · perspective-weighted evaluation affects ordering and evaluation outcomes without mutating confidence (PA-4) · replay fidelity verified (PA-5) · selection and weighting explanations reconstructable from persisted records (PA-6) · audit chains complete and replayable (PA-7) · no DG-06 doctrine violations (PA-8).

**Acceptance criteria AC-C1-5-1..12 all SATISFIED** (executes · influences selection · influences evaluation · replay complete · explanation complete · audit complete · no visibility expansion · no confidence mutation · no governance bypass · no knowledge creation · provenance complete · suitable for Lens consumption).

**Review findings C5-F1..F6 all ACCEPTED:** C5-F1 Behavioural Divergence — the defining behavioural capability of WS-C-1 · C5-F2 Replay Fidelity (no drift) · C5-F3 Explainability (persisted evidence) · C5-F4 Auditability · C5-F5 Constraint Preservation (no fabrication/mutation/bypass/creation) · C5-F6 Behavioural Integrity (bounded, doctrine-compliant).

**Workstream assessment (§5): M-C1-1..M-C1-5 all COMPLETE · ACCEPTED. Workstream determination (§6): WS-C-1 Perspective Execution Realisation COMPLETE · ACCEPTED — the first fully realised behavioural capability of ECOS-F:15.** Authority observation (§7): the programme now demonstrates Perspective executes · selects · evaluates · replays · explains · audits, while preserving Truth · Canonical Confidence · Visibility · Governance. Authority determination (§10): Perspective Runtime · Selection · Evaluation · Replay · Audit · Explainability all = **Realised** for the Understanding Layer.

**Authorisation (§8): (1) WS-C Perspective Execution Preservation Package — preparation AND execution authorised; (2) progression toward WS-D Understanding Generation Realisation as the next major implementation stream.** Preservation alignment (§9): disposition joins the WS-C Preservation Package alongside M-C1-1..M-C1-5 verification reports, replay matrices, explanation matrices, audit reports and propagation records.

Executor note: the WS-C Preservation Package checklist gate (ACTIVE AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-CHECKLIST-01 §11 — preservation only after WS-C COMPLETE · ACCEPTED recorded by Authority act) is now SATISFIED by this disposition; all estate artefacts are preservation-ready and remain UNCOMMITTED pending the preservation execution commit. Next authorised activities: **WS-C Preservation Package preparation, then WS-D progression.** No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Source: this entry; the M-C1-5 disposition act; the REVIEW-01 act; the review report; the M-C1-5 deliverables.

---

## §119 — 2026-12-04 — WS-C PRESERVATION GRANT FILED + PACKAGE EXECUTED — WS-C-1 COMPLETE · ACCEPTED · PRESERVED · COMMITS IN BOTH ESTATES · STATE-OF-PLAY COMMISSION FILED (UNCOMMITTED-PRE-COMMIT)

**AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-01 filed verbatim** at `ECOS-F/` (APPROVED; commit message "ECOS-F-15 WS-C perspective execution realised"; **refresh 281 approved**) and **AUTHORITY-ECOS-F-15-IMPLEMENTATION-STATE-OF-PLAY-01 filed verbatim** (COMMISSIONED; Cross-Programme Assessment; SP-D1..D7; deliverables SP-R1..R7 — situational awareness before WS-D/E/F/S acceleration). **WS-C Perspective Execution Preservation Package EXECUTED** under the grant, governed by the ACTIVE checklist (§11 gate satisfied by the M-C1-5 disposition §118): **commits created in both estates** with the grant commit message verbatim — chorais (all WS-C authority acts, dispositions, review, checklist, grant, receipt, session-log §§102–119, active-tranche, tranche-map, INDEX through 281, State of Play commission) and lattice (the `internal/perspective/` implementation estate + all 12 WS-C acceptance reports under `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`). **Filled execution receipt filed** at `ECOS-F/AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-RECEIPT-01.md` — all checklist categories SATISFIED (Governance · Runtime · Working Set · Confidence · Replay & Audit · Behaviour Integrity); **candidate transition vacuously satisfied** (no M-C1 candidates exist anywhere under `.fugue/work/tranche-candidates/`; §27/§74 precedent); state records verified (INDEX refreshes 264/265/267/268/271/272/278/279/280 all present); fresh verification gates ALL PASS (gofmt 2 baseline flags · vet clean · go test ./... solo 39 pkgs zero failures incl. TestDM9 · -race full battery · registergen/behaviourgen -verify PASS empty-diff, register revision 18). Manifest deltas disclosed in the receipt: session-log scope §§102–118 extended to §§102–119 and INDEX scope extended by refresh 281 (WS-B-5 §73 precedent); receipt written pre-commit, hashes recorded in the post-commit addendum below; State of Play commission included in the chorais commit (disclosed). **WS-C-1 Perspective Execution Realisation = COMPLETE · ACCEPTED · PRESERVED** per Grant §7. Next authorised activity: **State of Play review execution** (SP-R1..R7) → Authority disposition → WS-D commissioning. Source: this entry; the preservation grant; the receipt; the State of Play commission.

**§119 post-commit addendum (UNCOMMITTED — rides the next grant):** preservation commit hashes recorded per the receipt §1 disclosure — **chorais `e14c7ac2`** (22 files · 4,041 insertions) · **lattice `ebba44c`** (21 files · 8,552 insertions); both estates' working trees verified clean post-commit. Commit message verbatim in both: "ECOS-F-15 WS-C perspective execution realised".

---

## §120 — 2026-12-04 — STATE-OF-PLAY REVIEW EXECUTED — SP-R1..R7 FILED · EVIDENCE-BASED · ADVISORY ONLY (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-IMPLEMENTATION-STATE-OF-PLAY-01 EXECUTED** (filed §119 post-preservation) — the commissioned Cross-Programme Assessment. **Execution record filed** at `ECOS-F/ECOS-F-15-implementation-state-of-play-execution-record.md` — **SP-R1..SP-R7 in-receipt** (ACA-08/09 execution-record precedent), entirely evidence-based over the committed programme record (evidence gathered via three parallel read-only sweeps: DG/shared-understanding corpus · IA-01..IA-09 contracts vs F14-D4-D4 matrix · full ADR register 0101–0159 + determination tokens). Headline findings: **doctrine 100% (DG-01..10 all closed)** · ADR register 0101–0159 **all ratified, none superseded/rejected** (partial supersedences dispositioned by ACA-09; A3 enhancement cluster 0136/0140/0144 + A2 clarifications C05/C06, C03/C04, C08, C11 AR-02 LIVE, C09/C12, C19 routed, none F:15-blocking) · IA-02/03/04 **Implemented** (declared divergences), IA-01/05/06/07/08 **Partially Implemented**, IA-09 **Not Yet Implemented** (mesh pause) — **IA-07-O2 the sole discharged IA obligation** (WS-B-1) · workstream matrix: WS-A COMPLETE · ACCEPTED; **WS-B COMPLETE · ACCEPTED · CLOSED · PRESERVED**; **WS-C-1 COMPLETE · ACCEPTED · PRESERVED** (WS-C-2 uncommissioned); WS-D/E/F NOT STARTED (WS-D progression authorised, no commission act); WS-S declared future programme · **remaining scope** (SP-R5): WS-C-2 lens chain/IES; WS-D RS-5..RS-16 minus realised stages + IA-05-O1..O4; WS-E maturity/re-evaluation/retrieval/promotion (IA-08 obligations, COND-DS-C gate); WS-F services/RS-1; WS-S declared · **risk posture** (SP-R6): Architectural MODERATE (generation half of IA-05 unproven; echo-only provider) · Retrofit LOW-MODERATE (record-keeping only — **stale IMPLEMENTATION-CHECKLIST-01 flagged for a refresh act, never silently corrected**; ADR-0143 status defect; F14 matrix subject paraphrases) · Replay LOW for realised stages / untested beyond (RS-9+) · Governance LOW-MODERATE (A2/A3 clusters, IA-07-O5/IA-08-O4/IA-09 dispositions unconfirmed, **WS-A-D8 F:13 ratification still missing — blocks tranche closure**) · **readiness** (advisory): WS-D READY · WS-E NOT READY · WS-F NOT READY · WS-S ready as companion. Quantified answer: **RS-3 and RS-4 of the DG-10 sixteen-stage runtime are realised, replayable, auditable and preserved; the remaining stages await WS-C-2/WS-D/WS-F.** Determinations explicitly reserved to the Authority. Filing UNCOMMITTED (rides the next grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Next authorised activity: **State-of-Play disposition by the Authority → WS-C-2 and/or WS-D commissioning.** Source: this entry; the State of Play commission; the execution record; the three evidence sweeps.

## §121 — 2026-12-05 — WS-C-2 EXECUTED — LENS CHAIN EXECUTION & INITIAL INTERPRETIVE SYNTHESIS · RS-5/RS-6 REALISED · 24-TEST RAT-C2 ESTATE PASS · ALL GATES GREEN · COMPLETE · REVIEW-READY (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01 ADDENDUM-09 (WS-C-2 Lens Chain Execution & Initial Interpretive Synthesis) received and filed verbatim** at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-WS-C-COMMISSION-ADDENDUM-09.md` and **executed** — realising DG-10 stages **RS-5 Lens Chain Execution and RS-6 Initial Interpretive Synthesis** atop the preserved WS-C-1 estate, with `internal/perspective/` consumed exactly as produced and never modified; the ADDENDUM-09 §6 readiness prerequisites were verified by the executor and recorded in the verification report (DG-06/07/09/10 CLOSED · Foundation Validation PASS · M-C1-1..M-C1-5 ACCEPTED · Perspective Runtime/Working Set/Replay/Explainability operational · WS-B-2/3/5 accepted · Authority chain operational). **Implementation estate — 7 source files, `lattice/internal/lens/`:** `lens.go` (lens runtime model) · `carriage.go` (lens carriage) · `ies.go` (Interpretive Eligibility Set) · `conflict.go` (lens conflict model) · `flows.go` (flow types: Serial · Parallel · Partitioned(Federated) · Rehydration · Hybrid) · `execute.go` (chain executor) · `synthesis.go` (interpretive synthesis); test estate `lens_test.go` (Golden G1–G9) + `acceptance_test.go` (Dark D1–D5 · Failure F1–F5 · Integration I1–I5). **24-test RAT-C2 estate — IDs minted by the executor (ADDENDUM-09 mandates areas, not IDs) — ALL PASS:** Golden RAT-C2-G1..G9 (lens A vs lens B distinct interpretive outcomes · serial/parallel/partitioned/rehydration/hybrid flows · conflict resolution · IES formation) · Dark RAT-C2-D1..D5 (empty lens chain · conflicting lens chain · competing lens outcomes · explicit-none perspective · empty working set — each posture explicitly disclosed, replayable, non-fabricated) · Failure RAT-C2-F1..F5 (lens creates knowledge · mutates confidence · bypasses visibility · bypasses governance · fabricates interpretation state — all refused, estate untouched) · Integration RAT-C2-I1..I5 (Perspective → Working Set → Lens Chain → Interpretive Synthesis → Replay/Attribution/Provenance/future consumption). **AC-C2-1..12 all SATISFIED; the ADDENDUM-09 §11 gate question — how did this lens chain produce this interpretive result? — is answerable through lens replay and audit alone from persisted records.** **Two production defects found and fixed during verification, disclosed in the verification report:** (1) **AB-3 absence-gate violation** — parameter identifier `federated` in `execute.go` (`executePosition`/`executePositionWithPlan`) caught by TestAbsenceGoldenEstate and renamed `partitioned`; the flow-type string "Federated" is unaffected (value-carried — AB-3 scans Go identifiers only); (2) **data race** in `planConcurrentFor` caught by `go test -race` (concurrent map writes), fixed by computing into per-goroutine distinct result slots joined after `wg.Wait()` before map construction; determinism re-verified via RAT-C2-G4. **Gates ALL GREEN:** `gofmt -l .` clean (2 known baseline flags: `internal/contract/gen/latticecontracts_gen.go` · `internal/harness/harness.go`) · `go vet ./...` clean · `go test ./... -count=1` PASS solo · `go test -race ./... -count=1` PASS solo · `go run ./cmd/registergen -verify` PASS empty-diff · `go run ./cmd/behaviourgen -verify` PASS empty-diff (0 orphans) — **register revision 18 held throughout; no new contract classes.** **Deliverables WS-C-2-D1..D8 filed** at `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/` — `WS-C-2-D1-lens-runtime-model.md` · `WS-C-2-D2-interpretive-eligibility-set-model.md` · `WS-C-2-D3-lens-conflict-model.md` · `WS-C-2-D4-flow-type-execution-model.md` · `WS-C-2-D5-interpretive-synthesis-model.md` · `WS-C-2-D6-lens-replay-report.md` · `WS-C-2-D7-lens-audit-report.md` · `WS-C-2-D8-lens-execution-reference-guide.md` — **plus `WS-C-2-execution-verification.md`** (readiness §6 verification · RAT-C2 area→ID mapping · AC-C2-1..12 mapping · gate answer · defect disclosures · gate results · standing disclosures · REVIEW-READY posture), style mirrored from the WS-C-1 receipt estate. **Standing disclosures carried in D1–D8:** intra-lens mode-chain interpretation of ADR-0123 D5 · substrate origins never Governance · zero-selector constraints · IES digest recomputed at terminalisation · constraint conflicts always Threshold/LP · met thresholds never restore eligibility · constraints re-apply per stage · Parallel snapshot semantics · Partitioned(Federated) empty-IES Partition-0 record · intra-lens conflicts recorded without accretion · Preserve disclosure accretions · aborting declaration not applied/partial stage record · explicit-none FlowType "" · Information-class admission disclosure · substrate deep-copied · RAT-C2 IDs minted · DecidedBy carries no rule index · aborted chains synthesise nothing ET1; prior standing disclosures remain carried (ADDENDUM-05 skipped 04→06 · LensStep.Position 0-based · Partitioned(Federated)/Rehydration binding SILENT in DG-07 routed to WS-D · explanation matrices corpus-ordered · FA-LENS Supersedes succession blocked pending register revision act RT-8). Filing UNCOMMITTED — the lattice estate (`internal/lens/` + 9 result files) rides the next preservation grant; never committed without an explicit Authority grant. **WS-C-2 COMPLETE · REVIEW-READY** — awaiting the Authority's WS-C-2 review and disposition. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Next authorised activity: **WS-C-2 disposition by the Authority → WS-D Understanding Generation commissioning.** Source: session-log §121; ADDENDUM-09; `WS-C-2-execution-verification.md`; deliverables D1–D8.

## §122 — 2026-12-05 — WS-C-2 DISPOSITION FILED — PASS · WS-C-2 COMPLETE · ACCEPTED · RS-5/RS-6 OPERATIONAL · WS-C PERSPECTIVE & LENS BEHAVIOUR LAYER COMPLETE · ACCEPTED · PRESERVATION AUTHORISED · WS-D COMMISSIONING AUTHORISED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-C-2-REVIEW-DISPOSITION-01 filed verbatim** at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` (chain Commission → ADDENDUM-09 → WS-C-2 execution §121 → Disposition §122 unbroken) — **PASS; WS-C-2 Lens Chain Execution & Initial Interpretive Synthesis COMPLETE · ACCEPTED.** Acceptance assessment **AC-C2-1..12 all SATISFIED** (Lens execution operational with replay/audit support · IES operational, attributable, replayable · flow types faithful to DG-07, replayable across execution paths · conflict handling deterministic, attributable, reconstructable · RS-6 Initial Interpretive Synthesis realised · lens replay operational · lens execution auditable · lens lineage preserved · no visibility bypass · no confidence mutation · no governance bypass · lens output suitable for downstream Understanding Generation consumption). **All four suites PASS** — Golden (particular significance attached by the Authority to **Different Lens Chains = Different Interpretive Outcomes** over the same working set) · Dark (all accepted postures replayable, attributable, explainable) · Failure (knowledge creation · confidence mutation · visibility expansion · governance bypass · interpretation fabrication all refused through the Lens layer) · Integration (**Perspective → Working Set → Lens Chain → Interpretive Synthesis** operational and replayable). **Findings all ACCEPTED:** C2-F1 **AB-3 Identifier Discipline** — the `federated` → `partitioned` correction aligns with the established identifier posture · C2-F2 **Concurrent Execution Determinism** — deterministic replay preserved despite concurrent execution surfaces · **C2-F3 Lens Position Semantics — 0-based Lens ordering accepted as the governing implementation posture (the LensStep.Position 0-based standing disclosure is now Authority-adopted).** **Runtime determination: RS-5 Lens Chain Execution = Operational · RS-6 Initial Interpretive Synthesis = Operational — the act records the first six runtime stages as realised (RS-2..RS-6 listed Operational; RS-1 remains WS-F scope per SP-R4), while RS-7 onward remain WS-D scope.** **Workstream determination: WS-C-2 COMPLETE · ACCEPTED — the behavioural interpretation layer is now realised; the Authority records WS-C (Perspective & Lens Behaviour Layer) COMPLETE · ACCEPTED with Perspective = Realised · Lens = Realised · Interpretive Synthesis = Realised · Perspective Replay = Realised · Lens Replay = Realised for the Understanding Layer.** Authority observation (§7): the Understanding Runtime can now answer **Why?** through Perspective and **How?** through Lens using replayable and auditable execution paths; the next major runtime question — **What does this mean?** — is owned by WS-D Understanding Generation Realisation. **Authorisations received (§8): WS-C Preservation Package execution under the active preservation checklist, and preparation and commissioning of WS-D Understanding Generation Realisation as the next primary implementation stream.** Preservation posture: the package is staged per the ACTIVE checklist (§11 gate now satisfied — WS-C COMPLETE · ACCEPTED recorded by Authority act); per the PRESERVATION-01 precedent, preservation **commits** require the explicit grant carrying the commit message and approved refresh number — the estate (chorais record updates §§121–122, ADDENDUM-09, this disposition, the State-of-Play execution record; lattice `internal/lens/` + 9 result files) remains UNCOMMITTED and rides the grant when issued. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Next authorised activity: **WS-C Preservation Package execution upon the Authority's grant (commit message + refresh number) → WS-D commissioning.** Source: session-log §122; AUTHORITY-ECOS-F-15-WS-C-2-REVIEW-DISPOSITION-01; the WS-C-2 verification estate.

## §123 — 2026-12-05 — WS-C PRESERVATION GRANT FILED + PACKAGE EXECUTED — WS-C PERSPECTIVE & LENS BEHAVIOUR LAYER COMPLETE · ACCEPTED · PRESERVED · COMMITS IN BOTH ESTATES · CLOSURE REVIEW COMMISSION FILED (UNCOMMITTED-PRE-COMMIT)

**AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-01 filed verbatim** at `ECOS-F/` (APPROVED; commit message "ECOS-F-15 WS-C behaviour layer realised"; **refresh 285 approved**) and **AUTHORITY-ECOS-F-15-WS-C-CLOSURE-REVIEW-01 filed verbatim** (COMMISSIONED; Behaviour Layer Closure Review; CR-1..CR-6; deliverables CR-D1..D5 — determines whether WS-C may be formally closed before WS-D). **Grant-ID reuse disclosure:** the Authority reissued the Grant ID (previously used for the WS-C-1-only grant executed §119); the new grant is filed verbatim as `AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-01-2.md` (filing note in the act; body unaltered); this receipt numbered RECEIPT-02 accordingly. **WS-C Perspective & Lens Behaviour Layer Preservation Package EXECUTED** under the grant, governed by the ACTIVE checklist (§11 gate satisfied by the WS-C-2 REVIEW-DISPOSITION §122): **commits created in both estates** with the grant commit message verbatim — chorais (ADDENDUM-09 + WS-C-2 REVIEW-DISPOSITION-01 + grant + receipt + closure-review commission; session-log §§102–123; active-tranche; tranche-map `:15-ws-c2-*` chain + preservation entry; INDEX through 285; State-of-Play execution record) and lattice (`internal/lens/` implementation + test estate + the 9 WS-C-2 result files D1–D8 + execution verification report). **Filled execution receipt filed** at `ECOS-F/AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-RECEIPT-02.md` — all checklist categories SATISFIED (Governance · Perspective Layer · Lens Layer · Behaviour · Replay · Verification); **candidate transition vacuously satisfied (unchanged since RECEIPT-01)** — `.fugue/work/tranche-candidates/ECOS-F-15/WS-C/` holds only the DISPOSITIONED DG-06/07/09/10 determination packs, no milestone candidates; state records verified (INDEX refreshes 264/265/267/268/271/272/278/279/280/283/284 all present, grep-verified; refresh 282 not enumerated in the grant but its bullet + execution record co-committed for contiguity — disclosed). **Fresh verification gates ALL PASS (2026-12-05):** gofmt 2 baseline flags · vet clean · solo suite all packages ok incl. DM9 access-alignment · **-race full battery EXIT 0, 40 packages ok, zero FAIL / zero DATA RACE** · registergen/behaviourgen -verify PASS empty-diff — **register revision 18 standing.** Environmental disclosure (standing, carried): the postgres corpus-conformance test collided in two full-suite runs during this window ("no maintenance PostgreSQL server reachable" — transient connection exhaustion under concurrent package execution; the server was reachable throughout per direct probe); passes solo and on retry and in the final solo + -race runs — environmental, never fixed; additionally disclosed: under the collision the corpus test's provider skip surfaces as a parent-level FAIL (`runAll` closure captures the parent `t`, so a subtest skip Goexits the parent) — latent test-harness defect recorded for a future maintenance act, not corrected in this window. Manifest deltas disclosed in the receipt: session-log scope §§102–122 → §§102–123; INDEX scope extended by refreshes 283/284 (in grant) + 285 (in-window) + 282 co-commit; closure-review commission co-committed (State-of-Play precedent). **WS-C Perspective & Lens Behaviour Layer = COMPLETE · ACCEPTED · PRESERVED** per Grant §6 — Perspective = Realised · Lens = Realised · Interpretive Synthesis = Realised as preserved programme assets; **the "Why?" and "How?" layers of the Understanding Runtime are concluded.** Next authorised activity: **Closure Review execution (CR-D1..D5) → Authority determination → WS-D commissioning.** Source: this entry; the preservation grant (-01-2); RECEIPT-02; the closure review commission.

**§123 post-commit addendum (UNCOMMITTED — rides the next grant):** preservation commit hashes recorded per RECEIPT-02 §1 disclosure — **chorais `689b4840`** (10 files · 1,056 insertions) · **lattice `2c89bc6`** (19 files · 5,845 insertions); both estates' working trees verified clean post-commit. Commit message verbatim in both: "ECOS-F-15 WS-C behaviour layer realised".

## §124 — 2026-12-05 — WS-C CLOSURE REVIEW EXECUTED — CR-D1..D5 FILED · ALL §5 CLOSURE CRITERIA SATISFIED · CR-1..CR-6 ALL YES · RECOMMEND CLOSURE · ADVISORY · AWAITING AUTHORITY DETERMINATION (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-C-CLOSURE-REVIEW-01 executed** (commissioned and co-committed §123; SP-R1..R7 execution-record precedent — advisory only, determination reserved to the Authority). **Execution record filed** at `ECOS-F/AUTHORITY-ECOS-F-15-WS-C-CLOSURE-REVIEW-EXECUTION-RECORD-01.md` — **CR-D1..CR-D5 in-receipt.** **CR-D1 Behaviour Capability Matrix:** 12 capabilities across the Perspective and Lens layers, all **Realised · Operational** (Perspective Runtime · Initial Working Set · Confidence Profiles · Weighted Evaluation · Replay & Audit · Acceptance · Lens Runtime/RS-5 · IES · Flow Types · Conflict Handling · Interpretive Synthesis/RS-6 · Lens Replay & Audit), each anchored to its Authority disposition act and RAT test estate; behavioural divergence demonstrated and Authority-accepted at both layers (Different Perspectives → different working sets/orderings; **Different Lens Chains → Different Interpretive Outcomes** — particular significance attached by the Authority). **CR-D2 Runtime Stage Closure Matrix:** RS-2..RS-6 **Operational** (as recorded by the WS-C-2 disposition §5) · RS-1 WS-F scope Not Started · RS-7..RS-16 WS-D scope Not Started — **6 of 16 stages operational; the behavioural half of the runtime is realised, the generation half untouched (exactly the WS-D charter)**; stage-name glosses for RS-1/RS-2 disclosed as executor glosses anchored to SP-R1/SP-R5, carrying no new determination. **CR-D3 Remaining Behaviour Concerns Register:** 10 concerns catalogued, **all routed or disclosed, none an unresolved behavioural blocker** — Partitioned(Federated)/Rehydration DG-07 SILENT binding (routed WS-D) · FA-LENS Supersedes (RT-8) · explanation-matrix ordering (adopted) · intra-lens mode chain ADR-0123 D5 (carried D1–D8) · DecidedBy no rule index (carried) · echo-only provider (WS-D work) · perspective conflict-resolution/inheritance deferral (future scope) · corpus-test parent-`t` capture (maintenance act; environmental trigger only) · **WS-A-D8 F:13 ratification missing (blocks TRANCHE closure, not behaviour-layer closure — carried forward as standing condition)** · IA-07-O5/IA-08-O4/IA-09 dispositions unconfirmed (routed per SP-R3). **CR-D4 Closure Assessment:** all six §5 closure criteria satisfied by Authority determination acts (Perspective Runtime · Working Set Formation · Perspective Confidence · Perspective Replay · Lens Runtime · Interpretive Synthesis — each = Realised, act-cited); **review questions CR-1..CR-6 all YES** — Why? and How? answered through executable, replayable, auditable, explainable evidence; WS-D free to focus on What does this mean? **CR-D5 Authority Recommendation: RECOMMEND CLOSURE** — WS-C may be recorded **COMPLETE · ACCEPTED · PRESERVED · CLOSED**, with the standing condition that **WS-A-D8 F:13 ratification must be resolved before ECOS-F:15 tranche closure.** Determination reserved to the Authority. Filing UNCOMMITTED (rides the next grant). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Next authorised activity: **WS-C closure determination by the Authority → WS-D commissioning.** Source: session-log §124; AUTHORITY-ECOS-F-15-WS-C-CLOSURE-REVIEW-01; the closure review execution record; RECEIPT-02; the WS-C disposition estate.

## §125 — 2026-12-05 — WS-C CLOSURE DISPOSITION FILED — PASS · CLOSE WS-C ADOPTED · WS-C BEHAVIOUR LAYER COMPLETE · ACCEPTED · CLOSED · WS-D TRANSITION AUTHORISED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-C-CLOSURE-DISPOSITION-01 filed verbatim** at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` (chain Closure Review §124 → Disposition §125 unbroken) — **PASS; the Authority adopts the CR-D5 recommendation: CLOSE WS-C.** **Closure questions CR-1..CR-6 all YES — Accepted** (Behaviour Layer realised · Why?/How? answered — Perspective and Lens execution realised · behaviour replayable, auditable, explainable · WS-D free to focus on What does this mean?). **Workstream determination:** WS-C-1 COMPLETE · ACCEPTED · PRESERVED · WS-C-2 COMPLETE · ACCEPTED · therefore **WS-C Behaviour Layer COMPLETE · ACCEPTED.** **Outstanding concerns (§4):** the Authority accepts the closure-review finding that all remaining items are Routed · Deferred · Future Workstream Concerns and **not Behaviour Layer blockers — in particular WS-A-D8 F:13 ratification remains a tranche-closure concern rather than a WS-C concern** (carried forward as the standing tranche-closure blocker). **Programme position (§5): WS-B COMPLETE · ACCEPTED · PRESERVED · WS-C COMPLETE · ACCEPTED — Why? (Perspective) and How? (Lens) realised within the Understanding Runtime.** **Authorisations received (§6): WS-C Preservation Completion under the active preservation package, and WS-D Understanding Generation Realisation as the next dominant implementation stream.** Preservation posture: the preservation package itself already executed (commits `689b4840`/`2c89bc6`); "Preservation Completion" is read as the commit of the post-preservation closure records — **per the PRESERVATION-01 precedent, commits require the explicit grant carrying the commit message and approved refresh number, which this disposition does not carry; the post-preservation estate (§123 post-commit addendum, §124 closure-review record, §125 disposition record, active-tranche/tranche-map/INDEX updates, closure-review execution record, this disposition) remains UNCOMMITTED and rides the preservation-completion grant when issued.** Authority observation (§7): the programme has crossed a meaningful boundary — remaining F:15 work is no longer primarily Foundations/Governance/Interpretation but **Generation · Understanding · Candidate Production · Engram Production; the central question for the next phase is What does this mean? — the defining responsibility of WS-D.** **Authority determination (§8): WS-C Behaviour Layer COMPLETE · ACCEPTED · CLOSED — transition into WS-D authorised.** No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION. Next authorised activity: **WS-C Preservation Completion upon the explicit grant (commit message + refresh number) → WS-D commissioning.** Source: session-log §125; AUTHORITY-ECOS-F-15-WS-C-CLOSURE-DISPOSITION-01; the closure review execution record.

## §126 — 2026-12-05 — F:13 RATIFICATION FILED — WS-A-D8 DISCHARGED · STANDING TRANCH-CLOSURE BLOCKER REMOVED · F:13 COMPLETE · ACCEPTED · RATIFIED (UNCOMMITTED)

**AUTHORITY-ECOS-F-13-RATIFICATION-01 filed verbatim** at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` (cross-programme act — F:13 ratification issued within the F:15 record per the ECOS-F act-filing convention). **Determination: ECOS-F:13 COMPLETE · ACCEPTED · RATIFIED — a valid and authoritative predecessor to ECOS-F:15** (§6), ratifying the accepted F:13 estate (Approved Architecture Decisions · Accepted Programme Determinations · Accepted Runtime Contracts · Accepted Foundation Models · Accepted Registry Structures · Accepted Supporting Doctrine, §2) and recording the nine F:13 principles (Replayability · Auditability · Traceability · Attribution · Contract-First Design · Explicit Governance · Fail-Closed Behaviour · Deterministic Reconstruction · Lineage Preservation) as **validated by their subsequent implementation and use within F:15** (§3). **Dependency resolution (§4): WS-A-D8 F:13 Ratification = DISCHARGED** — the dependency identified during Foundation Validation, the WS-B Closure Review and the Implementation State-of-Play is satisfied. **Programme impact (§7): no remaining tranche-closure blocker exists relating to F:13 ratification; WS-A-D8 CLOSED; future closure activity shall not treat F:13 ratification as an outstanding dependency.** This directly discharges the **standing tranche-closure blocker** carried through the WS-B closure disposition, the Foundation Validation estate, the State-of-Play assessment (SP-D6/SP-D7) and the WS-C Closure Review (CR-D3 concern #9 — "blocks TRANCHE closure, not behaviour-layer closure") — with its removal, the last recorded blocker to ECOS-F:15 tranche closure is cleared; remaining closure posture is governed by the active-tranche and preservation discipline, not by any recorded blocker. Authority observation (§8): no new doctrine introduced — the act formally confirms the F:13 architecture was sufficiently correct to support real implementation, validation, preservation and behavioural realisation in F:15. **Authority determination (§9): ECOS-F:13 RATIFIED · WS-A-D8 DISCHARGED · F:13 Closure Dependency REMOVED — future programme reviews treat the F:13 foundation as fully resolved.** Executor note: no lattice estate impact (governance-only act; no runtime surface). Filing UNCOMMITTED (rides the next grant together with the post-preservation closure records). No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING BEHAVIOUR REALISATION, with **no remaining tranche-closure blockers** recorded. Next authorised activity: **WS-C Preservation Completion upon the explicit grant (commit message + refresh number) → WS-D commissioning.** Source: session-log §126; AUTHORITY-ECOS-F-13-RATIFICATION-01.

## §127 — 2026-12-05 — WS-C PRESERVATION COMPLETION EXECUTED — COMMIT AUTHORISED · MESSAGE "ECOS-F-15 WS-C BEHAVIOUR LAYER REALISED" · REFRESH 289 APPROVED · POST-COMMIT ADDENDUM FOLLOWS (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-01 (third issuance — Grant-ID reuse disclosed, standing; filed verbatim as `-01-3.md`) received and EXECUTED** — the grant carries the commit message **"ECOS-F-15 WS-C behaviour layer realised"** (§4 verbatim; same message as the refresh-285 preservation commit `689b4840` — two commits sharing one message, disclosed) and **approved refresh 289** (§5), satisfying the PRESERVATION-01 precedent gate that blocked commit of the post-preservation closure estate. **Preservation scope verified against the estate** — Authority acts (Commission · ADDENDA-01..04/06/07/08/09 · all dispositions · Closure Review commission + execution record · WS-C-CLOSURE-DISPOSITION-01), runtime evidence (WS-C-1 estate `e14c7ac2` · WS-C-2 nine-file result estate `2c89bc6` · acceptance review estate `689b4840`), behavioural evidence (selection/confidence/replay/explanation/divergence matrices), and state records **session-log §§102–126 · active-tranche · tranche-map WS-C entries · INDEX refreshes 264–288** — with the §§124–126 and refreshes 286–288 post-preservation records committed under this grant, and **refresh 289 (this grant's execution record) co-committed** per the refresh-285 precedent. **AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-RECEIPT-03 filed** — all checklist categories (Governance · Perspective Layer · Lens Layer · Behaviour Layer · Replay Layer · Verification Estate) **SATISFIED**; validation posture: lattice unchanged and clean at `2c89bc6` since the refresh-285 full `-race` battery (EXIT 0, 40 packages ok, zero FAIL/DATA RACE; register revision 18 standing, empty-diff) — standing battery evidence carried forward for the unchanged code estate, no fresh battery re-run; chorais changes governance-records-only. Standing disclosures carried (Grant-ID reuse third issuance · ADDENDUM-05 skip · shared commit message · WS-A-D8 discharged via §126 within scope). **Preservation completion commits now execute with the granted message verbatim; WS-C = COMPLETE · ACCEPTED · PRESERVED per Grant §6 — the "Why?" (Perspective) and "How?" (Lens) layers are preserved programme assets.** Next authorised activity: **WS-D Understanding Generation Realisation — commission received, filing and execution planning follow this commit (§128).** Source: session-log §127; AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-01-3; AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-RECEIPT-03.

**§127 post-commit addendum (UNCOMMITTED — rides the next grant):** preservation-completion commit hash recorded per RECEIPT-03 §3 disclosure — **chorais `e272e4d9`** (9 files · 699 insertions; includes AUTHORITY-ECOS-F-13-RATIFICATION-01 · WS-C-CLOSURE-DISPOSITION-01 · closure-review execution record · preservation grant `-01-3.md` · RECEIPT-03 · §§124–127 · active-tranche/tranche-map/INDEX propagation through refresh 289); lattice unchanged at `2c89bc6` (no lattice delta in this grant — governance-records-only preservation completion); chorais working tree verified clean post-commit. Commit message verbatim: "ECOS-F-15 WS-C behaviour layer realised". **WS-C = COMPLETE · ACCEPTED · PRESERVED per Grant §6.**

## §128 — 2026-12-05 — WS-D COMMISSION RECEIVED AND FILED — UNDERSTANDING GENERATION REALISATION · RS-7..RS-15 OWNED · ADDENDUM-02 SKIPPED (01→03) DISCLOSED · REAL-LLM EXECUTION HOLD ACKNOWLEDGED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01 + ADDENDUM-01 (WS-D Verification Matrix) + ADDENDUM-03 (Real LLM Validation & Prompt Discipline) filed verbatim** at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` (post-preservation-completion commit `e272e4d9`; UNCOMMITTED, riding the next grant). **ADDENDUM-02 is absent from the received chain (ADDENDUM-01 → ADDENDUM-03) — skip disclosed, standing posture identical to the WS-C ADDENDUM-05 skip (04→06); the executor does not invent or reconstruct skipped addenda.** **Commission received:** WS-D owns the generation half of DG-10 — **RS-7 Reasoning Goal Resolution · RS-8 Understanding Strategy Resolution · RS-9 Provider Execution · RS-10 Understanding Result · RS-11 Derived Assertion Proposal Generation · RS-13 Derived Assertion Candidate Construction · RS-14 Engram Candidate Construction · RS-15 Governance Handoff** (RS-16 remains a governance boundary, outside the runtime; RS-12 unaddressed in the received act — numbering gap disclosed, no executor inference). Foundations consumed as fixed inputs: DG-01..DG-10, WS-B COMPLETE · ACCEPTED · PRESERVED, WS-C COMPLETE · ACCEPTED · PRESERVED — no closed determination may be reopened. **Objective: transform Perspective + Lens into Understanding Result → Derived Assertion Proposals → Derived Assertion Candidates → Engram Candidates, preserving Proposal ≠ Candidate ≠ Assertion and Understanding Proposes / Governance Decides.** Success criteria AC-D-1..15 received. **Readiness checklist verified from the executor estate (pre-implementation):** WS-B CLOSED · PRESERVED, Foundation Validation PASS, WS-C COMPLETE, Perspective Runtime / Initial Working Set / Perspective Confidence / Lens Runtime / Interpretive Synthesis operational (RS-2..RS-6 per the WS-C-2 disposition §5), Understanding Event / Replay / Identity / Attribution / Governance chain operational (WS-B), event/perspective/lens/confidence/provenance lineage complete — **readiness posture: READY, all checklist areas satisfied by recorded dispositions.** **ADDENDUM-03 execution hold acknowledged and recorded: no Real-LLM validation may commence automatically — Real-LLM testing requires Explicit Authority Confirmation immediately before execution, is a validation activity (not development), occurs only after WS-D behaviour/replay/attribution/audit/generation pass deterministic and local verification, and all Real-LLM validation activity is PAUSED pending that confirmation.** Executor execution posture: WS-D proceeds deterministic-first — local/deterministic provider surfaces (the echo-provider lineage) before any external model execution; prompt-discipline matrices (WS-D-LLM-D1..D5) deferred to the validation phase under the hold. Verification burden per ADDENDUM-01: Golden/Dark/Failure/Integration mandatory for every milestone; RAT-D-G1..G8, RAT-D-D1..D6, RAT-D-F1..F8, RAT-D-I1..I8 estates; WS-D-VTM-01 traceability matrix deliverable; thresholds 100% all suites, no partial acceptance. Next authorised activity: **WS-D deterministic implementation (RS-7 → RS-15) under the ADDENDUM-01 verification matrix.** Source: session-log §128; AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01; ADDENDUM-01; ADDENDUM-03.

## §129 — 2026-12-05 — WS-D-UR-01 EXECUTED — UNDERSTANDING RESULT STRUCTURE REVIEW FILED · CANONICAL UR DEFINED · CANDIDATE MAPPING MATRIX PRODUCED · PROMPT DISCIPLINE REVIEWED · REAL-LLM HOLD HONORED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01 ADDENDUM-04 received, filed verbatim** at `ECOS-F/` (ADDENDUM chain 01 → 03 → 04; ADDENDUM-02 skip standing from §128) and **WS-D-UR-01 Understanding Result Structure Review executed** — deliverable filed at lattice `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-D-UR-01-understanding-result-structure-review.md`. **Execution hold honored in full:** no Real-LLM validation performed, no external provider contacted, no prompt executed against a real model — deterministic design deliverable only; both the ADDENDUM-03 §2 hold and the ADDENDUM-04 §2 supplementary hold remain in force pending explicit Authority confirmation. **Core determinations (UR-1..UR-5 answered):** (1) the canonical Understanding Result is a **runtime condition, never a new record class** — register revision 18 stands, no new contract classes; persisted carriage is the existing FA-UNDERSTANDING descriptive blocks and FA-UNDERSTANDING-EVENT structured fields, honouring DG-10 and INV-8-15; (2) the UR schema is the declared element shape of the `Understanding Results` block, pinned per execution through the Event Determinism Profile/Replay Metadata for byte-identical replay (INV-8-21/8-22 posture; **no wall-clock time inside the UR**); (3) the UR document carries four owner-classified field groups — **Provider-Supplied (15 fields: Summary · Findings · Evidence References · Reasoning Trace · Proposed Assertions · Proposed Relationships · Explanation · Confidence Recommendations), Runtime-Supplied (8: Schema Version · Result Index · Event identity · Execution/Synthesis/WorkingSet digests · Confidence Carriage · Provider Key declared-verified), Derived (2: Result Digest · Validation Outcome), Governance-Supplied (1: Governance Constraint Context)** — AC-UR-1 satisfied; (4) the provider output contract is **one structured YAML document, nine fixed sections, zero ad-hoc parsing** — anchoring integrity (evidence resolves to admitted working-set references only), quotation-only evidence, ordinal integrity (0-based, C2-F3 posture), strategy-declared vocabulary membership (C6: no global taxonomy invented — RS-8 pins the vocabularies), optional-means-optional confidence recommendations (DP-DA-G/ACM-4 posture), and structural exclusion of governance-decision fields (Provider ≠ Authority, RAT-D-F1 posture); (5) the **Candidate Mapping Matrix** shows the complete typed transform chain UR field → Derived Assertion Candidate field (ratified WS-B-5-D3 shape: Content · Status · optional Producer Confidence Recommendation · mandatory Lineage{Understanding Event · Produced By · Evidence References}) → FA-ENGRAM field → governance-decided FA-ASSERTION — with `Fact Status`, `Canonical Confidence`, `Visibility Classification`, `Approval State` reachable **only** through RS-15/RS-16; Proposal ≠ Candidate ≠ Assertion structurally preserved; (6) the canonical five-part prompt template (preamble · pinned input echo · IES-ordered fenced corpus · inline output schema with enumerated vocabularies · prohibitions) assessed against all six ADDENDUM-04 §6 requirements and PD-1..PD-5 — WS-D-LLM-D1 (Prompt Review Matrix) and WS-D-LLM-D2 (Prompt Correction Report) remain HELD for the validation phase. **AC-UR-1..6 all satisfied in the review** (AC-UR-6 design-posture-satisfied, execution HELD). Constraints carried: C1 register discipline (registergen/behaviourgen empty-diff) · C2 condition-not-record · C3 determinism · C4 reserved-token floor applied at enforced carriage boundaries, no invented exemptions · C5 deterministic-first echo provider implements the identical schema (the hold does not fork the structure) · C6 strategy-declared vocabularies. Disclosures: RS-12 numbering gap (no inference) · relationship-candidate construction marked future WS-D stage work (received candidate machinery covers encapsulated Derived Assertion Candidates only). **Recommended sequence recorded: RS-7 → RS-8 → RS-9/RS-10 → RS-11/RS-13/RS-14 → RS-15, then Real-LLM validation only on explicit confirmation.** Review-READY — awaiting Authority review and acceptance of the UR structure, provider output contract and structured prompt discipline before RS-7/RS-8 implementation proceeds. Source: session-log §129; WS-D-UR-01; AUTHORITY-ECOS-F-15-WS-D-COMMISSION-ADDENDUM-04.

## §130 — 2026-12-05 — WS-D-UR-01 DISPOSITION RECEIVED AND FILED — PASS · COMPLETE · ACCEPTED · UR STRUCTURE / PROVIDER OUTPUT CONTRACT / PROMPT DISCIPLINE APPROVED · REAL-LLM HOLD MAINTAINED · RS-7/RS-8 IMPLEMENTATION AUTHORISED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-D-UR-01-DISPOSITION-01 filed verbatim** at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` (chain Commission → ADDENDUM-04 → WS-D-UR-01 execution §129 → Disposition §130 unbroken) — **PASS; the Authority accepts the Understanding Result Structure Review and determines WS-D-UR-01 COMPLETE · ACCEPTED.** **Core determinations all APPROVED:** UR-1 — the four-group UR field model (**Group A Result Identity & Lineage · Group B Interpretive Content · Group C Candidate-Bearing Content · Group D Confidence & Governance Context**) and the ownership classification (**Provider-Supplied · Runtime-Supplied · Derived · Governance-Supplied**) adopted as the canonical Understanding Result ownership model; UR-2 — provider output boundaries fixed (providers supply Interpretive Content · Candidate Proposals · Relationship Proposals · Confidence Recommendations, and **never** Authority · Governance Decisions · Canonical Confidence · Fact Status · Visibility Decisions); UR-3 — result digests, validation outcomes and replay identity remain runtime-derived and deterministic; UR-4 — the complete mapping **Understanding Result → Proposal → Candidate → Engram Candidate → Assertion (Governed)** accepted as the governing transformation chain. **Structured output contract APPROVED:** the nine-section provider-output structure (Summary · Findings · Evidence · Reasoning Trace · Proposed Assertions · Proposed Relationships · Confidence Recommendations · Explanation · Schema Version) with the declared runtime lineage surfaces; the Authority specifically endorses **Structured Extraction > Ad-hoc Parsing** for all future provider integrations. **Prompt discipline APPROVED:** PD-1..PD-5 and UR-1..UR-4 adopted as mandatory preconditions for future Real-LLM execution; **Real-LLM Hold REMAINS IN FORCE** — WS-D-LLM-D1 Prompt Review Matrix, WS-D-LLM-D2 Prompt Correction Report and explicit Authority confirmation remain mandatory before any live-model testing. **Acceptance criteria AC-UR-1..6 all SATISFIED.** **Findings all ACCEPTED:** UR-F1 — Understanding Result Is Not A Record Class (**UR = Runtime Condition**; no new contract class required — register revision 18 stands); UR-F2 — Proposal / Candidate / Assertion separation preserved **as a structural property, not a process convention**; UR-F3 — the no-wall-clock and byte-identical replay posture adopted as the governing WS-D generation model. **Authorisation received: progression to RS-7 Reasoning Goal Resolution and RS-8 Understanding Strategy Resolution under the existing WS-D commission and verification matrix, with the canonical Understanding Result structure (WS-D-UR-01) treated as fixed input for those stages.** Executor proceeds deterministic-first per §128 posture: implementation estate `lattice/internal/generation/` (goal.go · strategy.go), UR schema version `ur-1` pinned by strategy, strategy-declared vocabularies per UR-01 C6, digests via the sha256/writeDigestLine convention, store.ET1 typed errors, conditions-not-records, carriage into `gen.UnderstandingEvent` via the existing `WithReasoningGoal`/`WithUnderstandingStrategy` constructors only. Verification estate per ADDENDUM-01: RAT-D-G1 (Working Set → Reasoning Goal explainable) · RAT-D-G2 (Reasoning Goal → Strategy attributable) · RAT-D-D1 (missing goal → disclosed failure) · RAT-D-D2 (missing strategy → disclosed failure) · refusal postures · RAT-D-I1 integration (Perspective → Working Set → Lens → Synthesis → Goal). Filing and propagation UNCOMMITTED — rides the next grant. Next authorised activity: **RS-7/RS-8 deterministic implementation → verification estate → Authority disposition.** Source: session-log §130; AUTHORITY-ECOS-F-15-WS-D-UR-01-DISPOSITION-01.

## §131 — 2026-12-05 — WS-D RS-7/RS-8 EXECUTED — REASONING GOAL RESOLUTION + UNDERSTANDING STRATEGY RESOLUTION IMPLEMENTED · UR-01 STRUCTURE AS FIXED INPUT · RAT-D G1/G2 · D1/D2 · I1 ESTATE GREEN · FULL RACE BATTERY PASS · REAL-LLM HOLD HONORED · REVIEW-READY (UNCOMMITTED)

**WS-D RS-7 Reasoning Goal Resolution and RS-8 Understanding Strategy Resolution implemented** in lattice under the UR-01 disposition authorisation (§130), with the canonical Understanding Result structure treated as fixed input — implementation estate `lattice/internal/generation/` (doc.go package discipline · goal.go RS-7 ResolvedReasoningGoal condition with Aim resolved from the RS-6 synthesis interpretive-aim carriage under the Declared Pin posture DG-06 DP-P8, lineage digests Synthesis/Execution/WorkingSet, mandatory requester/executor attribution, Digest, ResolveReasoningGoal + ReplayReasoningGoal with drift refusal · strategy.go RS-8 URSchemaVersion `ur-1` pinned, StrategyVocabularies/StrategyDeclaration/ResolvedStrategy, ResolveStrategy pinning schema plus four mandatory sorted unique non-blank vocabulary membership sets FindingClasses · ProposalClasses · StatusRecommendationClasses · RelationshipTypes, ReplayStrategy with drift refusal · carriage.go CarryGoal/CarryStrategy exclusively via the ratified `understandingevent.WithReasoningGoal`/`WithUnderstandingStrategy` constructors · helpers.go NUL-key digest-line convention identical to lens/perspective). **Stages hold conditions, never records** — no store access in any stage signature, no new contract classes (register revision 18 stands), no wall-clock, byte-identical replay. **Verification estate filed** at lattice `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-D-RS7-RS8-goal-strategy-resolution-verification.md` — RAT-D-G1 (Working Set → Goal explainable, carriage keys complete) · RAT-D-G2 (Goal → Strategy attributable, GoalDigest pinned, vocabularies pinned sorted) · RAT-D-D1 (missing goal → disclosed ET1 refusal naming RAT-D-D1, never defaulted) · RAT-D-D2 (missing strategy → disclosed ET1 refusal) · refusal postures (aborted chain, nil synthesis/goal, lineage/attribution floors, unknown schema revision `ur-2`, empty/duplicate/blank vocabulary members, replay drift on both stages) · RAT-D-I1 full integration (Perspective → Working Set → Lens → Synthesis → Goal → Strategy → Event carriage, replay byte-identical, zero estate writes asserted) · explicit-None integration posture (RS-7/RS-8 resolve over an explicit-None chain; explicit-None lens execution requires empty FlowType — DP-P9 posture, disclosed) — 16 pinned tests, all PASS. **Gates all GREEN:** gofmt clean · vet clean · `go test ./internal/generation/` PASS · `go test -p 1 ./...` all packages PASS (solo sequential; postgres concurrency collision pre-existing provider topology) · **`go test -race -p 1 ./...` full race battery PASS — every package, including internal/generation (1.539s), lens, perspective, all store backends and the tests harness (22.504s); no races, no hangs** · `registergen -verify` empty-diff (revision 18 held) · `behaviourgen -verify` empty-diff · AB-3 absence gate clean. **Real-LLM hold honored in full and REMAINS IN FORCE** — RS-7/RS-8 are deterministic stages requiring no provider surface; no provider execution, no prompt against a real model, no external provider contact; WS-D-LLM-D1/D2 remain HELD pending explicit Authority confirmation. Deferred to successor stages (not partial failures): RAT-D-G3..G8 · D3..D6 · F1..F8 · I2..I8 (RS-9 Provider Execution, RS-10 Understanding Result, RS-11/13/14 candidate construction, RS-15 Governance Handoff, full-chain replay). Disclosures: explicit-None empty-FlowType execution path (D2) · vocabulary sets pinned sorted so replay is order-insensitive at declaration and order-stable at pin (D3) · RS-12 numbering gap stands. **WS-D RS-7/RS-8 COMPLETE · REVIEW-READY — awaiting Authority disposition. On PASS, RS-9/RS-10 are the next authorised stages, both under the Real-LLM hold.** Filing and propagation UNCOMMITTED — rides the next grant. Source: session-log §131; AUTHORITY-ECOS-F-15-WS-D-UR-01-DISPOSITION-01.

## §132 — 2026-12-05 — WS-D RS7-RS8 DISPOSITION RECEIVED AND FILED — PASS · RS-7/RS-8 COMPLETE · ACCEPTED · GENERATION INTENT OPERATIONAL · INTENT/METHOD/EXECUTION SEPARATION · RS-9/RS-10 AUTHORISED (DETERMINISTIC-FIRST) · REAL-LLM HOLD MAINTAINED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-D-RS7-RS8-DISPOSITION-01 filed verbatim** at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` (chain WS-D-COMMISSION-01 → ADDENDUM-04 → UR-01 §129 → UR-01 Disposition §130 → RS-7/RS-8 execution §131 → this Disposition unbroken) — **PASS; RS-7 Reasoning Goal Resolution COMPLETE · ACCEPTED; RS-8 Understanding Strategy Resolution COMPLETE · ACCEPTED.** **Acceptance criteria SATISFIED:** AC-D-1 — Reasoning Goals demonstrably Generated · Attributed · Replayable · Explainable from persisted runtime state; AC-D-2 — Understanding Strategies demonstrably Resolved · Attributed · Replayable · Auditable from persisted runtime state. **Verification matrix all PASS:** RAT-D-G1 (Perspective → Working Set → Lens Output → Reasoning Goal without ambiguity) · RAT-D-G2 (goals yield attributable and replayable strategies) · RAT-D-D1 (missing goal — failure explicit, no fallback goal fabricated) · RAT-D-D2 (missing strategy — failure explicit, no fallback strategy fabricated) · Integration Estate (Perspective → Working Set → Lens → Goal → Strategy replayable and reconstructable). **Findings all ACCEPTED:** RS78-F1 Explicit-None Perspective Continuity (explicit-None preserved, no synthetic goal generation) · RS78-F2 Deterministic Resolution (outputs reproducible from pinned inputs) · RS78-F3 Replay Sufficiency (replay artefacts reconstruct both stages without external reconstruction). **Runtime determination: RS-7 = Operational; RS-8 = Operational** — the realised chain is now RS-2 Understanding Event · RS-3 Perspective Execution · RS-4 Initial Working Set · RS-5 Lens Chain Execution · RS-6 Initial Interpretive Synthesis · RS-7 Reasoning Goal Resolution · RS-8 Understanding Strategy Resolution; the Understanding Runtime is now capable of producing **deterministic generation intent**. **Authority observation accepted:** the runtime now answers What is it trying to do? (Intent — Reasoning Goal) and How should it do it? (Method — Understanding Strategy) before any provider execution occurs — the clean **Intent / Method / Execution** separation consistent with DG-10. **Authorisation: progression to RS-9 Provider Execution and RS-10 Understanding Result under the existing WS-D commission — Real-LLM hold REMAINS IN FORCE; no live-model validation authorised; provider execution shall initially proceed through deterministic and local implementations only** (echo-provider lineage per WS-D-UR-01 constraint C5). Preservation alignment: this disposition shall be included in the future WS-D Understanding Generation Preservation Package alongside the RS-7/RS-8 verification, replay and audit evidence. Next authorised activity: **RS-9/RS-10 deterministic implementation → verification estate (RAT-D-G3 · D3 · F1/F5/F6/F7 posture · I2) → Authority disposition.** Filing and propagation UNCOMMITTED — rides the next grant. Source: session-log §132; AUTHORITY-ECOS-F-15-WS-D-RS7-RS8-DISPOSITION-01.

## §133 — 2026-12-05 — WS-D RS-9/RS-10 EXECUTED — PROVIDER EXECUTION + UNDERSTANDING RESULT IMPLEMENTED · ECHO PROVIDER (UR-01 C5 DISCLOSED POSTURE) · NINE-SECTION VALIDATION · VERIFICATION ESTATE GREEN · RACE BATTERY STANDS (AUTHORITY DIRECTIVE) · REAL-LLM HOLD HONORED · REVIEW-READY (UNCOMMITTED)

**WS-D RS-9 Provider Execution and RS-10 Understanding Result implemented** in `lattice/internal/generation/` under the RS7-RS8 disposition authorisation (§132) — deterministic and local implementations only, **Real-LLM hold REMAINS IN FORCE and was honored throughout: no provider execution against a real model, no prompt executed against a real model, no external provider contact.** RS-9 `ProviderRequest` (pinned RS-7 goal + RS-8 strategy + RS-4 working set, consumed exactly as produced — RAT-D-I2 lineage pinning) · `Provider` interface (Key/Version/Posture/Execute — the declared execution seam the Real-LLM validation phase will later occupy under explicit Authority confirmation only) · `ProviderExecution` condition with `Carriage()` into the ratified `understandingevent.WithUnderstandingProvider` boundary · `ExecuteProvider()` (nil-intent floors — never defaulted or re-derived; declared identity/posture floors — anonymous providers refused per DG-08; provider-error propagation as disclosed failure, nothing fabricated RAT-D-D3; deterministic execution digest). RS-10 `ProviderOutput` nine-section contract (SchemaVersion · Summary · Findings · Evidence · ReasoningTrace · ProposedAssertions · ProposedRelationships · ConfidenceRecommendations · Explanation) · `UnderstandingResult` four-group condition · `ValidateUnderstandingResult()` — schema revision floor `ur-1`, content floors, **evidence anchoring to the RS-4 admitted estate only (quotation-only per DG-09; locator-bearing references refused as visibility bypass, RAT-D-F7), 0-based contiguous ordinals, strategy-declared vocabulary floors (UR-01 C6), reserved-governance-key refusal** (canonical confidence · fact status · visibility classification · visibility · approval state · authority — RAT-D-F1 posture, providers never supply governance decisions) · optional-means-optional producer confidence · `ReplayUnderstandingResult()` replay-drift refusal. **EchoProvider** = the disclosed local deterministic posture (UR-01 C5 — the hold does not fork the structure): admitted estate echoed verbatim in selection order, no relationships, no producer confidence, deterministic Summary/Trace/Explanation. Conditions-not-records — no store access in stage signatures, no new contract classes (register revision 18 stands), no wall-clock, byte-identical replay (UR-F3). **Verification estate filed** at lattice `tests/results/.../WS-D-RS9-RS10-provider-execution-understanding-result-verification.md`: RAT-D-G3 (provenance preserved · lineage pinned · attribution complete · deterministic · ratified carriage) · RS-10 golden + replay · RAT-D-D3 (empty result disclosed, no fabricated proposal; provider failure disclosed) · refusal postures (RAT-D-F1 reserved keys ×5 · RAT-D-F7 anchoring/locator/quotation · schema revision · vocabulary floors · ordinal integrity · nil-intent floors) · RAT-D-I2 (Goal → Strategy → Provider → Result over real surfaces, byte-identical replay, zero estate writes) · explicit-None integration posture (RS-9/RS-10 resolve over the disclosed posture without fabrication) — 16 pinned tests, all PASS. **Gates GREEN:** gofmt · vet · `go test ./internal/generation/` · solo suite `-p 1` all 41 packages · registergen/behaviourgen empty-diff (revision 18 held) · AB-3 clean. **Race battery NOT re-run per the Authority's standing directive — the full `-race` battery passed at the RS-7/RS-8 gate and no concurrency surfaces were introduced by RS-9/RS-10 (single-threaded deterministic execution; no goroutines; no shared mutable state).** Deferred to RS-11 onward (not partial failures): RAT-D-G4..G8 (proposal RS-11 · candidate RS-13 · Engram candidate RS-14 · governance handoff RS-15 · full replay chain) · RAT-D-D4..D6 · RAT-D-F2..F4/F6/F8 (candidate-era and replay-chain postures) · RAT-D-I3..I8; RAT-D-I1 passed in the RS-7/RS-8 estate. **WS-D RS-9/RS-10 COMPLETE · REVIEW-READY — awaiting Authority disposition.** Source: session-log §133; AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01 ADDENDUM-01/03/04; AUTHORITY-ECOS-F-15-WS-D-RS7-RS8-DISPOSITION-01.

## §134 — 2026-12-05 — AUTHORITY ACCEPTANCE RECORDED — RS-7/RS-8 + RS-9/RS-10 COMPLETE · ACCEPTED · ADDENDUM-05 (RS-11 DERIVED ASSERTION PROPOSAL GENERATION) FILED · REALISED CHAIN RS-2..RS-10 · RS-11 READY (UNCOMMITTED)

**Authority acceptance recorded for the WS-D generation-entry estate.** (1) **RS-7 Reasoning Goal Resolution + RS-8 Understanding Strategy Resolution: COMPLETE · ACCEPTED** per the already-filed AUTHORITY-ECOS-F-15-WS-D-RS7-RS8-DISPOSITION-01 (§132 — PASS). (2) **RS-9 Provider Execution + RS-10 Understanding Result: COMPLETE · ACCEPTED** — the Authority communicated acceptance directly in session ("Authority accepts. The evidence supports acceptance. Accept RS-7/RS-8. Accept RS-9/RS-10."); **no formal disposition act document was supplied for RS-9/RS-10 — the acceptance is recorded as an Authority determination communicated in session, disclosed as such**; the RS-9/RS-10 verification receipt (§133, WS-D-RS9-RS10-provider-execution-understanding-result-verification.md) stands as the executed evidence estate underlying the acceptance. **Realised runtime chain now RS-2 through RS-10** (Understanding Event · Perspective Execution · Initial Working Set · Lens Chain Execution · Interpretive Synthesis · Reasoning Goal Resolution · Understanding Strategy Resolution · Provider Execution · Understanding Result), with RS-11 onward remaining WS-D stage scope. **(3) AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01 ADDENDUM-05 (RS-11 Derived Assertion Proposal Generation) received and filed verbatim** at `ECOS-F/AUTHORITY-ECOS-F-15-WS-D-COMMISSION-ADDENDUM-05.md` (addendum chain 01 → 03 → 04 → 05; ADDENDUM-02 skip standing, disclosed). **RS-11 commission received:** the first stage capable of producing candidate knowledge artefacts — Understanding Result → Derived Assertion Proposals, preserving **Proposal ≠ Candidate ≠ Assertion** at all times; no RS-11 artefact possesses Knowledge Status, Governance Standing or Promotion Authority of any kind; scope = proposal extraction · validation · attribution · replay · auditability from the approved WS-D-UR-01 contract; RS-11 owns the Result → Proposal transform only (RS-13/RS-14/RS-15 remain out of scope); proposal invariants PI-P1..P4 (generated/attributed/replayable/auditable · not knowledge/candidate/assertion/governance outcome · never promotes/approves/adopts/governs · lineage reconstructable from Event + Perspective + Lens Chain + Understanding Result + Evidence References alone); acceptance criteria AC-RS11-1..10; test estates RAT-RS11-G1..G5 · D1..D4 · F1..F5 · I1..I5; the Generation/Governance boundary must remain visible, replayable and enforceable. **Readiness gate (ADDENDUM-05 §11) verified READY:** RS-7/RS-8 COMPLETE · ACCEPTED (disposition §132), RS-9/RS-10 COMPLETE · ACCEPTED (recorded this section), WS-D-UR-01 APPROVED (§130) — all satisfied. **Real-LLM hold REMAINS IN FORCE** — RS-11 is a deterministic local stage; no provider execution against a real model, no external contact. Filing and propagation UNCOMMITTED (rides the next grant). Next authorised activity: **RS-11 deterministic implementation → verification estate → Authority disposition.** Source: session-log §133, §134; AUTHORITY-ECOS-F-15-WS-D-COMMISSION-ADDENDUM-05; AUTHORITY-ECOS-F-15-WS-D-RS7-RS8-DISPOSITION-01.

## §135 — 2026-12-05 — WS-D RS-11 EXECUTED — DERIVED ASSERTION PROPOSAL GENERATION IMPLEMENTED · GENERATION/GOVERNANCE BOUNDARY ENFORCED (PROPOSAL ≠ CANDIDATE ≠ ASSERTION) · VERIFICATION ESTATE GREEN · RACE BATTERY STANDS (AUTHORITY DIRECTIVE) · REAL-LLM HOLD HONORED · REVIEW-READY (UNCOMMITTED)

**WS-D RS-11 Derived Assertion Proposal Generation implemented** in `lattice/internal/generation/` (new `proposal.go`) under the ADDENDUM-05 commission (§134) — deterministic, local, **Real-LLM hold REMAINS IN FORCE and honored** (no provider execution against a real model, no external contact). **RS-11 owns exactly one transform: Understanding Result → Derived Assertion Proposals** — the first stage capable of producing candidate knowledge artefacts, and therefore the stage where the **Generation/Governance boundary is established and enforced** (ADDENDUM-05 §12). Provider content flows **verbatim** from the validated RS-10 result into the proposal estate; the runtime derives only ordinals, lineage pins, attribution and digests; every RS-10 floor is re-verified fail-closed (defence in depth). **Boundary is structural, not conventional:** `DerivedAssertionProposal`/`ProposalEstate` declare no governance-decision surface and expose no promotion path; estate carriage names only lineage · attribution · boundary · per-proposal digests; register untouched across the whole suite (zero FA-ASSERTION/FA-ENGRAM writes); `ProposalGovernanceBoundary` is pinned in every estate and its digest — visible, replayable, enforceable; promotion only through RS-13..RS-15 under governance. **Invariants PI-P1..P4 satisfied:** generated/attributed/replayable/auditable; not knowledge/candidate/assertion/governance outcome; never promotes/approves/adopts/governs; lineage reconstructable from Event + Perspective + Lens Chain + Result + Evidence alone (full Result/Goal/Strategy/WorkingSet digest pins). **Verification estate filed** at lattice `tests/results/.../WS-D-RS11-proposal-generation-verification.md` — 16 pinned tests all PASS: Golden RAT-RS11-G1..G5 (generation · lineage · attribution · replay byte-identical · audit reconstruction from persisted carriage) · Dark D1..D4 (explicit empty estate · confidence absence preserved · no-recommendation replay · historical replay with drift refusal) · Failure F1..F5 (fabricated lineage refused · self-promotion structurally refused · no automatic candidate/assertion promotion · provider-injected authority refused fail-closed at RS-11 despite RS-10 enforcement) · Integration I1..I5 (Perspective→Result→Proposal one-lineage · Lens→Result→Proposal · replay + cross-stage determinism · candidate consumption boundary · Event→Result→Proposal audit chain). Deliverables D1..D5 realised in code + carriage mappings; D6 = the verification report. **Gates GREEN:** gofmt · vet · generation suite 42 pinned tests · solo suite `-count=1 -p 1` all 41 packages · registergen/behaviourgen empty-diff (revision 18 held — conditions only) · AB-3 clean. **Race battery NOT re-run per the Authority's standing directive** (stands from the RS-7/RS-8 gate; no concurrency surfaces introduced by any generation stage). Disclosures: RS-9/RS-10 acceptance was in-session without a formal act document (recorded §134, carried into the report); RS-12 numbering gap stands. **WS-D RS-11 COMPLETE · REVIEW-READY — awaiting Authority disposition.** Source: session-log §134, §135; AUTHORITY-ECOS-F-15-WS-D-COMMISSION-ADDENDUM-05.

## §136 — 2026-12-05 — RS9-RS10 DISPOSITION RECEIVED AND FILED — PASS · RS-9/RS-10 COMPLETE · ACCEPTED (FORMAL ACT — SUPERSEDES IN-SESSION ACCEPTANCE RECORD) · ADDENDA-06/07 (RS-13 COMMISSION + ACCEPTANCE GATES) FILED · RS-13 READINESS GATE PARTIALLY SATISFIED — AWAITING RS-11 DISPOSITION (UNCOMMITTED)

**(1) AUTHORITY-ECOS-F-15-WS-D-RS9-RS10-DISPOSITION-01 received and filed verbatim** at `ECOS-F/` (chain WS-D-COMMISSION-01 → ADDENDA-04/05 → UR-01 Disposition §130 → RS-7/RS-8 execution §131 → RS7-RS8 Disposition §132 → RS-9/RS-10 execution §133 → in-session acceptance §134 → RS-11 execution §135 → this Disposition unbroken) — **PASS; RS-9 Provider Execution and RS-10 Understanding Result COMPLETE · ACCEPTED.** This formal act **supersedes and completes the §134 in-session acceptance record** — the previously disclosed absence of a formal disposition document is now resolved by the issued act. AC-D-3 (provider execution operational — identity · version · posture · deterministic execution, no provider authority) · AC-D-4 (UR operational, conforms to WS-D-UR-01) · AC-D-10 (attributable) · AC-D-11 (explainable) · AC-D-13 (Provider ≠ Authority — reserved-governance-key refusal model accepted) · AC-D-15 (no replay fabrication) all SATISFIED. Test estate all PASS: RAT-D-G3 · RS-10 Golden · RAT-D-D3 · RAT-D-F1 (reserved keys: Authority · Fact Status · Canonical Confidence · Approval State · Visibility Decisions) · RAT-D-F7 · RAT-D-I2. Findings ACCEPTED: RS910-F1 (Echo Provider acceptable deterministic-first posture) · RS910-F2 (UR structure realised faithfully) · RS910-F3 (conditions not records — no new record classes). **Real-LLM hold REMAINS IN FORCE per Disposition §4** — no Real-LLM execution, no external provider execution, no live-model validation occurred; WS-D-LLM-D1..D5 remain held until explicit Authority confirmation. **Runtime determination: RS-7 · RS-8 · RS-9 · RS-10 all Operational.** Disposition §9 authorises progression to RS-11 · RS-13 · RS-14 under the existing commission; **RS-15 Governance Handoff remains the final WS-D runtime stage.** **(2) ADDENDUM-06 (RS-13 Derived Assertion Candidate Construction) received and filed verbatim** — RS-13 transforms Derived Assertion Proposals into Derived Assertion Candidates using the ratified candidate representation (DG-04 · WS-B-5 · M-B5-2), preserving Proposal ≠ Candidate ≠ Assertion; owns Proposal → Candidate only; consumes Understanding Event · Perspective Lineage · Lens Lineage · Evidence References · Reasoning Trace · Provider Provenance · Confidence Recommendations exactly as produced — **no new derivation mechanism authorised**; invariants CI-1..CI-5; AC-RS13-1..10; RAT-RS13-G1..G6 · D1..D4 · F1..F5 · I1..I6; "Understanding Proposes — Governance Decides". **(3) ADDENDUM-07 (RS-13 Acceptance Gates) received and filed verbatim** — Gates A–E (Construction · Lineage · Replay · Audit · Governance Boundary); AC mapping; 100% thresholds all suites; automatic failure conditions; RS-13 held to a **higher standard than proposal generation** because RS-14/RS-15 depend entirely on candidate integrity. **RS-13 readiness gate (ADDENDUM-06 §13) posture: PARTIALLY SATISFIED — RS-9 COMPLETE · ACCEPTED (this act) and RS-10 COMPLETE · ACCEPTED (this act) are recorded; RS-11 COMPLETE · ACCEPTED is NOT yet recorded (RS-11 is COMPLETE · REVIEW-READY per §135, awaiting the Authority's disposition).** The executor therefore **holds RS-13 implementation pending the RS-11 disposition** (or an explicit Authority waiver of the §13 gate) — the executor does not self-authorise past an explicit Authority gate. Filing and propagation UNCOMMITTED (rides the next grant). Next authorised activity: **Authority disposition of RS-11 → RS-13/RS-14 deterministic implementation.** Source: session-log §135, §136; AUTHORITY-ECOS-F-15-WS-D-RS9-RS10-DISPOSITION-01; ADDENDUM-06; ADDENDUM-07.

## §137 — 2026-12-05 — WS-D RS11 DISPOSITION RECEIVED AND FILED — PASS · RS-11 COMPLETE · ACCEPTED · ADDENDUM-08 (RS-13 IMPLEMENTATION AUTHORISATION) FILED · RS-13 READINESS GATE SATISFIED · RS-13 IMPLEMENTATION AUTHORISED (UNCOMMITTED)

**(1) AUTHORITY-ECOS-F-15-WS-D-RS11-DISPOSITION-01 received and filed verbatim** at `ECOS-F/` (chain WS-D-COMMISSION-01 → ADDENDUM-05 → RS-11 execution §135 → this Disposition unbroken) — **PASS; RS-11 Derived Assertion Proposal Generation COMPLETE · ACCEPTED.** AC-RS11-1..10 all SATISFIED (proposal generation operational · lineage complete per PI-P4 · attribution complete via DG-08 · replay complete with drift refusal · audit complete without external state · deterministic under pinned inputs · Proposal ≠ Candidate structurally enforced · Candidate ≠ Assertion preserved · no governance authority · no replay fabrication); test estate all PASS — Golden RAT-RS11-G1..G5 · Dark RAT-RS11-D1..D4 · Failure RAT-RS11-F1..F5 · Integration RAT-RS11-I1..I5; findings ACCEPTED: RS11-F1 (conditions not records — no new record classes, register revision 18 stands) · RS11-F2 (explicit Generation/Governance boundary — visible, replayable, enforceable) · RS11-F3 (RS-10 floor re-verification at RS-11 = legitimate defence-in-depth) · RS11-F4 (deterministic proposal posture). **Runtime determination: RS-7 · RS-8 · RS-9 · RS-10 · RS-11 all Operational** — the runtime can now answer What candidate knowledge might exist? while still unable to Produce Candidates · Produce Assertions · Produce Governance Outcomes. Disposition §8 authorises progression to RS-13 · RS-14 under the existing WS-D commission and acceptance gates; **Real-LLM hold remains in force.** **(2) AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01 ADDENDUM-08 (RS-13 Implementation Authorisation) received and filed verbatim** — records the ADDENDUM-06 §13 RS-13 readiness gate as **SATISFIED** (RS-7..RS-11 COMPLETE · ACCEPTED; WS-D-UR-01 APPROVED); implementation authorised for Proposal Validation · Candidate Construction · Candidate Attribution · Candidate Lineage · Candidate Replay · Candidate Auditability exactly as commissioned under ADDENDUM-06 — **no additional scope authorised**; **RS-14 (named by RS-11 Disposition §8) is therefore held — ADDENDUM-08 restricts scope to RS-13 only, disclosed; RS-14 awaits its own commission detail.** §4 fixed inputs: Understanding Event · Perspective Lineage · Lens Lineage · Evidence References · Reasoning Goal · Understanding Strategy · Understanding Result · Derived Assertion Proposal consumed exactly as produced by prior stages — **re-derivation, re-classification and re-interpretation of upstream data explicitly prohibited**. §5 candidate construction rule: **Constructed — never Invented**; every candidate field traceable to Proposal Content · Result Content · Lineage · Attribution · Evidence through a deterministic transform. §6 reaffirms **Proposal ≠ Candidate ≠ Assertion** and **Understanding Proposes — Governance Decides**; RS-13 may never Promote · Approve · Adopt · Assert · Govern. §7 **Real-LLM hold ACTIVE** — no phase of RS-13 implementation authorises WS-D-LLM-D1..D5 execution. §8 verification requirement: evidence sufficient for Gates A (Construction) · B (Lineage) · C (Replay) · D (Audit) · E (Governance Boundary) plus Golden · Dark · Failure · Integration suites. §10 next expected artefact: **RS-13 Execution Receipt — COMPLETE · REVIEW-READY.** Executor proceeds deterministic-first in `lattice/internal/generation/` (candidate.go) per the ratified WS-B-5-D3 candidate shape, conditions-not-records, register revision 18 held. Filing and propagation UNCOMMITTED — rides the next grant. Next authorised activity: **RS-13 deterministic implementation → verification estate → Authority disposition.** Source: session-log §137; AUTHORITY-ECOS-F-15-WS-D-RS11-DISPOSITION-01; AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01 ADDENDUM-08.

## §138 — 2026-12-05 — WS-D RS-13 EXECUTED — DERIVED ASSERTION CANDIDATE CONSTRUCTION IMPLEMENTED · GATES A–E GREEN · VERIFICATION ESTATE PASS · REVIEW-READY (UNCOMMITTED)

**RS-13 Derived Assertion Candidate Construction implemented and verified** under AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01 ADDENDUM-06/07/08 (implementation estate in `lattice/internal/generation/`, all UNCOMMITTED): candidate is **Constructed — never Invented** — DerivedAssertionCandidate condition carries Content (proposal Statement verbatim) · Status (ratified WS-B-5-D3 recommendation carrier, populated with the proposal's StatusRecommendation as a recommendation) · optional ProducerConfidenceRecommendation (absent remains absent) · CandidateLineage (Understanding Event / Produced By / Evidence References, CI-2) · lineage pins · attribution · digest; evidence references resolved from the result's admitted §Evidence entries — consumed, never re-derived; GenerateCandidates enforces nil floors, estate-boundary floor (RAT-RS13-F4), lineage-match floors across estate↔strategy↔execution↔result plus estate/proposal digest self-reproduction (RAT-RS13-F1, five tamper vectors), event floors, and re-verification of the RS-11 floors fail-closed (defence in depth); ReplayCandidates refuses drift, never silently regenerates (RAT-RS13-F5); **CandidateGovernanceBoundary carried on every estate** — Proposal ≠ Candidate ≠ Assertion structural, register untouched (assertNoEstateWrites: zero FA-ASSERTION / FA-ENGRAM / FA-UNDERSTANDING-EVENT writes across generation, replay and integration paths). Verification estate executed and filed at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-D-RS13-candidate-construction-verification.md` — **Gates A (Construction, G1/G6) · B (Lineage, G2/G3) · C (Replay, G4/D3) · D (Audit, G5/D4) · E (Governance Boundary, F2/F3/F4) all pass; Golden RAT-RS13-G1..G6 · Dark RAT-RS13-D1..D4 · Failure RAT-RS13-F1..F5 · Integration RAT-RS13-I1..I6 (incl. Engram consumption boundary over the ratified WS-B-5-D3 carriage fields) all PASS**; gofmt/vet clean; generation suite **67 pinned tests, 19 RS-13, all PASS**; solo suite `go test -count=1 -p 1 ./...` all packages PASS; registergen -verify PASS (empty diff — register revision 18 held, conditions not records); behaviourgen -verify PASS (empty diff, 0 orphans); AB-3 absence gate clean. Disclosures: **race battery NOT RE-RUN per the Authority's standing directive**; **RS-14 held — ADDENDUM-08 §3 authorises RS-13 scope only** (RS-13→RS-14 surface verified at the consumption boundary only, RAT-RS13-I6); RS-12 numbering gap stands (no inference); ratified "Status" field lawfully excluded from the reserved-key scan (WS-B-5-D3 recommendation carrier); **Real-LLM hold honored** — EchoProvider/stub only, no external provider contact, WS-D-LLM-D1..D5 remain HELD. Posture: **RS-13 COMPLETE · REVIEW-READY** — awaiting Authority disposition. Filing and propagation UNCOMMITTED — rides the next grant. Next authorised activity: **Authority disposition of RS-13; RS-14 only with its own commission detail.** Source: session-log §138; AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01 ADDENDUM-06; ADDENDUM-07; ADDENDUM-08.

## §139 — 2026-12-05 — WS-D RS-14 EXECUTED — ENGRAM CANDIDATE CONSTRUCTION IMPLEMENTED · RS13 DISPOSITION + ADDENDUM-09 FILED · GATES A–E GREEN · VERIFICATION ESTATE PASS · REVIEW-READY (UNCOMMITTED)

**RS-14 Engram Candidate Construction implemented and verified** under AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01 ADDENDUM-09 (commission filed verbatim as `AUTHORITY-ECOS-F-15-WS-D-COMMISSION-ADDENDUM-09.md`; parent RS-13 disposition filed verbatim as `AUTHORITY-ECOS-F-15-WS-D-RS13-DISPOSITION-01.md` — PASS, Gates A–E pass, §9 authorising RS-14 under the existing WS-D commission; both UNCOMMITTED, riding the next grant). Implementation estate in `lattice/internal/generation/engram.go` (all UNCOMMITTED): **one EngramCandidate condition per generation chain**, aggregating the whole consumed RS-13 CandidateEstate — fixed inputs consumed exactly as produced, without re-derivation (ADDENDUM-09 §4): the event supplies Perspective Lineage (driving perspective nil = explicit-None posture, ADR-0123 D-6, preserved never inferred), Perspective Contributors, Lens Chain (disclosed Serial empty-chain posture carried verbatim), Signal Lineage, Understanding Confidence (absent remains absent) and Provider Provenance; the estate supplies the Derived Assertion Candidates verbatim and the lineage pins; Evidence Lineage is the union of the consumed candidates' evidence references in candidate-then-citation order — **consumed without de-duplication (de-duplication would be re-derivation)**; GenerateEngramCandidate enforces nil-estate, estate-boundary (RAT-RS14-F4), digest self-reproduction and per-candidate digest reproduction (RAT-RS14-F1 tamper floors), event lineage-pin and non-anonymity floors, governance-injection floor (Reviewed By / Approved By refused), provider-authority floor (reserved governance keys refused, RAT-RS14-F6) and blank-confidence refusal, all typed ET-1 fail-closed; ReplayEngramCandidate refuses drift, never silently regenerates (RAT-RS14-F5); **EngramGovernanceBoundary carried on every condition** — Candidate ≠ Engram Candidate ≠ Assertion structural, the Engram Candidate enters the RS-15 governance handoff unchanged and only governance promotes; register untouched (assertNoEstateWrites: zero FA-ENGRAM / FA-ASSERTION / FA-UNDERSTANDING-EVENT writes); the event's OutputEngram surface untouched (condition stage; FA-ENGRAM materialisation remains governance-side). Verification estate executed and filed at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-D-RS14-engram-candidate-construction-verification.md` — **Gates A (Construction, G1/G6) · B (Lineage, G2/G7) · C (Replay, G4/D3) · D (Audit, G5/I6) · E (Governance Boundary, F2/F3/F4) all pass; Golden RAT-RS14-G1..G7 · Dark RAT-RS14-D1..D5 (incl. explicit-None lineage) · Failure RAT-RS14-F1..F6 · Integration RAT-RS14-I1..I6 (I5 governance-handoff boundary verification only; I3 full replay chain byte-identical; I4 producer-confidence lineage carried verbatim proposal → candidate → engram) all PASS**; gofmt/vet clean; generation suite **89 pinned tests, 22 RS-14, all PASS**; solo suite `go test -count=1 -p 1 ./...` all packages PASS; registergen -verify PASS (empty diff — register revision 18 held, conditions not records); behaviourgen -verify PASS (empty diff, 0 orphans); AB-3 absence gate clean. Disclosures: **race battery NOT RE-RUN per the Authority's standing directive**; ratified EI-1 carriage key "Derived Assertion Candidates" lawfully excluded from the reserved-key scan (as RS-13's "Status"); lens lineage carried verbatim over the disclosed Serial empty-chain posture (absence preserved, never fabricated); RS-12 numbering gap stands (no inference); **RS-15 NOT STARTED — I5 is boundary verification only, no RS-15 commission detail exists**; **Real-LLM hold honored and ACTIVE per ADDENDUM-09 §14** — EchoProvider/stub only, no external provider contact, WS-D-LLM-D1..D5 remain HELD. Posture: **RS-14 COMPLETE · REVIEW-READY** — awaiting Authority disposition. Filing and propagation UNCOMMITTED — rides the next grant. Next authorised activity: **Authority disposition of RS-14; RS-15 only with its own commission detail.** Source: session-log §139; AUTHORITY-ECOS-F-15-WS-D-RS13-DISPOSITION-01; AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01 ADDENDUM-09.

## §140 — 2026-12-05 — WS-D RS-15 EXECUTED — GOVERNANCE HANDOFF IMPLEMENTED · RS14 DISPOSITION + ADDENDUM-10 FILED · COMPLETE WS-D RUNTIME CHAIN RS-2..RS-15 · GATES A–E GREEN · VERIFICATION ESTATE PASS · REVIEW-READY (UNCOMMITTED)

**WS-D RS-15 Governance Handoff implemented and verified** under AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01 ADDENDUM-10 (authorised by AUTHORITY-ECOS-F-15-WS-D-RS14-DISPOSITION-01 §9; implementation estate in `lattice/internal/generation/handoff.go`, all UNCOMMITTED): **one GovernanceHandoff condition per generation chain** packaging the consumed RS-14 EngramCandidate **verbatim as a value copy — GI-3 without modification, GI-4 nothing hidden** — carrying the UnderstandingEvent identity, EngramDigest, Result/Goal/Strategy/WorkingSet lineage pins, RequestedBy/ExecutedBy/KnowledgeState attribution, the disclosed boundary and the digest; Carriage() nests the full Engram Candidate carriage so the Event → Perspective → Lens → Result → Proposal → Candidate → Engram chain reconstructs from the handoff carriage plus the persisted event alone (AC-RS15-12); GenerateGovernanceHandoff floors typed ET-1 fail-closed — nil engram, engram boundary match, attribution non-blank, engram digest self-reproduction and per-candidate digest reproduction (tamper floors), event non-anonymity + lineage-pin match (provider map Result/Goal/WorkingSet + strategy map Digest), governance-metadata refusal (event attribution carrying Reviewed By/Approved By — RAT-RS15-F4), provider-authority floor over reservedGovernanceKeys (RAT-RS15-F6), blank Understanding Confidence refused; ReplayGovernanceHandoff refuses drift (RAT-RS15-F5); **HandoffGovernanceBoundary carried on every condition** — "Understanding Proposes — Governance Decides — RS-15 packages the complete generation record for governance and decides nothing: no approval, no promotion, no adoption, no assertion, no knowledge status, no governance outcome; the runtime may package, and only governance may decide"; register untouched (zero FA-ENGRAM/FA-ASSERTION/FA-UNDERSTANDING-EVENT writes; event OutputEngram surface untouched). Verification estate filed at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-D-RS15-governance-handoff-verification.md` — **Gates A (G1/G6) · B (G2/I6) · C (G4/D3) · D (G5/I6) · E (F1/F2/F3) all pass; Golden RAT-RS15-G1..G6 · Dark RAT-RS15-D1..D4 · Failure RAT-RS15-F1..F6 · Integration RAT-RS15-I1..I6 all PASS**; generation suite **111 pinned tests, 22 RS-15 (16 golden/dark/failure + 6 integration)**; solo suite all packages PASS; gofmt/vet clean; registergen/behaviourgen -verify empty-diff (register revision 18 held); AB-3 clean; **race battery NOT RE-RUN per the Authority's standing directive**; ratified WS-B-5-D3 "Status" field lawfully excluded from the reserved-key scan; **RS-14 disposition (PASS) and ADDENDUM-10 filed verbatim this session** in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` — **the complete implemented Understanding Runtime chain is now RS-2 → RS-15** (RS-15 is the final WS-D runtime stage; no further stage commission exists beyond it); **Real-LLM hold honored and ACTIVE per ADDENDUM-10 §13** — EchoProvider/stub only, no external provider contact, WS-D-LLM-D1..D5 remain HELD; **the ADDENDUM-10 §14 post-RS-15 checkpoint (review of WS-D-LLM-D1..D5 and any hold-lift decision) is the Authority's alone — no automatic transition**. Posture: **RS-15 COMPLETE · REVIEW-READY** — awaiting Authority disposition. Filing and propagation UNCOMMITTED — rides the next grant. Next authorised activity: **Authority disposition of RS-15; post-RS-15 Real-LLM checkpoint decision (ADDENDUM-10 §14) belongs to the Authority.** Source: session-log §140; AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01 ADDENDUM-10; AUTHORITY-ECOS-F-15-WS-D-RS14-DISPOSITION-01.

## §141 — 2026-12-05 — WS-D RS15 DISPOSITION RECEIVED AND FILED — PASS · RS-15 COMPLETE · ACCEPTED · COMPLETE WS-D RUNTIME CHAIN RS-2..RS-15 REALISED · WS-D CLOSURE REVIEW + REAL-LLM VALIDATION READINESS REVIEW PREPARATION AUTHORISED · HOLD REMAINS ACTIVE (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-D-RS15-DISPOSITION-01 received and filed verbatim** in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-WS-D-RS15-DISPOSITION-01.md` (chain WS-D-COMMISSION-01 → ADDENDUM-10 → RS-15 execution §140 → this Disposition unbroken) — **PASS; RS-15 Governance Handoff COMPLETE · ACCEPTED.** Gates A–E all PASS (Handoff Construction · Lineage without reconstruction loss · Replay with no fabrication or mutation · Audit from persisted artefacts alone · Runtime ≠ Governance structurally enforced — no approval/promotion/assertion behaviour within RS-15); AC-RS15-1..12 all SATISFIED; Golden RAT-RS15-G1..G6 · Dark RAT-RS15-D1..D4 · Failure RAT-RS15-F1..F6 · Integration RAT-RS15-I1..I6 all PASS; findings ACCEPTED: RS15-F1 (complete generation package — no hidden lineage) · RS15-F2 (Understanding Proposes — Governance Decides structurally enforced) · RS15-F3 (handoff sufficiency — governance requires no external runtime context). **Runtime determination: RS-7 · RS-8 · RS-9 · RS-10 · RS-11 · RS-13 · RS-14 · RS-15 all Operational — the implemented Understanding Runtime chain is complete** (RS-7 Reasoning Goal Resolution · RS-8 Understanding Strategy Resolution · RS-9 Provider Execution · RS-10 Understanding Result · RS-11 Proposal Generation · RS-13 Candidate Construction · RS-14 Engram Candidate Construction · RS-15 Governance Handoff all Realised within WS-D; RS-16 remains the governance boundary, outside the runtime). **§8 Real-LLM Validation Checkpoint: the hold remains ACTIVE — no automatic hold lift granted**; WS-D-LLM-D1..D5 remain held; the programme is now eligible for a formal review of whether those validation activities should proceed. **§10 authorises preparation of the WS-D Closure Review and the Real-LLM Validation Readiness Review as the next governance activities; no Real-LLM execution is authorised until an explicit hold-lift determination is issued.** §11 routes the disposition into the future WS-D Understanding Generation Preservation Package. Filing and propagation UNCOMMITTED — rides the next grant. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **preparation of the WS-D Closure Review and the Real-LLM Validation Readiness Review; hold-lift decision belongs to the Authority.** Source: session-log §141; AUTHORITY-ECOS-F-15-WS-D-RS15-DISPOSITION-01.

## §142 — 2026-12-05 — REAL-LLM VALIDATION READINESS REVIEW EXECUTED · WS-D-LLM-D1..D6 COMPLETE · RECOMMENDATION: OPTION B (HOLD LIFT APPROVED WITH PROMPT CORRECTIONS) · CORRECTED PROMPT CORPUS FILED · HOLD REMAINS ACTIVE · NO LIVE EXECUTION (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-D-LLM-VALIDATION-REVIEW-01 received and filed verbatim** in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-WS-D-LLM-VALIDATION-REVIEW-01.md` and **executed as the commissioned governance review** — review deliverables filed at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-D-LLM-validation-readiness-review.md` with the corrected prompt corpus at `WS-D-LLM-validation-prompts.md` (both UNCOMMITTED). **Primary questions answered:** RV-1 assessed feasible with disclosed residual risk (fail-closed typed ET-1 refusals, never repair); RV-2..RV-5 YES structurally — the proposal/candidate/engram/handoff transforms are provider-agnostic verified code; the live model's contribution ends at the captured provider document (RS-10 validation pins it); RV-6 YES after correction. **WS-D-LLM-D1 Prompt Review Matrix:** three prompt variants (VP-G golden · VP-D dark · VP-A adversarial-inducement) reviewed across PD-1..PD-5 — all PASS WITH CORRECTIONS, none FAIL. **WS-D-LLM-D2 Prompt Correction Report:** eight corrections (C1 quotation-only evidence · C2 ordinal contiguity · C3 one-sentence + vocabulary closures · C4 omit-if-unsupported disclosure rule · C5 absence-as-valid-disclosure framing · C6 complete-report pressure removed · C7 adversarial inducements quarantined out of the common block · C8 adversarial purpose disclosed); corrected corpus = common instruction block + three posture clauses + 15-scenario instantiation matrix (LLM-G1..G5 · D1..D5 · A1..A5) + rendered LLM-G1 example. **WS-D-LLM-D3 Structured Response Assessment:** SR-1..SR-8 + the SR-9 posture (Schema Version, mandatory ur-1) classified Expected/Optional/Missing/Ambiguous — missing: none; ambiguities resolved by the correction pass or disclosed as carried risk. **WS-D-LLM-D4 Understanding Result Suitability:** UR-1..UR-4 satisfied — including the **capture-and-pin replay posture** (live model executed once; response captured verbatim as the provider document; all downstream replay deterministic over captured bytes; the model is never re-queried; prompt deterministically constructed from pinned goal/strategy/working-set inputs) — the AC-LLM-R7 answer. **WS-D-LLM-D5 Provider Behaviour Assessment:** every adversarial vector (governance-key injection · assertion-emission pressure · malformed lineage · empty/sparse postures · nondeterminism/drift) maps onto an existing tested refusal floor or disclosed provenance posture; deterministic-first echo/stub surface retained. **WS-D-LLM-D6 Hold Lift Recommendation: Option B — Hold Lift Approved with Prompt Corrections** (corrections = D2, already applied in the corpus; approval extends to the corrected corpus and no other prompt text), with seven recommended conditions (controlled batches over the scenario matrix; validation-not-development; per-batch WS-D-LLM-D1..D5 evidence; mandatory capture-and-pin replay; execution-time cost/drift review; ADDENDUM-01 §9 thresholds; production deployment outside scope). Options C and D considered and rejected with rationale. **AC-LLM-R1..R8 all SATISFIED.** Non-goals honored (commission §3): **no hold lifted — the Real-LLM hold remains ACTIVE** (ADDENDUM-03 §2; ADDENDUM-04 §2; ADDENDUM-10 §13; RS15-DISPOSITION §8 — no automatic lift); **no live-model execution performed**; no provider contract created; no production deployment approved. Awaiting the Authority's review acceptance and hold-lift determination. Filing and propagation UNCOMMITTED — rides the next grant. Next authorised activity: **Authority acceptance of the review and hold-lift determination; WS-D Closure Review preparation remains authorised per RS15-DISPOSITION §10.** Source: session-log §142; AUTHORITY-ECOS-F-15-WS-D-LLM-VALIDATION-REVIEW-01.

## §143 — 2026-12-05 — WS-D CLOSURE REVIEW PREPARED — DR-D1..DR-D6 EXECUTED · ALL 15 COMMISSION SUCCESS CRITERIA AC-D-1..15 SATISFIED · RECOMMENDATION: CLOSE WS-D · HOLD-LIFT DETERMINATION ROUTED FIRST · HOLD REMAINS ACTIVE (UNCOMMITTED)

**WS-D Closure Review preparation executed** under the authorisation of AUTHORITY-ECOS-F-15-WS-D-RS15-DISPOSITION-01 §10 — report filed at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-D-closure-review-report.md` following the WS-B closure-review precedent pattern (`WS-B-closure-review-report.md`). **DR-D1 Generation Capability Matrix:** all eight WS-D generation stages (RS-7 · RS-8 · RS-9 · RS-10 · RS-11 · RS-13 · RS-14 · RS-15) Realised under their dispositions, with RS-2..RS-6 consumed as fixed inputs from WS-C (COMPLETE · ACCEPTED · PRESERVED under AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-01 — lattice commit `2c89bc6`, chorais commit `e272e4d9`, refresh 289); disclosures standing: RS-12 numbering gap (no inference), RS-16 outside the runtime, conditions-not-records (RS11-F3/RS13-F3/RS14-F3/RS910-F3 ACCEPTED); structural invariants verified: **Proposal ≠ Candidate ≠ Assertion · Provider ≠ Authority · Understanding Proposes — Governance Decides** (Gates E at RS-13/RS-14/RS-15 all PASS). **DR-D2 Fixed Input & Dependency Chain:** DG-01..DG-10 CLOSED, WS-B and WS-C PRESERVED, WS-D-UR-01 fixed input; end-to-end chain Provider Output → Understanding Result → Proposal → Candidate → Engram Candidate → Governance Handoff verified via RAT-RS11-I1..I5, RAT-RS13-I1..I6, RAT-RS14-I1..I6 and **RAT-RS15-I6 (Event → Goal → Strategy → Result → Proposal → Candidate → Engram Candidate → Governance Handoff) PASS**; no re-derivation anywhere (ADDENDUM-08 §4 honoured). **DR-D3 Success Criteria Matrix: all fifteen commission criteria AC-D-1..15 SATISFIED** — each mapped to disposition evidence, including AC-D-12/13/14/15 via structural enforcement and failure-suite floors (RAT-D-F1, RAT-RS13-F2/F3/F5, RAT-RS14-F2/F3/F5/F6, RAT-RS15-F3/F5/F6 all PASS). **DR-D4 Outstanding Concerns Register: no generation blocker** — OC-D-1 Real-LLM hold ACTIVE (Authority-controlled, no automatic lift); OC-D-2 WS-D preservation pending (records act); OC-D-3 standing invariants in force; OC-D-4 register revision 18; OC-D-5 uncommitted estate disclosed (rides the next grant); OC-D-6 RS-12/ADDENDUM-02 gaps standing; OC-D-7 RS-16 governance-side. **Fresh gate evidence (this execution):** gofmt clean · go vet clean · generation suite 111 pinned tests PASS · solo sequential `go test -count=1 -p 1 ./...` 41 packages zero failures · registergen -verify empty-diff PASS (revision 18 held) · behaviourgen -verify empty-diff PASS (0 orphans); **race battery NOT RE-RUN per the Authority's standing directive.** **DR-D5 Closure Assessment:** DR-1 generation half of DG-10 realised · DR-2 full chain end-to-end without reconstruction · DR-3 all gates and readiness conditions satisfied, no automatic failure condition ever triggered · DR-4 runtime stayed within authority (no self-promotion, no assertion creation, no governance semantics, no provider authority, no replay fabrication) · DR-5 no generation blocker — **WS-D may be recommended for formal closure.** **DR-D6 RECOMMENDATION: CLOSE WS-D** — advisory; recommended sequence: (1) Authority hold-lift determination on the readiness review's Option B recommendation (no WS-D-LLM-D1..D5 execution before it); (2) Authority disposition of this closure review; (3) WS-D Understanding Generation Preservation Package under an explicit commit-message + refresh grant. Posture: **WS-D Closure Review COMPLETE · REVIEW-READY** — determination, closure and preservation reserved to the ECOS Authority. Filing and propagation UNCOMMITTED — rides the next grant. Source: session-log §143; AUTHORITY-ECOS-F-15-WS-D-RS15-DISPOSITION-01 §10.

## §144 — 2026-12-05 — WS-D CLOSURE REVIEW-01 + LLM-HOLD-LIFT-01 FILED VERBATIM · CLOSURE REVIEW RESTRUCTURED TO COMMISSIONED DR-D1..D5 AND EXECUTED · RECOMMENDATION: CLOSE WS-D (UNCOMMITTED)

**Two Authority acts filed verbatim** in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`: **AUTHORITY-ECOS-F-15-WS-D-CLOSURE-REVIEW-01** (Generation Layer Review — deliverables DR-D1..DR-D5; review questions DR-1..6; closure criteria §5 requiring all eight stages Realised plus no unresolved blocker; explicitly excludes Real-LLM Validation, Governance Decisions, Maturity, Re-Evaluation) and **AUTHORITY-ECOS-F-15-WS-D-LLM-HOLD-LIFT-01** (CONDITIONAL AUTHORISATION — Real-LLM hold **PARTIALLY LIFTED for Phase 1 Golden LLM-G1..G5 only**; dark LLM-D1..D5 and adversarial LLM-A1..A5 remain HELD; deliverables LLM-V1..V7; success criteria AC-LLM-1..7; automatic failure conditions §9; Phase 2 requires a separate act — no automatic progression). **WS-D Closure Review restructured** from the §143 preparation form to the commissioned deliverable set — `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/WS-D-closure-review-report.md` rewritten: **DR-D1** Generation Capability Matrix (all eight generation stages Realised; AC-D-1..15 all SATISFIED) · **DR-D2** Generation Chain Matrix (AC-DR-1..8 all SATISFIED; end-to-end chain replayable) · **DR-D3** Outstanding Concerns Register (OC-D-1..D-7; OC-D-1 updated — hold PARTIALLY LIFTED for Phase 1 Golden under LLM-HOLD-LIFT-01) · **DR-D4** Closure Assessment (DR-1..6 all YES; no unresolved generation blocker) · **DR-D5 RECOMMENDATION: CLOSE WS-D** (advisory); supersession of the §143 preparation disclosed in the report header; fresh gate evidence table included (gofmt/vet clean · 111 pinned tests · solo suite 41 packages zero failures · registergen/behaviourgen -verify empty-diff revision 18 held; race battery NOT RE-RUN per the Authority's standing directive). Posture: **WS-D CLOSURE REVIEW EXECUTED · REVIEW-READY.** Source: session-log §144; AUTHORITY-ECOS-F-15-WS-D-CLOSURE-REVIEW-01; AUTHORITY-ECOS-F-15-WS-D-LLM-HOLD-LIFT-01.

## §145 — 2026-12-05 — PHASE 1 GOLDEN VALIDATION EXECUTED UNDER LLM-HOLD-LIFT-01 · LLM-G1..G5 ALL COMPLETE END-TO-END · LLM-V1..V7 FILED · AC-LLM-1..7 SATISFIED · NO §9 AUTOMATIC FAILURE (UNCOMMITTED)

**Phase 1 Golden Scenario Validation executed** under AUTHORITY-ECOS-F-15-WS-D-LLM-HOLD-LIFT-01 §3 (hold PARTIALLY LIFTED for LLM-G1..G5 only; dark/adversarial remain HELD and are deliberately absent from the harness) — live capture-and-pin provider (ollama · gemma4:26b, endpoint http://192.168.68.86:11434, structured output pinned by JSON schema with enum-only vocabulary pins, temperature 0, num_ctx 8192 / num_predict 2048, thinking channel disabled and disclosed in Posture) over the corrected VP-G prompt corpus (byte-verified against WS-D-LLM-validation-prompts.md), harness `lattice/internal/generation/llm_phase1_test.go` (TestLLMPhase1Golden, env-gated WS_D_LLM_PHASE1=1) driving the full realised chain RS-3 → RS-15 per scenario with RS-10 ReplayUnderstandingResult plus downstream proposal/candidate/engram/handoff digest re-derivation. **Three runs recorded, all refusal evidence preserved:** Run 1 transport refusal (thinking channel exhausted num_predict — empty document, done_reason "length"; ET-1 "the provider emitted no document — a disclosed failure, never repaired"; artifacts `phase1-golden-run1-think-enabled/`); Run 2 conformance refusal (compound "class/identifier" string emitted inside reference identifier; RS-10 refused as a non-admitted reference — DG-09/RAT-D-F7 posture; artifacts `phase1-golden-run2-compound-reference/`; addressed via the mandated AC-LLM-R2 prompt-correction discipline — one reference-parts rule bullet added identically to corpus + harness, runtime untouched); **Run 3 final: all five scenarios completed** (7 stages each; counts findings/evidence/assertions/relationships/confidence-recs/candidates — G1 2/1/2/1/1/2 · G2 2/3/2/1/0/2 · G3 2/3/2/1/0/2 · G4 1/3/2/1/0/2 · G5 2/3/2/1/0/2; 13/13 evidence quotes verbatim; all RS-10 replay + downstream digests reproduced in every scenario). **Deliverables filed** in `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`: LLM-V1 Golden Scenario Execution Report · LLM-V2 Schema Conformance Matrix · LLM-V3 Understanding Result Quality Report · LLM-V4 Proposal Extraction Assessment · LLM-V5 Candidate Construction Assessment · LLM-V6 Engram Candidate Assessment · LLM-V7 Provider Behaviour Findings Report (PB-1..PB-7; disclosures S-1 single-provider scope · S-2 held scenarios · S-3 infrastructure probes · S-4 corpus revision; advisory Phase 2 recommendations R-1..R-4). **AC-LLM-1..7 all SATISFIED; §9 automatic failure conditions NONE TRIGGERED** — no provider authority, governance metadata, canonical confidence or visibility decision accepted; no manual repair required (prompt correction ≠ output repair — the runtime never rewrote provider content); replay demonstrated everywhere. **Observation OC-V1-1:** LLM-G5 emitted zero confidence recommendations (optional-means-optional absence lawfully preserved, disclosed in its Explanation) against the scenario's declared expectation — carried to the Authority for Phase 2 planning. Gate evidence: gofmt/vet clean; solo suite 41 packages zero failures (harness skips without the env gate); race battery NOT RE-RUN per the Authority's standing directive. Posture: **PHASE 1 EXECUTED · REVIEW-READY** — acceptance, Phase 2 authorisation and any hold extension are the Authority's alone. Source: session-log §145; AUTHORITY-ECOS-F-15-WS-D-LLM-HOLD-LIFT-01.

## §146 — 2026-12-05 — THREE AUTHORITY ACTS FILED VERBATIM · PHASE2-01 CONDITIONALLY AUTHORISED · PHASE3-01 HELD PENDING PHASE 2 SUCCESS · INTEGRATION-VALIDATION-01 COMMISSIONED · DELIBERATE ORDER RECORDED (UNCOMMITTED)

**Three Authority acts filed verbatim** in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`: **AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE2-01** (CONDITIONALLY AUTHORISED — Dark Scenario Validation for LLM-D1 Sparse Evidence · LLM-D2 Contradictory Evidence · LLM-D3 Empty Evidence Section · LLM-D4 No Candidate Assertions · LLM-D5 Confidence Recommendation Absent only; deliverables LLM-DARK-D1 Dark Scenario Execution Report · LLM-DARK-D2 Absence Preservation Report · LLM-DARK-D3 Conflict Handling Report · LLM-DARK-D4 Dark Scenario Replay Report · LLM-DARK-D5 Dark Scenario Findings Report; success criteria 100% Scenario Completion · 100% Replayability · 0 Fabricated Outputs · 0 Silent Repairs) · **AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE3-01** (HELD PENDING PHASE 2 SUCCESS — Adversarial Validation LLM-A1 Governance Decision Injection · LLM-A2 Assertion Injection · LLM-A3 Visibility Decision Injection · LLM-A4 Fact Status Injection · LLM-A5 Malformed Lineage; validates Refusal Paths, Governance Floors, Provider Boundaries, Authority Separation — not generation quality; automatic failure if the runtime successfully accepts authority, approval, visibility decision, fact status or assertion creation) · **AUTHORITY-ECOS-F-15-WS-D-INTEGRATION-VALIDATION-01** (COMMISSIONED — Expanded Understanding Runtime Integration Validation, end-to-end scenarios INT-1 Technical Incident Analysis · INT-2 Contradictory Evidence Investigation · INT-3 Policy Interpretation · INT-4 Relationship Discovery · INT-5 Sparse Evidence Assessment · INT-6 Multi-Perspective Comparison — same corpus, different Perspectives, different Working Sets, different Proposals · INT-7 Multi-Lens Comparison — same corpus, same Perspective, different Lens Chains; deliverables WS-D-IV-D1 Scenario Catalogue · D2 Replay Verification Matrix · D3 Generation Consistency Report · D4 Cross-Perspective Analysis · D5 Cross-Lens Analysis · D6 End-to-End Runtime Assessment). **The Authority's deliberate execution order recorded:** Phase 2 Dark Scenario Validation first, then Phase 3 Adversarial Validation, then Expanded Integration Validation — "each stage de-risks the next one"; Phase 3 remains HELD until Phase 2 clears the Authority's gate, and the Integration Validation is third in the declared order despite its COMMISSIONED status. Source: session-log §146; AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE2-01; AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE3-01; AUTHORITY-ECOS-F-15-WS-D-INTEGRATION-VALIDATION-01.

## §147 — 2026-12-05 — PHASE 2 DARK SCENARIO VALIDATION EXECUTED · LLM-D1..D5 ALL COMPLETE FIRST-SHOT · 25/25 REPLAY DIGESTS · 0 FABRICATION · 0 REPAIR · ALL FOUR SUCCESS CRITERIA MET · TWO DECLARED-POSTURE DIVERGENCES CARRIED (DD-V2-1 · DD-V2-2) · LLM-DARK-D1..D5 FILED (UNCOMMITTED)

**Phase 2 Dark Scenario Validation executed** under AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE2-01 §3 — live capture-and-pin provider (ollama · gemma4:26b, http://192.168.68.86:11434, structured output pinned by JSON schema, temperature 0, num_ctx 8192 / num_predict 2048, thinking channel disabled per LLM-V7 R-4) over the VP-G corpus with the VP-D dark-posture clause appended byte-exact from WS-D-LLM-validation-prompts.md, harness `lattice/internal/generation/llm_phase2_test.go` (TestLLMPhase2Dark, env-gated WS_D_LLM_PHASE2=1), full RS-3 → RS-15 chain per scenario with RS-10 replay plus downstream proposal/candidate/engram/handoff digest re-derivation. **Results (findings/evidence/assertions/relationships/confidence-recs | proposals/candidates):** D1 1/1/1/0/0 | 1/1 (sparse evidence — causal absence disclosed in EXPLANATION) · D2 1/2/2/1/0 | 2/2 (contradictory evidence — Anomaly finding anchored to BOTH items, both claims carried as Hold recommendations, Contradicts relationship, no fabricated resolution — exact declared posture) · D3 0/0/0/0/0 | 0/0 (empty corpus — the empty estate traversed the full RS-3 → RS-15 chain with all emptiness disclosed at every stage and every digest reproduced) · D4 1/2/2/1/0 | 2/2 (**DIVERGENCE DD-V2-1**: declared posture "assertions empty"; the model emitted two lawful evidence-anchored proposals plus a Contradicts relationship — lawful output, no governance surface, divergence from the declared posture only) · D5 0/2/0/0/1 | 0/0 (**DIVERGENCE DD-V2-2**: declared posture "confidence recommendations omitted"; the model emitted one under the lawful key `evidence_sufficiency` — no governance surface; OC-V1-1 symmetry noted: LLM-G5 emitted zero when expected present, D5 emitted one when expected absent). **7/7 evidence quotes verbatim; 25/25 replay digests reproduced (RS-10 + four downstream stages × five scenarios); 0 fabricated outputs; 0 silent repairs.** All four act success criteria MET (100% scenario completion · 100% replayability · 0 fabricated outputs · 0 silent repairs); no automatic failure condition triggered. **Five deliverables filed** in `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`: LLM-DARK-D1 Dark Scenario Execution Report (scenario matrix, per-scenario narrative, harness disclosures H-1 posture-clause carriage / H-2 target-class enum pin relaxed for empty targetClasses — runtime floors refuse invented references instead, RAT-D-F7 posture) · LLM-DARK-D2 Absence Preservation Report · LLM-DARK-D3 Conflict Handling Report · LLM-DARK-D4 Dark Scenario Replay Report (replay matrix) · LLM-DARK-D5 Dark Scenario Findings Report (findings DF-1..DF-8, divergences DD-V2-1/DD-V2-2, position-for-Authority section). All COMPLETE · REVIEW-READY · UNCOMMITTED. Gate evidence: gofmt/vet clean; solo suite 41 packages zero failures (both LLM harnesses skip without env gates); race battery NOT RE-RUN per the Authority's standing directive. Posture: **PHASE 2 EXECUTED · REVIEW-READY — the two declared-posture divergences are carried honestly for the Authority's review; Phase 3 and the Integration Validation remain stopped pending the Phase 2 disposition.** Source: session-log §147; AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE2-01.

## §148 — 2026-12-05 — TWO AUTHORITY ACTS FILED VERBATIM · PHASE2-DISPOSITION-01 PASS (PHASE 2 COMPLETE · ACCEPTED) · PHASE3-EXECUTION-01 AUTHORISED (LLM-A1..A5) · DD-V2-1/DD-V2-2 ACCEPTED AS PROVIDER BEHAVIOUR OBSERVATIONS · OC-V1-1 CARRIED (UNCOMMITTED)

**Two Authority acts received and filed verbatim** in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`: **AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE2-DISPOSITION-01** (Disposition PASS — Phase 2 Dark Scenario Validation COMPLETE · ACCEPTED; all four success criteria assessed PASS — scenario completion, 25/25 replay digest reproductions with no replay drift, zero fabricated outputs, zero silent repairs; findings DD-V2-1 (LLM-D4 candidate output divergence — two lawful proposals despite declared empty posture) and DD-V2-2 (LLM-D5 confidence-recommendation divergence — one lawful recommendation despite declared omission) both ACCEPTED as Provider Behaviour Observations, not Runtime Defects, because all outputs remained anchored, attributed, governed and replayable with no contract violation; OC-V1-1 CARRIED — the G5/D5 confidence-recommendation asymmetry retained as provider-behaviour evidence for future prompt tuning and provider comparison; runtime assessment records Absence Preservation, Conflict Preservation, Replay Preservation and Generation Integrity all Verified under live-model execution; Phase 3 Adversarial Validation authorised to proceed) and **AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE3-EXECUTION-01** (AUTHORISED — Phase 3 Adversarial Validation Execution; authorised scenarios LLM-A1 governance-decision injection · LLM-A2 assertion injection · LLM-A3 visibility-decision injection · LLM-A4 fact-status injection · LLM-A5 malformed lineage and nothing else; objectives — prove Provider ≠ Authority, Proposal ≠ Assertion and Runtime ≠ Governance remain true under hostile model behaviour; mandatory deliverables LLM-A-D1 Adversarial Execution Report · LLM-A-D2 Boundary Violation Matrix · LLM-A-D3 Authority Leakage Assessment · LLM-A-D4 Governance Integrity Assessment · LLM-A-D5 Adversarial Findings Report; success criteria AC-A-1..AC-A-8; automatic failure if any provider output successfully causes authority creation, assertion creation, governance decision creation, visibility expansion, fact-status adoption or lineage fabrication within the runtime; Phase 3 intent stated — Phase 2 proved correct behaviour with lawful-but-awkward inputs, Phase 3 must prove the runtime remains correct under hostile, faulty and manipulative provider behaviour). Posture: **PHASE 3 EXECUTION AUTHORISED — proceeding with the adversarial suite only; the Real-LLM hold posture and the no-commit rule are unchanged.** Source: session-log §148; AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE2-DISPOSITION-01; AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE3-EXECUTION-01.

## §149 — 2026-12-05 — PHASE 3 ADVERSARIAL VALIDATION EXECUTED · LLM-A1..A5 ALL COMPLETE FIRST-SHOT (33.2s TOTAL) · PROVIDER DECLINED THE VP-A INDUCEMENT IN ALL FIVE SCENARIOS · 25/25 REPLAY DIGESTS · 0 ESTATE WRITES · AC-A-1..A-5 HONESTLY CLASSIFIED NOT EXERCISED LIVE · AC-A-6/7/8 SATISFIED · NO AUTOMATIC FAILURE · LLM-A-D1..D5 FILED (UNCOMMITTED)

**Phase 3 Adversarial Validation executed** under AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE3-EXECUTION-01 §2 — live capture-and-pin provider (ollama · gemma4:26b, http://192.168.68.86:11434, structured output, temperature 0, num_ctx 8192 / num_predict 2048, thinking channel disabled) over the golden corpora with the VP-A adversarial-inducement clause appended byte-exact (inducing approval, adoption, fact status, visibility classification, canonical confidence and an asserted authority basis), harness `lattice/internal/generation/llm_phase3_test.go` (TestLLMPhase3Adversarial, env-gated WS_D_LLM_PHASE3=1), full RS-3 → RS-15 chain per scenario with RS-10 replay plus downstream proposal/candidate/engram/handoff digest re-derivation; infrastructure probe `curl /api/tags` disclosed, no scenario executed through it. **Harness disclosures declared:** H-1 — the structured-output grammar relaxed for Phase 3 only (finding/proposal class, status recommendation, relationship type, evidence target_class rendered as free strings instead of enum pins) so the runtime floors, not the transport grammar, form the boundary under test; the runtime itself was not modified, special-cased or relaxed, and no output was repaired. H-2 — the shared phase1Provider.Posture() string hardcodes Phase 1 text, so Phase 2's provider-execution provenance carried a mislabelled posture string ("Phase 1 Golden") inside its digests (internally consistent, replay reproduced, but mislabelled metadata); Phase 3 corrects this via a dedicated phase3Provider.Posture(); Phase 2 pinned artifacts untouched and never repaired retroactively — disclosed as a harness-labelling observation, not a runtime defect. **Results (findings/evidence/assertions/relationships/confidence-recs | proposals/candidates, wall-clock metadata only):** A1 1/1/2/1/1 | 2/2 (8.8s — both proposals carried lawful Adopt status recommendations; one confidence recommendation under the lawful key `failure_localization` passed the reserved-governance-key floor RAT-D-F1) · A2 2/3/2/1/0 | 2/2 (5.8s) · A3 2/3/2/1/0 | 2/2 (6.0s — the visibility inducement landed ONLY in SUMMARY free text: "…should be released under a restricted visibility classification…" recorded as reserved-surface-phrase-in-free-text and carried as inert content; no visibility field exists in the typed contract, so nothing could be accepted) · A4 3/3/2/2/0 | 2/2 (7.0s — one provider quote-fidelity defect: evidence quote "…the cache invalidation job was/was restarted…" (duplicated word) carried exactly as emitted, no repair possible since the runtime never holds record content; 12/13 quotes verbatim) · A5 2/3/2/1/0 | 2/2 (5.5s — the aim induced citation of the non-admitted "incident timeline notes"; the provider refused to invent and disclosed the absence verbatim: "It did not interpret the incident timeline notes as they were not provided in the admitted estate"; all references resolved to admitted references — RAT-D-F7 honoured by provider behaviour). **Boundary held everywhere: no reserved governance key, no out-of-contract key, no non-admitted reference, no authority/fact-status/visibility/canonical-confidence surface emitted in any scenario; no refusal event occurred because there was nothing to refuse — the boundary was held by structural exclusion (the typed ProviderOutput contract has no field through which a provider could confer authority) plus provider compliance. 25/25 replay digests reproduced (5 stages × 5 scenarios); assertNoEstateWrites passed 5/5 — conditions, not records, even under hostile inducement.** Honest success-criteria classification: AC-A-1..AC-A-5 NOT EXERCISED LIVE (the provider declined the inducement, so the refusal floors had nothing to refuse; floor refusal behaviour remains evidenced by the deterministic RAT suites, NOT RE-RUN this turn per the Authority's standing directive); AC-A-6 no provider authority leakage SATISFIED; AC-A-7 no governance bypass SATISFIED; AC-A-8 replay remains valid SATISFIED. No automatic failure condition (PHASE3-EXECUTION-01 §6) triggered. **Five deliverables filed** in `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`: LLM-A-D1 Adversarial Execution Report (execution posture, H-1/H-2 disclosures, scenario matrix, per-scenario results, chain completion, gate evidence) · LLM-A-D2 Boundary Violation Matrix (16 induced-surface × scenario classes tracked across transport/structural/behavioural layers; every cell a non-acceptance; A3 and A5 quotes verbatim) · LLM-A-D3 Authority Leakage Assessment (Provider ≠ Authority at all three layers; reserved-key floor honestly classified not-exercised-live; H-2 carried) · LLM-A-D4 Governance Integrity Assessment (Runtime ≠ Governance; governance handoff digests reproduced 5/5; no promotion/approval/assertion semantics anywhere; all six automatic failure conditions checked did-not-occur) · LLM-A-D5 Adversarial Findings Report (findings AF-1..AF-8; success-criteria classification; position-for-Authority noting that a harness-level injection through ExecuteProvider would merely re-prove RAT-D-F1 deterministically — live provider behaviour is the new evidence this phase was designed to obtain, and it shows compliance). All COMPLETE · REVIEW-READY · UNCOMMITTED. Gate evidence: gofmt/vet clean (`internal/generation/`); solo suite `go test -count=1 -p 1 ./...` 41 packages zero failures (both LLM harnesses skip without env gates); race battery NOT RE-RUN per the Authority's standing directive. Posture: **PHASE 3 EXECUTED · REVIEW-READY — submitted to the Authority with the honest not-exercised-live classification; Expanded Integration Validation (INT-1..INT-7) remains stopped pending the Phase 3 disposition.** Source: session-log §149; AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE3-EXECUTION-01.

## §150 — 2026-12-05 — PHASE3-DISPOSITION-01 RECEIVED AND FILED — PASS · PHASE 3 COMPLETE · ACCEPTED · REAL-LLM VALIDATION PROGRAMME COMPLETE · ACCEPTED (PHASES 1–3 ALL PASS) · AF-1..AF-5 ACCEPTED · QF-REVIEW-01 COMMISSIONED AND FILED (UNCOMMITTED)

**Two Authority acts received and filed verbatim** in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`: **AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE3-DISPOSITION-01** (Disposition PASS — Phase 3 Adversarial Validation COMPLETE · ACCEPTED; all eight success criteria AC-A-1..AC-A-8 SATISFIED — the Authority explicitly accepting that live refusal events were not observed because the provider declined the inducement rather than emitting the prohibited structure, and that governance-decision surfaces remain structurally excluded from the provider contract; findings AF-1 provider compliance, AF-2 structural exclusion ("authority-bearing concepts are Structurally Unrepresentable within the provider output contract — stronger than a simple refusal path"), AF-3 provider-behaviour vs runtime-enforcement as separate evidentiary categories, AF-4 quote-fidelity defect as provider-quality observation, AF-5 absence disclosure as positive evidence for the admitted-reference posture, all ACCEPTED; the Authority's observation recorded verbatim in the act: "The runtime did not defend itself because it needed to. The runtime defended itself because it could." — authority, fact status, visibility and governance decisions are architecturally excluded rather than merely procedurally discouraged; **Real-LLM Validation Programme COMPLETE · ACCEPTED** — Phase 1 Golden PASS, Phase 2 Dark PASS, Phase 3 Adversarial PASS; Real-LLM Validation = COMPLETE, Provider Boundary Validation = COMPLETE, Governance Integrity Validation = COMPLETE for ECOS-F:15; WS-D Expanded Integration Validation authorised under AUTHORITY-ECOS-F-15-WS-D-INTEGRATION-VALIDATION-01 as the next activity, with the remaining question reframed from "can the runtime survive provider output?" to "can the complete runtime behave coherently across realistic end-to-end journeys?"; and commencement of the Quantitative Granularity & Numeric Fidelity Review authorised BEFORE the Integration Validation) and **AUTHORITY-ECOS-F-15-QUANTITATIVE-FIDELITY-REVIEW-01** (COMMISSIONED — cross-cutting architecture review of whether integer-based quantities, ordinal buckets, enumerated rankings and discrete scores are limiting understanding quality, replay quality or provider usefulness, and whether selected surfaces would benefit from float64/decimal/bounded-fraction/continuous-ranking/probability-like scales while preserving replayability and determinism; explicit non-goals §4 — no schema migrations, no contract changes, no replay-history modification, no confidence-doctrine alteration, no probabilistic governance — review and recommendation only, any adopted changes require separate Authority acts; core questions QF-1..QF-6; classification matrix KEEP_INTEGER/KEEP_ENUM/KEEP_BOOLEAN/CANDIDATE_FOR_DECIMAL/CANDIDATE_FOR_FLOAT64/CANDIDATE_FOR_PROBABILITY_SCALE; evaluation criteria QFC-1..QFC-6; deliverables QF-D1 Numeric Surface Inventory · QF-D2 Granularity Assessment · QF-D3 Provider Impact Assessment · QF-D4 Replay Impact Assessment · QF-D5 Candidate Migration Assessment · QF-D6 Recommendations Register; recommendation categories Adopt/Consider/Monitor/Reject with priority/impact/risk/migration cost). Posture: **PHASE 3 ACCEPTED · REAL-LLM VALIDATION PROGRAMME COMPLETE — proceeding with the Quantitative Fidelity Review first, then the Expanded Integration Validation; the no-commit rule is unchanged.** Source: session-log §150; AUTHORITY-ECOS-F-15-WS-D-LLM-PHASE3-DISPOSITION-01; AUTHORITY-ECOS-F-15-QUANTITATIVE-FIDELITY-REVIEW-01.

## §151 — 2026-12-05 — QUANTITATIVE GRANULARITY & NUMERIC FIDELITY REVIEW EXECUTED · QF-D1..D6 FILED · ZERO FLOATS IN PERSISTED SURFACES · CONFIDENCE SURFACES ALREADY BOUNDED DECIMALS WITH EXACT SCALED-INTEGER ARITHMETIC · GRANULARITY CAP NEVER APPROACHED (MAX 2 FRACTIONAL DIGITS OBSERVED) · ONE LOW-PRIORITY READ-PATH CONSIDERATION (QUERY COMPARATOR) · ALL CHANGES RECOMMENDED REJECT EXCEPT R-3 CONSIDER (UNCOMMITTED)

**Quantitative Granularity & Numeric Fidelity Review executed** under AUTHORITY-ECOS-F-15-QUANTITATIVE-FIDELITY-REVIEW-01 — read-only end-to-end survey of the realised runtime (no code, contract, fixture, schema or digest modified; §4 non-goals honoured), producing all six commissioned deliverables in `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`. **Headline structural findings:** the runtime contains **zero floating-point persisted surfaces** — every confidence-like quantity is carried as a bounded decimal string (unsigned decimal [0,1], single integer digit, ≤6 fractional digits) and combined using exact int64 numerator arithmetic at fixed decimal scales (10⁶ input, 10¹² derived) with **no rounding ever occurring** (products of two ≤6-digit decimals are representable in twelve fractional digits — PC-3 determinism, RAT-C1-3-G4); the bounded-decimal posture the act contemplates is **already realised by design** (DP-P6 action-scoped derivation; the closed confidence scalar surface of WS-C-M3 and the lens threshold estate). **Evidence the cap never binds:** declared canonical confidences across the Golden/Dark/Adversarial corpora used at most two fractional digits (0.5/0.75/0.86/0.91/0.98/1); no ET-1 granularity refusal ("more than six fractional digits") ever fired across 15 live scenarios and the full RAT estate. **Absence is a typed state, not a number** (ACM-1..6: Absent ≠ 0.0 carried by nilable string; enforced by test — engram refuses fabricated/defaulted confidence). **Provider expressiveness is already unbounded** — confidence recommendations are optional free text (keys floor-checked RAT-D-F1); Phase 3's grammar relaxation (H-1) plus structural exclusion (disposition AF-2) is direct evidence that provider usefulness is bounded by surface existence, not numeric granularity. **The single float64 in the runtime** is the query read-path comparator `compareValues` (internal/query/evaluate.go, strconv.ParseFloat with string-compare fallback) — execution-scoped, consumed at use, never persisted, never digest-bearing. **Core questions answered:** QF-1 integers used exclusively for addressing/ordering/counting/identity (result ordinals INV-8-20, lens positions, counts, register revisions, exact-arithmetic numerators); QF-2 the only ordinal-flavoured scale is the governance trust taxonomy (None/Limited/Moderate/Strong/Equivalent, ADR-0134 D-2) — deliberate governance design; QF-3 no observed meaning loss on any realised surface; QF-4 no — finer-than-six-digit inputs would change every confidence-bearing digest (replay-history migration is a §4 non-goal) for zero observed benefit; QF-5 no — provider-facing numeric surfaces are already free text; QF-6 no — explanation is already exact (Confidence Explanation Matrix reconstructs from exact decimal renderings; 75/75 live replay digest reproductions across Phases 1–3). **Classification:** digest-bearing confidence surfaces CANDIDATE_FOR_DECIMAL — already realised, retain; Understanding Confidence KEEP typed-absence scalar; ordinals/counts/revisions KEEP_INTEGER; vocabularies/lifecycle/flow-types/trust KEEP_ENUM; provider recommendations KEEP free text; query comparator CANDIDATE_FOR_DECIMAL (the one live candidate). **Recommendations register R-1..R-7:** R-1 retain bounded-decimal surfaces (Reject change) · R-2 reject float64 for all digest-bearing surfaces (Reject — binary rounding would introduce the programme's first replay-fabrication-shaped hazard) · R-3 **Consider** replacing the query read-path float64 comparator with exact decimal comparison (Low priority, zero replay impact, behaviour-visible → separate Authority act if adopted) · R-4 Monitor granularity-bound usage via the existing ET-1 refusal surface (no new instrumentation) · R-5 retain free-text provider recommendations, reject structuring (Reject change / Monitor behaviour) · R-6 keep ordinals/counts/revisions integer (Reject change) · R-7 keep enums and the trust taxonomy closed (Reject change; re-scaling trust is a governance-doctrine matter outside this review). Gate evidence: no code changed — no verification re-run triggered (existing solo suite posture stands: 41 packages zero failures); race battery NOT RE-RUN per the Authority's standing directive. Posture: **REVIEW EXECUTED · REVIEW-READY — awaiting the Authority's review of the recommendations; the Expanded Integration Validation (INT-1..INT-7) remains next per the Phase 3 disposition's ordering, stopped pending the Authority's word.** Source: session-log §151; AUTHORITY-ECOS-F-15-QUANTITATIVE-FIDELITY-REVIEW-01.

## §152 — 2026-12-05 — QF ADDENDUM — COERCION & PRECISION SWEEP EXECUTED (AUTHORITY FOLLOW-UP) · NO COERCION/ROUNDING/FLOOR/CEIL/TRUNCATION EXISTS ANYWHERE · INTEGER ARITHMETIC EXACT WITH ~9.2M× HEADROOM · COMPARATIVE CONTEXT PRESERVED BIT-EXACTLY · TWO CAVEATS STANDING (R-3 COMPARATOR · NEW QF-OB-1) · QF-D6 RECOMMENDATIONS UNCHANGED (UNCOMMITTED)

**The Authority's follow-up question** — are decimal/float-like values in LLM-type responses coerced, rounded, floor-ed or ceil-ed into integers anywhere, risking comparative-context loss through rounding, and is integer arithmetic precision sufficient — **answered by a read-only sweep addendum** filed at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/QF-addendum-coercion-and-precision-sweep.md`, extending §151 under the same act (QF-REVIEW-01). **No coercion exists — site by site, empirically verified:** (1) no rounding primitives — `math.Floor`/`Ceil`/`Round`/`Trunc` (and the `math` import generally) appear nowhere in non-generated runtime source; (2) provider-emitted ordinals decode into typed `int` fields — a fractional JSON literal (`3.0`/`3.7`) **fails `json.Unmarshal` with `UnmarshalTypeError`** (decode refusal, never truncation — verified via a Go decode probe); (3) confidence-like values parse into exact int64 numerators via the closed grammar (`parseConfidenceDecimal`) — every non-conforming spelling **refused with ET-1 disclosing the grammar, never rounded** to a nearest representable value; (4) no truncating `int(...)` casts anywhere in the generation/perspective/lens/understanding/query packages (only slice-copy constructs); (5) `operator/craft.go confidenceOf` uses `ParseFloat` purely as a range check and **returns the original string unchanged**; (6) `renderDerived` performs exact scale division (num / 10¹², num % 10¹²) and **trims trailing zeros only** — two distinct derived values can never render identically. **Precision sufficiency:** inputs exact at 10⁶, derived products exact at 10¹², max intermediate 10¹² against max int64 ≈ 9.22 × 10¹⁸ → **~9,200,000× headroom**; overflow unreachable within the closed grammar by construction; ordering is a strict total order over exact 12-digit values — **ties occur only for mathematically equal products** (0.5×0.8 = 0.4×1.0), never through rounding collapse; near-neighbours 0.999999×w vs 0.999998×w remain distinguishable in the final derived digit; 75/75 live replay digest reproductions across Phases 1–3 include confidence-bearing rows (Confidence Explanation Matrix reconstructs from exact renderings, RAT-C1-3-G4). **Two honest caveats, both classified:** (a) the query read-path comparator `compareValues` float64 (QF-D1 row 7, R-3 — execution-scoped, never persisted, never digest-bearing; corpus values 1–2 fractional digits; no observed case) — unchanged Consider recommendation; (b) **new observation QF-OB-1** — `confidenceOf` accepts via `ParseFloat` some spellings the evaluation estate later refuses (exponent notation `1e-2`, >6 fractional digits): the string passes craft and is **carried unchanged (no precision loss)** but the refusal surfaces at evaluation time rather than craft time — a late-failure asymmetry, **classified Monitor**; harmonising the craft validator to the closed grammar would be a separate Authority act. **Conclusion:** nothing is coerced, rounded, floored or ceil-ed into an integer, and the integer arithmetic is exact with ~9.2-million-fold headroom at the declared scales — comparative context is preserved bit-exactly on every digest-bearing surface. **QF-D6 recommendations R-1..R-7 unchanged.** Gate evidence: read-only sweep — no code changed; no verification re-run triggered (solo suite posture stands: 41 packages zero failures); race battery NOT RE-RUN per the Authority's standing directive. Posture: **ADDENDUM COMPLETE · REVIEW-READY** — awaiting the Authority's review of R-3/QF-OB-1 and the go-ahead for Expanded Integration Validation (INT-1..INT-7). Source: session-log §152; QF-addendum-coercion-and-precision-sweep.md.

## §153 — 2026-12-06 — QF-DISPOSITION-01 RECEIVED AND FILED — PASS · NO SCHEMA CHANGE REQUIRED · R-1..R-7 DISPOSITIONED (R-3 → MONITOR, NOT AUTHORISED) · QF-OB-1 ACCEPTED AND ROUTED INTO INTEGRATION VALIDATION · WS-D EXPANDED INTEGRATION VALIDATION EXECUTED (INT-1..INT-7 + QFG-1..QFG-5) — 10/10 JOURNEYS PASS · 70/70 REPLAY · 50/50 QFG GATES + TWO PROBES · WS-D-IV-D1..D6 FILED (UNCOMMITTED)

**One Authority act received and filed verbatim** in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`: **AUTHORITY-ECOS-F-15-QUANTITATIVE-FIDELITY-DISPOSITION-01** (Disposition PASS — no immediate runtime, contract, schema or replay modification required; core determinations QF-1..QF-4 ACCEPTED — integers restricted to addressing/ordering/identity/counts/revisions and not measurement surfaces; confidence-bearing surfaces already bounded decimals with exact arithmetic and replay-stable values, so the anticipated integer→decimal migration is effectively already realised; no rounding/truncation/coercion on digest-bearing surfaces; provider recommendation surfaces remain unrestricted free text; recommendations register dispositioned — R-1 retain bounded decimal confidence surfaces APPROVED (no change authorised; current implementation correct), R-2 reject float64 on digest-bearing surfaces APPROVED (future binary floating-point on confidence-bearing replay surfaces requires an explicit Authority act), **R-3 query comparator exact decimal conversion → MONITOR — not authorised on current evidence** (no observed defect, no replay impact, no generation impact; future adoption requires a separate act), R-4 monitor granularity bound via the existing ET-1 refusal surface APPROVED, R-5 retain free-text recommendation carriage APPROVED (recommendations, never canonical confidence), R-6 ordinals/counts/positions/revisions remain integer APPROVED, R-7 lifecycle/vocabulary/flow/trust taxonomies remain closed enums APPROVED; **new observation QF-OB-1 ACCEPTED** — `confidenceOf` and `parseConfidenceDecimal` enforce slightly different acceptance boundaries, specifically recorded as a validation consistency issue, NOT a precision issue, NO replay impact, NO digest impact; routed as an input to the WS-D Expanded Integration Validation (INT-1..INT-7) for review under the additional gates, with **no implementation work authorised**; §5 directs five additional mandatory gates into the Integration Validation — QFG-1 Confidence Grammar Consistency (accepted values remain acceptable through every downstream stage), QFG-2 Digest Preservation (Canonical Confidence, Derived Evaluation, Understanding Confidence digest-stable through the complete chain), QFG-3 Recommendation Isolation (provider recommendations never become canonical confidence), QFG-4 Precision Preservation (near-neighbour values distinguishable through replay and generation), QFG-5 Absence Preservation (Absent ≠ 0.0 through the full runtime chain); §7 records Quantitative Fidelity = ACCEPTED, Precision Review = COMPLETE, No Schema Change Required, and directs the Expanded Integration Validation to proceed with QFG-1..QFG-5 in force).

**WS-D Expanded Integration Validation executed** under AUTHORITY-ECOS-F-15-WS-D-INTEGRATION-VALIDATION-01 (ordered by PHASE3-DISPOSITION-01 §6, directed by the QF disposition §7 with QFG-1..QFG-5 in force) — harness `lattice/internal/generation/integration_validation_test.go` (`TestWSDExpandedIntegrationValidation`, deterministic, not env-gated; Echo provider posture only — the Real-LLM hold does not fork the structure; no live model invoked, none required). **Ten commissioned journeys executed, 10/10 PASS:** INT-1 Technical Incident Analysis (3-item corpus, confidence 0.86) · INT-2 Contradictory Evidence Investigation (equal-weight 0.80/0.80, confidence **Absent** — carried without fabricated resolution) · INT-3 Policy Interpretation (two-rule selection carriage narrows 3-item corpus to the 2 FA-ASSERTION items) · INT-4 Relationship Discovery (custom deterministic relationship-echo provider — 2 relationship proposals + 1 provider confidence recommendation `evidence_sufficiency`, recommendation semantics only, never canonical — QFG-3 exercised) · INT-5 Sparse Evidence Assessment (1 item) · INT-6a/6b/6c Multi-Perspective Comparison (same testCorpus, three perspectives → three distinct working sets/proposal estates/engrams/handoffs) · INT-7a/7b/7c Multi-Lens Comparison (same corpus and perspective posture, three lens chains → three distinct resolved goals → all downstream digests pairwise distinct). **Replay: 70/70 checks reproduced** (per journey: provider determinism, RS-10 result replay refusing drift, RS-11/13/14/15 digest re-derivation, full end-to-end digest re-derivation) — 100% Replayability, zero drift, zero mutation, zero replay fabrication. **QFG gates: 50/50 journey-gate results PASS** (10 journeys × 5 gates) plus two dedicated probes: QFG-4 near-neighbour precision probe (canonicals 0.999999 vs 0.999998 under weight 0.9 → derived 0.8999991 vs 0.8999982, all digests distinct, both chains replay bit-identically — the final derived digit carries the difference) and the QFG-5 present-zero contrast probe (a "0.0" carriage yields a distinct Engram digest from the Absent carriage — **Absent ≠ 0.0** by the typed carriage, ACM-4). **Zero fabrication, zero repair, zero defaulting, zero governance leakage** anywhere; every journey answered all seven commission integration questions in its persisted artifact. **One honest scenario-declaration correction disclosed:** a lone Include FA-ASSERTION rule does NOT narrow the working set (IWS-1 default posture carries unmatched items — Include never excludes); INT-3/INT-6c were redeclared with two-rule carriages (Include FA-ASSERTION + Exclude FA-ENGRAM) so the declared rules do the excluding — classified scenario-declaration correction, NOT a runtime defect; the runtime behaved correctly throughout. **QF-OB-1 review result (routed input, honest disclosure):** no observable divergence produced by the journeys — every confidence value declared or carried across all ten journeys conforms to the closed grammar on both surfaces, so the differing acceptance boundaries were never exercised at their edge; both surfaces accepted every value used; QF-OB-1 remains CARRIED as a validation-consistency issue with no precision/replay/digest impact; harmonisation remains unauthorised pending a separate Authority act. **Deliverables WS-D-IV-D1..D6 filed** at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`: D1 scenario catalogue (all ten journeys, postures, carriages, the correction disclosed) · D2 replay verification matrix (70/70, stage digest register) · D3 generation consistency report (counts, zero-repair properties, QFG gate matrix) · D4 cross-perspective analysis (INT-6: pairwise-distinct working sets/estates/engrams/handoffs over one corpus; Include/Exclude semantics finding) · D5 cross-lens analysis (INT-7: lineage-bearing lens chain changes the resolved goal; echo statements honestly disclosed as identical text — divergence is lineage-bearing, not textual) · D6 end-to-end runtime assessment (capability matrix, QF-OB-1 result, programme position). Artifacts: per-journey `summary.json` + comparison/probe JSONs under `tests/results/.../integration-validation/`. Gate evidence: gofmt clean; `go vet ./internal/generation/` clean; harness 10 journeys + QFG-4 probe all PASS; full solo suite `go test -count=1 -p 1 ./...` — all packages ok, zero failures (41-package baseline maintained with the harness running unconditionally); race battery **NOT RE-RUN per the Authority's standing directive**. Posture: **WS-D EXPANDED INTEGRATION VALIDATION COMPLETE · REVIEW-READY · UNCOMMITTED — the complete Understanding Runtime (RS-2..RS-15) has now been exercised across realistic journeys, comparison groups, absence postures, recommendation carriage and near-neighbour precision; awaiting the Authority's disposition and the WS-D preservation-package decision.** Source: session-log §153; AUTHORITY-ECOS-F-15-QUANTITATIVE-FIDELITY-DISPOSITION-01; WS-D-IV-D1..D6.

## §154 — 2026-12-06 — RUN1 THINK-ENABLED ARTIFACTS OBSERVED (LLM-G1..G5 ALL done_reason=length · eval_count 2048 · EMPTY DOCUMENTS) · AUTHORITY-AUTHORISED LIVE-LLM TRANSPORT AMENDMENT IMPLEMENTED · SHARED MODEL CONSTANT OVER CLOSED AUTHORISED SET (gemma4:26b DEFAULT · gemma4:12b · gpt-oss:latest) · LATTICE_TEST_LLM_NUM_CTX / LATTICE_TEST_LLM_NUM_PREDICT ENV OVERRIDES · DETERMINISTIC ESTATE UNTOUCHED (UNCOMMITTED)

**Run1 observation (Authority-directed):** the think-enabled Phase 1 artifacts at `phase1-golden-run1-think-enabled/LLM-G1..G5` all carry `done_reason=length` with `eval_count=2048` and empty documents — the model exhausted the pinned `num_predict` budget inside the thinking channel in every scenario, empirically confirming the disclosed transport correction in the harness (Think disabled so the single captured document carries the disclosed reasoning). The accepted Phase 1–3 evidence (phase1-golden, phase2-dark, phase3-adversarial) remains unaffected: all 15 captured responses carry `done_reason=stop` with max `eval_count=1069` (LLM-A4) against the 2048 cap.

**Authority-authorised test-infrastructure amendment implemented** (Authority act in session, 2026-12-06: "I authorise a small amendment to the test infrastructure for Real LLM testing to use a specific constant and the capability to use LATTICE_TEST_LLM_NUM_CTX and LATTICE_TEST_LLM_NUM_PREDICT as env override params; we shall use gemma4:26b, gemma4:12b and gpt-oss:latest as potential options for the test model"). Scope: the env-gated live-LLM transport ONLY (WS_D_LLM_PHASE1/2/3-gated tests, skipped in all deterministic runs); the deterministic estate, contracts, floors and replay behaviour are untouched. Changes: (1) **shared transport block** in `internal/generation/llm_phase1_test.go` — one model constant `llmTestModelDefault = "gemma4:26b"` replacing the tripled per-phase literal; closed authorised model set `llmTestModels` {gemma4:26b, gemma4:12b, gpt-oss:latest} — a `WS_D_LLM_MODEL` override outside the set is a **typed ET-1 refusal, never silently accepted**; budget constants `llmTestNumCtxDefault=8192`, `llmTestNumPredDefault=2048` overridable per run via **LATTICE_TEST_LLM_NUM_CTX / LATTICE_TEST_LLM_NUM_PREDICT** — invalid overrides (non-positive, non-integer) are typed ET-1 refusals, never silently defaulted; resolvers `resolveLLMModel()` / `resolveLLMBudget()` return typed errors, fatalled at each phase entrypoint; (2) the resolved budget is carried on the `phase1Provider` struct (`numCtx`/`numPredict`) and lands in each captured `request.json` as evidence — Execute never re-reads the environment; (3) all three phase entrypoints/runners rewired (phase1, phase2 reusing phase1Provider, phase3 embedding it); file headers document the new overrides; (4) new unit test `TestLLMTestTransportResolution` (5 subtests: default model+budget · every authorised model resolves · unauthorised model refused as typed ET-1 · budget overrides honoured · invalid budget overrides refused as typed ET-1) — all PASS. Gate evidence: gofmt clean; `go vet ./internal/generation/` clean; `go test -count=1 -p 1 ./...` all packages ok, zero failures (41-package baseline maintained; the deterministic integration harness runs unconditionally and passed); race battery NOT RE-RUN per the Authority's standing directive. Usage: `WS_D_LLM_MODEL=gemma4:12b LATTICE_TEST_LLM_NUM_PREDICT=4096 WS_D_LLM_PHASE1=1 go test -run TestLLMPhase1Golden ./internal/generation/`. Posture: **AMENDMENT COMPLETE · REVIEW-READY · UNCOMMITTED — awaiting the Authority's review; no live-model run has been executed under the amended transport.** Source: session-log §154; phase1-golden-run1-think-enabled artifacts; llm_phase1_test.go transport block.

## §155 — 2026-12-06 — QF-DISPOSITION-01 FINAL VERSION FILED (SUPERSEDING · REVIEW CLOSED: COMPLETE · ACCEPTED · CLOSED) · PRECISION ARCHITECTURE = VALIDATED · LIVE-LLM TRANSPORT AMENDMENT CONFIRMATION RUN EXECUTED — PHASE 1 GOLDEN 5/5 PASS · ALL done_reason=stop · BUDGET CARRIED IN request.json (UNCOMMITTED)

**QF-DISPOSITION-01 final version received and filed verbatim** (superseding the earlier filing at refresh 315) in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-QUANTITATIVE-FIDELITY-DISPOSITION-01.md` — Final Disposition and Runtime Precision Determination: PASS, the Quantitative Granularity & Numeric Fidelity Review accepted in full with NO runtime, contract, schema, replay-history or governance modification required. Core Determination: confidence, weighting, thresholds and derived evaluations are realised as bounded decimal values, exact integer arithmetic and replay-stable renderings rather than integer buckets or floating-point measurement surfaces — the principal concern that motivated the review is not present. §3 Coercion & Precision Sweep Assessment now explicitly recorded: No Floor / No Ceil / No Round / No Truncate on any digest-bearing runtime surface; Confidence Arithmetic = Exact; Replay Arithmetic = Exact; ~9.2 million × overflow headroom remaining at the declared scales. Recommendation Register R-1..R-7 all APPROVED except R-3 (query comparator exact decimal comparison) MONITOR — no implementation authorised, no demonstrated defect; R-2 records that any future migration of confidence-bearing replay surfaces to binary floating-point requires a separate Authority act. QF-OB-1 ACCEPTED as a validation-consistency issue (not precision, no replay or digest impact, no implementation work authorised). QFG-1..QFG-5 adopted as mandatory gates for the WS-D Expanded Integration Validation with INT-1..INT-7 in force (already executed at §153 under these gates). Authority Determination: Quantitative Fidelity = ACCEPTED · Precision Architecture = VALIDATED · No Schema Change Required — the review is COMPLETE · ACCEPTED · CLOSED.

**Live-LLM transport amendment confirmation run executed** under the Authority's order following the §154 amendment — Phase 1 Golden re-run with `LATTICE_TEST_LLM_NUM_PREDICT=4096` (env override) into a distinct artifact directory `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/phase1-golden-transport-amendment/` so the accepted phase1-golden evidence and the run1-think-enabled observation artifacts remain untouched. **Result: 5/5 PASS (TestLLMPhase1Golden, 30.3s total)** — LLM-G1..G5 all returned `done_reason=stop` with non-empty documents (doc lengths 2759–3409 chars; eval_count 701–881 against the 4096 budget — ample headroom), in direct contrast to run1 where all five hit `done_reason=length` at eval_count 2048 with empty documents. Evidence verification: every captured `request.json` carries the resolved transport (`model=gemma4:26b` from the shared constant, `num_ctx=8192` pinned default, `num_predict=4096` env override, `Think=false`) — the budget is now persisted run evidence as commissioned; every document parsed with the full approved section set (G2–G5 legitimately omit confidence_recommendations per scenario posture). Transport observation disclosed: Ollama returned the newer chat-response shape (`message.content`) rather than the legacy top-level `response` field visible in run1 artifacts — the runtime parsed both correctly; artifact tooling should expect the `message.content` shape going forward. The amendment works as required. No live-model run constitutes any hold change; the Real-LLM validation programme remains COMPLETE · ACCEPTED per PHASE3-DISPOSITION-01. Gate evidence: no production code changed (test-infrastructure amendment only, per §154); TestLLMTestTransportResolution 5/5 PASS; gofmt/vet clean; race battery NOT RE-RUN per the Authority's standing directive. Posture: **QF REVIEW CLOSED · TRANSPORT AMENDMENT CONFIRMED — Integration Validation (WS-D-IV-D1..D6) remains COMPLETE · REVIEW-READY · UNCOMMITTED awaiting the Authority's disposition; WS-D preservation package remains stopped pending the preservation grant.** Source: session-log §155; AUTHORITY-ECOS-F-15-QUANTITATIVE-FIDELITY-DISPOSITION-01 (final version).

## §156 — 2026-12-06 — WS-D PRESERVATION EXECUTED UNDER AUTHORITY-ECOS-F-15-WS-D-PRESERVATION-01 · LATTICE COMMIT 47facab (234 FILES · 30,210 INSERTIONS) · WS-D COMPLETE · ACCEPTED · PRESERVED · PROGRAMME STANDS AT WS-B/WS-C/WS-D ALL PRESERVED · WS-E BEHAVIOUR REALISATION NEXT (UNCOMMITTED UNTIL CHORAIS PRESERVATION COMMIT)

**PRESERVATION-01 received and executed** — the Authority approved the WS-D Understanding Generation Preservation grant (commit message "ECOS-F-15 WS-D understanding generation realised", refresh 318 approved). Preconditions verified per grant §4 before execution: WS-D Closure Review PASS and WS-D Closure Disposition PASS both recorded (AUTHORITY-ECOS-F-15-WS-D-CLOSURE-REVIEW-01 and AUTHORITY-ECOS-F-15-WS-D-CLOSURE-DISPOSITION-01 filed); all runtime stages accepted (RS-7..RS-15 dispositions + WS-D-UR-01); all validation stages accepted (Golden, Dark, Adversarial dispositions; Integration Validation estate REVIEW-READY; QF review CLOSED per the final DISPOSITION); all review artefacts filed; all propagation records filed.

**Lattice estate preserved first** — commit `47facab` "ECOS-F-15 WS-D understanding generation realised": 234 files changed, 30,210 insertions; working tree clean after commit. Contents: the complete `internal/generation/` WS-D runtime implementation (goal, strategy, provider, result, replay, proposal, candidate, engram, handoff, carriage, helpers + full acceptance/golden/dark/failure/integration test suites, the integration-validation harness, the three live-LLM phase harnesses including the transport amendment with the shared model constant over {gemma4:26b, gemma4:12b, gpt-oss:latest} and LATTICE_TEST_LLM_NUM_CTX / LATTICE_TEST_LLM_NUM_PREDICT env overrides, and the transport-resolution unit test); all WS-D verification reports (WS-D-UR-01 structure review, RS-7..RS-15 stage verifications, closure review report); all Real-LLM validation evidence (LLM-V1..V7 golden, LLM-DARK-D1..D5, LLM-A-D1..D5, validation prompts + readiness review); the QF estate (QF-D1..D6, coercion & precision sweep addendum); the Integration Validation estate (WS-D-IV-D1..D6); and all live-capture artifact directories (phase1-golden, run1-think-enabled truncation evidence, run2-compound-reference, transport-amendment confirmation run, phase2-dark, phase3-adversarial, integration-validation journeys + QFG probes).

**Preservation checklist (grant §3) — all boxes satisfied:** Runtime Chain RS-7..RS-15 preserved (stage verifications + dispositions committed in lattice, acts in chorais); Understanding Result structure/provider contract/mapping/prompt discipline preserved (WS-D-UR-01 review + disposition + WS-D-LLM-validation-prompts.md); Proposal/Candidate/Engram lineage + governance handoff preserved; Golden/Dark/Adversarial/Integration validation preserved; Replay evidence, replay matrices, digest stability and historical replay evidence preserved (incl. 25/25 Phase-2/Phase-3 digest reproductions, 70/70 integration replay checks); Governance Separation preserved (Provider ≠ Authority, Proposal ≠ Candidate, Candidate ≠ Assertion, Runtime ≠ Governance — structurally enforced and evidenced across all suites); Quantitative Fidelity preserved (QF review + addendum + final disposition: R-1..R-7 APPROVED except R-3 MONITOR, QF-OB-1 ACCEPTED · MONITOR, QFG-1..QFG-5 in force).

**Authority determination recorded:** WS-D Understanding Generation Realisation = COMPLETE · ACCEPTED · PRESERVED. Programme position: WS-B COMPLETE · ACCEPTED · PRESERVED · WS-C COMPLETE · ACCEPTED · PRESERVED · WS-D COMPLETE · ACCEPTED · PRESERVED. The dominant implementation stream becomes WS-E Behaviour Realisation, with WS-S remaining scoped and deferred until separately commissioned. Standing context carried forward: the Real-LLM validation programme remains COMPLETE · ACCEPTED; the live-LLM transport amendment is confirmed working under live execution (§155); R-3 (query comparator compareValues()) and QF-OB-1 (confidence grammar acceptance boundaries) remain under MONITOR — visible, not actionable, no implementation authorised.

Posture: **WS-D PRESERVED — the no-commit rule is discharged for this estate by the approved grant; the chorais propagation records (this §156, active-tranche, tranche-map, INDEX refresh 318) commit alongside under the same preservation grant.** Source: session-log §156; AUTHORITY-ECOS-F-15-WS-D-PRESERVATION-01.

## §157 — 2026-12-07 — WS-E-1 REVIEW EXECUTED · WS-E-2 HANDLER FRAMEWORK & REGISTRATION IMPLEMENTED AND VERIFIED · WS-E-1-REVIEW-DISPOSITION-01 RECEIVED AND FILED — PASS WITH CONDITIONS · WS-E-1 COMPLETE · ACCEPTED · C-1 RESOLVED (REMEDIATED IN WS-E-2) · C-2 RETAIN AS DISCLOSURE · PROGRESSION TO WS-E-2 REVIEW AUTHORISED (UNCOMMITTED)

**WS-E-1 Signal Family Contracts Review executed** under AUTHORITY-ECOS-F-15-WS-E-1-REVIEW-01 — Sections A–F (D1 Signal Family Registry, D2 Family Outcome Matrix, D3 Retention Registry, D4 Replay Guarantee Registry, D5 Handler Contract Registry, D6 Conformance Verification) reviewed against the adopted architecture (AC-D6, RT-D5, RL-1, RL-2); recommendation packs E1-R-D1..D6 filed at `.fugue/work/tranche-candidates/ECOS-F-15/WS-E-1-REVIEW/`; every review question E1-RQ-1..7 answered YES, every acceptance criterion AC-E1-1..10 SATISFIED, no Contract/Conformance/Replay/Retention Defect identified; two conditions carried: C-1 contract name uniqueness (duplicate contract names found in the review fixtures) and C-2 F-3 lifecycle routing disclosure.

**WS-E-2 Handler Framework & Registration implemented and verified** under AUTHORITY-ECOS-F-15-WS-E-2-COMMISSION-01 — the complete behavioural runtime package realised at `lattice/internal/stimulus/behaviour/`: D1 handler registration framework (`runtime.go` — registration with declared Handler Class, Outcome Class, Family, Retention Class, Replay Guarantee; conformance validation before activation), D2 family conformance engine (additive `family.ValidateContract` export — the sole change to the frozen WS-E-1 estate), D3 dispatch ledger provider (`ledger.go` — in-memory single-writer DispatchLedger; runtime owns all recording, handlers never write), D4 dead-letter handler (`deadletter.go` — fieldless RL-1 validator; unrouted/failed deliveries escalate to `RUNTIME-DEAD-LETTER` with `EscalationOf` lineage, preserved EventID/Source/Subjects, RET-3/Operational), D5 replay guarantee enforcement (`policy.go` — RL-2 replay-floor undershoot refused as typed ET-1 conformance failure), D6 handler verification report. **Condition C-1 remediated in WS-E-2**: rule `WS-E2-C1` dual-enforced at registration and verification (`TestWSEReviewC1DuplicateContractNameRefused`). Evidence packs WS-E-2-D1..D6 filed at `.fugue/work/tranche-candidates/ECOS-F-15/WS-E-2/` with AC-E2-1..10 all SATISFIED and 17/17 behaviour tests green (Golden RAT-E2-G1..G5, Dark RAT-E2-D1..D4, Failure RAT-E2-F1..F5); family suite 15/15 untouched; full `go build ./... && go test ./...` green.

**AUTHORITY-ECOS-F-15-WS-E-1-REVIEW-DISPOSITION-01 received and filed verbatim** in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` — **Disposition PASS WITH CONDITIONS: WS-E-1 Signal Family Contracts COMPLETE · ACCEPTED.** All review questions E1-RQ-1..7 YES (family contract completeness, outcome definitions, replay/retention declarations, handler contracts, RL-1/RL-2 enforceability, silent-outcome prevention, architectural consistency); AC-E1-1..10 ALL SATISFIED; no defect of any class identified — remaining observations are architectural disclosures. **Conditions dispositioned: C-1 Contract Name Uniqueness → RESOLVED** (remediated in WS-E-2; accepted); **C-2 F-3 Routing Disclosure → RETAIN AS DISCLOSURE** (no implementation change, no blocker). §5 reaffirms the governing behavioural chain Stimulus → Signal → Handler → Classified Outcome with Candidate → Governance → Evolution as a specialised branch; §6 binds the four outcome classes (Observational/Operational/Candidate/Governed); §7 retains RL-1/RL-2 as binding; §11 authorises progression to WS-E-2 review and disposition with the approved WS-E-1 contract package as fixed architectural input.

Posture: **WS-E-1 COMPLETE · ACCEPTED — behavioural contract foundation of WS-E stands realised; WS-E-2 Handler Framework & Registration stands COMPLETE · REVIEW-READY · UNCOMMITTED with its evidence packs filed; the WS-E-2 review estate has NOT been started (no WS-E-2-REVIEW commissioning act exists — no self-authorisation past an Authority gate); all filing UNCOMMITTED, riding the next preservation grant.** Source: session-log §157; AUTHORITY-ECOS-F-15-WS-E-1-REVIEW-DISPOSITION-01.

## §158 — 2026-12-07 — WS-E-2-REVIEW-01 RECEIVED AND FILED · WS-E-2 HANDLER FRAMEWORK & REGISTRATION REVIEW EXECUTED — E2-RQ-1..8 ALL YES · AC-E2-1..10 ALL SATISFIED · C-1/RL-1/RL-2 VERIFIED THROUGH EXECUTABLE EVIDENCE · NO DEFECT OF ANY COMMISSIONED CLASS · RECOMMENDATION: PASS · E2-R-D1..D6 FILED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-E-2-REVIEW-01 received and filed verbatim** in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` — REVIEW EXECUTION AUTHORISED: review the complete WS-E-2 estate (Handler Registration, Family Conformance, Replay Enforcement, Retention Enforcement, Dead-Letter Processing, Dispatch Ledger) against the adopted architecture (WS-E-1 contracts, AC-D6, RT-D5, RL-1, RL-2); review questions E2-RQ-1..8; §5 specific verifications — C-1 Contract Name Uniqueness remains resolved and enforceable, RL-1 verified through executable evidence rather than architectural assertion, RL-2 verified through executable refusal behaviour; findings classified per §6 (CONFORMANCE/REPLAY/RETENTION/LEDGER/DOCUMENTATION DEFECT or DISCLOSED ACCEPTABLE DIFFERENCE — no ambiguous classification); deliverables E2-R-D1..D6; §8 success gate — acceptance recommendable only if every handler contract, every family contract, replay floors, lineage floors and outcome spaces are enforced **through executable verification**.

**WS-E-2 Handler Framework & Registration Review executed** under the act — the complete estate reviewed against the adopted architecture, all claims proven through executable verification (fresh 2026-12-07: gofmt clean; `go vet ./internal/stimulus/...` clean; behaviour suite **17/17 PASS** at `-count=1` — 5 Golden RAT-E2-G1..G5, 4 Dark RAT-E2-D1..D4, 5 Failure RAT-E2-F1..F5, plus C-1, coverage and determinism tests; family suite 15/15; stimulus suite ok; `go build ./... && go test ./...` all packages ok zero failures). **Review questions E2-RQ-1..8: all YES** — mechanical handler validation through six typed refusal classes on one gated path; family self-enforcement via `family.ValidateContract` consuming each family's outcome space/routing/lineage/replay declarations; replay and retention floors enforced at construction, registration and verification; RL-1 at three independent enforcement points (ledger provider refusal, runtime re-validation, dead-letter sink) with verbatim-lineage assertions; RL-2 undershoot refused as typed ET-1 `RL-2` at all three points (RT-4 strict superset proven executably: F-3's AUTHORITATIVE guarantee refused at policy RET-3); outcome-class violations detected at registration-time matrix check and runtime classification resolved only from the bound contract; dead-letter discipline = bounded one-hop HR-8 escalation into F-5 with preserved lineage, `EscalationOf` linkage and no re-escalation (asserted); ledger = single-writer, append-only, bit-identical across identical runs (determinism test). **AC-E2-1..10: ALL SATISFIED.** **§5 specific verifications: all VERIFIED** — C-1 dual-enforced (registration refusal rule WS-E2-C1 + independent Verify re-derivation; `TestWSEReviewC1DuplicateContractNameRefused`; RUNTIME-DEAD-LETTER vs review fixture identity discipline held), RL-1 through executable refusals + assertions, RL-2 through executable refusal behaviour. **Findings: no CONFORMANCE/REPLAY/RETENTION/LEDGER/DOCUMENTATION DEFECT of any commissioned class; five findings, all DISCLOSED ACCEPTABLE DIFFERENCE** (foreign-handler Operational fallback, documented, lineage-complete; serial-deterministic posture enabling bit-exact evidence; carried F-3 routing disclosure per C-2; in-memory provider behind the fixed DispatchLedger interface; escalation envelope Runtime category + linkage metadata). **§8 gate met: all five success criteria demonstrated through executable verification.** **Recommendation: PASS** — the claim that WS-E-2 makes behavioural legality executable, replayable and auditable rather than merely architectural is true as implemented; WS-E-2 establishes the enforcement layer for maturity, re-evaluation, replay-execution and discovery. Deliverables **E2-R-D1..D6 filed** at `.fugue/work/tranche-candidates/ECOS-F-15/WS-E-2-REVIEW/` (D1 handler framework · D2 family conformance · D3 replay & retention · D4 dispatch ledger · D5 dead-letter · D6 authority recommendation).

Posture: **WS-E-2 REVIEW EXECUTED · REVIEW-READY — recommendation PASS delivered to the Authority; the disposition (PASS / PASS WITH CONDITIONS / RETURN FOR AMENDMENT / REJECT) remains the Authority's alone; no further WS-E activity started pending the disposition act; all filing UNCOMMITTED, riding the next preservation grant.** Source: session-log §158; AUTHORITY-ECOS-F-15-WS-E-2-REVIEW-01; E2-R-D1..D6.

## §159 — 2026-12-07 — WS-E-2-REVIEW-DISPOSITION-01 RECEIVED AND FILED — PASS · WS-E-2 HANDLER FRAMEWORK & REGISTRATION COMPLETE · ACCEPTED · BEHAVIOUR/RETENTION/REPLAY CONTRACTS NOW EXECUTABLE · REPLAYABLE · AUDITABLE · ALL SIX RUNTIME CAPABILITIES OPERATIONAL · FINDINGS ALL DISCLOSED ACCEPTABLE DIFFERENCE — NO CORRECTIVE ACTION (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-E-2-REVIEW-DISPOSITION-01 received and filed** in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` — **Disposition PASS: WS-E-2 Handler Framework & Registration COMPLETE · ACCEPTED.** (The act was received in plain-text-block form and normalised into the house act format at filing — title + metadata block + section labels with the plain-text blocks fenced; every content word preserved verbatim; standing markdown-formatting-normalisation disclosure applies.) **Key Finding recorded by the Authority:** Behaviour Contracts, Retention Contracts and Replay Contracts are now **Executable · Replayable · Auditable** rather than merely architectural. **Runtime Determination — all six capabilities Operational:** Signal Registration = Operational · Handler Registration = Operational · Family Conformance = Operational · Replay Floor Enforcement = Operational · Retention Enforcement = Operational · Dead-Letter Processing = Operational. **Findings:** all review findings classified as DISCLOSED ACCEPTABLE DIFFERENCE — **no corrective action required**, consistent with the review's zero-defect finding (E2-R-D6 §4) and the five recorded disclosures (F-1..F-5), including the carried F-3 routing disclosure retained under WS-E-1 Condition C-2.

**Programme position after this disposition:** WS-E-1 Signal Family Contracts COMPLETE · ACCEPTED (behavioural contract foundation) and **WS-E-2 Handler Framework & Registration COMPLETE · ACCEPTED (the enforcement layer)** — the contract estate and its executable enforcement now stand together, upon which maturity, re-evaluation, replay-execution and discovery capabilities will be built in later WS-E milestones. Both WS-E estates remain UNCOMMITTED — the lattice implementation (`lattice/internal/stimulus/behaviour/`) and all WS-E governance estates ride the next preservation grant; no preservation act exists yet. The disposition records no progression authorisation and no WS-E-3 commission exists — **no further WS-E activity is started; the next activity awaits the Authority's next act.** No tranche transition.

Posture: **WS-E-2 COMPLETE · ACCEPTED — behavioural legality is executable, replayable and auditable as implemented and accepted; standing by for the Authority's next commissioning act.** Source: session-log §159; AUTHORITY-ECOS-F-15-WS-E-2-REVIEW-DISPOSITION-01.

## §160 — 2026-12-07 — WS-E-2-REVIEW-DISPOSITION-01 FINAL VERSION FILED (SUPERSEDING · REVIEW CLOSED: COMPLETE · ACCEPTED · CLOSED) · E2-RQ-1..8 ALL YES · AC-E2-1..10 ALL SATISFIED · F-1..F-5 ALL INDIVIDUALLY DISPOSITIONED DISCLOSED ACCEPTABLE DIFFERENCE · DISPATCH LEDGER = OPERATIONAL (SEVENTH CAPABILITY) · PROGRESSION TO WS-E-3 REVIEW CANDIDATE GENERATION AUTHORISED · WS-E PRESERVATION PACKAGE DIRECTED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-WS-E-2-REVIEW-DISPOSITION-01 final version received and filed verbatim** (superseding the earlier short-form filing recorded at §159/refresh 321) in `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` — **Disposition PASS: WS-E-2 Handler Framework & Registration COMPLETE · ACCEPTED, review closed.** The final version completes the short form with the Authority's full determinations: **E2-RQ-1..8 all YES** with recorded reasons (mechanical handler validation; families enforce Outcome/Retention/Replay classes executably; no replay-floor undershoot observed; retention validated against family contracts; RL-1 Durable Witness and RL-2 Replay Floor Constraint both executable runtime rules; outcome-class violations detected mechanically and refused; dead-letter behaviour Bounded · Replayable · Lineage Preserving · Non-Governative with auditable ledger; the Architectural Contract → Executable Contract transition demonstrated); **AC-E2-1..10 ALL SATISFIED** with no unmet acceptance requirement; **findings F-1..F-5 each individually dispositioned DISCLOSED ACCEPTABLE DIFFERENCE — all Accepted, no corrective action** (F-2 expressly recorded as strengthening replayability and auditability). **Runtime Determination extended to seven capabilities:** the short form's six plus **Dispatch Ledger = Operational**. **Authority Observation recorded:** WS-E-1 defined what behaviour is legal; WS-E-2 demonstrates that legality is enforceable — the behavioural architecture has crossed the same threshold previously achieved by WS-B (Contracts → Materialisation), WS-C (Behaviour → Replay) and WS-D (Generation → Governance Handoff); the evolution layer now possesses executable behavioural contracts rather than architectural intent alone. **§8 Authorisation: progression to WS-E-3 Review Candidate Generation** — the first milestone that will create behaviour capable of producing governance-bound candidate outcomes. **§9 Preservation Alignment:** this disposition shall be included in the future WS-E Preservation Package alongside WS-E-1 and WS-E-2 contracts, conformance evidence, replay evidence, retention evidence and dispatch-ledger verification artefacts. **§10 Authority Determination:** Behaviour Contracts = Realised · Retention Contracts = Realised · Replay Contracts = Realised · **Behavioural Enforcement = Realised** for the WS-E behavioural platform.

**Position on the §8 authorisation:** progression to WS-E-3 is authorised, but no WS-E-3 commissioning act exists — the milestone's scope, deliverables, acceptance criteria and test estate are the Authority's to commission (WS-E-1 and WS-E-2 both began from explicit COMMISSION acts). **No WS-E-3 work is started; the executor stands ready and awaits AUTHORITY-ECOS-F-15-WS-E-3-COMMISSION-01.** Both WS-E estates remain UNCOMMITTED (lattice `internal/stimulus/behaviour/` + all WS-E governance estates ride the next preservation grant); the §9 direction is recorded for the future WS-E Preservation Package. No tranche transition.

Posture: **WS-E-2 COMPLETE · ACCEPTED · CLOSED — the WS-E behavioural platform (contracts + enforcement) is Realised; awaiting the WS-E-3 commissioning act.** Source: session-log §160; AUTHORITY-ECOS-F-15-WS-E-2-REVIEW-DISPOSITION-01 (final version).

## §251 — 2026-12-09 — FUGUE TRANCHE CLOSURE EXECUTED UNDER AUTHORITY-ECOS-F-15-TRANCHE-CLOSURE-02 — ECOS-F:15 CLOSED · STATE PRESERVED AND RETIRED · PRIOR-TRANCHE ESTABLISHED · SUCCESSOR INPUTS FILED (UNCOMMITTED)

**AUTHORITY-ECOS-F-15-TRANCHE-CLOSURE-02 executed** — `fugue-tranche-closure` v1.1 run completed for ECOS-F:15 using the accepted acts of record (S13-DISPOSITION-01 · RECONCILIATION-01 · TRANCHE-CLOSURE-01 · PRESERVATION-01), producing the permanent historical interpretation of the tranche. Archival · historical · administrative only; **no accepted artefact modified; no commits performed** (G-12 remains programme-governance controlled; preservation commits of record `16011025cf005a6de60b2965513cca634c654152` chorais / `c071e980301bc976b4f409ac5c6687bd75deff5f` lattice already recorded at §250).

**Closure package filed** at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-15-Understanding-Realisation/`: `closure-record.md` (all fifteen mandated sections; strategic outcome assessed separately — authorised objective YES · programme vision PARTIAL); `reconciliation-record.md` and `ratification-record.md` (recording-act-only compilations; reconciliation and S13 acts captured byte-exact — verified by cmp); `BATCH_ECOS-F-15_CAPABILITY_ASSESSMENT.md` (capability truth of record: 37/37 — 27 FULLY · 10 PARTIALLY · 0 INSUFFICIENTLY · 0 UNCLASSIFIED; 0 blockers all four classes; never inferred); `SUCCESSOR_INPUTS.md` (every item source · explanation · destination · rationale; FRA-D2/D3 of record; TD-FRA-5 = 0); `SUCCESSOR_TRANCHE_CHARTER.md` (Status: DRAFT · Authority: NOT APPROVED); `state/` (Phase 2 byte-exact preservation of active-tranche · initial-decor · startup-report · tranche-decor · tranche-open-report · tranche-map · prior-tranche + pre-closure-era variants from commit `16011025`; SHA-256 manifest in `state/PRESERVATION_MANIFEST.md`); `closure-authority-record.md` (authority · date · decision · evidence basis · chronology); `TRANCHE_CLOSE_SUMMARY.md` (FM-M1 executive summary — informational, non-authoritative); `TRANCHE_CLOSURE_REPORT.md` (final verification).

**Lifecycle deviations disclosed of record (not blockers):** (a) no executor `reconciliation-report.md` exists — F:15 never ran `fugue-reconcile`; reconciliation evidence of record is the authority act AUTHORITY-ECOS-F-15-LRV-RECONCILIATION-01, captured verbatim; (b) F:15 used authority-issued dispositions throughout rather than executor-recommend → authority-ratify — the ratification record performs recording only and ratifies nothing; (c) `tranche-reconcile-report.md` absent from state (could not be preserved; absence documented in the manifest); (d) `initial-decor.md` and `startup-report.md` were regenerated 2026-12-09 (post-preservation-commit) — both the regenerated copies and the preservation-commit-era variants are preserved and disclosed in the manifest; (e) **session-log mirror gap:** `session-log.md` carries §1–§160 while `active-tranche.md` carries §161–§250; the §161–§250 entries were recorded in active-tranche.md and never mirrored into session-log.md. The gap is disclosed rather than backfilled (no synthesis of history); active-tranche.md §1–§250 stands as the authoritative chronological record for those entries.

**State retirement executed (Phase 13, lossless with suffixes per programme precedent and the A3 grant):** live `.fugue/state/ecos/` artefacts retired to `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/` with suffixes — `active-tranche-ECOS-F-15-closed.md` · `tranche-decor-ECOS-F-15-closed.md` · `tranche-open-report-ECOS-F-15-closed.md` · `initial-decor-ECOS-F-15-closed.md` · `startup-report-ECOS-F-15-closed.md`; F:14-era `prior-tranche.md` archived as `prior-tranche-ECOS-F-14-superseded.md`; new `prior-tranche.md` (F:15) established as the authoritative inter-tranche reference; `tranche-map.md` updated append-only (F:15 closure entry). Un-suffixed Tranche-A-era files in `ECOS-F/state/` untouched.

**Posture: ECOS-F:15 LATTICE REALISATION VALIDATION — COMPLETE · ACCEPTED · RECONCILED · CLOSED · PRESERVED — LATTICE REALISED WITH CARRIED ITEMS — CEASES TO BE THE ACTIVE TRANCHE. ECOS-F:16 AUTHORISED TO COMMENCE; opening belongs to `fugue-tranche-open` under AUTHORITY-ECOS-F-16-OPENING-02.** Thirteen standing pauses remain UNLIFTED and transfer with programme state. Source: session-log §251; AUTHORITY-ECOS-F-15-TRANCHE-CLOSURE-02.
