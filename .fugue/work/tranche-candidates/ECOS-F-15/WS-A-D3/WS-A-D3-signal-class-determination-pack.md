# WS-A-D3 — Signal Class Determination Pack

<!-- RETIREMENT METADATA (ADDENDUM-03 §5 — additive only, content unaltered) -->
<!-- Status: HISTORICAL-CANDIDATE (CA-15-4: ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE) -->
<!-- Superseded By: Tranche-15-Understanding-Realisation/WS-A-D3-signal-class-determination-pack.md (Authoritative Signal Baseline) -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-03; dispositioned by AUTHORITY-ECOS-F-15-D3-DISPOSITION-01 (DG-05 CLOSED) -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Authority status: PROVENANCE ONLY — do not use as authoritative reference -->

**Parent Act:** AUTHORITY-ECOS-F-15-WS-A-D3-COMMISSION-01
**Gate:** DG-05 Signal Class Gate (AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-01)
**Status:** DISPOSITIONED — DG-05 CLOSED by AUTHORITY-ECOS-F-15-D3-DISPOSITION-01 (DP-S1=B, DP-S2=B, DP-S3=A, DP-S4=B, DP-S5=B, DP-S6=B — all pack recommendations adopted; SIG-10 Signal Stratification, SIG-11 authority-line reconciliation rule for shared-understanding vs IA-05/ACA-09, SIG-12 structural-gap routing to WS-B/WS-D; G-4 semantics resolved but corpus finding remains open pending the COND-DS-C corpus change act). Ratified as RC-15-4 (Authoritative Signal Baseline) by AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-02. Work product remains uncommitted pending its own grant.
**Date:** 2026-12-03
**Evidence classification:** All findings carry citations (file + locator). All verbatim quotations in this pack were re-verified against the cited source this session. Where the corpus is silent this is stated as SILENT — never inferred into existence. Analyst recommendations are labelled RECOMMENDED and remain subject to Authority determination.

**Scope cautions carried from the surveys:**

- **IR-1 mischaracterisation risk — corrected up front.** IR-1 is NOT a "no such class exists" refusal rule. IR-1 is ADR-0140 Determination 4 rule 1 (L575–585): "**every contracted object carries exactly one canonical identifier of the grade its owning ADR ratifies**." It is an *identity discipline* rule. The `UNRESOLVED (IR-1)` SIGNAL refusal observed in the realised estate arises from a *different* mechanism: the Registry Seam designation rule ("a registry-mode designation resolves if and only if it exactly names a register-declared class identity under the pinned revision" — `lattice/contracts/register.yaml` `registry_seam.designation_rule` L416–424) plus the closed inventory posture of ADR-0140 Determination 2 D2-5 ("**the inventory is closed: a new class enters only by ratification of an ADR granting it record status** followed by an amendment to this record or by the derivation rule itself" — L451–457) plus the fact that Register Revision 14 declares no SIGNAL class. Conflating IR-1 with class-nonexistence is the single largest interpretive trap in this determination and every citation below is written to avoid it.
- **Two distinct "G-4" namespaces exist.** The signal gap is the DS-corpus honest-gap register entry G-4 ("No Signal record class (SM-14-D-1 posture)"). A different, unrelated G-4 exists in the F14-4-d1 namespace (weak-reference verification). They are never conflated in this pack. The same two-namespace caution applies to G-6 (already recorded in the D1 pack).
- **PSU-003 does not exist.** The platform-decisions estate contains PSU-001, PSU-002 and PSU-004 through PSU-008. No PSU-003 file exists. Any citation to PSU-003 in prior working material is a citation error.
- **The signal-class taxonomy locus is IA-05 §11, NOT shared-understanding.** The nine-signal example set and the five-family semantics (Usage/Prominence/Reference/Co-occurrence/Attribution) live exclusively in `IA-05-understanding-and-evaluation-contract.md` §11. The shared-understanding estate is internally unreconciled on Understanding Signals: `understanding-model.md` §16 omits them entirely, while the foundations and ontology estates (C-R7, ontology C-R1) name Understanding Signals as a third output class of the Understanding Event. This is recorded here as a **documented discrepancy** — it is not silently resolved.
- **ED-31/ED-32 provenance.** ED-31 (`chorais/.fugue/future/ED-31-stimulus-surface-reinforcement-and-memory-telemetry.md`) is a **FUTURE CONCERN record (Unresolved, Not Scheduled)** living outside the F:15 governing corpus proper. It is cited in this pack as programme testimony with that status — never as ratified doctrine.
- **D13 and D1 interactions are binding.** AUTHORITY-ECOS-F-15-D13-DISPOSITION-01 (DG-01 closed) and AUTHORITY-ECOS-F-15-D1-DISPOSITION-01 (DG-02 closed; DP-C=B, DP-D=A, DP-E=A, DP-G=A, DP-H=A; MUT-8 issued) constrain this determination directly; the interactions are flagged inline.

