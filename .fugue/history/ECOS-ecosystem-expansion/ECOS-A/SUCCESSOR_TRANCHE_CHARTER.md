# SUCCESSOR TRANCHE CHARTER — ECOS-B (candidate) — Lowering Pipeline Unification

```text
Status:
DRAFT

Authority:
NOT APPROVED
```

**Origin:** Generated from ECOS-A closure evidence by `fugue-tranche-closure` v1.0 Phase 9 → successor-charter-formation procedure v1.0, 2026-10-19.
**Originating tranche:** ECOS-A — Stage & Action Semantics Unification (DECOR-ECOS.1), CLOSED 2026-10-19.
**Creation source:** `SUCCESSOR_INPUTS.md` (this closure) + `reconciliation-report.md` + `ratification-record.md` + `BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md`.
**This charter does not create, open, or approve a tranche and grants no authority.** Approval is a separate human authority decision. ECOS-B remains NOT OPENED (ratification ruling; tranche map).

---

## 1. Charter Status

- **Status:** DRAFT — successor-planning evidence only.
- **Authority:** NOT APPROVED. Possible approval outcomes (APPROVED / APPROVED WITH AMENDMENTS / REJECTED / SUPERSEDED) are reserved to authority.
- **Consumption:** a future `fugue-tranche-open` charter evaluation may consume this charter if and only if authority approves or amends it; otherwise the next opening reconstructs mandate through its own governed process.

## 2. Proposed Successor Identity

- **Proposed identifier:** ECOS-B
- **Proposed formal name:** Lowering Pipeline Unification
- **Provenance:** recorded starting topology (`programme-map.md` §3; tranche map row "ECOS-B — Lowering Pipeline Unification — NOT OPENED — deps: ECOS-A"). Not invented by this closure; taken from the recorded programme topology.

## 3. Strategic Objective

Advance the ECOS programme's outcome **O2 — "One lowering pipeline — deterministic, round-tripable, per-surface provenance preserved"** (`programme-completion-model.md` §2) by extending the converged, single-authority lowering estate that ECOS-A established and verified, so that the lowering pipeline is demonstrably round-tripable and provenance-preserving across the surfaces that consume the ratified semantic contract — completing the pipeline half of the programme's "one model, one pipeline" foundation before the registry-consolidation tranche (ECOS-C) and the provider/plugin formalisation tranches (ECOS-D+) consume it.

## 4. Capability Objective

Close the capability gap between the ECOS-A-verified baseline (single lowering authority `chord/lowering/`, digest posture option (b) ratified, executed-path C1–C5 evidence, `scena_provenance.py` per-surface-provenance precedent) and the O2 end-state: **round-tripability and per-surface provenance preservation demonstrated as properties of the lowering pipeline** rather than as precedents. Traceable to: capability assessment §9.2 (baseline inputs ECOS-B would inherit; the precedent observation) and programme-completion-model §2 O2 (currently recorded UNSATISFIED at programme level).

## 5. Evidence Basis

| Category | Evidence |
|---|---|
| Capability findings | `BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md` §4 (determinism/CDC), §5 (single lowering authority + AO-1/AO-3 fresh verification), §9.2 (ECOS-B baseline inputs; "no ECOS-B-blocking residue visible at capability level" — forward-looking observation) |
| Deferred work | `reconciliation-report.md` §6.2 (15 DEFERRED rows) → §7 routing (14 rows; none routes into ECOS-B implementation by default) |
| Routed work | `reconciliation-report.md` §7 rows 1–14 with recorded destinations; `SUCCESSOR_INPUTS.md` §1 |
| Authority decisions | AO-1..AO-5 (WU-3 baseline ratification); ADR-0094 ratified; ADR-0078 ratified conditioned C1–C5 with option-(b) digest posture and providers-dialect ruling; AD-4/AD-16 (specification = tranche-record material); ratification ruling 2026-10-19 (ECOS-B NOT OPENED; residual destinations unchanged) |
| Closure findings | `closure-record.md` (this closure); `ECOS-A-TRANCHE-CLOSE-REVIEW.md` §5 (exit expectations MET) |

## 6. Proposed Scope (candidate items only — recommendations, not approved work)

IN SCOPE (evidence-supported candidates):

