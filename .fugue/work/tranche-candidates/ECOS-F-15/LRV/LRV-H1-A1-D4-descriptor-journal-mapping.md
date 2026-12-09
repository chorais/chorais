# LRV-H1-A1-D4 — Descriptor → Journal Mapping

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04 — LRV-H1-A1 Corpus Descriptor Architecture (§9 Descriptor → Journal Mapping, §10 AC-A1-2/AC-A1-6, §11 RAT-A1-G2/G3, §13 D4 directive). NOTE — Act-ID collision disclosed at filing: the stem AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04 is also held by the earlier S2 Realisation Matrices addendum; this act is filed as AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04-A1-CORPUS-DESCRIPTOR-ARCHITECTURE.md; a corrected/superseding Act ID is recommended to the Authority. Parent mapping of record: LRV-H1-D2 Runtime → Journal Mapping (S3b, ACCEPTED). -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV · **Directive:** ADDENDUM-04 (A1) §13 — deliverable D4
- **Status:** CANDIDATE — executed 2026-12-07; act receipt and collision disclosure at session-log §194
- **Realisation surface:** `[L]` = `lattice/` — mapping of record connecting descriptor fields to the realised J-1..J-15 journal; includes the honest current-state gap (descriptor loading not yet realised)

---

## 1. Canonical Path of Record

Descriptor
    ↓
Runtime Inputs
    ↓
Runtime Outputs
    ↓
J-1..J-15 Journal


## 2. Descriptor Field → Runtime Input → Journal Section

| Descriptor Field | Runtime Input of Record (realised surface) | Journal Section | Replay / Digest Surface |
|---|---|---|---|
| `id` | `-example` flag → J-1 `ExampleID`; derives perspective id `fa-perspective-lrv-<id>` and event id `fa-understanding-event-<id>` | **J-1**; indirect RS-3/RS-12 identifiers | J-1 digest lines; J-3 excluded (AC-H1-6) |
| `title`, `purpose` | descriptor metadata carriage (not yet realised — §4) | **J-1** metadata; IR-1 reviewer context ("What was asked?") | descriptor digest |
| `schema_version` + descriptor digest | descriptor provenance carriage (not yet realised — §4) | **J-1/J-2** adjacency | RAT-A1-G2/G3 |
| `domain`, `category`, classification fields | coverage model input (D5) | **J-15** behaviour outputs adjacency / coverage matrix (not the journal digest surface) | coverage evidence, AC-A1-5 |
| `questions[0]` | reasoning-goal aim — **currently hard-coded harness text** (`cmd/lrv/main.go` ~L138: "Determine what the admitted estate establishes about the example question."); descriptor realisation binds the aim to `questions[0]` | **J-7** Reasoning Goal | `ReplayGoal`; Reasoning Goal Digest |
| `perspectives` | crafted FA-PERSPECTIVE record via the admission path (revision 18 envelope); currently one perspective per run derived from `id` | **J-5** Perspective | `ReplayPerspective`, `ReplayWeightedEvaluation`; Perspective Digest |
| `lenses` | `-lenses` flag → crafted FA-LENS records → `lens.Execute` Serial flow | **J-6** Lens Chain | `Replay` via `LensReplayPin`; Lens/IES/Synthesis digests |
| `evidence[]` | working-set corpus records — **currently hard-coded** `asrt-lrv-001..003` (`main.go` ~L171-175); descriptor realisation binds `FormInitialWorkingSet` corpus to `evidence[]` | **J-4** Input Artefacts | `ReplayWorkingSet`; Working Set Digest |
| `expected.contradictions_visible` | post-run assertion battery (not a runtime input) | **J-6/J-9** adjacency — contradictions must remain visible, never reconciled (ADDENDUM-02 §8) | behaviour outputs, J-15 |
| `expected.governance_bypass_count` | post-run assertion against J-13 intake count | **J-13** Governance Intake (bypass count must be 0) | Governance Digest; raised-citation register (RAT-H1-F5) |
| `expected.lineage_required` | post-run assertion that every lineage edge is recorded | **J-14** Replay Transcript + per-section digests | Replay pairs; AC-H1-7 |

Observed stages (Synthesis, Understanding Event, Behaviour Plane) carry no replay twin — recorded as design in LRV-H1-D2 §1; the descriptor changes none of that.

## 3. Descriptor Provenance Carriage (RAT-A1-G3)

The journal of record gains descriptor provenance so that "what was asked" is answerable from the journal alone (IR-1):

- **Descriptor Digest** (canonical YAML → SHA-256, D1 §4) recorded at the J-1/J-2 identity block.
- **`schema_version`** recorded alongside it (D1 §2.1).
- Descriptor digest is computed from the file of record only; it is **digest-stable across runs** (RAT-A1-G2) and never varies with execution time.
- `title`, `purpose`, `questions`, `perspectives`, `lenses` metadata appears in the journal (RAT-A1-G3) as the executed declaration of record — not merely as the CLI flags that happened to drive it.

## 4. Honest Current-State Gap

**The realised harness executes from CLI flags, not descriptors.** `cmd/lrv/main.go` takes `-example -corpus-version -executed-at -lenses -confidence`; the reasoning-goal aim and the working-set corpus are hard-coded harness text. This is exactly the pattern the act prohibits as an *end state* (`Example Function ↓ Runtime`) — the harness as realised is the P4 interim carriage built under the S3b commission, before this addendum existed.

Recorded as the **next realisation step**, not as a silent reconciliation:

1. Descriptor file loading + validation gate (D2 §1) ahead of runtime execution.
2. Bind `questions[0]` → reasoning goal; bind `evidence[]` → working-set corpus; retain crafted-perspective/lens carriage (already generic).
3. Add descriptor digest + `schema_version` carriage at the identity block (§3).
4. Execute the RAT-A1 golden/failure battery (D2 §3-4, D3 §5).

This realisation awaits **Authority acceptance of the A1 packs** and the next commission; the S4 EX-K1 gate remains open and EX-K1 must execute descriptor-driven per AC-A1-1.

## 5. Determinism (AC-A1-6)

The mapping is deterministic by construction:

- Same descriptor bytes → same descriptor digest → same runtime inputs → same journal digest (identical to the demonstrated AC-H1-6 posture: `-executed-at 00:00:00Z` vs `23:59:59Z` produce identical digests; J-3 excluded by design).
- No environment, clock or filesystem-order input enters any mapped surface.
- Descriptor metadata carriage is rendered from the descriptor of record, not re-derived at read time.

## 6. Acceptance Mapping

- AC-A1-2 (no hard-coded paths): §2 identifies the two hard-coded surfaces (aim, corpus) and §4 records their retirement as the next realisation step.
- AC-A1-6: §5.
- RAT-A1-G2/G3: §3, §5.
- Act §9 explicit-and-reviewable mapping: §1–§2.

*End of LRV-H1-A1-D4.*