---

## D3-D1 — Signal Corpus Review

### D3.1 The five-concept stratification (verified)

The commission's mandatory reconciliation names five concepts: IA-06 Observation Stimuli, ST-9 Trigger Stimuli, Understanding Signals, Reinforcement, Memory Telemetry. The corpus does not present them as one concept; it presents them as **five separately-owned, separately-graded, non-unified constructs**. The verified stratification:

| Concept | Locus | Ratified posture (one line) | Record status |
|---|---|---|---|
| IA-06 Observation Stimuli | IA-06 Stimulus Surface Contract | Immutable, identity-bearing, **transient** observations that never modify knowledge | Not on the ADR-0140 inventory; no register class; no admission contract |
| ST-9 Trigger Stimuli | Tranche-9 `ECOS-F-9-3-d1-stimulus-specification.md` | Closed seven-class machinery-input space with typed identity and closed consumption rules | **No register class** — materialises as ECOS-LIFECYCLE records per SCR-9-2 |
| Understanding Signals | IA-05 §11; carried on FA-UNDERSTANDING descriptive block | Carriage-only descriptive content expressing usage semantics, never governance | Field-encoded (not a record); catalogue open (IA-05-O2) |
| Reinforcement | IA-07/IA-08 evidence vocabulary; FF-EVOLUTION contract | An evidence-type string, recorded-not-enumerated | Evidence-vocabulary value; never a record class |
| Memory Telemetry | SILENT as a term; distributed across ratified read-only signal surfaces | Informal, deliberately deferred (F12-FC2) | No concept, no record, no contract field by that name |

### D3.2 IA-06 Observation Stimuli — the transient observation plane

**Posture — immutable observation (§3.1 L135–136, VERBATIM):**

> "A Stimulus Event is an immutable observation."

**Findings — transient by design (IA-06.13 L683–684, IA-06.14 L687–688, VERBATIM):**

> "Stimulus Events are transient observations and are not intended to function as durable behavioural history."
> "Persistence of behavioural history, aggregates or evolution evidence is the responsibility of Knowledge Evolution consumers."

**Boundary — §11.3 (L567–568) "Stimulus Events shall not directly modify:"** Assertions, Relationships, Engrams, Confidence, Trust, Maturity (AC14 — Observation Boundary; AC21–23 deny Evolution State, Evidence and Candidate materialisation). Magnitude is not Importance, Trust, Confidence or Truth. The contract carries 23 acceptance criteria and **zero implementation** — the stimulus plane is candidate-grade (confirmed by ADR-0150 posture clause (g): "**IA-06 and IA-08 remain candidate-grade** implementation-architecture candidates (TF-7 discipline); no determination rests on either as doctrine." — L666–674).

**Persistence posture:** IA-06-O3 — persistence is implementation-defined; IA-06.14 assigns durable-history responsibility to Knowledge Evolution consumers. IA-07 §15.4 records the consuming posture: evolution should persist meaningful state rather than raw observation streams.

### D3.3 ST-9 Trigger Stimuli — the machinery plane

Tranche-9 specifies a **closed seven-class stimulus space** (§1 L28–37, VERBATIM):

| Class | Definition | Origin |
|---|---|---|
| **ST-9-1** — Schedule-Due Stimulus | Emitted when a schedule condition (D-2 SCH-9-1) evaluates true over certified state | Schedule evaluation |
| **ST-9-2** — Projection-Observation Stimulus | Emitted when a projection surface (D-3 PRJ-9-1) exposes an observation meeting a declared observation condition | Projection maintenance |
| **ST-9-3** — Review-Instance Stimulus | Emitted when a review instance (D-3 RVW-9-1) is opened or reaches an evaluation point | Review machinery |
| **ST-9-4** — Lifecycle-Event Stimulus | Emitted by a certified lifecycle event record (RI-4) meeting a declared trigger condition | Certified lifecycle records |
| **ST-9-5** — Upstream-Process Stimulus | Emitted by certified upstream runtimes through their recorded output surfaces | Certified :7:3 foundations |
| **ST-9-6** — External-Origin Stimulus | A signal of declared external origin, admissible only after origin attestation and only for classes declared externally consumable | Outside the certified estate |
| **ST-9-7** — Replay-Triggered Stimulus | Emitted by an authorised replay operation re-invoking a pinned prior request context | Replay operations |

Typed identity is SIF-9-1..6 (class tag, origin reference, subject reference, emission instant, correlation, idempotency key). Consumption is fail-closed — **SCR-9-2 (L107–112, VERBATIM):**

> "Handling an admissible stimulus SHALL produce exactly one of: (a) a REVAL request, (b) a lifecycle record (RI-4), (c) both, or (d) a typed failure record (RO-5 posture). No other effect exists."

