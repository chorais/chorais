# 📘 **Drift Detection Framework Specification (V1)**  
**Chorais Runtime Governance Contract**  
**Version:** 1.0.0  
**Status:** Draft (Pre‑Release)  
**Scope:** Runtime, Distributed Substrate, Governance, Observability, Certification, Schema, Routing, Fastlane, Provenance

---

## **1. Purpose and Scope**

The Drift Detection Framework defines the **mesh‑wide rules, detectors, invariants, and enforcement mechanisms** for identifying and responding to drift in the Chorais runtime.

Drift is any deviation from:

- stability envelope constraints  
- governance policies  
- certification invariants  
- schema compatibility rules  
- routing consistency rules  
- provenance ordering rules  
- fastlane cache coherence rules  
- distributed consistency rules  

This framework addresses gaps identified in the audit, including:

> “Schema drift detector missing: version skew across partitions, semantic drift, compatibility matrix divergence.”  
> “Routing drift detector missing: plan consistency across partitions, edge weight divergence, routing loop detection.”

### **Scope**

This specification applies to:

- all runtime subsystems  
- all distributed partitions  
- all nodes in the mesh  
- all certification levels  
- all stability envelopes  
- all governance enforcement layers  

It is a **governance‑level contract** and must be enforced uniformly across the cluster.

---

## **2. Conceptual Model**

### **2.1 Definition of Drift**

Drift occurs when the observed state of a subsystem deviates from:

- its stability envelope  
- its governance constraints  
- its expected distributed state  
- its certification/provenance invariants  
- its schema compatibility rules  
- its routing consistency rules  
- its fastlane coherence rules  

Drift is classified into four categories:

| Category | Description |
|----------|-------------|
| **Local Drift** | Deviation detected on a single node or subsystem |
| **Partition Drift** | Deviation within a distributed partition |
| **Cross‑Partition Drift** | Divergence between partitions |
| **Global Drift** | Cluster‑wide deviation from invariants |

### **2.2 Drift Tuple**

Each drift event is represented as:

\[
D = \langle S, M, O, E, \Delta, \text{severity}, \text{timestamp}, \text{provenance} \rangle
\]

Where:

- **S** = subsystem  
- **M** = metric or invariant  
- **O** = observed value  
- **E** = expected value (from stability envelope or governance spec)  
- **Δ** = deviation  
- **severity** = INFO/WARN/ERROR/CRITICAL  
- **timestamp** = ISO‑8601 UTC  
- **provenance** = drift provenance record  

### **2.3 Drift Severity**

| Severity | Meaning |
|----------|---------|
| **INFO** | Minor deviation within tolerance |
| **WARN** | Deviation outside tolerance but below max |
| **ERROR** | SLO violation or consistency breach |
| **CRITICAL** | Safety‑critical or cluster‑wide drift |

---

## **3. Drift Categories & Detectors**

The Drift Detection Framework defines **seven detector classes**, each with mandatory invariants.

### **3.1 Schema Drift Detector**

Detects:

- version skew across partitions  
- semantic drift (field additions/removals)  
- compatibility matrix divergence  
- schema negotiation failures  
- schema migration inconsistencies  

Mandatory invariants:

- schema version monotonicity  
- compatibility matrix stability  
- partition‑wide version agreement  
- global version agreement (within tolerance)  

### **3.2 Routing Drift Detector**

Detects:

- routing plan divergence across partitions  
- edge weight drift  
- routing loop formation  
- governance constraint violations  
- performance‑driven routing anomalies  

Mandatory invariants:

- plan consistency across partitions  
- no routing loops  
- governance constraints respected  
- performance envelope respected  

### **3.3 Certification Drift Detector**

Detects:

- certificate expiry timeline drift  
- revocation propagation delays  
- trust score divergence  
- chain depth inconsistencies  
- certification profile mismatch  

Mandatory invariants:

- revocation propagation within SLO  
- chain integrity  
- trust score convergence  
- certification level consistency  

### **3.4 Provenance Drift Detector**

Detects:

