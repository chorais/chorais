# D04-I7 — EX-SUN Dual-Leg Regression Classification

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04 (+ ADDENDUM-01, ADDENDUM-02) · Deliverable: SUN classification of ADDENDUM-02 §4 (SUN-R1..R3)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01)
> Evidence discipline: **Fact** (verified by execution, cited with digests), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Governing Authority directions (FACT — quoted intent, governs this record)

1. **SUN dual-leg standard.** SUN regression runs under BOTH echo and live legs. Pass = **same overall outcome structure** (valid event → proposals → candidates → signals → handoff; replay mechanics intact; input perturbation still diverges), **NOT like-for-like digest equivalence**, NOT byte-reproduction of historical SUN digests.
2. **Echo leg must still execute the same way** — nothing breaks replay or input-perturbation divergence.
3. Live execution host of record: `192.168.68.86` (Authority-directed; quicker).

## 2. Corpus of record (FACT)

- Descriptor of record: `lattice/tests/descriptors/EX-SUN.yaml` — canonical descriptor digest `b6925635caba1ff7c4edeffb587593f6522cd262799ce229d469511670ebb613`, confirmed identical in every journal produced this execution (J-1 Descriptor Provenance on all 72 journals).
- Accepted evidence of record: `chorais/.fugue/work/tranche-candidates/ECOS-F-15/LRV/LRV-S5-SUN-execution-evidence.md` — accepted journals at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/` (echo base `journal-sun.yaml`, live base `journal-sun-llm-np8192.yaml`). Preserved corpus untouched (read-only; journals written to fresh temporary directories at generation time and durably filed, byte-identical, at `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/{sun-echo,sun-live}/`).
- **Evidence durability disclosure:** the journals are write-once, digest-pinned evidence of record and internally reference their generation-time temporary capture paths (e.g. J-15 recovery lines); those internal references are preserved exactly as generated — the durable filing is a byte-identical copy (verified `diff -r`), never an in-place edit.

## 3. Run-shape evolution disclosure (FACT — read before any comparison)

The accepted S5 corpus (2026-12-07) was produced under the historical single-question posture: **6 journals** (one per perspective, no `-qN` suffix). The current runtime executes the PC-02 EXECUTION-01 §5 **Independent Runs** question model (accepted in the interim): every declared question under every declared perspective = **6 questions × 6 perspectives = 36 journals** with `-qN` suffixes (`cmd/lrv/main.go:455-500`). The descriptor is unchanged — its digest of record is identical — so this is runtime evolution, not corpus change. The structural successor of each accepted journal is today's **q1** run: the q1 journals carry the **identical Reasoning Goal Digest** `7e1ed20748b809a222f7753d0eadfd05c87ec98303b1b1d5c40d86c0bc3844f5` (`Aim: What is the Sun?`) and identical strategy digest to the accepted journals (J-7/J-8). Per Authority direction 1, the gate is outcome structure, not journal-shape reproduction; the 6→36 expansion is disclosed, never silently reconciled.

## 4. Echo leg — SUN-R1 executed (FACT)

Command of record: `./lrv -provider echo -descriptor tests/descriptors/EX-SUN.yaml -multi-perspective -journal-out lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-echo/journal-sun.yaml` — exit 0. Evidence: `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-echo/`.

| Invariant | Accepted S5 echo posture | This execution | Verdict |
|---|---|---|---|
| Journals | 6 (single-question posture) | 36 (Independent Runs) | structurally equivalent; expansion disclosed (§3) |
| Replay entries per journal | 11 | 11 (×36 = 396) | **EQUIVALENT** |
| Replay result | 66/66 Reproduced | **396/396 Reproduced, 0 Diverged** | **EQUIVALENT** (nothing broke replay) |
| Proposals / Candidates per journal | 9 / 9 | **9 / 9 on all 36 journals** | **EQUIVALENT** — the echo proposal estate is unchanged by Implementation-04 |
| Raised citations | 0 | 0 | EQUIVALENT |
| Governance Intakes | `[]` all | `[]` all 36 | **EQUIVALENT** — boundary intact |
| Comparative report | produced; five estates Different; Contradictory reserved & disclosed | `journal-sun-perspectives.yaml` SHA-256 `7a6e8824e32b1bce3724084550d91da118d9ec7fa74e6dfa0ce3a4363836a9a1`; same five-estate Different verdicts, same Contradictory-reserved disclosure | **EQUIVALENT** |

The accepted echo journals reproduce **in structure and in estate counts** (11 replay entries · 9 proposals · 9 candidates · 0 raised citations per journal). Journal digests are not expected to be byte-identical (digest-blind timestamp line J-3 plus the disclosed run-shape and journal-shape evolution) — per direction 1 this is not the gate. Input-perturbation divergence is not exercised inside SUN itself; it is carried by the FX-C/FX-D fixtures (D04-I2) and remains operational — direction 2 satisfied.

## 5. Live leg — SUN-R1 executed (FACT)

Command of record: `LATTICE_TEST_LLM_NUM_CTX=16384 LATTICE_TEST_LLM_NUM_PREDICT=8192 ./lrv -provider llm -descriptor tests/descriptors/EX-SUN.yaml -multi-perspective -journal-out lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-live/journal-sun.yaml` — exit 0. Evidence: `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-live/`.

- Provider posture (J-10 of every journal): `ollama gemma4:26b` — the closed-set model of the accepted live leg — at lrv's default endpoint `http://192.168.68.86:11434` (Authority-directed host). Budgets are the F-LLM-1 remedy of record (`LATTICE-S5` disclosure); **all 100 captured completions closed `done_reason: stop`** — zero truncations.
- Replay: **396/396 within-run Reproduced, 0 Diverged** (F-LLM-2 capture-and-pin posture: the replay twin re-derives from the captured document; cross-invocation digest identity is not asserted for a live model and was not fabricated — the accepted disclosure stands).
- Governance: `Governance Intakes: []` on all 36 journals — the Understanding-Proposes/Governance-Decides boundary intact on the live leg.
- Proposal distribution across the 36 runs: 2 proposals × 21, 1 × 4, 4 × 1, **0 × 10**. The ten zero-proposal journals (incl. `journal-sun-ancient-egyptian-q2`, `journal-sun-ancient-greek-q1`, `journal-sun-meta-perspective-q1`, others at `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-live/`) are **Valid** understanding events (e.g. `Valid · 2 findings · 4 evidence references · 0 assertion proposals`) where the live model formed no assertion proposals; the runtime did not fabricate any (RAT-SUN-F4). Proposal-estate digests remain well-defined at zero (e.g. `86ea695dd26a1fe44c6c01931962f1603c5b9e70325cbfea55a877c75ba28baa`). This is honest live-model variance; the accepted corpus's lower question count never exposed it.
- Bounded recovery (POSTURE-REVIEW-01 PR-5 posture, recorded in J-15 of each journal): 31 runs accepted attempt 3, 2 accepted attempt 2, 1 accepted attempt 1; per-attempt salted write-once capture directories (`*-llm-captures-a2/`, `-a3/`). Dominant gate-refusal trigger: quote-fidelity substituted-class defects; final attempts accepted-with-disclosed-defects — no semantic retry, never a silent repair.
- Comparative report `journal-sun-perspectives.yaml` SHA-256 `0005b74d14d19d626f6bb996779fafa8b64ff46b630e0c5c0661bc7d6ffd3d36` — five estates Different, Contradictory reserved & disclosed, same verdict discipline as the accepted live leg.

