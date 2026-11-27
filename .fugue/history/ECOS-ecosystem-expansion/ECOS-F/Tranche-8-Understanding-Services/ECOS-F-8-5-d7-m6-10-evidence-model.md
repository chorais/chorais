# ECOS-F:8:5 — D-7 M6-10 Evidence Model

> Work unit: **ECOS-F:8:5** — Deterministic Replay (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-5-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-5-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable answers commission Q7 by consuming **DP-5-5** and
> establishing the complete evidence requirements for **M6-10**
> (Deterministic Replay and Engram Boundaries demonstrated and certified).
> It covers the **replay half** of M6-10 and interfaces to the **Engram
> half** (ECOS-F:8:6) via the DP-6 mappings — consumed, never redefined;
> B-1..B-5 are not amended here (commission §10). It constructs no
> runtime replay machinery, no evidence-collection implementation, no
> Engram construction, and no trust state; it amends no doctrine, no ADR,
> no replay obligation (R-1..R-6 consumed as ratified), and no B-1..B-5
> rule. Semantic-only specification: no serialisation format is adopted
> (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

**Q7** — "What evidence satisfies M6-10? Consume DP-5-5 and establish
certification evidence requirements" (commission §5 Q7, L184–196).
Acceptance criteria served: **AC-8-5-9** (M6-10 evidence model is
complete), and the evidence obligations embedded in AC-8-5-5/6/8.
M6-10 verbatim (:8:1 D-7 §1): "Deterministic Replay + Engram Boundaries
demonstrated and certified" — evidence work units **:8:5 + :8:6**, both
closure-critical.

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| DP-5-5 (a..e) | The five M6-10 evidence obligations mapped from the integrated substrate | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §2 DP-5-5 |
| :8:1 D-7 §1/§3/§4 | M6-2/M6-9/M6-10 evidence rows; E-5 replay+boundary certification split across :8:5/:8:6; evidence-integrity rules (replay evidence enters through admission; 159-trace corpus consumed as a pattern; no claim made by the matrix — :8:8 assembles, :8:V-01 validates) | `ECOS-F-8-1-d7-certification-mapping-matrix.md` |
| :8:0 D-7 §2/§3 | Replay evidence model pattern: canonical production digest, persisted run evidence, trace corpus, CR-9 delta record, M6-2/M6-10 cross-evidence; AP-6 caveat (demo machinery is demonstration-grade; patterns consumed, re-realised at certified grade) | `ECOS-F-8-0-d7-deterministic-replay-review.md` |
| R-5 | Round-trip byte-identity posture for persisted evidence | :8:0 D-7 §1; RESTART-BASELINE-01 §7 posture |
| INV-8-21..8-25 | The replay invariants every evidence item must witness | :8:1 D-6 I-E |
| DP-6-1..DP-6-5 | The :8:6 (Engram) mappings this model interfaces to — consumed, not redefined | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §3 |

## 3. The M6-10 evidence element set (DP-5-5-a..e realised)

| ID | Evidence element | What it must witness | Consumed trace |
|---|---|---|---|
| **E-1 Deterministic replay demonstration** | Re-execution of Understanding Event production with pinned inputs producing a **byte-identical artefact** — same content, same provenance chain structure, same identity semantics — verified by canonical-digest comparison (D-2 §8) | INV-8-22; M6-2/M6-10 continuity | DP-5-5-a |
| **E-2 Resolution-bearing trace corpus** | Trace evidence that replay paths exercise **resolution-bearing references resolved at the pinned revision (14)** through the Registry Seam — evidence-of-exercise, with no resolution outcome persisted (D-3 §7 item 3) | INV-8-20; M6-7 continuity; `seam.go` L57 | DP-5-5-b |
| **E-3 Trust-at-replay-use-point corpus** | Trace evidence that trust was **evaluated at replay-time use points**, verdicts discarded, and **zero trust state** existed across the replay run | INV-8-25/8-26/8-27; M6-8 continuity | DP-5-5-c |
| **E-4 Failure-path evidence** | Demonstrations of the typed fail-closed paths: unpinable input → typed refusal (INV-8-23); resolution miss → FF-4; Layer-B refusal → FF-10; unanswerable provenance → FF-9; mismatch → fail closed, nothing mutated (D-6 §3, §6) — all conditions-not-records | INV-8-23; D-6 | DP-5-5-d |
| **E-5 Provider-independence evidence** | Replay outcomes shown independent of which provider persistence rides on | INV-8-24; M6-9 continuity; ECOS-CON-ADM-01 §2A | DP-5-5-e |

**Completeness claim:** the five elements are jointly necessary and
sufficient for the replay half of M6-10 at this specification grade —
each traces to a DP-5-5 obligation (adopted as governing), and no
commission question (Q1..Q7) produces evidence outside them. The Engram
half is out of this model's scope (§6); M6-10 completes only when both
halves' evidence exists and is assembled.

## 4. Evidence production requirements

1. **Certified-grade re-realisation (AP-6).** The demo digest/persist
   machinery and the 159-trace corpus are **patterns**, consumed per
   :8:0 D-7 §2; the certified corpus for M6-10 is re-realised in
   :8:5/:8:8 scope at certified grade under D-CON-1 stage discipline.
   No demo machinery is claimed as certified capability (:8:0 D-7 §2
   standing caveat).
2. **Round-trip byte-identity for persisted evidence (R-5).** Persisted
   run-evidence records satisfy the estate's round-trip byte-identity
   posture; each carries the certification identity (D-2 §3.4) with an
   embedded digest.
3. **Admission for persisted evidence.** Any persisted replay-evidence
   record enters through the admission pipeline itself — no
   self-admission path (:8:0 D-7 §4; :8:1 D-7 §4).
4. **Trace-corpus sufficiency.** The corpus must cover: the
   resolution-bearing reference classes carried by the artefact (E-2);
   at least one genuine replay-time use point with evaluation and
   discard witnessed (E-3); each failure class of D-6 §3 (E-4); and the
   provider-independence posture (E-5). Sufficiency is an
   evidence-completeness judgement for :8:8 assembly; this model fixes
   the *required categories*, not a trace count.
5. **No trust content anywhere in evidence.** Evidence records contain
   no verdict, no grant, no interpretation, no acceptance decision
   (INV-8-8/8-26; DP-5-3); favourable provenance never writes a trust
   outcome into evidence (ADR-0157 D-6 posture).
6. **CR-9 delta discipline.** Any consumption-pattern divergence observed
   during evidence production is classified through CR-9, never silently
   absorbed (ECOS-CON-ADM-01 §4/§5 discipline, :8:0 D-7 §2).

## 5. M6-10 completion model

| Stage | Scope | Status per this work unit |
|---|---|---|
| Replay obligations defined and validated | :8:5 (D-1..D-6) | **Established** — specification grade |
| Replay evidence model established | :8:5 (D-7, this deliverable) | **Established** — AC-8-5-9 |
| Replay evidence produced | :8:5 demonstrations feeding :8:8 assembly | **Obligation recorded** — behavioural demonstration grade (E-1..E-5) |
| Engram boundary obligations defined | :8:6 via DP-6-1..DP-6-5 | **Out of scope here** — consumed-not-redefined |
| Evidence assembly | :8:8 Certification Evidence Assembly | **Successor obligation** (commission §11) |
| Independent validation | :8:V-01 | **Successor obligation** |
| **Certification finality** | Authority acceptance | **Expressly withheld from this work unit** — no behavioural replay certification is claimed |

M6-10 is "demonstrated in :8:5 (with :8:8)" per :8:1 D-7 §1 and DP-5-5's
opening line. This model is the evidence *requirements*; it claims no
executed run, no observed verdict, no demonstrated byte-identity (D-5
grade discipline of :8:7, consumed).

## 6. Interface to ECOS-F:8:6 (Engram half)

- M6-10's Engram half and B-1..B-5 belong to **ECOS-F:8:6**
  (commission §10 L386–403; :8:1 D-7 §3 DP-6-5). This model does not
  redefine them; it interfaces only.
- The shared seam is **INV-8-25**: replay produces no governance effect
  and never converts a replayed artefact into an Engram (DP-5-3 row 2;
  DP-6-1-d; DP-6-5 B-3). The replay half's evidence (E-3) and the
  boundary half's B-3 demonstration consume the same invariant from
  opposite sides — neither redefines it.
- Replay evidence must not be construed as Engram Boundary evidence, and
  conversely: the E-set witnesses replay invariants (I-E); B-1..B-5
  evidence witnesses boundary invariants (I-D/I-F at boundaries,
  DP-6-2..DP-6-4). The corpora are distinct obligations assembled
  separately by :8:8.
- Standing restrictions carry into :8:6 unchanged (:8:7 D-6 §4).

## 7. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-5-9 M6-10 evidence model is complete | **PASS** | §3 (E-1..E-5 = DP-5-5-a..e, jointly sufficient for the replay half); §4 (production requirements); §5 (completion model); §6 (Engram interface — nothing missing, nothing redefined) |
| C-2 DP-5-5 consumed without reinterpretation | **PASS** | §2–§3 — all five obligations applied verbatim |
| C-3 No trust state survives replay | **PASS** | §4 item 5; E-3's zero-trust-state requirement |
| C-5 Fail-closed posture maintained | **PASS** | §3 E-4; §4 item 4 (failure classes required in corpus) |

*End of D-7.*
