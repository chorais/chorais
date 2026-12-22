"""DM-M1 unit tests: DefaultsRegistry LLM provider defaults block.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-DEFAULTS-SUBSYSTEM-INTEGRATION-COMMISSION-01.

Covers:
- providers key loadable in both loaders (load_from_config / load_from_files)
- get_llm_provider_defaults() returns the mapping-keyed block
- closed field set: unknown fields rejected loudly (DP-11)
- literal `key` secret rejected loudly (DP-10); key_env accepted
- malformed values rejected loudly (positive-int budgets, allowed_models shape)
- absence of the providers key leaves the registry unchanged (AC-D6)
- validation errors cite the config source

Tests construct registries directly (never the global singleton) so the
suite is self-contained.
"""

from pathlib import Path

import pytest
import yaml

from chord.defaults import DefaultsRegistry


VALID_PROVIDERS = {
    "providers": {
        "llm": {
            "ollama": {
                "allowed_models": ["gemma4:12b", "gpt-oss"],
                "max_tokens": 16384,
                "num_ctx": 8192,
            },
            "openai": {
                "key_env": "OPENAI_API_KEY",
                "allowed_models": ["abc", "def"],
                "max_tokens": 65536,
            },
        }
    }
}


class TestProvidersBlockLoading:
    def test_load_from_config_accepts_providers_block(self):
        registry = DefaultsRegistry()
        registry.load_from_config({"defaults": VALID_PROVIDERS})
        assert registry._loaded
        llm = registry.get_llm_provider_defaults()
        assert set(llm) == {"ollama", "openai"}
        assert llm["ollama"]["allowed_models"] == ["gemma4:12b", "gpt-oss"]
        assert llm["ollama"]["max_tokens"] == 16384
        assert llm["ollama"]["num_ctx"] == 8192
        assert llm["openai"]["key_env"] == "OPENAI_API_KEY"

    def test_load_from_files_accepts_providers_block(self, tmp_path: Path):
        project = tmp_path / "chorais.yaml"
        project.write_text(yaml.safe_dump({"defaults": VALID_PROVIDERS}))
        registry = DefaultsRegistry()
        registry.load_from_files(project_config_path=project)
        llm = registry.get_llm_provider_defaults()
        assert llm["ollama"]["max_tokens"] == 16384

    def test_absent_providers_key_is_empty_not_error(self):
        registry = DefaultsRegistry()
        registry.load_from_config({"defaults": {"persona": {"metadata": {"max_tokens": 4096}}}})
        assert registry.get_llm_provider_defaults() == {}
        assert registry.get_persona_metadata_defaults()["max_tokens"] == 4096

    def test_not_loaded_returns_empty(self):
        registry = DefaultsRegistry()
        assert registry.get_llm_provider_defaults() == {}

    def test_to_dict_includes_providers(self):
        registry = DefaultsRegistry()
        registry.load_from_config({"defaults": VALID_PROVIDERS})
        data = registry.to_dict()
        assert data["providers"]["llm"]["ollama"]["num_ctx"] == 8192

    def test_get_llm_provider_defaults_returns_copies(self):
        registry = DefaultsRegistry()
        registry.load_from_config({"defaults": VALID_PROVIDERS})
        first = registry.get_llm_provider_defaults()
        first["ollama"]["max_tokens"] = 1
        assert registry.get_llm_provider_defaults()["ollama"]["max_tokens"] == 16384


class TestClosedFieldSetValidation:
    def test_unknown_field_rejected_loudly(self):
        registry = DefaultsRegistry()
        bad = {"providers": {"llm": {"ollama": {"max_tokens": 1024, "mystery": 1}}}}
        with pytest.raises(ValueError, match="mystery"):
            registry.load_from_config({"defaults": bad})

    def test_literal_key_secret_rejected_loudly(self):
        registry = DefaultsRegistry()
        bad = {"providers": {"llm": {"openai": {"key": "sk-super-secret"}}}}
        with pytest.raises(ValueError, match="forbidden field"):
            registry.load_from_config({"defaults": bad})

    def test_key_env_reference_accepted(self):
        registry = DefaultsRegistry()
        ok = {"providers": {"llm": {"openai": {"key_env": "OPENAI_API_KEY"}}}}
        registry.load_from_config({"defaults": ok})
        assert registry.get_llm_provider_defaults()["openai"]["key_env"] == "OPENAI_API_KEY"

    def test_non_positive_max_tokens_rejected(self):
        registry = DefaultsRegistry()
        bad = {"providers": {"llm": {"ollama": {"max_tokens": 0}}}}
        with pytest.raises(ValueError, match="positive integer"):
            registry.load_from_config({"defaults": bad})

    def test_boolean_max_tokens_rejected(self):
        registry = DefaultsRegistry()
        bad = {"providers": {"llm": {"ollama": {"max_tokens": True}}}}
        with pytest.raises(ValueError, match="positive integer"):
            registry.load_from_config({"defaults": bad})

    def test_non_positive_num_ctx_rejected(self):
        registry = DefaultsRegistry()
        bad = {"providers": {"llm": {"ollama": {"num_ctx": -1}}}}
        with pytest.raises(ValueError, match="positive integer"):
            registry.load_from_config({"defaults": bad})

    def test_empty_allowed_models_rejected(self):
        registry = DefaultsRegistry()
        bad = {"providers": {"llm": {"ollama": {"allowed_models": []}}}}
        with pytest.raises(ValueError, match="allowed_models"):
            registry.load_from_config({"defaults": bad})

    def test_non_string_allowed_models_rejected(self):
        registry = DefaultsRegistry()
        bad = {"providers": {"llm": {"ollama": {"allowed_models": ["ok", 7]}}}}
        with pytest.raises(ValueError, match="allowed_models"):
            registry.load_from_config({"defaults": bad})

    def test_blank_key_env_rejected(self):
        registry = DefaultsRegistry()
        bad = {"providers": {"llm": {"openai": {"key_env": "   "}}}}
        with pytest.raises(ValueError, match="key_env"):
            registry.load_from_config({"defaults": bad})

    def test_list_form_of_llm_block_rejected(self):
        # DP-5: the providers block is mapping-keyed, not a list.
        registry = DefaultsRegistry()
        bad = {"providers": {"llm": [{"ollama": {"max_tokens": 1024}}]}}
        with pytest.raises(ValueError, match="mapping"):
            registry.load_from_config({"defaults": bad})

    def test_providers_non_mapping_rejected(self):
        registry = DefaultsRegistry()
        with pytest.raises(ValueError, match="must be a mapping"):
            registry.load_from_config({"defaults": {"providers": ["nope"]}})

    def test_provider_entry_non_mapping_rejected(self):
        registry = DefaultsRegistry()
        bad = {"providers": {"llm": {"ollama": 1024}}}
        with pytest.raises(ValueError, match="must be a mapping"):
            registry.load_from_config({"defaults": bad})

    def test_validation_error_cites_source_path(self, tmp_path: Path):
        project = tmp_path / "chorais.yaml"
        project.write_text(
            yaml.safe_dump({"defaults": {"providers": {"llm": {"ollama": {"mystery": 1}}}}})
        )
        registry = DefaultsRegistry()
        with pytest.raises(ValueError, match=str(project)):
            registry.load_from_files(project_config_path=project)
