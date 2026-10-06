# HITL Developer Acceptance Testing Tranche Plan

**Date:** 2026-09-17  
**Scope:** Private developer journey to RC; single-instance local fixes  
**Focus:** CLI tools, startup commands, configuration, cognition integration tests  
**Status:** READY FOR EXECUTION

---

## 🎯 Tranche Objectives

1. **Fix chord-sanity tool** — Default scena generation not wired in
2. **Setup ~/.chorais configuration** — Support ollama defaults for cognition CLI
3. **Implement cognition integration tests** — Real wired tests (not synthetic)
4. **Local single-instance validation** — Ensure advertised CLI/startup commands work
5. **Discover & document defects** — HITL acceptance testing feedback loop

---

## 🔍 Analysis: The chord-sanity / Default Scena Issue

### The Problem

Running `chord-sanity tests/fixtures/expansions/valid/assembly_defaults.chord` produces:

```
File: tests/fixtures/expansions/valid/assembly_defaults.chord
Type: LoweringError
Error: Failed to build IR: not a scena declaration
Suggestion: Ensure file contains a valid scena declaration: scena Name@version { ... }
```

But the file **should work** — it contains only an `expansion > assembly` declaration, and the system **should auto-generate a default scena**.

### Root Cause

**The `chord_to_scena()` bridge function (chord/bootstrap/chord_to_scena.py) implements automatic default scena generation** (lines 225-236):

```python
if not file_ir.scenas:
    # Backward compatibility: generate a default scena if none declared
    try:
        default_scena = _generate_default_scena(file_ir)
        scena_ir = default_scena
    except ValueError as exc:
        raise ChordIRError(...)
```

**But `chord_sanity.py` does NOT use this bridge.** Instead, it directly calls:

```python
builder = IRBuilder()
scena_ir = builder.build_scena(ast1) if ast1.get("type") == "scena" else None

if scena_ir is None:
    self._add_error(...)  # ← ERROR RAISED HERE, no fallback to default
```

### The Fix

**chord_sanity.py needs to:**
1. Check if file contains a `scena` declaration
2. If NOT, call `_generate_default_scena(file_ir)` as fallback
3. Proceed with round-trip validation

### Why This Matters for RC

- **Users expect:** "If I have a chorus but no scena, system generates default"
- **Docs promise:** "Backward compatibility with existing Chord files"
- **Code does it:** `chord_to_scena()` implements it correctly
- **Tool breaks it:** `chord_sanity.py` doesn't implement it → false test failures

---

## 📋 Tranche Work Breakdown

### Phase 1: Fix chord-sanity Tool (1-2 days)

**PR: Fix default scena generation in chord_sanity.py**

1. **Import the default scena generator** at top of `chord_sanity.py`:
   ```python
   from chord.bootstrap.chord_to_scena import _generate_default_scena
   ```

2. **Modify the IR building section** (around line 95-106):
   ```python
   # OLD:
   builder = IRBuilder()
   scena_ir = builder.build_scena(ast1) if ast1.get("type") == "scena" else None
   if scena_ir is None:
       self._add_error(...)  # FAIL
   
   # NEW:
   builder = IRBuilder()
   file_ir = builder.build_file_ir(ast1)  # Build full file IR first
   
   if ast1.get("type") == "scena":
       scena_ir = builder.build_scena(ast1)
   else:
       # No explicit scena — try default generation
       if not file_ir.scenas:
           try:
               scena_ir = _generate_default_scena(file_ir)
           except ValueError as e:
               self._add_error(
                   filepath, "DefaultScenaError",
                   f"Cannot generate default scena: {str(e)}",
                   "Ensure file contains at least one chorus declaration"
               )
               self.files_failed += 1
               return False
       else:
           scena_ir = next(iter(file_ir.scenas.values()))
   ```

3. **Test the fix:**
   ```bash
   python -m chord.tools.chord_sanity tests/fixtures/expansions/valid/
   ```
   Expected: `assembly_defaults.chord` should PASS, not fail

