# **X.8.5 — Governance Diagnostics**

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)
### *Architect Persona Output — Intent‑Level Only — DECOR‑Aligned (Day‑0)*

---

## **1. Purpose**

This document defines the **governance diagnostics envelope** for the Chorus system at the intent level.

Governance diagnostics describes:

- what signals governance posture must expose
- how those signals are structured and named
- what diagnostic surfaces exist at the intent level
- how diagnostics support downstream evaluators without prescribing evaluator logic
- the boundaries of the diagnostic envelope (what it does not include)

This document is **not** concerned with evaluator implementation, runtime signal collection, telemetry, logging infrastructure, or security monitoring. Those concerns are deferred to successor tranches.

---

## **2. Diagnostic Intent**

### **2.1 Why Governance Needs Diagnostics**

Governance posture is only useful if its state can be observed. The diagnostic envelope defines what *must be observable* about governance posture, without specifying how that observation is implemented.

Diagnostics at the intent level serve three purposes:

1. **Verification** — confirming that governance posture is correctly applied to an artefact
2. **Drift detection** — identifying when an artefact's governance state has diverged from its declared posture
3. **Evaluator readiness** — providing a stable surface that downstream evaluators can reason against

### **2.2 Diagnostics Are Declarations, Not Implementations**

At this level, a diagnostic is a **declaration of what must be observable**. It names the signal, its governance meaning, and the conditions under which it should be present. It does not specify how the signal is produced, collected, or evaluated.

---

## **3. Diagnostic Surfaces**

### **3.1 Posture Conformance Signal**

**Name:** `governance.posture.conformance`

**Meaning:** Indicates whether an artefact's content is consistent with its declared governance posture.

**Expected states:**
- `conformant` — artefact content satisfies all posture constraints
- `non-conformant` — artefact content violates one or more posture constraints
- `unverified` — conformance has not been assessed for this artefact

**When present:** On any artefact that carries a posture declaration.

---

### **3.2 Invariant Integrity Signal**

**Name:** `governance.invariant.integrity`

**Meaning:** Indicates whether all declared architectural invariants for a governed artefact remain intact.

**Expected states:**
- `intact` — all invariants hold
- `violated` — one or more invariants have been breached; the violating invariant must be named
- `partial` — some invariants are verifiable; others are pending (e.g., awaiting successor tranche content)

**When present:** On any artefact whose DECOR declares one or more invariants.

---

### **3.3 Provenance Traceability Signal**

**Name:** `governance.provenance.traceable`

**Meaning:** Indicates whether the artefact's governance lineage can be reconstructed from available records.

**Expected states:**
- `traceable` — full provenance chain is reconstructible
- `partial` — provenance chain is partially reconstructible; the earliest traceable anchor must be named
- `untraceable` — no provenance chain can be reconstructed

**When present:** On any governed artefact.

---

### **3.4 Drift Classification Signal**

**Name:** `governance.drift.classification`

**Meaning:** Names the drift category (if any) applicable to an artefact at a point in time.

**Expected values (zero or more):**
- `architectural` — structural deviation from posture
- `governance` — deviation in governance routing or rule application
- `invariant` — violation of a declared invariant
- `dependency` — unexpected cross-artefact coupling
- `identity` — persona attribution or boundary violation
- `documentation` — path, naming, or structural inconsistency in documentation artefacts
- `none` — no drift detected

**When present:** On any artefact undergoing Auditor verification.

---

### **3.5 DECOR Alignment Signal**

**Name:** `governance.decor.alignment`

**Meaning:** Indicates whether the artefact's content is aligned to its governing DECOR.

**Expected states:**
- `aligned` — artefact content is consistent with all relevant DECOR surfaces
- `misaligned` — artefact content contradicts or exceeds its DECOR; the diverging DECOR surface must be named
- `unresolvable` — the governing DECOR cannot be identified

**When present:** On any artefact produced within a governed tranche lifecycle.

---

### **3.6 Persona Boundary Signal**

**Name:** `governance.persona.boundary`

**Meaning:** Indicates whether the artefact's content respects the persona boundaries applicable at the time of authorship.

**Expected states:**
- `respected` — artefact contains only content authorised for its authoring persona
- `violated` — artefact contains content outside the authoring persona's authority; the violated boundary must be named

**When present:** On any artefact where authoring persona is known.

---

## **4. Diagnostic Envelope Constraints**

The diagnostic envelope at this level is bounded as follows:

- **In scope:** signals about posture conformance, invariant integrity, provenance traceability, drift classification, DECOR alignment, and persona boundary compliance
- **Out of scope:** runtime signal values, evaluator predicates, threshold definitions, alert routing, telemetry schemas, log formats, performance signals, security signals

The in-scope signals are all **structural and governance-semantic**. They are observable from the artefacts themselves, without requiring a running system.

---

## **5. Relationship to Downstream Evaluators**

The diagnostic envelope defined here provides the **stable surface** that downstream governance evaluators (X.8.6+) must reason against. Evaluators will instantiate these signals at runtime. They must not define new signal names that contradict this surface, but they may add new signals for concerns outside this posture.

The diagnostic surface is a contract between posture and evaluation. Posture declares what must be observable; evaluation determines how to observe it.

---

## **6. Architectural Invariants**

The governance diagnostics model must be:

- **signal-named** — every diagnostic surface has a stable, unambiguous name
- **state-bounded** — every signal has a finite, declared set of valid states
- **posture-grounded** — every signal reflects a governance posture concern, not an implementation concern
- **evaluator-agnostic** — the envelope does not prescribe evaluator logic or implementation
- **runtime-agnostic** — signals are defined structurally, not in terms of runtime behaviour
- **enforcement-agnostic** — diagnostics inform enforcement; they do not constitute enforcement
