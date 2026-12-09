# LRV-H1-A1-D5 — Descriptor Coverage Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04 — LRV-H1-A1 Corpus Descriptor Architecture (§7 classification, §8 corpus coverage metadata → RV-D7 Coverage Matrix, §10 AC-A1-5, §11 RAT-A1-G4, §12 RAT-A1-F4, §13 D5 directive). NOTE — Act-ID collision disclosed at filing: the stem AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04 is also held by the earlier S2 Realisation Matrices addendum; this act is filed as AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04-A1-CORPUS-DESCRIPTOR-ARCHITECTURE.md; a corrected/superseding Act ID is recommended to the Authority. RV-D7/RV-D8 of record: ratified S12; sequencing: LRV-PLAN-02. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV · **Directive:** ADDENDUM-04 (A1) §13 — deliverable D5
- **Status:** CANDIDATE — executed 2026-12-07; act receipt and collision disclosure at session-log §194
- **Realisation surface:** `[L]` = `lattice/` — coverage model of record connecting descriptor metadata to the future RV-D7 Coverage Matrix; no runtime change in this pack

---

## 1. Purpose

Descriptors are the single source from which corpus coverage evidence is generated (AC-A1-5). The eventual **RV-D7 Coverage Matrix** (ratified stage S12) "should be generated from descriptor metadata whenever possible" (act §8) — this pack defines that generation model so coverage is declared data, never asserted narrative.

## 2. Coverage Declaration Schema

Each descriptor carries a `coverage` block declaring, per act §8, its posture against the ten corpus capabilities:

```yaml
coverage:
  knowledge: exercised
  relationships: exercised
  assertions: exercised
  candidates: exercised
  engrams: exercised
  review: absent
  re-evaluation: absent
  maturity: absent
  replay: exercised
  discovery: absent
```

Posture vocabulary (closed):

| Posture | Meaning |
|---|---|
| `required` | The example exists to demonstrate this capability; its absence is a DP failure |
| `exercised` | The example exercises the capability in its normal run |
| `absent` | The example deliberately does not touch the capability |

Every capability is declared in one of the three postures — **silent absence is prohibited**, mirroring DV-3's declared-No-Evidence rule: the coverage matrix must distinguish "not exercised" from "forgotten to declare."

## 3. Example Postures Across the Corpus

| Capability | EX-K1 (Eclipses) | SUN-P1..P5 (Sun) | EX-P5 (Disease) | EX-F* (Fallacies) | EX-D* (Decisions) | EX-L* (Runtime) |
|---|---|---|---|---|---|---|
| Knowledge | required | exercised | exercised | absent | absent | exercised |
| Relationships | exercised | required | required (KB-4) | exercised | exercised | exercised |
| Assertions | exercised | exercised | exercised | required | exercised | exercised |
| Candidates | exercised | exercised | exercised | exercised | exercised | exercised |
| Engrams | exercised | exercised | exercised | exercised | exercised | exercised |
| Review | absent | exercised | exercised | absent | absent | required |
| Re-Evaluation | absent | exercised | required (KB-6) | absent | absent | exercised |
| Maturity | absent | exercised | required (KB-5) | absent | absent | exercised |
| Replay | required | exercised | required (DP-5) | exercised | exercised | required |
| Discovery | absent | exercised | required (KB-7) | absent | absent | exercised |

(Example postures per the ratified sequence and the ADDENDUM-02 KB-1..KB-7 / DP-1..DP-10 obligations; the authoritative postures are declared in each descriptor when authored — this table is the model, not the corpus.)

## 4. Generation Path — Descriptor Metadata → RV-D7

```
descriptor.coverage + descriptor.classification  (per example)
    ↓ aggregation over corpus descriptors of record
    ↓ per-capability rollup: which examples declare required / exercised / absent
    ↓ per-example cross-check: declared postures vs expected outcomes (DV-4) vs executed journal (J-1..J-15)
    ↓ RV-D7 Coverage Matrix (generated artefact, digest-stable)
```

Generation rules:

1. **Deterministic** — the matrix is a pure function of the filed descriptors of record (AC-A1-5; RAT-A1-G4). No narrative editing: if coverage changes, the descriptor changes and the matrix regenerates.
2. **Digest-stable** — matrix generation records a digest of its inputs (the descriptor-digest set); regeneration over identical descriptors is byte-identical.
3. **Evidence-linked** — each `exercised`/`required` cell links to the descriptor id and, where executed, to the example's journal digest — so a reviewer can trace a coverage claim to evidence without re-running Lattice (governing principle, ADDENDUM-03 §2).
4. **Governance-bound** — a declared `required` posture obliges the example to demonstrate the capability through executable evidence; declaration alone never satisfies it. No declared capability is treated as demonstrated without the journal (RAT-A1-F4 discipline on the reverse side: claims the runtime cannot honour are refused at validation).

## 5. Failure Posture (RAT-A1-F4 intersection)

The coverage declaration is a capability claim:

- A descriptor declaring a posture the runtime cannot honour (unknown posture value, capability outside the §8 vocabulary) is **refused** at the validation gate (D2 §3, RAT-A1-F4).
- A descriptor whose `expected` outcomes contradict its declared coverage (e.g. `maturity: required` with no maturity-related expected outcome) is flagged at generation time and surfaced — not silently reconciled; resolution belongs to the descriptor's author/Authority, not the generator.

## 6. Classification → Coverage Cross-Check (act §7)

The classification fields (`primary_domain`, `secondary_domain`, `risk_class`, `validation_class`) roll up alongside coverage to give the corpus-level view the Authority needs at S12: which domains are covered, which validation classes (golden/dark/failure) are populated, and where risk concentrates. Both rolls come from the same descriptor of record — one source, one digest chain.

## 7. Acceptance Mapping

- AC-A1-5 (descriptor metadata generates coverage evidence): §2, §4.
- RAT-A1-G4 (coverage matrix generation succeeds): §4.
- RAT-A1-F4: §5.
- Act §8 ("generated from descriptor metadata whenever possible"): §1, §4.

## 8. Realisation Posture

Model of record only; the generator is future work aligned with descriptor loading (D4 §4) and is exercised at the latest by S12 (RV-D7). No runtime change under this pack.

*End of LRV-H1-A1-D5.*
