# LRV-H1-A1-D6 — Descriptor Realisation Verification Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Acts: AUTHORITY-ECOS-F-15-LRV-A1-ARCHITECTURE-01 (Corpus Descriptor Architecture — permanent identifier assigned by AUTHORITY-ECOS-F-15-LRV-A1-RESOLUTION-01; §10 AC-A1-1..6, §11 RAT-A1-G*, §12 RAT-A1-F*, §13 D-directives) + AUTHORITY-ECOS-F-15-LRV-A1-REALISATION-01 (Descriptor Runtime Realisation — §4 A1-D1..D6 deliverables, §8 AC-A1-R-1..10, §9 Golden Tests, §10 Failure Tests, §11 acceptance gate). Identifier collision of the ADDENDUM-04 stem is RESOLVED of record (A1-RESOLUTION-01); the architecture act is cited here under its permanent identifier. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV · **Commission:** AUTHORITY-ECOS-F-15-LRV-A1-REALISATION-01 — deliverable A1-D6
- **Status:** CANDIDATE — executed 2026-12-07; commission receipt at session-log §195; execution receipt and incident disclosure at §196
- **Realisation surface:** `[L]` = `lattice/` — `internal/descriptor/` (new package) · `internal/journal/` (additive carriage) · `cmd/lrv/` (descriptor bridge) · `tests/descriptors/EX-BRIDGE-VERIFY.yaml` (infrastructure verification descriptor — **not** a corpus example) · `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/` (live evidence)
- **Module posture:** `go build ./... && go test ./...` green across `lattice` at execution time; all LRV-area files UNCOMMITTED (no commits made)

---

## 1. Purpose

This pack closes commission **AUTHORITY-ECOS-F-15-LRV-A1-REALISATION-01**: the Descriptor Infrastructure Bridge. It records the realisation of the descriptor execution path (`Descriptor → Harness → Runtime → Journal`), maps every acceptance criterion and test of the commission to executable evidence, and — under the governing principle *trust is placed in evidence, not in execution* — **discloses one live incident** discovered during evidence regeneration: the §192-recorded lens-run journal digest is **not reproducible** under the code of record, and the recorded lens journal artefact was overwritten during the investigation's first re-run. Section 6 carries the full incident record. Nothing is silently reconciled.

## 2. What Was Realised (A1-D1..D5)

| Deliverable | Surface | Evidence |
|---|---|---|
| A1-D1 Descriptor Loader | `internal/descriptor.LoadValidated` — Load → Validate → Digest in one fail-closed step (commission §5 sequence) | `internal/descriptor/descriptor_test.go` (12 tests) |
| A1-D2 Descriptor Validation Runtime | `descriptor.Descriptor.Validate()` — DV-1..4, closed vocabularies (domain/category/perspectives/lenses), id-prefix rule, strict `KnownFields(true)` decode (unknown fields and unknown capability declarations refused = RAT-A1-R-F3) | `TestG1ValidDescriptorLoadsValidatesDigests`, `TestF1MissingRequiredFieldRefused`, `TestF1IncompleteEvidenceRecordRefused`, `TestF2UnknownSchemaVersionRefused`, `TestF3UnknownCapabilityRefused`, `TestF4VocabularyMismatchRefused`, `TestDV3*`, `TestDV4NoExpectedOutcomeRefused` |
| A1-D3 Descriptor Digest Runtime | `descriptor.Descriptor.Digest()` — SHA-256 over the canonical descriptor structure; content-only: formatting-, comment- and timestamp-blind; reproducible on reload | `TestG2DigestStableAcrossFormattingAndReload`, `TestG2LoadValidatedReproducesDigest`; live pair in §4 |
| A1-D4 Descriptor → Runtime Binding | `cmd/lrv` `-descriptor` flag; in `run()` the bridge executes **first**, before any runtime stage (AC-A1-R-8); generic bindings only — example identity ← `desc.ID`, lens chain ← `desc.Lenses`, reasoning goal ← `desc.Questions[0]`, corpus ← `desc.Evidence` (asrt-lrv-\<id\>); `-descriptor` combined with explicit `-example`/`-lenses` is refused (RAT-A1-R-F4) | `TestG4DescriptorDrivesRuntimeInputs`, `TestF4DescriptorRuntimeMismatchRefused` |
| A1-D5 Descriptor → Journal Binding | `internal/journal.DescriptorProvenance` + `SetDescriptor` (digest mandatory = RAT-A1-R-F5) + `DescriptorPosture` vocabulary `{Descriptor-Driven, CLI-Flag Carriage (P4 interim)}` with `SetDescriptorPosture` mandatory at Build; posture/carriage contradiction refused | `TestDescriptorCarriagePresentAndDigested`, `TestDescriptorCarriageMissingDigestRefused`, `TestCLIFlagCarriageDigestBackwardCompatible`, `TestG3DescriptorMetadataPresentInJournal` |
| A1-D6 Verification Report | this pack | — |

