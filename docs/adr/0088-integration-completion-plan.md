# 📘 **ADR 0088: Integration Completion Plan (V1)**  
**Status:** Proposed  
**Date:** 2026‑08‑19  
**Authors:** Chorais Runtime Architecture Group  
**Context:** CEIT‑2.8.5.x → CEIT‑2.8.10 Integration Audit  
**Decision Type:** Architectural Integration Contract

---

## **1. Context**

The Chorais runtime has completed all major CEIT tranches (2.8.5.x, 2.8.6, 2.8.8, 2.8.9, 2.8.10).  
Subsystems are feature‑complete, but **integration between subsystems is not yet complete**.

The GC State of Play Analysis identified several critical integration gaps, including:

> “Routing → Performance integration partial: metrics exist but routing decisions ignore performance.”  
> “Distributed provenance replay incomplete: no cross‑partition ordering validation, no consistency verification.”

These gaps prevent the runtime from achieving:

- drift‑free certification  
- distributed consistency  
- stability envelope enforcement  
- performance‑aware routing  
- chaos‑observability coherence  
- fastlane‑schema coherence  
- certification‑governance propagation  
- release‑candidate stability

This ADR defines the **Integration Completion Plan** required before CEIT‑2.8.7 (V1 Release Candidate).

---

## **2. Problem Statement**

Although all runtime subsystems are implemented, they do not yet form a **coherent, fully integrated distributed system**.

The following integration gaps must be resolved:

### **2.1 Missing subsystem wiring**
- Performance metrics not influencing routing decisions  
- Chaos events not streamed into observability dashboards  
- Certification revocation not propagated across partitions  
- Schema version changes not invalidating fastlane cache  
- Provenance enrichment not applied to all mutation paths  
- Distributed routing lacking cross‑partition consistency checks  
- Distributed provenance replay incomplete  
- Stability envelope not enforced across all subsystems  

### **2.2 Missing governance integration**
- SLO violations not triggering governance reevaluation  
- Drift detection not feeding governance escalation  
- Envelope overrides not validated against governance rules  

### **2.3 Missing distributed substrate integration**
- Registry divergence not detected or resolved  
- Partition skew not monitored  
- Distributed sync not tied to drift detection  
- No cluster‑wide convergence guarantees  

### **2.4 Missing Presence UI integration**
- Chaos telemetry not live‑streamed  
- Performance anomalies not visualised  
- Routing consistency not displayed  
- Fastlane coherence not shown  
- Drift events not surfaced  

These gaps must be closed before the runtime can be considered stable, deterministic, and ready for V1.

---

## **3. Decision**

We will implement a **four‑phase Integration Completion Plan** that wires all runtime subsystems together, ensures mesh‑wide consistency, and enforces governance constraints.

### **Phase 1 — Core Subsystem Integration**
Integrate:

- **Performance → Routing**  
  Routing scorer incorporates latency/throughput/error metrics.

- **Chaos → Observability**  
  Real‑time chaos event streaming to observability dashboards.

- **Schema → Fastlane**  
  Schema version changes invalidate cached entries.

- **Certification → Distributed Substrate**  
  Revocation and trust updates propagate across partitions.

- **Provenance → Certification & Routing**  
  All mutation paths enriched with provenance metadata.

### **Phase 2 — Distributed Substrate Integration**
Implement:

- **Distributed routing consistency checker**  
- **Distributed provenance replay with ordering validation**  
- **Distributed schema migration hooks**  
- **Distributed performance aggregation**  
- **Distributed stability envelope propagation**  
- **Registry conflict resolution integration**  

### **Phase 3 — Governance Integration**
Wire:

- SLO violations → governance reevaluation  
- Drift detection → governance escalation  
- Envelope overrides → governance validation  
- Certification downgrade → routing degradation  
- Partition isolation → governance decision  

### **Phase 4 — Presence UI Integration**
Add:

- chaos impact visualisation  
- performance anomaly dashboard  
- routing consistency visualisation  
- fastlane coherence indicators  
- drift event timeline  
- distributed consistency map  

This plan ensures all subsystems operate coherently and deterministically.

---

## **4. Consequences**

### **Positive Consequences**
- Fully integrated distributed runtime  
- Deterministic routing under load  
- Drift‑free certification  
- Schema‑fastlane coherence  
- Chaos‑observability coherence  
- Cluster‑wide consistency guarantees  
- Governance enforcement of SLOs  
- Complete Presence UI visibility  
- Readiness for CEIT‑2.8.7 (V1 Release Candidate)

### **Negative Consequences**
- Increased complexity in routing and distributed substrate  
- Additional governance rules required  
- More telemetry and provenance overhead  
- Higher implementation cost (estimated 2–3 weeks)  
- Requires new test suites (distributed, drift, SLO, integration)

---

## **5. Alternatives Considered**

### **Alternative A — Defer integration to post‑V1**
Rejected because:

- runtime would not be stable  
- drift detection would be incomplete  
- distributed consistency would be unreliable  
- certification would not be deterministic  
- governance would not enforce SLOs  
- Presence UI would be misleading  
- CEIT‑2.8.7 would fail validation

### **Alternative B — Partial integration only**
Rejected because:

- routing would remain performance‑agnostic  
- schema‑fastlane drift would persist  
- distributed provenance replay would remain incomplete  
- certification revocation would be inconsistent  
- chaos telemetry would remain partial  
- governance would not enforce stability envelopes

### **Alternative C — Rewrite distributed substrate**
Rejected because:

- unnecessary  
- existing substrate is sufficient  
- integration gaps can be resolved without redesign  

---

## **6. Implementation Plan**

The Integration Completion Plan will be implemented sequentially:

1. **Generate Stability Envelope Specification**  
2. **Implement stability envelope enforcement**  
3. **Generate Drift Detection Framework Specification**  
4. **Implement drift detectors and governance escalation**  
5. **Generate Distributed Consistency Specification**  
6. **Implement distributed consistency checks**  
7. **Implement subsystem wiring (routing, schema, certification, provenance, fastlane)**  
8. **Implement chaos‑observability integration**  
9. **Implement performance‑routing integration**  
10. **Implement distributed provenance replay**  
11. **Implement Presence UI integration**  
12. **Run full distributed + drift + SLO test matrix**  
13. **Prepare CEIT‑2.8.7 (V1 Release Candidate)**

This ADR governs the integration work required before V1.

---
