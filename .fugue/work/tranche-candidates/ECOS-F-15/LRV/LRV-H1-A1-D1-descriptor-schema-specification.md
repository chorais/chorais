# LRV-H1-A1-D1 — Descriptor Schema Specification

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04 — LRV-H1-A1 Corpus Descriptor Architecture (§4 Descriptor Schema v1, §5 DV-1..DV-5, §7 classification, §13 D1 directive). NOTE — Act-ID collision disclosed at filing: the stem AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04 is also held by the earlier S2 Realisation Matrices addendum; this act is filed as AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04-A1-CORPUS-DESCRIPTOR-ARCHITECTURE.md with its verbatim Act ID preserved in the body; a corrected/superseding Act ID is recommended to the Authority. Parent doctrine: LRV-H1 (ADDENDUM-03) J-1..J-15 journal structure; AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04 (S2 matrices) as the earlier holder of the stem. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV · **Directive:** ADDENDUM-04 (A1) §13 — deliverable D1
- **Status:** CANDIDATE — executed 2026-12-07; act receipt and collision disclosure at session-log §194
- **Realisation surface:** `[L]` = `lattice/` — descriptor schema of record for all LRV example corpora; no runtime change in this pack (descriptor loading is the next realisation step, see LRV-H1-A1-D4 §4)

---

## 1. Canonical Execution Path

Descriptor
    ↓
Harness
    ↓
Runtime
    ↓
Journal


The descriptor is **data**. It declares the example; the harness interprets it; the runtime executes it; the journal evidences it. Example-specific functions, branches and handlers are prohibited (act §2–§3).

## 2. Schema v1 Field Specification

The act §4 baseline is adopted verbatim as the minimum. This specification adds type, cardinality and carriage detail without extending the baseline semantics.

| Field | Type | Cardinality | Required By | Carries To (J-1..J-15) |
|---|---|---|---|---|
| `id` | string, `EX-*` / `SUN-P*` vocabulary | exactly 1 | DV-1 | J-1 `ExampleID`; perspective-ID derivation (`fa-perspective-lrv-<id>`) |
| `title` | string | exactly 1 | DV-1 | J-1 (descriptor-metadata carriage, D4 §3) |
| `domain` | enum: knowledge / belief / philosophy / contradiction / discovery / decision-making / governance | exactly 1 | DV-1, §7 | coverage model (D5); J-1 metadata |
| `category` | string (e.g. `belief-evolution`) | exactly 1 | §4 baseline | coverage model; J-1 metadata |
| `purpose` | string (folded block scalar permitted) | exactly 1 | DV-1 | J-1 metadata; reviewer context (IR-1) |
| `questions` | string[] | ≥ 1 | DV-2 | reasoning-goal aim (RS-7 → J-7) — first question is the aim of record |
| `perspectives` | enum[] per example's declared perspective vocabulary | ≥ 1 | §4 baseline | perspective declaration (RS-3 → J-5) |
| `lenses` | lens-id[] from the validated lens estate | ≥ 0 (empty chain = Serial posture, validated INT-1..INT-5 reference) | §4 baseline | `-lenses` carriage (RS-5 → J-6) |
| `evidence` | record[] `{id, source, content}` | ≥ 0 — **or** explicit `evidence: none` posture | DV-3 | working-set corpus records (RS-4 → J-4) |
| `expected` | map: `contradictions_visible`, `governance_bypass_count`, `lineage_required` (extensible per SE-1) | ≥ 1 key | DV-4 | post-run assertion battery (J-13 governance bypass count; J-14 lineage) |

### 2.1 Added field under SE-1: `schema_version`

The act §4 baseline carries no explicit version field. Because RAT-A1-F2 requires refusal on *unknown schema version*, a version carriage must exist. This pack adds, under SE-1 (new fields may be added):

```yaml
schema_version: 1
```

- **Version:** schema v1 (initial).
- **Reason:** RAT-A1-F2 is unexecutable without a version field; DV-5 hashability requires the version inside the hashed canonical form.
- **Migration path:** none required — initial carriage. Omission of `schema_version` in a descriptor file is treated as **unknown schema version** and refused (fail-closed, D2).
- SE-2 honouring: `schema_version` is additive; no §4 baseline field changes meaning.

## 3. Classification Fields (act §7)

Each descriptor declares:

| Field | Type | Values (examples) |
|---|---|---|
| `primary_domain` | enum | Knowledge, Belief, Philosophy, Contradiction, Discovery, Decision-Making, Governance |
| `secondary_domain` | enum or absent | as above; absence disclosed, not defaulted |
| `risk_class` | enum | low / medium / high (example-specific, declared not inferred) |
| `validation_class` | enum | golden / dark / failure (which battery the example feeds) |

For the §4 baseline schema these are carried as first-class descriptor fields; the coverage model (D5) consumes them with the §8 coverage declarations.

## 4. Hashability, Replayed-ness, Auditability without Execution (DV-5)

- **Hashable:** the descriptor's canonical YAML form (keys in schema order, block scalars folded per canonical rules, no comments) is serialised and digested with SHA-256 → the **descriptor digest**. The digest is computed from the file alone — no runtime execution, no clock, no environment input. (This mirrors the journal rule that J-3 is never digested: descriptor digest is a function of descriptor content of record only.)
- **Replayable:** identical descriptor bytes → identical descriptor digest → identical runtime inputs → identical journal digest (RAT-A1-G2). Replay of a prior evidence journal re-derives from the descriptor digest, not from re-parsing arbitrary files.
- **Auditable:** descriptor, descriptor digest and schema version appear in the journal (RAT-A1-G3), so an independent reviewer can compare the executed descriptor of record against the filed descriptor without runtime access.

## 5. Reference Descriptor — EX-K1 (Eclipses)

The first trusted-evidence example, expressed under schema v1 (illustrative content; the authoritative corpus content is authored at S4 under the EX-K1 gate):

```yaml
id: EX-K1
schema_version: 1
title: Eclipses
domain: knowledge
category: knowledge-model
purpose: >
  Demonstrate that observation of eclipses (observed), historical
  explanations (belief), predictive models (interpretation) and
  settled astronomy (knowledge) are held as distinct record classes.
questions:
  - What causes an eclipse?
perspectives:
  - observational
  - historical
lenses:
  - evidential
evidence:
  - id: E1
    source: observational record
    content: ...
expected:
  contradictions_visible: true
  governance_bypass_count: 0
  lineage_required: true
primary_domain: Knowledge
secondary_domain: Belief
risk_class: low
validation_class: golden
```

## 6. Acceptance Mapping

- AC-A1-1 (descriptor-driven execution): schema defined; realisation via D4 §4.
- DV-1..DV-4: field table §2 (required-by column).
- DV-5: §4.
- RAT-A1-G2/G3: descriptor digest carriage specified §4; realisation via D4.

## 7. Realisation Posture (honest current state)

The current harness (`cmd/lrv`) takes CLI flags; no descriptor file loading exists in the realised estate. This pack is the **schema of record**; the descriptor→runtime realisation (loading, validation wiring, digest carriage, RAT-A1 battery) is specified in D2/D4 and awaits Authority acceptance of these packs and the next commission. No runtime change is made under this pack alone.

*End of LRV-H1-A1-D1.*