**Record posture — machinery-encoded, not a register class:** stimuli materialise as ECOS-LIFECYCLE records; the Record Kind vocabulary is closed at six values with `STIMULUS-RECORD` first among them (`f-ecos-reeval.yaml` L328–333; invariant INV-9-L2 L405–406). ST-9 is implemented (`lattice/internal/lifecycle/stimulus.go`). **Zero cross-references exist between the IA-06 and ST-9 estates** — they are separate planes with separate vocabularies, by construction.

### D3.4 Understanding Signals — the carriage-only interpretive plane

IA-05 §11 is the only ratified taxonomy locus. **§11.2 Signal Principle (L612–614, VERBATIM):**

> "Signals describe utilisation."
> "Signals do not directly modify Knowledge."

**§11.3 Example Signals (L622–636, VERBATIM list):**

```text
AssertionSelected
AssertionUsed
AssertionCentralToInterpretation

RelationshipUsed
RelationshipCentralToInterpretation

EngramReferenced
EngramExpanded

CoOccurrenceObserved

InterpretationSupport
```

**§11.4 Signal Semantics (L642–656, VERBATIM):**

> Signals express:
>
> ```text
> Usage
> Prominence
> Reference
> Co-occurrence
> Attribution
> ```
>
> not:
>
> ```text
> Mutation
> ```

IA-05-AC11 (Signal Isolation) holds the isolation acceptance criterion. The catalogue is explicitly open — **IA-05-O2 (L978–979, VERBATIM):** "The full Understanding Signal catalogue remains open."

**Carriage reality in the realised estate:** the FA-UNDERSTANDING descriptive block carries "Understanding Results / Candidates / Signals (ACA-09 D-1) — descriptive content only, never governance" (`f-ecos-understanding.yaml` L28–30), with a `Understanding Signals` field (Sequence, zero-or-more, "descriptive signal content only (ACA-09 D-1)" — L126–141). **FA-UNDERSTANDING-EVENT carries no signal field at all.** The output-class position is held by ADR-0123 ACA-09 D-2 (L1631–1653, VERBATIM):

> "An Understanding Event does not guarantee production of an Engram. An Understanding Event produces:
>
> ```text
> Understanding Results
> Understanding Candidates
> Understanding Signals
> ```
>
> Engram Construction is a separate, subsequent stage consuming Understanding Results…"

**No field exists on FA-UNDERSTANDING-EVENT to carry the third output class it is declared to produce.** This is a structural gap, not a semantic one — D1 DP-D=A persists Understanding Events as immutable records, so the signal carriage question is live for WS-B/WS-D contract work, not for this determination's ontology.

**Corpus discrepancy (recorded, not resolved):** shared-understanding `understanding-model.md` §16 omits Understanding Signals as an output class, while foundations C-R7 and ontology C-R1 name them. IA-05 §11 and ACA-09 D-2 (the superseding authority for the output model) both carry them. The ADR/IA line of authority is the one in force.

### D3.5 Reinforcement — an evidence vocabulary, never a record

Reinforcement appears as: an IA-08 §13A Maturity Evidence `evidenceType` example; an IA-07 input class fed by `supportingEvolutionEvidence` references; an FF-EVOLUTION stability-signal field value. The contract is explicit that no closed set is ratified — `ff-evolution-maturity-dissonance.yaml` L517–524 (VERBATIM):

> "non-empty scalar text naming the stability-signal class the evidence records (IA-08 §13A.3 evidenceType; example value Reinforcement). **No closed enumeration is ratified** — the maturity input and evidence lists are open (IA-08 §4.2, §4.3) and IA-08-AC20 accepts 'or equivalent' stability signals; the value is recorded-not-enumerated and minting a closed set would exceed enumeration authority (ADR-0140 D-6; ACA-10 discipline)."

Supporting ADR positions: ADR-0122 D2 names reinforcement as an engram-divergence mode; ADR-0132 D3 ratifies `supports`/`corroborates` relationship semantics for corroboration. Reinforcement is a **vocabulary value inside durable, immutable evidence records** — the evidence record has record status; the reinforcement signal does not.

### D3.6 Memory Telemetry — the term is corpus-silent; the nearest ratified constructs are formalised elsewhere

**"Memory Telemetry" as a term occurs in no IA, PSU or ADR file (verified corpus-wide).** The nearest ratified constructs are:

