# UT-D5 — Lineage Interaction Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

How does Understanding Tension interact with Derived From, Understanding Lineage and Replay Lineage — and does lineage contribute to Understanding Tension, to Understanding Explanation, or to both?

## 2. Determination of record

Lineage contributes to **explanation only — never to derivation.** The derivation inputs of record remain the divergence digest (results, signals, canonical-input digests) and the recorded-opposition marker. No lineage edge ever changes a score, a band or a contributor set.

The two lineage families carry strictly separated roles:

| Lineage family | Contribution of record |
|---|---|
| `Derived From` | **Explanation/disclosure only.** Contributing understandings' Derived From references are disclosed verbatim at the CLI surface (`lineage <id>: declared Derived From: <class>/<id> (declared reference of record; resolution not asserted)`); a contributor with no declared lineage discloses `lineage <id>: none disclosed`. Resolution is never asserted and never fabricated (UTT-N2). |
| `Supersedes` | **Exclusion only.** Any understanding on a Supersedes chain — and any understanding named as a supersession target — is excluded from derivation entirely (UTT-N5; IPD-PD-10: historical truth is preserved forever and disclosed; current truth alone is served). |

## 3. Why this split

The commission's governing inputs (UT-6) require an explicit determination. The split follows the doctrine directly:

- Tension is derived from *unresolved opposing influence between current formed outcomes* — lineage is history, and history is disclosure, not influence (advisory integrity, UT-3);
- Supersession is the one lineage edge with *semantic force*: a superseded understanding is not current truth, so allowing it to compete would serve historical truth as current truth — the exact violation IPD-PD-10 forbids;
- Declared references are disclosed with the established refusal posture of record: "declared reference of record; resolution not asserted" — the disclosure never upgrades an unverified reference into a resolved one.

## 4. Lineage completeness (UTT-11)

`TestUTT11LineagePreservation` proves lineage remains complete and untouched by derivation:

- the derivation consumes the estate read-only — no lineage edge is written, rewritten or elided;
- declared lineage of contributors is disclosed verbatim, including the declared-but-dangling reference case (a fixture whose Derived From names an unadmitted record discloses the reference exactly as declared, with resolution not asserted — no fabrication, no repair);
- `upath.Retrieve` failure at disclosure time is surfaced as `retrieval failed (disclosed, never repaired)` rather than silently dropped.

## 5. Replay lineage

Replay lineage is preserved structurally: because derivation is pure over estate bytes (UT-D4), the lineage chain of the estate is part of the replay input — rehydrated estates (RH-2/RH-3) reproduce the identical tension posture including all lineage disclosures. `TestUTT12IcebergCompatibility` (cross-estate copy) carries the replay-lineage evidence.

## 6. Finding / Evidence / Determination / Implication

- **Finding**: lineage contributes to Understanding Explanation only; Supersedes drives exclusion only; no lineage edge is a derivation input.
- **Evidence**: `loadUnderstandingEstate` (superseded set built from Supersedes references targeting `ECOS-UNDERSTANDING`) and the disclosure loop in `cmd/lattice/synthesis.go` (`runSynthesisTension` lineage block); `TestUTT11LineagePreservation`, `TestUTTN5SupersededChainExcluded`, `TestUTTN2`-equivalent disclosure posture in the CLI test — all PASS.
- **Determination**: lineage interaction is complete — explanation contribution, exclusion semantics, no derivation contribution, completeness preserved.
- **Implication**: Understanding Lineage remains exactly as accepted; future lineage-driven tension candidates would require both a TDI-D6 amendment and a derivation-revision change.

## 7. Determination

The lineage interaction assessment of record: Derived From contributes to explanation/disclosure only; Supersedes drives exclusion only; lineage remains complete under derivation; dangling or missing lineage is disclosed, never fabricated.
