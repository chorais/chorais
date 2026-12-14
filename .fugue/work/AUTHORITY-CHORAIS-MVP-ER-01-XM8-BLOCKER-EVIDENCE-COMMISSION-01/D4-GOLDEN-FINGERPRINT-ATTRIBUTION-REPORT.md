# D4: Golden Fingerprint Attribution Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01
Work Unit B (GF-01..GF-09). Executor: Zed. Date: 2026-12-14.
Classification: EVIDENCE ONLY — no fingerprint re-pin, artefact correction or manifest modification performed.

## §1 Verified facts

### §1.1 Pin file and manifest state (GF-01 scope boundary)

- Pin file: `tests/fixtures/mvp/golden_artifact_fingerprints.json`.
- XM8-pinned at `lockdown_manifest.json` line 327: `b87107dc707aa2b0e8fe41984bbeed68de10c391692cf153294c47d87484a417`.
- On-disk pin-file digest at HEAD (6708b89c): **identical** — `b87107dc…`.
  The pin file itself is manifest-green and unmodified; the failure is in the
  three fingerprint VALUES it pins, not in its own integrity.
- The consuming tests report exactly three fingerprint mismatches; all other
  entries match.

### §1.2 Failing entries — pinned vs observed (GF-01, GF-02)

All three failures are fingerprint sub-field mismatches only; every projected
scalar sub-field (e.g. `decision_count`, `status`, `final_stage_id`,
`trace_event_count`, `termination_reason`, `decision_codes`) matches its pin.

| Entry | Pinned fingerprint | Current (observed during this commission's investigation runs) |
|---|---|---|
| `admission_conformance_report` | `6677518a48ed8d8215e79f3fe731bc7e892b414c82afa1081241c5cbf4f27b1c` | `1ae4954005591fa4e259e2b38ae62cec251e60caddbdc346c20522b632d2d201` |
| `admission_replay_log` | `fbd796a311398e8200b147f763dec4723339c1df2a56cc0bd2b33966eed1504d` | `3eae3da676e6107d9650c8c358ab98318f10ee12d30acb840e8c4389052a9787` |
| `runtime_result` | `9b32b6e228a7d010778a36faa7aabe9fca8657f9c2d730409b21bb58b7b7360f` | `2b27aa1daaef5601451edc6f9569d816534e0894415a7cbeb866b4442de26be4` |

(The pinned values were read directly from the pin file this session; the
current values were recorded from the failing-test output during this
commission's non-mutating investigation runs. Both sets are observation
records — §1.6.)

### §1.3 Generating procedure (GF-03)

- The fingerprints are computed by `_project_artifacts()` inside the dark
  test file itself (`tests/mvp/test_xm7_full_system_validation.py`); each
  artefact is projected to scalar sub-fields and the fingerprint is computed
  over the projection. The procedure is **deterministic** — repeated runs at
  the same commit produce identical values.
- The pin file is **hand-curated**: it has been maintained across five
  revisions by manual value re-pin; no regeneration script exists for it.

### §1.4 Bisect attribution (GF-04)

Bisect was performed via disposable `/tmp/fp-bisect-*` worktrees
(all removed after the investigation; no residue remains in the project).

| Boundary | Result |
|---|---|
| Through `b3bdfc2c` | All three fingerprints match their pins |
| `a212ec26` | Untestable — venv incompatibility with the current toolchain (recorded limitation; the chain `b3bdfc2c → 25392108 → a3ca5fc0` is sufficient for attribution) |
| `25392108` | **First drift of the admission pair** (`admission_conformance_report` + `admission_replay_log`) — this commit is the ECOS-F-8 gate rename |
| `a3ca5fc0` | **First drift of `runtime_result`** — this commit is the WS-4 change; notably, its companion `tests/golden/simple/runtime_result.json` was re-baselined in the same commit but the fingerprint pin was missed |

### §1.5 Artefact correctness independently validated (GF-05)

Each drift boundary coincides with a separately recorded, authorised change:

- The admission-pair drift is caused by the **ECOS-F-8 gate rename** — the
  projected artefact contents changed because the gate identifiers were
  renamed by an authorised act.
- The `runtime_result` drift is caused by the **WS-4** runtime/coordination
  work, and its sibling companion artefact was re-baselined in the same
  commit — the artefact pipeline evolved and was updated everywhere except
  the fingerprint pin.

The current projections match the artefacts produced by the authorised code
at HEAD. **The artefacts are correct; the pin values are stale.** No evidence
of unauthorised artefact change was found at either boundary.

### §1.6 No automatic acceptance (GF-06)

No fingerprint value has been written to any file during this commission. The
values in §1.2 are observation records only. GF-06 is satisfied by the absence
of any mutation, verified by `git status` (D7 §3, Gate E-3).

## §2 Interpretation

1. **Drift = authorised evolution + maintenance gap.** Both drift causes are
   authorised programme changes (ECOS-F-8, WS-4). The pin file drifted because
   it is hand-curated and sits outside the recorded unit-regression scope of
   the commissions in which those changes were validated (see D6 §3), so the
   fingerprint-consuming tests were not in their acceptance gates.
2. **Not related to this programme's recent work.** Both drift boundaries
   predate the aggregate-strategy, C-7a and fixture-limitations work; nothing
   in the aggregate-strategy or C-7a digest chains is implicated.
3. **Scalar-vs-fingerprint asymmetry is diagnostic, not anomalous.** The
   projected scalars match while fingerprints differ, consistent with the
   fingerprint being computed over projection content that includes renamed or
   restructured (but semantically equivalent-per-projection-definition) values
   at the two boundaries — i.e. the projection definition itself intentionally
   includes the fields that ECOS-F-8 and WS-4 changed.

## §3 GF-01..GF-09 disposition summary

| ID | Requirement | Disposition |
|---|---|---|
| GF-01 | Every failing fingerprint identified | §1.1/§1.2 — exactly three, enumerated |
| GF-02 | Original and current values recorded | §1.2 table (full 64-hex values) |
| GF-03 | Generating procedure verified | §1.3 — `_project_artifacts()` in the dark test; deterministic; hand-curated pin |
| GF-04 | Historical attribution established | §1.4 — ECOS-F-8 (admission pair), WS-4 (runtime_result) |
| GF-05 | Artefact correctness independently validated | §1.5 — artefacts correct; pins stale |
| GF-06 | No automatic fingerprint acceptance | §1.6 — no mutation performed |
| GF-07 | Exact proposed modification identified | D5 §3 — three value substitutions, nothing else |
| GF-08 | No unrelated fingerprint changes proposed | D5 §3 — pinned explicitly |
| GF-09 | Regression and preservation requirements specified | D5 §5–§6; D6 §1/§4 |

## §4 Proposed action

**RE-PIN JUSTIFIED** — full disposition, exact modification set, preconditions
and stop conditions in D5.
