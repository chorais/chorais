# Charter Evaluation — HITL-3 Batch O

**Formal name:** Cluster Materialisation & Execution
**Evaluated:** 2026-10-08
**Procedure:** Charter Evaluation Procedure v1.0 (fugue-governance/procedures/charter-evaluation.md)
**DECOR anchor:** DECOR-X.9.1 (HITL-3 Successor Tranche Activation)
**Status entering evaluation:** ACTIVE (opened 2026-10-08; DECOR promoted; no work begun)

---

## 1. Evaluation Authority

**Performed by:** Zed (executor, bound by the Fugue Governance Core), under tech-lead
directive 2026-10-08:

> "Do not begin implementation work. Execute: Charter Evaluation Procedure"

**Delegated by recorded authority:**

- **Routing rows 1–2 disposition** — delegated by A3, verbatim
  (session-log.md §5 L240–245):
  `CLI Mode B transport wiring: DEFERRED to charter evaluation.` /
  `Legacy governance-field census: DEFERRED to charter evaluation.`
- **Closure-criteria derivation** — delegated by O-R6
  (DECOR.md L17): criteria derived from the six A1 objective areas and the
  foundations record D5 (§6) / D6 (§7).
- **Work-stream review** — reserved by DECOR.md L62–64: the O1–O8 recommendations are
  "non-binding — for charter evaluation"; the APPROVED marks in §8 of this record are
  that confirming review.

**Boundaries of this evaluation:** it implements no work, modifies no source, creates no
work units, approves no architecture, and does not reconcile, ratify, or close
(procedure prohibitions L352–365). No authority is expanded beyond A1/A2/A3 as recorded
at opening (.fugue/state/active-tranche.md L23–96).

---

## 2. Inputs Consumed

| Input | Locator |
|---|---|
| Opening authority A1/A2 (verbatim) | .fugue/state/active-tranche.md L25–52 (A1), L54–96 (A2) |
| Batch O DECOR (rulings, mandate, recommendations, routing, pauses) | DECOR.md L10–19 (O-R1–O-R8), L34–60 (mandate/non-goals), L62–78 (recommendations), L80–97 (routed items), L99–114 (constraints/pauses), L116–124 (exit expectations) |
| Batch O session-log (A3 grants, anchor, pauses) | session-log.md §5 L240–245 (A3 rows 1–2), L247–254 (anchor + pauses) |
| SUCCESSOR_INPUTS.md (routing rows; deferred DECOR; 23 capability gaps; FM; unresolved) | conversation_history/HITL-3/Batch-N/SUCCESSOR_INPUTS.md §2 L30–48, §3 L52–59, §4 L63–118, §5, §6 L138–149, §8 L160–172 |
| Foundations record (D5 strategy, D6 activation criteria, drift) | conversation_history/HITL-3/Batch-N/cluster-materialisation-foundations.md §6 L152–163, §7 L167–180, §8 L184–188 |
| Capability assessment (§7 chain + blockers; §10 inventory; §12 claim triage) | conversation_history/HITL-3/Batch-N/BATCH_N_CAPABILITY_ASSESSMENT.md §7 L142–184, §10 L254–292, §12 L313–340 |
| Batch N closure record (truth-scale rulings binding Batch O) | conversation_history/HITL-3/Batch-N/closure-record.md L135–163 |
| Opening assumptions (TIER-2 provenance; LOW confidence) | .fugue/state/tranche-open-report.md L226–243 |

---

## 3. Strategic Objective

**Verbatim, final confirmed wording** (A2, .fugue/state/active-tranche.md L77–78):

> "Batch O exists to materialise and execute
> governed cluster cognition."

Confirmed unchanged from opening. The programme problem it addresses: distributed
cognition is declared but not executable — "Declaring a cluster is possible; executing
one is impossible today"
(BATCH_N_CAPABILITY_ASSESSMENT.md §7 L148).

---

## 4. Capability Objective

Close the evidenced distributed-cognition gap: turn the Batch N materialisation
foundations (D1–D6, cluster-materialisation-foundations.md §2–§7) into a materialised,
executed, governance-validated cluster capability — the full chain
**Persona A + Persona B → cluster execution → coordinated outputs → forwarded results →
governed traceability**
(BATCH_N_CAPABILITY_ASSESSMENT.md §7 L146), which today "breaks at its first execution
step, and every subsequent step has no surface to execute on" (§7 L148).

