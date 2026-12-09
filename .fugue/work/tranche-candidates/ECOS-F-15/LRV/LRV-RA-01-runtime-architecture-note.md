# LRV-RA-01 — LRV Runtime Architecture Note — What is cmd/lrv?

**Status: CANDIDATE — COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded.**

Directive: AUTHORITY-ECOS-F-15-LRV-PC02-DISPOSITION-01 §6 — determine what `cmd/lrv` is; explicitly determine whether LRV is best understood as **A Descriptor-Driven Understanding Environment**, **A Reduced Lattice Runtime**, or **Something Else**; answer the Authority's question — is lrv execution essentially *"a clean-room temporary lattice constructed from a descriptor"*; compare LRV and LRV2 and explain what each validates and what each does not validate. Grounded in the realised code (`lattice/cmd/lrv/main.go`, `provider_llm.go`) — every claim below is code-anchored, not narrative.

---

## 1. Execution Anatomy (code of record)

One `lrv` execution proceeds, in order:

1. **Descriptor bridge (A1-REALISATION-01 §5).** `-descriptor` is loaded, validated and digested (`descriptor.LoadValidated`) **before any runtime stage**. Refusal is fail-closed: a refused descriptor produces no runtime inputs, no estate writes and no journal (AC-A1-R-8). Without a descriptor the run executes the disclosed P4 interim CLI-flag carriage. Descriptor/runtime mismatch (overriding `-example`/`-lenses`) is refused, never silently resolved (RAT-A1-R-F4).
2. **Binding.** Runtime inputs are derived generically from descriptor data — example identity, reasoning question (one declared question per run; PC-02 Independent Runs), lens chain, declared evidence corpus, and (on named-perspective runs) the PI-1..PI-5 conditioning block with declared confidence families validated against the vocabulary of record. There is no example-specific branch (AC-A1-R-7).
3. **Clean-room estate.** The harness opens its own filesystem provider over a **temporary root** (`os.MkdirTemp("lrv-harness-*")`, removed at exit unless `-root` names one). It **crafts the declared perspective and lens records through the validated admission path** into that estate. Nothing outside the root is touched.
4. **Runtime stage chain RS-3 → RS-15 — executed through the real runtime packages, not reimplemented:** `internal/perspective` (RS-3 invoke, RS-4 initial working set + M-C1-3 evaluation), `internal/lens` (RS-5 lens chain, RS-6 interpretive synthesis), `internal/generation` (RS-7 reasoning goal, RS-8 strategy, RS-9 provider execution, RS-10 validated understanding result, RS-11 proposals, RS-13 candidates, RS-14 engram candidate, RS-15 governance handoff), `internal/understandingevent` (RS-12 — the event completes as history and is **never persisted**).
5. **Generation conditions, never records.** RS-7..RS-15 produce conditioned estates in memory; **nothing is written to the knowledge estate** — no assertion is created, no engram is admitted, no governance decision is made. Governance intake is the RS-15 handoff boundary only; the behaviour plane is explicitly recorded as not exercised.
6. **Replay.** Every replayable stage is re-derived in the same run (`ReplayEngramCandidate`, `ReplayGovernanceHandoff`, et al.) and the pair digests are journaled — replay evidence is produced, not asserted.
7. **Journal.** J-1..J-15 is written write-once to the named output path; the ephemeral estate is discarded. The journal — not the runtime state — is the durable output.

Providers: `echo` (deterministic provider of record — every recorded digest invariant) or `llm` (live capture-and-pin transport; declared quotations bound from descriptor evidence; raw transport captured verbatim into write-once capture directories).

## 2. Determination

**LRV is best understood as A Descriptor-Driven Understanding Environment.**

The Authority's phrasing is accurate at the execution level, with one precision: each `lrv` execution is **a clean-room temporary Lattice execution constructed from the descriptor of record** — a real filesystem estate, real validated admission and crafting paths, the real runtime stage chain RS-3..RS-15 with unmodified semantics — from which only the journal and replay evidence survive. The environment framing adds what the execution phrasing omits:

- it is **descriptor-driven** — the descriptor of record is the sole source of execution identity, questions, perspectives, lens chain, evidence and confidence families; the harness holds no example-specific logic;
- it is an **understanding environment** — the executed capability is understanding generation over a declared corpus under a declared perspective, conditioned per PC-02, journaled evidence-first;
- it is **evidence-producing, not state-producing** — the durable artefact of every run is a write-once journal; the knowledge estate is deliberately ephemeral.

