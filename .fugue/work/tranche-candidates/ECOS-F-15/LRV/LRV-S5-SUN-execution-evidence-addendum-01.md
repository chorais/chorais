# LRV-S5-SUN Execution Evidence — Addendum 01 — Perspective and Lens Blindness of Understanding Generation

**Status: CANDIDATE — ADDENDUM to `LRV-S5-SUN-execution-evidence.md` (filed write-once; the parent pack is not edited). COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded.**

Parent pack: `LRV-S5-SUN-execution-evidence.md` (CANDIDATE).
Parent Commission: AUTHORITY-ECOS-F-15-LRV-S5-COMMISSION-01 (filed of record).
Extended scope: AUTHORITY-ECOS-F-15-LRV-ADDENDUM-05 (S5 Extended Real-LLM Realisation Validation — Scoped Validation Authorisation).
Accepted semantics of record: PERSPECTIVE-EXECUTION-01 bridge (CLOSED · ADOPTED as permanent LRV runtime infrastructure; §4 non-goals: no changes to understanding generation) and the twice-determined AC-K1-11 interpretation (Runtime Perspective Divergence, not Textual Variation).
Trigger: **Authority review of the live capture estate** (`journal-sun-llm-np8192-ancient-greek-llm-captures/response.json`) surfaced that Understanding Generation is perspective-blind and lens-blind, and that the descriptor's questions 2..6 were never executed as queries.

---

## 1. Finding of Record — Generation Input Is Perspective-Agnostic

All six live executions received **byte-identical generation input**:

| Artefact | SHA-256 | Identical across all six perspectives |
| --- | --- | --- |
| `prompt.txt` | `eed448a8a786612521e06a8f07164f225e34994cac201a44be43d0fd51fccede` | **Yes — 6/6 byte-identical** |
| `request.json` | `93cfae27ad41207fb3ffd4a15b679ec527658e82650155e975f01d26d5ddd594` | Yes (sampled 3/6; prompts identical ⇒ requests identical) |
| `document.json` | see §2 | **No — 5/6 byte-identical, 1 distinct** |

The prompt carries: the interpretive aim (`Interpretive aim: What is the Sun?` — descriptor `Questions[0]`), the nine-section `ur-1` schema rules, and the admitted evidence references. It does **not** carry:

- the declared perspective name (SUN-P1..P6 realisation);
- the declared lens chain (`lens-iv-elevate`);
- the declared questions 2..6 (the ADDENDUM-05 §6 required queries).

The engine cannot prioritise a perspective, lens or question it never receives. This is structural, not a prioritisation failure.

## 2. Perspective Blindness — Evidence

The perspective is realised solely as the RS-3 **record identity** (`fa-perspective-lrv-ex-sun-<perspective>`, J-4 `Role: Driving Perspective`), which propagates through the digest chain. The generated content is unconditioned:

| Perspective execution | `document.json` SHA-256 | Distinct? |
| --- | --- | --- |
| `ancient-egyptian` | `a649b25b8a5b2b4623f4d82994cc316ac1ddb220766fc416e990113c6b9594e1` | Yes (sampling difference only) |
| `ancient-greek` | `edb3b4bcabfc44c92898178b44705cd871d8731c801962d433a841d794920cf4` | — |
| `ptolemaic-medieval` | `edb3b4bcabfc44c92898178b44705cd871d8731c801962d433a841d794920cf4` | identical to ancient-greek |
| `modern-astronomy` | `edb3b4bcabfc44c92898178b44705cd871d8731c801962d433a841d794920cf4` | identical to ancient-greek |
| `observed-vs-inferred` | `edb3b4bcabfc44c92898178b44705cd871d8731c801962d433a841d794920cf4` | identical to ancient-greek |
| `meta-perspective` | `edb3b4bcabfc44c92898178b44705cd871d8731c801962d433a841d794920cf4` | identical to ancient-greek |

- The journals remain six distinct digests (runtime lineage divergence through the perspective-record identity) — the twice-determined AC-K1-11 interpretation governs and is not overturned by this addendum. What this addendum records is that **content-level divergence is not demonstrated**: with identical input, the one differing document (`ancient-egyptian`, eval 2139 vs 1916) differs through provider sampling nondeterminism at temperature 0, not through perspective conditioning.
- Content consequence of record: every execution synthesised the same modern-astronomy-flavoured account, and recommended `Adopt` for *"The Sun is a star composed of hot plasma undergoing hydrogen fusion"* in the `ancient-greek`, `ptolemaic-medieval` and `meta-perspective` executions. The mandated SUN-P6 meta-answer (*why do all five perspectives produce different answers?*) is answered at lineage level only (parent pack §8) — the model's own meta document could not answer it, because it received identical input and produced a corpus synthesis.

## 3. Lens Blindness — Evidence