- **FC-LIFECYCLE-STATE-RECORDS `Observed Signals`** (`fc-lifecycle-preservation.yaml` L85–102): a read-only structured field whose families are limited to the ADR-0136 D-1 ratified read-only set — "usage signals (last used, last referenced, last traversed), confidence signals (confidence decline under the ADR-0117 doctrine), relationship signals (relationship decline under the ADR-0118 doctrine) and governance signals (supersession, contradiction pressure per ADR-0132 read-only, governance status, review age)". The notes (L98–102, VERBATIM): "**Signal formality is deliberately deferred** — the D-1 signal set is informal pending F12-FC2's future vitality standards (ADR-0136 F-5; monitoring item O-4). The four-family set itself is ratified and is not extended here."
- **ADR-0131 Discovery Telemetry** resolving observations to ratified record surfaces (Analytics Observation Records).
- **F5-FC1 Memory Reinforcement** — a future concern, Open.

The deferral that produced this posture was deliberate (F12-FC2 dependency), and its scope is formality — the four-family set is ratified.

### D3.7 The ADR corpus posture — signals appear only as read-only input nouns

Across the ADR estate, signals are consumed, never admitted things:

- **ADR-0136 D1** (L372–384): the four-signal-family read-only table, and the posture (VERBATIM): "**signals are inputs** — signals drive review candidacy; they never directly change Fact Status, visibility outcomes, trust, acceptance or authority — the only lifecycle consequence of decay is review candidacy."
- **ADR-0138 D7** (L980–990): "Not A Lifecycle Signal — no metric is or becomes a lifecycle signal; **the nine-signal set is closed (ADR-0136)**." D12 (L1489–1499): health "never is, becomes or manufactures a lifecycle signal."
- **ADR-0132 D4**: closed trigger set (Import, Node Reconnection, Explicit Submission, Governance Initiation, Understanding Events) and a closed negative set — closure discipline, amendment-only.
- **ADR-0128**: no-tenth-surface rule; novelty/popularity are never acceptance, trust, promotion or quality signals.
- **ACA-09 D-6 record-status grant skipped the Stimulus Event.** The grant conferred record status on exactly seven F-F classes (Evolution State, Evidence and Candidate × three grades). The IA-07 flow's upstream Stimulus Event was deliberately not included. **ADR-0140 IR-3 confirmation (L1544–1552, VERBATIM)** states the consequence precisely: "an Evolution State, Maturity Evidence or Dissonance Evidence record refers to **its stimulus, observations, engrams and referenced artefacts by typed reference**; content is never embedded in place of a reference." The stimulus is a *referenced* thing, not a *contracted* thing.

### D3.8 The realised estate answer — what a signal is today

A signal entering the realised estate today takes one of exactly two forms:

1. **Operator plane:** an operator-captured FA-ASSERTION. `lattice lookup -class SIGNAL` → `UNRESOLVED (IR-1): class "SIGNAL" is not a declared register class` — demonstrated SM-14-D-1 and recorded as LS-6 (DS-corpus honest-gap register G-4, L58–68, VERBATIM row): "No Signal record class (SM-14-D-1 posture) | Signals enter as first-class objects | `lattice lookup -class SIGNAL` → `UNRESOLVED (IR-1)`… signals enter as operator-captured assertions."
2. **Machinery plane:** an ECOS-LIFECYCLE STIMULUS-RECORD consumed under SCR-9-2 closed handling rules.

The gap is routed and open: **WTW-10-R3** (`ECOS-F-14-4-review-report.md` §8 L216–226, VERBATIM extract): "Recommended additions to carry alongside (from WTW-2, D11 gaps and corpus negatives): … **Signal class disposition (IR-1)** … Each addition is a routed governance item, not silently inherited scope." WTW-10-R3 is tracked under COND-RC-1. The routing text lives in the F14-4 review report §8 — the F:14 closure disposition §5 and ADDENDUM-03 are silent on it.

### D3.9 The lossy-delivery question — the corpus has already answered where fidelity binds

Knowledge-foundations C-R8 records the tension between lossy stimulus delivery (IA-06 plane) and evidence auditability (IA-08 §17.3; IA-08.14 "No assessment may occur without traceable supporting evidence") as an accepted design risk pending any future evidence-chain doctrine. But three independent corpus positions collectively resolve the binding point:

1. **IA-06.14** — persistence of behavioural history is the responsibility of Knowledge Evolution consumers.
2. **IA-07 §15.4** — evolution persists meaningful state, not raw observation streams.
3. **ACA-09 D-6 + IR-3** — the downstream evidence records received record status; the upstream stimulus was deliberately left outside the contract, referenced by typed reference.

Together these establish: **fidelity binds at the evidence layer, not the stimulus layer.** ADR-0150 LD-3.3 (L209–217, VERBATIM) makes the remaining obligation explicit: "The C-12 subject — the fidelity contract between lossy stimulus delivery (IA-06 plane) and evidence-derived maturity transitions (IA-08 plane) — is a **REALISATION-GRADE design obligation**, not an architecture gap." The obligation lands on WS-D (Fidelity Contract is a named WS-D scope item in the commission).

