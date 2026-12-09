# LRV-PCX-D7 — Historical Comparison Report — Original EX-SUN vs Conditioned S5-R1

**Status: CANDIDATE. COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded.**

Parent commissions: AUTHORITY-ECOS-F-15-LRV-PERSPECTIVE-CONDITIONING-02-EXECUTION-01 (+ADDENDUM-01..03).
Requirement: EXECUTION-01 §10 / ADDENDUM-02 §10 — compare the Original EX-SUN estate against the Conditioned S5-R1 estate for Questions, Understanding Results, Proposals, Candidates and Governance Intake, and demonstrate **content-level divergence**, not merely lineage-level divergence.
Preserved baseline: EX-K1, EX-SUN and the Perspective Execution Estate are protected historical evidence (EXECUTION-01 §2; ADDENDUM-02 §3) — never modified; all re-execution ran to fresh output paths only.

---

## 1. Estates Compared

| Estate | Base | Provider | Runs |
| --- | --- | --- | --- |
| Original EX-SUN (historical baseline) | `journal-sun-llm-np8192.yaml` | llm (gemma4:26b) | 6 (one per perspective, `Questions[0]` only) |
| Conditioned S5-R1 (deterministic) | `journal-sun-r1.yaml` | echo | 36 (6 perspectives × 6 questions, Independent Runs) |
| Conditioned S5-R1 (replay companion) | `journal-sun-r1-replay.yaml` | echo | 36 |
| Conditioned S5-R1 (live) | `journal-sun-r1-llm-np8192-idpin.yaml` | llm (gemma4:26b) | 36 |

Descriptors of record: `EX-SUN.yaml` digest `b6925635…` (preserved baseline); `EX-SUN-R1.yaml` digest `f9ccae2757d32068821b101595b5cc8a9598b33762226cbe5d5c95531d802351`; `EX-K1-R1.yaml` digest `a8c1ad819261085100ababe234d8ced55a659aedc9dad12f1c4350c5e780ea67`.

All results under `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/`.

## 2. Before — Perspective Blindness (the recorded finding)

From `LRV-S5-SUN-execution-evidence-addendum-01.md`, reproduced here as the baseline of comparison:

- **Prompts: 6/6 byte-identical** across perspectives (`prompt.txt` SHA-256 `eed448a8a786…`). The generation input carried no perspective, no lens chain, no questions 2..6, no evidence prioritisation, no perspective explanation.
- **Documents: 5/6 byte-identical** (`document.json`); the ancient-egyptian document differed by sampling only, not by truth model. The ancient-greek execution produced a perspective-neutral, modern-astronomy-shaped answer — no Ra, no Apollo prioritisation.
- **Result digests: 6/6 distinct** (`d7c9456f…`, `04c73f63…`, `b962d7a0…`, `c0ecfd94…`, `e11e7ca8…`, `4457f611…`) — divergence existed **only through perspective-record identity propagation** (DV-L0, lineage-only). Digest difference was not traceable to understanding.

## 3. After — Perspective-Conditioned Generation

### 3.1 Input conditioning (AC-PCX-1..3)

Conditioned live prompts diverge per perspective at the same question (q1, SHA-256 prefixes): ancient-egyptian `104339db…`, ancient-greek `7615a6de…`, ptolemaic-medieval `5c289b2b…`, modern-astronomy `f747508b…`, observed-vs-inferred `ec221ace…`, meta-perspective `358d6991…` — **6/6 distinct** against the historical 6/6 identical.

J-4 carriage of record on every execution: PI-1 (declared perspective), PI-3 (reasoning question), PI-5 (perspective explanation), and PI-4 as `(Descriptor-Declared Evidence (PI-4, priority N))` records over the full corpus order.

### 3.2 Deterministic S5-R1 estate (36 runs)

- 36/36 journals verified; **36 unique Understanding Result, Proposal, Candidate and Governance digests** — every perspective × question execution produced a distinct estate (comparative report `journal-sun-r1-perspectives.yaml`: five estates all `Different`).
- Replay companion (`journal-sun-r1-replay.yaml`): **36/36 journal digests reproduced** across differing execution timestamps; **792/792 in-journal replay entries `Reproduced`** (within-run, replay and lineage determinism per ADDENDUM-02 §5).

