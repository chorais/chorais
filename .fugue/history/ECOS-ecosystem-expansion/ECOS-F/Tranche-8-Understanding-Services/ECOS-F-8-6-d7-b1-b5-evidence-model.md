# ECOS-F:8:6 — D-7 B-1 through B-5 Evidence Model

> Work unit: **ECOS-F:8:6** — Engram Boundaries (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-6-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-6-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable answers commission **Q6** by consuming **DP-6-5** and
> establishing the complete evidence requirements for the **Engram half
> of M6-10** — the B-1..B-5 evidence model. It covers the **Engram
> half** and interfaces to the **replay half** (ECOS-F:8:5 D-7, E-1..E-5)
> via the shared seam **INV-8-25** — consumed, never redefined; B-1..B-5
> are not amended here (commission §7, §10). It creates no Engram
> capability, no Engram persistence and no Engram governance mechanism;
> no evidence-collection implementation; no trust state; it amends no
> doctrine, no ADR, no D-CON register and no B-1..B-5 rule. DP-6-1..DP-6-5
> are consumed exactly as adopted (AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-8).
> Semantic-only specification: no serialisation format is adopted
> (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

**Q6** — "What evidence demonstrates compliance with B-1 through B-5?
Consume DP-6-5 and establish certification evidence requirements"
(commission §5 Q6, L162–176). Acceptance criteria served: **AC-8-6-8**
(B-1 through B-5 evidence model is complete), **S-7** (B-1..B-5 evidence
model established). M6-10 verbatim (:8:1 D-7 §1): "Deterministic Replay +
Engram Boundaries demonstrated and certified" — evidence work units
**:8:5 + :8:6**, both closure-critical; this model is the Engram half.

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| DP-6-5 | The five boundary-claim rows and the certification evidence :8:6 must produce, mapped from the integrated substrate | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §3 DP-6-5 L132–146 |
| AD-4 B-1..B-5 (ratified binding) | The ratified rule text: never constructs/stages; consumable without conferring authority; exercises no governance authority; typed references only; ambiguity routes to Authority review | `ECOS-F-8-artefact-approval-determination-authority-act.md` §4; `ECOS-F-8-0-d6-engram-boundary-review.md` §3 |
| :8:5 D-7 (accepted) | The replay-half evidence model E-1..E-5 and its interface discipline | `ECOS-F-8-5-d7-m6-10-evidence-model.md` §3, §6 |
| :8:1 D-7 §3 | E-5 claim group: "Replay + boundary certification … :8:5, :8:6"; evidence-integrity rules | `ECOS-F-8-1-d7-certification-mapping-matrix.md` §3 |
| :8:0 D-7 §2/§3 | Evidence-model pattern: persisted run evidence, corpus discipline, CR-9 delta record, AP-6 caveat | `ECOS-F-8-0-d7-deterministic-replay-review.md` |
| :8:1 D-6 I-D/I-E/I-F | The invariants the evidence must witness (INV-8-15..8-20; INV-8-25; INV-8-26..8-29) | `ECOS-F-8-1-d6-invariant-catalogue.md` |
| D-2..D-6 of this work unit | The interaction model, trust/provenance/reference reviews and violation catalogue the evidence exercises | this directory, D-2–D-6 |

## 3. The two governing texts, consumed as a union

DP-6-5's boundary-claim rows and the AD-4 ratified rule text are both
binding and both consumed **verbatim**; they assign the B-labels to
differently-scoped subjects. Per B-5/BP-5, this divergence is **not
resolved locally** — it is routed as **RC-8-6-1** to D-CON-1 CR-3
(D-9 §3; D-6 §6 CC-2). The evidence model therefore covers the **union**
of both readings: every element below states which label(s) it serves
under each text, and no element reinterprets either.

| Label | AD-4 ratified rule text (consumed verbatim) | DP-6-5 row (consumed verbatim) |
|---|---|---|
| B-1 | The artefact never constructs or stages an Engram | Artefact/Engram boundary integrity (cannot become, stage or construct an Engram) |
| B-2 | The artefact is consumable by Engram Construction without conferring authority | No governance effect at the boundary |
| B-3 | The artefact exercises no governance authority | Replay/boundary separation (no governance effect, no Engram conversion) |
| B-4 | All linkage is typed references only | Trust boundary integrity (zero propagation; Layer-A absence) |
| B-5 | Boundary ambiguity routes to Authority review | Provenance boundary integrity (read-only, extend-only, FF-9 fail-closed) |

**Union posture:** the evidence set demonstrates *construction
separation, no-governance-effect, consumable-without-conferral,
replay/boundary separation, typed-reference linkage, trust boundary
integrity, provenance boundary integrity, and ambiguity routing* —
the union of both texts' demands — and claims nothing about which
labelling governs (RC-8-6-1, routed).

## 4. The B-1..B-5 evidence element set (union realised)

| ID | Evidence element | What it must witness | Serves (AD-4 / DP-6-5) | Consumed trace |
|---|---|---|---|---|
| **EB-1 Construction separation** | Demonstration that the admitted artefact cannot become, stage or construct an Engram: no Engram fields/machinery (INV-8-15), no lifecycle machinery (INV-8-17); the hand-off into Engram Construction is a consumption event, not a lifecycle transition | AD-4 B-1; DP-6-5 B-1 | INV-8-15/8-17; DP-6-1-a, DP-6-1-d; :8:0 D-6 §3 |
| **EB-2 No governance effect** | Demonstration that no boundary crossing satisfies, replaces or alters a governance decision — no field, output or method of the record has governance effect | AD-4 B-3; DP-6-5 B-2 | INV-8-16; DP-6-1-b; M6-3 |
| **EB-3 Consumable-without-conferral** | Demonstration that Engram Construction consumes the artefact with zero authority flow: consumption, resolution success and favourable provenance confer nothing (designation ≠ grant) | AD-4 B-2 | `register.yaml` L420–425/L457–460; DP-6-4-b; D-5 RF-B1; D-2 IP-1 |
| **EB-4 Replay/boundary separation** | Demonstration that replay produces no governance effect and never converts a replayed artefact into an Engram — witnessed from the boundary side of the shared seam **INV-8-25** | DP-6-5 B-3 | INV-8-25; DP-6-1-d; DP-5-3; :8:5 D-7 §6 |
| **EB-5 Typed-reference linkage** | Demonstration that all external linkage is typed L2 (INV-8-18), with no persisted discovery expression (INV-8-19) and no persisted locator or cached resolution (INV-8-20); resolution at use through the seam at Revision 14 | AD-4 B-4; DP-6-4 | DP-6-1-c; DP-6-4-a..d; `seam.go` L54–57 |
| **EB-6 Trust boundary integrity** | Demonstration of zero trust propagation across the boundary (INV-8-28), zero trust storage on the record or any cache (INV-8-26), evaluation-only-at-use (INV-8-27), and Layer-A absence (INV-8-29) | DP-6-5 B-4 | DP-6-2-a..d; D-3 §4–§5 |
| **EB-7 Provenance boundary integrity** | Demonstration of read-only, extend-only provenance across boundaries with FF-9 fail-closed on unanswerable elements — chain untouched by any crossing | DP-6-5 B-5 | DP-6-3-a..d; D-4 §3/§5 |
| **EB-8 Ambiguity routing** | Demonstration that boundary ambiguity routes to Authority review under D-CON-1 CR-3 (B-5) and never resolves locally: the routed-concern register (RC-8-6-1) and the escalation/CR-3 conditions of D-6 §5–§6, exercised as routing with fail-closed posture held throughout | AD-4 B-5 | B-5; BP-5; D-6 §5–§6 |

**Completeness claim:** EB-1..EB-8 are jointly necessary and sufficient
for the Engram half of M6-10 at this specification grade — each traces
to a consumed obligation (DP-6-5 rows, DP-6-1..DP-6-4 conditions, or a
ratified AD-4 rule), and no commission question (Q1..Q6) produces
boundary evidence outside them. Under either labelling (RC-8-6-1), every
label's demand is witnessed by at least one element; no element depends
on the un-routed label question.

## 5. Evidence production requirements

1. **Certified-grade re-realisation (AP-6).** Any demonstration machinery
   is a **pattern**, consumed per :8:0 D-7 §2; the certified boundary
   corpus for M6-10 is re-realised in :8:6/:8:8 scope at certified grade
   under D-CON-1 stage discipline. No demonstration-grade machinery is
   claimed as certified capability.
2. **Round-trip byte-identity for persisted evidence (R-5).** Persisted
   boundary-evidence records satisfy the estate's round-trip
   byte-identity posture, carrying their certification identity with an
   embedded digest.
3. **Admission for persisted evidence.** Any persisted boundary-evidence
   record enters through the admission pipeline itself — no
   self-admission path (:8:0 D-7 §4; :8:1 D-7 §4); evidence is never its
   own authority (B-2 posture applied to the evidence estate).
4. **Corpus sufficiency categories.** The corpus must cover: admission-
   time structural invariants (EB-1, EB-5 refusal paths); at least one
   genuine consumption event with zero authority flow witnessed
   (EB-3); a replay/boundary coexistence case (EB-4); each violation
   class of D-6 §3 refused typed (BV-1..BV-12 exercises); the FF-9
   fail-closed path (EB-7); and one CR-3 routing exercise (EB-8).
   Sufficiency is an evidence-completeness judgement for :8:8 assembly;
   this model fixes the *required categories*, not a trace count.
5. **No trust content anywhere in evidence.** Evidence records contain
   no verdict, no grant, no interpretation, no acceptance decision
   (INV-8-8/8-26); favourable provenance never writes a trust outcome
   into evidence (ADR-0157 D-6 posture).
6. **Evidence is conditions, not records of authority.** Boundary
   evidence witnesses refusals, absences and separations; it never
   constitutes a governance act, an admission decision, or an Engram
   governance mechanism (B-3 posture applied to the evidence estate).
7. **CR-9 delta discipline.** Any consumption-pattern divergence observed
   during evidence production is classified through CR-9, never silently
   absorbed.

## 6. M6-10 completion model (Engram half) and interface to :8:5

| Stage | Scope | Status per this work unit |
|---|---|---|
| Engram boundary obligations defined | :8:6 via DP-6-1..DP-6-5 (D-1..D-6) | **Established** — specification grade |
| Boundary evidence model established | :8:6 (D-7, this deliverable) | **Established** — AC-8-6-8 |
| Boundary evidence produced | :8:6 demonstrations feeding :8:8 assembly | **Obligation recorded** — behavioural demonstration grade (EB-1..EB-8) |
| Replay evidence model + corpus | :8:5 (E-1..E-5) | **Consumed** — never redefined (commission §10) |
| Evidence assembly | :8:8 Certification Evidence Assembly | **Successor obligation** (commission §11) |
| Independent validation | :8:V-01 | **Successor obligation** |
| **Certification finality** | Authority acceptance | **Expressly withheld from this work unit** — no behavioural boundary certification is claimed |

**Interface discipline:** the shared seam is **INV-8-25** — replay
produces no governance effect and never converts a replayed artefact
into an Engram. The replay half's evidence (E-3, :8:5 D-7) and the
boundary half's EB-4 consume the same invariant from opposite sides;
neither redefines it. Replay evidence must not be construed as boundary
evidence, and conversely: the E-set witnesses replay invariants (I-E);
EB-1..EB-8 witness boundary invariants (I-D/I-F at boundaries). The
corpora are distinct obligations assembled separately by :8:8; M6-10
completes only when both halves exist.

## 7. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-6-8 B-1 through B-5 evidence model is complete | **PASS** | §4 (EB-1..EB-8 jointly sufficient under either labelling), §5 (production requirements), §6 (completion model + interface) |
| S-7 B-1..B-5 evidence model established | **PASS** | §4–§6 |
| C-2 DP-6-5 consumed without reinterpretation | **PASS** | §3 — both texts consumed verbatim; union covered; divergence routed (RC-8-6-1), never reinterpreted |
| C-3 Boundary doctrine remains unchanged | **PASS** | §3 table reproduces consumed texts; nothing amended |
| C-5 Fail-closed posture maintained | **PASS** | §5 items 3/5; §4 EB-7/EB-8; D-6 §5 discipline |

*End of D-7.*