### D3.10 Programme testimony (cited with status, not doctrine)

**ED-31** (`chorais/.fugue/future/ED-31-stimulus-surface-reinforcement-and-memory-telemetry.md`, FUTURE CONCERN — Unresolved, Not Scheduled): "What constitutes a Stimulus? **Unanswered** — no definition exists anywhere in the corpus" (§6.2 L294–304), with the pre-recorded anti-pattern boundary (§7 L333–337, VERBATIM): "a future Stimulus Surface must not become a Registry authority, a Knowledge artefact class, a Governance authority, a ranking surface (ADR-0128), or an observation construct outside source-anchoring (ADR-0131/0138), and must not reassign lifecycle, placement or governance ownership." ED-31 is programme testimony supporting the stratified posture below; it confers no authority. F:12 also quarantined `concept:signal` outside its scope (TR-9).

### D3.11 PSU-008 — the platform posture on post-creation signals

**PSU-008.18 (L683–689, VERBATIM):**

> "Understanding maturity, confidence, trust, priority and decay may be influenced by signals generated after an Understanding artefact is created."

**PSU-008.18 continuation (L693–704):** these signals "are distinct from Knowledge, Registry Artefacts, Governance Artefacts and represent observations about artefact usage and interaction." **PSU-008.19 (L711–715):** "The platform may require a Stimulus Surface through which usage, challenge, corroboration, retrieval and similar signals can be communicated." PSU-008 is a platform-decision record: it *permits* post-creation signal influence but does not create record classes or mechanisms — and it is bounded by the D13 binding rule (confidence participates, never decides) and ADR-0128's no-tenth-surface rule.

---

## D3-D2 — Signal Lifecycle Model (per concept)

The corpus supplies four distinct lifecycle shapes; no unified shape exists or is declared.

**IA-06 Observation Stimuli:**
Emission → immutable observation created at the stimulus surface → delivery to declared consumers → consumption → **downstream materialisation is the consumer's responsibility** (IA-06.14). The event itself may be transient (IA-06.13, IA-06-O3). Retention is implementation-defined. Termination: not specified (SILENT on stimulus expiry).

**ST-9 Trigger Stimuli:**
Emission (one of seven closed classes, SIF-9-1..6 typed identity) → admissibility evaluation (SA-9-1..7) → closed handling (SCR-9-2: exactly one of REVAL request / lifecycle record / both / typed failure) → materialisation as ECOS-LIFECYCLE records. The machinery record is durable; the stimulus concept itself has no register existence. Termination: consumption is terminal per SCR-9-2's closed output set.

**Understanding Signals:**
Emission by an Understanding Event (ACA-09 D-2 third output class) → carriage on the FA-UNDERSTANDING descriptive block (`f-ecos-understanding.yaml` Understanding Signals field) → read-only consumption → no direct knowledge modification (IA-05 §11.2, §11.4: express usage semantics, not mutation). Termination: carried content persists with its carrying record; no independent signal lifecycle exists. **Structural gap:** FA-UNDERSTANDING-EVENT has no signal carriage field despite being the declared producer.

**Reinforcement:**
Not an emitted thing — a recorded evidence-type value. Lifecycle: it exists inside an immutable Maturity Evidence record from admission; its lifecycle is the evidence record's lifecycle (admission → retention; no mutation per DP-G candidates-only model).

**Memory Telemetry:**
No lifecycle — the term is silent; the ratified four-family Observed Signals field is read-only observation content inside lifecycle state records, with formality deferred to F12-FC2.

---

## D3-D3 — Signal Ownership Model

Ownership is already stratified by the corpus; this pack proposes ratifying the stratification rather than unifying it:

| Concept | Owner | Governance locus |
|---|---|---|
| IA-06 Observation Stimuli | Stimulus Surface plane (candidate-grade) | IA-06 contract; no determination rests on it (ADR-0150 (g)) |
| ST-9 Trigger Stimuli | Re-Evaluation & Lifecycle machinery | Tranche-9 specification estate; SCR-9 consumption rules |
| Understanding Signals | Understanding Layer (IA-05) | IA-05 §11 + ACA-09 D-2 output model; carriage on FA-UNDERSTANDING |
| Reinforcement | Evolution evidence estate (IA-07/IA-08) | FF-EVOLUTION contract; recorded-not-enumerated |
| Memory Telemetry | Lifecycle preservation estate | FC-LIFECYCLE-STATE-RECORDS; F12-FC2 deferral |

No concept's ownership overlaps another's. The zero-cross-reference posture between IA-06 and ST-9 is structural, not accidental. A unified "Signal" owner would dissolve four boundaries the corpus deliberately drew (observation/machinery, carriage/evidence) and would collide with ADR-0136's read-only posture, ADR-0138's not-a-manufactured-signal rule, and ED-31's pre-recorded anti-pattern boundary.

