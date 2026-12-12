# UT-D1 — Understanding Tension Design

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Can unresolved opposing influence between understandings be derived and surfaced as Understanding Tension — through Synthesis, Understanding Formation, Understanding Divergence and Replay Identity — while remaining advisory, replayable, reconstructable and non-authoritative, without amending ADR-0160, Tension Doctrine, Understanding Doctrine or Replay Doctrine?

## 2. Design of record

Understanding Tension is realised as a **derivation provider inside the Synthesis Service** (`internal/synthesis/tension.go`, 449 lines of the Lattice runtime `github.com/chorais/lattice`), extending the already accepted tension plane (`internal/tension`) with a third axis.

### 2.1 Placement (TDI-D3 §4 conformance)

| Element | Placement | Justification of record |
|---|---|---|
| Derivation provider | `internal/synthesis` | Understanding formation is Synthesis stewardship; divergence of record is observable only where formation outputs live (TDI-D3 §4) |
| Axis extension | `internal/tension` (additive) | `AxisUnderstanding`, `DriverUnderstandingDivergence` and the `understanding:` side prefix extend the plane namespace only — no relationship-tension semantics touched |
| Disclosure surface | `cmd/lattice` (`synthesis tension`) | Read-only CLI disclosure per UT-5; the existing `synthesis run -tension` TI-5A block is untouched |

### 2.2 The two derivation passes

`DeriveUnderstandingTensionSignals` walks the admitted understanding estate in two passes:

1. **Formation-scope pass** — understandings sharing a declared formation scope (the `reasoning-goal` replay pin) are grouped under scope `ECOS-UNDERSTANDING-SCOPE:<goal>`; distinct divergence digests within a group signal competing understandings.
2. **Recorded-opposition pass** — explicit `conceptual-opposition` markers (Metadata key, string or sequence-of-strings) produce pairwise assessments over class-qualified pair scopes `ECOS-UNDERSTANDING:<idA>->ECOS-UNDERSTANDING:<idB>` (sorted, deduped by unordered pair so mutual declarations A↔B yield one assessment, never two).

### 2.3 Versioned constants (replay discipline)

| Constant | Value | Role |
|---|---|---|
| `UnderstandingDerivationRevision` | `tension-derivation-r1` | Policy revision pin; assessment and replay must agree |
| `UnderstandingTensionStage` | `synthesis.tension` | Provenance stage of record |
| `UnderstandingDivergenceWeight` | `0.6` | Uniform canonical weight — every contributor carries the same weight; band resolution rides the accepted `tension.BandFor` ladder (2-way canonical: 0.6 → HIGH) |
| Opposition marker key | `conceptual-opposition` | Metadata carriage, disclosed verbatim, never fabricated |

No wall-clock, no randomness: the derivation is a pure function over estate bytes plus these versioned constants.

### 2.4 Fail-closed behaviour (UTT-N battery)

Every malformed condition produces a **typed refusal or a no-contributor outcome** — never a guess, never a silent pass:

- unknown driver, unknown axis side or empty discriminator → matrix refusal (`tension.ValidateSide` / driver-of-record enforcement);
- missing, non-string or empty `reasoning-goal` pin → typed refusal (formation scope cannot be assumed);
- malformed opposition marker (wrong type, empty string) → typed refusal;
- opposition marker naming a non-existent understanding → typed refusal (no fabricated targets);
- opposition between equal divergence digests → no contributors (divergence of record governs);
- superseded understanding (Supersedes chain) → excluded from derivation entirely (UTT-N5; IPD-PD-10 — historical truth is preserved forever and disclosed, current truth alone is served).

### 2.5 Scope discipline

The design realises exactly the authorised scope: derivation, divergence analysis, replay integration, read-only disclosure surfaces and lineage interaction. It introduces **no** governance tension, trust fabric, authorisation, identity, mesh, distributed registry, service contracts, service realisation or relationship-tension change. The may-not-modify list (Registry Resolve, Discovery, Relationship Tension, Trust Seams, Service Contracts, ADR-0160, Tension/Understanding/Replay doctrine) is untouched — the tension-plane extension is purely additive to the accepted namespace.

## 3. Finding / Evidence / Determination / Implication

- **Finding**: the design answers the commission's core question affirmatively at design level — divergence of record between understandings is derivable, classifiable and disclosable while remaining advisory.
- **Evidence**: `internal/synthesis/tension.go`; design conformance cited to TDI-D3 §4, TDI-D6 Input 6, ADR-0160 §5 and §7, UT-1..UT-6.
- **Determination**: the design of record is complete and implementation-shaped; the realisation and its acceptance battery are reported in UT-D8 and UT-D9.
- **Implication**: the final unrealised derivation surface of the accepted Tension doctrine is now realised; WS-G capability work narrows to the DP-1..DP-6 documentation-preservation obligations.

## 4. Determination

Understanding Tension is designed and realised under this commission as specified above. The disclosure, replay, lineage and advisory-integrity guarantees are evidenced in UT-D4, UT-D5, UT-D6 and UT-D7. The SDK surface remains deferred under the standing P3-D3 deferral posture — no tension SDK surface exists, and none is required by this commission (UT-G5 evidence is CLI + replay disclosure).
