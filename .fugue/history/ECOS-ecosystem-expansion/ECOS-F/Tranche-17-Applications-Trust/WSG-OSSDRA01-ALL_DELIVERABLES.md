# WSG-OSSDRA01 - OSSD-01 Reanalysis: Cross-Runtime Integration, Trust Entry Points and Service Boundary Reconsideration - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 (Reanalysis, with binding Addendum: Dual-Layer Runtime Exposure, Cross-Runtime Integration and Deferred Trust Hardening)
Byte-faithful concatenation of OSSD-RA-D1..OSSD-RA-D6. Verification hash recorded in session-log, not here.

---

# OSSD-RA-D1 — Reanalysis Scope, Method and Findings Review

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 — Reanalysis (Authority Position: OSSD-01 Reanalysis Request, Cross-Runtime Integration, Trust Entry Points and Service Boundary Reconsideration, with binding Addendum: Dual-Layer Runtime Exposure, Cross-Runtime Integration and Deferred Trust Hardening) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Scope of record

The Authority requested a supplemental reanalysis of OSSD-01 answering:

```text
Is there a viable architecture in which ECOS-F establishes stable service
contracts, transport boundaries and trust entry points now, while WS-S later
provides the concrete trust implementation operating behind those boundaries?
```

with Chorais↔Lattice cross-runtime integration treated as a **primary architectural concern**, not grouped with generic future external consumers.

Binding reanalysis inputs:

```text
CRI-1 .. CRI-6      Cross-runtime interface assessment questions
Q-1 .. Q-6          Additional investigation questions
RM-F                Dual-Layer Runtime Exposure model (new)
Doorway Principle   Doors (contracts/transport/hooks) vs Locks (enforcement)
Risk A / Risk B     Premature-exposure risk vs retrofit risk
OSSD-RA-1 .. RA-5   Required determinations
Outcome A .. D      Authorised outcome space
```

Explicit non-request honoured: no trust bypass, no governance bypass, no authentication/authorisation bypass, no AG-4 removal. WS-S trust ownership is not in dispute.

## 2. What the Authority does not dispute (and this reanalysis does not reopen)

```text
OSSD-D4  P3/P5 classifications
OSSD-D5  Trust dependency analysis (no networked surface better than TR-3)
OSSD-D8  Governance/trust interaction
OSSD-D10 Realisation strategy phasing
AG-4     P5 gate until Trust Fabric posture exists
```

The Authority's question is narrower and sharper: whether `"no service interfaces until WS-S"` is the only viable interpretation of the trust findings, given that the programme has ratified a dual-runtime future.

## 3. Method

Read-only re-examination of OSSD-01 conclusions against:

1. The **ratified dual-runtime doctrine** (AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01, 2026-12-11): ECOS-F Knowledge Runtime (Lattice) · ECOS-G Content Providers (Chorais) · ECOS-H Data & Flow (Chorais) · ECOS-I Cross-System Trust Expansion (Chorais + completed ECOS-F trust outputs) · ECOS-J Plugin Formalisation. Doctrine of record: *"ECOS-F completes the trust model. ECOS-I consumes and extends the trust model."*
2. **Verified runtime facts** in the Lattice codebase (SDK language surface, FFI absence, exchange-plane realisation, network-listener absence).
3. The Doorway Principle and the CRI/Q question batteries.
4. Consistent re-scoring where the addendum requires matrix work (RM-F, DM-1..18).

Zero runtime changes made. Zero deliverable bodies of OSSD-01 modified.

## 4. Material finding 1 — the in-process-consumer assumption

The reanalysis confirms the Authority's observation at the strongest available evidentiary strength: OSSD-01 contained an assumption that does not survive the dual-runtime context.

```text
OSSD-D3-B of record:
  "Chorais integration is served by SDK embedding (RM-B), not by services
   — no P5 contract is required for Chorais onboarding."

Verified reality:
  sdk/ is a pure Go library. The Lattice repository contains zero cgo:
  no `import "C"` and no `//export` directive exists anywhere in the
  codebase. No Python SDK, binding, or FFI surface exists or is authorised.

  A Python runtime cannot embed a Go library.
