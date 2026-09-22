# H.2 Defaults Registry Integration Proposal

**Date:** 2026-09-17  
**Context:** Discovered existing DefaultsRegistry pattern in `chord/defaults.py`  
**Opportunity:** Unify H.2 persona metadata defaults with existing namespaced registry  
**Status:** Analysis + Proposal (not yet implemented)

---

## 🔍 Current State Analysis

### Existing DefaultsRegistry (`chord/defaults.py`)
```
✅ Strengths:
- Namespaced architecture (governance, scena, chorus, memory, cluster, assembly)
- Singleton pattern (global access, single source of truth)
- Configuration-driven (chorais.yaml)
- Full structural defaults (not just metadata)
- Deterministic serialization (sorted keys)

⚠️ Limitations:
- Only loads from chorais.yaml (project/global)
- No user home directory support (~/.chorais/)
- No metadata-level granularity (defaults whole structures)
- No type validation
- No injected_keys tracking (for audit)
```

### H.2 PersonaMetadataValidator (`assembly_lowering.py`)
```
✅ Strengths:
- Metadata-level granularity (only persona metadata keys)
- Type validation (strict whitelist)
- Injected keys tracking (audit trail)
- 3-tier hierarchy (explicit → registry → built-in)
- User home directory support (~/.chorais/defaults.json)

⚠️ Limitations:
- Flat structure (not namespaced)
- Standalone implementation (doesn't integrate with DefaultsRegistry)
- Direct file I/O (not configuration system)
- No singleton pattern (per-call method)
- Limited error context (no namespace context)
```

---

## 🎯 Unification Strategy

### Option A: Extend DefaultsRegistry (RECOMMENDED)

**Approach:** Add `persona.metadata` namespace to DefaultsRegistry

**Structure (in chorais.yaml or ~/.chorais/config.yaml):**
```yaml
defaults:
  governance:
    posture: default
    immutable: false
  
  scena:
    name: default_scena
    metadata:
      version: "1.0.0"
  
  chorus:
    name: default_chorus
    metadata:
      version: "1.0.0"
  
  # NEW: Persona namespace with metadata defaults
  persona:
    metadata:
      model: "gpt-4.1"
      temperature: 0.2
      max_tokens: 4096
      top_p: 1.0
      frequency_penalty: 0.0
      presence_penalty: 0.0
      system_prompt: ""
      capabilities: []
      governance_tags: []
      provenance_tags: []
  
  memory:
    stdlib:
      type: ephemeral
  
  cluster:
    name: default_cluster
```

**Benefits:**
- Single source of truth (DefaultsRegistry)
- Single configuration file (chorais.yaml)
- Consistent namespace pattern
- Centralized validation
- Support for org policies + user home overrides

### Option B: Migrate to YAML-based Config (Alternative)

**Approach:** Move `~/.chorais/defaults.json` → `~/.chorais/config.yaml`

**Structure:**
```yaml
chorais:
  defaults:
    persona:
      metadata:
        model: "gpt-4.1"
        temperature: 0.2
        # ...
```

**Benefits:**
- Human-readable (YAML vs JSON)
- Consistent with chorais.yaml at project level
- Easier manual editing

---

## 📊 Comparison Matrix

| Aspect | Current H.2 | Option A (Extend Registry) | Option B (Migrate to YAML) |
|--------|-------------|---------------------------|---------------------------|
| **Namespace** | Flat | ✅ Hierarchical | ✅ Hierarchical |
| **Config Format** | JSON | ✅ YAML | ✅ YAML |
| **Config File** | `~/.chorais/defaults.json` | `chorais.yaml` | `~/.chorais/config.yaml` |
| **Singleton** | No | ✅ Yes | ✅ Yes |
| **Type Validation** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Injected Keys** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Multi-Level Hierarchy** | 3-tier | ✅ N-tier | ✅ N-tier |
| **Error Context** | Limited | ✅ Full | ✅ Full |
| **Breaking Changes** | N/A | ✅ None | ⚠️ Migration needed |

---

## 🏗️ Implementation Plan (Option A - Recommended)

### Phase 1: Extend DefaultsRegistry

**File:** `chord/defaults.py`

