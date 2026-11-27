# ECOS-F:8:6 — D-5 Registry Reference Interaction Review

> Work unit: **ECOS-F:8:6** — Engram Boundaries (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-6-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-6-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable answers commission **Q5** (Registry references × the Engram
> Boundary) by consuming **DP-6-4** and determining authorised, boundary-
> preserving and prohibited reference forms. It creates no Engram
> capability, no Engram persistence and no Engram governance mechanism;
> it does not redefine Understanding, replay, trust, provenance or
> Registry Seam behaviour; it introduces no authority-granting semantics;
> it amends no ADR, no D-CON register and no B-1..B-5 rule (commission
> §7). DP-6-4 is consumed exactly as adopted (AUTHORITY-ECOS-F-8-7-REVIEW-01
> AD-8) — cited, never reinterpreted. Replay concerns are settled by
> AUTHORITY-ECOS-F-8-5-REVIEW-01 and consumed, never governed (commission
> §10). Semantic-only specification: no serialisation format is adopted
> (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

**Q5** — "How do Registry references interact with the Engram Boundary?
Consume DP-6-4 and determine: authorised reference forms,
boundary-preserving reference forms, prohibited reference forms"
(commission §5 Q5, L148–161). Acceptance criteria served: **AC-8-6-6**
(boundary-preserving registry-reference interaction is demonstrated),
**S-5** (registry-reference interaction model established). Common
criteria served: C-2 (DP-6-4 consumed), C-4 (no authority-granting
semantics), C-5 (no new Engram capability).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| DP-6-4 (a..d) | Every boundary-crossing registry reference is a deterministic-in-intent designation resolved **at use through the Registry Seam under Revision 14** — never a persisted locator, never a cached resolution; designation ≠ grant at every boundary; FF-4 is the only resolution class reachable at boundary-side use points, grammar refusals stay E-classified; no boundary machinery may introduce remote consultation, federation runtime or cross-domain resolution | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §3 DP-6-4 L123–130 |
| R-C6 (:8:1 D-2) | Registry references are **outbound declarative linkage with zero authority**: they name, they do not empower; zero-or-one, deterministic-in-intent | `ECOS-F-8-1-d2-typed-reference-model.md` §2 L104–113 |
| :8:1 D-6 I-D | INV-8-18 (typed L2 linkage, no embedded copy), INV-8-19 (no persisted discovery expression), INV-8-20 (no persisted locator or cached resolution state) | `ECOS-F-8-1-d6-invariant-catalogue.md` L57–66 |
| :8:1 D-5 | Registry Seam resolution specification: RG-1 exactness, pinned revision, refusal semantics | `ECOS-F-8-1-d5-registry-seam-resolution-specification.md` |
| Lattice (`register.yaml`) | Designation rule ("references authority and never confers it"); `failure_classes: [FF-4]`; seam bounds (no remote consultation; authority scope never widens; no silent fallback) | `/Users/calum.shaw-mackay/dev/lattice/contracts/register.yaml` L420–425, L441–451, L452–468 (Revision 14) |
| Lattice (`seam.go`) | `RegisterRevision = 14`; closed three-mode partition; closed typed-failure set with no ambiguity kind; FF-4 only reachable class; outcomes are "conditions, never records"; construction refuses non-14 revision | `/Users/calum.shaw-mackay/dev/lattice/internal/registryseam/seam.go` L54–57, L73–84, L89–106, L108–113, L139–143, L186–193 |
| ADR-0152 | Locator classification; designation ≠ grant | consumed via lattice register; cited by file, doctrine untouched |

## 3. Authorised reference forms (determined)

| ID | Form | Boundary-preserving basis | Consumed trace |
|---|---|---|---|
| **RF-A1** | **Class designation** — a designation naming exactly one register-declared class identity (no scheme component), resolved at use through the seam | Exactness under RG-1; the closed mode partition guarantees the designation is never contested between paths | `seam.go` L73–84; DP-6-4-a |
| **RF-A2** | **Knowledge-scheme designation** — `<scheme>://**` or `<scheme>://*` form naming a register-declared scheme, resolved at use under RG-1 | Same closed partition; reserved registry modes never alias knowledge schemes, so no ambiguity exists | `seam.go` L73–84; `register.yaml` L473–478 |
| **RF-A3** | **Registry-mode designation** — a reserved registry mode naming its declared authority, resolved at use by consulting the pinned register | Consultation, never copy (ADR-0153 P-1/P-9 posture); only the locally realised authority is consultable; everything else fails FF-4 typed | `register.yaml` L426–440; `seam.go` L59–64 |
| **RF-A4** | **Replay-path re-resolution** — a replay run re-resolves the artefact's reference set at the pinned revision, byte-identical reference set (INV-8-22), no persisted outcome | Replay consumes the same authorised forms; resolution is deterministic under RG-1 exactness, so replayed resolution is well-defined | :8:5 D-3 §3–§6; DP-6-4-a; INV-8-22 |

All authorised forms share one property: **resolution occurs at use,
through the seam, at the pinned revision** — the boundary inherits the
seam's contract unchanged (DP-6-4-a).

## 4. Boundary-preserving reference forms (determined)

| ID | Property | Determination | Consumed trace |
|---|---|---|---|
| **RF-B1** | **Designation ≠ grant at the boundary** | A reference crossing the Engram Boundary references authority and never confers it; no consumption, resolution or outcome creates, extends or transfers authority on either side | `register.yaml` L420–425, L457–460; DP-6-4-b; C-4 |
| **RF-B2** | **Outcomes are conditions, never records** | A boundary-side resolution produces an evaluation-time condition; nothing is persisted, emitted or granted by the seam at the crossing | `seam.go` L139–143; DP-6-4-a; INV-8-20 |
| **RF-B3** | **FF-4-only resolution failure surface** | Resolution failure at a boundary-side use point is FF-4, typed, loud, fail-closed; grammar-level structural failures keep their E-classification unchanged (earliest-applicable-layer precedence) | `register.yaml` L441–451; `seam.go` L108–113; DP-6-4-c |
| **RF-B4** | **No silent fallback, no scope widening** | The seam never re-resolves to a different identity, never synthesises an outcome, and never grants authority, capability or trust; a boundary crossing adds no second resolution pathway | `register.yaml` L452–468; `seam.go` L89–106 (no ambiguity kind); DP-6-4-d |

## 5. Prohibited reference forms (determined)

| ID | Form | Prohibiting rule | Failure realisation |
|---|---|---|---|
| **RF-X1** | **Persisted locator (L3)** — any boundary-crossing construct carrying a persisted pointer instead of a typed designation | DP-6-4-a; INV-8-20 | Typed structural invariant failure; inadmissible (D-6 BV-6) |
| **RF-X2** | **Persisted discovery expression** — wildcard/filter/expansion forms persisted across the boundary | INV-8-19; DP-6-4-a | Typed structural invariant failure; such forms never resolve under exactness (`register.yaml` L420–425) |
| **RF-X3** | **Cached resolution state** — a persisted seam outcome, resolution memo or second resolution pathway attached to the crossing | INV-8-20; `seam.go` L139–143; DP-6-4-a/c | Typed invariant failure; FF-4-only resolution posture violated → typed refusal (D-6 BV-7) |
| **RF-X4** | **Embedded copy** — the referenced record's content copied into the boundary-crossing construct | INV-8-18; B-4 | Typed structural invariant failure (D-6 BV-6) |
| **RF-X5** | **Remote consultation / federation / cross-domain resolution** introduced by any boundary machinery | DP-6-4-d; `register.yaml` L452–456 bounds | Outside the seam's declared bounds — typed refusal; proposal routes under D-CON-1 CR-3 |
| **RF-X6** | **Authority-conferring reference semantics** — any form in which reference presence, resolution success or resolved-class fields are treated as granting authority, capability or trust | `register.yaml` L457–460; DP-6-4-b; B-2; C-4 | No authority flow exists on any lawful path; an attempt is a governance-authority violation (D-6 BV-2/BV-3 class) with CR-3 escalation |

## 6. Lattice verification at the certified baseline

The lattice estate was read (read-only) and verified clean at certified
commit `68f3ae61f70977a72ae80aa5e1a515fb2a293db3` (Revision 14). Every
line citation in this deliverable was verified against that state:

| Claim | Verified locator |
|---|---|
| Pinned revision is 14; construction refuses any other revision | `seam.go` L54–57; L186–193 |
| Closed three-mode resolution partition, mutually exclusive | `seam.go` L73–84 |
| Closed typed-failure set; no ambiguity kind (structurally eliminated) | `seam.go` L89–106 |
| FF-4 the only resolution class reachable; FF-3 unreachable at runtime | `seam.go` L108–113 |
| Outcomes are conditions, never records; seam persists nothing, grants nothing | `seam.go` L139–143 |
| Designation rule: exactness; "references authority and never confers it" | `register.yaml` L420–425 |
| `failure_classes: [FF-4]`; E-classification of grammar failures preserved | `register.yaml` L441–451 |
| Bounds: local machinery only; authority scope never widens; register pinning; no silent fallback | `register.yaml` L452–468 |

## 7. Worked boundary reference scenarios

| # | Scenario | Determination |
|---|---|---|
| BR-1 | Engram Construction (a boundary-side consumer) resolves an artefact reference at its use point through the seam | RF-A1/RF-B1: exact RG-1 resolution at Revision 14; designation names, never grants; outcome is an evaluation-time condition (RF-B2) |
| BR-2 | A boundary-side construct persists the resolved class ID as a locator for later re-use | **RF-X1/RF-X3**: persisted locator/cached resolution barred (INV-8-20); typed failure; re-resolution at the next use point is the only lawful path |
| BR-3 | A designation names a registry authority with no local realisation | RF-B3: FF-4, typed, loud, fail-closed (`register.yaml` L434–440; `seam.go` L97–100); never silent acceptance |
| BR-4 | A boundary proposal adds a federated resolver "to help Engram-side consumers" | **RF-X5/RF-X6**: outside the seam's declared bounds (`register.yaml` L452–456); typed refusal; the proposal routes under D-CON-1 CR-3 (B-5), never resolved locally |
| BR-5 | A replay run re-resolves the artefact's reference set at the pinned revision | RF-A4: byte-identical reference set; identical resolution conditions; no Engram-side effect (INV-8-25; :8:5 D-3) |

## 8. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-6-6 Boundary-preserving registry-reference interaction is demonstrated | **PASS** (specification grade; behavioural witnesses are :8:8/:8:V-01 obligations, D-7 EB-4) | §3 (RF-A1..A4), §4 (RF-B1..B4), §7 (worked scenarios) |
| S-5 Registry-reference interaction model established | **PASS** | §3–§7 |
| C-2 DP-6-4 consumed without reinterpretation | **PASS** | §2–§5 — conditions a..d applied verbatim |
| C-4 No authority-granting semantics introduced | **PASS** | §4 RF-B1; §5 RF-X6 (designation ≠ grant at every boundary) |
| C-5 No new Engram capability introduced | **PASS** | No construction, staging or governance machinery arises from any reference form |

*End of D-5.*