```

Therefore the D3 claim is architecturally unsound as stated: the Go SDK is embeddable only by **Go** consumers. Chorais — the ratified primary future consumer (ECOS-G/H/I) — can consume Lattice today only through process-external channels. The DM-17 score for RM-B (`SF — embed the runtime`) was scored from a Go-consumer perspective and is corrected in OSSD-RA-D2 for the cross-language reality.

This does not by itself overturn any P3/P5 boundary determination — the exchange plane already provides a sanctioned cross-runtime channel (OSSD-RA-D2) — but it converts the Authority's hypothesis ("evaluated through the lens of Current Runtime Consumers") into a verified finding.

## 5. Material finding 2 — disclosed arithmetic defect in OSSD-D11 §2

During consistent-method verification for the RM-F assessment (OSSD-RA-D3), the stated decision-matrix totals in OSSD-D11 §2 were re-derived and do **not** reproduce from the published cells under the published scale (SF=+2, F=+1, N=0, U=−1, SU=−2):

| Model | Published total | Recomputed total | Delta |
|---|---|---|---|
| RM-A | +27 | **+23** | −4 |
| RM-B | +28 | +28 | ✓ |
| RM-C | −16 | **−10** | +6 |
| RM-D | +29 | **+24** | −5 |
| RM-E | +20 | **+15** | −5 |

Corrected ranking: **RM-D +24 · RM-B +28 → RM-B now numerically leads; RM-A +23 · RM-E +15 · RM-C −10.**

Disclosed consequences, stated plainly:

- RM-B (+28) exceeds RM-D (+24) on corrected arithmetic. RM-B was previously reported second by one point; it now leads by four.
- **No qualitative determination changes.** RM-B remains insufficient alone (fails DM-9 operator usability: operators do not embed; and its DM-17 SF basis is the assumption corrected in §4). RM-C remains the only negative-scoring model and remains rejected. The recommendation remains RM-D as primary posture with RM-B and RM-A as its realised legs — the recommendation now rests on the qualitative insufficiency arguments and matrix structure rather than on the erroneous point totals.
- This is an executor arithmetic defect in OSSD-D11 §2, disclosed here per evidence discipline. Per precedent (fixture-validity and methodology corrections in TIT-13, CF-PFR-2, RR-01), the correction is **disclosed and Authority-directed, not self-executed**: no OSSD-01 body was modified. The Authority may direct a totals-line correction at disposition.

## 6. What survives reanalysis unchanged

```text
OSSD-D4   P3/P5 membership — unchanged by this reanalysis (see D6, RA-Outcome D)
OSSD-D5   Trust dependency findings — confirmed; the TR-3 set ≡ AG-4 gate holds
OSSD-D7   NR-1 required and sufficient for Tranche 17 — confirmed
OSSD-D8   Governance/trust interaction — confirmed and strengthened (D5)
OSSD-D10  Phased RM-D strategy — confirmed in structure, refined in basis (D3)
AG-4      Preserved without exception (D4, D5, D6)
```

## 7. Deliverable set of this reanalysis

```text
OSSD-RA-D1  Reanalysis Scope, Method and Findings Review        (this document)
OSSD-RA-D2  Cross-Runtime Integration Analysis (primary concern)
OSSD-RA-D3  RM-F Dual-Layer Runtime Exposure Assessment
OSSD-RA-D4  Doorway Analysis (Doors vs Locks; Q-1..Q-6; CRI-1..CRI-6)
OSSD-RA-D5  Trust Interface Assessment (hooks, stub taxonomy, SP-5)
OSSD-RA-D6  Retrofit Risk and Required Determinations (OSSD-RA-1..5)
```

## 8. Traceability

```text
Finding:      The in-process-consumer assumption (OSSD-D3-B) is verified unsound;
              a disclosed arithmetic defect exists in OSSD-D11 §2; the ratified
              dual-runtime doctrine makes cross-runtime integration first-order.
Evidence:     Zero cgo repo-wide (Lattice); sdk/ pure Go; RATIFICATION-01 tranche
              map; recomputed DM totals from published cells.
Determination: The reanalysis proceeds on corrected facts. OSSD-01's trust and
              boundary findings stand; its consumer-basis findings are corrected.
Implication:  The Authority's requested viability question (D4) is answered on
              verified ground, and the cross-runtime channel question (D2) has a
              realised, sanctioned answer that OSSD-01 underweighted.
```

# OSSD-RA-D2 — Cross-Runtime Integration Analysis (Chorais ↔ Lattice)

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 — Reanalysis · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

Does Chorais↔Lattice cross-runtime integration (Go Knowledge Runtime ↔ Python Content Runtime) justify a different outcome than the OSSD-01 analysis produced under Go-consumer assumptions — and what channels exist, or should exist, between the two runtimes?

## 2. The dual-runtime structure is ratified doctrine, not speculation

AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01 (ratified 2026-12-11, in force) fixes the programme structure of record:

```text
ECOS-F   Knowledge Runtime        Lattice (Go)
ECOS-G   Content Providers        Chorais (Python)
ECOS-H   Data & Flow              Chorais (Python)
ECOS-I   Cross-System Trust       Chorais + completed ECOS-F trust outputs
ECOS-J   Plugin Formalisation     Chorais + Canonical Documentation
```

Doctrine of record: *"ECOS-F completes the trust model. ECOS-I consumes and extends the trust model."*

Consequence: the Go↔Python boundary is a **ratified, scheduled architectural fact** with three successor tranches (ECOS-G/H/I) depending on it. The OSSD-01 evaluation lens (in-process Go consumers) is therefore structurally incomplete for exactly the consumer class the programme has ratified as primary.

## 3. Verified current coupling state

```text
Lattice → Chorais:   zero. No Go code references Chorais.
Chorais → Lattice:   zero code coupling. Repository-wide search of the Chorais
                     Python estate finds no Lattice consumption (only incidental
                     token matches in governance scripts and test names).
FFI surface:         zero. No `import "C"`, no `//export`, anywhere in Lattice.
Network surface:     zero. No listeners (verified in OSSD-01, unchanged).
```

The two runtimes are fully decoupled today. Every integration statement in this document is therefore about *channels that exist unexercised* and *channels that are designed* — none about live coupling.

## 4. Cross-runtime channel matrix

| # | Channel | Status | Mechanism | Trust posture | Determinism/replay |
|---|---|---|---|---|---|
| C-1 | **Exchange plane (file-mediated)** | **REALISED** | `registry export` / `registry import`; SDK `ExchangeExport` / `ExchangeImport`; YAML manifests + records (`internal/exchange`); manifest-verified | TR-2 local flows (D5); no network | SF — manifest-verified, byte-faithful; replay doctrine already certified |
| C-2 | CLI subprocess | REALISED (unexercised by Chorais) | Chorais executes `lattice` commands, parses output | TR-1 local | Output parsing is contract-by-convention — fragile long-term (RM-A DM-17 was scored U for exactly this reason) |
| C-3 | FFI / cgo binding | **REJECTED** | Would require new cgo export surface | n/a | Would couple runtime lifecycles, add platform-specific builds, and dissolve the ratified independent-runtime structure |
| C-4 | Layer-2 service contract | FUTURE — realisation post-WS-S (AG-4) | Contract + transport + trust hooks behind a boundary | TR-3 networked | Requires wire-stable serialisation + cross-language replay identity (see §6) |

## 5. Determinations

```text
OSSD-RA-D2-A  C-1 (exchange plane) is the sanctioned cross-runtime channel of
              record today. It is realised, Python-consumable (YAML),
              manifest-verified, deterministic, replayable, offline-capable and
              air-gappable. RM-E is thereby elevated: it is not merely a
              "deployment posture" (OSSD-D11) — it is the current canonical
              Chorais↔Lattice channel.

