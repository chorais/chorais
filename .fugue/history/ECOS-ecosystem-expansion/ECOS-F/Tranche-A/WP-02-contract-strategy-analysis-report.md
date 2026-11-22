# ECOS-F Tranche A — WP-02
# Contract Strategy Analysis Report

```text
Work Package:        WP-02 — Contract Strategy
Status:              CLOSED (analysis and design only — WP-02-AC9)
Date:                2026-11-18
Authority basis:     TA-01 D-6 (WP-02 authorised); TA-01 D-4 (charter,
                     incl. §WP-02 sketch); TA-R1 (Go; contract-first
                     testing; deterministic regeneration gate per PD-05)
Deliverables:        D-1 (this report); D-2…D-7 (§9, §10 below)
Analyses:            A-1…A-6 (§3…§8)
Acceptance:          WP-02-AC1…AC10 verified (§11)
Success criteria:    SC-1…SC-5 verified (§12)
Registry impact:     NONE (R-2) — Tranche A analysis record; no
                     register, ADR or PSU surface amended
Architecture impact: NONE — no ADR, PSU or IA surface amended; this
                     report ratifies implementation strategy only,
                     under ADR-0140's own allocation of authority
```

---

## 1. Purpose

This report determines the authoritative contract strategy for the Lattice
implementation: the source of truth for contracts, the representation of
contracts in the Go implementation, generation, validation, versioning,
fixtures, and provider compatibility. It disposes every objective (O-1…O-7)
and required analysis (A-1…A-6) of the WP-02 execution directive
(`Tranche-A/WP-02-contract-strategy-execution-directive.md`).

It creates no architecture. Every recommendation below is an application of
authority already ratified — principally ADR-0140 (Canonical Lattice Object
Schema) and the Technology Selection Analysis Report — not an amendment to
either (WP-02-AC8).

## 2. Inputs

| Source | Locator | Use |
|---|---|---|
| ADR-0140 Canonical Lattice Object Schema | `docs/adr/ADR-0140-canonical-lattice-object-schema.md` — D-1…D-11; AP-1…AP-10; Non-Goals; Consequences C-1…C-5; Risks R-1…R-6; Alternatives AR-1…AR-6; Follow-On F-4; ACA-09 D-6 annotation (F-F extension) | Sole contract authority |
| Technology Selection Analysis Report | `ECOS-F/technology-selection-analysis-report.md` — §2 (PD-01 caveats), §5 (PD-04), §7 (decision summary; TSD-1/2/3; TS-F-08) | Implementation findings consumed |
| ECOS-F Tranche A Charter | `ECOS-F/ECOS-F-TRANCHE-A-charter.md` — §WP-02 sketch (Go contract types + provenance header; regeneration gate; error taxonomy) | Direction already sketched by the approved charter |
| ACA-10 Resolution Failure Doctrine | `ECOS-F/ECOS-F-ACA-10-resolution-failure-doctrine-ar-02-authority-determination.md` — D-4, D-5, D-6 | Degradation-discipline constraint on error taxonomy |
| IA-01 Persistence Contract | `ECOS-F/implementation-architecture/IA-01-persistence-contract.md` | Provider-capability surface for A-5 |
| WP-02 Execution Directive | `Tranche-A/WP-02-contract-strategy-execution-directive.md` | Tasking (verbatim) |

---

## 3. A-1 — Contract Authority Analysis (D-2 deliverable, O-1)

### 3.1 The authority chain already ratified

ADR-0140 D-1 fixes the authority chain, and this strategy must not disturb
it:

```text
Semantic ADRs (ADR-0115…0139 + ACA-09 grants)
  ↓  derivation rule D2-1 (responsibility tables consumed verbatim)
Canonical Lattice Object Schema (ADR-0140) — sole contract authority
  ↓  post-ratification obligation F-4 / Determination 11
Canonical Contract Register — one contract per inventory class
  (F-A…F-E per D-2; F-F per ACA-09 D-6 annotation)
  ↓  mechanical generation
Runtime Representation (implementation layer)
```

Three properties of this chain are decisive for the strategy:

1. **The Register is a derived artefact with no authority beyond the
   record** (D-11; risk R-3 mitigation): "a divergence between Register and
   record resolves to the record."
