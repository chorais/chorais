# ECOS-F:8:9 D-4 — Registry-Seam Integration

> Work unit: **ECOS-F:8:9** — Understanding Realisation Activity.
> Commission: **AUTHORITY-ECOS-F-8-9-COMMISSION-01** (§5 D-4).
> Deliverable: **D-4** — Registry-Seam Integration (typed reference
> issuance, resolution, arbitration, identity binding for the
> Understanding namespace; AC-8-9-4).
> Date: 2026-11-27.
> Status: **IMPLEMENTED — FAIL-CLOSED, TEST-DEMONSTRATED.**

> **Discipline note.** This is an IMPLEMENTATION record — the first
> code-writing work unit of ECOS-F:8; it supersedes the zero-code posture
> of :8:2–:8:7, which was correct for those specification/integration
> commissions. The consumed corpus (SP, V, PR, CS, RP, FM, B, IP, IX, BV,
> INV) is consumed unchanged; Registry Revision 14 is preserved; no trust
> state is persisted anywhere; every failure is typed and fail closed.

## 1. What was realised

Executable implementation of the accepted seam-consumption baseline
(ECOS-F:8:7 D-1) inside `internal/understanding/resolve.go`: resolution
of typed references and class designations for the Understanding
namespace occurs **exclusively** through the Registry Seam under RG-1
(exact). The module adds no resolution pathway, no cached resolution
state, no persisted locator and no second route — the seam is consumed
as certified (ADR-0153 D-7 no silent fallback; D-5 exactness; outcomes
are conditions, never records).

| Layer | Estate element | Role |
|---|---|---|
| Seam | `internal/registryseam/seam.go` — pinned local seam, RG-1 | the resolution authority; consumed, never widened |
| Consumption | `internal/understanding/resolve.go` — `Resolver` | the Understanding-side consumption surface |
| Reference carriage | `internal/contract/gen` — `RecordReference` | typed reference issuance |

## 2. The Resolver surface

| Capability | Realisation | Locator |
|---|---|---|
| Consumption surface | `Resolver` over a constructed `registryseam.Seam` | `internal/understanding/resolve.go` L23–25 |
| Construction refusal | `NewResolver` refuses a nil seam: "seam must not be nil; resolution occurs exclusively through the Registry Seam" — no alternative resolution source exists | `internal/understanding/resolve.go` L30–35 (refusal L31–33) |
| Designation resolution | `Resolve` — a designation resolves through the seam; the seam's typed failures are surfaced verbatim (values, safe to surface); no retry-through-fallback exists | `internal/understanding/resolve.go` L45–53 |
| Typed reference resolution | `ResolveReference` — resolves a carried reference's target class designation; boundary-preserving preconditions enforced **before** resolution (§3) | `internal/understanding/resolve.go` L62–76 |
| Identity resolution | `ResolveIdentity` — resolves the artefact's canonical identity rendering `ecos/understanding/<name>@<version>` (IP-2); exact — no wildcard, no case folding, no scope widening | `internal/understanding/resolve.go` L82–84; rendering `internal/understanding/identity.go` L39–41 |

## 3. Typed + locator-free preconditions — refused BEFORE resolution

A reference must be boundary-preserving before it may resolve; prohibited
forms never reach the seam (IX-5/BV-6 posture — such forms never resolve,
:8:7 D-1 §5):

| Prohibited form | Refusal | Locator |
|---|---|---|
| Untyped linkage (no `TargetClass`/`Identifier` — not an L2 reference over an L1 identity) | Typed ET-1 refusal: "BV-6 (IX-5): reference is not an L2 reference over an L1 identity; untyped linkage never resolves (INV-8-18)" | `internal/understanding/resolve.go` L63–66 |
| Discovery-expression identifier (wildcard/filter/expansion form) | Typed ET-1 refusal: "BV-6 (IX-5): reference identifier is a discovery expression form; persisted discovery expressions never resolve (INV-8-19)" | `internal/understanding/resolve.go` L67–70; detection `internal/understanding/admission.go` L164–172 |
| Locator-carrying reference (additive L3 locator layer present) | Typed ET-1 refusal: "BV-6 (IX-5): reference carries a persisted locator; locator-bearing linkage never resolves (INV-8-20)" | `internal/understanding/resolve.go` L71–74 |

Test evidence: `TestResolveReferenceTypedAndRefusesProhibitedForms`
(`understanding_test.go` L323–336) — a typed reference over an L1
identity resolves (L325–327); an untyped reference is refused (L329–331);
a discovery-expression reference is refused (L333–335).
`TestNewRefusesInvalidConstruction` (L699–703, closing lines) —
`NewResolver(nil)` is refused.

## 4. RG-1 exact resolution at Revision 14

`ECOS-UNDERSTANDING`, `FA-ASSERTION` and `FA-ENGRAM` resolve through the
seam under regime RG-1 — demonstrated by
`TestResolveClassDesignationsThroughSeam` (`understanding_test.go`
L310–321), which resolves all three designations and asserts the RG-1
regime on each outcome (L317–319).