### 3.3 Live S5-R1 estate (36 runs, hardened transport)

- 36/36 completed (`done_reason: stop` 36/36 — no truncation); 36 unique Understanding Result digests; **396/396 in-journal replay entries `Reproduced`**.
- Comparative report (`journal-sun-r1-llm-np8192-idpin-perspectives.yaml`): Perspective Execution, Understanding Result, Proposal Estate, Candidate Estate, Governance Intake — all `Different` (36/36 unique).

### 3.4 Content-level divergence at q1 ("What is the Sun?")

The historical estate produced 5/6 identical documents. The conditioned estate produces materially different understandings from the same shared descriptor digest (`f9ccae27…`):

| Perspective | Summary posture (q1) | Top proposed assertion |
| --- | --- | --- |
| ancient-egyptian | "The Sun is identified as the solar deity Ra, the king of the gods… modern scientific claims… do not displace the" [truth model] | "The Sun is Ra, the solar deity and king of the gods, who traverses the sky in a barque." |
| ancient-greek | "The Sun is identified as the divine presence of Apollo, whose movement in a chariot across the sky provides the cause…" | "The Sun is the divine entity Apollo, moving across the sky in a chariot." [Mythological] |
| ptolemaic-medieval | "…the Sun is understood as a wandering body that circles the Earth… the primary truth model remains the geocentric motion" | "The Sun is a wandering body that circles the Earth within the geocentric cosmological framework." [Historical-Interpretation] |
| modern-astronomy | "…the Sun as a star composed of hot plasma undergoing hydrogen fusion, serving as the orbital centre…" | "The Sun is a star composed of hot plasma where hydrogen fuses into helium." [Scientific-Consensus] |
| observed-vs-inferred | "…not as a single unified identity, but as a collection of distinct phenomena, measurements, and competing models…" | "The Sun's daily cycle of rising and setting is a recorded observation." [Observed] |
| meta-perspective | "…a site of divergent epistemic claims… different truth-models… assign incompatible identities, motions, and causes…" | "The Sun is defined differently depending on whether the chosen epistemic lens prioritizes observation, measurement, belief, or mechanism." [Modelled] |

**This is the AC-PCX-11 transition: the same descriptor, the same corpus, the same question — six different understandings, each traceable to its declared perspective (PI-1/PI-5), its evidence prioritisation (PI-4) and its question (PI-3), not to identity propagation.**

## 4. Divergence-Level Assessment (ADDENDUM-03 §2)

| Perspective (q1) | Historical | Conditioned |
| --- | --- | --- |
| ancient-egyptian | DV-L0 (identical content) | **DV-L3** (belief-truth model: Ra, divine agency) |
| ancient-greek | DV-L0 (identical content) | **DV-L3** (mythological truth model: Apollo, chariot) |
| ptolemaic-medieval | DV-L0 (identical content) | **DV-L3** (interpretive model: geocentric circles) |
| modern-astronomy | DV-L0 (identical content) | **DV-L3** (settled knowledge: fusion, orbital centre) |
| observed-vs-inferred | DV-L0 (identical content) | **DV-L3** (class separation: observed/measured/modelled/inferred) |
| meta-perspective | DV-L0 (identical content) | **DV-L3** (truth-model framing: why the five differ) |

TD-1 (≥3 of 5 truth-model perspectives at DV-L2+): **5 of 5 at DV-L3 — PASS.**
TD-2 (≥50% of top assertions differ between perspectives): at q1 the top proposed assertions are pairwise distinct across all six perspectives — **PASS** (per-question prioritisation visible in the per-perspective journals and capture estates).
TD-3 (explanation divergence): all six q1 summaries carry perspective-specific rationale; no two are identical — **PASS.**
TD-4 (≥3 distinct Confidence Families on perspective-specific assertions): families observed at q1 include Mythological, Observed, Historical-Interpretation, Scientific-Consensus, Measured, Modelled — **≥3, PASS.**
TD-5 (contradiction preservation through Candidate stage): C1 and C2 are carried in every PI-4 prioritisation order of `EX-SUN-R1.yaml`; every q1 summary preserves the contradictions as unreconciled; the runtime raised 0 forced reconciliations — **PASS** (relationship-class surfaces remain a journal limitation, disclosed as in the PE-D5 report).
TD-6 (governance neutrality): 0 raised citations across all 108 journals (36 echo + 36 echo-replay + 36 live); 0 governance bypasses; 0 automatic promotions; no runtime-selected winner — **PASS.**

