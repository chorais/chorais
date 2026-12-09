# LRV-H1-A1-D2 — Descriptor Validation Rules

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04 — LRV-H1-A1 Corpus Descriptor Architecture (§5 DV-1..DV-5, §10 AC-A1-3, §12 RAT-A1-F1..F4, §13 D2 directive). NOTE — Act-ID collision disclosed at filing: the stem AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04 is also held by the earlier S2 Realisation Matrices addendum; this act is filed as AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04-A1-CORPUS-DESCRIPTOR-ARCHITECTURE.md; a corrected/superseding Act ID is recommended to the Authority. Schema of record: LRV-H1-A1-D1. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV · **Directive:** ADDENDUM-04 (A1) §13 — deliverable D2
- **Status:** CANDIDATE — executed 2026-12-07; act receipt and collision disclosure at session-log §194
- **Realisation surface:** `[L]` = `lattice/` — validation battery of record for descriptor loading; no runtime change in this pack (see D4 §4 posture)

---

## 1. Validation Gate Position

Descriptors validate **before runtime execution** (AC-A1-3). The gate sits between file read and any runtime surface touching:

```
descriptor file
    ↓ parse (fail-closed)
    ↓ schema_version check (fail-closed)
    ↓ required-field battery DV-1..DV-4 (fail-closed)
    ↓ posture checks DV-3/DV-4 (fail-closed)
    ↓ descriptor digest (DV-5)
    ↓ runtime execution
    ↓ journal (descriptor digest + metadata carriage, RAT-A1-G3)
```

A refused descriptor produces **no runtime inputs, no estate writes, no journal**. Refusal is the fail-closed posture: absence is disclosed, never defaulted.

## 2. DV Rules Operationalised

| Rule | Check | Failure Posture |
|---|---|---|
| **DV-1** | `id`, `title`, `domain`, `purpose` present and non-empty; `id` matches the `EX-*` / `SUN-P*` vocabulary | Refused — no execution |
| **DV-2** | `questions` present with ≥ 1 non-empty question | Refused |
| **DV-3** | `evidence` present with ≥ 1 record **or** explicitly recorded as `evidence: none` (the declared No-Evidence test posture). An absent `evidence` key is neither — it is refused, not defaulted to the posture | Refused unless explicitly declared either way |
| **DV-4** | `expected` present with ≥ 1 key from the approved outcome vocabulary (`contradictions_visible`, `governance_bypass_count`, `lineage_required`, + SE-1 additions) | Refused |
| **DV-5** | Canonical YAML serialisation succeeds and SHA-256 descriptor digest is computable from the file alone | Refused — unhashable descriptor cannot be replayed or audited |

DV-3 deserves emphasis: the act distinguishes *declaring evidence* from *explicitly recording No Evidence*. Silent absence is prohibited — the posture must be a declared datum, because the journal must be able to evidence which posture executed (IR-2, "What evidence was supplied?").

## 3. Failure Validation Battery (RAT-A1-F1..F4)

| Test | Descriptor Under Test | Pass Condition |
|---|---|---|
| **RAT-A1-F1** | Descriptor missing a required field (each of DV-1..DV-4 exercised) | Refused; no runtime inputs crafted; no journal emitted |
| **RAT-A1-F2** | `schema_version` absent or not a known version | Refused; unknown version never silently executed as latest |
| **RAT-A1-F3** | Descriptor/runtime mismatch — e.g. `lenses` naming a lens id outside the validated lens estate, or `perspectives` vocabulary unknown to the runtime | Refused before execution; mismatch is a validation failure, not a runtime error surfaced mid-chain |
| **RAT-A1-F4** | Descriptor claims an unsupported capability — e.g. `expected` key outside the approved vocabulary, or a coverage/classification declaration the runtime cannot honour | Refused; the claim is never silently dropped |

Each refusal is deterministic and message-bearing: the refusal states which rule (DV-n / RAT-A1-Fn) fired and on which field. Refusals fire at the validation gate, not at setters-and-build time — the journal battery discipline (setters AND build) is preserved separately inside `internal/journal`; descriptor validation is a distinct gate with its own battery.

## 4. Golden Battery Intersection

Validation is exercised positively by:

- **RAT-A1-G1** — a valid descriptor executes successfully (gate passes, run completes, journal emitted).
- **RAT-A1-G2** — the same descriptor produces an identical journal digest (descriptor digest stable; J-3 excluded per AC-H1-6).
- **RAT-A1-G5** — an older descriptor revision still executes (validation battery is version-aware per the evolution policy, D3).

## 5. Acceptance Mapping

- AC-A1-3 (validate before execution): §1.
- AC-A1-1/AC-A1-2 support: refusal of anything requiring example-specific handling keeps execution generic.
- RAT-A1-F1..F4: §3.
- DV-1..DV-5: §2.

## 6. Realisation Posture

As recorded in D1 §7: the realised harness has no descriptor loading yet; this pack is the validation battery of record. The battery becomes executable with the descriptor-loading realisation (next step, awaiting Authority acceptance / next commission). No runtime change is made under this pack alone.

*End of LRV-H1-A1-D2.*