**Commission §3 non-goals honoured:** no corpus example was created. `EX-BRIDGE-VERIFY` is an infrastructure verification descriptor only; EX-K1, SUN and EX-P5 remain future corpus work under the ratified sequence.

## 3. Acceptance Criteria — AC-A1-R-1..10

| AC | Criterion | Disposition | Evidence |
|---|---|---|---|
| AC-A1-R-1 | Descriptor loading operational | **SATISFIED** | `LoadValidated`; `TestG1ValidDescriptorLoadsValidatesDigests`; live run §4 |
| AC-A1-R-2 | Descriptor validation operational | **SATISFIED** | DV-1..4 + closed-vocabulary battery; failures refused before runtime (AC-A1-R-8) |
| AC-A1-R-3 | Descriptor digest operational | **SATISFIED** | content-only SHA-256; `TestG2*`; live digest `ea0c4a12…` stable across timestamps |
| AC-A1-R-4 | Descriptor → runtime mapping operational | **SATISFIED** | `TestG4DescriptorDrivesRuntimeInputs` — identity, lens chain, goal and corpus all descriptor-driven |
| AC-A1-R-5 | Descriptor → journal mapping operational | **SATISFIED** | `TestG3DescriptorMetadataPresentInJournal`; commission §6 surfaces (Descriptor Digest, Schema Version, Descriptor Identity, Descriptor Metadata) all carried |
| AC-A1-R-6 | Descriptor metadata visible in journal | **SATISFIED** | live journal §4 renders the full descriptor provenance block |
| AC-A1-R-7 | No example-specific runtime branches remain | **SATISFIED** | every binding is the same generic derivation over descriptor data; no descriptor-id conditionals, no example-specific handlers anywhere in the bridge |
| AC-A1-R-8 | All validation failures occur before runtime execution | **SATISFIED** | bridge sequence is the first statement block of `run()`; `TestF1MissingFieldRefusedBeforeRuntime` asserts no runtime side-effects on refusal |
| AC-A1-R-9 | Journal digest remains deterministic | **SATISFIED WITH DISCLOSED INCIDENT** | descriptor-driven pair reproduces `6efad707…` across `00:00:00Z`/`23:59:59Z` (§4); base CLI digest `adc6fa95…` reproduces byte-for-byte (fresh root, shared root, preserved binary). The **lens-run** recorded digest `47486868…` is **not reproducible** — full incident record at §6. The incident is a recorded-evidence freshness and overwrite failure, not a determinism failure of the realised bridge: no journal produced by the current code of record failed to reproduce |
| AC-A1-R-10 | Harness ready for EX-K1 execution | **SATISFIED** | EX-K1 can execute descriptor-driven with zero hard-coded example-specific input; corpus descriptor authoring is the next activity (S4), gate-open per AUTHORITY-ECOS-F-15-LRV-S3B-DISPOSITION-01 §7 |

## 4. Golden Tests — RAT-A1-R-G1..G5 (live evidence of record)

Live descriptor-driven run pair at `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/`, descriptor `tests/descriptors/EX-BRIDGE-VERIFY.yaml`:

| Artefact | Digest | Notes |
|---|---|---|
| Descriptor | `ea0c4a120d15815bdbeb16b2e005f169603753aea7dde7ac49cccef279080538` | content-only; stable across formatting and reload |
| `journal-exk1-harness-descriptor.yaml` | `6efad707bc26dbdd5d7acda13d340cb4949e19e32e4f452a99879dc92a0483dd` | executed-at `2026-12-07T00:00:00Z` |
| `journal-exk1-harness-descriptor-replay.yaml` | `6efad707bc26dbdd5d7acda13d340cb4949e19e32e4f452a99879dc92a0483dd` | executed-at `2026-12-07T23:59:59Z` — identical digest; rendered file differs only on the digest-blind J-3 line |

