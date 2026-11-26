# RA-FED:5 — Registry Federation — Session Log

```text
Tranche:      RA-FED:5 — Registry Federation
Programme:    REGISTRY-ARCHITECTURE
Session ID:   RA-FED-5-EXEC-01
Date opened:  2026-11-25
Mode:         REGISTRY-ARCHITECTURE — Governance + Corpus Reuse + Federation Architecture Specification
Status:       ACTIVE
DECOR anchor: DECOR-REGISTRY-ARCHITECTURE.RA-FED-5
Executor:     ZED
Tech Lead:    Authority
```

## 1. Tranche Identity & DECOR Anchor

| Attribute | Value |
|---|---|
| Tranche | RA-FED:5 |
| Formal name | Registry Federation |
| Parent programme | REGISTRY-ARCHITECTURE (OPEN · ACTIVE-TRANCHE) |
| Tech lead | Authority |
| Executor | ZED |
| Mode | REGISTRY-ARCHITECTURE — Governance + Corpus Reuse + Federation Architecture Specification |
| Location (programme records) | `.fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/` |
| Results location | `tests/results/REGISTRY-ARCHITECTURE/RA-FED-5/` |
| Purpose | Determine how authoritative declared state becomes discoverable, resolvable, understandable and usable across authority boundaries — federation unit, propagation model, discovery, convergence, failure semantics — language-, runtime-, platform- and transport-neutral (commission §2, §6) |
| DECOR anchor | DECOR-REGISTRY-ARCHITECTURE.RA-FED-5 |
| Opening basis | TRANCHE COMMISSION RA-FED:5 — APPROVED TO COMMENCE; §14 declares the tranche COMMENCED and commissions D-14/D-15/D-16 directly. No separate opening-interview cycle was issued; the act opens and commissions in one motion (same shape as RA-REL:3 and RA-API:4). Opening parameters approved by the Authority 2026-11-25; stale working-state markers regenerated under the A3 grant as part of the opening sequence |
| Working hypothesis | "Federation exchanges Authoritative Declared State" and not "Runtime Behaviour" unless evidence compels a different conclusion during the tranche (OC-01 §12 opening position); opening constraint assumption, not an adopted candidate model (PRE-1; R-FED-5) |
| Foundation inputs | TM-1 / FM-7 / TY-8 / RL-M / RF-2 / AD-1 / AP-M / CAP-1 / CMP-2 / INV-2 / INV-4 (ADOPTED; commission §1 Authority Basis); binding opening constraints OC-01/OC-01A/OC-01B; framing papers PRE-1/PRE-2/PRE-3; AGENDA-01 (planning guidance); CRI-1-RULING-01 (FR-CRI-1) |
| Charter provenance | TIER-2 — no successor charter was left by RA-API:4 (lifecycle gap explicitly documented and preserved as an observed historical condition per A3); substitutes: `prior-tranche.md` + OC/PRE corpus + AGENDA-01 + CRI-1-RULING-01 + TRANCHE COMMISSION RA-FED:5 |
| Lineage | Programme opened AD-REGISTRY-ARCHITECTURE-OPEN-01 (amended AD-REGISTRY-ARCHITECTURE-A1); predecessors RA-CORE:1 (closed AD-RA-CORE-1-REVIEW-01 §7), RA-TAX:2 (closed AD-RA-TAX-2-CLOSURE-01), RA-REL:3 (closed AD-RA-REL-3-CLOSURE-01), RA-API:4 (closed AD-RA-API-4-CLOSURE-01) |
| Successor tranches | None — RA-FED:5 is the final tranche of the programme topology (tranche-map.md; programme-map.md) |

## 2. Governance Rulings (recorded at activation, binding)

| # | Ruling | Content | Source |
|---|---|---|---|
| R-FED-1 | OC-01 constraint set binds | FC-NEUTRAL-1; FP-1..FP-4 prohibited primitives; FH-1/FH-2 principles; FFP-1..FFP-8 authorised primitives; mandatory gates FED-Q1, CL-1..CL-8, MESH-1, CRI-LT-1; gate failure = presumption of rejection | RA-FED:5-OC-01 §7/§8/§9/§11; commission §4 |
| R-FED-2 | OC-01A canonical-representation constraint binds | FR-1 (meaning canonical, encoding optional); FR-2 (one meaning, many encodings); CFR-1..CFR-6; CFR-T1 | RA-FED:5-OC-01A |
| R-FED-3 | OC-01B failure-semantics constraint binds | FG-1..FG-4; FF-1..FF-8; FFT-1..FFT-3; no silent failure, no implicit authority substitution, no synthetic success | RA-FED:5-OC-01B |
| R-FED-4 | FR-CRI-1 locality interaction rule binds | RA-FED:5 may analyse locality/resolution/authority consequences; SHALL NOT disposition CRI-1; implications Recorded + Routed to CRI-1 Reconciliation | RA-FED:5-CRI-1-RULING-01 §3–§5; Authority approval "FR-CRI-1 Binding" |
| R-FED-5 | No candidate assumed | No propagation model (FQ-1) and no federation unit (FQ-2) assumed; AV-1/AV-2/AV-3 unadopted; answers drive architecture, not the reverse | PRE-1 suggested opening position; AGENDA-01 §12; commission §10 |
| R-FED-6 | Non-scope binds | No reopening TM-1/FM-7/TY-8/RL-M/AP-M; no language/runtime/storage/transport/protocol doctrine | Commission §9; OC-01 §3 |
| R-FED-7 | Working-state drift correction discipline | No Silent Correction — Preserve Evidence / Record Drift / Record Correction Point; correction is part of the RA-FED:5 Opening Sequence | A3 determination (verbatim, §5 below) |
| R-FED-8 | Formalisation-ID convention | Doctrine outputs from D-14/D-15/D-16 take FED-x series formalisation IDs | Tranche convention; recorded at activation for uniform use |

