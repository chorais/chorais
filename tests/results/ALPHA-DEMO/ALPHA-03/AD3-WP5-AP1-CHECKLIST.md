# AD3-WP5D — AP-1 Presenter Checklist (ONE PAGE — FINAL GATE BEFORE ANY PUBLIC DEMONSTRATION)

**Tranche:** ALPHA-DEMO:3 · **Date:** 2026-11-23
**Rule:** this checklist is read and signed by the presenter before every public demonstration. Any unticked box = NO-GO. Evidence basis: `AD3-WP1-NARRATIVE-V1.md` §4 (binding presentation notes), :1 truthfulness audit, :2 AC-P33/AC-P35 dispositions, F-1/F-3 Authority dispositions.

---

## 1. Persona confidence & dissent — PIPELINE DEFAULTS, never self-reports  ☐

- [ ] I will say: "the consensus weighting the pipeline recorded" / "no dissent was recorded in this run".
- [ ] I will NEVER say: "the persona rated its own confidence", "the ethicist is 50% confident", "model-calibrated", "self-assessed".
- [ ] I know the displayed values are pipeline defaults (`0.5` / `false`) on the provider congregation path, and that relabelling is owned by the Authority (F-1: relabel, disclose, preserve — no rebuild in :3).

## 2. Arbitration vs consensus — `first_non_empty`, labelled  ☐

- [ ] I will say "consensus ranking" for the congregation path (weighted aggregation), and "arbitration, labelled `first_non_empty`" where arbitration is shown.
- [ ] I will NEVER call consensus "voting" or "averaging", and NEVER describe arbitration as "the group agreed".

## 3. Governance-present states — say what is there, only what is there  ☐

- [ ] When `governance_outcomes` shows `evaluated: true`, I will say: "governance evaluated this execution — policy 1.0.0, default profile".
- [ ] I will NEVER narrate per-persona governance decisions on the congregation beat (not implemented on this path — F-3: the rich governance story lives in the denial beat).

## 4. Governance-absent states — absence is reported, never papered over  ☐

- [ ] When no governance outcomes are recorded on a path, I will say: "no governance outcomes were recorded on this path".
- [ ] I will NEVER present absence as presence, skip the line silently, or imply evaluation happened when it did not.

## 5. Future direction — labelled, bounded, verbatim  ☐

- [ ] The direction line is delivered ONLY as: "The same envelope governs three kinds of storage today; it is designed so that many stores can join without the boundary moving" — explicitly labelled future direction.
- [ ] I will NEVER imply or say: mesh membership, placement, federation, live peers, DF-B, DF-C, "nodes participating".

## 6. Store versus Participant — the load-bearing word  ☐

- [ ] I will say **"store"** — never "participant", never "node" in the mesh sense — in every beat-5 sentence about scale.

## 7. Standing truthfulness discipline (carried from :2, still binding)  ☐

- [ ] Every digest I show comes from the run just performed — never rehearsal digests presented as live.
- [ ] Recorded runs are always announced as recorded ("this one is recorded").
- [ ] Failures are shown as failures (`status: failed` is truthful evidence); I never re-roll silently and present a survivor as typical.
- [ ] No fabricated metric, decision, confidence value or telemetry appears in any demonstrated path (AC-P33/AC-P35 dispositions binding).
- [ ] Operator surfaces show real execution state only; an empty (204) channel is narrated as "live and quiet", never dressed up.

## 8. Lineage honesty (if asked)  ☐

- [ ] Beat 3 (fabric): I will disclose that the demo collection alone contributes no edges — the advertisement fixtures carry them.
- [ ] Beat 5 Growth: I will disclose the postgres store persists across sessions (or that the postgres leg is omitted) if asked about freshness.

---

**Presenter signature / date / demo occasion:** ____________________________

**Verdict: GO / NO-GO** (all boxes ticked required). Retain with the run's rehearsal record.