Run shape: 11 replay entries · 2 proposals · 2 candidates · 0 raised citations · posture **Descriptor-Driven**. The 2-proposal shape (against the CLI carriage's 3) is itself RAT-A1-R-G4 evidence: the corpus was driven by the descriptor's two declared evidence records, not the CLI reference corpus.

| Golden | Requirement | Disposition | Evidence |
|---|---|---|---|
| RAT-A1-R-G1 | Descriptor loads successfully | **PASS** | `TestG1DescriptorDrivenRunCompletes`; live pair |
| RAT-A1-R-G2 | Descriptor digest stable | **PASS** | `TestG2DescriptorDigestStableAcrossTimestamps`; live pair digest `6efad707…` |
| RAT-A1-R-G3 | Descriptor metadata present in journal | **PASS** | `TestG3DescriptorMetadataPresentInJournal`; live journal provenance block |
| RAT-A1-R-G4 | Descriptor drives runtime inputs | **PASS** | `TestG4DescriptorDrivesRuntimeInputs`; 2-proposal live shape |
| RAT-A1-R-G5 | Descriptor drives replay artefacts | **PASS** | `TestG5DescriptorDrivesReplayArtefacts`; 11/11 replay entries reproduced |

## 5. Failure Tests — RAT-A1-R-F1..F5

| Failure | Required pass | Disposition | Evidence |
|---|---|---|---|
| RAT-A1-R-F1 | Missing required field → refused before runtime execution | **PASS** | `TestF1MissingFieldRefusedBeforeRuntime` (harness level: no runtime side-effects) + `TestF1MissingRequiredFieldRefused`, `TestF1IncompleteEvidenceRecordRefused` (validation level) |
| RAT-A1-R-F2 | Unknown schema version → refused | **PASS** | `TestF2UnknownSchemaVersionRefused` (descriptor validation) + journal-builder refusal |
| RAT-A1-R-F3 | Unknown capability declaration → refused | **PASS** | `TestF3UnknownCapabilityRefused` — strict decode with closed capability vocabulary |
| RAT-A1-R-F4 | Descriptor/runtime mismatch → refused | **PASS** | `TestF4DescriptorRuntimeMismatchRefused` — `-descriptor` + overriding `-example`/`-lenses` refused; posture/carriage contradiction refused at journal Build |
| RAT-A1-R-F5 | Missing descriptor digest → refused | **PASS (builder-level; disclosed)** | `TestDescriptorCarriageMissingDigestRefused` — the journal builder refuses a carriage without a well-formed digest. Disclosed: at the harness CLI level this case is structurally unreachable because the digest is generated inside `LoadValidated` before any binding exists; the F5 floor is therefore evidenced at the journal boundary of record. If the Authority requires a CLI-surface F5 refusal path, that is new implementation work outside this commission's scope and is not self-authorised |

**Deferred posture disclosed (DV-3 No-Evidence):** a descriptor declaring `evidence: none` is refused at binding (`TestNoEvidencePostureRefusedAtBinding`) — the realised working-set model requires a declared basis. The No-Evidence posture is **deferred and disclosed**, never silently defaulted. The refusal message names the deferral. This is a known boundary of the bridge, not an omission: execution of the posture requires a working-set model decision that belongs to corpus execution (S4+), not to infrastructure.

## 6. Incident Record — Lens-Run Journal Digest Divergence and Overwrite (disclosed, unresolved at Authority level)

### 6.1 What happened

During evidence regeneration for this pack, the recorded lens-run command (`-lenses lens-iv-elevate -confidence 0.86 -executed-at 2026-12-07T00:00:00Z -journal-out …/journal-exk1-harness-lens.yaml`) produced journal digest **`f85790cb17b95638dc6456e9da21ab22145967be63994e92773ebfc80a2f9846`** — not the §192-recorded **`474868683f36e15b0b3d15349c4d7e32f882bd2d6287c5159141ddd6f58d15ca`** — and **overwrote** the recorded artefact `journal-exk1-harness-lens.yaml`. The investigation that followed is recorded here in full.

### 6.2 Findings

1. **The base path is byte-stable across every surviving code state.** The recorded base digest `adc6fa95e634c199a3a1012f65eeb17f113dad510cf44179155a262bf4dff835` reproduces exactly under: the current code of record (fresh root and shared root), and the preserved `lattice/lrv` binary (built 14:11, a pre-bridge code state). The divergence is therefore confined to the lens-run-specific carriage in `cmd/lrv/main.go`.
2. **The recorded lens run executed a materially different perspective record.** The filed pack LRV-H1-D4 (IR-3) quotes the recorded lens run's Perspective Digest as **`a8308d41…`**; every reproduction under the code of record produces **`3924040b…`**. `a8308d41…` matches no digest line the current code produces for the same flags — the recorded run's perspective record differed in its lens-branch configuration carriage.
3. **Three code states are evidenced for the lens path.** Preserved binary (14:11): lens digest `afbf5a14…`, stage tuple `Lens Version: ""`. Current code: lens digest `f85790cb…`, `Lens Version: v1`, perspective `3924040b…`. Recorded §192: lens digest `47486868…`, perspective `a8308d41…`. Neither surviving state reproduces the recorded digest; the recorded state is a third, superseded code state from the S3b session.
4. **Shared-root and flag hypotheses were eliminated experimentally.** Base-then-lens runs into a shared root reproduce `adc6fa95…` and `f85790cb…` exactly — root state does not participate in the divergence; the recorded run's quoted flags (D4: stage 0, `lens-iv-elevate`, v1, Production; confidence Present 0.86) match the re-run's flags.
5. **Reconstruction of the superseded carriage failed.** Seventeen targeted variants of the perspective lens-branch carriage (LensEntry-mirror shapes, position/participation/composition-mode keys, profile carriage, purpose, note, flow-level carriages, aim variants) were executed through the real perspective invocation path — none produced `a8308d41…`. The superseded source is unrecoverable: the LRV area is untracked in `lattice` git, and no APFS local snapshots exist. The throwaway probe was deleted after the investigation; no production code was altered.
6. **The lens evidence surface has been re-established under the code of record.** `journal-exk1-harness-lens.yaml` now carries the current-code digest `f85790cb…` (executed-at `00:00:00Z`) and a new companion `journal-exk1-harness-lens-replay.yaml` (executed-at `23:59:59Z`) reproduces `f85790cb…` exactly — the lens path is digest-deterministic under the code of record, evidenced live. The overwritten file was **not** deleted or edited; its content stands as the current-code evidence surface.

### 6.3 Root cause (two distinct failures)

- **Recorded-evidence freshness failure:** the §192 lens digest was generated by a code state that was superseded during the same working day (lens-branch carriage evolution in `cmd/lrv/main.go`), and the recorded digest was never re-validated against the evolved code of record. The base digest survived because the base path was unaffected; the lens digest did not.
- **Evidence-surface overwrite failure:** the regeneration re-run reused the recorded `-journal-out` path, destroying the original artefact before the divergence was known. The recorded digest survives only in session-log §192, the filed D3 pack, and this record.

### 6.4 Disposition and carried items

- The recorded `47486868…` stands as a **historical record flagged NON-REPRODUCIBLE-OF-RECORD**. It is not silently reconciled, replaced, or re-labelled as matching.
- **Carried to the Authority (recommendations, not self-authorised):**
  - *Evidence freshness discipline:* a recorded digest must be re-validated against the code of record at each subsequent execution session that touches its path; a digest that no longer reproduces is disclosed at the next filing, not discovered by accident.
  - *Write-once evidence discipline:* a recorded `-journal-out` path must never be reused for a re-run; re-runs write to companion `-replay` paths (the pattern already used by the descriptor pair and now the lens pair).
- Impact on this commission: **none of AC-A1-R-1..10 is affected** — the incident concerns a §192 (S3b-session) artefact, not the descriptor bridge; AC-A1-R-9 determinism holds for every journal the current code produces (base, lens, descriptor-driven — all evidenced by replay pairs).

## 7. Descriptor → Journal Mapping (commission A1-REALISATION-01 §6, ARCHITECTURE-01 §9)

The mapping `Descriptor → Runtime Inputs → Runtime Outputs → J-1..J-15` is deterministic and evidenced:

- **J-1** Example Identity ← `desc.ID` (`EX-BRIDGE-VERIFY` in the live run; for corpus descriptors, the corpus ID of record)
- **J-2** Corpus Version ← harness corpus version of record
- **J-4** Input Artefacts ← `desc.Evidence` (class FA-ASSERTION, id `asrt-lrv-<evidence-id>`, role *Descriptor-Declared Evidence*) + strategy declaration
- **J-5/J-6** Perspective and Lens Chain ← `desc.Perspectives`/`desc.Lenses` through the same validated admission path as the CLI carriage
- **J-7** Reasoning Goal ← `desc.Questions[0]`
- **Descriptor provenance block** (mandatory surfaces, commission §6): Descriptor Digest, Schema Version, Descriptor Identity, Descriptor Metadata — rendered and digested only on descriptor-driven runs; the CLI carriage carries a disclosed posture line instead and its digest is unchanged (backward compatibility proven by the base reproduction and `TestCLIFlagCarriageDigestBackwardCompatible`)

## 8. Verification Posture

- Every criterion and test of the commission maps to a named test or a live digest in this pack; nothing is asserted without evidence.
- The governing principle is exercised, not asserted: an independent reviewer can determine **what was executed** (descriptor identity + digest in the journal), **that it was valid** (refusal battery), **that it was deterministic** (replay pairs), and **what the runtime received** (descriptor-driven bindings) — from the journal and this pack alone.
- The lens incident of §6 is disclosed in full, including what is **not** recoverable. No digest is claimed as reproduced that was not reproduced.

*End of LRV-H1-A1-D6.*