Standing deferrals carried (unchanged): CRI-1 (Registry Locality & Resolution) and CRI-2 (Lattice Validation) remain RECORDED, DEFERRED — RA-FED:5 shall remain compatible with future evaluation of both; neither forms part of the acceptance framework (commission §11). CRI-LT-1 (Chorais/Lattice litmus test) is a distinct standing evaluation established by OC-01 §10, adopted here as a mandatory gate — not to be conflated with CRI-1/CRI-2.

## 3. Entry Preconditions Disposition

| # | Precondition | State | Evidence / Resolution |
|---|---|---|---|
| EP-1 | Predecessor tranche closed with preserved evidence | MET | `RA-API-4/session-log.md` §5; AD-RA-API-4-CLOSURE-01 §13/§14; `prior-tranche.md` |
| EP-2 | Charter provenance available | MET (TIER-2) | Lifecycle gap recorded per A3; TIER-2 substitutes consumed (§1 provenance row) |
| EP-3 | Authoritative input set current | MET | R-7 Authoritative Input Set v1 + standing doctrine AP-M/CAP-1/CMP-2/INV-2/INV-4; OC/PRE corpus recorded consistent with adopted doctrine (`prior-tranche.md` §Post-Closure Authority Activity) |
| EP-4 | Programme in inter-tranche state; no active tranche | RESOLVED BY DECISION (A3) | `active-tranche.md` stale (RA-TAX:2-era marker claiming `Status: ACTIVE`) contradicted repository signals (RA-REL-3/ and RA-API-4/ record trees with closure evidence); Authority determined Working-State Drift, approved regeneration within the opening sequence |
| EP-5 | Authority commission issued | MET | `programme-history/AUTHORITY-RA-FED-5-COMMISSION-01.md` — APPROVED TO COMMENCE; §14 COMMENCED |
| EP-6 | Standing pauses compatible with tranche scope | MET | A1 "No Pause Required"; B1–B9 carried in force unlifted; no pause names RA-FED:5 |

