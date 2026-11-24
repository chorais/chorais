# AL3-WP-3 Stream B — Chord Evidence Parity

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-3 Capability Completion — Stream B
**Commission:** AL3-WP-3-COMMISSION-01 (AD-AL3-SCCD-01)
**Origin:** AD-AL3-WP1-REVIEW-01 Q2
**Controls:** DA-P1 Truthfulness; AL3-P1..P14 (esp. P14 completion over retrenchment)
**Status:** IMPLEMENTED

---

## 1. Commission Requirement

Stream B of AL3-WP-3-COMMISSION-01 §6:

> Increase runtime evidence supporting the Chord platform narrative.
>
> Success condition: the execution path produces evidence consistent with
> the current Chord story.

Authority clarification reaffirmed by the commission:

```text
Current State = Evidence Gap
not
Capability Gap
```

---

## 2. Gap Assessment (pre-commission state)

The Chord execution path produced **stdout only**:

- `chord run` rendered the canonical runtime result to stdout
  (`chord/test_runner/cli.py:177` `reporter.report_run_result`);
- `RuntimeResult.trace` events were built by the runtime loop and carried on
  the result object (`chorais/runtime/runtime_loop.py:114-121`) but never
  persisted — when the process exited, the trace was gone;
- no artefact landed in the trace corpus, so the DPI provenance surfaces
  (`sutarti/web/governance.py:263-310` `list_traces` →
  `/api/provenance/traces`) had no chord evidence to expose.

Result: the Chord story claimed executed, inspectable capability, but no
persisted evidence existed to trace a claim through — an evidence gap, not a
capability gap.

---

## 3. Implementation

### 3.1 Evidence writer

New module `chord/test_runner/evidence.py`:

- `persist_run_evidence` (`evidence.py:78-129`) writes a DPI-aligned
  artefact to the **shared trace corpus** (`outputs/traces`,
  `evidence.py:42`) — the same location cognition run-traces persist to
  (`chorais/cli/cognition_integration.py:117` `DEFAULT_TRACE_DIR`);
- artefact keys align with the DPI projection read by
  `GovernanceSurface.list_traces` (`governance.py:287-299`):
  `artefact_kind: "chord_run_trace"` (`evidence.py:36`),
  `execution_id`, `created_at`, `actor_type: "chord_program"`,
  `actor_reference` (executed source file), `trace_hashes`;
- `trace_hashes.runtime_canonical_digest` (`evidence.py:45-60`) is the
  SHA-256 over the canonicalised runtime result — the **same construction**
  as `chord/test_runner/replay_validator.py:48-50`, so the recorded digest
  is the digest the replay stage computes (one hash construction, not a
  parallel one);
- the full canonical runtime result, including the previously-discarded
  trace event list, is embedded (`runtime_result` key);
- hash chains the chord pathway does not produce (envelope/engine chains)
  are **omitted, not invented** — the DPI surface renders them as
  `Unavailable` (`governance.py:297-298`), which is truthful.

### 3.2 Pipeline wiring

`chord/test_runner/cli.py:181-191`: `chord run` persists evidence
**default-on**, before the status-based exit decision — a run whose status
is `error` still persists evidence (evidence of failure is evidence), and
the truthful FAT-1 exit code is unchanged.

### 3.3 Stdout determinism preserved

The writer touches files only — never stdout
(`chord/test_runner/cli.py:181-191`). The locked determinism contract
(`tests/fastlane/cli_unification/test_cli_unification_fastlane.py:129-138`,
`test_run_mode_is_deterministic`) passes unchanged. A persistence failure
surfaces as a stderr warning (`cli.py:186-190`) — never silently, never on
the pinned stdout channel.

### 3.4 Zero DPI-side change

The DPI provenance corpus globs `*.json` in `traces_dir`
(`governance.py:274`); chord artefacts dropped there are exposed by
`/api/provenance/traces`, `/api/runtime/artifacts` and the performance
corpus with **no DPI surface modification** — the evidence chain closes
through existing governed surfaces.

---

## 4. Narrative Corrections