1. **Round-trip property work for the lowering pipeline** — extend the verified lossless digest chain (WU-3D assimilation; WU-6 D2/D3 wiring) into demonstrated round-trip behaviour across the surfaces lowering serves (O2).
2. **Per-surface provenance generalisation** — generalise the `scena_provenance.py` pattern (WU-8) to further lowering surfaces where evidence shows an O2 gap.
3. **Consumption of the ratified digest posture** — complete any remaining option-(b) posture consumption in lowering surfaces, on C1–C5 terms.
4. **Charter-evaluation adoption decisions** for the routed remainders in `SUCCESSOR_INPUTS.md` §1 — adoption only where the charter evaluation explicitly records justification (default: destinations unchanged).

## 7. Proposed Non-Goals

OUT OF SCOPE:

- **ECOS-D routed items** — §A1 CLI Mode B transport wiring, operator-facing provider invocation, E1 S7 stale pin (rows 1–2): owned by ECOS-D.
- **XM8 reconciliation and manifest work** (E3, row 4) — programme-close owned; no refreeze.
- **Distributed substrate / mesh / Sutarti / endpoint-estate work** — SC5/E9-gated; AD-63 findings belong to the distributed/web endpoint estate (row 10).
- **HITL-4 concerns** — multi-node/networked validation remains out of scope.
- **Registry consolidation** — ECOS-C territory ("unify first, extend second").
- **Retirement-stream execution** — E6/G6 residuals route to authority per item (row 9); no absorption without explicit commissioning (AD-25).
- **Standing pauses** — "No ADR-RX-01 implementation" (in force); cluster authority ungranted; P-R2 expired; O-R10 binding. No pause is lifted as a side-effect of any work.
- **No per-surface semantic forks** — AO-1/AO-5 posture: no compatibility architecture, no secondary execution paths, no new lowering authorities.

## 8. Authority Requirements

- **Authority required (not yet present):** tranche-opening authority for ECOS-B via `fugue-tranche-open` (charter evaluation + verbatim grants — the A1/A2/A3 pattern). Any ADR-RX-01 lift = its own recorded authority act. Any certified-surface authority event for provider-path/transport work = separate recorded authority (inherited constraint; relevant to ECOS-D, flagged here for boundary honesty).
- **Authority already present (inherited baseline):** AO-1..AO-5 posture; ADR-0094 and ADR-0078 (conditioned) ratified; assimilation-not-adaptation as the convergence pattern (AO-4); the converged architecture as the authoritative ECOS-A baseline (WU-3 re-evaluation).
- **Authority missing/unknown:** none identified beyond the opening authority itself; the charter assumes no authority it does not see recorded.

## 9. Entry Preconditions

| # | Precondition | Class | Basis |
|---|---|---|---|
| 1 | ECOS programme OPEN | MET | Programme opened 2026-10-15 (`programme-charter.md` §13) |
| 2 | Dependency ECOS-A closed | MET (upon this closure) | ECOS-A CLOSED 2026-10-19; tranche map updated accordingly |
| 3 | Converged baseline ratified and evidenced | MET | Ratification record 2026-10-19; capability assessment 5/5 EVIDENCED (93 HIGH) |
| 4 | ECOS-B charter evaluation performed by authority | UNMET | The mandatory separate authority decision this charter exists to inform |
| 5 | ECOS-B opening authority granted verbatim | UNMET | Follows (4); never assumed by closure |
| 6 | Debt-register consumption at charter evaluation (§-rows relevant to lowering) | UNMET | Mechanism recorded (tranche-map opening rules; A-R2/A-R3/A-R4 precedent) |

No automatic conversion of UNMET → MET is allowed or performed.

## 10. Candidate Work Streams (recommendations only — not approved work units)

| Candidate stream | Purpose | Evidence basis |
|---|---|---|
| C-1 Round-trip evidence programme | Demonstrate deterministic round-trip behaviour for the lowering pipeline on the surfaces O2 names | Capability §4/§5; WU-6 digest wiring; O2 text |
| C-2 Provenance-carriage generalisation | Extend the `scena_provenance.py` per-surface pattern to remaining lowering surfaces where evidence shows gaps | Capability §9.2 precedent note; WU-8 C1 projection records |
| C-3 Digest-posture completion | Finish option-(b) posture consumption in any remaining lowering surface, on ADR-0078 C1–C5 terms | ADR-0078 decision-form items 1–2; AD-29–AD-31 |
| C-4 Suite-baseline maintenance | Keep the stable known-red baseline fully attributed (raise-and-surface discipline) while adding lowering coverage | Mandate Q8 suite-green clause; capability §6; 8 recorded test-run artefacts |