---

## D3-D4 — Signal Register Recommendation

**RECOMMENDED: no first-class SIGNAL record class in F:15; the stratified posture is ratified as declared.**

Basis:

1. **The D2-5 gate exists and is the only lawful path.** A first-class Signal class enters the inventory only "by ratification of an ADR granting it record status followed by an amendment to this record" (ADR-0140 D2-5, L451–457). The register seam resolves "if and only if it exactly names a register-declared class identity under the pinned revision" (`register.yaml` designation_rule, L416–424). Register Revision 14 declares no SIGNAL class. This is not a defect to fix silently; it is a gate the Authority may or may not exercise.
2. **The corpus posture is uniformly read-only.** Every signal-adjacent determination (ADR-0136 D1, ADR-0138 D7/D12, ADR-0132 D4, ADR-0128, IA-05 §11.2/§11.4, IA-06 §11.3, SCR-9-2) positions signals as inputs that drive candidacy, review and evidence — never as mutation-bearing or authority-bearing records. Promoting signals to record class adds an admission surface for which no mutation semantics exist anywhere in the corpus.
3. **The realised gap (G-4) is about entry semantics, not ontology.** G-4 records that signals enter as operator-captured assertions. The programme intent ("Signals enter as first-class objects") can be satisfied at the *entry* layer — WS-D's Signal/Stimulus Fidelity Contract — without minting a register class, consistent with ED-31's anti-pattern boundary ("must not become … a Knowledge artefact class").
4. **Where the corpus is silent, this pack does not invent.** The corpus is silent on: stimulus retention/duration (IA-06-O3 implementation-defined), stimulus expiry, a unified signal identity space, and whether "Memory Telemetry" should ever become formal vocabulary. These are recorded as open, not resolved.

**The D2-5 path, described but not recommended as exercised in F:15:** should the Authority later determine that a Signal record class is required, the lawful sequence is (i) an Authority-commissioned ADR granting record status with a full responsibility table, (ii) an amendment to ADR-0140's inventory, (iii) a Register Revision Act, (iv) contract derivation (F-4 follow-on mechanics), (v) a COND-DS-C corpus-change act because LS-6/SM-14-D-1 expected behaviour changes. This pack does not recommend initiating that sequence.

**Understanding Signal catalogue (IA-05-O2) decision:** IA-05-O2 leaves the catalogue open. The nine §11.3 examples are the only ratified exemplars. RECOMMENDED: the Authority may close the *working catalogue for F:15* at the nine named signals with "or equivalent" admission per the IA-08-AC20 discipline — recorded-not-enumerated, so closing the working set does not mint a closed vocabulary (which would exceed enumeration authority, per the ff-evolution basis text). This is presented as DP-S4.

---

## D3-D5 — Recommended Authority Determination

The following clauses are RECOMMENDED for Authority adoption. Each is grounded in the citations above; none invents where the corpus is silent.

### SIG-1 — Stratification Ratified (no unification)

The five signal-related concepts — IA-06 Observation Stimuli, ST-9 Trigger Stimuli, Understanding Signals, Reinforcement, Memory Telemetry — remain **stratified, separately-owned constructs**. No unified Signal model is adopted. The zero-cross-reference posture between IA-06 and ST-9 is confirmed structural. Basis: D3.1, D3-D3; ED-31 anti-pattern boundary (testimony).

### SIG-2 — No First-Class Signal Record Class in F:15

No SIGNAL register class is created in F:15. ADR-0140's inventory remains closed; the D2-5 gate is **not exercised**. IR-1 remains in force as identity discipline, unchanged. `lattice lookup -class SIGNAL` → `UNRESOLVED` remains correct behaviour. Basis: D3-D4 basis 1–2; ADR-0140 D2-5; `register.yaml` designation_rule.

### SIG-3 — Stimulus Event Posture Confirmed

The IA-06 Stimulus Event remains an immutable, identity-bearing **transient observation**. It is not a Knowledge artefact, never modifies Knowledge (IA-06 §11.3/AC14), and its durable-history responsibility remains with Knowledge Evolution consumers (IA-06.14). Fidelity binds at the **evidence layer** (IA-07 §15.4; ACA-09 D-6 + IR-3), and the C-12/LD-3.3 fidelity contract is a REALISATION-GRADE design obligation assigned to **WS-D**. Basis: D3.2, D3.9; ADR-0150 LD-3.3.

### SIG-4 — ST-9 Machinery Plane Unaffected

The closed ST-9-1..7 class space, SA-9 admissibility, SIF-9 identity and SCR-9 consumption rules remain in force and are untouched by this determination. Stimuli materialise as ECOS-LIFECYCLE records (SCR-9-2); the six-kind Record Kind vocabulary (INV-9-L2) is unchanged. Basis: D3.3.