**Demonstration of improvement:** from zero executable cluster stages (assessment §7
stage table L154–159; closure-record.md L152 "zero capability added") to at least one
end-to-end multi-persona cluster execution demonstrated under governance carriage
(closure criteria C3, C4), with the resulting capability re-assessed on the truth scale
(closure criterion C8) rather than claimed.

---

## 5. Scope

### In Scope

The six A1 objective areas (verbatim, active-tranche.md L42–47), carried by the
approved work streams O1–O8 (§8):

1. cluster implementation → O1, O2, O3, O4
2. cluster validation → O6, O7
3. cluster execution → O1 (with the unfencing boundary, §6), O3
4. cluster governance validation → O5
5. multi-persona execution testing → O3, O6 (gate), O7
6. cluster capability assessment → O8

Plus the adopted routed items from Batch N (§7 dispositions below).

### Out of Scope — every exclusion kept visible

Per DECOR.md non-goals L51–60:

- **ADR-RX-01 implementation** — A1 Exclusions; A3: "ADR-RX-01 remains paused."
  (DECOR.md L53, L109).
- **Memory integration** — memory_outputs consumption, CR-17, DP-3 remain future work
  (DECOR.md L54).
- **Retirement programmes** — CR-12, CR-13, CR-06 remain tech-lead streams
  (DECOR.md L55).
- **Inherited posture decisions** — runtime-carriage, runtime-normalisation, and
  in-recovery posture forks remain post-closure tech-lead decisions
  (SUCCESSOR_INPUTS §2 rows 3–5); Batch O does not reopen them (DECOR.md L56).
