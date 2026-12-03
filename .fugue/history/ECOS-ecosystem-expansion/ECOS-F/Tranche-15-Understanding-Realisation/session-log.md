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