2. **Field-level types are fixed only by the Register** (Consequence C-5:
   "the abstract type vocabulary defers precision… until the Register fixes
   per-field types"). Until the Register exists (WP-04, CC-2), the contract
   architecture is "authoritative but not yet field-level operational".
3. **No successor or implementation may fork a contract locally** (S-4):
   "a successor requiring a contract change records the requirement and
   routes it to amendment, never forks the contract locally."

### 3.2 Recommendation — the authoritative contract form

The single authoritative contract representation is:

```text
RECOMMENDATION (D-2 / O-1)

Contract authority rests, at every level, in the ratified corpus —
ADR-0140 as the schema record, with the Canonical Contract Register as
its derived field-level expression (F-4, CC-2, WP-04).

Within the Go implementation, the contract artefact of record is the
generated Go contract type set, generated deterministically from the
Canonical Contract Register, each generated file carrying a provenance
header citing its source (register entry + owning ADR-0140
determination) and the generation tool + version.

Hand-editing a generated contract type is prohibited; contract change
enters only through ADR-0140/register amendment and regeneration.
```

This is exactly the direction the approved charter sketched for WP-02
("contract representation (Go types + provenance header), generation
approach (deterministic regeneration gate per PD-05)") — this report
elaborates and fixes it. It is an implementation-layer posture: ADR-0140
D-3 allocates runtime representation to the implementation layer, and AP-8
confirms ADR-0140 selects no implementation technology — so adopting Go
types here requires no architectural amendment (WP-02-AC8) and binds only
the Go implementation (TA-R1, TA-R2: Lattice independence preserved; the
contract layer is format-neutral per D-9 M-1 and could be regenerated into
any other language without contract change).

### 3.3 Why the alternatives were not selected (WP-02-AC2)

| Candidate | Verdict | Grounds |
|---|---|---|
| **JSON Schema as authority** | Rejected as authority; admissible as a *derived* validation artefact later | AB-06 and AP-8: no format may be mandated or load-bearing for contract structure; AR-6 rejects executable/technology-bound contract formats ("executable contract formats fuse the schema to a technology"). A JSON Schema surface can be *generated* as a non-authoritative validator/documentation aid under the generation strategy (§4), never authored as the source |
| **YAML schema as authority** | Rejected | YAML is the *current serialisation posture only* (D-7 Y-1: "explicitly replaceable"; D-9 M-5: replacement is an authority act that touches the posture, never the contracts). Y-2: "no YAML mechanism is ever load-bearing for contract structure or meaning". Making YAML the contract authority would invert D-7 and re-run AP-3 (YAML As Permanent Commitment) |
| **Hand-authored Go types as independent authority** | Rejected | This forks contract authority into the implementation, violating S-4 (no local forking) and re-creating risk R-1 (schema–corpus drift) with no detection mechanism. Derivation discipline (D2-1) requires every contract to cite a ratified source; hand-authored types cannot satisfy this |
| **Hybrid (YAML/JSON Schema source-of-truth + generated Go)** | Rejected as authority; partially adopted as *derivation targets* | Any format-authored source file reintroduces a second editable contract surface; the Register (derived from ADR-0140) is the only sanctioned field-level artefact, and it is itself non-authoritative beyond the record (D-11). Format files may be *generated from* the Register (§4) but never authored as sources |

**Residual authority position (SC-1):** exactly one editable contract
source exists — the ratified corpus, expressed field-level by the Canonical
Contract Register; every other contract artefact in the repository is
generated and provenance-stamped. Contract drift is detectable by the
regeneration gate (§4).

---

## 4. A-2 — Generation Analysis (D-3 deliverable, O-2)

### 4.1 Generated artefact set

From each Canonical Contract Register entry, generation produces:

```text
G-1  Go contract types        the runtime representation of the
                              contract (D-3 layer: implementation);
                              structurally faithful to the register
                              entry — field names verbatim (Y-4),
                              abstract-type vocabulary realised per
                              D-3, reference typing per D-4 IR-1…IR-8,
                              closed enumerations per D-6

G-2  Go contract validator    the structural-layer validator (D-5
                              layer 1 only — see §5)

G-3  Serialisation codecs     canonical YAML encode/decode per the
                              D-7 profile (deterministic key order,
                              scalar forms; Y-3 prohibited constructs
                              rejected on decode)

G-4  Contract documentation   non-authoritative, generated; never
                              consumed as contract authority

G-5  Fixtures                 conformant + negative fixtures per
                              D-10 T-1 (mechanical derivation; §8)
```

### 4.2 Provenance discipline

Every generated artefact carries a machine-checkable provenance header:

```text
source:        Canonical Contract Register entry ID
owning record: ADR-0140 (+ the determinations the entry derives from,
               incl. ACA-09 D-3/D-4/D-5 grants for F-F classes)
register rev:  the register revision the artefact was generated at
generator:     tool identity + version
generated-at:  timestamp
```

The header is what makes S-4 and R-1 mechanically enforceable: an
implementation artefact that cannot state its derivation is defective by
inspection.

### 4.3 The regeneration gate

Per PD-05 and the charter sketch:

```text
regenerate all artefacts from the Canonical Contract Register
  → diff generated output against committed sources
  → non-empty diff = build failure

Contract change therefore enters ONLY as:
  ADR-0140 / owning-ADR amendment
    → register entry amendment (F-4 production discipline)
    → regeneration
    → gate passes
```

This single mechanism discharges, in the implementation, the drift risks
R-1 (schema–corpus drift) and R-3 (register staleness) that ADR-0140
mitigates by review: a stale register or a hand-edited type cannot pass
the gate.

### 4.4 Authoring discipline (YAML posture obligations)

Where generation or tooling emits YAML (fixtures, interchange), the D-7
profile is normative and enforced by generated codecs: canonical key order
and scalar forms (Y-4); anchors, aliases, merge keys, custom tags,
multi-document single objects prohibited (Y-3, per M-4 for all formats);
unknown field / malformed value / cardinality violation = structural
non-conformance, never silently dropped or coerced (Y-5); documents carry
no executable content (Y-6). This discharges ADR-0140 cost C-3 ("the YAML
profile imposes authoring discipline that tooling must enforce") by making
the generated codecs the enforcement point rather than author vigilance.

---

## 5. A-3 — Validation Analysis (D-4 deliverable, O-3)

### 5.1 Four-layer separation is preserved

ADR-0140 D-5 allocates validation across four authority-separated layers;
the contract strategy implements **only layer 1** in WP-04/WP-07 scope:

```text
Layer 1  Structural / schema      — CONTRACT STRATEGY SCOPE
         (field presence, cardinality, reference typing IR-1…IR-8,
          closed-enum membership per D-6, invariants, YAML profile
          conformance Y-3/Y-4/Y-5)
Layer 2  Semantic                 — owned by the semantic ADRs' owning
                                    disciplines; NOT contract-layer scope
Layer 3  Governance               — Schema ≠ Governance (AP-2, AR-5);
                                    structural conformance grants no
                                    governance outcome
Layer 4  Runtime                  — implementation-layer; later WPs
```

T-4 is binding on the generated conformance suites: "no conformance suite
may test or assert semantic or governance outcomes." The strategy keeps
the validator purely structural — a fixture or record that passes
validation is not thereby true, accepted, governed, trusted, visible or
ranked (T-2).

### 5.2 Contract conformance enforcement

- **Generated validator (G-2)** is the sole structural-conformance
  implementation; hand-rolled ad-hoc validation is prohibited to prevent
  divergent conformance semantics.
- **Negative fixtures** are part of the generated fixture set (§8):
  unknown fields, cardinality violations, malformed reference values,
  out-of-set closed-enum values, and Y-3 prohibited constructs
  (anchors/aliases/tags) — the last discharging risk R-2 ("YAML semantics
  leakage") with machine-checkable tests rather than prose.
- **Contract tests** (§7) run the validator over the fixture corpus on
  every build.

### 5.3 Version compatibility enforcement

Generated artefacts record the register revision they were generated at
(§4.2). Consumers of exchanged documents check the contract version
declaratively; see §6.3 for the compatibility model. Compatibility
checking is itself a structural check and belongs to layer 1.

### 5.4 Error taxonomy — fail-closed vs degrade (charter WP-02 sketch item)

The Technology Selection Analysis Report (§2, PD-01 caveat) requires WP-02
to establish an error-type taxonomy, and ACA-10 D-5/D-6 require degraded
outcomes to "remain explicitly identifiable" and never to masquerade as
successes. The strategy fixes the taxonomy at the contract-type level:

```text
ET-1  Structural non-conformance      FAIL CLOSED.
      (validation errors, malformed documents, contract violations)
      No result is preferred over a potentially incorrect result
      (ACA-10 D-1 principle applied at the record layer). Represented
      as a distinct, non-degradable error kind in generated types.

ET-2  Resolution degradation          MAY DEGRADE PER POLICY (ACA-10 D-4).
      (partial, fallback, stale, deferred, unresolved outcomes)
      MUST be a type-distinguishable outcome — a distinct result kind
      carrying its degradation metadata (ACA-10 D-5 requirement:
      "Partial / Fallback / Incomplete / Unresolved / Stale") — never
      a success-shaped value and never collapsed into ET-1.
```

The boundary of ACA-10 D-6 is thus encoded in the type system: protection
disciplines fail closed (ET-1); availability disciplines may degrade
visibly (ET-2). WP-04 realises these as generated types; WP-07 tests them.
No governance semantics attach to either kind (Schema ≠ Governance).

---

## 6. A-4 — Versioning Analysis (D-5 deliverable, O-4)

### 6.1 Version model

Contracts have no independent version history — their version *is* the
amendment state of their owning record:

```text
V-1  The contract version stamp = Canonical Contract Register revision
     + the set of owning ADR-0140 determinations (and ACA-09 grants)
     the entry derives from. Generated artefacts carry this stamp in
     their provenance header (§4.2).

V-2  Contract change has exactly one entry path (S-4; D2-5): amendment
     of the owning record (or a record-status grant followed by
     amendment, as the ACA-09 F-F extension demonstrated), then register
     amendment, then regeneration. Local forking, runtime patching and
     "just add a field" are prohibited and gate-detectable.

V-3  Document/interchange versioning: exchanged documents declare the
     register revision their content was produced under. Consumers
     validate against the declared revision's contracts; unknown
     revisions are structural non-conformance (ET-1), not silently
     interpreted (Y-5 discipline).
```

### 6.2 Compatibility model

```text
C-1  Additive evolution only without consumer breakage: a register
     amendment that adds optional fields or extends an open-reference
     surface remains compatible with consumers generated at earlier
     revisions; consumers MUST reject unknown fields (Y-5), so additive
     evolution requires consumers regenerate — compatibility is
     declared, never assumed.

C-2  No in-place semantic migration: D-9 M-2 — "re-serialisation is
     never re-semantification: … no field may gain or lose meaning, no
     enumeration may gain or lose values, no identity may transform, no
     reference may re-target, in any format transition." Format
     migrations (M-1…M-3) and contract migrations are distinct acts;
     the latter is always an owning-record amendment (V-2).

C-3  Enumeration evolution follows Determination 6, not tooling: closed
     sets change only by amendment of their owning ADR; the Registry
     Owns Meaning precedence rule is absolute — a divergent transcription
     in any generated artefact is a defect to be corrected by
     regeneration, never by accepting the transcription (D-6, L801–812;
     risk R-4).
```

### 6.3 Migration expectations

- **Format migration** (YAML → successor): by authority act amending the
  D-7 posture (M-5); contracts untouched; fixture corpora are replaceable
  without architectural effect (T-6). Round-trip fixtures (T-5) are the
  standing migration-test basis.
- **Contract evolution**: no data-level migration is promised by the
  contract layer; persistence-layer evolution is a provider concern
  (WP-05+; IA-01), which must map to unchanged or amended contracts —
  never patch them (S-4).
- **Deprecation**: generated artefacts are never deprecated individually;
  a register entry is superseded only by register amendment with owning-
  record citation, and the regeneration gate removes its artefacts
  mechanically. This makes deprecation audit-diffable rather than
  tribal.

---

## 7. A-5 — Provider Analysis (D-6 boundary input, O-6) and A-6 — Testing Analysis (O-5/O-7, D-6 deliverable)

*(The directive's A-5 (provider) and A-6 (testing) analyses and O-5/O-6
are disposed in this combined section; deliverable D-6 (fixture strategy)
is §8.)*

### 7.1 Provider compatibility (O-6, WP-02-AC6)

The strategy is provider-neutral by construction:

- **One contract definition set** — the Canonical Contract Register —
  feeds one generated type set (G-1); every persistence provider consumes
  the same types. There is no per-provider contract variant to diverge.
- Storage mapping is implementation-layer (D-3; AP-4 "no storage
  technology or physical layout appears anywhere in the model"); AR-6
  forbids contracts bound to storage shapes. The filesystem provider
  (WP-05), and the deferred SQLite/PostgreSQL providers, therefore differ
  only in their storage mapping beneath the generated types — never in
  the types themselves.
- IA-01's persistence contract (backend capability declarations,
  storage-abstracted) is satisfiable against this strategy without
  amendment: a provider declares capabilities over contracted structures.
- **Serialisation at rest is a provider decision, not a contract-layer
  one.** YAML is ratified as interchange/fixture/import-export format
  only (D-7 closing paragraph: "YAML is not ratified as a storage format,
  a wire protocol, an API encoding"). The filesystem provider MAY store
  canonical YAML documents as its physical mapping for simplicity, but
  that choice is provider-local and replaceable (M-5) without contract
  effect. This keeps AC6 satisfiable: fs, SQLite and PostgreSQL providers
  can consume identical contracts regardless of each one's physical
  encoding.

### 7.2 Test participation (O-7, WP-02-AC7)

Per PD-04's four test modes (TA-R1 binds contract-first testing):

```text
Contract tests   generated validator (G-2) × generated fixture corpus
                 (§8): positive conformance + negative rejections
                 (Y-3/Y-5 violations, enum/cardinality/reference-typing
                 defects). Structural layer only (T-4). Run per build.

Integration tests the WP-08 first-milestone path (TA-01 D-8):
                 contract → generated type → filesystem provider →
                 persist → retrieve → validate → success. Contracts
                 define what "success" means structurally at each hop.

Dark tests       degrade-path coverage: ET-2 outcomes surface as
                 type-distinguishable degradations (§5.4); dark tests
                 assert that degradation never presents as clean success
                 (ACA-10 D-5) and that ET-1 never degrades silently.

Golden tests     canonical-form stability: canonical YAML output of
                 serialised records is byte-diff-stable across runs
                 (Y-4), and round-trip fixtures (T-5) exercise M-2/M-3 —
                 re-serialisation preserves contracted structure and
                 value sets exactly. The regeneration gate (§4.3) is
                 itself a golden test over the generated code.
```

---

## 8. D-6 — Fixture Strategy (O-5)

Per Determination 10:

```text
FX-1  Fixtures are generated (T-1): "mechanical derivation from
      contracts, never a source of contracts." No hand-authored
      fixture may serve as a conformance reference; hand-authored
      examples live in tests only as non-normative material.

FX-2  Fixtures carry no semantic authority (T-2) and no record status
      (T-3): not estate records, no lifecycle, no tier, no
      preservation claim. Conformance proves structure only.

FX-3  Conformance suites test layer 1 only (T-4) — including negative
      fixtures for Y-3 prohibited constructs (R-2 mitigation) and
      unknown-field/cardinality/reference-typing/enum defects (Y-5).

FX-4  Round-trip fixtures exercise M-2/M-3 (T-5): format-transition
      fidelity, standing basis for any future format migration (M-5).

FX-5  Fixtures serialise under the current YAML posture (T-6, Y-4
      canonical form) and migrate with the posture; the fixture corpus
      is replaceable without architectural effect.
```

---

## 9. Deliverables Summary (D-2…D-6)

```text
D-2  Authoritative contract format
     Authority: ADR-0140 → Canonical Contract Register (derived,
     field-level, F-4/CC-2). Implementation representation: generated,
     provenance-stamped Go contract types (TA-R1), hand-editing
     prohibited, regeneration gate enforced. YAML/JSON Schema are
     derivation targets, never sources (AB-06, AR-6, D-7 Y-2, D-9).

D-3  Generation strategy
     Deterministic generation of G-1…G-5 (types, validator, codecs,
     docs, fixtures) from the Register with provenance headers;
     regenerate → diff → empty-diff gate (PD-05, charter §WP-02).

D-4  Validation strategy
     Layer-1 structural only (D-5; T-4): generated sole validator,
     negative-fixture enforcement, version stamps checked structurally,
     error taxonomy ET-1 fail-closed / ET-2 type-distinguishable
     degradation (ACA-10 D-4/D-5/D-6; tech report §2 caveat).

D-5  Versioning strategy
     Contract version = register revision + owning-determination set
     (V-1); single amendment entry path (V-2 = S-4/D2-5); additive-only
     declared compatibility (C-1); no in-place semantic migration (C-2 =
     M-2); enumeration evolution via owning ADRs only (C-3 = D-6).

D-6  Fixture strategy
     Generated per D-10 T-1…T-6; no semantic authority; no record
     status; structural-only conformance incl. negative fixtures;
     round-trip migration basis; canonical-YAML serialised; replaceable.
```

---

## 10. D-7 — WP-03 Readiness Assessment (O-7, WP-02-AC10)

```text
Verdict: READY — with one standing authority input due at WP-03 start.

SC-5 satisfied: WP-03 (Go Module Initialisation) requires no
contract-strategy decision. The strategy does not constrain module path,
module layout beyond the WP-01 skeleton, or tooling choices. No
contract-authority decision needs revisiting (AC10; SC-5).

Standing item (carried from WP-01, NOT a WP-02 output): TSD-1 module
path is authority-gated (Technology Selection Analysis Report §7;
candidates: plain `lattice` vs `github.com/chorais/lattice`; remote
evidence recorded in the WP-01 record). WP-03 must receive authority
direction on TSD-1 before go.mod authoring. TA-R2 (independence) is
consistent with either candidate; the choice is an authority input,
not a strategy input.

WP-04 handoff: WP-02 hands WP-04 a complete production spec for the
Canonical Contract Register: derivation sources (D-2 rules D2-1…D2-5
incl. F-F per ACA-09 D-6 annotation; F-A…F-E per D-2), field typing per
D-3, reference typing per D-4 IR-1…IR-8, enumerations per D-6
(incl. the CC-4 singular/plural naming flags and the D2-5 instrument-form
flag, which remain TRACKED, never silently lapsed), serialisation per
D-7, fixtures per D-10, generated-artefact set G-1…G-5, provenance and
gate discipline per §4. CC-2 and CC-3 execute against WP-04 outputs on
this spec.
```

---

## 11. Acceptance Criteria Verification (WP-02-AC1…AC10)

| AC | Requirement | Disposition |
|---|---|---|
| AC1 | Single authoritative contract representation identified | §3.2 — corpus/ADR-0140 → Register → generated Go types; one editable source |
| AC2 | Alternatives explained | §3.3 — JSON Schema / YAML schema / hand-authored Go / hybrid each rejected with cited grounds |
| AC3 | Generation strategy defined | §4 — G-1…G-5, provenance headers, regeneration gate |
| AC4 | Validation strategy defined | §5 — layer-1-only validator, negative fixtures, ET-1/ET-2 taxonomy |
| AC5 | Versioning strategy defined | §6 — V-1…V-3, C-1…C-3, migration expectations |
| AC6 | fs/SQLite/PostgreSQL without divergent contracts | §7.1 — one Register, one type set; storage mapping provider-local (D-3, AR-6, IA-01) |
| AC7 | Contract/integration/dark/golden tests supported | §7.2 — per PD-04; each mode's contract role fixed |
| AC8 | Aligned with ADR-0140/TA-01/TS report without architectural amendment | §1, §3.2 — recommendations apply ratified authority (D-1…D-11, TS-F-08, PD-04/05, TA-R1); no ADR/PSU/IA surface touched |
| AC9 | No implementation code required to justify | No code produced; repository untouched; analysis and design only |
| AC10 | WP-03 readiness explicitly assessed | §10 — READY; TSD-1 flagged as authority input |

## 12. Success Criteria Verification (SC-1…SC-5)

| SC | Requirement | Disposition |
|---|---|---|
| SC-1 | Contract-authority model | §3 — single-source chain, one editable artefact, S-4/D2-5 amendment path |
| SC-2 | Generation model | §4 |
| SC-3 | Validation model | §5 |
| SC-4 | Versioning model | §6 |
| SC-5 | WP-03 proceeds without revisiting contract authority | §10 |

## 13. Completion Criteria Check

```text
Authoritative Contract Format   DETERMINED (§3)
Generation Strategy             DETERMINED (§4)
Validation Strategy             DETERMINED (§5)
Versioning Strategy             DETERMINED (§6)
Provider Compatibility          CONFIRMED (§7.1)
WP-03 Readiness                 CONFIRMED (§10)
Recommendation package for
WP-03 + WP-04                   EXISTS (§9, §10)
```

**WP-02 is CLOSED.** No tests are applicable (analysis-only WP per AC9;
TA-R4's passing-tests clause attaches to implementation WPs). Next work
package: WP-03 (Go Module Initialisation), pending the TSD-1 authority
input.

## Provenance

```text
Executed:       2026-11-18
Authority:      TA-01 D-6 (WP-02), TA-01 D-4 (charter incl. §WP-02
                sketch), TA-R1, TA-R2
Records:        Directive transcribed verbatim at
                Tranche-A/WP-02-contract-strategy-execution-directive.md
Mutations:      none outside Tranche-A records (no ADR, PSU, IA,
                register or repository surface modified)
Conditions:     CC-1…CC-5 unaffected; CC-2/CC-3 now carry the §10
                production spec for WP-04; CC-4 flags remain TRACKED
Confidence:     80 HIGH — all recommendations grounded in read
                authority (ADR-0140 D-1…D-11, charter, TS report)
```
