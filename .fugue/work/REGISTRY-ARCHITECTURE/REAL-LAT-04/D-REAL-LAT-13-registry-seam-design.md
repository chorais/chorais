# D-REAL-LAT-13 — Registry Seam Design

**Deliverable:** D-REAL-LAT-13
**Commission:** REAL-LAT-04 (PL-5 "Registry Seam Activation")
**Programme:** REGISTRY-ARCHITECTURE
**Repository:** `/Users/calum.shaw-mackay/dev/lattice` (uncommitted working-tree diff; nothing committed)
**Register revision:** 14
**Date:** 2026-11-26

This document is the design deliverable for the Registry Seam activation. It answers governing questions RLQ-10 (valid resolution request), RLQ-11 (arbitration of competing resolution paths) and RLQ-13 (interaction with Layer A authority trust and Layer B use-posture evaluation). The typed failure taxonomy is D-REAL-LAT-14; the complete behavioural delta accounting is D-REAL-LAT-15.

---

## 1. What was activated

The estate contained a fail-closed seam stub (estate concern L-11): `internal/query/request.go` recognised the reserved registry-mode FROM schemes (`chorais://`, `plugins://`) and refused every registry-mode designation at parse time with `store.ET1("query", "E-REGISTRY-SURFACE", ...)` — recognition without resolution. PL-5 activates that stub into real **registry-mode resolution machinery** (M-L3):

| Element | Before (L-11 stub) | After (activated seam) |
|---|---|---|
| Owner of FROM-target resolution | `internal/query` (parse-time, ad hoc) | `internal/registryseam` (dedicated resolution point; query delegates wholesale) |
| Registry-mode designation | Refused (E-REGISTRY-SURFACE) | Resolved through authority consultation under regime RG-1, or refused typed (FF-4) |
| Resolution outcomes | None (refusal only) | `registryseam.Outcome` — explicit resolution condition (mode, class, scheme, regime, revision, designation) |
| Failure surfaces | One untyped rule string | `registryseam.Failure` — typed kind, FF class, rule, target, detail (D-REAL-LAT-14) |
| Arbitration | Implicit (single code path) | Explicit, total, construction-guaranteed partition (`Seam.Arbitrate`) |
| Authority consultation | None | The pinned Canonical Contract Register (`contracts/register.yaml`, id CCR) — the only locally realised registry authority |

The seam is **local resolution machinery only**. Remote registry consultation, any registry consultation subsystem, federation runtime (RG-5), family constructs, cross-domain resolution and discovery runtime are excluded by commission and are not introduced; the register declares this in `registry_seam.bounds`.

## 2. Where the seam sits

```mermaid
graph TD
    D[Query document FROM target] --> S{Registry Seam<br/>internal/registryseam}
    S -->|exact class identity| C[ModeClass outcome]
    S -->|knowledge scheme X://**| K[ModeScheme outcome]
    S -->|chorais:// exact class| R[ModeRegistry outcome<br/>consults pinned CCR]
    S -->|plugins:// or non-exact registry| F[Typed FF-4 failure]
    S -->|unknown class / bad scheme / bad path| E[Typed E-rule failure]
    C --> Q[Query pipeline — unchanged]
    K --> Q
    R --> Q
    F --> ET1[store.ET1 query rule=FF-4]
    E --> ET2[store.ET1 query rule=E-*]
```

The seam consumes identity (PL-1 identity triples, `internal/identity` via `gen.IdentityOf`), addressability (PL-2 locator/designation layers — the designation grammar it resolves), admission (PL-3 named admission pipeline — untouched; the seam runs before it and feeds it unchanged class IDs) and trust (PL-4 layers — untouched; trust remains at-use/at-access). It redefines none of them: every class identity, scheme and field surface the seam resolves is read read-only from register authority at construction (`registryseam.New(src)` over `registergen.LoadContractSource()`).

## 3. RLQ-10 — What constitutes a valid resolution request?

A **resolution request** is one designation string (one FROM target, verbatim). The seam admits a closed designation grammar; anything outside it is a typed grammar refusal, never a resolution attempt:

| Designation form | Grammar | Resolution condition (regime RG-1, exact) |
|---|---|---|
| Class designation | `<classID>` (no scheme) | Resolves iff `classID` exactly names a register-declared class identity; otherwise typed E-UNKNOWN-FIELD grammar refusal |
| Knowledge-scheme designation | `<scheme>://**` or `<scheme>://*` | Resolves iff the scheme names exactly one register class (construction-guaranteed uniqueness) and the path is the flat-estate path; otherwise typed E-rule grammar refusal |
| Registry-mode designation | `<mode>://<path>` where mode ∈ declared registry modes (`chorais`, `plugins`) | Resolves iff the mode designates the locally realised registry authority **and** the path exactly names a register-declared class identity under the pinned revision; otherwise typed FF-4 |

