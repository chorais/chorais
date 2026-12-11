# SYN-I05-D10 — Acceptance Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D10 (act §"Required Deliverables")
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This report adjudicates the act's ten acceptance criteria (AC-1..AC-11, AC-11 via ADDENDUM-01) against the realised evidence base. Evidence base: run snapshot `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-I05-Synaptic/`, deliverables SYN-I05-D1..D9 + A1 report, unit suite (19 tests green), clean build and vet.

## 2. Acceptance criteria adjudication (Fact unless noted)

**AC-1 — Relationships can be created, governed and persisted.** PASS. Full chain verified: `01-relate-auto-accept.txt` (candidate → assertion → decision → accepted relationship, 4 persisted records); governed outcomes across legs 01–19; persistence via the certified admission pipeline (D8).

**AC-2 — Relationship provenance remains visible end-to-end.** PASS. Full provenance block on explain (leg 20: source actor, class, trust context, policy, vocabulary, timestamps); trace reconstructs source hop (leg 21); CE-7 proves non-collapse under competing provenance (leg 19).

**AC-3 — Contradictions are surfaced and discoverable.** PASS. Typed contradiction entities with closed conflict-type set, severity, evidence references (leg 07); inline surfacing on every relate outcome; A1 CE-1..CE-8 all exercised (D5 §5).

**AC-4 — Relationship vocabulary is governed.** PASS. `synaptic-vocabulary-v1` with canonical/extended/negation families, alias map with disclosed resolution, unknown → review, retired → reject (D4; legs 01/03/04).

**AC-5 — Relationship acceptance is deterministic.** PASS. `classify` is a pure function of the submission and graph state under pinned constants (floor 0.70, reversal 0.50, duplicate 0.05) with precedence escalation > review > acceptance; identical inputs yield identical outcomes (unit suite determinism; battery re-runnable, D9 §7).

**AC-6 — Governance outcomes are observable.** PASS. Every outcome renders classification, reasons, record identifiers, persisted references and routing keys; decision records carry policy + attribution (leg 21).

**AC-7 — Relationship influence remains operationally reproducible.** PASS. Legs 30–34: accepted Supports vs accepted Contradicts over identical knowledge → different result digests (`0a645d04…` vs `d3a46e3d…`), relationship type visible in materialised renders, FA-RELATIONSHIP blocks in dereference manifests (`34-influence-comparison.txt`: INFLUENCE CONFIRMED).

**AC-8 — All accepted architectural boundaries remain preserved.** PASS. C-1..C-4 audit (D7 §5); C-4 LRV untouched; stewardship chain intact (D1 §8); no ownership conflicts found in code or evidence.

**AC-9 — No ownership conflict exists between Synaptic and Synthesis.** PASS. Synthesis consumes estate records only (influence legs); Synaptic writes relationship lifecycle records only; both verified in code audit and run evidence (D7 §3, §5).

**AC-10 — Relationship assertions possess a complete governance model.** PASS. F3-FC1 resolved: assertion = transient governance object (Supposed rung under review) **and** permanent immutable lineage artefact (D2 §3); lifecycle, admissibility, confidence treatment and governance path all specified (D2, D3, D7 §2).

**AC-11 (ADDENDUM-01) — Promotion traceability.** PASS. Any active relationship traces Relationship → Decision → Assertion → Candidate → Evidence → Source without information loss (leg 21: `missing links: none — the chain reconstructed in full (A1 AC-11)`); absent lineage is disclosed, never fabricated (leg 22).

## 3. Verification posture (Fact)

- `go test ./internal/synaptic/` — ok (19 tests).
- `go build ./...` / `go vet ./internal/... ./cmd/...` — clean.
- Battery: 31 legs executed; every leg's classification verified against the expected posture of record before acceptance (D9 §3). One reconciliation of record: batch duplicates recorded 1198 (paper estimate ≈1196 + 2 negation re-submissions) — arithmetic reconciled exactly, no behavioural surprise (D9 §3, leg 06).
- Makefile target `evidence-synaptic` registered; evidence snapshot copied to `tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-I05-Synaptic/`.
- Preserved fixture corpus (FX-A..F, EX-SUN) untouched; no fixture regeneration, no substitute fixtures (D9 §7).

## 4. Release gate (act §IMPLEMENTATION-05 RELEASE GATE)

All twelve gate items demonstrable simultaneously: candidate creation ✓ · assertion lifecycle ✓ · governance review ✓ · promotion ✓ · revision lineage ✓ · vocabulary governance ✓ · contradiction surfacing ✓ · relationship provenance ✓ · relationship persistence ✓ · relationship influence reproduction ✓ · synthesis integration ✓ · no ownership boundary violations ✓.

## 5. Determination

The Synaptic Service realisation satisfies AC-1..AC-11 with verified evidence and no silent behaviour. Posture of record for the Authority: **EXECUTED — AWAITING DISPOSITION**. Determination requested: RELATIONSHIP STEWARDSHIP REALISED.
