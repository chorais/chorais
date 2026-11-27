# ECOS-F:8:7 — D-1 Registry Seam Consumption Specification

> Work unit: **ECOS-F:8:7** — Registry Seam Resolution & Trust Consumption.
> Commission: **AUTHORITY-ECOS-F-8-7-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-7-commission-authority-act.md`). Date: 2026-11-27.
>
> **INTEGRATION RECORD — SPECIFICATION ONLY.** This deliverable integrates
> the accepted Consumption Wave (:8:2/:8:3/:8:4) with the Registry Seam
> resolution model. It implements no code, creates no discovery, execution,
> Engram or replay runtime or capability, persists no trust state, amends
> no doctrine, alters no ADR-0152 or ADR-0157 semantics, and alters no
> replay obligation or Engram Boundary rule (commission §6). Resolution
> semantics are consumed exactly as realised in the certified Registry
> Architecture estate (D-REAL-LAT-13; `lattice/internal/registryseam/seam.go`;
> `lattice/contracts/register.yaml`) — consumed, never redefined.
> Semantic-only specification: no serialisation format is adopted
> (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

**Q1** — "How does an Understanding Artefact resolve through the Registry
Seam?" (commission §4, L101–103). Sub-questions from commission §5 D-1
(L137–146): resolution path, failure classes, ambiguity handling,
exactness guarantees. Acceptance criteria served: **AC-8-7-1..AC-8-7-4**
(commission §7, L259–273).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 | Revision 14 is the governing consumed baseline; RC-1 CLOSED | `ECOS-F/AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01.md` |
| ADR-0152 D-H | Locator Failure Model: identity/lookup-stage failures classify FF-4; Resolution Ambiguity → FF-4 fail closed; visibility precedes resolution (FF-1), discovery upstream (FF-2); FF-5/6/9/10 downstream | `docs/adr/ADR-0152-registry-addressability-model.md` D-H L510–555 |
| ADR-0152 D-C/D-I | A designation is a name: it references authority and never confers it; no persisted locator | same, D-C/D-I (consumed via :8:1 D-6 INV-8-20) |
| `register.yaml` `registry_seam` | Machinery-level Registry Seam declaration: regime RG-1; modes `chorais`→canonical-contract-register, `plugins`→none-realised-locally→FF-4; failure_classes `[FF-4]`; six bounds incl. no silent fallback, register pinning, scope never widens | `lattice/contracts/register.yaml` registry_seam L386–478 |
| `seam.go` | The realised local seam: `RegisterRevision = 14` (L57); closed three-mode partition (L80–84); no ambiguity failure kind (L88–91); FF-4 the only reachable resolution class (L108–113); outcomes are "conditions, never records" (L139–143); construction refuses a non-pinned register (L190–193) | `lattice/internal/registryseam/seam.go` |
| D-REAL-LAT-13 | Certified seam design: SD-1..SD-7; §5 RLQ-13; §6 failure taxonomy | `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-REAL-LAT-04-SUBMISSION-01.md` (PL-5 ACCEPTED); `RA-ADR-1/session-log.md` |
| :8:1 D-5 | The class-level seam resolution specification this work unit integrates against — consumed, not amended | `ECOS-F-8-1-d5-registry-seam-resolution-specification.md` |

## 3. Revision-14 baseline consumed (C-2)

The seam is built against a single pinned register revision:

> `const RegisterRevision = 14` — `seam.go` L54–57, with the comment:
> "The seam refuses construction against a register source at any other
> revision (register-pinning bound)."

Construction refusal is the realised mechanism:

> `if src.Register.Register.Revision != RegisterRevision { ... fail closed }`
> — `seam.go` L190–193.

Consequence for this integration: every resolution the Understanding
Artefact performs consults Revision 14 and nothing else. FF-3 (authority
unverifiable) is unreachable at resolution — "the consulted register is
verified against the pinned revision at construction, and drift is refused
at construction rather than surfacing as a resolution verdict"
(`seam.go` L108–113; `register.yaml` L442–448). This is consumed exactly;
no revision policy is created here (RC-1 CLOSED via the alignment
authority; no new baseline thread is opened).

## 4. Resolution path (Q1 — commission §5 D-1 "resolution path")

The seam's resolution-path partition is total, mutually exclusive and
construction-guaranteed (`seam.go` L73–79); the class consumes the same
three pathways realised at :8:1 D-5 §2:

| Pathway (`seam.go` L80–84) | Applicability to the Understanding Artefact | Consumed behaviour |
|---|---|---|
| **ModeClass** (`class`) — exact register class identity, no scheme | Designations naming the artefact's register class identity directly | Resolves iff the designation exactly names a register-declared class identity under the pinned revision; otherwise a typed grammar refusal (E-classified), never a resolution attempt (`seam.go` L93–96) |
| **ModeScheme** (`scheme`) — knowledge scheme | Designations via a register-declared knowledge-scheme decomposition | Resolves iff the scheme names exactly one register class and the path is exact; otherwise typed refusal (`seam.go` L101–105: exactness, "scope never widens") |
| **ModeRegistry** (`registry`) — reserved registry mode | `chorais://<exact class identity>` under the locally realised authority | Resolves iff the mode designates `canonical-contract-register` (`register.yaml` L427–433) **and** the path exactly names a register-declared class identity at the pinned revision; otherwise **FF-4** |

