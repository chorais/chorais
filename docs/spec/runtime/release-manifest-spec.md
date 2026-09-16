# 📘 **Release Manifest Specification (V1)**  
**Chorais Runtime Governance Contract**  
**Version:** 1.0.0  
**Status:** Draft (Pre‑Release)  
**Scope:** Release Packaging, Certification, Provenance, Registry, Governance, Stability Envelope, Distributed Substrate

---

## **1. Purpose and Scope**

The Release Manifest Specification defines the **canonical structure, metadata, provenance, certification, compatibility, and governance requirements** for all Chorais runtime releases.

A Release Manifest is a deterministic, signed, provenance‑attached document that describes:

- the contents of a release  
- the certification state of each component  
- the provenance chain of each component  
- the compatibility matrix  
- the stability envelope profile  
- the drift detection and consistency requirements  
- the distributed substrate requirements  
- the governance constraints  
- the packaging format and precedence rules  

This specification addresses gaps identified in the audit:

> “Release manifest missing: no definition of certification manifest, provenance manifest, compatibility matrix, or provider compatibility.”

and aligns with distributed consistency requirements:

> “Distributed consistency incomplete: no cross‑partition consistency validation, no conflict resolution.”

### **Scope**

This specification applies to:

- all runtime releases  
- all provider releases  
- all plugin releases  
- all capability pack releases  
- all distributed substrate releases  
- all certification and provenance bundles  

It is a **governance‑level contract** and must be enforced uniformly across the cluster.

---

## **2. Conceptual Model**

### **2.1 Definition of a Release Manifest**

A **Release Manifest** is a deterministic, versioned, signed, provenance‑attached document describing the complete state of a Chorais release.

It includes:

- release metadata  
- component inventory  
- certification manifest  
- provenance manifest  
- compatibility matrix  
- stability envelope profile  
- drift detection requirements  
- distributed consistency requirements  
- governance constraints  
- packaging and precedence rules  

### **2.2 Manifest Tuple**

Each manifest is represented as:

\[
R = \langle \text{id}, \text{version}, \text{metadata}, \text{components}, \text{certification}, \text{provenance}, \text{compatibility}, \text{stability}, \text{drift}, \text{consistency}, \text{governance}, \text{distribution} \rangle
\]

Where:

- **id** — canonical dotted identifier  
- **version** — semver with build metadata  
- **metadata** — release metadata  
- **components** — list of packaged components  
- **certification** — certification manifest  
- **provenance** — provenance manifest  
- **compatibility** — compatibility matrix  
- **stability** — stability envelope profile  
- **drift** — drift detection requirements  
- **consistency** — distributed consistency requirements  
- **governance** — governance constraints  
- **distribution** — partition and node distribution rules  

### **2.3 Release Types**

| Type | Description |
|------|-------------|
| **runtime** | core runtime release |
| **distributed** | distributed substrate release |
| **provider** | provider release |
| **plugin** | plugin release |
| **capability** | capability pack release |
| **certification** | certification engine release |
| **provenance** | provenance engine release |

---

## **3. Manifest Structure & Metadata Schema**

### **3.1 Directory Structure**

Each release must include:

```
release/
    manifest.json
    components/
        <component-id>/
            manifest.json
            metadata/
            src/
            tests/
    certification/
        manifest.json
    provenance/
        manifest.json
    compatibility/
        matrix.json
    stability/
        envelope.json
    drift/
        requirements.json
    consistency/
        requirements.json
    governance/
        constraints.json
    distribution/
        manifest.json
```

### **3.2 Manifest Metadata Requirements**

The manifest must include:

- release id  
- release version  
- release description  
- authors  
- build metadata  
- stability envelope profile  
- certification level  
- provenance chain root  
- compatibility matrix  
- precedence rules  
- distribution rules  
- governance constraints  

### **3.3 Component Inventory**

Each component must declare:

- id  
- version  
- type  
- certification level  
- provenance chain  
- compatibility matrix  
- precedence metadata  
- stability envelope profile  
- drift detection metadata  
- distributed consistency metadata  

---

## **4. Certification Manifest**

### **4.1 Purpose**

The certification manifest defines:

- certification level  
- certification validation state  
- certification provenance  
- certification drift requirements  
- certification compatibility requirements  

### **4.2 Certification Levels**

Levels 0–5 (CEIT‑2.8.10):

- **Level 0:** Uncertified  
- **Level 1:** Basic validation  
- **Level 2:** Schema‑compatible  
- **Level 3:** Routing‑compatible  
- **Level 4:** Distributed‑compatible  
- **Level 5:** Mission‑critical certified  

### **4.3 Certification Requirements**

Certification must include:

- chain integrity  
- revocation state  
- trust score  
- validation provenance  
- compatibility matrix  
- distributed consistency state  

---

## **5. Provenance Manifest**

### **5.1 Purpose**

The provenance manifest defines:

- provenance chain  
- signature chain  
- distributed provenance anchors  
- ordering invariants  
- replay determinism requirements  

### **5.2 Provenance Requirements**

Provenance must include:

- creation event  
- modification events  
- signature chain  
- distributed anchors  
- ordering invariants  
- replay determinism  

### **5.3 Distributed Provenance Requirements**

Distributed provenance must include:

- cross‑partition ordering consistency  
- chain completeness  
- replay determinism  
- drift detection metadata  

---

## **6. Compatibility, Stability, Drift & Consistency Requirements**

### **6.1 Compatibility Matrix**

The compatibility matrix defines compatibility with:

- schema versions  
- routing versions  
- provider capabilities  
- persona capabilities  
- distributed substrate versions  
- certification levels  
- stability envelope profiles  

### **6.2 Stability Envelope Profile**

The stability envelope profile defines:

- min/target/max/tolerance/severity  
- latency, throughput, error rate, consistency, recovery SLOs  
- cache behaviour SLOs  
- distributed consistency SLOs  

### **6.3 Drift Detection Requirements**

Drift detection requirements define:

- schema drift rules  
- routing drift rules  
- certification drift rules  
- provenance drift rules  
- fastlane drift rules  
- distributed drift rules  
- stability envelope drift rules  

### **6.4 Distributed Consistency Requirements**

Distributed consistency requirements define:

- routing consistency  
- schema consistency  
- certification consistency  
- provenance consistency  
- fastlane consistency  
- registry consistency  
- stability envelope consistency  

---