## 3. Why not "A Reduced Lattice Runtime"

The phrase would misdescribe the realisation in both directions:

- **Not reduced:** no stage is reimplemented, stubbed or simplified. Every stage executes through the same validated runtime packages the platform itself uses (`internal/perspective`, `internal/lens`, `internal/generation`, `internal/understandingevent`, `internal/journal`, `internal/confidence`, `internal/contract/gen`). A `lrv` run is not a toy model of the stage chain — it **is** the stage chain, admitted through the same constructors and discipline guards (DG boundaries, fail-closed refusals, write-once).
- **Not the full runtime either:** the environment deliberately exercises the understanding spine only. There is no persisted knowledge estate surviving the run, no query or selection over stored knowledge, no governance decisions (intake boundary only), no discovery, no behaviour dispatch, and RS-1 (event) / RS-16 remain the documented out-of-scope boundary of record. "Reduced" would imply capability removed from the runtime; what is actually bounded is the **scope of the environment**, not the semantics of the stages.

## 4. LRV vs LRV2 — What Each Validates

| | **LRV** (realised, PC-02 COMPLETE · ACCEPTED) | **LRV2** (FUTURE PREPARATION ONLY — AUTHORITY-ECOS-F-15-LRV2-COMMISSION-01) |
|---|---|---|
| Chain of record | **Descriptor → Harness → Runtime → Journal** | **Empty Lattice → Knowledge Seeding → Assertions → Relationships → Engrams → Query → Selection → Understanding → Evolution** |
| Knowledge substrate | Ephemeral clean-room estate per run; **descriptor-declared evidence only** | **Persisted artefacts** — the runtime operates on stored knowledge it previously generated, not example evidence alone |
| Input model | Descriptor of record (declarative data; examples are data, not code) | Seeded knowledge domains (Sun: Ra · Apollo · Geocentric · Modern Astronomy · Observed · Inferred; Disease: Humoral · Miasma · Germ Theory · Systems Biology) |
| Understanding | Conditioned per perspective/lens/question (PC-02 realised); multi-truth-model preservation without collapse | Understanding **over stored knowledge** — retrieval, selection and conflict against what the system itself previously asserted |
| Durable output | Write-once journal + replay pair (the trust surface) | Persisted knowledge estate that survives and evolves across runs |
| Governance | RS-15 handoff boundary; intake only; no decisions | Knowledge evolution — maturity/re-evaluation candidates against persisted state (per LRV2-COMMISSION-01) |
| Validates | Descriptor-driven execution; perspective/lens/question/assertion-prioritisation conditioning; confidence-family modelling; content-level perspective divergence (AC-K1-11); replay reproduction; journal as independent reviewer trust surface; fail-closed refusals | Knowledge Creation · Retrieval · Conflict · Evolution · Replay **using persisted artefacts rather than descriptor-only evidence** |
| Does not validate | Knowledge persistence beyond the run; seeding; query; selection; evolution; engram admission; governance decisions; discovery; behaviour dispatch; RS-1/RS-16 | The descriptor-driven conditioning mechanics themselves (inherited from LRV as accepted foundation); the per-run journal trust-surface discipline is exercised, not re-proven |

**The distinction of record (PC02-DISPOSITION-01 §7, preserved):** LRV validates **Descriptor → Understanding → Journal**; LRV2 is intended to validate **Seeded Knowledge · Stored Assertions · Stored Relationships · Stored Engrams · Query · Selection · Understanding · Evolution through persisted artefacts**. The distinction shall remain explicit.

## 5. Consequence for the Corpus

Every future LRV example (EX-P5, SUN corpus extensions) is authored as **descriptor data** and executed by this environment without harness modification — the accepted architecture of record (Descriptor → Harness → Runtime → Journal, LRV-H1-A1-REALISATION-DISPOSITION-01 §5). LRV2, when commissioned, will replace the ephemeral clean-room estate with a persisted one and replace descriptor-declared evidence with stored knowledge — the environment's stage chain and journal discipline carry forward unchanged.

---

*Grounding: `lattice/cmd/lrv/main.go` (execution anatomy; storage substrate; stage chain; replay; journal construction), `cmd/lrv/provider_llm.go` (live transport), `internal/{descriptor,generation,journal,lens,perspective,understandingevent,confidence,store/fs}` (runtime packages of record). Acts: PC02-DISPOSITION-01 §6/§7; LRV2-COMMISSION-01; LRV-H1-A1-REALISATION-DISPOSITION-01 §5.*
