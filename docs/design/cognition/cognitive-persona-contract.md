
# ⭐ **CPC 1.0 — Cognitive Persona Contract**  
### *Defines the structure and semantics of persona metadata.*

Personas must be:

- deterministic  
- replayable  
- composable  
- introspectable  

### **CPC 1.0 — Persona Structure**

```json
{
  "id": "core/analyst",
  "revision": "1.0.0",
  "cognition": {
    "description": "string",
    "signature_hierarchy": [],
    "cognitive_priorities": [],
    "weighting_preferences": [],
    "temperament": {},
    "quantitative_capabilities": {},
    "memory": {}
  },
  "style": {},
  "constraints": {},
  "weights": {}
}
```

### **CPC 1.0 — Persona Behaviour Rules**

- Personas must not override CRC structure  
- Personas may influence:  
  - reasoning style  
  - dissent generation  
  - risk scoring  
  - confidence scoring  
  - memory extraction  
- Personas must be versioned  
- Personas must be deterministic  

CPC ensures personas behave like **stable cognitive modules**, not loose prompts.

---
