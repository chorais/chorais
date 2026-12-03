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
