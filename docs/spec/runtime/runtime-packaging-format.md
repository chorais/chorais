# 📘 **Runtime Packaging Format Specification (V1)**  
**Chorais Runtime Governance Contract**  
**Version:** 1.0.0  
**Status:** Draft (Pre‑Release)  
**Scope:** Runtime Packaging, Plugin Architecture, Registry, Precedence, Provenance, Governance, Distribution

---

## **1. Purpose and Scope**

This specification defines the **canonical packaging format** for all runtime components in Chorais, including:

- core runtime bundles  
- distributed substrate bundles  
- provider bundles  
- plugin bundles  
- capability packs  
- fastlane bundles  
- certification bundles  
- provenance bundles  

It establishes:

- packaging structure  
- metadata schema  
- provenance requirements  
- certification requirements  
- distribution rules  
- versioning rules  
- governance constraints  
- precedence and override semantics  

This specification addresses gaps identified in the audit:

> “Fastlane multi‑issuer cache indexing missing: no issuer‑scoped cache coherence.”  
> “Plugin architecture incomplete: no definition of packaging, certification, provenance, distribution, versioning, governance.”

### **Scope**

This specification applies to:

- all runtime packaging formats  
- all plugin packaging formats  
- all distributed packaging formats  
- all registry‑managed bundles  
- all governance‑controlled bundles  

It is a **governance‑level contract** and must be enforced uniformly across the cluster.

---

## **2. Conceptual Model**

### **2.1 Definition of a Runtime Package**

A **runtime package** is a deterministic, versioned, provenance‑attached bundle containing:

- code  
- metadata  
- governance constraints  
- precedence rules  
- certification state  
- provenance chain  
- compatibility matrix  
- distribution manifest  

Runtime packages are stored in the registry and distributed across the mesh.

### **2.2 Package Tuple**

Each package is represented as:

\[
P = \langle \text{id}, \text{version}, \text{type}, \text{metadata}, \text{provenance}, \text{certification}, \text{compatibility}, \text{distribution} \rangle
\]

Where:

- **id** — canonical dotted identifier  
- **version** — semver with build metadata  
- **type** — core/plugin/provider/capability/fastlane/certification/provenance  
- **metadata** — deterministic JSON metadata  
- **provenance** — chain of creation/modification events  
- **certification** — certification level and validation state  
- **compatibility** — schema, routing, provider, persona compatibility  
- **distribution** — partition and node distribution rules  

### **2.3 Package Types**

| Type | Description |
|------|-------------|
| **core** | runtime core bundle |
| **distributed** | distributed substrate bundle |
| **provider** | provider implementation bundle |
| **plugin** | plugin bundle (runtime extension) |
| **capability** | capability pack (identity, pipes, orchestration, etc.) |
| **fastlane** | fastlane cache bundle |
| **certification** | certification engine bundle |
| **provenance** | provenance engine bundle |

### **2.4 Deterministic Packaging**

All packages must be:

- deterministic  
- reproducible  
- canonicalised  
- provenance‑attached  
- signature‑verified  
- precedence‑aware  

---

## **3. Packaging Structure & Metadata Schema**

### **3.1 Directory Structure**

Each package must follow:

```
package/
    manifest.json
    metadata/
        governance.json
        precedence.json
        compatibility.json
        certification.json
        provenance.json
    src/
        ...
    tests/
        ...
    distribution/
        manifest.json
```

### **3.2 Manifest Schema**

The manifest must include:

- id  
- version  
- type  
- description  
- authors  
- stability envelope profile  
- certification level  
- provenance chain root  
- compatibility matrix  
- precedence rules  
- distribution rules  

### **3.3 Metadata Requirements**

#### **Governance Metadata**
Defines:

- overrideability  
- safety constraints  
- lifecycle rules  
- drift rules  

#### **Precedence Metadata**
Defines:

- canonical precedence  
- override semantics  
- merge semantics  

#### **Compatibility Metadata**
Defines compatibility with:

- schema versions  
- routing versions  
- provider capabilities  
- persona capabilities  
- distributed substrate versions  

#### **Certification Metadata**
Defines:

- certification level  
- validation state  
- certification provenance  

#### **Provenance Metadata**
Defines:

- creation event  
- modification events  
- signature chain  
- distributed provenance anchors  

#### **Distribution Metadata**
Defines:

- partition placement  
- node placement  
- replication rules  
- sync rules  

---

## **4. Packaging Rules & Invariants**

### **4.1 Deterministic Packaging**

Packages must be:

- reproducible  
- canonicalised  
- stable across builds  
- free of nondeterministic artefacts  

### **4.2 Provenance Requirements**

Every package must include:

- provenance chain  
- signature chain  
- distributed provenance anchors  
- deterministic ordering  

### **4.3 Certification Requirements**

Every package must include:

- certification level  
- certification validation state  
- certification provenance  

Certification must be:

- deterministic  
- reproducible  
- drift‑checked  

### **4.4 Compatibility Requirements**

Packages must declare:

- schema compatibility  
- routing compatibility  
- provider compatibility  
- persona compatibility  
- distributed substrate compatibility  

Compatibility must be validated at:

- load time  
- registry ingestion time  
- distributed sync time  

### **4.5 Precedence Requirements**

Packages must declare:

- canonical precedence  
- override semantics  
- merge semantics  

Precedence must be enforced by:

- registry  
- governance  
- distributed substrate  

### **4.6 Distribution Requirements**

Packages must declare:

- partition placement  
- node placement  
- replication rules  
- sync rules  

Distribution must be:

- deterministic  
- drift‑checked  
- SLO‑enforced  

---

## **5. Plugin Packaging Format**

### **5.1 Plugin Definition**

A plugin is a runtime extension packaged as:

- deterministic bundle  
- registry‑managed artefact  
- provenance‑attached  
- certification‑validated  
- precedence‑aware  
- compatibility‑checked  
- distributed‑propagated  

### **5.2 Plugin Manifest Requirements**

Plugins must declare:

- plugin id  
- plugin version  
- plugin type  
- capabilities provided  
- capabilities required  
- compatibility matrix  
- precedence rules  
- governance constraints  
- certification level  
- provenance chain  
- distribution rules  

### **5.3 Plugin Lifecycle**

Plugins must support:

- installation  
- activation  
- deactivation  
- upgrade  
- rollback  
- removal  

All lifecycle operations must be:

- provenance‑recorded  
- certification‑validated  
- drift‑checked  
- distributed‑propagated  

### **5.4 Plugin Governance**

Plugins must comply with:

- registry governance  
- precedence governance  
- certification governance  
- provenance governance  
- stability envelope governance  
- drift detection governance  

### **5.5 Plugin Distribution**

Plugins must declare:

- partition placement  
- node placement  
- replication rules  
- sync rules  

Distribution must be:

- deterministic  
- drift‑checked  
- SLO‑enforced  

---

## **6. Administrator & Deployer Controls**

### **Configurable**

Administrators may configure:

- package precedence  
- plugin activation rules  
- distribution rules  
- compatibility overrides  
- certification thresholds  
- stability envelope profiles  
- drift tolerances  

### **Non‑Configurable (Global Invariants)**

The following cannot be overridden:

- provenance ordering  
- certification integrity  
- schema correctness  
- routing loop prohibition  
- registry consistency  
- stability envelope invariants  
- safety‑critical SLOs  
- deterministic packaging rules  

These invariants are enforced by governance and must remain stable across all deployments.

---