Drift observations recorded at opening (observed historical conditions, not corrected here — other tranches' records are out of scope):

- `tests/results/REGISTRY-ARCHITECTURE/` contains only `RA-CORE-1/` and
  `RA-TAX-2/`; results directories for RA-REL:3 and RA-API:4 were not
  created at their transitions. Noted as working-state drift of the same
  class corrected under A3; not repaired by this opening.
- `tranche-map.md` Outputs columns for RA-REL:3/RA-API:4 retain
  programme-map estimates rather than the commissioned deliverables
  (D-8..D-10, D-11..D-13). Retained as programme-map-derived estimates;
  actual deliverables are recorded in each tranche's records.

## 4. Initial Scope & Non-Goals

Scope (commission §8, where evidence supports): advertisement propagation; federation discovery; cross-estate resolution; convergence; visibility models; authority boundaries; federation resolution models; federation failure semantics; federation participation models; mesh participation.

Primary questions (commission §7): FQ-1; FQ-2; FQ-AU-1..4; FQ-AV-1..4.

Deliverables (commission §11): D-14 `registry-federation-model-v1.md`; D-15 `registry-discovery-model-v1.md`; D-16 `registry-convergence-model-v1.md`.

Acceptance framework (commission §12): AC-FED-1..AC-FED-8.

Non-goals (commission §9; OC-01 §3): reopen TM-1/FM-7/TY-8/RL-M/AP-M; define languages, runtimes, storage, transports, specific protocols; disposition CRI-1/CRI-2.

## 5. Opening Record

### A1 — Standing-pause lifts

```text
A1
No Pause Required
```

No standing pause names RA-FED:5. B1–B9 carried forward unlifted
(`prior-tranche.md` §Standing Pauses). Pauses not lifted are restated as
carried forward (DECOR Constraints; active-tranche.md).

### A2 — Opening authorisation

```text
A2
RA-FED:5 COMMENCED
```

adopting TRANCHE COMMISSION RA-FED:5 §14 verbatim:

```text
The Authority determines:

RA-FED:5

COMMENCED

and commissions:

D-14
D-15
D-16

for submission.
```

together with the Authority's closing grant (2026-11-25):

```text
You are authorised to execute the full tranche-open sequence and
regenerate the stale working-state markers as part of that opening, with
the lifecycle gap explicitly documented and preserved as an observed
historical condition rather than silently repaired.
```

### A3 — Per-precondition decisions (verbatim, complete)

```text
Proceed.

Authority determination for A3:

A3

APPROVED


The identified issue is a:

Working-State Drift


and not:

Authority Record Dispute


The authoritative chain remains:

AD-RA-TAX-2-CLOSURE-01

AD-RA-REL-3-CLOSURE-01

AD-RA-API-4-CLOSURE-01

TRANCHE COMMISSION RA-FED:5


and therefore no architectural, programme, tranche, or authority position
requires re-evaluation.

The correction shall be performed under the same discipline already
adopted for the prior-tranche lineage note:

No Silent Correction


The regeneration must:

Preserve Evidence

Record Drift

Record Correction Point


rather than rewriting history.

Accordingly:

active-tranche.md


may be regenerated for:

RA-FED:5


with explicit notation that the previous marker reflected a stale
working-state position originating from the RA-TAX:2 era and was
superseded by subsequent authoritative acts.

Likewise:

tranche-map.md


may be regenerated to reflect:

RA-REL:3
OPENED → CLOSED

RA-API:4
OPENED → CLOSED

RA-FED:5
OPENED


with each corrected entry annotated:

Working-state update missed
at transition;

corrected during
RA-FED:5 opening.


No separate authority act is required.

The correction is part of the:

RA-FED:5 Opening Sequence


and should be recorded inside the tranche-open report and working-state
regeneration notes.

The remaining opening parameters are approved as proposed:

Charter Provenance
APPROVED

A1
No Pause Required

A2
RA-FED:5 COMMENCED

DECOR Anchor

DECOR-REGISTRY-ARCHITECTURE.RA-FED-5

Deliverables

D-14
D-15
D-16

Mandatory Gates

FED-Q1

CL-1..CL-8

MESH-1

CRI-LT-1

FR-CRI-1
Binding


You are authorised to execute the full tranche-open sequence and
regenerate the stale working-state markers as part of that opening, with
the lifecycle gap explicitly documented and preserved as an observed
historical condition rather than silently repaired.
```

Note: the A3 grant names RA-REL:3 and RA-API:4 rows explicitly; the
RA-TAX:2 row (also stale, showing OPENED) was regenerated to CLOSED as
part of the same faithful map regeneration, with the identical annotation
— leaving a known-false row would contradict the A3 determination's
stated authoritative chain (AD-RA-TAX-2-CLOSURE-01) and the No Silent
Correction discipline.

### DECOR anchor

```text
DECOR-REGISTRY-ARCHITECTURE.RA-FED-5
```

### Standing pauses carried forward

B1–B9, in force unlifted (A1: "No Pause Required"). List:
`prior-tranche.md` §Standing Pauses; mirrored in DECOR Constraints and
`active-tranche.md`.

### Transition confidence

```text
Score: 40 (LOW)

Positives: TIER-2 substitute consumed +5; explicit predecessor closure +
ratification evidence +15; verbatim authority grants complete (A1/A2/A3)
+10; all entry preconditions MET or resolved-by-decision with cited
evidence +15; consistent lineage +10. Negative: startup state contradicted
repository signals (stale active-tranche.md / tranche-map.md markers) −15.
Total: 40 (LOW band 30–49).

All lawfulness gates pass independently of score (decoupling rule): no
active tranche (post-correction), predecessor closure evidenced, pauses
compatible (A1), preconditions resolved, authority complete, target record
locations empty prior to creation.
```

### FM-M3 Authority Context Review

Performed after the opening interview and before DECOR generation. The
Authority's opening-approval act supplied context beyond the documentary
record (Working-State Drift classification; No Silent Correction
discipline; lifecycle-gap preservation instruction; parameter approvals
including FR-CRI-1 Binding). Captured informationally under Authority
Context in `active-tranche.md`; non-authoritative, non-scope-creating
(FM-M3). No further context was requested or provided.

## 6. Work Stream & Deliverable Record

| # | Work | Deliverable | Status | Key determinations |
|---|---|---|---|---|
| 1 | Whole-tranche execution (part 1) | D-14 `registry-federation-model-v1.md` | SUBMITTED | FQ-2: FM-A (Node) NOT SUPPORTED as governing model (implementation-facing vocabulary); FM-B (Advertisement) PARTIALLY SUPPORTED as discovery mechanism only; FM-C (Authority Domain) STRONGLY SUPPORTED by doctrine; FM-D (Object) PARTIALLY SUPPORTED, subordinate to Domain authority. **FED-1** — provisional federation unit: Authority Domain (meaning carried by Objects, authority carried by Domains). FQ-1: PM-A/PM-B/PM-C insufficient to select a sole propagated element; **FED-2** — visibility and propagation are architecturally distinct concepts (survives PRE-1/2/3 review); **FED-3** — authority-visibility hypothesis (state remains local, visibility federates) SUPPORTED AS HYPOTHESIS; payload = Authoritative Declared State PARTIALLY SUPPORTED pending D-15/D-16. **FED-4** — provisional boundary model: Authority Boundary = Federation Boundary. Cross-language review: Authority Domain federation survives FED-Q1/CL-1..CL-8. Commission hypotheses: FH-1/FH-2/FH-3/FH-5 SUPPORTED; FH-4 OPEN → D-16. Routed: locality/visibility/resolution implications → CRI-1 Reconciliation per FR-CRI-1 (no disposition); discovery/advertisement/visibility/resolution relationships → D-15; convergence/equivalent-understanding/replica-equality → D-16. Acceptance: AC-FED-1 SUPPORTED; AC-FED-2 PARTIALLY SATISFIED; AC-FED-8 SATISFIED |

| 2 | Whole-tranche execution (part 2) | D-15 `registry-discovery-model-v1.md` | SUBMITTED | FQ-AV-1/2/3 answered. Candidate models: DM-A (advertisement creates visibility), DM-B (discovery creates visibility — REJECTED, observer-dependent), DM-C (resolution creates visibility — REJECTED, collapses INV-4 distinction), DM-D (visibility independent — not adopted, weakly definable). **DIS-1** — discovery consumes visibility, does not create it (INV-4 candidate-selection reasoning); **DIS-2** — advertisements create visibility (AD-1 alignment: visibility is the architectural effect of advertisement); **DIS-3** — resolution creates authority access, not visibility (discovery → candidates; resolution → authoritative state); **DIS-4** — visibility chain: Advertise → Visible → Discover → Resolve → Validate → Invoke; **DIS-5** — Authority Visibility Model: a Domain may expose visibility without exposing authority or transferring state (develops FED-3; SUPPORTED AS WORKING MODEL); **DIS-6** — visibility ≠ discoverability (visibility + discovery rules); **DIS-7** — discoverable ≠ resolvable (candidates vs authoritative state); **DIS-8** — federated discovery model (Domain advertises → visibility → discovery → candidates → authority consultation → authoritative declared state). Cross-language: visibility and authority consultation survive FED-Q1/CL-1..CL-8/MESH-1; runtime-specific discovery fails neutrality. FH-3 now STRONGLY SUPPORTED; FH-4 OPEN → D-16. Routed: locality/visibility/resolution implications → CRI-1 Reconciliation per FR-CRI-1 (no disposition); convergence matters → D-16. Acceptance: AC-FED-3 SUPPORTED; AC-FED-4 PARTIALLY SATISFIED (boundary identified, refinement routed); AC-FED-8 SATISFIED |
| 3 | Whole-tranche execution (part 3, final) | D-16 `registry-convergence-model-v1.md` | SUBMITTED | FH-4 RESOLVED within tranche evidence: convergence candidates CM-A (Replica Equality — NOT SUPPORTED as governing model; replication pressure, weak language neutrality), CM-B (**Equivalent Understanding — SUPPORTED**), CM-C (Authority Agreement — required component, not complete convergence), CM-D (Hybrid — not adopted). **CON-1** replica equality not required; **CON-2** equivalent understanding (equivalent interpretation/resolution/validation/failure outcomes for equivalent declared state; encoding/storage/language/runtime/deployment may differ); **CON-3** authority agreement required component; **CON-4** federation convergence defined; **FO-1..FO-4** outcome classes (Converged / Partially Converged / Non-Converged / Unknown); federation failure framework FF-1..FF-8 typed fail-closed classes (see numbering observation below); **CON-5** failures are conditions not records (OC-01B, INV-3); **CON-6** disagreement is information (FG-3); **CON-7** mesh participation does not imply trust (FG-4). Cross-language: equivalent understanding satisfies FED-Q1/CL-1..CL-8/MESH-1/CRI-LT-1 without shared runtime/storage/implementation. Acceptance: AC-FED-5/6/7/8 SATISFIED |
| 4 | Whole-tranche execution (extension) | D-17 `registry-trust-model-v1.md` | SUBMITTED | Addresses FQ-TR-1 (how authority is conveyed across federation boundaries) and FQ-TR-2 (what provenance must survive federation). Trust candidates: TM-A (visibility implies trust — REJECTED, violates FG-4), TM-B (resolution implies trust — REJECTED, access ≠ legitimacy), TM-C (**Authority Provenance Model — SUPPORTED**), TM-D (local trust — PARTIALLY SUPPORTED: trust determination local, provenance requirements interoperable). **TR-1** trust requires provenance; **TR-2** authority provenance model = Authority Origin + Authority Domain + Lineage + Evidence + Delegation; **PR-1..PR-6** minimum provenance requirements (PR-6 Integrity Requirement specified, not Integrity Mechanism — no crypto/TLS/JWT doctrine per §1 boundary); **TR-3** trust is local, provenance is federated (participant may receive provenance and still refuse trust); **TR-4** federated trust chain extends DIS-4: Advertise → Visible → Discover → Resolve → Verify Provenance → Establish Trust → Validate → Invoke; **TR-5** equivalent understanding requires equivalent provenance evaluation capability, not equivalent trust outcomes (Domain A trusts, Domain B refuses — both examining equivalent provenance). FF-3 (Authority Failure) definition expanded; **FF-9** Provenance Failure and **FF-10** Trust Failure added (typed, fail closed). New conformance tests **CL-9..CL-11** (equivalent provenance context / equivalent authority evaluation / equivalent failure classification) extending OC-01's CL-1..CL-8. Cross-language: provenance and trust evaluation survive FED-Q1/CL-1..CL-8/MESH-1/CRI-LT-1; language-specific trust fails neutrality. Hypotheses (commission §10 scheme): FH-3 SUPPORTED. Routed: authority-source/trust-evaluation/authority-consultation interactions → CRI-1 Reconciliation per FR-CRI-1 (no disposition); Authority Provenance / Trust Gate / Integrity Requirement → future security evaluation if later commissioned. Acceptance: AC-FED-4 FURTHER SATISFIED; AC-FED-6 EXTENDED; AC-FED-8 SATISFIED |

Provenance note: the D-14, D-15, D-16 and D-17 artefact contents were supplied
verbatim by the Authority in-session (2026-11-25) and filed by the
Executor without alteration. D-17 is an extension deliverable supplied by
the Authority beyond the commission §11 set (D-14/D-15/D-16); filed
faithfully, with its commissioned status left for Authority determination.
Acceptance remains a separate Authority act (Submission Review).

Executor observations recorded for Submission Review (no action taken,
no artefact content altered):

- **FF numbering divergence:** D-16 §11 assigns FF-3 = Authority
  Failure and FF-4 = Resolution Failure, and FF-6 = Policy Failure and
  FF-7 = Compatibility Failure, whereas OC-01B §3 assigns FF-3 =
  Federation Resolution Failure, FF-4 = Authority Failure, FF-6 =
  Compatibility Failure, FF-7 = Policy Failure. The class set is
  identical; the ordinal assignment differs between the opening
  constraint act and the submitted deliverable. Left verbatim per
  no-silent-correction discipline; flag for Authority reconciliation at
  Submission Review.
- **Provisional-input chaining:** D-15 §2 and D-16 §2 consume FED-1
  (Provisional) and FED-4 (Provisional) as settled inputs while D-14
  marks them provisional/interim. Dependencies are declared in each
  artefact; noted for review. D-17 §2 likewise consumes FED-1
  (Provisional) and CON-4 as settled inputs.
- **D-17 is out-of-commission:** commission §11 (and §5 A2 verbatim)
  commissions D-14/D-15/D-16 only. D-17 is an Authority-supplied
  extension deliverable filed under the tranche's execution record;
  whether it binds as a commissioned tranche deliverable, and how it
  interacts with the acceptance criteria mapping, is an Authority
  determination at Submission Review. Row 3's "(part 3, final)" label
  is preserved verbatim as a record of the commissioned set at the
  time of filing.
- **FF-9/FF-10 extend the OC-01B failure class set:** OC-01B §3
  establishes FF-1..FF-8 as "opening candidate classes"; D-17 adds
  FF-9 (Provenance Failure) and FF-10 (Trust Failure), typed and
  fail-closed per FG-1/FG-2. Combined with the FF numbering divergence
  above, the full FF ordinal space now requires Authority
  reconciliation (OC-01B §3 ↔ D-16 §11 ↔ D-17 §11).
- **CL-9..CL-11 extend OC-01's conformance framework:** OC-01 §8
  establishes CL-1..CL-8; D-17 §13 adds CL-9 (Equivalent Provenance),
  CL-10 (Equivalent Authority Reading) and CL-11 (Equivalent Failure
  Classification). Binding status of the extensions is an Authority
  determination; recorded here as submitted content only.
- **TR-4 / INV-2 relationship:** D-17 §9 places Verify Provenance and
  Establish Trust between Resolve and Validate in the federated chain,
  extending DIS-4. INV-2's gate chain (including Trust At Use / Access
  gates) already exercises trust at invocation time. The relationship
  between the TR-4 placement and the INV-2 gate chain is recorded for
  Authority reconciliation; not adjudicated by the Executor.