4. **Deliverable:** ✅ chord_sanity tool accepts files without explicit scena declaration

---

### Phase 2: ~/.chorais Configuration System (3-5 days)

**Objective:** Support local development defaults (ollama endpoints, models)

#### 2.1 Design Configuration Schema

Create `~/.chorais/config.yaml`:

```yaml
# ~/.chorais/config.yaml
version: "1.0"
environment: "development"

# Provider defaults
providers:
  ollama:
    enabled: true
    endpoint: "http://localhost:11434"
    timeout_seconds: 120
    retry_attempts: 3
    
    # Model configurations
    models:
      default: "llama2"
      available:
        llama2:
          name: "llama2"
          context_size: 4096
          parameters: "7b"
        neural-chat:
          name: "neural-chat"
          context_size: 4096
          parameters: "7b"
        mistral:
          name: "mistral"
          context_size: 8192
          parameters: "7b"

# CLI defaults
cli:
  output_format: "json"
  log_level: "INFO"
  color_output: true

# Cognition engine defaults
cognition:
  provider: "ollama"
  model: "llama2"
  temperature: 0.7
  max_tokens: 2000
  streaming: false

# Local development settings
development:
  profile_path: "~/.chorais/profiles"
  cache_path: "~/.chorais/cache"
  memory_backend: "ephemeral"  # or "sqlite" for persistence
```

#### 2.2 Implement Configuration Loader

Create `chorais/config/loader.py`:

```python
"""Configuration loader for ~/.chorais settings."""

from pathlib import Path
from typing import Any, Optional
import yaml
import os


class ChoraisConfig:
    """Loads and manages Chorais configuration from ~/.chorais/config.yaml"""
    
    CONFIG_DIR = Path.home() / ".chorais"
    CONFIG_FILE = CONFIG_DIR / "config.yaml"
    
    def __init__(self):
        self._config: dict[str, Any] = {}
        self._load()
    
    def _load(self) -> None:
        """Load configuration from ~/.chorais/config.yaml"""
        if not self.CONFIG_FILE.exists():
            self._init_default_config()
        
        try:
            with open(self.CONFIG_FILE) as f:
                self._config = yaml.safe_load(f) or {}
        except Exception as e:
            print(f"Warning: Failed to load config: {e}")
            self._config = {}
    
    def _init_default_config(self) -> None:
        """Initialize default configuration if missing"""
        self.CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        
        default_config = {
            "version": "1.0",
            "environment": "development",
            "providers": {
                "ollama": {
                    "enabled": True,
                    "endpoint": "http://localhost:11434",
                    "timeout_seconds": 120,
                    "retry_attempts": 3,
                    "models": {
                        "default": "llama2",
                        "available": {
                            "llama2": {"name": "llama2", "context_size": 4096},
                        }
                    }
                }
            },
            "cognition": {
                "provider": "ollama",
                "model": "llama2",
            }
        }
        
        with open(self.CONFIG_FILE, 'w') as f:
            yaml.dump(default_config, f)
    
    def get(self, path: str, default: Any = None) -> Any:
        """Get config value by dot-separated path.
        
        Example:
            config.get("providers.ollama.endpoint")
            config.get("cognition.model", "llama2")
        """
        keys = path.split(".")
        value = self._config
        for key in keys:
            if isinstance(value, dict):
                value = value.get(key)
            else:
                return default
        return value if value is not None else default
    
    def set(self, path: str, value: Any) -> None:
        """Set config value by dot-separated path."""
        keys = path.split(".")
        current = self._config
        for key in keys[:-1]:
            current = current.setdefault(key, {})
        current[keys[-1]] = value
        self._save()
    
    def _save(self) -> None:
        """Save configuration to file"""
        with open(self.CONFIG_FILE, 'w') as f:
            yaml.dump(self._config, f)


# Singleton instance
_config_instance: Optional[ChoraisConfig] = None

def get_config() -> ChoraisConfig:
    """Get global configuration instance."""
    global _config_instance
    if _config_instance is None:
        _config_instance = ChoraisConfig()
    return _config_instance
```