```python
class DefaultsRegistry:
    """Registry for loaded default profiles from chorais.yaml."""
    
    def __init__(self):
        """Initialize empty defaults registry."""
        self._defaults: dict[str, Any] = {}
        self._loaded = False
    
    def load_from_config(self, config_data: dict[str, Any]) -> None:
        """Load defaults from chorais.yaml configuration."""
        defaults_section = config_data.get("defaults", {})
        self._defaults = {
            "governance": defaults_section.get("governance", ...),
            "scena": defaults_section.get("scena", ...),
            "chorus": defaults_section.get("chorus", ...),
            "memory": defaults_section.get("memory", ...),
            "cluster": defaults_section.get("cluster", ...),
            "assembly": defaults_section.get("assembly", ...),
            # NEW: Persona metadata namespace
            "persona": {
                "metadata": defaults_section.get("persona", {}).get("metadata", {})
            }
        }
        self._loaded = True
    
    # NEW: Getter for persona metadata defaults
    def get_persona_metadata_defaults(self) -> dict[str, Any]:
        """Get persona metadata defaults."""
        if not self._loaded:
            return {}  # Return empty, PersonaMetadataValidator will use built-ins
        return dict(self._defaults.get("persona", {}).get("metadata", {}))
```

### Phase 2: Integrate PersonaMetadataValidator with DefaultsRegistry

**File:** `chord/pipeline_v2/assembly_lowering.py`

```python
from chord.defaults import get_defaults

class PersonaMetadataValidator:
    """Centralized metadata validation for H.2 persona semantics."""
    
    @staticmethod
    def validate(metadata: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate and normalize metadata.
        
        Three-Tier Default Hierarchy:
        1. Explicit in persona metadata (highest priority)
        2. Registry defaults (from DefaultsRegistry) (medium priority)
        3. Built-in DEFAULT_METADATA (lowest priority)
        """
        # Start with built-in defaults
        normalized = dict(DEFAULT_METADATA)
        
        # Load and apply registry defaults (from chorais.yaml)
        registry_defaults = get_defaults().get_persona_metadata_defaults()
        normalized.update(registry_defaults)
        
        # Apply explicit metadata (override all)
        normalized.update(metadata)
        
        # Validate keys and return
        invalid_keys = set(normalized.keys()) - VALID_METADATA_KEYS
        if invalid_keys:
            raise PersonaResolutionError(...)
        
        return normalized
```

### Phase 3: Add User Home Config Support

**Goal:** Support `~/.chorais/config.yaml` for user-level overrides

```python
class DefaultsRegistry:
    """Registry for loaded default profiles from chorais.yaml and ~/.chorais/config.yaml."""
    
    @classmethod
    def load_from_project_and_user(cls) -> "DefaultsRegistry":
        """
        Load defaults from both project chorais.yaml and user ~/.chorais/config.yaml.
        
        Priority: User home overrides project defaults
        """
        registry = cls()
        
        # Load project defaults (if chorais.yaml exists)
        project_config = load_project_config()  # Implementation TBD
        if project_config:
            registry.load_from_config(project_config)
        
        # Load user defaults (if ~/.chorais/config.yaml exists)
        user_config_path = Path.home() / ".chorais" / "config.yaml"
        if user_config_path.exists():
            user_config = yaml.safe_load(user_config_path.read_text())
            # Merge user defaults over project defaults (user has priority)
            # ...
        
        return registry
```

---

## 🔄 Migration Path (No Breaking Changes)

### Current H.2 Implementation (SHORT TERM)
- ✅ Keep `PersonaMetadataValidator._load_registry_defaults()` as-is
- ✅ It reads from `~/.chorais/defaults.json`
- ✅ All 62 tests pass
- ✅ No changes needed now

### Phase 1 (NEXT: After H.3)
- Extend DefaultsRegistry in `chord/defaults.py`
- Add `get_persona_metadata_defaults()` method
- Keep backward compatibility

### Phase 2 (FUTURE: After H.4)
- Deprecate `~/.chorais/defaults.json`
- Support `~/.chorais/config.yaml` (new)
- Migration guide for users

### Phase 3 (FUTURE: v1.0+)
- Full unified system (chorais.yaml + ~/.chorais/config.yaml)
- Single registry pattern throughout

---

## 📋 Deferred Decision: Update H.2-DEFERRED-DECISIONS.md

**New Item:** D9 - Defaults Registry Unification