OSSD-RA-D2-B  C-2 (CLI subprocess) is viable and realised but is a convention,
              not a contract. It is acceptable for development and diagnostics;
              it is not accepted as the long-term integration mechanism.

OSSD-RA-D2-C  C-3 (FFI/cgo) is rejected permanently for cross-runtime
              integration. It contradicts the ratified independent-runtime
              structure (ECOS-F completes; ECOS-G/H/I consume) and would import
              Go build complexity into the Python estate.

OSSD-RA-D2-D  C-4 (Layer-2 service contracts) is the future cross-runtime
              channel, and its realisation remains AG-4-gated. What changes
              under reanalysis is the design priority: because the first real
              C-4 consumer is cross-language, the contracts must be specified
              at the wire boundary, not at Go-API ergonomics (see §6).
```

## 6. The wire-boundary requirement (new, first-order)

OSSD-01 assessed contracts against Go in-process semantics. A cross-language boundary adds a requirement class that OSSD-01 did not carry:

```text
WBR-1  Wire-stable serialisation: contract payloads must have a canonical,
       versioned serial form (the exchange plane's YAML-manifest discipline is
       the in-programme precedent).
WBR-2  Cross-language replay identity: Equivalent Inputs → Equivalent Outputs
       must hold at the wire boundary — a Python consumer replaying a captured
       exchange must be able to verify equivalence against the manifest, exactly
       as Go consumers do today.
WBR-3  Failure transparency: FOUND / NOT_FOUND / AMBIGUOUS / INVALID outcomes
       (RR-1 doctrine) must survive serialisation as explicit states, never as
       error-shaped silence.
```

Note the doctrinal fit: these requirements **strengthen** rather than strain existing doctrine. SP-4 (revision-disclosed dissemination), SP-5 (fail closed) and the replay model (R1/R2) already demand exactly this discipline in-process; WBR-1..3 extend the same discipline across the language boundary.

## 7. Answer to the Authority's framing question

```text
Q (framing):  "Go Runtime ↔ Python Runtime differs materially from
               Go Runtime ↔ Go Consumer."
Answer:       Confirmed and materialised. The difference does not change which
              surfaces are P3 or P5, and does not change the AG-4 gate. It
              changes three things:
              1) the current sanctioned channel is the exchange plane (C-1),
                 not SDK embedding — correcting OSSD-D3-B;
              2) future P5 contracts (S-1/S-2 first) must be designed to the
                 wire boundary (WBR-1..3);
              3) cross-runtime integration becomes a named primary concern of
                 the recommended posture — realised as RM-F (OSSD-RA-D3).
```

## 8. Traceability

```text
Finding:      Chorais cannot embed the Go SDK; the exchange plane is the only
              realised, contract-grade cross-runtime channel; FFI is absent and
              rejected; future contracts need wire-boundary requirements.
Evidence:     Zero cgo repo-wide; zero Chorais→Lattice coupling; internal/
              exchange YAML manifest discipline; RATIFICATION-01 tranche map;
              OSSD-D5 TR-2 exchange classification.
Determination: Cross-runtime integration justifies a different *design* outcome
              (wire-boundary contracts, RM-F layering) but not a different
              *boundary* outcome (P3/P5 membership and AG-4 unchanged).
Implication:  CRI-6 answered YES with limits; Chorais is a primary first-party
              consumer whose integration path is exchange plane now, designed
              contracts later, networked services post-WS-S.
```

# OSSD-RA-D3 — RM-F Dual-Layer Runtime Exposure Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 — Reanalysis · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. RM-F as commissioned (addendum)

```text
RM-F  Dual-Layer Runtime Exposure

  Layer 1 — Local Runtime Surfaces
    Consumers:  CLI, SDK, automation, local development, embedded runtime
                consumers
    Character:  trust-light, developer-oriented, local process, no federated
                assumptions
    Examples:   lattice registry resolve · sdk.Resolve() · sdk.Formulate() ·
                sdk.Trace()

  Layer 2 — Network Service Surfaces
    Consumers:  cross-runtime consumers, Chorais, remote callers, future
                services
    Character:  trust-aware, network-addressable, identity-aware,
                authorization-aware
    Examples:   Resolve Service · Discover Service · Formulate Service ·
                Explain Service