## 7. Submission Review Determination

**AD-RA-FED-5-SUBMISSION-01** — Registry Federation Submission Review —
received 2026-11-25, EFFECTUAL UPON ISSUE. Filed verbatim at
`programme-history/AUTHORITY-AD-RA-FED-5-SUBMISSION-01.md`.
Determination content is recorded by reference; the summary below is
 Executor bookkeeping, not a re-determination.

### Deliverable dispositions

| Deliverable | Disposition |
|---|---|
| D-14 `registry-federation-model-v1.md` | RECEIVED — PROVISIONALLY ACCEPTED (pending closure review) |
| D-15 `registry-discovery-model-v1.md` | RECEIVED — ACCEPTED |
| D-16 `registry-convergence-model-v1.md` | RECEIVED — PROVISIONALLY ACCEPTED (pending closure review) |
| D-17 `registry-trust-model-v1.md` | RECEIVED — ACCEPTED AS COMMISSION EXTENSION (enters review scope as a valid tranche deliverable; WF-TR1 determines it addresses a material architectural gap not adequately covered by D-14/D-15/D-16 alone) |

### Findings dispositions

- **WF-FED1** FED-1 (Authority Domain federation unit) — SUPPORTED, PROVISIONALLY ACCEPTED pending closure review; consistent with TM-1 / AD-1 / AP-M.
- **WF-FED2** FED-2 (Visibility ≠ Propagation) — ACCEPTED; materially supported by evidence.
- **WF-FED3** FED-4 (Authority Boundary = Federation Boundary) — PROVISIONALLY ACCEPTED pending closure review.
- **WF-DIS1** visibility chain (Advertise → Visible → Discover → Resolve → Validate → Invoke) — ACCEPTED as an evidenced discovery model.
- **WF-DIS2** Visibility ≠ Discoverability and Discoverability ≠ Resolution — ACCEPTED.
- **WF-DIS3** DIS-5 (Authority Visibility Model) — WORKING MODEL ACCEPTED, subject to closure confirmation.
- **WF-CON1** Replica Equality not supported as governing convergence principle — ACCEPTED.
- **WF-CON2** CON-2 (Equivalent Understanding) — PROVISIONALLY ACCEPTED pending closure review as leading convergence model.
- **WF-CON3** Authority Agreement as required component, not complete definition — ACCEPTED.
- **WF-TR2** TR-1 (Trust Requires Provenance) and TR-2 (Authority Provenance Model) — ACCEPTED.
- **WF-TR3** Trust is local / Provenance is federated — PROVISIONALLY ACCEPTED pending closure review.
- **WF-TR4** Provenance ≠ Trust — ACCEPTED.
- **RF-1** Failure Registry Numbering (OC-01B ↔ D-16 ordinal divergence) — confirmed as Registry Numbering Divergence, not Architectural Divergence; ROUTED TO CLOSURE RECONCILIATION.
- **RF-2** Trust Gate Placement (INV-2 ↔ TR-4 integration question) — ROUTED TO CLOSURE RECONCILIATION.