- **Foundations promotion into docs/design/** — remains gated; ratification performed
  no promotion (routing row 6; DECOR.md L57).
- **Batch N methodology (FM) promotion** — gated on the post-reconciliation baseline
  review (routing row 12; DECOR.md L58).
- **Large-scale architecture replacement** — no major runtime rewrites outside the
  A1-authorised cluster materialisation scope; no alternative cognition architecture;
  no re-certification of Batch N deliverables (DECOR.md L59).
- **Roadmap scope replaced by the amendment** — the previous "Full-System Determinism &
  SHA Pinning" Batch O definition is superseded (O-R2); its disposition requires
  separate recorded authority (DECOR.md L60).
- **CLI Mode B transport wiring** (routing row 1) and **repo-wide legacy governance-field
  census** (routing row 2) — dispositioned OUT OF SCOPE by this evaluation under the
  A3 delegation (§7); both sit outside the six A1 areas, and adopting them would
  silently expand authority. Their recorded destinations are unchanged.

---

## 6. Authority Boundaries

### Confirmed inherited constraints (binding, per O-R5)

From Batch N DECOR.md L74–88 via DECOR.md L101–105:

- **Governance:** Activation Default OFF; coverage before activation; traceability-first
  operation; governance metadata preservation; R-C5 traceability requirements.
- **Architectural:** ADR-RX separation remains mandatory; reactive architecture work
  must not block Batch O; event/signal substrate remains outside scope.
- **Operational:** pause-and-ask mandatory on uncertainty (O-S7); specification drift
  surfaced (O-S6); no silent contradictions; no speculative implementation (O-S8).

### Confirmed active pauses

- **"no ADR-RX-01 implementation"** — CARRIED FORWARD, in force for all of Batch O
  (DECOR.md L109; A3: "ADR-RX-01 remains paused.").

### Confirmed lifted pauses

- **"cluster activation NOT APPROVED"** — LIFTED per A1 for Batch O only, six enumerated
  objective areas, excluding ADR-RX-01 implementation (active-tranche.md L25–52). The
  lift **expires with Batch O**; post-closure cluster authority requires separate
  recorded authority (O-R4, DECOR.md L15; DECOR.md L110).

### Authority-gated work — additional recorded authority required during execution

Existing A1/A2/A3 authority is **sufficient** for: cluster entry wiring, executor-body
implementation as authored (behind the existing surface fence), fan-out machinery,
identity/determinism semantics, the coverage corpus, validation practices, and the
capability assessment.

It is **NOT sufficient, without further explicit recorded confirmation, for:**

1. **Unfencing `ChorusExecutor`** — foundations §7 item G L177: removing the surface
   fence (`runtime.surface.unsupported`) "is itself a certified-surface behaviour change
   requiring its own authority event, separate from any activation grant". The A1 lift
   does not name the fence. **Explicit tech-lead confirmation is required before the
   fence is removed.** This evaluation does not decide the question.
2. **Consensus/arbitration mechanism activation** — foundations §7 item D L174: the
   CR-11 gate-ordering decision (consensus activation vs arbitration activation — order
   and interaction) must be "resolved by recorded authority **before** activation".
   An in-tranche tech-lead decision, gating inside O3.
3. **Skeleton-docstring alignment** — foundations §8 item 1 L186: a documentation
   mutation on certified cognition surfaces
   (`cognition/governance/arbiter.py` L22–25, `cognition/cluster/model.py` L18–21)
   requires authority; an explicit tech-lead grant at first contact with either file.

---

## 7. Deferred Item Dispositions

One disposition per inherited item. Every inherited item is reviewed; none remains
undispositioned. (Dispositions performed under the Evaluation Authority in §1; no
destination is silently changed.)

### SUCCESSOR_INPUTS §2 routing-table remainders (rows 1–13)

| Row | Item | Disposition | Destination after evaluation | Basis |
|---|---|---|---|---|
| 1 (L36) | CLI Mode B transport wiring (+ N1 §9 R1 scope slice) | **OUT OF SCOPE** | Unchanged: successor-tranche entry precondition / separate governance-ingress authority decision | A3 verbatim (session-log.md §5 L240–241); outside the six A1 areas |
| 2 (L37) | Repo-wide legacy governance-field census | **OUT OF SCOPE** | Unchanged: successor-tranche governance census task | A3 verbatim (session-log.md §5 L243–244); outside the six A1 areas |
| 3 (L38) | Runtime-carriage posture fork | **OUT OF SCOPE** | Unchanged: future tech-lead authority decision (post-closure) | DECOR.md non-goal L56; R-D6-0/DP-D7-2 boundary |
| 4 (L39) | Runtime-normalisation posture fork | **OUT OF SCOPE** | Unchanged | DECOR.md L56 |
| 5 (L40) | In-recovery posture fork | **OUT OF SCOPE** | Unchanged | DECOR.md L56 |
| 6 (L41) | Foundations-record promotion into docs/design/ | **OUT OF SCOPE** | Unchanged: accepted post-ratification activity, not yet performed (ratification-record.md L104–119) | DECOR.md non-goal L57 |
| 7 (L42) | Skeleton-docstring drift (arbiter.py L22–25; cluster/model.py L18–21) | **DEFER** | In-tranche: explicit tech-lead grant at first contact with either file (§6 item 3) | foundations.md §8 item 1 L186; assessment §7 blocker 14 L178 |
| 8 (L43) | N6 §7 exact-shape metadata residual | **ADOPT** | O7 (cluster regression practice) | SUCCESSOR_INPUTS §4.6 item 22 L117 |
| 9 (L44) | Batch-N session-log header staleness | **OUT OF SCOPE** | Unchanged: resolved-by-statement; separate user-authorised amendment | SUCCESSOR_INPUTS row 9; Batch N records protected post-ratification |
| 10 (L45) | Exit-expectations remainder — closure half | **CONSUMED** | None — satisfied by the Batch N closure decision 2026-10-08 | closure-authority-record.md §Closure Decision; not carried into Batch O |
| 11 (L46) | Standing pauses at exit | **CARRIED FORWARD** | Confirmed active in §6 of this record | A1 carry-forward + A3 at opening; DECOR.md L107–110 |
| 12 (L47) | FM findings / FUGUE_BASELINE evolution | **DEFER** | Baseline Review Procedure (O-R8, DECOR.md L19) | SUCCESSOR_INPUTS row 12; user-confirmed at opening |
| 13 (L48) | Batch M deferred items routed out at Batch N opening | **OUT OF SCOPE** | Unchanged: future work / tech-lead streams (SUCCESSOR_INPUTS §7) | DECOR.md non-goals L54–55; cited, not re-routed |

### SUCCESSOR_INPUTS §3 deferred DECOR items

| Item | Disposition | Destination after evaluation | Basis |
|---|---|---|---|
| Memory-output integration (memory_outputs, CR-17, DP-3) (L58) | **OUT OF SCOPE** | Unchanged: future work, as recorded at Batch N opening | DECOR.md non-goal L54 |
| Retirement programmes (CR-12 / CR-13 / CR-06) (L59) | **OUT OF SCOPE** | Unchanged: tech-lead retirement/consolidation streams | DECOR.md non-goal L55 |

### SUCCESSOR_INPUTS §4 capability gaps (items 1–23)

| # | Item | Disposition | Destination after evaluation | Basis |
|---|---|---|---|---|
| 1 (L71) | Cluster cognition activation | **RESOLVED** (for Batch O) | A1 lift — Batch O only, six areas; expires with Batch O (O-R4); post-closure requires separate authority | active-tranche.md L25–52; DECOR.md O-R4 L15 |
| 2 (L72) | CLI Mode B transport wiring | **OUT OF SCOPE** | = routing row 1 | as row 1 |
| 3–5 (L73–75) | Runtime posture forks | **OUT OF SCOPE** | = routing rows 3–5 | as rows 3–5 |
| 6 (L76) | CR-11 gate-ordering decision | **DEFER** | In-tranche tech-lead decision, recorded **before** any consensus/arbitration activation; an explicit gate inside O3 (§8) | foundations.md §7 item D L174 |
| 7 (L77) | Skeleton-docstring drift | **DEFER** | = routing row 7 | as row 7 |
| 8 (L78) | Foundations-record promotion | **OUT OF SCOPE** | = routing row 6 | as row 6 |
| 9 (L84) | Cluster executor body + unfencing | **ADOPT** | O1 — executor body + fan-out + arbiter wiring; the unfencing act itself stays behind its own authority gate (§6 item 1; risk R1) | DECOR.md O1 L66; foundations §2.1 L42; §7 L177 |
| 10 (L85) | Cluster fan-out execution | **ADOPT** | O1 | foundations §5.2 L148 |
| 11 (L86) | Cluster-actor identity/determinism semantics | **ADOPT** | O2 | foundations §6 step 5 L160 |
| 12 (L87) | Consensus surface over cognition outputs | **ADOPT** | O3 (mechanism activation gated by the CR-11 decision) | foundations §4.3 L123 |
| 13 (L88) | Arbiter evaluation-path execution wiring | **ADOPT** | O1 | foundations §3.3 L102 |
| 14 (L94) | Non-persona actor resolution (engine/runtime.py L350–355); CLI --cluster (cognition_integration.py L26–30); bridge PersonaModel check | **ADOPT** | O4 | assessment §10 item 14 |
| 15 (L95) | Governance carriage on a cluster execution path | **ADOPT** | O5 | foundations §7 L173 criterion C |
| 16 (L101) | Coverage-before-activation persona materialisation corpus | **ADOPT** | O6 — recorded activation precondition retained | foundations §6 step 2 L157; §7 L176 |
| 17 (L102) | Fresh-live full-pipeline replay of the consumer trio | **ADOPT** | O7 | assessment §8 |
| 18 (L103) | Live-skip branch validation | **ADOPT** | O7 | N1 §9 L224 |
| 19 (L109) | budget_source (N6 §8 D3); D-M5.3-4 raw-output carriage | **OUT OF SCOPE** | Unchanged: recorded N6 destinations | recorded design-delegated deferrals, not Batch O work |
| 20 (L110) | Memory-output integration; ADR-RX stream; renderer/stub/client consolidation | **OUT OF SCOPE** | Unchanged | §3 above; pauses in force |
| 21 (L116) | Repo-wide legacy governance-field census | **OUT OF SCOPE** | = routing row 2 | as row 2 |
| 22 (L117) | Exact-shape metadata consumers outside audited suites | **ADOPT** | = routing row 8 → O7 | as row 8 |
| 23 (L118) | Sutarti internals; future green status of cluster-adjacent regression surfaces | **ADOPT** | Sutarti internals → O8 (capability assessment, now authorised by A1); regression green status → O7 | foundations §1 L30; N7 §7 L245 |

### SUCCESSOR_INPUTS §5 / §8

- **FM queue and unresolved methodology questions (§5)** — **DEFER** = routing row 12 →
  Baseline Review Procedure (O-R8).
- **§8 unresolved questions** — each is covered by rows 6, 7, or 12 above; no separate
  disposition required.

---

## 8. Work Streams

**Review outcome: all eight candidates APPROVED; none AMENDED; none REJECTED.** The
DECOR recommendations (DECOR.md L66–73) become confirmed work streams by this review
(Evaluation Authority, §1). Rationale per stream:

| Stream | Decision | Rationale |
|---|---|---|
| **O4 — Cluster Entry Wiring** | APPROVED | The chain "breaks at its first execution step" (assessment §7 L148; blockers 3–4 L167–168) — the actor resolver refuses non-persona actors and the CLI offers no cluster entry. Wiring the entry is the minimal path-enabling step and precedes executor-body work so the materialised path is reachable. |
| **O1 — Cluster Executor Materialisation** | APPROVED | Items 9, 10, 13: the executor body, fan-out execution, and arbiter evaluation-path wiring are the core missing implementation (foundations §2.1 L42; §5.2 L148; §3.3 L102). Authored behind the existing surface fence; fence removal is a separate authority event (§6 item 1). |
| **O2 — Cluster Actor Identity & Determinism** | APPROVED | Item 11: cluster-actor identity was "explicitly deferred. This is a precondition for any replay guarantee on cluster execution" (foundations §6 step 5 L160; D6-E L175). |
| **O5 — Cluster Governance Carriage** | APPROVED | Item 15: cluster paths are ungoverned today; the N2 ingress pattern exists at the persona seam only (foundations §7 L173 criterion C; assessment blocker 11). |
| **O3 — Consensus Surface** | APPROVED | Item 12: no consensus surface exists over cognition outputs (foundations §4.3 L123). Mechanism activation inside O3 is gated by the recorded CR-11 decision (§6 item 2). |
| **O6 — Coverage-before-activation Corpus** | APPROVED | Item 16: the corpus does not exist and coverage-before-activation is an inherited binding constraint (foundations §6 step 2 L157; §7 L176; DECOR.md L103). Independent of the cluster implementation arc — it uses the certified single-persona path. |
| **O7 — Validation Practices** | APPROVED | Items 17–18 (+ rows 8/22, item 23 regression half): fresh-live full-pipeline replay and live-skip validation were declared and never executed (assessment §12 L329–330). |
| **O8 — Cluster Capability Assessment** | APPROVED | A1 objective area verbatim; produces the closure-relevant re-assessment (C8) including the adopted Sutarti internals question. |

### Approved ordering

```text
O4 → O1 → O2 → O5 → O3        (implementation arc; CR-11 decision gates
                               consensus/arbitration activation inside O3)

O6                            (independent of the arc; GATE for execution
                               testing — no multi-persona execution testing
                               before the corpus exists)

O7, O8                        (after execution capability exists; O8 last —
                               it assesses the tranche's actual capability)
```

Ordering rationale: entry first (the chain fails at its first step), executor and
determinism next (fan-out needs a body and replay-safe identity), governance carriage
before consensus (carriage is the N2-posture substrate consensus outputs must ride),
consensus last in the arc (its activation carries the CR-11 gate). O6 runs in parallel
on the certified path and hard-gates execution testing (coverage-before-activation,
inherited binding constraint — see risk R2).

**Rejected candidates: none.**

---

## 9. Closure Criteria

Per O-R6 (DECOR.md L17) the opening default was TBD, derived-at-first-session from the
six A1 objective areas and foundations D5/D6. **This evaluation supersedes the TBD
default with the derived set below; every criterion is classified AMENDED** (the TBD
default is replaced — no criterion remains TBD or Not Yet Confirmed, per procedure
§Closure Criteria Review L224–240). The set is **amendable while the tranche is open**;
amendments require recorded tech-lead direction.

| # | Criterion | Mark | Derivation |
|---|---|---|---|
| C1 | An unfenced cluster-execution path through the MVP runtime exists — the `ChorusExecutor` surface fence is removed under its own recorded authority confirmation, and the executor performs real cluster fan-out. | AMENDED | A1 areas: implementation, execution; foundations §2.2 L69; §7 item G L177 |
| C2 | Cluster-actor identity/determinism semantics implemented; replay guarantees stated or explicitly excluded. | AMENDED | foundations §6 step 5 L160; D6 item E L175 |
| C3 | At least one end-to-end multi-persona cluster execution demonstrated (declare → route → fan-out → coordinate → forward). | AMENDED | A1 areas: execution, multi-persona testing; assessment §7 chain L146–159 |
| C4 | Governance carriage operational on the cluster execution path per the N2 ingress posture, with admissibility ceilings configured for the intended fan-out. | AMENDED | foundations §7 item C L173; assessment blocker 11 L175 |
| C5 | Coverage-before-activation honoured: every declared persona materialised and validated under the certified single-persona path before cluster execution testing; the materialisation corpus exists. | AMENDED | foundations §6 step 2 L157; §7 items B/F L172, L176; DECOR.md L103 |
| C6 | Validation evidence recorded: fresh-live full-pipeline replay of the consumer trio in one session; live-skip branch validated; cluster-adjacent regression green. | AMENDED | SUCCESSOR_INPUTS §4.4 items 17–18 L102–103; assessment §12 L329–330 |
| C7 | Authority items recorded: the CR-11 gate-ordering decision recorded before consensus/arbitration activation; unfencing performed under its own recorded authority confirmation; "no ADR-RX-01 implementation" honoured throughout. | AMENDED | foundations §7 items D/G L174, L177; DECOR.md L109 |
| C8 | Updated cluster capability assessment recorded on the truth scale with §12-style claim triage, re-answering the §7 chain question from demonstrated evidence. | AMENDED | assessment §7 L142–184; §12 L313–340 |

---

## 10. Risks

Newly identified or re-surfaced for Batch O execution. R1–R3 are critical and carry
explicit authority confirmations (§6).

| # | Risk | Severity | Evidence | Mitigation |
|---|---|---|---|---|
| R1 | **Unfencing authority tension.** The A1 lift authorises cluster execution but does not explicitly name removal of the `ChorusExecutor` surface fence, which D6-G classifies as "a certified-surface behaviour change requiring its own authority event, separate from any activation grant" (foundations §7 L177). Work on O1 could drift into an unauthorised certified-surface behaviour change. | Critical | foundations.md §7 L177; assessment blocker 2 L166 | §6 item 1: explicit tech-lead confirmation required before fence removal; this evaluation does not decide it; executor-body implementation proceeds behind the fence until then. |
| R2 | **Coverage-before-activation ordering discipline.** Implementation pressure could invert the ordering (multi-persona execution before the O6 corpus exists), violating an inherited binding constraint. | Critical | Batch N DECOR.md L75; foundations §6 step 2 L157; DECOR.md L103 | O6 is the recorded gate for execution testing (§8); C5 makes the ordering a closure criterion. |
| R3 | **CR-11 undecided.** Consensus/arbitration activation order and interaction semantics are undefined and "required input, not a formality" before activation (foundations §7 L174). Risk: activating either mechanism inside O3 without the recorded decision. | Critical | foundations.md §7 L174; assessment blocker 9 L173 | CR-11 recorded as an explicit gate inside O3 (§8); C7 records the decision as a closure criterion. |
| R4 | **TIER-2 charter provenance / LOW opening confidence (40).** Batch N closed without leaving a successor charter; Batch O scope was derived from documentary substitutes, with recorded opening assumptions. Risk: interpretation drift between the SUCCESSOR_INPUTS framing and execution. | Medium | .fugue/state/tranche-open-report.md L226–243; active-tranche.md L18 | This evaluation is the confirming review DECOR reserved; scope, streams, and criteria are now explicit (§5, §8, §9). |
| R5 | **Skeleton-docstring drift on the exact files cluster work touches** — both files "declare 'No logic is implemented…' while their bodies implement validation/policy logic"; the foundations record notes disposition "so implementers are not misled". | Medium | foundations.md §8 item 1 L186; assessment blocker 14 L178 | Deferred with a first-contact tech-lead grant requirement (§7 row 7); drift recorded and visible. |
| R6 | **Sutarti internals unassessed** — "Existence-level grounding only"; distributed-runtime internals may hold unknowns that surface during implementation. | Medium | foundations.md §1 L30; assessment blocker 15 L179 | Adopted into O8; existence-level claims are not upgraded without the assessment. |
| R7 | **Live environment bounded.** Live validation depends on a single remote Ollama host (192.168.68.86:11434, model gemma4:12b); host unreachability silently skips live branches. Risk: false validation confidence from skipped live coverage. | Medium | assessment §12 L326 (one provider family, one host, one model); §12 L330 (live-skip never executed) | O7 validates the live-skip branch (SUCCESSOR_INPUTS §4.4 item 18); C6 requires it. |
| R8 | **Baseline review deferred.** The Batch N post-reconciliation baseline review is due and unchanged (O-R8); FM findings remain unreviewed during Batch O execution. Risk: methodology debt accumulates silently. | Low | DECOR.md L19 (O-R8); SUCCESSOR_INPUTS row 12 L47 | Baseline Review Procedure confirmed as the destination (§7 row 12); review remains due. |
| R9 | **Roadmap artefact divergence.** The RC-Journey alignment plan still records the superseded Batch O definition ("Full-System Determinism & SHA Pinning"); amending that file is a separate-authority roadmap matter (O-R2). Risk: a future reader treats the stale roadmap entry as authoritative. | Low | DECOR.md O-R2 L13 (supersession recorded; previous definition at conversation_history/RC-Journey/HITL-3-to-RC-Alignment.md §3.4 L143–146) | O-R2 records the supersession; this record restates the active charter; flagged for the roadmap authority. |

---

## 11. Evaluation Outcome

**READY WITH RECORDED RISKS.**

Batch O is execution-ready within the §6 authority boundaries. Before three specific
gated acts, the recorded tech-lead confirmations are required — they are recorded here
as standing items, not decided by this evaluation:

1. **Unfencing `ChorusExecutor`** — explicit tech-lead confirmation before fence
   removal (D6-G, foundations §7 L177).
2. **Consensus/arbitration activation** — the CR-11 gate-ordering decision recorded
   before activation (D6-D, foundations §7 L174), gating inside O3.
3. **Skeleton-docstring alignment** — explicit tech-lead grant at first contact with
   `cognition/governance/arbiter.py` or `cognition/cluster/model.py`
   (foundations §8 item 1 L186).

**Determination classifications:** strategic objective, capability objective, scope,
deferred-item dispositions, and work streams — KNOWN (recorded authority + documentary
evidence, cited per row). Closure criteria — KNOWN as derived-and-amended per O-R6
(amendable while open). Risks — KNOWN as evidenced; their resolutions (unfencing,
CR-11, docstring grant) are decision-shaped and reserved to tech-lead authority.

No implementation work begins under this evaluation. Next step: the first
implementation work unit under the approved ordering (§8), within the §6 boundaries.

---

## 12. Resolution Addendum — 2026-10-08 (post-evaluation authority)

The three standing confirmations of §11 were dispositioned by the tech-lead Execution
Authority Addendum 2026-10-08 (authority: figurativelycthulhu; verbatim in
session-log.md §O.2; rulings O-R9/O-R10/O-R11 added to DECOR.md):

1. **Unfencing** — authorised by O-R9 (Batch O only, six A1 objective areas; satisfies
   the D6-G separate-authority requirement, foundations §7 L177). Risk R1 → RESOLVED
   (authority recorded; the act remains to be performed and evidenced during execution).
2. **Consensus/arbitration ordering** — decided by O-R10: consensus activation precedes
   arbitration activation; activation of arbitration before consensus is not authorised.
   Satisfies CR-11 (foundations §7 L174). Risk R3 → RESOLVED (decision recorded; the
   ordering is binding inside O3).
3. **Outcome acceptance + commencement** — O-R11 accepts "READY WITH RECORDED RISKS"
   and authorises commencement with O4 (Cluster Entry Wiring) under the approved §8
   ordering and §6 boundaries.

The docstring-alignment grant (§6 item 3; §7 row 7) remains required at first contact
with `cognition/governance/arbiter.py` or `cognition/cluster/model.py`. C7's authority
preconditions are now recorded; the gated acts themselves remain to be performed and
evidenced during execution. Closure criteria remain amendable while the tranche is
open.