`lens-iv-elevate` is bound as the RS-5 record (J-4 `FA-LENS` input artefact) and as descriptor provenance. In the provider prompt, occurrences of "lens": **0** (`grep -c -i lens prompt.txt` = 0). The lens chain conditions nothing in generation; it exists as record, lineage and provenance.

## 4. Question Scope — Only Questions[0] Executed

The harness binds the reasoning goal from `Questions[0]`. The declared questions 2..6 — precisely the **ADDENDUM-05 §6 required queries** (*What causes the Sun to move? · What is the Sun made of? · How do we know? · What evidence exists? · What evidence contradicts this?*) — are recorded in J-1 Descriptor Provenance but were **never executed as queries**. ADDENDUM-05 §6's requirement that the required queries "must be answered per perspective" is therefore **not evidenced** by the journals: one question was answered, once per perspective, perspective-blind. (Deterministic leg: same architecture — structurally parallel estates per perspective, §201 observation; divergence via record identity only.)

## 5. Architectural Attribution

This is the realised architecture accepted of record, not a defect introduced in S5:

- PERSPECTIVE-EXECUTION-01 §4 non-goals explicitly excluded changes to understanding generation ("execution-path selection only"); the bridge was commissioned and accepted on that scope.
- AC-K1-11 was twice determined SATISFIED under **Runtime Perspective Divergence** — the echo leg could not show what the live captures now show plainly: what that accepted interpretation implies at content level.
- The harness binds `reasoning goal ← Questions[0]` generically (AC-A1-R-7 discipline — no example-specific branches); perspective, lens and questions 2..6 are provenance, not generation inputs.

## 6. Impact on the Parent Pack's Dispositions (corrections of record; parent pack unedited)

1. **F-LLM-3 restated:** the six **journals** are distinct (runtime lineage divergence); the six captured **documents** are NOT distinct — five byte-identical, one differing through sampling nondeterminism. The parent pack's wording "The six captured documents are distinct (distinct summaries, findings and assertion counts…)" is inaccurate as to distinctness: the count differences between `ancient-egyptian` and the rest reflect the sampling difference, not five distinct interpretations.
2. **ADDENDUM-05 §6 posture:** the required queries were declared but not executed; per-perspective answers to the six queries are not evidenced. Disclosed here for the first time; the parent pack's AC table did not claim this row explicitly, and the gap was not surfaced there.
3. **SC-SUN-4 / AC-K1-11:** stand as determined (runtime lineage divergence; the twice-determined interpretation governs). This addendum records that content-level divergence is not demonstrated and that the commission's canonical intent — §1: explaining *why different people answer that question differently* — is not satisfied at answer level.
4. **AC-SUN-6 / AC-SUN-11 (meta posture):** the parent pack §8 derivation posture answers at lineage level. It stands as recorded, but the addendum notes the model's own meta document did not answer the mandated meta-question (identical input ⇒ corpus synthesis, not meta-explanation).

## 7. Carried to the Authority (supplements the parent pack's four carried items)

- **A-1.** F-LLM-3 correction as restated in §6.1.
- **A-2.** Generation is perspective-blind and lens-blind as realised (§1–§3) — a factual restatement of the accepted bridge scope, now evidenced by capture bytes rather than inference.
- **A-3.** ADDENDUM-05 §6 query execution gap (§4).
- **A-4.** Whether perspective-conditioned generation is required for the canonical demonstration — i.e. whether the declared perspective, lens chain and declared questions must be carried into the provider prompt (and/or executed per question) — is an Authority determination. It re-opens the AC-K1-11 interpretation and the S5 disposition posture. The executor notes the remedy is architecturally clean: generic descriptor-driven prompt bindings (perspective name, lens chain, questions) preserve AC-A1-R-7 — no example-specific branches.

## 8. Historical Comparison Estate

Per Authority direction, recorded here: the original `journal-sun*` estate at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/` —

- `journal-sun.yaml` leg (six deterministic journals) and report `journal-sun-perspectives.yaml`;
- `journal-sun-replay.yaml` cross-invocation pair and report `journal-sun-replay-perspectives.yaml`;
- `journal-sun-llm.yaml` burned base with preserved `journal-sun-llm-ancient-egyptian-llm-captures/` (F-LLM-1 evidence);
- `journal-sun-llm-np8192.yaml` live leg, report `journal-sun-llm-np8192-perspectives.yaml`, and all six `journal-sun-llm-np8192-*-llm-captures/` directories —

stands **preserved unmodified as the historical comparison baseline**. Any remediation execution will use fresh base paths (write-once discipline guarantees this: recorded journal paths are never overwritten; existing capture directories refuse reuse). The effectiveness of the forthcoming fix will be evaluated by comparison against this preserved estate — with document-level per-perspective divergence, per-question executions and perspective-conforming answers as the expected deltas.

---

**COMPLETE · ACCEPTED is reserved to the Authority.**