Validity is therefore determined entirely by register authority, never by the seam's own vocabulary:

- **Class identities** come from the register (`ContractSource.Families[i].Classes[j].ID`), consumed at construction into `Seam.classIDs` — drift-proof, never hardcoded.
- **Knowledge schemes** are the register-decomposed class schemes (`familyPrefix` decomposition, lowercased; duplicates refused at construction).
- **Registry modes** are the register-declared `registry_seam.modes` (`chorais` → authority `canonical-contract-register`; `plugins` → authority `none-realised-locally`), surfaced through the generated contract data (`gen.RegistryModes()`, `gen.RegistryModeAuthority`) with a construction-time drift check against the register declaration.
- **Exactness**: a registry-mode designation resolves if and only if it exactly names a class identity. Wildcards (`chorais://**`), nested paths (`chorais://FA-ASSERTION/extra`), case folding (`chorais://fa-assertion`) and empty paths never resolve — scope never widens (ADR-0153 D-5).

A designation is a **name**: it references authority and never confers it (ADR-0152; INV-5 generalised). Resolution produces a condition, never a grant.

## 4. RLQ-11 — How are competing resolution paths arbitrated?

There are three resolution paths — `ModeClass`, `ModeScheme`, `ModeRegistry` (`registryseam.Mode`). Arbitration is **by total, mutually exclusive partition, not by precedence**:

1. **Partition rule** (`Seam.Arbitrate`): a designation without a scheme component is owned by the class path; a designation whose scheme is a declared registry mode is owned by the registry path (even where resolution will subsequently fail typed — arbitration identifies the path, never the outcome); every other schemed designation is owned by the knowledge-scheme path. Every admissible designation falls in exactly one path; no designation is ever contested (`TestSeamArbitrationPartitionIsTotal`).
2. **Non-aliasing is construction-guaranteed**: reserved registry modes never alias knowledge schemes — a class whose decomposed scheme equals a declared registry mode fails seam construction (`registryseam.New`: "knowledge scheme %q collides with reserved registry mode %q"). Duplicate knowledge schemes fail construction the same way. There is therefore **no runtime ambiguity** to arbitrate (ADR-0153 D-4) — ambiguity between candidates is structurally eliminated rather than resolved silently; there is no `FailureAmbiguous` kind (RQ-RLAT4-4, D-REAL-LAT-14 §5).
3. **Exact declared identity precedes scheme consultation**: exactness is the whole arbitration principle — an exact class designation never competes with a scheme (the grammar partitions them), and within the registry path only an exact designation resolves. No silent pick, no fallback order, no "best match" (ADR-0153 D-7).
4. **Determinism**: the same designation always yields the same outcome or the same failure (`TestSeamResolutionIsDeterministic`).

## 5. RLQ-13 — Interaction with Layer A (authority trust) and Layer B (use posture)

| Concern | Interaction | Non-interaction (preserved) |
|---|---|---|
| Layer A admission (PL-4, `internal/authoritytrust`) | None at resolution time. The seam resolves designations before any record exists; Layer A gates authority-claim **admission** through the store admission pipeline (`internal/store/admission/admission.go`), which is untouched. | The seam does not gate admission, does not evaluate authority claims, does not import `internal/authoritytrust`, and adds no admission stage. Registry-mode query execution runs the unmodified admission pipeline (`TestSeamAdmissionAndTrustPreservation`). |
| Layer B use posture (`internal/behaviour`, L-21) | None at resolution time. A registry-mode FROM resolves to the same class IDs as a class-mode FROM, so the query pipeline consumes B-7 visibility at access and B-6 trust at use identically, per execution, nothing cached. | The seam emits no posture, no proposal and no trust surface. Its `Outcome` struct admits exactly six fields (mode, class, scheme, regime, revision, designation) and nothing else (`TestSeamAdmissionAndTrustPreservation` asserts the exact struct). |
| Identity (PL-1) | Consumed: resolved classes carry unchanged register-derived identity triples (`gen.IdentityOf(class, revision)` identical through the seam and directly — `TestSeamIdentityPreservation`). | Never redefined: the seam owns no identity vocabulary. |
| Addressability (PL-2) | Consumed: the designation grammar the seam resolves IS the addressability surface for FROM targets; legacy failure surfaces for non-registry designations are byte-identical (`TestSeamAddressabilityPreservation`). | Locator/designation layers untouched. |
| Trust (PL-4) | Consumed read-only: the seam consults the pinned register; trust records remain ordinary register classes resolvable by any designation. | No new trust layer; no provenance rework; `internal/authoritytrust` and `internal/provenance` untouched (revision-pin comment updates only). |

The layering principle: **resolution precedes admission precedes use**. The seam sits at the resolution point; authority trust and use posture remain exactly where ADR-0157 and ADR-0133/0134 placed them.

## 6. Registry authority consultation — local only