### Compliance and criteria

- **Locality ruling compliance (FR-CRI-1):** COMPLIANT — tranche analysed locality but did not disposition CRI-1.
- **Commission hypotheses (§10 scheme):** FH-1, FH-2, FH-3, FH-5 SUPPORTED; FH-4 RESOLVED — Equivalent Understanding SUPPORTED.
- **Acceptance criteria:** AC-FED-1 SUPPORTED; AC-FED-2 PARTIALLY SATISFIED; AC-FED-3..AC-FED-8 SATISFIED.
- **Authority assessment:** RA-FED:5 transformed the federation problem from communication into Authority / Visibility / Discovery / Convergence / Trust; strongest evidential findings: Visibility ≠ Propagation, Equivalent Understanding > Replica Equality, Provenance ≠ Trust. No fundamental architectural contradiction identified.
- **Tranche status:** SUBMISSION REVIEW COMPLETE. Authority position: FEDERATION ARCHITECTURE SUBSTANTIALLY VALIDATED. Next authority event: AD-RA-FED-5-CLOSURE-01.

### Executor notes

- The Submission Review resolved the out-of-commission question recorded in §6: D-17 is ACCEPTED AS COMMISSION EXTENSION and enters review scope as a valid tranche deliverable.
- The FF numbering divergence recorded in §6 was confirmed by RF-1 as a Registry Numbering Divergence (not architectural); its final ordinal resolution is routed to closure reconciliation, not yet executed.
- The TR-4 / INV-2 relationship recorded in §6 was confirmed by RF-2 as a reconciliation matter for closure.
- Executor executed no architectural, acceptance, or reconciliation act; all dispositions above are quoted from AD-RA-FED-5-SUBMISSION-01.