Designation rule, consumed verbatim in substance:

> "A registry-mode designation resolves if and only if it exactly names a
> register-declared class identity under the pinned revision. Wildcards,
> nested paths and case folding never resolve (exactness; scope never
> widens). A designation is a name: it references authority and never
> confers it" — `register.yaml` L420–425.

Integration determination: the Understanding Artefact acquires **no
resolution machinery of its own**. All reference resolution is delegated
to the seam at the point of use; the artefact carries deterministic,
deterministic-in-intent references only (§6 below). The seam's regime is
RG-1 exact resolution — "no expansion; no selection freedom"
(`register.yaml` L412–419) — which is precisely the deterministic-intent
posture the class's references require.

## 5. Failure classes (Q1 — commission §5 D-1 "failure classes")

The consumed seam failure taxonomy (`seam.go` L86–106, L108–113;
`register.yaml` L441–451):

| Surface | Class | Consumed behaviour | Trace |
|---|---|---|---|
| Designation not admitted by the grammar (unknown scheme, malformed path) | **E-classified** (E-UNKNOWN-FIELD / E-MALFORMED-VALUE rules) | A refusal, never a resolution attempt; grammar failures keep their E-* classification unchanged | `register.yaml` L449–451; `seam.go` L93–96, L133–136 |
| Registry mode with no locally realised authority (e.g. `plugins://` — "none-realised-locally") | **FF-4** (`FailureNoAuthority`, `seam.go` L97–100) | "Every plugins:// designation fails FF-4: the consultation cannot complete because no authoritative state exists to consult" — `register.yaml` L434–440 | `register.yaml` L434–440 |
| Well-formed designation that does not exactly resolve at the pinned revision (unknown class / namespace / resource / version not found) | **FF-4** (`FailureUnresolved`, `seam.go` L101–105) | Typed, loud; "no silent substitution of a different version's identity" | ADR-0152 D-H L522–530 |
| Register revision mismatch / declaration drift | **Construction refusal** — not a resolution failure | FF-3 is unreachable at resolution; drift is refused at construction | `seam.go` L108–113, L178–185, L190–193 |
| Ambiguity | **Not a runtime kind** | Structurally eliminated at construction (§6) | `seam.go` L88–91 |

`FF4` is the only resolution failure class reachable through the local
seam (`seam.go` L108–113); the register declares `failure_classes: [FF-4]`
(`register.yaml` L441). No new class is created here (ADR-0157 D-8,
L425–452: NO NEW CLASSES; D-4 of this work unit composes, never extends).

## 6. Ambiguity handling (Q1 — commission §5 D-1 "ambiguity handling")

Two distinct ambiguity loci are consumed, and neither can resolve:

1. **Seam-internal ambiguity — structurally eliminated.** "There is no
   ambiguity kind: ambiguity is structurally eliminated at seam
   construction, so a runtime resolution can never observe it"
   (`seam.go` L88–91). Construction guarantees it: reserved registry-mode
   schemes never alias knowledge schemes, duplicate class schemes are
   refused at construction, and the consulted authority is a uniquely
   keyed registry — "ambiguity between candidates is structurally
   eliminated rather than resolved silently" (`register.yaml` L473–478;
   `seam.go` L178–185).

