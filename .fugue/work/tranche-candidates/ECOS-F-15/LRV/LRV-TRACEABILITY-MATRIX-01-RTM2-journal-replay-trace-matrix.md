# LRV-TRACEABILITY-MATRIX-01 — RTM-2 Journal & Replay Trace Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-TRACEABILITY-MATRIX-01 (COMMISSIONED) -->
<!-- Executor session; no authority act created. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV
- **Status:** CANDIDATE — executed 2026-12-09
- **Tree:** `[T15]` = `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`
- **Journal schema of record:** `lattice.journal/v1`, corpus `lrv-corpus-v1`, posture `Descriptor-Driven` (declared in every journal header)

## 1. Purpose

RTM-2 answers: *for each estate, which journal family carries the evidence, what is the replay twin of that family, how are live legs and recovery attempts distinguished, and where do the raw provider captures live.* Replay doctrine of record: **replay = validate the captured estate, never regenerate understanding** (`AUTHORITY-ECOS-F-15-LRV-RB-PC-1-DISPOSITION-01.md` §7).

## 2. LRV estate trace matrix

| Estate | Corpus Examples | Journal Family | Live Variant | Replay Family | Replay Entries | Capture Convention |
|---|---|---|---|---|---|---|
| **LRV-H1** | EX-K1, EX-K1-HARNESS, EX-K1-R1, EX-P5, EX-SUN, EX-SUN-R1, EX-BRIDGE-VERIFY | `journal-exk1-harness{,-descriptor,-lens}.yaml`; `journal-exk1-pres4-commission.yaml`; `journal-exp5-<perspective>-qN.yaml`; `journal-sun-*` | live `*-llm-captures` dirs for exp5 | `journal-exk1-{harness-descriptor,harness-lens,pres4-commission}-replay.yaml`; `journal-exk1-r1-replay-*`; `journal-exp5-*-replay-*` | 148 | `<journal-stem>-llm-captures/` |
| **LRV-VOCAB50-ECHO-VERIFICATION** | EX-K1-R1, EX-SUN-R1 | `journal-exk1-r1-vocab50-perspectives-<p>.yaml` (4 perspectives); `journal-sun-r1-vocab50-perspectives-<p>-q1..q6.yaml` (7 perspectives) | none (deterministic echo only) | **none** — 0 replay-named files | 0 | none (no captures) |
| **LRV-POSTURE-REVIEW** | EX-F4 | `journal-f4-echo-posture-review-<p>-q1..q5.yaml` (+ `perspectives.yaml`); live `journal-f4-llm-posture-review-<p>-qN.yaml` with variants `m12-`, `salt-a`, `salt-b`, `transport-refusal` | live salt-variant legs of record | none named `replay` — salt variants *are* the comparative legs | — | `-llm-captures`, `-llm-captures-a2`, `-llm-captures-a3` (gambler, transport-refusal) |
| **LRV-S6A** | EX-P1..EX-P4 | `journal-<ex>-<perspective>-q1..q5.yaml`; f1 fidelity variant family `journal-<ex>-llm-np8192-f1-<p>-qN.yaml` | `journal-<ex>-llm-np8192-<p>-qN.yaml` (ollama `gemma4:26b`, capture-and-pin posture, `LRV-ADDENDUM-05 §3`) | `journal-<ex>-replay-<p>-qN.yaml` + `journal-<ex>-llm-np8192-replay-<p>-qN.yaml` | 144 | `<stem>-llm-captures/` |
| **LRV-S7** | EX-B1, EX-B2, EX-C1, EX-C2 | `journal-<ex>-<perspective>-qN.yaml` (ancient-egyptian/ancient-greek/norse/reincarnation/meta/observed-vs-inferred) | `journal-<ex>-llm-np8192-<p>-qN.yaml` | `journal-<ex>-replay-<p>-qN.yaml` | 144 | `<stem>-llm-captures/` |
| **LRV-S9** | EX-F1..EX-F4 | `journal-<ex>-<perspective>-qN.yaml` (dialectical, logical-formalist, opposition-campaigner, prohibition-campaigner, rhetorical…); recovery legs recorded **in the filename**: `journal-<ex>-llm-np8192-a2-<p>-qN.yaml`, `-a3-` (23 a2 + 23 a3) | `journal-<ex>-llm-np8192-<p>-qN.yaml` | `journal-<ex>-replay-*` + replay captures | 428 | suffix dirs (most) + attempt infix (S9 recovery legs) |
| **LRV-S10** | EX-D1..EX-D3, EX-DEC-F1-R1..EX-DEC-F5-R1 | `journal-d1/d2/d3-<perspective>-qN.yaml`; fallback descriptor family `journal-df1..df5-*.yaml` | `journal-d1-llm-np8192-<p>-qN.yaml`; fallback live e.g. `journal-df2-llm-np8192-governance-clerk.yaml` | `journal-<ex>-llm-np8192-replay-<p>-qN.yaml`; `journal-dfN-replay-*.yaml` | 380 | `<stem>-llm-captures/` incl. `-a2` (e.g. `...-q4-llm-captures-a2`) |
| **LRV-S11** | EX-L1..EX-L6 | `journal-l1..l6-<perspective>-q1..q5.yaml` + `journal-l1-perspectives.yaml` rollups (7 perspectives incl. architecture-orientation, capability-auditor, governance-orientation, limitation-sceptic, onboarding-reader, meta, observed-vs-inferred) | none (echo-only estate — disclosed posture) | `journal-l1-replay-<perspective>-qN.yaml` | 216 | none |
| **LRV-S11-LIVE** | EX-S11-LIVE-1..4 (derived EX-L1/L2/L5/L6) | `journal-live1..4-<perspective>-qN.yaml` (operator/reviewer/sceptic × q1..q5) + `journal-liveN-perspectives.yaml` rollups; run params in `comparison-live1..4.md` headers | live `gemma4:12b` @ `http://192.168.68.86:11434`, temp 0, 16384/8192, declared salts `s11-liveN-{exec-a1,replay-r1}` | `journal-liveN-replay-<perspective>-qN.yaml` (fresh salts) | full second pass | `<stem>-llm-captures/` + `-a2`/`-a3` (153 capture dirs; 28 QF-gate + 4 length + 1 shape refusals preserved as failure evidence) |