### Reconciliation record — RA-FED:5-RF-1-RF-2-RECONCILIATION-01

Received 2026-11-25 prior to closure. Filed verbatim at
`programme-history/AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01.md`.
Resolves both items routed by AD-RA-FED-5-SUBMISSION-01 §8:

- **RF-1 (Failure Registry Numbering) — RESOLVED.** The Authority
  confirms the OC-01B ↔ D-16 divergence is ordinal only, with no
  semantic divergence, and adopts **FR-CAN-1 (Canonical Failure
  Registry)**: the semantic meaning of a failure class is
  authoritative; ordinals are secondary. Canonical numbering
  established as FF-1 Advertisement, FF-2 Discovery, FF-3 Authority,
  FF-4 Resolution, FF-5 Convergence, FF-6 Compatibility, FF-7 Policy,
  FF-8 Governance, FF-9 Provenance, FF-10 Trust. D-16 and D-17 shall
  be interpreted using the canonical registry. This resolves the FF
  numbering divergence and FF-ordinal-space observations recorded in
  §6 and the RF-1 executor note above.
- **RF-2 (Trust Gate Placement) — RESOLVED.** The apparent INV-2 ↔
  TR-4 tension is resolved through **TR-LAYER-1 (Trust Is Layered)**:
  Trust Layer A (Authority Trust — may this authority be accepted?
  established through TR-1..TR-4) is distinct from Trust Layer B
  (Use Trust — may this capability be used? established through
  INV-2). TR-4 does not replace INV-2; it extends federation
  architecture upstream of INV-2. Integrated validation flow
  established: Advertise → Visible → Discover → Resolve → Verify
  Provenance → Authority Trust → Type Match → Capability →
  Compatibility → Use Trust → Access → Invoke. Equivalent
  understanding requires equivalent Authority Trust evaluation but
  not equivalent Use decisions; local policy remains sovereign. This
  resolves the TR-4 / INV-2 relationship observation recorded in §6.