Dead-flag documentation corrected (AD-AL3-WP1-REVIEW-01 Q4 continuation;
lower claims to evidence, preserve ambition):

| Document | Removed ghost content | Added truthful content |
|---|---|---|
| `docs/cli/chord/run/index.md` | `--timeout`, `--dry-run`, `--verbose`, `--debug`, `--trace` options and examples; `CHORD_TIMEOUT` env; error codes 2-5 | Real option surface (`--encoding`, `--no-color`, reserved `--output`, globals); **Run Evidence** section documenting Stream B; truthful error codes |
| `docs/cli/chord/test/index.md` | `--golden-dir`, `--golden-extension`, `--strict`, `--compare-exact`, `--ignore-metadata`, `--json-report`, `--fail-fast`, `--verbose`; fabricated batch/JSON-report feature list; fabricated success/failure report format | Real option surface (`--generate-golden`, `--update-golden`, `--no-golden-warning`, reserved `--output`); staged-report output example matching the actual reporter |
| `docs/cli/chord/config/index.md` | `chord config reset` ghost options `--profile`, `--dry-run`, `--backup` and the fabricated dry-run output | Real surface: `--force` only |

No future capability is declared impossible: the removed options are
documented as never-implemented, not as permanently out of ambition.

---

## 5. Runtime Evidence

Test suite: `tests/unit/test_chord_run_evidence_al3wp3.py` — **10 passed**
(this execution).

Coverage map (test → criterion):

| Test | Proves |
|---|---|
| `test_chord_run_persists_dpi_aligned_artefact` | AC-3 run persists `chord_run_trace` with DPI-aligned keys |
| `test_chord_run_artefact_carries_runtime_trace_events` | AC-3 previously-discarded trace is now persisted |
| `test_evidence_digest_matches_replay_digest` | AC-8 recorded digest = replay-stage digest (no parallel hash) |
| `test_chord_run_stdout_unchanged_by_evidence_writer` | AC-8 stdout determinism contract holds; no stderr noise on success |
| `test_chord_test_mode_writes_no_run_artefact` | AC-8 truthful scoping: test mode unchanged |
| `test_failed_run_still_persists_evidence` | AC-3 error-status evidence persisted; FAT-1 exit preserved |
| `test_evidence_write_failure_does_not_corrupt_run` | AC-8 persistence failure surfaces on stderr, outcome unchanged |
| `test_chord_artefact_surfaces_in_dpi_provenance_corpus` | AC-3 artefact exposed through `GovernanceSurface.list_traces`; missing chains render `Unavailable` (never fabricated) |
| `test_execution_id_rejects_path_traversal` | AC-8 path-safety of the writer |
| `test_execution_id_collision_produces_distinct_files` | AC-3 distinct evidence per run |

Regression guards (this execution): fastlane CLI-unification suite
(`tests/fastlane/cli_unification/test_cli_unification_fastlane.py`) —
**7 passed**, including the locked stdout determinism contract.

Acceptance criteria touched: AL3-WP3-AC-3, AC-8 (see
`AL3-WP3-ACCEPTANCE.md`).

---

## 6. Capability Ledger (Stream B entry)

| Field | Value |
|---|---|
| Capability before | Chord execution produced stdout only; no persisted evidence; chord claims untraceable through DPI |
| Capability after | Every `chord run` terminates in a DPI-aligned evidence artefact exposed through the governed provenance corpus |
| Net change | **IMPROVED** |

No REDUCED finding. Narrative corrections reduce documented claims to
evidence without reducing capability ambition (Q4 constraint honoured).

---

## 7. Provenance

- Commission: AD-AL3-SCCD-01 / AL3-WP-3-COMMISSION-01 §6 Stream B
- Origin ruling: AD-AL3-WP1-REVIEW-01 Q2 (Chord evidence parity)
- Predecessor evidence: AL3-WP1-CAPABILITY-INVENTORY.md (chord evidence-gap
  finding); AL3-WP2-NARRATIVE-CORRECTIONS.md (Q4 batch)
- Runtime evidence: this document §5; suite
  `tests/unit/test_chord_run_evidence_al3wp3.py`