```markdown
### D9: Defaults Registry Unification → **H.4 or Post-RC**

**What was deferred:**
The persona metadata defaults loading mechanism currently uses:
- Isolated PersonaMetadataValidator._load_registry_defaults()
- Separate file: ~/.chorais/defaults.json (JSON format)
- Not integrated with existing DefaultsRegistry pattern

The existing DefaultsRegistry already supports:
- Namespaced structure (governance, scena, chorus, memory, cluster, assembly)
- Singleton pattern
- Configuration-driven approach (chorais.yaml)

**Proposal:** Unify these into a single system:
- Add "persona.metadata" namespace to DefaultsRegistry
- Use chorais.yaml as single source of truth
- Support ~/.chorais/config.yaml for user home overrides
- Maintain backward compatibility during transition

**Why defer?**
- H.2 is persona inheritance only; registry unification is broader scope
- DefaultsRegistry is used by other components; requires broader coordination
- Can be done post-RC without breaking H.2
- User files (~/.chorais/defaults.json) continue working

**Handoff to H.4/Post-RC:**
- Review: chord/defaults.py existing patterns
- Design: User home config support
- Implement: Unified defaults system
- Migrate: Users from .json → .yaml format
```

---

## ✅ Recommendations

### IMMEDIATE (Keep H.2 as-is)
1. ✅ Keep current PersonaMetadataValidator implementation
2. ✅ All 62 tests pass - no changes needed
3. ✅ Document this opportunity in deferred decisions (D9)

### SHORT TERM (After H.3)
1. Add `get_persona_metadata_defaults()` to DefaultsRegistry
2. Create integration test for unified system
3. Update PersonaMetadataValidator to use get_defaults() if available (with fallback)

### MEDIUM TERM (H.4 or Post-RC)
1. Full DefaultsRegistry unification
2. Support ~/.chorais/config.yaml
3. Deprecation path for ~/.chorais/defaults.json

### LONG TERM (v1.0+)
1. Single unified system (chorais.yaml + ~/.chorais/config.yaml)
2. Comprehensive documentation
3. Migration tooling for existing users

---

## 🎯 Benefits of Unification

### For Users
- **Single configuration file** (~/.chorais/config.yaml)
- **Consistent syntax** (YAML throughout)
- **Easier to understand** (all defaults in one place)
- **Namespace-aware errors** (better error messages)

### For Developers
- **Single registry pattern** (used consistently)
- **Reduced code duplication** (one load mechanism)
- **Easier testing** (mock one registry, not multiple)
- **Better type validation** (centralized validation logic)

### For Maintainers
- **Fewer files to maintain** (one defaults system)
- **Clearer architecture** (explicit namespace pattern)
- **Future extensibility** (easy to add new namespaces)
- **Audit trail** (injected_keys tracked per namespace)

---

## 📝 Impact Assessment

### On H.2
- ✅ **ZERO impact** - Current implementation works as-is
- ✅ Tests continue to pass
- ✅ No breaking changes needed
- ✅ Can proceed independently

### On Future Tranches
- ⚠️ H.3: No impact (scena merge semantics independent)
- ⚠️ H.4: May be affected (governance envelope may need unified defaults)
- ⚠️ Batch I: No impact (runtime execution independent)

### On Broader System
- ✅ Improves consistency
- ✅ Reduces technical debt
- ✅ Enables future harmonization
- ✅ No breaking changes if done carefully

---

## 🏁 Decision Request

### Question for Tech Lead (Calum)

**Should we:**

1. **Option A (RECOMMENDED):** Keep H.2 as-is, defer unification to H.4/Post-RC
   - ✅ No changes to H.2
   - ✅ 62 tests continue passing
   - ✅ Document opportunity in D9
   - ✅ Plan phase-based unification

2. **Option B:** Refactor H.2 now to use DefaultsRegistry
   - ⚠️ Changes to 2 files (defaults.py + assembly_lowering.py)
   - ⚠️ Requires extending DefaultsRegistry
   - ✅ Cleaner architecture sooner
   - ⚠️ Adds scope to H.2 (but minimal)

3. **Option C:** Something else entirely
   - Let's discuss alternatives

---

## 📚 Reference Documents

- `chord/defaults.py` — Existing DefaultsRegistry implementation
- `chord/pipeline_v2/assembly_lowering.py` — H.2 PersonaMetadataValidator
- `H.2-DEFERRED-DECISIONS.md` — Current deferred decisions log

---

**Document Status:** Analysis Complete, Awaiting Decision  
**Created:** 2026-09-17  
**Recommendation:** Option A (Defer to Post-RC, Document as D9)