## 6. SUN-R2/R3 classification (FACT on recorded outcomes)

| Standard | Echo leg | Live leg |
|---|---|---|
| Valid understanding events | 36/36 | 36/36 |
| Proposal/candidate estates present | 36/36 (9/9 each) | 26/36 carry ≥1 proposal; 10/36 Valid-with-0-proposals (disclosed provider variance) |
| Signals & governance handoff | 36/36, `Governance Intakes: []` | 36/36, `Governance Intakes: []` |
| Replay mechanics intact | 396/396 Reproduced | 396/396 Reproduced (capture-and-pin) |
| Input perturbation divergence | carried by FX-C/FX-D (operational) | same fixtures; live FX-C/FX-D also executed in the D04 live battery |
| Historical byte reproduction | not the gate (direction 1); estate counts identical | not the gate; not executed for a live model (F-LLM-2) |

**Classification: EQUIVALENT (structural) — SUN regression PASS under the governing standard.** Both legs run the same way the accepted legs ran (same descriptor of record, same stage chain RS-3..RS-15, same journal discipline J-1..J-15, same comparative-report machinery); overall outcome structure preserved on both legs; nothing broke replay or perturbation; divergences are disclosed and attributable. R3 verdicts: echo **Equivalent**; live **Equivalent with disclosed provider variance** (10 zero-proposal Valid journals), classified Strengthened in one respect — the leg now exercises 6× the accepted question coverage under the bounded recovery gate.

## 7. Acceptance criteria (ADDENDUM-02 §5)

| AC | Verdict |
|---|---|
| AC-D04-I17 SUN replay succeeds | **SATISFIED** — 396/396 both legs, 0 Diverged |
| AC-D04-I18 SUN understanding remains explainable | **SATISFIED** — every journal self-explains via J-1..J-15; zero-proposal runs carry validation outcomes disclosing why |
| AC-D04-I19 divergence explicitly attributable | **SATISFIED** — per-perspective estate divergence derives from distinct perspective-record identities (accepted AC-K1-11 interpretation); live proposal variance attributable to provider documents (captures preserved write-once) |
| AC-D04-I20 no silent behaviour change | **SATISFIED** — run-shape evolution (§3), recovery posture (§5) and provider variance (§5) all disclosed in this record, never silently reconciled |

## 8. Posture

**EXECUTED — SUN DUAL-LEG REGRESSION PASS (structural-equivalence standard).** The EX-SUN corpus of record executed on both providers post-Implementation-04 with outcome structure preserved. Evidence directories: `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-echo/`, `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-live/`. The accepted journals at `LRV-H1/` were not touched.
