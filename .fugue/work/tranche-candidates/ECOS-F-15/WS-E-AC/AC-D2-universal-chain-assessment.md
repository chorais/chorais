# AC-D2 — Universal-Chain Assessment

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ASSUMPTION-CHALLENGE-01 (COMMISSIONED) §§2–3, 8 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** `AC-D1-counterexample-catalogue.md` (falsification evidence); WS-E-SR report + D1–D8; DG-03/04/05/10; IA-05/06/07/08; ST-9/SCR-9-2; ADR-0131/0136; WS-B-1-D1/D2/D3

---

## 1. Determination

**The chain `Stimulus → Signal → Handler → Candidate → Governance → Evolution` is NOT universal. It is specialised.**

It is the governing law of exactly one behavioural pathway: **knowledge-plane evolution**. Behaviour in general is governed by the broader law:

```text
Stimulus → Signal → Handler → Outcome (recorded, classified, closed)
```

with `Candidate → Governance → Evolution` as one specialised branch of the outcome space.

The falsification evidence (AC-D1 §1) is internal to the challenged model's own sources: the SR pack's own flow BF-9, the realised dispatcher's closed outcome space, SCR-9-2's own resolution set, and the HR-3 contract as drafted. The corpus does not merely *permit* terminal outcomes; several ratified surfaces **require** them.

## 2. The four core questions (BR-1..BR-4, answered without ambiguity)

| Question | Answer | Grounding |
|---|---|---|
| **BR-1 — Must every signal produce a Candidate?** | **No.** Observational and Operational outcomes terminate at the handler without candidacy (AC-D1 CX-1..CX-15). SCR-9-2's own closed set permits lifecycle-record-only and typed-failure resolutions. IA-06.13 makes stimuli transient by default; candidacy is the exception that ratified doctrine grants to specific families. | SCR-9-2; IA-06.13; ADR-0136 D1; `dispatch.go` |
| **BR-2 — Must every signal reach Governance?** | **No.** Governance intake is reached only by outcomes of the Candidate class (and by doctrine-mandated requests, e.g. SCR-9-2 REVAL). Observational/Operational outcomes are governed by *rules*, not by *decisions*: their admissibility, shape and recording are fixed in advance by ratified closed sets. This is the decisive architectural distinction — governance-by-rule vs governance-by-decision. | SCR-9-2; ADR-0131; DP-2=A; DP-UE-C |
| **BR-3 — Must every signal cause Evolution?** | **No.** Evolution (governance-executed succession over immutable history) occurs only downstream of a governance decision. Most behavioural outcomes by volume — telemetry, audit, replay, failure handling — cause none. | MUT-1..8; DP-3=B; DG-10 §16 ("Governance decides. Lattice persists.") |
| **BR-4 — Are there valid behavioural outcomes that terminate earlier?** | **Yes — and they are first-class.** Terminal outcomes are valid iff: (a) recorded — never silent (HR-1, `DispatchOutcome`); (b) classified inside a closed outcome set; (c) knowledge-plane-inert (IA-06 §11.3; IA-05 §11.2); (d) replayable, auditable, explainable (SR review D6 requirements). Validity does not require candidacy; it requires recorded closure. | AC-D1 §3; WS-E-SR-D6 |

## 3. Per-family determination (commission §3: Required / Optional / Invalid)

For each WS-E-SR-D1 family, is the evolution chain `Candidate → Governance → Evolution` **Required** (family contract demands candidacy), **Optional** (family may terminate locally or produce candidates), or **Invalid** (the chain must not be applied to this family's outcomes as a requirement or default)?

| Family | Determination | Reason (grounding) |
|---|---|---|
| F-1 Usage | **Optional** | Usage may carry evidence toward maturity (BF-1) or terminate as telemetry (CX-13). Reinforcement is evidence vocabulary, not an obligation (F5; IA-06.13). |
| F-2 Interpretation | **Optional** | Carriage is mandatory (DP-UE-C lossless projection); candidacy is type-dependent — `DERIVED_ASSERTION_PRODUCED`/`DISSONANCE_DETECTED` feed candidate paths, `UNDERSTANDING_COMPLETED` primarily observes. |
| F-3 Lifecycle | **Optional** — by doctrine's own closed set | SCR-9-2 permits REVAL request (candidate path), lifecycle record only (terminal), or typed failure (terminal). The machinery plane was designed with non-evolution resolutions. |
| F-4 Review | **Required** | The family's ratified purpose is review candidacy (ADR-0136 D1: signals → review candidacy only). A Review signal that terminates as mere telemetry with no candidacy would defeat its family contract. Idempotent de-duplication (RET-2) records the collapse rather than terminating silently. |
| F-5 Runtime | **Invalid** | Runtime health, failures and routing are operational concerns. A runtime signal producing a knowledge candidate is a category error — runtime-plane concerns escalate by *emitting a new stimulus* (which may be an F-4 signal), never by self-candidacy. |
| F-6 Governance | **Optional** | Observation of governance acts terminates locally (CX-14); records may later feed review as *new stimuli*, but the observation itself never self-candidatises an already-executed act. |
| F-7 Discovery | **Invalid** | Discovery outcomes are telemetry only and must never feed admissibility (DP-2=A; ADR-0131). A candidate-producing discovery outcome is prohibited by doctrine. |
| F-8 Replay | **Invalid** | Replay must be side-effect-free on the knowledge plane (G-R1..G-R12; ADDENDUM-05 §7). Outcomes terminate as RO-classified records; discrepancies discovered during replay surface as **new stimuli**, not as replay-signal candidates. |

**Summary shape:** Required: 1 of 8 (Review). Optional: 3 (Usage, Interpretation, Lifecycle). Invalid: 3 (Runtime, Discovery, Replay) + Governance Optional. A "universal" law that is invalid for three of eight families and required for one is not a law — it is a branch.

## 4. Why the SR review over-generalised (honest accounting)

The WS-E-SR chain was derived for **evolution behaviour specifically** (the commission's core question there was "is WS-E an Evolution Engine?"). Two drafting choices carried it beyond its jurisdiction: (a) the D2 preamble said "all flows below instantiate the canonical chain", which BF-9 then contradicted; (b) HR-3's phrase "producing governed outcomes" conflated *governed* (by decision) with *governed* (by rule). The behavioural architecture was never wrong about the knowledge plane — it was wrong to claim jurisdiction over the whole plane. This pack corrects the claim, not the architecture (AC-D5/D6).

## 5. Commission §8 verdict

Of the two defensible conclusions offered:

- ~~"The current model is universal"~~ — **indefensible** (AC-D1 §1; three families Invalid).
- **"The current model is specialised and a broader model is required"** — **defended** (§1–§3 above).

The broader model is `Stimulus → Signal → Handler → Recorded Outcome` with a closed, family-governed outcome classification (AC-D3) and the evolution branch retained intact for the knowledge plane (AC-D5).

## 6. Authority-intent conformance (commission §9)

The revised model is **more replayable** (every terminal outcome recorded and classified), **more auditable** (closed outcome sets per family), **more minimal** (no forced candidacy — candidacy only where doctrine grants it), and **more correct** (each outcome class carries exactly the obligations its plane requires). It favours architectural truth over preservation of the previously proposed structure — including our own.

*End of AC-D2.*