2. **Addressability-level Resolution Ambiguity — fails closed.** Where
   multiple candidates could arise under a deterministic reference intent
   at the addressability layer, the consumed doctrine classifies it FF-4
   fail closed: "multiple candidates under a deterministic reference
   intent is a failure, never an implicit selection" (ADR-0152 D-H
   L531–534). The class consumes this posture unchanged (:8:1 D-5 §4).

**AC-8-7-3 is therefore satisfied by construction and doctrine**: an
ambiguous designation cannot resolve successfully — either the ambiguity
cannot arise (seam-internal), or it fails closed as FF-4 (addressability).
No selection freedom, no fallback, no implicit choice exists anywhere on
the path.

## 7. No persisted locator (AC-8-7-2)

The artefact persists no locator. This is the consumed class posture,
unchanged by integration:

- **INV-8-19**: "No discovery expression is persisted in any field or
  reference (no wildcard/filter/expansion form stored)" — :8:1 D-6 I-D.
- **INV-8-20**: "No persisted reference is a locator (L3); all persisted
  references are deterministic in intent (0..1)" — :8:1 D-6 I-D;
  ADR-0152 D-C/D-I.

Consequence: every resolution is performed **at the point of use** against
the pinned revision, from a deterministic-in-intent persisted reference.
Nothing resolves from, through, or into a stored resolution state; the
seam itself "persists nothing, emits nothing and grants nothing"
(`seam.go` L139–143). There is therefore no persisted locator on either
side of the seam — artefact or machinery.

## 8. Exactness guarantees (Q1 — commission §5 D-1 "exactness guarantees")

| Guarantee | Consumed statement | Trace |
|---|---|---|
| Regime exactness | RG-1: "resolution to the identity's declared version under the pinned register revision; no expansion; no selection freedom" | `register.yaml` L412–419 |
| Scope never widens | "the designation is well-formed and names a locally consultable authority, but does not exactly resolve ... (exactness; scope never widens)" | `seam.go` L101–105 |
| Authority scope never widens | "resolution consults the pinned register authority and never grants authority, capability or trust (designation ≠ grant)" | `register.yaml` L457–460 |
| No silent fallback | "failure is loud, typed and FF-classified; the seam never re-resolves to a different identity and never synthesises an outcome" | `register.yaml` L465–468 |
| Outcome is a condition | Outcomes are "conditions, never records: the seam persists nothing, emits nothing and grants nothing" | `seam.go` L139–143; `register.yaml` L406–411 |
| Capability advertisement unchanged | "a registry-mode outcome advertises exactly the resolved class's register-declared fields — no registry metadata capability is invented" | `register.yaml` L469–472 |

The `Outcome` value carries Mode, Class, Scheme, Regime, Revision and the
verbatim Designation (`seam.go` L144–159) — a condition consumed at the
point of use, never recorded as artefact state, never carried as
provenance, never converted into a trust input beyond the resolution
fact Layer B requires (D-2 of this work unit).

## 9. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-7-1 Resolution occurs exclusively through the Registry Seam | PASS (specification) | §4 — the artefact holds no resolution machinery; all resolution is seam-delegated (`seam.go` L161–163; :8:1 D-5 §1) |
| AC-8-7-2 No persisted locator exists | PASS (specification) | §7 — INV-8-19/INV-8-20; seam persists nothing (`seam.go` L139–143) |
| AC-8-7-3 Ambiguity cannot resolve successfully | PASS (specification) | §6 — structural elimination (`seam.go` L88–91) + FF-4 fail closed (ADR-0152 D-H L531–534) |
| AC-8-7-4 FF-4 behaviour demonstrated | PASS at specification grade; behavioural demonstration is **:8:5 scope** (recorded obligation, D-6 DP-5-4) | §5 — FF-4 taxonomy consumed from the certified estate (`seam.go` L108–113; `register.yaml` L441–451) |

*End of D-1.*