```

Assessment question posed by the addendum: *can Layer-2 contracts exist before WS-S trust implementation, provided trust enforcement remains incomplete and is delivered during WS-S?* — analysed in OSSD-RA-D4/D5; this document assesses RM-F as a runtime model against DM-1..18.

## 2. RM-F scored on DM-1..18

Scale of record (unchanged): SF=+2 · F=+1 · N=0 · U=−1 · SU=−2. RM-F is scored against Tranche 17 conditions, with its Layer-2 leg scored at its *designed-but-not-listening* posture (see §3) — the same convention OSSD-D11 applied to RM-C/RM-D service legs (scored at future feasible posture).

| Dimension | RM-F | Basis |
|---|---|---|
| DM-1 Alignment with current realised runtime | F | Layer 1 fully realised today; Layer 2 designed-only |
| DM-2 RegistryHub architecture alignment | SF | Layer-1 realisation = SP-2 read plane + SP-3 write plane; S-1 design-ready via RR-D2 |
| DM-3 Pathfinder architecture alignment | F | Layer-1 realised; any Layer-2 discovery contract remains bound by CF-PFR-2 reopening conditions FR-1..FR-4 |
| DM-4 Synthesis architecture alignment | SF | Layer-1 realised incl. TI-5A advisory disclosure |
| DM-5 Synaptic architecture alignment | SF | Layer-1 realised (explain/trace/impact) |
| DM-6 Tension Primitive compatibility | SF | Tension remains derivation-surface + advisory disclosure in both layers; no standalone Layer-2 posture exists or is proposed |
| DM-7 Replayability | F | Layer 1 byte-identical batteries; Layer 2 requires WBR-2 cross-language replay identity before realisation |
| DM-8 Determinism preservation | F | Layer 1 certified; Layer-2 serialisation boundary must re-certify (as RM-D's phased legs) |
| DM-9 Operator usability | SF | Layer 1 is the realised operator surface |
| DM-10 SDK usability | SF | Layer 1 includes the Go SDK leg |
| DM-11 Service usability | F | Layer 2 designed; not listening; nothing consumable over network pre-WS-S |
| DM-12 Trust dependency | F | Layer 1 zero trust dependencies; Layer 2 carries the TR-3 set, gated |
| DM-13 WS-S dependency | F | Layer-2 *realisation* gated on WS-S; Layer-2 *design* is WS-S-independent (this is the RM-F delta) |
| DM-14 Complexity | U | Adds a versioned design-artefact layer (contracts, hook interfaces, fail-closed defaults) ahead of its realisation |
| DM-15 Maintainability | F | Design layer is versioned and small; avoids post-hoc retrofit churn |
| DM-16 Deployment flexibility | SF | Layer 1 embeds/serves everywhere Go embeds; C-1 exchange extends reach to any language with file access |
| DM-17 Future Chorais integration | SF | Now scored on the corrected basis: exchange plane (realised) + wire-boundary-designed Layer-2 contracts (WBR-1..3) — not on the unsound embedding assumption |
| DM-18 Programme risk | F | Retrofit risk (Risk B) materially reduced; residual risk = premature contract freeze, mitigated by versioned design status (D6) |

**Total: 8 SF + 9 F + 0 N + 1 U = 16 + 9 − 1 = +24.**

## 3. What RM-F adds to RM-D — and what it does not

RM-F scores +24, identical to the corrected RM-D total (OSSD-RA-D1 §5). This is not a coincidence to be argued away — it is the finding:

```text
RM-F is not a new runtime posture competing with RM-D.
RM-F is RM-D with its implicit structure made explicit and disciplined:

  Layer 1 = RM-D's realised legs (CLI + SDK + automation), plus the exchange
            plane as the named cross-runtime channel (RM-E absorbed).
  Layer 2 = RM-D's future service legs, now carrying a design obligation
            (P5-D) instead of a silence, and a trust-seam obligation instead
            of an assumed post-hoc retrofit.
```

Determination of record:

```text
OSSD-RA-D3-A  RM-F is ADOPTED as the structuring discipline of the recommended
              posture. The recommended runtime model of record becomes:
              "RM-D phased, structured as RM-F dual-layer."

OSSD-RA-D3-B  The RM-F delta over RM-D is normative, not numeric:
              (i)  Layer-2 contracts may be DESIGNED before WS-S (P5-D layer;
                   OSSD-RA-D4/D5) — closing the Risk-B retrofit window;
              (ii) Layer-2 realisation remains AG-4/WS-S-gated without
                   exception;
              (iii) the exchange plane is the named Layer-1 cross-runtime
                   channel (correcting the D3-B embedding assumption).

OSSD-RA-D3-C  No surface moves between P3 and P5 under RM-F. Layer structure is
              a within-P5 design/realisation distinction (P5-D vs P5-R), not a
              reclassification. Outcome D (revised P3/P5 boundary) is NOT
              adopted — see OSSD-RA-D6.
```

## 4. Comparison at corrected totals

| Model | Corrected total | Role of record |
|---|---|---|
| RM-B (SDK-centric) | +28 | Realised leg; insufficient alone (DM-9 U-class: operators do not embed; DM-17 basis corrected in D1/D2) |
| **RM-D as RM-F** | **+24** | **Recommended posture — dual-layer structured, phased** |
| RM-A (CLI-centric) | +23 | Realised leg; insufficient alone (DM-17) |
| RM-E (exchange-mediated) | +15 | Absorbed into RM-F Layer 1 as the cross-runtime channel; retained as deployment posture (air-gapped) |
| RM-C (service-oriented primary) | −10 | Rejected as primary — unchanged |

The numeric lead of RM-B over RM-D/RM-F is acknowledged and does not alter the recommendation: RM-B's advantage is bought by its Go-consumer assumption, which this reanalysis has verified unsound for the ratified consumer set, and by its DM-9 deficit (operator surfaces cannot be embedded). RM-F retains RM-D's realised legs *and* adds the cross-runtime design discipline.

## 5. Traceability

```text
Finding:      RM-F scores +24 on the published scale and method; identical to
              corrected RM-D; the delta is the P5-D design obligation and the
              named cross-runtime channel.
Evidence:     §2 matrix (consistent scale); OSSD-RA-D1 §5 corrected totals;
              OSSD-RA-D2 channel determinations.
Determination: RM-F adopted as the structuring discipline of the recommended
              posture; no P3/P5 reclassification; RM-C remains rejected.
Implication:  The Authority's RM-F requirement is satisfied as an adoption of
              structure rather than a replacement of posture — the least
              disruptive outcome that still answers the dual-runtime reality.
