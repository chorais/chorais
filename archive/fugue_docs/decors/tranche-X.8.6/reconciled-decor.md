# **3. Reconciled DECOR — Tranche X.8.6**
*(This is the Conductor‑authored, authoritative, lifecycle‑compliant DECOR.  
It incorporates all corrections, all conceptual artefacts, and all validated behaviour.)*

---

# **Reconciled DECOR — Tranche X.8.6**  
**Fugue Orchestration Method — DECOR Specification v2.3**  
**Status:** Reconciled  
**Persona:** Conductor  
**Date:** 2026‑04‑21  

---

## **0. Purpose of This Reconciliation**

This reconciled DECOR integrates:

- The Day‑0 DECOR for Tranche X.8.6  
- All conceptual artefacts produced during the tranche  
- All validated behavioural surfaces  
- All correction‑tranche updates (X.8.6‑C.1 → X.8.6‑C.4)  
- All epilogue‑verified surfaces  
- The final authoritative evaluator category ordering  
- The final precedence, metadata, and behavioural‑matrix semantics  

This document becomes the **sealed DECOR** for Tranche X.8.6 and the **authoritative input** for Tranche X.8.7.

---

# **1. Evaluator Category Ordering (Authoritative)**

The evaluator category ordering is now fully aligned across:

- precedence_engine.py  
- X.8.6.4-fill.md  
- X.8.6.4-precedence-ordering-rules.md  

The authoritative ordering is:

1. **governance**  
2. **security**  
3. **precedence**  
4. **federation**  
5. **performance**  
6. **diagnostic**

This ordering is **deterministic**, **stable**, and **validated** through:

- Correction Tranche X.8.6‑C.1  
- Determinism tests  
- Compatibility tests  
- Full tranche suite (22 tests)

---

# **2. Precedence Arbitration Semantics**

### **2.1 Category Rank Vector**
The precedence engine MUST construct a category‑rank vector using the ordering above.

### **2.2 Boundary Conditions**
Boundary conditions (BLOCK, ERROR, HARD‑DENY) override category ordering.

### **2.3 Metadata‑Driven Escalation**
Escalation occurs only when:

- Metadata conflicts are irreducible  
- Category ordering cannot resolve the conflict  
- No authoritative winner exists  

### **2.4 Deterministic Winner Selection**
When two evaluators emit equal‑severity INFO diagnostics with equal provenance:

- **governance MUST win**  
- No escalation MUST occur  
- behavioural_matrix_input.mode MUST be `"authoritative"`

This behaviour is validated in X.8.6‑C.4.

---

# **3. Metadata Normalisation Rules**

### **3.1 Lifecycle Metadata**
`ACTIVE` lifecycle state is required for authoritative arbitration.

### **3.2 Provenance Metadata**
`workspace` provenance is treated as equal‑source unless overridden by category ordering.

### **3.3 Metadata Extensions**
The following metadata extensions MUST be recognised:

- governance_contract  
- security_contract  
- federation_contract  
- compatibility_contract  

Missing extensions MUST be treated as empty dicts.

---

# **4. Behavioural Matrix Integration**

### **4.1 Modes**
The behavioural matrix MUST support:

- authoritative  
- escalate  
- suppressed  
- ambiguous  

### **4.2 Propagation Rules**
Suppressed or ambiguous signals MUST NOT propagate into behavioural_matrix_input.mode.

This invariant is validated in:

- `test_suppressed_and_ambiguous_do_not_propagate_to_behavioural_input`

---

# **5. Test Surface Requirements**

The tranche defines the authoritative test surface for X.8.6:

- Precedence engine tests  
- Routing tests  
- Metadata tests  
- Regression tests  
- Golden tests  
- Dark‑path tests  
- Behavioural tests  
- Restartability tests  
- Compatibility tests  

All tests MUST pass for DECOR conformance.

---

# **6. Namespace Hygiene Requirements**

The DECOR requires:

- **Zero executable code** under `fugue_docs/`  
- All `.py` files MUST reside under `tests/` or implementation directories  
- Documentation‑only artefacts MUST remain under `fugue_docs/testing/tranche-X.8.6/`

This requirement is validated in X.8.6‑E.

---

# **7. Correction‑Tranche Integration**

The following corrections are now fully integrated:

- **X.8.6‑C.1:** Ordering alignment  
- **X.8.6‑C.2:** Missing implementation log  
- **X.8.6‑C.3:** Compatibility test expansion  
- **X.8.6‑C.4:** Determinism test strengthening  

All corrections are validated and incorporated into this reconciled DECOR.

---

# **8. Epilogue Verification**

The epilogue execution confirmed:

- DECOR alignment  
- Test suite stability  
- Namespace hygiene  
- Intake lifecycle continuity  
- Artefact completeness  
- No behavioural drift  

This reconciled DECOR is therefore **sealed**.

---

# **9. Final Declaration**

This document is the **authoritative, reconciled DECOR for Tranche X.8.6**.  
It supersedes all prior DECOR artefacts for this tranche.

It is now ready for:

- Tranche closure  
- Sealing  
- Use as the foundation for Tranche X.8.7

---