### **Cognitive Memory Contract (CMC) 1.0 — Memory Extraction Rules**

Memory items may be extracted from:

- `answer`  
- `reasoning`  
- `confidence`  
- `risk`  
- `dissent`  
- `context.memory_items_used`  

### **Memory Item Structure**

```json
{
  "source_trace": "string",
  "persona": "string",
  "timestamp": "string",
  "type": "fact | preference | constraint | observation",
  "content": "string",
  "confidence": 0.0
}
```

### **Extraction Rules**

- Only extract if confidence ≥ threshold (default 0.6)  
- Only extract if persona allows memory writing  
- Only extract if content is declarative  
- Never extract dissent items  
- Never extract hallucinated citations  

CMC ensures memory is **clean**, **safe**, and **useful**.

---