```

# OSSD-RA-D4 — Doorway Analysis: Doors vs Locks (Q-1..Q-6 · CRI-1..CRI-6)

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 — Reanalysis · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Definitions of record (Doorway Principle, as commissioned)

```text
DOOR   Contract + transport definition + authentication hook + authorization
       hook + audit hook — without a completed trust implementation behind it.

LOCK   Trust enforcement realisation (identity, authentication, authorization,
       RBAC, secrets, keys, encryption, federation, governance enforcement).

DOOR-HANGING  Transport instantiation: creating the listening/accepting surface
              that makes a door passable.

DEFAULT-LOCKED  A door whose hooks fail closed — deny/reject until locks are
                installed by WS-S.
```

The Authority's question is not whether trust may be bypassed (it may not) but whether the programme may build doors now and install locks during WS-S.

## 2. The three commissioned options, evaluated

### Option A — build neither until WS-S (the implicit OSSD-01 posture)

- Preserves SP-5 trivially; zero surface; zero AG-4 engagement.
- Carries Risk B in full: with ECOS-G/H/I ratified, deferring all contract design means Chorais integration patterns emerge implementation-driven, and trust becomes retrofitted rather than designed-in.
- Verdict: safe but no longer cost-free. The retrofit window is now scheduled, not hypothetical.

### Option B — build the doors now, reserve the lock interfaces, install locks during WS-S

- **Raw Option B (doors passable, permissive stubs) is rejected**: a permissive or pass-through trust stub is an open door — it creates the exact Risk-A exposure (weak trust posture, governance exposure, unauthorised access) and violates SP-5 Fail Closed. A door with no lock is not a door; it is a hole. (Full stub taxonomy: OSSD-RA-D5.)
- **Refined Option B is viable**: build doors as **versioned design artefacts** (typed contracts, transport definitions, hook interfaces) with **fail-closed reference defaults** (default-locked), defer door-hanging (transport instantiation) and lock installation to WS-S. Nothing listens; nothing accepts; every seam denies by default.
- Verdict: **adopted in refined form** — "design doors now; hang doors at WS-S entry; install locks during WS-S; doors default-locked until locks exist."

### Option C — build and harden everything during WS-S

- Carries Risk B with no design lead-time; contracts would be invented under WS-S implementation pressure against already-emerging Chorais integration patterns.
- Verdict: rejected as the sole posture; retained as the posture for transport realisation even under refined Option B.

## 3. Q-1 .. Q-6 (Authority's investigation questions)

```text
Q-1  Can service contracts exist without network listeners?
     YES — verified programme precedent. The Resolution Contract (RR-D2) is an
     accepted contract-as-design artefact with no listener; OSSD-D6 catalogued
     S-1..S-9 as analysis without AG-4 consequence. Contracts are types and
     specifications; listeners are transport realisation. The two are
     separable, and the separation is already accepted doctrine.

Q-2  Can identity hooks exist before identity providers?
     YES — as interfaces with fail-closed defaults (a RejectAll authenticator
     reference implementation). No identity provider is consumed, none is
     simulated as present, and no identity claim is accepted. The hook defines
     WHERE identity will enter; WS-S defines WHAT enters.

Q-3  Can authorization interfaces exist before authorization logic?
     YES — an Authorizer seam with a DenyAll default. Deny-by-default is not a
     stub authorization policy; it is the absence of one, explicitly typed.
     No RBAC is realised or implied.

Q-4  Can service boundaries be formalised before trust boundaries?
     YES — with a binding condition: the formal boundary must INCLUDE the
     trust seams (hooks as part of the contract), or the seam itself becomes
     the retrofit. A boundary designed without a principal/authz/audit seam is
     not door design; it is a door drawn without a frame.

Q-5  Would defining contracts now reduce future WS-S implementation risk?
     YES, conditionally. WS-S would implement enforcement against typed seams
     instead of inventing both enforcement and seam simultaneously. The
     condition: contracts must derive from accepted artefacts (RR-D2 contract
     model, OSSD-D6 catalogue S-1/S-2 first) and carry versioned design status.
     Otherwise the counter-risk (premature contract freeze — designing doors
     to the wrong aperture) replaces the retrofit risk it removes.

Q-6  Does Chorais↔Lattice integration justify a different outcome than
     external-application service exposure?
     YES, with limits. Chorais is a first-party, ratified, scheduled consumer
     (ECOS-G/H/I) — not speculative surface. This justifies designing C-4
     contracts to the wire boundary now (WBR-1..3, D2 §6). It does NOT justify
     early listening, permissive stubs, or AG-4 relief: Chorais's current
     sanctioned channel is the exchange plane (C-1), and its future channel
     realisation waits for WS-S like any other networked surface.
```

## 4. CRI-1 .. CRI-6 (addendum reassessment questions)

```text
CRI-1  Can service contracts be defined before trust implementation?
       YES — as versioned design artefacts (P5-D), derived from accepted
       contract models. Realisation (P5-R) remains post-WS-S.

CRI-2  Can transport boundaries be defined before trust implementation?
       YES — transport DEFINITION (wire form, serialisation, failure states)
       is design; transport INSTANTIATION (listeners, accepting sockets) is
       realisation and remains gated. WBR-1..3 make the definition
       cross-language grade.

CRI-3  Can identity entry points exist before identity providers?
       YES — as typed seams with fail-closed defaults (Q-2).

CRI-4  Can authorization interfaces exist before authorization logic?
       YES — deny-by-default typed seams (Q-3).