### SIG-5 — Understanding Signals Remain Carriage-Only; Structural Gap Routed

Understanding Signals remain the third Understanding Event output class (ACA-09 D-2), carriage-only, descriptive, never governance (`f-ecos-understanding.yaml` L24–34), expressing usage semantics never mutation (IA-05 §11.4). **The absence of a signal carriage field on FA-UNDERSTANDING-EVENT is recorded as a structural gap routed to WS-D Engram Production / WS-B contract completion** — it cannot be resolved by this determination because DP-D=A (D1) fixes completed events as immutable persisted records, making the carriage decision a contract-completion question. Basis: D3.4.

### SIG-6 — Reinforcement Remains Recorded-Not-Enumerated

Reinforcement remains an evidence-type vocabulary value inside durable evidence records. No closed enumeration is minted (ff-evolution L517–524 basis; ADR-0140 D-6 enumeration authority). Basis: D3.5.

### SIG-7 — Telemetry Formality Remains F12-FC2-Deferred

The four-family Observed Signals set remains ratified and read-only; its formality remains deliberately deferred pending F12-FC2 (fc-lifecycle-preservation.yaml L98–102). No "Memory Telemetry" vocabulary is created. Basis: D3.6.

### SIG-8 — G-4 Disposition Requires a Corpus-Change Act

Honest-gap G-4 (signal class) is dispositioned toward the stratified posture (intent adjusted: signals enter through the operator plane as assertions and through the machinery plane as STIMULUS-RECORDs, pending WS-D fidelity work), **but closing G-4 in either direction changes Scenario Corpus expected behaviour (LS-6, SM-14-D-1) and therefore requires an explicit reviewable corpus-change act under COND-DS-C**, per commission amendment A-5. Disposition of this pack does not close G-4 by itself. Basis: D3.8; commission amendment A-5.

### SIG-9 — WS-D Fidelity Contract Obligation

WS-D shall specify the Signal/Stimulus Fidelity Contract at realisation grade (C-12/LD-3.3): what IA-06-plane lossy delivery means for evidence-derived maturity transitions, how consumer-side persistence (IA-06.14) satisfies IA-08.14 evidence traceability, and what the operator-plane signal entry path is. Implementation may not assume fidelity semantics beyond that contract.

### Decision points presented to the Authority

| DP | Question | Options | Pack recommendation | Basis |
|---|---|---|---|---|
| **DP-S1** | Does Signal become a first-class record class, or remain stratified? | (A) first-class record via new record-ADR + register revision; (B) stratified ratified; (C) hybrid (record class for a narrow subset) | **B** | D3-D4 |
| **DP-S2** | Stimulus Event durability | (A) persist Stimulus Events durably; (B) confirm transient with consumer-side persistence (IA-06.14) | **B** | D3.2, D3.9 |
| **DP-S3** | ST-9 ↔ IA-06 declared stratification | (A) declare the two planes formally stratified; (B) leave undeclared | **A** | D3.3, D3-D3 |
| **DP-S4** | Understanding Signal catalogue (IA-05-O2) | (A) leave open; (B) close working catalogue at the nine §11.3 signals, recorded-not-enumerated | **B** | D3-D4 |
| **DP-S5** | Reinforcement enumeration | (A) mint closed set; (B) remain recorded-not-enumerated | **B** | D3.5 |
| **DP-S6** | Telemetry formality | (A) formalise now; (B) remain F12-FC2-deferred | **B** | D3.6 |

### DG-05 gate closure assessment

DG-05 asks: "Does Signal become a first-class record or remain assertion-encoded? How do Observation Stimuli, Trigger Stimuli, Understanding Signals, Reinforcement, Memory Telemetry relate?" Subject to the Authority adopting the SIG clauses (in whole or via the DP table), this pack asserts DG-05 is **closable without further semantic discovery**: the five-concept relationship is fully documented (D3.1, D3-D3), the record-class question is answered with the lawful path described (D3-D4), and the one genuine structural gap (signal carriage on FA-UNDERSTANDING-EVENT) is routed, not left open (SIG-5). WS-D's fidelity contract remains an *implementation* obligation (SIG-9), not an open semantic question.

### Bound interactions (recorded for the disposition record)

- **D13 (DG-01):** signals may influence confidence/maturity/re-evaluation only through the ratified channels — evidence, review candidacy, confidence change → Re-Evaluation Candidates (DP-3=B). Signals never decide (CONF binding rule). PSU-008.18 is bounded accordingly.
- **D1 (DG-02):** DP-D=A means signal carriage questions are contract-completion questions, not record-mutation questions; DP-G=A means signal-driven changes to maturity/confidence travel the candidates-only model; DP-H=A means no signal pathway may remove anything.
- **D1 DP-C=B:** engram evolution machinery (not stimulus machinery) is the WS-D responsibility — IA-06 stimuli remain observation-only upstream of it.