Revision 14 pinning is **structural**, not observational: the seam is
constructed against the pinned revision and refuses any other —
`RegisterRevision = 14` (`internal/registryseam/seam.go` L57; construction
refusal L190–193), the pinned revision is stamped into the seam at
construction (L244–250) and every consultation occurs against it. The
test fixture constructs the seam from the live register source
(`registergen.LoadContractSource()`, `understanding_test.go` L44–51) at
`registerRev = registryseam.RegisterRevision` (L18–19), so resolution in
the demonstrated paths occurs at Revision 14 by construction. The
ResolutionTrace evidence records `Revision: registerRev` for
`FA-ASSERTION` and `ECOS-UNDERSTANDING` (L615–620).

## 5. Failure model — FF-4 only reachable; FF-3 structurally unreachable

| Guarantee | Realisation | Locator |
|---|---|---|
| FF-4 the only reachable resolution failure class | `FF4Only` — "FF-4 is the only reachable resolution failure class; FF-3 is structurally unreachable at Revision 14 (construction-refused drift)" (consumed from :8:7 RF-2) | `internal/understanding/resolve.go` L99; seam-side guarantee `internal/registryseam/seam.go` L108–113 (const FF4 L113) |
| FF-3 structurally unreachable | The consulted register is verified against the pinned revision at seam construction; drift is refused at construction rather than surfacing as a runtime resolution verdict | `internal/registryseam/seam.go` L190–193 |
| Ambiguity structurally eliminated (AC-8-7-3) | `AmbiguityNote` — duplicate knowledge schemes and mode/scheme collisions are refused at seam construction (ADR-0153 D-4), so no resolution can ever silently pick between competing candidates; ambiguity cannot resolve successfully — there is no ambiguous outcome to classify | `internal/understanding/resolve.go` L92; construction refusals `internal/registryseam/seam.go` L233–240 |
| Unknown designation | Exactness: an unknown class designation yields a typed FF-4 failure — scope never widens, never falls back | demonstrated `TestResolveUnknownClassFailsTyped` (`understanding_test.go` L338–344); seam exactness `internal/registryseam/seam.go` L28–31 |

Test evidence: `TestResolveUnknownClassFailsTyped` (L338–344) — an
unknown designation fails typed.

## 6. `Verbatim` failure rendering for evidence

`Verbatim` (`internal/understanding/resolve.go` L102–104) renders a seam
`Failure` for evidence surfaces as `kind=<kind> ff=<class> rule=<rule>
target=<target> detail=<detail>` — the typed failure carried verbatim,
with no reinterpretation, for the resolution evidence surfaces (E-2
corpus; `ResolutionEvidenceE2` consumption in
`understanding_test.go` L615–620).

## 7. Typed reference issuance and identity binding

- **Typed reference issuance** is the generated contract carriage:
  `gen.RecordReference` (`internal/contract/gen/latticecontracts_gen.go`
  L51–66) — identity exactly `{TargetClass, Identifier}` (L52–53); the
  `Locator` layer (L60) is operational/mutable by nature and is **never
  persisted** where deterministic references are required (enforced at
  admission V-3, `internal/understanding/admission.go` L139–143, and at
  the seam crossing, resolve.go L71–74). The `Designation` layer (L65)
  references authority without conferring it.
- **Identity binding** is the record reference `{Class, ID}`:
  `store.RecordRef{Class: ClassUnderstanding, ID: a.Id}` returned by
  admission (`internal/understanding/artefact.go` L133) and used for
  retrieval (L121, L142); `ClassUnderstanding = "ECOS-UNDERSTANDING"`
  (`internal/understanding/identity.go` L11).
- **No persisted locator, no cached resolution**: the `Resolver` holds
  only the seam pointer (resolve.go L23–25); resolution outcomes are
  conditions, never records — the seam persists nothing, emits nothing
  and grants nothing (`internal/registryseam/seam.go` L139–143). No
  resolution result is written to any record; the identity tuple
  `{namespace, name, version}` is the entire identity — no locator
  participates (INV-8-3, `internal/understanding/identity.go` L24–28).

## 8. Binding constraints honoured

- Registry Revision 14 preserved (additive in-14 only); no ADR or D-CON
  register edited; the settled corpus consumed unchanged.
- The seam is consumed, never widened: no new resolution path, mode or
  failure class (`internal/registryseam/seam.go` L92–106 — closed typed-
  failure set, no ambiguity kind).
- Resolution confers no authority, capability or trust (ADR-0152;
  `internal/registryseam/seam.go` L11–16) — resolution is never a trust
  step (composition with D-3: failure at resolution means Layer B is
  never reached).
- No runtime, lifecycle, scheduling, stimulus, projection or RE-EVALUATE
  machinery (EX-2/EX-3/EX-4).

## 9. Explicit non-claims

This record does not claim: any second resolution route or fallback; any
cached or persisted resolution outcome; any locator persisted on a
deterministic reference; any ambiguous-resolution classification surface
(ambiguity is eliminated structurally, not classified); any widening of
the seam's failure-class set; any discovery-expression resolution.

**Success condition (commission §5 D-4):** typed references resolve
exclusively through the Registry Seam (AC-8-9-4) — implemented and
test-demonstrated; final certification and validation remain with
ECOS-F:8:V-01 and the Authority disposition.

*End of D-4.*