CRI-5  Can audit interfaces exist before governance realisation?
       YES — an AuditSink seam is definable as an interface now; nothing
       emits to it in WS-G because nothing listens and nothing decides. The
       seam reserves the audit obligation; Governance Stewardship realisation
       (WS-S-routed) fills it. Note: the in-band governance plane needs no
       principal today (D8 finding stands); the seam exists for the future
       service boundary only.

CRI-6  Does Chorais↔Lattice integration justify a different outcome than
       generic future external consumers?
       YES with limits — see Q-6.
```

## 5. AG-4 compatibility of refined Option B

AG-4 gates P5 service interfaces until Trust Fabric posture exists. Refined Option B creates:

```text
  no listener          (verified: zero network surface added)
  no accepting socket  (nothing instantiated)
  no runtime trust consumption (hooks are interfaces; defaults deny)
  no write path        (P5-D artefacts are design objects)
```

AG-4 gates *realisation*. Contract *design* is already accepted programme practice (RR-D2; OSSD-D6 catalogue; this reanalysis itself). Determination:

```text
OSSD-RA-D4-A  Refined Option B (design doors now, default-locked; hang doors
              and install locks during WS-S) is VIABLE and RECOMMENDED.

OSSD-RA-D4-B  Raw Option B (permissive/pass-through stubs) is REJECTED: it
              violates SP-5 Fail Closed and manufactures Risk A.

OSSD-RA-D4-C  Option C as sole posture is REJECTED for the ratified dual-
              runtime programme; its transport-realisation half is RETAINED
              as the WS-S entry posture.

OSSD-RA-D4-D  AG-4 is preserved without amendment. WS-S ownership of trust
              realisation is preserved without amendment. The Doorway
              Principle operates entirely inside the existing authority
              structure: WS-G may design seams; only WS-S may open them.
```

## 6. Traceability

```text
Finding:      All six Q questions and all six CRI questions answer YES in their
              designed (non-realised) form; the viable architecture is refined
              Option B with fail-closed defaults.
Evidence:     RR-D2 contract-as-design precedent; OSSD-D6 catalogue; SP-5
              doctrine; D5 trust classifications; D2 channel analysis; zero
              listener verification.
Determination: Doors may be designed in WS-G; doors may be hung only at WS-S;
              locks are WS-S property. Default-locked preserves SP-5 at every
              intermediate state.
Implication:  The Authority's requested viability question is answered
              affirmatively with a concrete, doctrine-compliant architecture —
              contract design now, enforcement behind typed seams later,
              nothing listening in between.
```

# OSSD-RA-D5 — Trust Interface Assessment: Hooks, Stub Taxonomy and SP-5

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 — Reanalysis · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

May future service contracts expose Authentication, Authorization, Audit and Principal interfaces as Stub / Permissive / Pass-Through / No-Op implementations during WS-G, while actual trust enforcement is reserved to WS-S?

## 2. Stub taxonomy adjudication

The four stub classes commissioned by the addendum are not equivalent. Adjudicated against SP-5 Fail Closed (binding RegistryHub guidance), OSSD-D5 (write contracts TR-3 even locally), and the governance boundary:

| Class | Meaning | Verdict | Basis |
|---|---|---|---|
| **Permissive** | Allow-all authorisation; accept-all authentication | **REJECTED** | An allow-all stub is an open lock. It manufactures Risk A (unauthorised access, governance exposure) at the exact seam designed to prevent it, and contradicts SP-5. A permissive seam that later "becomes strict" is the definition of retrofitting trust. |
| **Pass-Through** | Claims accepted unverified; identity forwarded as-is | **REJECTED** | Same exposure class as permissive, with the added defect that unverified claims would flow into audit surfaces — poisoning future evidence chains. |
| **No-Op** | Interface present; implementation does nothing | **QUALIFIED — admissible only as no-op-DENY** | A no-op authorisation that denies, a no-op authentication that rejects: this is the absence of trust policy, explicitly typed and explicitly fail-closed. A no-op that *allows* is permissive by another name and is rejected under that class. |
| **Stub** | Typed interface + minimal reference implementation | **QUALIFIED — admissible as fail-closed reference default** | Permitted as: interface + DenyAll/RejectAll reference implementation + explicit design-version status. Forbidden as: a behavioural shortcut that skips the seam or simulates trust presence. |

Governing rule of record:

```text
Every trust seam shipped before WS-S must fail closed.
A seam that cannot fail closed must not exist.
```

This rule is not new doctrine — it is SP-5 extended to a surface class that did not previously exist (future service boundaries) and is exactly the discipline the runtime already applies to unknown references, invalid identifiers and ambiguous resolution.

## 3. Trust seam inventory of record (Layer-2 entry points)

Four seams, exactly as commissioned by the addendum — no more:

```text
TS-1  Principal seam
      PrincipalContext / PrincipalResolver — WHERE a principal identity enters
      a service call. Fail-closed default: anonymous/unresolved principal is
      unusable for any gated operation.

TS-2  Authentication seam
      Authenticator — verifies credential evidence to a principal.
      Fail-closed default: RejectAllAuthenticator.

TS-3  Authorization seam
      Authorizer — principal × operation × resource → allow/deny decision.
      Fail-closed default: DenyAllAuthorizer.

TS-4  Audit seam
      AuditSink — receives decision + evidence events at the boundary.
      Fail-closed posture in WS-G: nothing emits (nothing listens, nothing
      decides). The seam reserves the audit obligation for Governance
      Stewardship realisation (WS-S-routed per RESCOPING).
```

Deliberately **excluded** from the WS-G seam inventory:

```text
Federation seam   — federated trust is WS-S-owned doctrine (routed to the
                    future tranche structure). Designing a federation hook now
                    would pre-empt WS-S doctrine before WS-S exists. The
                    Authenticator/Authorizer seams are the extension points a
                    future federation layer would sit behind; no separate
                    federation interface is defined in WS-G.