## 11. Success Criteria

- **Strategic success:** O2 evidence posture present at ECOS-B closure such that ECOS-C/ECOS-D can consume the lowering pipeline without reconstructing its intent from history (completion-model AC1 pattern: capability demonstrated via the tranche's own ratified closure criteria).
- **Capability success (measurable, no implementation detail assumed):** (a) single lowering authority maintained (`chord/lowering/`; zero competing lowering paths — repeatable census); (b) round-trip and per-surface-provenance properties evidenced by recorded validation artefacts in `tests/results/ECOS/ECOS-B/`; (c) suite baseline stable with every failure raised, surfaced, and attributed (mandate clause); (d) no hidden compatibility architecture (zero prohibited patterns on fresh sweep).

## 12. Deferred Work Consumed

Intended absorption (subject to charter-evaluation adoption — each row default-retains its recorded destination):

| Item | Source | Rationale | Expected destination |
|---|---|---|---|
| O2 pipeline gap (round-trip + provenance) | `programme-completion-model.md` §2; capability §9.2 | The substantive gap ECOS-B exists to close | ECOS-B scope |
| Digest posture option (b) completion remainder | ADR-0078 ruling item 2; AD-29–AD-31 | Executed-path evidence complete; remaining consumption belongs with lowering unification | ECOS-B scope (if any remainder is evidenced) |
| Rows 1–14 of `SUCCESSOR_INPUTS.md` §1 | `reconciliation-report.md` §7 | Not absorbed by default — destinations unchanged | Recorded destinations (ECOS-D; programme closure; verification-suite owner; governance paths; authority per item; endpoint estate) |

## 13. Risks (evidence-backed only)

- **Authority risk:** opening ECOS-B without its own charter evaluation would repeat the mandate-reconstruction gap the formation procedure exists to close (procedure §Purpose; Batch-N→Batch-O precedent).
- **Capability risk:** CLI functional evidence is freshness-bounded (F-5) — any ECOS-B surface touching CLI must re-verify functionally, not by presence.
- **Dependency risk:** ECOS-C/ECOS-D both depend on ECOS-A/B surfaces (tranche map); premature scope drift into registry or provider territory would breach the "unify first, extend second" strategy (authority Q4).
- **Governance risk:** the known-red baseline (XM8; S7 pin) must remain attributed and never silently "fixed" — XM8 is programme-close owned (ratification ruling); S7 remediation is ECOS-D's (row 2).

## 14. Recommended DECOR Seed (advisory only — the opening DECOR remains a separate artefact)

- **Proposed DECOR anchor:** DECOR-ECOS.2 (ECOS-B Tranche Activation) — subject to authority.
- **Proposed mandate summary (draft):** unify and complete the lowering pipeline under the single lowering authority `chord/lowering/` — deterministic, round-tripable, per-surface provenance preserved — consuming ADR-0094, ADR-0078 (C1–C5, option-(b) digest posture), and the converged ECOS-A baseline without per-surface forks, with the existing tests and regression suite remaining green (failures raised and surfaced).
- **Proposed routing themes:** O2 completion; provenance-carriage generalisation; retirement-stream separation (AD-25); ECOS-D boundary respect (§A1 family stays routed); XM8 programme-close boundary.

---

## Confidence Assessment

- **Tier 1 (explicit approved successor-charter inputs): none** — no ECOS-B-specific successor charter input existed before this closure (the ECOS topology supplies identity and scope frame only). Weighted accordingly.
- **Tier 2 (closure evidence): primary basis** — the identity, scope frame, baseline inputs, and non-goals above trace to recorded, authority-accepted closure evidence (reconciliation 90 HIGH; capability assessment 93 HIGH; ratification record).
- **Tier 3 (indirect documentary substitutes): supporting only** — completion-model O2 text and the starting topology frame the strategic objective; both are recorded programme artefacts, not tranche-level evidence.
- **Confidence: MEDIUM-HIGH** — high for the inherited baseline facts (fresh-verified 2026-10-19), medium for the forward-looking objective framing (ECOS-B has no charter; its evaluation belongs to authority). Per the decoupling rule, confidence never converts to authority.

---

*Generated 2026-10-19 at ECOS-A closure. Status DRAFT; Authority NOT APPROVED. This charter creates no tranche, opens nothing, approves nothing, and grants no authority.*