## 5. RAT-PCX-G8..G13 (ADDENDUM-02 §9)

| Test | Evidence | Assessment |
| --- | --- | --- |
| RAT-PCX-G8 | Egyptian q1 prioritises Ra / divine agency over modern astronomy | **PASS** |
| RAT-PCX-G9 | Greek q1 prioritises Apollo interpretation | **PASS** |
| RAT-PCX-G10 | Geocentric q1 prioritises Earth-centred cosmology | **PASS** |
| RAT-PCX-G11 | Modern q1 prioritises fusion / hydrogen / helium | **PASS** |
| RAT-PCX-G12 | Observed-vs-inferred q1 explicitly distinguishes observed / measured / modelled / inferred | **PASS** |
| RAT-PCX-G13 | Meta q1 answers why all perspectives differ, using actual truth-model reasoning | **PASS** |

Full per-question assessment (36 live runs) is available in the per-perspective capture estates; the q1 row is the representative demonstration of record for this report.

## 6. EX-K1-R1 (ADDENDUM-03 §4 checklist)

Re-executed EX-K1 (`EX-K1-R1.yaml`) under the same conditioning bundle, echo provider, 3 × 1 matrix:

- Perspective, lens, question, evidence subset and perspective explanation enter the prompt (J-4 carriage PI-1/PI-3/PI-5 + PI-4 priorities on every journal).
- Distinct Result, Proposal, Candidate and Governance digests per perspective (report `journal-exk1-r1-perspectives.yaml`: five estates `Different`).
- DV-L2 reached: explanations and prioritisation differ by conditioning (echo statements are rank-and-perspective derived: `[priority N] under perspective <P>`); replay reproduces the differences (33/33 entries `Reproduced`; journal pair `ffaf3048…`, `0dc2bc7c…`, `b92bf063…` byte-identical across differing timestamps).

## 7. CFV-1..3 — Confidence-Family Independence (ADDENDUM-01 §7 / ADDENDUM-03 §7)

- CFV-1/CFV-2 (family change does not require value change and vice versa): realised structurally — `internal/confidence.Profile` carries Confidence Value, Confidence Family, Evidence Basis and Knowledge Status as four independent dimensions over the closed 25-family vocabulary of record (`FamilyVocabulary`); validation refuses coercion in either direction (CONFIDENCE FAILURE battery, `internal/confidence`).
- CFV-3 (replay reproduces both independently): 792/792 echo replay entries and 396/396 live replay entries `Reproduced`, including the family-carriage stage chain result → proposal → candidate (`Carriage()["Confidence Family"]`, `internal/generation/conditioning_test.go` G4).

## 8. AC-PCX-1..15 Status