- event ordering drift  
- missing provenance entries  
- cross‑partition ordering divergence  
- replay inconsistencies  
- provenance chain corruption  

Mandatory invariants:

- strict ordering  
- chain completeness  
- cross‑partition ordering consistency  
- replay determinism  

### **3.5 Fastlane Cache Drift Detector**

Detects:

- cache coherence divergence  
- stale entry propagation  
- multi‑issuer cache conflicts  
- TTL/mtime inconsistencies  
- cache hit rate drift  

Mandatory invariants:

- cache coherence across nodes  
- TTL/mtime consistency  
- issuer‑scoped cache isolation  
- staleness thresholds respected  

### **3.6 Distributed Consistency Drift Detector**

Detects:

- partition skew  
- distributed sync delays  
- registry divergence  
- distributed envelope mismatch  
- distributed governance conflict  

Mandatory invariants:

- registry consistency  
- envelope version agreement  
- sync latency within SLO  
- conflict resolution correctness  

### **3.7 Stability Envelope Drift Detector**

Detects:

- envelope version mismatch  
- envelope value mismatch  
- envelope propagation delays  
- envelope override violations  
- envelope governance violations  

Mandatory invariants:

- envelope version consistency  
- envelope value consistency  
- governance‑approved overrides only  
- drift detection latency within SLO  

---

## **4. Drift Detection Pipeline**

The drift detection pipeline is executed continuously by the runtime.

### **Step 1 — Metric & State Collection**

Subsystems emit:

- metrics  
- state snapshots  
- distributed sync metadata  
- provenance entries  
- certification metadata  
- schema versions  
- routing plans  
- fastlane cache state  

### **Step 2 — Expected State Resolution**

Expected values are resolved from:

- stability envelope  
- governance policies  
- certification profiles  
- schema compatibility matrix  
- routing governance constraints  
- distributed registry state  

### **Step 3 — Drift Evaluation**

For each subsystem:

\[
\Delta = O - E
\]

If:

- \(|\Delta| \leq \text{tolerance}\) → OK  
- \(|\Delta| > \text{tolerance}\) → WARN  
- \(O > \text{max}\) → ERROR/CRITICAL  

### **Step 4 — Drift Classification**

Drift is classified as:

- local  
- partition  
- cross‑partition  
- global  

### **Step 5 — Drift Recording**

All drift events must be recorded in:

- runtime provenance chain  
- distributed provenance chain  
- drift ledger (registry key: `runtime.drift.v1`)  

### **Step 6 — Drift Response**

Depending on severity:

- emit telemetry  
- raise alerts  
- trigger governance reevaluation  
- degrade routing  
- invalidate fastlane entries  
- initiate chaos validation  
- initiate distributed sync  
- initiate schema negotiation  
- initiate certification revalidation  

---

## **5. Distributed Drift Propagation & Consensus**

### **5.1 Drift Propagation**

Drift events propagate via:

- distributed registry  
- distributed sync  
- provenance chain replication  
- routing plan propagation  
- schema negotiation  

### **5.2 Consensus Rules**

For drift affecting multiple partitions:

- majority agreement required  
- conflicting drift events must be resolved via governance rules  
- drift affecting global invariants escalates to CRITICAL  

### **5.3 Drift Convergence**

The system must converge to:

- consistent schema versions  
- consistent routing plans  
- consistent certification state  
- consistent stability envelope  
- consistent registry state  

### **5.4 Drift Escalation**

If drift persists beyond SLO:

- governance escalation  
- certification downgrade  
- routing degradation  
- fastlane invalidation  
- partition isolation (optional)  

---

## **6. Administrator & Deployer Controls**

### **Configurable**

Administrators may configure:

- drift tolerances  
- drift severity mappings  
- drift alert thresholds  
- partition‑specific drift rules  
- drift remediation policies  
- drift convergence thresholds  

### **Non‑Configurable (Global Invariants)**

The following cannot be overridden:

- provenance ordering  
- certification integrity  
- schema correctness  
- routing loop prohibition  
- distributed registry consistency  
- stability envelope invariants  

These invariants are enforced by governance and must remain stable across all deployments.

---
