# ECOS-F:8:1 — D-5 Registry Seam Resolution Specification

> Work unit: **ECOS-F:8:1** — Understanding Artefact Class Realisation.
> Commission: **AUTHORITY-ECOS-F-8-1-COMMISSION-01**. Date: 2026-11-27.
>
> **REALISATION RECORD — SPECIFICATION ONLY.** Commission question Q5.
> Produces the Registry Seam resolution model for the class: resolution
> pathways, reference handling, ambiguity handling, fail-closed
> behaviour. Resolution semantics are consumed exactly as realised
> (D-REAL-LAT-13, certified Registry Architecture estate); no resolution
> mechanism is created or extended (M6-7; EX-9..EX-12 posture).

---

## 1. Governing rule (consumed unchanged)

Resolution of the Understanding Artefact — and of every reference the
artefact holds — occurs **exclusively through the Registry Seam**
(M6-7). The realised seam (`internal/registryseam`, D-REAL-LAT-13) is
local resolution machinery with a closed designation grammar; the seam
consumes identity, addressability, admission and trust read-only and
redefines none of them. Outcomes are **conditions, never records**
(SD-7); a designation is a **name** — it references authority and never
confers it (ADR-0152; INV-5).

## 2. Resolution pathways (Q5)

The seam's arbitration is a total, mutually exclusive partition (not a
precedence): a designation without a scheme component is owned by the
class path; a designation whose scheme is a declared registry mode is
owned by the registry path; every other schemed designation is owned by
the knowledge-scheme path (D-REAL-LAT-13 §4).

For the Understanding Artefact class:

| Pathway | Applicability to the class | Behaviour |
|---|---|---|
| **ModeClass** (exact class identity, no scheme) | Designations naming the class's register identity | Resolves iff the designation exactly names the register-declared class identity; otherwise typed E-UNKNOWN-FIELD grammar refusal |
| **ModeScheme** (knowledge scheme) | Designations via the class's decomposed knowledge scheme (if the class is register-declared with a scheme decomposition) | Resolves iff the scheme names exactly one register class and the path is the flat-estate path; otherwise typed E-rule refusal |
| **ModeRegistry** (`chorais://` / declared modes) | `chorais://<exact class identity>` | Resolves iff the mode designates the locally realised registry authority (`canonical-contract-register`) **and** the path exactly names a register-declared class identity at the pinned revision; otherwise typed FF-4 |

Class-specific resolution discipline:

- **Exactness only.** Wildcards, nested paths, case folding and empty
  paths never resolve — scope never widens (ADR-0153 D-5; seam
  construction guarantee). A designation
  `chorais://ecos/understanding/<name>@<version>`-shaped form resolves
  only when it exactly names the register-declared class identity at
  the pinned revision.
- **Consultation, never copy** (ADR-0153 P-1/P-9): resolution consults
  the pinned Canonical Contract Register; the resolved class is the
  register's class.
- **Identity-first procedure** (ADR-0152 D-D): parse reference class →
  extract authority designation (explicit or local) → extract identity
  → consult the designated authority → typed outcome or typed failure.

## 3. Reference handling (Q5)

All reference categories R-C1..R-C6 (D-2) resolve through the seam at
use:

- **Deterministic references only are persisted** (L2); locators (L3)
  are operational and never persisted on the class; discovery
  expressions (L4) are never persisted (ADR-0152 D-A/D-C/D-I).
- **Resolution of targets is identity-first**: the reference carries the
  target's L1 identity; the seam resolves it under the same partition;
  the target's authority designation is explicit or local — resolution
  never widens authority scope (ADR-0152 D-D).
- **Stale/dangling references fail loudly and typed at use** (FF-4
  class); no proactive repair exists or is created (ADR-0151 D-4).
- **Lineage succession is resolvable at use** through R-C2 lineage
  references — the reference-resolution handoff never silently
  substitutes a successor for a referenced identity (Version Not Found
  is typed, never a silent success at a different identity; ADR-0152
  D-E/D-H).

## 4. Ambiguity handling (Q5)

- **Structural elimination, not runtime arbitration.** The seam's
  arbitration partition is construction-guaranteed: reserved registry
  modes never alias knowledge schemes; duplicate schemes fail
  construction; there is **no runtime ambiguity** and no
  `FailureAmbiguous` kind (D-REAL-LAT-13 §4; ADR-0153 D-4).
- **Resolution Ambiguity, where it could arise at the addressability
  layer, fails closed as FF-4** — multiple candidates under a
  deterministic reference intent is a failure, never an implicit
  selection (ADR-0152 D-H).
- **No silent pick, no fallback order, no best match** (ADR-0153 D-7).
- For the class: the artefact's references are deterministic in intent
  by specification (D-2 §1); a candidate reference that cannot resolve
  to exactly one identity is a typed failure, never a choice.

## 5. Fail-closed behaviour (Q5)

| Condition | Behaviour | Trace |
|---|---|---|
| Unknown class identity / unknown resource / unknown namespace / version not found | **FF-4 Resolution Failure**, typed, loud; no silent substitution of a different identity | ADR-0152 D-H; seam failure taxonomy (D-REAL-LAT-14) |
| Mode with no locally realised authority (e.g. any non-`canonical-contract-register` authority) | **FF-4** (`FailureNoAuthority`); never silent, never fallback | D-REAL-LAT-13 §6 |
| Unknown scheme / bad path | Typed E-rule grammar refusal — a refusal, never a resolution attempt | D-REAL-LAT-13 §3 |
| Authority drift (register revision mismatch) | **Construction refusal** — FF-3 is not reachable at resolution; drift is a construction refusal, never a resolution verdict | D-REAL-LAT-13 §6; SD-5 |
| Outcomes | Conditions, never records; the seam persists nothing and grants nothing | SD-7; INV-5 |

**Layering preserved:** resolution precedes admission precedes use
(D-REAL-LAT-13 §5). The seam performs no admission gate, no Layer-A
evaluation, no Layer-B posture emission; trust remains at-use (Layer B)
and is never cached — the resolution contract adds no trust surface
(INV-8-26..INV-8-29).

## 6. Routed concern — register revision baseline (RC-1)

**Finding (route, do not resolve):** R-1
(AUTHORITY-ECOS-F-POST-7-RESTART-CLOSURE-REVIEW-01 §3) fixes **Register
Revision 12** as the governing generation baseline for all successor
ECOS work; the realised Registry Seam design (D-REAL-LAT-13) pins the
Canonical Contract Register at **revision 14** at construction. The seam
itself is register-authoritative and drift-refusing, so no behavioural
conflict arises at resolution; but the revision baseline against which
ECOS-generated contract data (including the class's register declaration
in :8:3) is produced is an authority matter. **No :8:1 work resolves
this; no :8:3 declaration proceeds against a self-selected baseline.**
Routed under D-CON-1 CR-3 for authority disposition before :8:3
execution. Recorded in D-8 RC register and the execution record.

*End of D-5.*