---

## Evidence Appendix

| # | Claim | Source (file + locator) | Verification |
|---|---|---|---|
| E1 | IR-1 is identity discipline | `chorais/docs/adr/ADR-0140-canonical-lattice-object-schema.md` D4 L575–585 | Verified this session |
| E2 | Inventory closed; D2-5 path | ADR-0140 D2 L451–457; extension annotation L1532–1542 | Verified this session |
| E3 | IR-3 references-never-embeddings; stimulus referenced not contracted | ADR-0140 D4 L582–594; IR-3 confirmation L1544–1552 | Verified this session |
| E4 | Registry seam exactness rule | `lattice/contracts/register.yaml` registry_seam.designation_rule L416–424; document_envelope L50–58 | Verified this session |
| E5 | IA-06 §3.1 immutable observation | `IA-06-stimulus-surface-contract.md` §3.1 L135–136 | Verified this session |
| E6 | IA-06 transient posture | IA-06.13 L683–684; IA-06.14 L687–688; §11.3 L567–568; AC14 L873–874 | Verified this session (§11.3 list content per survey: Assertions, Relationships, Engrams, Confidence, Trust, Maturity) |
| E7 | ADR-0150 candidate-grade posture + LD-3.3 | `docs/adr/ADR-0150-lattice-1.0-definition.md` L209–217, L666–674 | Verified this session |
| E8 | ST-9 seven classes | `Tranche-9-Re-Evaluation-and-Lifecycle-Services/ECOS-F-9-3-d1-stimulus-specification.md` §1 L28–37; SIF §3 L85–86; SCR-9-2 L107–112; conformance L133–138 | Verified this session |
| E9 | STIMULUS-RECORD closed machinery-kind | `lattice/contracts/families/f-ecos-reeval.yaml` L328–333; INV-9-L2 L405–406; Trigger Origin field L134–142 | Verified this session |
| E10 | IA-05 §11 taxonomy | `IA-05-understanding-and-evaluation-contract.md` §11.2 L610–615; §11.3 L618–636; §11.4 L640–656; AC11 L1130–1131; IA-05-O2 L978–979 | Verified this session |
| E11 | FA-UNDERSTANDING carriage-only signals | `lattice/contracts/families/f-ecos-understanding.yaml` L24–34, L126–141 | Verified this session |
| E12 | ACA-09 D-2 output model | `docs/adr/ADR-0123-understanding-model.md` L1611–1658 | Verified this session |
| E13 | Reinforcement recorded-not-enumerated | `lattice/contracts/families/ff-evolution-maturity-dissonance.yaml` L481–490, L517–524 (dissonance analogue L854–861) | Verified this session |
| E14 | Observed Signals four families; formality deferred | `lattice/contracts/families/fc-lifecycle-preservation.yaml` L82–102 | Verified this session |
| E15 | ADR-0136 signals-are-inputs | `docs/adr/ADR-0136-knowledge-lifecycle-and-storage-tiering.md` D1 L372–384 | Verified this session |
| E16 | ADR-0138 metric negations; nine-signal set closed | `docs/adr/ADR-0138-operational-governance-and-knowledge-health.md` D7 L980–990; D12 L1489–1499 | Verified this session |
| E17 | G-4 honest-gap row | `ECOS-F-14-DS-d1-scenario-corpus.md` §4 L58–68 | Verified this session |
| E18 | WTW-10-R3 routing | `ECOS-F-14-4-review-report.md` §8 L216–226 | Verified this session |
| E19 | PSU-008.18/.19 | `platform-decisions/PSU-008-understanding-lifecycle-divergence-maturity.md` L681–715 | Verified this session |
| E20 | ED-31 status + anti-pattern boundary | `chorais/.fugue/future/ED-31-stimulus-surface-reinforcement-and-memory-telemetry.md` §6.2 L294–304; §7 L333–337 | Verified this session |
| E21 | PSU-003 nonexistence | platform-decisions directory sweep (PSU-001, 002, 004–008 only) | Verified this session |
| E22 | Shared-understanding internal discrepancy on Understanding Signals | `shared-understanding/understanding-model.md` §16 (zero signal occurrences) vs foundations C-R7 / ontology C-R1 | Per survey; locus-verified this session for IA-05 side |
| E23 | ST-9 implemented | `lattice/internal/lifecycle/stimulus.go` | Per survey (file confirmed to exist in realised estate) |
| E24 | Zero IA-06 ↔ ST-9 cross-references | Survey sweep of both estates | Per survey |
| E25 | D13/D1 binding rulings | AUTHORITY-ECOS-F-15-D13-DISPOSITION-01; AUTHORITY-ECOS-F-15-D1-DISPOSITION-01 | In force |