The only locally realised registry authority is the Canonical Contract Register itself (register-declared token `canonical-contract-register`, `registergen.LocalRegistryAuthority`). Consultation mechanics:

- The seam is constructed once over `registergen.LoadContractSource()` and is immutable; every consultation occurs against the pinned revision (`registryseam.RegisterRevision = 14`; construction refuses any other revision — register-pinning bound).
- `chorais://<exact class ID>` consults `Seam.classIDs` — the register's declared class identities at the pinned revision. Consultation, never copy (ADR-0153 P-1/P-9): the resolved class is the register's class; query then enumerates and advertises it exactly as a class-mode FROM would (`TestQueryRegistryModeResolutionEquivalence`).
- `plugins://<anything>` names an authority with no local realisation: the consultation cannot complete because no authoritative state exists to consult. Typed FF-4 (`FailureNoAuthority`), never silent, never fallback (ADR-0153 D-6/D-7).
- Any future declared mode whose authority is not `canonical-contract-register` is treated identically (generic rule, not a plugins special case — `TestSeamDeclaresLocalAuthorityOnly`).

## 7. Register declaration and generated machinery

The seam is register-declared, not code-invented. `contracts/register.yaml` (revision 14) gained the `registry_seam:` machinery block (modeled on the `authority_trust:` block of PL-4): note, purpose, inputs (`pinned-canonical-register`), outputs (`resolution-outcomes-conditions-never-records`), regime (`RG-1` with regime note excluding RG-2..RG-5), designation rule, modes with authority notes, failure classes (`[FF-4]` with note), and six bounds (local-only; scope never widens; register pinning; no silent fallback; §18.3 advertisement unchanged; arbitration construction-guaranteed).

`cmd/registergen` validates the block (`internal/registergen/generate.go`: regime must be RG-1, modes unique, failure classes FF-4-only, per-class scheme/mode collision check) and emits generated contract data into `internal/contract/gen/latticecontracts_gen.go`: `gen.RegistrySeamDeclaration`, `gen.DeclaredRegistrySeam()`, `gen.RegistryModes()`, `gen.RegistryModeAuthority(mode)`. Never hand-edited; regeneration-gate verified.

## 8. Architectural decisions

| # | Decision | Rationale |
|---|---|---|
| SD-1 | One dedicated package (`internal/registryseam`) owns ALL FROM-target resolution, including non-registry paths | The seam is *the* resolution point between identity, addressability, admission, trust and runtime; leaving scheme/class resolution in query would leave the seam partial. Query consumes outcomes/failures and keeps only advertisement (`classFields`). |
| SD-2 | Resolution by partition, not precedence (§4) | ADR-0153 D-4: ambiguity structurally eliminated; a contested resolution would be a silent pick. |
| SD-3 | Exact-designation positive path for `chorais://` (RQ-RLAT4-1) | The commission activates *local registry consultation*; blanket refusal would make activation vacuous. Conservative form: exact class-ID designation only, register-declared, RG-1, pinned revision. |
| SD-4 | Authority recognition key `canonical-contract-register` (RQ-RLAT4-2) | One consultable authority, register-declared; generic rule for all modes. |
| SD-5 | FF-4 only reachable failure class; FF-3 surfaces at construction (RQ-RLAT4-4/RQ-RLAT4-3) | The only consulted authority is the pinned register, verified at construction; drift is a construction refusal, never a resolution verdict (register `failure_classes_note`). |
| SD-6 | Legacy E-rule failure text preserved byte-identical for non-registry paths | Identity/addressability/admission/trust semantics must not change; the seam's grammar refusals are the same refusals query made, relocated. |
| SD-7 | Outcomes are conditions, never records | Register `outputs`; the seam persists nothing and grants nothing (ADR-0152 designation semantics). |

## 9. Authority-routed questions

| ID | Question | Conservative interpretation taken (do not resolve elsewhere without Authority) |
|---|---|---|
| RQ-RLAT4-1 | What does `chorais://` resolve? | Exact register class-ID designation only, under RG-1 at the pinned revision. Alternative considered (blanket refusal) rejected as making the commissioned activation vacuous. Registered in the register's designation rule; any widening (wildcards, prefix matching, case folding) requires a register amendment. |
| RQ-RLAT4-2 | Which authorities are consultable? | Exactly one: `canonical-contract-register` (this register). Every other declared mode authority is `none-realised-locally`-equivalent → FF-4. |
| RQ-RLAT4-3 | Is FF-3 reachable? | No. Authority verification happens at construction (revision pinning + declaration drift check); its failure mode is a construction refusal, not a resolution verdict. Register declares `failure_classes: [FF-4]`. |
| RQ-RLAT4-4 | How is resolution ambiguity handled? | Structurally eliminated at construction (duplicate schemes, mode/scheme collisions refused). No runtime ambiguity failure kind exists. |