Identity provider — providers are WS-S realisations; the Principal seam is the
                    entry point, not the provider.
```

## 4. Interaction with accepted doctrine — verified preserved

```text
SP-5 Fail Closed            strengthened: the fail-closed rule extends to the
                            seam layer (§2 governing rule).
SP-2 Stateless Read Plane   unaffected: seams sit at future service
                            boundaries, not in the read plane.
C-3 Governance Boundary     preserved: no governance outcome is coupled to any
                            seam (nothing listens, nothing decides in WS-G).
ADR-0160 / Tension          untouched: no tension seam exists — Tension is not
                            a service surface and never becomes one (S-6
                            rejection stands; RM-F Layer-2 examples contain
                            no tension service).
Discovery Influence         untouched: no Pathfinder behaviour is defined or
                            implied by any seam; CF-PFR-2 reopening conditions
                            continue to bind any discovery contract.
C-4 LRV Protection          untouched: no LRV surface is created or modified.
```

## 5. Placement and authority boundary of P5-D artefacts

This reanalysis is analysis-only: **no code is created, no package created, no interface compiled.** Determination of record:

```text
OSSD-RA-D5-A  The seam set of record is TS-1..TS-4 with the §2 governing rule
              (fail-closed or absent).

OSSD-RA-D5-B  Federation and identity-provider interfaces are NOT defined in
              WS-G; they are WS-S realisations behind TS-1/TS-2.

OSSD-RA-D5-C  If the Authority accepts the P5-D design layer (OSSD-RA-D6,
              OSSD-RA-2), the realisation of TS-1..TS-4 as typed design
              artefacts requires its own commission with its own placement
              determination — placement is not decided here, and this
              reanalysis creates no package.
```

## 6. Traceability

```text
Finding:      Permissive and pass-through trust stubs are incompatible with
              SP-5 and manufacture Risk A; no-op-DENY and fail-closed stub
              defaults are admissible; four seams (Principal, Authentication,
              Authorization, Audit) constitute the complete Layer-2 trust
              entry-point set; federation is deliberately deferred.
Evidence:     SP-1..SP-6 RegistryHub guidance; OSSD-D5 TR-3 write contracts;
              OSSD-D8 governance interaction; ADR-0160; CF-PFR-2 conditions;
              zero-listener verification.
Determination: Trust entry points CAN be established before trust
              implementation — as fail-closed typed seams only. Trust entry
              points CANNOT be established as permissive/pass-through surfaces
              under any authorised outcome.
Implication:  The Authority's Outcome C is admissible in exactly one form:
              fail-closed seams. This is the concrete trust-interface answer
              behind the Doorway determination of OSSD-RA-D4.
```

# OSSD-RA-D6 — Retrofit Risk, Required Determinations and Outcome of Record

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 — Reanalysis · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Competing risks, evidenced

### Risk A — create service surfaces prematurely → weak trust posture

Evidence basis: OSSD-D5 (every networked surface is TR-3), OSSD-D8 (P5 creates all six trust dependencies), SP-5.

Mitigation under the recommended architecture (refined Option B): near-total. No transport is instantiated, nothing listens, every seam fails closed (D5 governing rule). Risk A survives only as **contract-freeze risk** — doors designed now may be designed to the wrong aperture. Mitigation for that residual: P5-D artefacts carry explicit versioned design status, derive from accepted models (RR-D2, OSSD-D6 catalogue), and are amendable until door-hanging. Design freeze is deferred until realisation authorisation.

### Risk B — defer service definitions entirely → retrofit; integration becomes implementation-driven

Evidence basis — Risk B is no longer hypothetical; three concrete instances are on record:

```text
RBE-1  OSSD-D3-B itself: the "Chorais via SDK embedding" assumption was an
       integration pattern assumed from Go-consumer habits and did not survive
       contact with the cross-language reality (D1 §4). This is a retrofit
       event — discovered before it became load-bearing only because the
       Authority requested this reanalysis.

RBE-2  Ratified schedule pressure: ECOS-G (Content Providers), ECOS-H (Data &
       Flow) and ECOS-I (Cross-System Trust Expansion) are ratified successors
       with Chorais↔Lattice consumption as their operating premise. Deferring
       all contract design means those tranches inherit whatever seams the
       WS-S implementation happens to produce, under implementation pressure.

RBE-3  Design anchors already exist and would otherwise be reconstructed
       post-hoc: the accepted Resolution Contract (RR-D2), the S-1..S-9
       catalogue, the TR matrix and the exchange-plane serialisation
       discipline.
```

### Balance of record

Risk A is mitigated to a versioned, amendable residual; Risk B is evidenced, scheduled and currently unmitigated except by this reanalysis. **Refined Option B is the risk-minimising posture.** Raw Option B (permissive stubs) converts the solution into Risk A and is rejected (D5).

## 2. Required determinations — OSSD-RA-1 .. OSSD-RA-5

```text
OSSD-RA-1  Should service contracts remain entirely deferred?
           NO — design deferral is unnecessary and now evidenced as costly
           (Risk B). Realisation deferral STANDS without exception: P5-R
           (transport instantiation, listeners, enforcement) remains
           AG-4/WS-S-gated.

OSSD-RA-2  Should service contracts be defined now and implemented later?
           YES — the P5-D design layer is recommended: versioned contract
           designs (S-1 Resolve and S-2 Query/Enumerate first, per OSSD-D6
           sequencing), transport definitions (WBR-1..3), and the TS-1..TS-4
           fail-closed trust seams, all as design artefacts with no runtime
           exposure. Requires its own commission; nothing is created by this
           reanalysis.