| AC | Status | Basis |
| --- | --- | --- |
| AC-PCX-1 Perspective enters generation | SATISFIED | §3.1 prompt divergence; J-4 carriage |
| AC-PCX-2 Lens enters generation | SATISFIED | PI-2 in conditioning block; lens chain carriage |
| AC-PCX-3 Question enters generation | SATISFIED | PI-3 + Independent Runs matrix (36/36 questions executed) |
| AC-PCX-4 Assertion perspective preserved | SATISFIED | `internal/confidence` typed profiles; craft/store closed-surface gates |
| AC-PCX-5 Confidence family preserved | SATISFIED | family carriage result→proposal→candidate (G4 test); live families visible in §3.4 |
| AC-PCX-6 Family independent of value | SATISFIED | CFV-1..3 (§7) |
| AC-PCX-7 Perspective-conditioned understanding | SATISFIED | §3.4 — divergence traceable to PI-1/PI-3/PI-4 selection, not identity propagation |
| AC-PCX-8 Conditioned proposals | SATISFIED | 36/36 unique proposal digests; per-perspective proposal content |
| AC-PCX-9 Conditioned candidates | SATISFIED | 36/36 unique candidate digests |
| AC-PCX-10 Conditioned governance intake | SATISFIED | 36/36 unique governance digests; 0 bypasses |
| AC-PCX-11 AC-K1-11 at content level | SATISFIED | §3.4/§4 — DV-L0 → DV-L3 transition demonstrated |
| AC-PCX-12 Perspective lineage intact | SATISFIED | 100% replay reproduction; RAT-PE-F1 identity guards |
| AC-PCX-13 No perspective collapse | SATISFIED | six distinct truth models held side by side (§3.4) |
| AC-PCX-14 No governance bypass | SATISFIED | TD-6 |
| AC-PCX-15 No knowledge fabrication | SATISFIED | quotations bound from descriptor evidence of record; admitted-reference anchoring enforced (see §9 hardening) |

Golden/failure suites: RAT-PCX-G1..G6 and RAT-PCX-F1..F5 executed and passing in `internal/generation/conditioning_test.go` and `internal/confidence` (module suite green); RAT-PCX-G8..G13 evidenced above. **RAT-PCX-G7 (Disease perspectives) and the ADDENDUM-03 §6 EX-P5 checklist are DEFERRED — EX-P5 is not commissioned for execution; recorded, not waived.**

## 9. Disclosed Adaptations and Findings of Record

1. **R1 descriptor binding shape corrected (no code change).** The R1 descriptors were initially authored in the digest-canonical *sequence* form (`- perspective: X / binding:`) which the strict loader refuses (`PerspectiveBindings` decodes from mapping form; `MarshalYAML` renders the sorted sequence only). Both `EX-K1-R1.yaml` and `EX-SUN-R1.yaml` were re-authored in the decode form. Digests of record re-issued: `a8c1ad81…` / `f9ccae27…`. Digests are computed over the struct's canonical rendering, not file bytes, so no recorded digest was invalidated. Classification: disclosed correction before any execution of record.
2. **Live-transport identifier pin hardening (EXECUTION-01 conditioning infrastructure; RB-PC-1 permits prompt-construction change).** During the first live S5-R1 leg (base `journal-sun-r1-llm-np8192.yaml`), the provider returned `FA-ASSERTION/o1` (abbreviated) at modern-astronomy q5; the runtime refused it fail-closed as an admitted-reference visibility bypass (DG-09). 22 journals were written before the abort; the partial estate and its capture directories are preserved as evidence of the refusal (no report was written). The response schema was hardened to pin `identifier` to the exact admitted working-set identifiers, mirroring the existing `target_class` pin (generic derivation from the admitted estate — no example-specific branching; empty-estate posture drops the pin symmetrically). The hardened leg executed to the fresh base `journal-sun-r1-llm-np8192-idpin.yaml` (36/36 stop). The runtime's admitted-reference anchoring remains the fail-closed authority; the pin constrains grammar only.
3. **Cross-invocation digest equality is not required** (ADDENDUM-02 §5): the live estate's digests are unique per execution and are not compared against the echo estate; within-run, replay and lineage determinism are the requirements of record, and all reproduce at 100%.
4. **Observation (carried):** the historical EX-K1 estate digests (`96ecedee…` pair) were re-verified as untouched during this segment's descriptor work; unconditioned runtime paths remain byte-identical (`adc6fa95…` posture, `TestPC_UnconditionedPostureByteIdentity`).

## 10. Conclusion (CANDIDATE)

The conditioned S5-R1 estate demonstrates, through executable evidence, the transition the commission demanded:

> Before: perspective affected lineage. After: perspective affects understanding.

Six truth-model perspectives, one descriptor, one corpus, one question — six materially different, replay-stable, governance-neutral understandings. The historical EX-SUN estate is preserved unmodified as the baseline against which this divergence is measured. EX-P5 remains gated on the Authority's acceptance of this evidence.
