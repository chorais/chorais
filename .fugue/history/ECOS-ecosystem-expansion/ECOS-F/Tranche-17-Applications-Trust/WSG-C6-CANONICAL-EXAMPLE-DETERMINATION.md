# WSG-C6 — Canonical Example Determination

> Commission: AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 (§11 WSG-C6)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G determination record (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — DETERMINATION COMPLETE · ACCEPTED (CANONICAL-01-DISPOSITION-01 §1, 2026-12-10)

## 1. Deliverable Index (commission §11)

| ID | Deliverable | Record |
|---|---|---|
| WSG-C1 | Confidence Family Canonical Example (EX-CONF) | `WSG-C1-CONFIDENCE-FAMILY-CANONICAL-EXAMPLE.md` (this directory) |
| WSG-C2 | Knowledge Exchange Canonical Example (EX-EXCH) | `WSG-C2-KNOWLEDGE-EXCHANGE-CANONICAL-EXAMPLE.md` |
| WSG-C3 | Lens Behaviour Canonical Example (EX-LENS-101) | `WSG-C3-LENS-BEHAVIOUR-CANONICAL-EXAMPLE.md` |
| WSG-C4 | Operator Guide Companion | `WSG-C4-OPERATOR-GUIDE-COMPANION.md` |
| WSG-C5 | Developer Guide Companion | `WSG-C5-DEVELOPER-GUIDE-COMPANION.md` |
| WSG-C6 | Canonical Example Determination | this record |
| — | Commission act of record | `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01.md` (filed verbatim 2026-12-10) |

## 2. Validation posture — executed, not merely authored

Every walkthrough command in WSG-C1 §4–§6, WSG-C2 §4–§6 and WSG-C3 §5–§7
was **actually executed** on 2026-12-10 against throwaway sandboxes
(`/tmp/conf-lens-demo`, `/tmp/exch-demo`), with quoted outputs taken from
real runs. This is what converts the examples from documentation into
verified teaching assets (commission §2: validation, documentation,
teaching, onboarding and operational assets simultaneously):

- **EX-CONF:** assertion confidence declared/read/queried; understand
  confidence basis digest-influence + out-of-range refusal; lrv EX-B1
  descriptor run (9 families, 1 value) and byte-identical journal replay
  (digest `29617c3e…`) into a fresh root.
- **EX-EXCH:** full steward A → export → exchange point → steward B
  import flight; provenance extension verified on the imported artefact;
  governance records persisted; wrong-agreement refusal (store empty);
  write-once re-export collision (exit 1); tampered-copy integrity
  refusal recorded as a Review/Challenge governance record.
- **EX-LENS-101:** single-lens vocabulary/conditioning differential;
  chain-order differential (all three digests differ); conflict-strategy
  visibility vs priority differential; `understand` verified read-only.

## 3. Acceptance criteria (commission §9)

| AC | Requirement | Verdict | Basis |
|---|---|---|---|
| AC-WSG-C1 | EX-CONF completed | **MET** | WSG-C1 — all four required outputs (operator/developer/replay walkthroughs + canonical explanation) |
| AC-WSG-C2 | EX-EXCH completed | **MET** | WSG-C2 — all four required outputs (operator/developer/governance walkthroughs + canonical explanation); builds on OUV-4 evidence of record |
| AC-WSG-C3 | EX-LENS-101 completed | **MET** | WSG-C3 — accepted corpus (City/Forest/River/Hospital/Climate) + verified deterministic re-demonstration |
| AC-WSG-C4 | Every example contains a replay path | **MET** | WSG-C1 §6 (twin + determinism); WSG-C2 §7 (replay reference + OUV-4 B5); WSG-C3 §8 (determinism + pinned corpus journals) |
| AC-WSG-C5 | Every example contains a governance explanation | **MET** | WSG-C1 §7; WSG-C2 §6 (refusals) + gates; WSG-C3 §9 |
| AC-WSG-C6 | Every example contains a stewardship explanation | **MET** | WSG-C1 §8; WSG-C2 §9; WSG-C3 §10 — domains mapped, non-applicable domains recorded as such (never forced) |
| AC-WSG-C7 | Independent operator can follow the example | **MET** | WSG-C4 companions the three examples; all commands executed and outputs quoted verbatim; prerequisites stated; failure modes catalogued |
| AC-WSG-C8 | Independent developer can follow the example | **MET** | WSG-C5 surface map + invariants + invocation guidance (CF-WSG-5) |
| AC-WSG-C9 | Future agent can use the examples as documentation input | **MET** | Evidence-cited throughout; WSG-C5 §2 locator map + §8 extension guidance; walkthroughs are executable integration material |
| AC-WSG-C10 | No example requires RTM, CEM or programme history | **MET** | Each example's §0/§2 stands alone; only where a claim is authoritative is the model-of-record passage cited (and quoted) |

## 4. Quantitative thresholds (commission §10)

| TD | Threshold | Result |
|---|---|---|
| TD-WSG-C1 | 3/3 canonical examples completed | **3/3** |
| TD-WSG-C2 | 100% contain replay guidance | **100%** (AC-WSG-C4) |
| TD-WSG-C3 | 100% contain stewardship mapping | **100%** (AC-WSG-C6) |
| TD-WSG-C4 | 100% contain governance explanation | **100%** (AC-WSG-C5) |
| TD-WSG-C5 | 100% traceable to accepted evidence | **100%** — traceability registers in WSG-C1 §9, WSG-C2 §10, WSG-C3 §11 |

## 5. Carry-forward disposition (R-17-6 continuity)

| Item | Prior status (WSG-D7 §4.1) | Status after this commission |
|---|---|---|
| CF-WSG-1 EX-CONF | ADOPTED — SCHEDULED (P2-1) | **EXECUTED** (WSG-C1); remains referenced by future WS-G/WS-S work unless superseded by Authority act (commission §13) |
| CF-WSG-2 EX-EXCH | ADOPTED — BASIS REALISED (P2-2) | **EXECUTED** (WSG-C2), building directly on OUV-4/Model-1 accepted evidence |
| CF-WSG-3 EX-LENS-101 | ADOPTED — SCHEDULED (P2-3) | **EXECUTED** (WSG-C3) using the accepted lens corpus |
| CF-WSG-4 Stewardship Naming Guidance | Binding now | **Applied throughout** — domains presented as stewardship responsibilities, never runtime services; non-applicable domains recorded, not forced |
| CF-WSG-5 Invocation Guidance | Binding now | **Applied** — conditioning/multi-perspective/perspective-set triangle stated as binding (WSG-C5 §4) |
| DP-1..DP-6 | Binding on WS-G documentation | **Dispositioned** (WSG-C5 §7) — DP-5 (Operational Recovery) honestly recorded as doctrine-pointer + open work, not claimed realised |
| CF-LRV2-1..3 / CF-WSS-1..2 | Routed (future-LRV2 / WS-S) | **Unchanged** — untouched by this commission, recorded for non-disappearance |

## 6. Honest disclosures (anti-hallucination discipline)

1. **Confidence Source** has no standalone ratified definition act of
   record; WSG-C1 §3 teaches the realised form (declared evidence
   `source:` + declared provenance) and records the gap as a say-so
   finding. A definition act is Authority scope, not WS-G work.
2. **Confidence replay is not a `cmd/lattice` subcommand** — it lives on
   the Reference/Runtime replay surfaces (`cmd/lrv`, `cmd/lifecycle`);
   recorded in WSG-C1 §6 so nobody hunts for a verb that does not exist.
3. **Corpus provenance** — the five accepted lens subjects are evidenced
   by LV-02 live-run arms (LLM captures, 684/684 checks PASS); the
   deterministic re-demonstration uses the estate's four Active lenses.
   The real-world vocabulary map is harness-declared, not persisted as
   FA-LENS records. Both facts of record; neither upgraded.
4. **Record-family conflation risk** — `FD-EXCHANGE-RECORDS.md` documents
   the ADR-0130 discovery-exchange family, not the Model-1
   `lattice-exchange` records; disclosed in WSG-C2 §8.5.
5. **Sandboxes are ephemeral** — the verification outputs lived in
   `/tmp`; the canonical examples embed the commands, key outputs and
   digests verbatim so the evidence survives. Re-execution is
   reproducible from the documents alone.
6. **No `lrv` behavioural change** was made or needed (ADDENDUM-01 §§5–7:
   documentation produces no behavioural change; no escalation class
   exercised).
7. **Open surfaces remain open** — Iceberg preservation, RegistryHub
   administration, governance interaction surfaces, SDK: unchanged
   open work (WSG-C4 §7); nothing promoted by this commission.

## 7. Determination

The WS-G Canonical Example Programme under
AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 is **COMPLETE against its stated
scope** (§§3–11): three canonical examples realised, both guide
companions produced, all acceptance criteria MET, all quantitative
thresholds met at 100%. The commission's distinguishing requirement —
canonical *usability* examples versus the canonical *validation*
examples of Tranche-15 (§12) — is satisfied in kind: the former prove
behaviour, these teach it, and every taught behaviour was first
observed in execution.

**Authority-observation alignment (§13):** a future developer, operator
or auditor can now answer *What is confidence?*, *How does knowledge
move?*, and *Why do lenses matter?* from single canonical records,
without reconstructing answers from programme history. These records
are of permanent-programme-knowledge character per commission §13 and
are binding reference inputs for future WS-G and WS-S work unless
explicitly superseded by Authority act.

**Permanence posture:** the examples cite accepted evidence (models of
record, OUV-4 disposition, LV-02 corpus) and realised repository
locators; their teaching claims are anchored to behaviours verified in
execution on 2026-12-10 and reproducible from the documents alone.

**Confidence Score: 87 · Level: HIGH** — all verdicts citation-anchored
and execution-verified; every known edge recorded as a disclosure, none
smoothed over (Governance Core anti-hallucination rule 7).

## 8. Next authority decision points

1. **P2 remainder** — SDK seam (P2-5) remains the open P2 item; the SDK
   gap is recorded (WSG-C5 §5).
2. **P3 operator-surface packages** — RegistryHub administration,
   governance interaction surfaces.
3. **P4 preservation package** — Iceberg surfaces, behind AG-1/AG-3.
4. **P5 service interfaces** — only after WS-S trust-fabric posture (AG-4;
   CF-WSS-1..2 unstarted).
5. **Authority-scope items surfaced by this commission** (optional acts):
   a ratified Confidence Source definition (WSG-C1 §3); none other —
   everything else proceeded without new authority questions.