- **Closure inputs recommended:** FR-CAN-1, TR-LAYER-1, RF-1 RESOLVED,
  RF-2 RESOLVED — recommended for incorporation into
  AD-RA-FED-5-CLOSURE-01.
- The Executor filed and recorded this memorandum; it executed no
  independent reconciliation act. Both resolutions are Authority acts,
  quoted by reference.

## 8. Closure Determination

**AD-RA-FED-5-CLOSURE-01** — Registry Federation Closure Determination —
received 2026-11-25, EFFECTUAL UPON ISSUE. Filed verbatim at
`programme-history/AUTHORITY-AD-RA-FED-5-CLOSURE-01.md`. Determination
content is recorded by reference; the summary below is Executor
bookkeeping, not a re-determination.

### Deliverable dispositions (final)

| Deliverable | Closure disposition |
|---|---|
| D-14 `registry-federation-model-v1.md` | ACCEPTED |
| D-15 `registry-discovery-model-v1.md` | ACCEPTED |
| D-16 `registry-convergence-model-v1.md` | ACCEPTED |
| D-17 `registry-trust-model-v1.md` | ACCEPTED AS COMMISSION EXTENSION |

### Adopted findings (now standing doctrine unless displaced by future explicit Authority action)

- **FED-1** ADOPTED — Authority Domains are the federation participants;
  federation is an interaction between authority domains, not between
  runtimes, nodes, processes or transports.
- **FED-2** ADOPTED — Visibility ≠ Propagation.
- **FED-4** ADOPTED — Authority Boundary = Federation Boundary.
- Visibility chain (Advertise → Visible → Discover → Resolve → Validate
  → Invoke) ADOPTED as the foundational discovery chain.
- **WF-DIS2** ADOPTED — Visibility ≠ Discoverability; Discoverability ≠
  Resolution.
- **DIS-5** ADOPTED — Authority Visibility Model: federation may expose
  visibility without transferring authority or authoritative state.
- **WF-CON1** REJECTED — Replica Equality is not the governing
  convergence model.
- **CON-2** ADOPTED — Equivalent Understanding: equivalence of
  Interpretation / Resolution / Validation / Failure Outcomes, but not
  of Storage / Runtime / Representation / Encoding.
- **CON-3** ADOPTED — Authority Agreement as a required component of
  convergence.
- **TR-1** and **TR-2** ADOPTED — Trust Requires Provenance; Authority
  Provenance Model.
