# ECOS-F:8:5 — D-2 Replay Identity and Equivalence Model

> Work unit: **ECOS-F:8:5** — Deterministic Replay (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-5-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-5-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable answers commission Q1 (replay identity: artefact,
> provenance, reference, certification) and Q2 (replay equivalence: byte
> identity, semantic identity, acceptable variance, unacceptable
> variance). It constructs no runtime replay machinery and no
> implementation, amends no doctrine, no ADR, no D-CON register, no
> replay obligation, and no B-1..B-5 rule; it persists no trust verdict
> and introduces no trust state or propagation (commission §7). DP-5-1..
> DP-5-5 are consumed as governing dependencies without reinterpretation.
> Semantic-only specification: no serialisation format is adopted, so
> equivalence is defined semantically over canonical digests and identity
> semantics (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Commission questions answered

**Q1** — "What constitutes replay identity?" (commission §5 Q1,
L117–127: artefact identity, provenance identity, reference identity,
certification identity). **Q2** — "What constitutes replay equivalence?"
(commission §5 Q2, L129–136: byte identity requirements, semantic
identity requirements, acceptable variance, unacceptable variance).
Acceptance criteria served: **AC-8-5-1** (identity model formally
defined), **AC-8-5-2** (equivalence model formally defined), and the
mismatch half of **AC-8-5-8** (unacceptable variance disposition).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| RP-1..RP-3 | Replay reproduces the artefact, the provenance, the references | Commission §4 L88–104 |
| R-1/R-5 | Same pinned inputs → same artefact (same content, same provenance chain structure, same identity semantics); round-trip byte-identity for persisted evidence | :8:0 D-7 §1; INV-8-22 |
| DP-5-3 (determinism boundary) | "Replay determinism (INV-8-22 byte-identity) covers the artefact, its provenance chain structure and identity semantics. Layer-B *verdicts* are not artefact content and are not part of the byte-identity surface; Layer-B *evaluability* (complete answerable provenance) is" | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §2 DP-5-3 row 4 |
| ADR-0151 (via :8:1 D-6 I-A) | Identity = `{namespace, name, version}`; version change = new identity; identity never rewritten | INV-8-1..8-6 |
| INV-8-20 | All persisted references are deterministic in intent (0..1); no persisted locator (L3) | :8:1 D-6 I-D |
| PR-6 (Integrity Context) | Canonical production digest + canonical input digests — the change-detectability requirement | :8:1 D-3 §1 (PR-6 row) |
| DP-5-2-a | PR-3/PR-4 fully pinned; "every replay-required input is carried as provenance (PR-3/PR-4) or canonical digest; no unpinned ambient input exists" — INV-8-21 | DP matrix §2 DP-5-2 |

## 3. Replay identity (Q1)

Four identities constitute replay identity. Each is a consumed identity,
never a new one.

### 3.1 Artefact identity

The replayed artefact's identity is the admitted identity
`ecos/understanding/<name>@<version>` (INV-8-1..8-3): the same tuple,
never rewritten (INV-8-6). A replay produces the *same identity* — a
replay never mints a new version, never rewrites the declared tuple, and
never creates a second admitted identity (the only persistable output of
a replay run is its evidence record, which enters through admission
itself: :8:0 D-7 §4).

### 3.2 Provenance identity

Provenance identity is **chain-structure identity**: the replay-produced
chain must have the same PR-1..PR-6 element structure, the same lineage
classes (R-C2 production→admission→identity; R-C3 evidence; R-C5
digests) and the same append-only shape as the original chain
(INV-8-22 "same provenance chain structure"). Provenance identity is
*structural*, not bytewise over chain element prose: the consumed law
fixes structure (INV-8-22) and integrity (PR-6 digests) without adopting
a serialisation format (RC-3).

### 3.3 Reference identity

Reference identity is the **set of deterministic, deterministic-in-intent
designations** carried by the artefact (INV-8-20; INV-8-18 typed L2
references, no embedded copies). Replay must reproduce exactly that
reference set — same designations, same deterministic intent, no locator,
no discovery expression (INV-8-19). Each reference is then re-resolved
at replay-time use points; the *resolution outcomes* are conditions and
are not part of reference identity (DP-5-1-b; `seam.go` L139–143).

### 3.4 Certification identity

Certification identity is the identity of the **replay evidence itself**:
the (canonical production digest, canonical input digests, run-evidence
digest) triple carried in PR-6 Integrity Context and in the persisted
replay run evidence (:8:0 D-7 §2). Certification identity must satisfy
round-trip byte-identity for persisted evidence (R-5;
RESTART-BASELINE-01 §7 posture, consumed via :8:0 D-7). It is this
identity that :8:8 assembles and :8:V-01 validates (D-7 §5; D-8 §2).

## 4. The byte-identity surface (Q2 — byte identity requirements)

Per INV-8-22 and DP-5-3, the byte-identity surface of replay is exactly:

| Surface | Included | Basis |
|---|---|---|
| Artefact content | **Yes** | RP-1; INV-8-22 |
| Provenance chain structure | **Yes** | RP-2; INV-8-22 |
| Identity semantics (tuple, version, lineage linkage) | **Yes** | RP-1; INV-8-22 |
| Reference set (deterministic designations) | **Yes** | RP-3; INV-8-20 |
| **Trust verdicts** | **No** | RP-6; DP-5-3 determinism boundary — verdicts are conditions-not-records, discarded at each use point; there is nothing to reproduce |
| **Trust evaluability inputs** | **Yes** (as provenance carriage) | DP-5-3: "Layer-B *evaluability* (complete answerable provenance) is" on the surface; DP-5-2-c |

Byte identity is verified by comparison against the original
production's persisted record via canonical digests (PR-6), not by
re-serialisation — no format is adopted (RC-3).

## 5. Semantic identity requirements (Q2)

Where byte comparison is over digests and structure, semantic identity
requires that the replayed artefact **mean** the same thing under the
consumed identity law: same identity tuple semantics (INV-8-1..8-3),
same five semantic blocks and absence guarantees (:8:1 D-1), same
reference classes and deterministic intent, same carriage-floor
answerability. Semantic identity is the level at which equivalence is
*defined*; byte identity (via canonical digests) is the level at which it
is *verified* for the digest-carrying surfaces. Neither level introduces
a serialisation format; equivalence is checkable against the record-class
structure and PR-6 digests alone.

## 6. Acceptable variance (Q2)

Variance is acceptable **only** where it cannot reach the byte-identity
surface or any invariant:

| Variance candidate | Disposition | Basis |
|---|---|---|
| Time/location of the replay run | Acceptable — outside identity | No replay-required input is a wall-clock or locality fact (INV-8-21: every replay-required input is pinned carriage) |
| Persistence substrate / provider riding persistence | Acceptable — outcomes must not depend on it | R-3; INV-8-24; M6-9; ECOS-CON-ADM-01 §2A |
| Which trace demonstrations constitute the corpus | Acceptable — evidence-sufficiency concern, not determinism | DP-5-5-b; D-7 §4 |
| Non-deterministic *trust verdict content* across runs | **Not a variance at all** — verdicts are not on the byte-identity surface and are never compared, cached or recorded | RP-6; DP-5-3; INV-8-27 |

Any execution phenomenon that *would* affect an identity-bearing surface
must itself be pinned; if it cannot be pinned, replay refuses
(D-6 FM-1). "Acceptable variance" therefore never licenses an unpinned
input — it only names phenomena provably outside the surface.

## 7. Unacceptable variance (Q2)

Any of the following is a **replay mismatch** (D-6 FM-2) and fails
closed (AC-8-5-8):

1. Any digest divergence on an identity-bearing surface (artefact
   content, provenance chain structure, identity semantics, reference
   set) — INV-8-22 violated.
2. A replay-produced artefact differing in any field of the record-class
   structure from the original — including any field that appeared,
   disappeared or changed value.
3. A provenance chain whose element structure differs (element added,
   removed, reordered, reclassified).
4. A reference set that differs in membership, designation or
   deterministic intent.
5. Any attempt to reconcile 1–4 by mutation — rewriting the original
   record, its chain, or the register baseline ("repair-by-replay") —
   which is itself a typed failure (CR-5; DP-5-4-e).

Mismatch never downgrades to warning, never retries with substituted
inputs, never persists a divergent artefact. The replay run's only
permissible outputs are: byte-identical reproduction (evidence produced)
or a typed fail-closed refusal/mismatch condition (D-6).

## 8. Comparison semantics

Comparison is **digest-based and structure-based**, consumed from the
estate's round-trip byte-identity posture (R-5): the original record's
PR-6 canonical production digest and canonical input digests are the
comparison anchors; the replay run recomputes the same digests from its
re-execution. Comparison is read-only over both records. The comparison
act itself produces the certification identity (§3.4) and the M6-10
evidence obligations (D-7). No comparison is performed over trust
verdicts — there are none to compare (§4; RP-6).

## 9. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-5-1 Replay identity model formally defined | **PASS** | §3 (four identities, each consumed-not-invented) |
| AC-8-5-2 Replay equivalence model formally defined | **PASS** | §4–§8 (byte surface, semantic level, variance tables, comparison semantics) |
| AC-8-5-8 (mismatch half) | **PASS** | §7 — mismatch fails closed, typed, no repair |
| C-2 DP-5-1..DP-5-5 consumed without reinterpretation | **PASS** | §2, §4 — DP-5-2/DP-5-3 consumed verbatim |
| C-3 No trust state survives replay | **PASS** | §4 (verdicts off the surface), §8 (no comparison, no recording) |

*End of D-2.*