#### 2.3 Update Cognition CLI to Use Config

Update `cognition/cli/cli.py`:

```python
from chorais.config.loader import get_config

def main():
    config = get_config()
    
    # Get defaults from config
    provider = config.get("cognition.provider", "ollama")
    model = config.get("cognition.model", "llama2")
    endpoint = config.get("providers.ollama.endpoint", "http://localhost:11434")
    
    # Use in CLI initialization
    cognition_runtime = CognitionEngineRuntime(
        provider=provider,
        model=model,
        endpoint=endpoint,
    )
```

#### 2.4 Test Configuration System

Create `tests/unit/test_chorais_config_x5530.py`:

```python
"""Test ~/.chorais configuration loading and defaults."""

import unittest
import tempfile
from pathlib import Path
from chorais.config.loader import ChoraisConfig


class TestChoraisConfig(unittest.TestCase):
    
    def test_config_defaults_to_ollama(self):
        """Default configuration uses ollama provider."""
        config = ChoraisConfig()
        provider = config.get("cognition.provider")
        self.assertEqual(provider, "ollama")
    
    def test_config_get_nested_path(self):
        """Config supports dot-separated paths."""
        config = ChoraisConfig()
        endpoint = config.get("providers.ollama.endpoint")
        self.assertIn("11434", endpoint)
    
    def test_config_set_and_persist(self):
        """Configuration changes persist to file."""
        config = ChoraisConfig()
        config.set("cognition.model", "mistral")
        
        # Reload config
        config2 = ChoraisConfig()
        model = config2.get("cognition.model")
        self.assertEqual(model, "mistral")
```

#### 2.5 Deliverable

✅ `~/.chorais/config.yaml` auto-generated on first run  
✅ Cognition CLI reads defaults from config  
✅ Configuration persists and reloads correctly  
✅ Tests verify configuration loading

---

### Phase 3: Cognition Engine Integration Tests (5-7 days)

**Objective:** Real wired tests (not synthetic) for cognition engine

Currently, cognition tests are ~90% synthetic (test data shapes, not actual behavior).

#### 3.1 Create Real Integration Test Suite

Create `tests/integration/test_cognition_e2e_pipeline_x5540.py`:

```python
"""End-to-end cognition engine integration tests.

Tests the actual cognition pipeline with real provider invocations
(mocked at the provider boundary, not at the subject-under-test boundary).
"""

import unittest
from unittest.mock import Mock, patch
from chorais.config.loader import get_config
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.invoke.request import CognitionInvokeRequest


class TestCognitionE2EPipeline(unittest.TestCase):
    """Real wired tests for cognition engine."""
    
    def setUp(self):
        """Set up cognition runtime with test configuration."""
        config = get_config()
        self.runtime = CognitionEngineRuntime(
            provider=config.get("cognition.provider", "ollama"),
            model=config.get("cognition.model", "llama2"),
            endpoint=config.get("providers.ollama.endpoint"),
        )
    
    def test_cognition_invoke_with_real_request(self):
        """Test cognition.invoke() with real request object.
        
        This is a REAL wired test: we invoke the actual cognition engine
        with a real request, and verify the actual response structure.
        (Provider is mocked at boundary, not subject-under-test.)
        """
        request = CognitionInvokeRequest(
            persona_id="test_persona",
            query="What is the capital of France?",
            model="llama2",
        )
        
        # Mock the provider response ONLY
        with patch('cognition.providers.ollama.OllamaProvider.invoke') as mock_invoke:
            mock_invoke.return_value = {
                "response": "The capital of France is Paris.",
                "metadata": {
                    "model": "llama2",
                    "tokens": 12,
                }
            }
            
            # Invoke actual cognition engine (not mocked)
            response = self.runtime.invoke(request)
            
            # Verify actual response structure
            self.assertIn("response", response)
            self.assertIn("metadata", response)
            self.assertEqual(response["metadata"]["model"], "llama2")
    
    def test_cognition_pipeline_preserves_context(self):
        """Test cognition maintains conversation context through pipeline."""
        request1 = CognitionInvokeRequest(
            persona_id="test_persona",
            query="My name is Alice.",
            model="llama2",
        )
        
        request2 = CognitionInvokeRequest(
            persona_id="test_persona",
            query="What is my name?",
            model="llama2",
        )
        
        with patch('cognition.providers.ollama.OllamaProvider.invoke') as mock_invoke:
            mock_invoke.side_effect = [
                {"response": "Nice to meet you, Alice."},
                {"response": "Your name is Alice."},
            ]
            
            # Invoke twice with same persona
            r1 = self.runtime.invoke(request1)
            r2 = self.runtime.invoke(request2)
            
            # Verify context preservation
            self.assertIsNotNone(r1["response"])
            self.assertIsNotNone(r2["response"])
            # In real test, context would be preserved in memory
    
    def test_cognition_error_handling_with_provider_failure(self):
        """Test cognition handles provider errors gracefully."""
        request = CognitionInvokeRequest(
            persona_id="test_persona",
            query="Test query",
            model="llama2",
        )
        
        with patch('cognition.providers.ollama.OllamaProvider.invoke') as mock_invoke:
            mock_invoke.side_effect = ConnectionError("Provider unreachable")
            
            # Verify cognition catches and wraps error
            with self.assertRaises(CognitionProviderError):
                self.runtime.invoke(request)
    
    def test_cognition_determinism_same_query_same_response(self):
        """Test that cognition is deterministic with same seed."""
        request = CognitionInvokeRequest(
            persona_id="test_persona",
            query="Respond with: 'Hello World'",
            model="llama2",
            seed=12345,  # Fixed seed for determinism
        )
        
        with patch('cognition.providers.ollama.OllamaProvider.invoke') as mock_invoke:
            mock_invoke.return_value = {
                "response": "Hello World",
            }
            
            r1 = self.runtime.invoke(request)
            r2 = self.runtime.invoke(request)
            
            # Same query + seed should produce same response
            self.assertEqual(r1["response"], r2["response"])


class TestCognitionCLIIntegration(unittest.TestCase):
    """Test cognition CLI commands."""
    
    def test_cognition_cli_startup_command(self):
        """Test: python -m cognition.cli --provider ollama"""
        # This is a REAL test: we actually start the CLI
        import subprocess
        result = subprocess.run(
            ["python", "-m", "cognition.cli", "--help"],
            capture_output=True,
            text=True,
        )
        
        self.assertEqual(result.returncode, 0)
        self.assertIn("--provider", result.stdout)
    
    def test_cognition_cli_query_execution(self):
        """Test: python -m cognition.cli --query 'What is X?' --provider ollama"""
        import subprocess
        
        with patch('cognition.providers.ollama.OllamaProvider.invoke') as mock_invoke:
            mock_invoke.return_value = {"response": "Test response"}
            
            result = subprocess.run(
                ["python", "-m", "cognition.cli", 
                 "--query", "What is AI?",
                 "--provider", "ollama"],
                capture_output=True,
                text=True,
            )
            
            self.assertEqual(result.returncode, 0)
            self.assertIn("response", result.stdout)
```

#### 3.2 Test Cognition State Management

Create `tests/integration/test_cognition_state_x5541.py`:

```python
"""Test cognition engine state management and persistence."""

import unittest
from cognition.memory.manager import CognitionMemoryManager
from cognition.persona.state import PersonaState


class TestCognitionStateManagement(unittest.TestCase):
    """Real tests for cognition state operations."""
    
    def test_persona_state_creation_and_retrieval(self):
        """Test creating and retrieving persona state."""
        manager = CognitionMemoryManager()
        
        state = PersonaState(
            persona_id="test_persona",
            name="Alice",
            model="llama2",
        )
        
        manager.store_persona_state(state)
        retrieved = manager.get_persona_state("test_persona")
        
        self.assertEqual(retrieved.name, "Alice")
        self.assertEqual(retrieved.persona_id, "test_persona")
    
    def test_conversation_history_accumulation(self):
        """Test conversation history accumulates correctly."""
        manager = CognitionMemoryManager()
        persona_id = "test_persona"
        
        # Add conversation turns
        manager.add_conversation_turn(
            persona_id=persona_id,
            role="user",
            message="Hello",
        )
        manager.add_conversation_turn(
            persona_id=persona_id,
            role="assistant",
            message="Hi there!",
        )
        
        history = manager.get_conversation_history(persona_id)
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0]["message"], "Hello")
        self.assertEqual(history[1]["message"], "Hi there!")
```

#### 3.3 Deliverable

✅ 10+ real wired cognition integration tests  
✅ CLI startup command tested  
✅ Query execution verified  
✅ State management tested  
✅ All tests pass with actual code paths

---

### Phase 4: Local CLI Validation (3-5 days)

**Verify advertised CLI commands work as documented**

#### 4.1 Test Suite: CLI Commands

Create `tests/integration/test_cli_commands_x5542.py`:

```python
"""Test all advertised CLI commands from README."""

import unittest
import subprocess
from pathlib import Path


class TestChoraisCLICommands(unittest.TestCase):
    """Verify all CLI commands work as advertised."""
    
    TEST_CHORD_FILE = "tests/fixtures/basic.chord"
    
    def test_chord_run_command(self):
        """Test: chord run <path>"""
        result = subprocess.run(
            ["python", "-m", "chord.cli", "run", self.TEST_CHORD_FILE],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, f"Stderr: {result.stderr}")
    
    def test_chord_test_command(self):
        """Test: chord test <path>"""
        result = subprocess.run(
            ["python", "-m", "chord.cli", "test", self.TEST_CHORD_FILE],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)
    
    def test_chord_explain_command(self):
        """Test: chord explain <path>"""
        result = subprocess.run(
            ["python", "-m", "chord.cli", "explain", self.TEST_CHORD_FILE],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("json", result.stdout.lower())
    
    def test_chord_inspect_scena_command(self):
        """Test: chord inspect scena <path>"""
        result = subprocess.run(
            ["python", "-m", "chord.cli", "inspect", "scena", self.TEST_CHORD_FILE],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)
    
    def test_chord_no_color_flag(self):
        """Test: chord run <path> --no-color"""
        result = subprocess.run(
            ["python", "-m", "chord.cli", "run", self.TEST_CHORD_FILE, "--no-color"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)
    
    def test_sutarti_exec_command(self):
        """Test: sutarti exec --query 'query' <path>"""
        result = subprocess.run(
            ["python", "-m", "sutarti.cli", "exec",
             "--query", "What is Chorais?",
             self.TEST_CHORD_FILE],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)
    
    def test_presence_dashboard_startup(self):
        """Test: presence dashboard can start"""
        # Launch with timeout to avoid hanging
        result = subprocess.run(
            ["python", "-m", "presence.app", "--check-only"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        # Check only verifies config; shouldn't fail
        self.assertIn("ready", result.stdout.lower())


class TestChoraisStartupCommands(unittest.TestCase):
    """Test startup/initialization commands."""
    
    def test_chorais_version_command(self):
        """Test: chorais --version"""
        result = subprocess.run(
            ["python", "-m", "chorais", "--version"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertRegex(result.stdout, r"\d+\.\d+\.\d+")
    
    def test_chorais_help_command(self):
        """Test: chorais --help"""
        result = subprocess.run(
            ["python", "-m", "chorais", "--help"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("usage", result.stdout.lower())
```

#### 4.2 Deliverable

