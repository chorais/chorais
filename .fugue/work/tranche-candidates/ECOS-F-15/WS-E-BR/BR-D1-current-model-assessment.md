# BR-D1 — Current Model Assessment

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-REVIEW-01 (COMMISSIONED) §§1–2 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->
<!-- Sequencing note: this pack is dispositioned by the conclusions of AUTHORITY-ECOS-F-15-WS-E-ASSUMPTION-CHALLENGE-01 (AC-D1..D6, same tranche-candidates tree) per the commissioned run order. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Subject under assessment:** the WS-E-SR recommended chain `Stimulus → Signal → Handler → Candidate → Governance → Evolution`

---

## 1. The challenge is upheld

The Authority's challenge (§2) is **correct**: the SR chain over-generalised the evolution pathway. The Assumption Challenge falsified universality from the model's own sources (AC-D1 §1):

1. WS-E-SR-D2's own row BF-9 terminates with no candidate, governance or evolution;
2. the realised dispatcher's `DispatchOutcome` space (delivered / failed / Unrouted) contains non-governed outcomes by design;
3. SCR-9-2's closed set permits record-only and typed-failure resolutions;
4. HR-3 as drafted already admitted records and telemetry as outputs.

Three of eight signal families make the evolution chain **Invalid** (Runtime, Discovery, Replay); one makes it **Required** (Review); the rest **Optional** (AC-D2 §3).

## 2. What the assessment finds in the current model

| Component | Verdict | Detail |
|---|---|---|
| `Stimulus → Signal → Handler` | **Sound — universal** | Ratified and realised (IA-06; `internal/stimulus`; M-B4-3). No challenge evidence touches it. |
| `Handler → Candidate` | **Not universal — family-bounded** | Candidacy is doctrine-granted to specific families (F-4 Required; F-2/F-3 conditional) and prohibited in three (AC-D3 §2). |
| `Candidate → Governance` | **Sound — branch-local** | Within the branch, intact and strengthened: candidacy is now the exception, so every candidate reaching governance is doctrine-justified. |
| `Governance → Evolution` | **Sound — branch-local** | Succession-only evolution (MUT-1..8; DG-10 §16) untouched by the challenge. |
| Chain as a whole, claimed universal | **Falsified** | AC-D2 §5: "specialised and a broader model required" — defensible; universality indefensible. |

## 3. The behaviours the current model cannot host (commission §2 list)

Tracing, alerting, metrics, telemetry, replay monitoring, security watches, runtime diagnostics — all evaluated in AC-D1 §2 (CX-1..CX-15). All terminate lawfully as Observational or Operational outcomes; **security watches** are corpus SILENT (no ratified surface — Future Concern, AC-D6 §3.4). None requires candidacy; none may be forced through governance intake without doctrinal violation (F-5/F-7/F-8 candidacy prohibitions are independently grounded — AC-D3 §3.3).

## 4. Root cause of the over-generalisation

Not architectural error — **jurisdictional drift in drafting**: the SR chain was derived for evolution behaviour and then stated as governing all flows (D2 preamble) and all handler outputs (HR-3 "governed outcomes"). The estate itself never supported the universal claim. The correction is terminological and scoping, not structural (AC-D6 §1: "the architecture survives; the universality claim does not").

## 5. Assessment conclusion

The current model is **half right and precisely wrong where it overreaches**: correct as the law of the knowledge-evolution branch; incorrect as the law of behaviour. BR-D5 states the corrected canonical chain.

*End of BR-D1.*
