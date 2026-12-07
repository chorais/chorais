# WS-E-RT-D3 — Signal Provider Architecture Assessment

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 §8 -->
<!-- Parent disposition: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 (DISPOSITION ISSUED · PASS) -->
<!-- Review executor session; this pack disposes nothing. Awaiting Authority disposition of THIS review. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** WS-E-RT-D1 (three declarations; floor constraint); WS-E-RT-D2 (matrix); WS-E-SR-D1 §5 (family derivation authority); DG-10 (runtime guarantees)

---

## 1. The three ownership models evaluated (disposition §8)

| Model | Shape | Strengths | Failures |
|---|---|---|---|
| **Family-Owned Retention** | Each family declares provider + policy + guarantee and owns the machinery | Doctrine-anchored; one declaration per family; replay obligations sit with the doctrine that created them | Families would own infrastructure: storage backends, compaction cadences, environment concerns — governance doctrine degrades into deployment config; eight families re-implementing ledgers |
| **Provider-Owned Retention** | The storage mechanism (ledger, telemetry backend) owns retention unilaterally | Operational simplicity; single implementation | The provider cannot know replay obligations — lineage and audit requirements are *family* knowledge (DP-DA-F). Risks Persist-Everything (provider hoards) or Persist-Nothing (provider evicts); replay guarantees become whatever the mechanism happens to do |
| **Policy-Owned Retention** | Deployment policy owns retention entirely | Environment-appropriate behaviour; cost/ops control | Replay class becomes deployment-dependent — "can it replay?" would differ per environment, breaking the estate's audit posture (G-R guarantees cannot vary by where you deployed) |

**All three fail as sole owners.** The failure of each is the same failure the Authority's §11 names: it collapses "what must replay" (doctrine) into "how storage behaves" (deployment).

## 2. Candidate question answered (disposition §8)

> Can Signal Family define **default Replay Class**, while Deployment Policy **overrides retention behaviour**?

**YES — RECOMMENDED, with one binding refinement: the floor constraint.**

- The **Family declares the Replay Guarantee** (doctrine floor: NONE/SUMMARY/HISTORICAL/AUTHORITATIVE, per RT-D2 §2) — invariant across every deployment.
- **Deployment Policy owns retention behaviour** — provider selection, storage medium, compaction, aggregation, cadence — and may override the family's *default retention class* upward (retain more than declared).
- **Floor constraint (RL-2):** policy may never undershoot the declared Replay Guarantee. A deployment whose policy would make an AUTHORITATIVE candidate un-replayable is a **conformance failure**, not a configuration choice.

Why the refinement is necessary: without RL-2, "override" could silently degrade replay — the exact Persist-Nothing extreme §11 forbids, reached not by decision but by configuration drift. With RL-2, the split model gives the Authority's preferred shape while keeping the guarantees non-negotiable.

**Answer to "who decides?" (disposition §11):** Doctrine decides what must replay (families declare; Authority disposes). Deployment decides how persistence is realised, within floors. Providers are mechanism, never policy.

## 3. Retention Provider placement

Providers are **family-neutral infrastructure** realising policy:

- `DISPATCH-LEDGER` — records dispatch outcomes, typed failures, dead-letter entries (RT-3). Formalises the realised `DispatchOutcome` recording; new Core WS-E scope (already routed via AC-D6 §3 `DEAD-LETTER` handler).
- `EVENT-PROJECTION` — the existing derivation path: envelope reconstruction from FA-UNDERSTANDING-EVENT carriage (`understandingevent/signals.go`; ADDENDUM-05 §7). Already realised; requires no new surface.
- `TELEMETRY-SINK` — RT-1/RT-2 traces, metrics, health, aggregates (F12-FC2 posture when formalised).
- `RECORD-ANCHOR` — not a new surface: RT-4 content persists in the ratified record classes it belongs to (candidates, lifecycle records, governance records). Providers never duplicate record-class storage; they reference it.

Providers never own guarantees and never mutate record classes — they are plumbing between the closed outcome spaces and storage, bounded by the same SRP-3/CONC-1 discipline as the dispatcher.

## 4. Conformance integration

Handler registration (WS-E-1 conformance check) gains: declared outcome class ∈ family matrix (AC-D3) **and** declared retention/replay conformance — policy floor ≥ family guarantee (RL-2), provider declared for any RT-2/RT-3/RT-4 outcome. A handler whose family is RT-1-only declares nothing to persist, which is itself the declaration.

## 5. Verdict

The **split model — Family-owned Replay Guarantees + Deployment-owned Retention Policy within floors + Provider-owned mechanism** — is RECOMMENDED as the Signal Provider Architecture. It matches the Authority's stated belief (§8), survives all three single-owner failure modes, and needs no new record classes, gates, or authorities (RL-2 is a conformance rule, not a governance surface).

*End of WS-E-RT-D3.*