OSSD-RA-3  Should service contracts and transport boundaries be realised now
           with permissive trust placeholders?
           NO as posed — permissive placeholders are rejected (D5 §2). The
           admissible variant is: transport boundaries DEFINED now (WBR-1..3),
           with fail-closed (no-op-DENY) seams, and no instantiation. Realised
           surfaces with permissive trust do not exist under any authorised
           outcome.

OSSD-RA-4  Would the proposed approach reduce future retrofit risk?
           YES — conditionally. It converts Risk B (retrofit) into the
           bounded, amendable contract-freeze residual (§1), provided P5-D
           artefacts derive from accepted contract models and carry versioned
           design status. Unconditional claims are not made: a badly designed
           door is its own retrofit.

OSSD-RA-5  Does the approach preserve AG-4, WS-S ownership, governance
           routing and Trust Fabric ownership?
           YES — verified point by point:
           · AG-4 gates realisation; P5-D is design (Q-1 precedent: RR-D2);
             no listener, no socket, no accepting surface is created.
           · WS-S ownership: WS-S designs nothing here and loses nothing —
             it implements enforcement behind seams it did not have to
             invent, which accelerates rather than pre-empts it.
           · Governance routing: Governance Stewardship remains WS-S-routed
             (RESCOPING); the audit seam (TS-4) reserves the obligation
             without exercising it.
           · Trust Fabric ownership: federation and identity providers are
             explicitly NOT defined in WS-G (D5 §3 exclusions).
```

## 3. Outcome of record

Against the Authority's authorised outcome space:

```text
Outcome A  OSSD conclusions remain unchanged ......... PARTIALLY ADOPTED
           Trust dependency, NR posture, P3/P5 membership, AG-4, and the
           rejection of service-primary postures all stand (D1 §6).

Outcome B  Service contracts may be introduced before WS-S; listeners
           remain gated ..................................... ADOPTED (DESIGN)
           Contracts may be DESIGNED before WS-S (P5-D); listeners remain
           gated without exception.

Outcome C  Trust entry points may be established before trust
           implementation ................................... ADOPTED (RESTRICTED)
           In exactly one form: fail-closed typed seams TS-1..TS-4 as design
           artefacts. Permissive/pass-through forms are rejected.

Outcome D  Cross-runtime integration justifies a revised P3/P5 boundary
           ................................................... NOT ADOPTED
           No surface moves class. What changes is that P5 acquires a
           design sub-layer (P5-D) ahead of its realisation sub-layer
           (P5-R), and Chorais↔Lattice becomes a named primary concern of
           the recommended posture (RM-F structuring, D3).
```

**Composite determination: the viable architecture the Authority asked about EXISTS, and is of record:**

```text
WS-G   designs   contracts (wire-boundary grade, WBR-1..3)
                 transport definitions
                 trust entry points (TS-1..TS-4, fail-closed)
                 versioned design status, no runtime exposure

WS-S   implements  identity, authentication, authorization, RBAC, secrets,
                   keys, encryption, federation, governance enforcement —
                   behind the seams WS-G typed

Between:          nothing listens. Every door is default-locked.
```

## 4. Recommended next activity (not self-executed)

If the Authority accepts the P5-D layer, the natural next commission is a contract-design investigation, suggested shape:

```text
AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01
  Scope:    S-1 Resolve + S-2 Query/Enumerate wire-grade contract designs
            (P5-D), transport definitions per WBR-1..3, TS-1..TS-4 seam
            specifications with fail-closed reference defaults.
  Excluded: transport instantiation, listeners, enforcement, federation,
            identity providers, governance realisation — all WS-S-gated.
  Binding:  ADR-0160 (no tension contract), CF-PFR-2 FR-1..FR-4 (discovery
            contracts), RR-1..RR-8 resolve doctrine, SP-1..SP-6, AG-4,
            C-1..C-4 boundaries.
```

No execution authority is assumed by this reanalysis. The executor awaits the disposition.

## 5. Impact statement on OSSD-01 of record

```text
UNCHANGED : D4 (P3/P5 membership), D5 (trust dependencies), D6 (catalogue
            sequencing), D7 (NR-1), D8 (governance interaction), D9
            (readiness), D10 (phased strategy structure).
REFINED   : D10's RM-D recommendation — now "RM-D phased, structured as RM-F
            dual-layer" with the exchange plane as named cross-runtime channel
            and a P5-D design layer ahead of P5-R.
CORRECTED : D3-B (Chorais served by SDK embedding — unsound; exchange plane is
            the channel of record); D11 DM-17 scoring basis for RM-B/RM-A.
DISCLOSED : D11 §2 arithmetic defect (D1 §5) — totals do not reproduce from
            published cells; ranking implications stated; correction reserved
            to the Authority at disposition.
```

## 6. Traceability

```text
Finding:      Risk B is evidenced (RBE-1..3) and scheduled; Risk A is mitigable
              to a versioned residual; the viable architecture is refined
              Option B with a P5-D layer; Outcomes B and C are admissible in
              restricted form; Outcome D is not adopted.
Evidence:     OSSD-RA-D1..D5; RATIFICATION-01; RR-D2; OSSD-D5/D6/D8/D11; zero-
              listener verification.
Determination: OSSD-RA-1 NO-with-realisation-deferral · OSSD-RA-2 YES ·
              OSSD-RA-3 NO-as-posed/fail-closed-variant-admissible ·
              OSSD-RA-4 YES-conditional · OSSD-RA-5 YES-verified.
Implication:  ECOS-G/H/I inherit typed, versioned, fail-closed seams and
              wire-grade contract designs instead of post-hoc integration
              patterns — the retrofit window is closed by design rather than
              by luck, and every authority boundary of record remains intact.
```