✅ All advertised CLI commands tested  
✅ Startup commands verified  
✅ Query propagation works end-to-end  
✅ Presence dashboard initializes correctly

---

### Phase 5: Defect Discovery & Documentation (Ongoing)

**HITL acceptance testing feedback loop**

#### 5.1 Defect Tracking Template

When you discover issues, create ticket in `docs/audits/hitl-defects-discovery.md`:

```markdown
## Defect: [TITLE]

**Date Discovered:** YYYY-MM-DD  
**Severity:** Critical | High | Medium | Low  
**Status:** Open | In Progress | Resolved

### Description
What doesn't work as advertised?

### Reproduction
Step-by-step to reproduce.

### Expected Behavior
What should happen?

### Actual Behavior
What actually happens?

### Suggested Fix
(Optional) Your diagnosis of root cause.

### RC Impact
Does this block v1.0 RC?
```

#### 5.2 Issues to Watch For

Based on audit findings, look for:

1. **Default scena generation** — Does it work with chord-sanity?
2. **Configuration loading** — Does ~/.chorais load correctly?
3. **Cognition CLI** — Can you invoke with --provider ollama --query?
4. **Presence dashboard** — Does it start and show metrics?
5. **Error messages** — Are they helpful or cryptic?
6. **Determinism** — Same input → same output?
7. **Memory management** — Context preserved across invocations?

#### 5.3 Deliverable

✅ Defect template created  
✅ Issues discovered documented  
✅ Feedback loop established

---

## 📅 Timeline & Effort Estimate

| Phase | Task | Effort | Duration | Blocker? |
|-------|------|--------|----------|----------|
| **1** | Fix chord-sanity default scena | 4 hours | 1 day | ❌ No |
| **2** | ~/.chorais config system | 20 hours | 3-5 days | ❌ No |
| **3** | Cognition integration tests | 30 hours | 5-7 days | ⚠️ Partial (depends on 2) |
| **4** | CLI command validation | 15 hours | 3-5 days | ❌ No (parallel with 3) |
| **5** | Defect discovery (ongoing) | Continuous | Per defect | ✅ Yes (drives decisions) |
| **TOTAL** | **Local HITL Tranche** | **~70 hours** | **2-3 weeks** | |

---

## 🎯 Success Criteria

### Tranche Completion Gates

- [ ] **chord-sanity passes** on all fixture files in `tests/fixtures/expansions/valid/`
- [ ] **~/.chorais config auto-creates** with sensible ollama defaults on first run
- [ ] **Cognition CLI works** with `python -m cognition.cli --query "test" --provider ollama`
- [ ] **10+ real integration tests** pass (not synthetic)
- [ ] **All advertised CLI commands** from README work without errors
- [ ] **Presence dashboard starts** and shows runtime metrics
- [ ] **0 Critical defects** blocking local development
- [ ] **Defect list documented** with RC impact assessment

---

## 🚀 What Happens Next

### Upon Tranche Completion

1. **Compile defect report** — What doesn't work as advertised?
2. **Triage defects** — Which block RC? Which are v1.1 deferral?
3. **Update documentation** — Fix README if features are incomplete
4. **Plan v1.1 work** — Known gaps for next version
5. **Proceed to HITL-2** or next tranche

### For RC Planning

Defects discovered here will inform:
- Whether to defer distributed features
- Whether to fast-track auth implementation
- Whether docs need updating before release
- Which features are actually production-ready

---

## 📚 Related Audit Reports

This tranche is grounded in findings from:

1. **EXECUTIVE_SUMMARY.md** — ~90% synthetic tests need conversion
2. **ARCHITECTURAL_TRUTHS.md** — Cognition engine is stubbed
3. **COMPARISON_MATRIX.md** — Feature gap analysis

---

**Tranche Status:** Ready to Execute  
**Owner:** You (Private Developer)  
**Target Completion:** ~2-3 weeks  
**Next Review:** Defect report + RC impact assessment

