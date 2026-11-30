# ECOS-F:9:V-01 — D-3: Repository Truth Assessment

> Work unit: ECOS-F:9:V-01 — Independent Validation. Commission:
> AUTHORITY-ECOS-F-9-V-01-COMMISSION-01, deliverable D-3. Executor:
> Fugue agent (validator role) · 2026-11-30. All results below were
> **measured this session** against the certified `lattice`
> repository state. Nothing was modified: validation is read-only;
> running tests, builds, the regeneration gate and the CLIs does not
> modify the implementation.

## 1. Build and static analysis

| Gate | Command | Result |
|---|---|---|
| Build | `go build ./...` | **PASS** |
| Vet | `go vet ./...` | **PASS** |

## 2. Test suites — fresh, uncached

Executed after `go clean -testcache` with `-count=1` (fresh, uncached;
the default cached-result behaviour was deliberately defeated):

| Suite | Result |
|---|---|
| `go test ./internal/reeval/ -count=1` | **ok 0.319s** |
| `go test ./internal/lifecycle/ -count=1` | **ok 0.320s** |

Test inventory (verified by enumeration of `=== RUN` lines; 41 total
including subtests, 31 top-level test functions) maps exactly onto the
commission-specified corpora:

- **reeval (14 top-level):** T-GOLD-1 (`TestGoldOneOutcomeCorpus`),
  T-GOLD-2 (`TestGoldTwoDeterministicReplay`), T-GOLD-3
  (`TestGoldThreeGovernanceSafety`), T-DARK-1..5, T-INT-1..5,
  `TestEvidenceBuildersAreConditional`.
- **lifecycle (17 top-level):** T-GOLD-1..3, T-DARK-1..5, T-INT-1..5,
  T-PROG-1 (`TestProgOneProgressionCorpus`), T-PROG-2
  (`TestProgTwoDeterministicProgression`),
  `TestEvidenceBuildersAreConditional`, `TestAdmissionDuplicateRefusal`.

The inventory matches the commission test requirements §6 (:9:4) and
§5 (:9:5) exactly. No commission-required corpus is absent.

## 3. Regeneration gate

| Gate | Command | Result |
|---|---|---|
| REGENERATION GATE | `go run ./cmd/registergen -verify` | **PASS — empty diff** |

Register state: **Revision 14** (unchanged; no bump performed, none
authorised).

## 4. Byte-reproducibility (CLI digests, independently produced)

Each CLI was executed twice and piped to `md5`; digests were compared
across independent runs:

| CLI | Digest | Runs | Comparison to record |
|---|---|---|---|
| `go run ./cmd/reeval` | `df9e06366be75841bdb4b43debd21864` | 2/2 identical | Newly recorded this validation (the reeval CLI digest was not previously md5-recorded in the estate) |
| `go run ./cmd/lifecycle` | `a0f2372d9f9661a4163326eaf363f8f2` | 2/2 identical | **Independently matches the :9:5 recorded baseline exactly** |

The lifecycle digest match is a genuine external-comparison event
(FCQR-8-04 design guidance): the reproduction was compared against a
previously recorded baseline, not merely against itself.

## 5. Repository state and modification posture

- **No code file was created, modified or deleted.** Validation
  activities were limited to build/test/CLI execution and repository
  reading. Programme records were updated only in the `chorais`
  programme estate (deliverables, records), never in `lattice`.
- Certified boundaries consumed unchanged: register Revision 14;
  `ecos/reeval` and `ecos/lifecycle` registered (45th/46th classes);
  thirteen standing pauses UNLIFTED; SI-1 binding (no distributed
  runtime); no CP-5.
- Recorded chain identifiers consumed as validator anchors (from :9:5
  D-8): review instance `lifecycle-dc01caad2820affa930db6329eb0`,
  routing `lifecycle-44718ec55788de019b6f0cebc61c`, closed transition
  `lifecycle-c496f1467a6ed6584c11aeb08361`, typed failure
  `lifecycle-0c7205c0505bc6dfd2d8251777bc`, replay digest
  `89362f070e4c0936…`.

## 6. Finding

**F-9-V-01-D3-1.** The repository truth assessment confirms the
accepted implementation estate is executable, reproducible and
repository-valid at the certified state: build/vet PASS, both suites
pass fresh and uncached with an inventory exactly matching the
commission corpora, the regeneration gate passes with an empty diff at
Revision 14, and CLI behaviour is byte-reproducible with the lifecycle
digest matching the recorded :9:5 baseline. AC-V01-1 is further served.

*End of D-3.*