- **TR-3** ADOPTED — Trust is Local; Provenance is Federated.
- **WF-TR3** ADOPTED — Provenance ≠ Trust.
- **FR-CAN-1** ADOPTED as standing federation doctrine (RF-1 RESOLVED) —
  canonical failure registry FF-1 Advertisement, FF-2 Discovery, FF-3
  Authority, FF-4 Resolution, FF-5 Convergence, FF-6 Compatibility,
  FF-7 Policy, FF-8 Governance, FF-9 Provenance, FF-10 Trust; semantic
  meaning authoritative, ordinals secondary. Resolves the §6 FF
  numbering divergence.
- **TR-LAYER-1** ADOPTED as standing doctrine (RF-2 RESOLVED) —
  Authority Trust (Layer A, via provenance evaluation, TR-1..TR-4) and
  Use Trust (Layer B, via INV-2) are distinct layers. Integrated
  federation flow ADOPTED: Advertise → Visible → Discover → Resolve →
  Verify Provenance → Authority Trust → Type Match → Capability →
  Compatibility → Use Trust → Access → Invoke; extends and does not
  replace INV-2. Resolves the §6 TR-4 / INV-2 observation.

### Compliance, criteria and programme position

- **FR-CRI-1:** COMPLIANT — locality analysed, CRI-1 not dispositioned.
- **Commission hypotheses (§10 scheme):** FH-1/FH-2/FH-3/FH-5
  SUPPORTED; FH-4 RESOLVED — Equivalent Understanding ADOPTED.
- **Acceptance criteria (final):** AC-FED-1..AC-FED-8 all SATISFIED
  (AC-FED-2 raised from PARTIALLY SATISFIED at submission: federation
  concerns Authoritative Declared State expressed through
  Visibility/Discovery/Resolution relationships).
- **Carried matters:** CRI-1 (Registry Locality & Resolution) and CRI-2
  (Lattice Validation) remain RECORDED, DEFERRED; neither is
  dispositioned by this closure.
- **Programme position (§14/§19):** five established architectural
  layers — Registry Core (What Participates?), Registry Taxonomy (How
  Participation Is Organised?), Registry Relationships (How
  Participation Connects?), Registry API Architecture (How Participation
  Is Exercised?), Registry Federation (How Participation Crosses
  Authority Boundaries?). RA-CORE:1, RA-TAX:2, RA-REL:3, RA-API:4,
  RA-FED:5 — all CLOSED.
- **Tranche status:** CLOSED. Authority position: REGISTRY FEDERATION
  ESTABLISHED. Programme effect: FIVE-LAYER REGISTRY ARCHITECTURE
  ESTABLISHED. Programme state: POST-PROGRAMME. Next authority event:
  Programme Reconciliation Review.

### Closure flow shape (recorded, per No Silent Correction)

The closure was executed on the RA-TAX:2 / RA-REL:3 / RA-API:4 precedent
(session log + verbatim authority record + `prior-tranche.md`
regeneration as successor-input stand-in + tranche-map update), not the
full `fugue-tranche-closure` v1.1 package. Recorded reasons: (a) the
v1.1 mandatory input-contract artefacts (reconciliation-report.md,
ratification-record.md, capability assessment) were never produced for
tranches 2–5 — a lifecycle condition already recorded in the RA-API:4
closure `prior-tranche.md`; (b) the programme is POST-PROGRAMME — no
successor tranche exists, so no SUCCESSOR_INPUTS/SUCCESSOR_TRANCHE_CHARTER
was generated; carried matters route to the Programme Reconciliation
Review instead; (c) explicit closure authority exists
(AD-RA-FED-5-CLOSURE-01 §17). State-evidence preservation copies were
not produced for RA-FED-5 (consistent with tranches 2–4); tranche-local
working-state artefacts (active-tranche.md, initial-decor.md,
startup-report.md, tranche-decor.md, tranche-open-report.md) were
**not deleted** — retirement of state is deferred to the Programme
Reconciliation Review, which was not part of this closure's granted
authority. `active-tranche.md` was updated to CLOSED to prevent a
recurrence of the working-state drift observed and corrected at
RA-FED:5 opening (A3).

### Executor notes

- The Executor filed AD-RA-FED-5-CLOSURE-01 verbatim, recorded this §8,
  regenerated `prior-tranche.md` (RA-FED:5 closure snapshot,
  POST-PROGRAMME), updated `tranche-map.md` (RA-FED:5 → CLOSED) and
  updated `active-tranche.md` (ACTIVE → CLOSED). No architectural,
  acceptance, or reconciliation act was executed by the Executor; all
  dispositions above are quoted from AD-RA-FED-5-CLOSURE-01 and
  RA-FED:5-RF-1-RF-2-RECONCILIATION-01.
- Deliverable files in `RA-FED-5/` retain Status: SUBMITTED headers;
  acceptance lives in this session log and the authority records
  (programme-history), per the standing filing pattern.