## 3. Cross-cutting conventions of record

1. **Deterministic vs live**: deterministic journals sit beside their live twins in the same estate; live legs are distinguished by the `-llm-np8192-` infix (num_predict 8192) plus a sibling `<stem>-llm-captures/` directory. Fully deterministic estates (no captures): `LRV-VOCAB50-ECHO-VERIFICATION`, `LRV-S11`, and all non-infix journals elsewhere.
2. **Replay naming**: `replay` inserted into the journal stem. Replay families exist in H1, S6A, S7, S9, S10, S11, S11-LIVE; none in VOCAB50 (echo-only) or POSTURE-REVIEW (salt variants are the comparative legs by design).
3. **Recovery attempts**: two spellings of record — suffix capture dirs (`-llm-captures-a2`, `-a3`) in most estates, and attempt infix in the journal filename itself in S9. Both preserve every refused attempt as failure evidence (write-once).
4. **Manifests**: `journal-<ex>-perspectives.yaml` rollups declare the perspective set; `comparison-liveN.md` records run parameters. No harness scripts or readmes live inside estates — estates are write-once evidence only.
5. **Harness provenance**: recorded per journal via authority ACT references in headers (e.g. `AUTHORITY-ECOS-F-15-LRV-S11-LIVE-SCENARIO-01`, `LRV-ADDENDUM-05 §3`, `S6A-COMMISSION-01`).
6. **Salt visibility**: the declared execution salt appears on the `EXECUTION SALT:` line of `prompt.txt` (line 133 in S11-LIVE captures) — all 60 exec↔replay prompt pairs differ only on that line.

## 4. Harness of record

`[L]cmd/lrv` — descriptor-driven understanding environment. Each execution is a clean-room temporary Lattice execution constructed from the descriptor of record (`lrv-harness-*` temp root), running the real runtime stage chain RS-3..RS-15 against a real filesystem estate; only journal + replay evidence survive. Providers of record: `echo` (deterministic provider of record) and `llm` (live). Determined by `LRV-RA-01-runtime-architecture-note.md` under `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-PC02-DISPOSITION-01.md` §6.

## 5. Non-LRV verification estates carrying journal/replay evidence

| Estate | Purpose | Journal/Replay character |
|---|---|---|
| `phase1-golden{,-run1-think-enabled,-run2-compound-reference,-transport-amendment}/` | real-LLM golden phase; scenario dirs `LLM-G1..G5` with `prompt.txt`, `request.json`, `response.json`, `thinking.txt`, `result-summary.json` | run-variant dirs = re-executions under varied flag or amended transport |
| `phase2-dark/`, `phase3-adversarial/` | absence-preservation and adversarial raw captures `LLM-D1..D5`, `LLM-A1..A5` | raw capture dirs only |
| `integration-validation/` | 14 scenario dirs `int-1..int-7c` + `qfg4-precision-probe` | `summary.json` per scenario |
| WS-B/C/D/E verification packs | workstream verification receipts | go-test estates, cited in RTM-1 §3 |

## 6. Acceptance-criteria position (RTM-2 contribution)

- **AC-RTM-4** (every replay path identified): §2 identifies the replay twin for every family that has one, and discloses the two estates where no replay twin exists together with the reason of record.
- **AC-RTM-5**: a reviewer can go from any capability in RTM-1 to its journal family and replay twin via §2 without programme-history review.
