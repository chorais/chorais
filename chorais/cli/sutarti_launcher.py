"""
Sutarti Launcher for CEIT‑2.8.0.

Embeds Chorais runtime inside Sutarti for distributed execution.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Mapping, Optional


@dataclass(frozen=True, slots=True)
class SutartiConfig:
    """Sutarti configuration."""
    
    host: str = "localhost"
    """Sutarti host."""
    
    port: int = 9999
    """Sutarti port."""
    
    cluster_name: str = "chorais"
    """Cluster name."""
    
    workers: int = 4
    """Number of workers."""
    
    loglevel: str = "info"
    """Log level."""
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "host": self.host,
            "port": self.port,
            "cluster_name": self.cluster_name,
            "workers": self.workers,
            "loglevel": self.loglevel,
        }


@dataclass(frozen=True, slots=True)
class ChoraisEmbedConfig:
    """Chorais embedding configuration."""
    
    routing_enabled: bool = True
    """Enable routing layer."""
    
    governance_enabled: bool = True
    """Enable governance checks."""
    
    provenance_enabled: bool = True
    """Enable provenance collection."""
    
    determinism_enabled: bool = True
    """Enable determinism gates."""
    
    replay_enabled: bool = True
    """Enable replay validation."""
    
    registry_enabled: bool = True
    """Enable registry consistency."""
    
    observability_enabled: bool = True
    """Enable observability collection."""
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "routing_enabled": self.routing_enabled,
            "governance_enabled": self.governance_enabled,
            "provenance_enabled": self.provenance_enabled,
            "determinism_enabled": self.determinism_enabled,
            "replay_enabled": self.replay_enabled,
            "registry_enabled": self.registry_enabled,
            "observability_enabled": self.observability_enabled,
        }


class SutartiLauncher:
    """Launcher for Sutarti with embedded Chorais."""
    
    def __init__(
        self,
        sutarti_config: Optional[SutartiConfig] = None,
        chorais_config: Optional[ChoraisEmbedConfig] = None,
    ):
        """
        Initialize launcher.
        
        Args:
            sutarti_config: Sutarti configuration
            chorais_config: Chorais embedding configuration
        """
        self.sutarti_config = sutarti_config or SutartiConfig()
        self.chorais_config = chorais_config or ChoraisEmbedConfig()
        self.process: Optional[Any] = None
        self.is_running = False
    
    def start(self) -> bool:
        """
        Start Sutarti with embedded Chorais.
        
        Returns:
            True if started successfully
        """
        try:
            # This is a placeholder implementation
            # In a real scenario, this would spawn a subprocess or call Sutarti API
            
            print(f"Starting Sutarti cluster: {self.sutarti_config.cluster_name}")
            print(f"  Host: {self.sutarti_config.host}")
            print(f"  Port: {self.sutarti_config.port}")
            print(f"  Workers: {self.sutarti_config.workers}")
            print()
            print("Embedding Chorais runtime...")
            print(f"  Routing: {self.chorais_config.routing_enabled}")
            print(f"  Governance: {self.chorais_config.governance_enabled}")
            print(f"  Provenance: {self.chorais_config.provenance_enabled}")
            print(f"  Determinism: {self.chorais_config.determinism_enabled}")
            print(f"  Replay: {self.chorais_config.replay_enabled}")
            print(f"  Registry: {self.chorais_config.registry_enabled}")
            print(f"  Observability: {self.chorais_config.observability_enabled}")
            print()
            print("Chorais embedded successfully!")
            print(f"Available at: http://{self.sutarti_config.host}:{self.sutarti_config.port}")
            
            self.is_running = True
            return True
        
        except Exception as exc:
            print(f"Failed to start Sutarti: {exc}")
            return False
    
    def stop(self) -> bool:
        """
        Stop Sutarti.
        
        Returns:
            True if stopped successfully
        """
        try:
            if self.is_running:
                print(f"Stopping Sutarti cluster: {self.sutarti_config.cluster_name}")
                self.is_running = False
                return True
            return False
        
        except Exception as exc:
            print(f"Failed to stop Sutarti: {exc}")
            return False
    
    def get_status(self) -> Mapping[str, Any]:
        """
        Get Sutarti status.
        
        Returns:
            Status dictionary
        """
        return {
            "running": self.is_running,
            "sutarti_config": self.sutarti_config.to_dict(),
            "chorais_config": self.chorais_config.to_dict(),
            "endpoint": f"http://{self.sutarti_config.host}:{self.sutarti_config.port}" if self.is_running else None,
        }
    
    def get_routes(self) -> Mapping[str, Any]:
        """
        Get available API routes.
        
        Returns:
            Routes dictionary
        """
        if not self.is_running:
            return {"error": "Sutarti not running"}
        
        # CEIT‑2.7.X extension points will plug routing endpoints here
        return {
            "routes": [
                {
                    "path": "/api/chorais/run",
                    "method": "POST",
                    "description": "Run a chord file",
                },
                {
                    "path": "/api/chorais/routing/plan",
                    "method": "POST",
                    "description": "Get routing plan for execution",
                },
                {
                    "path": "/api/chorais/registry/inspect",
                    "method": "GET",
                    "description": "Inspect registry state",
                },
                {
                    "path": "/api/chorais/governance/audit",
                    "method": "POST",
                    "description": "Run governance audit",
                },
                {
                    "path": "/api/chorais/provenance/lineage",
                    "method": "GET",
                    "description": "Get provenance lineage",
                },
            ],
            "note": "Additional distributed endpoints will be available in CEIT‑2.7.X",
        }


class SutartiManager:
    """Manager for multiple Sutarti instances."""
    
    def __init__(self):
        """Initialize manager."""
        self.launchers: dict[str, SutartiLauncher] = {}
    
    def create_launcher(
        self,
        instance_name: str,
        sutarti_config: Optional[SutartiConfig] = None,
        chorais_config: Optional[ChoraisEmbedConfig] = None,
    ) -> SutartiLauncher:
        """
        Create a new launcher instance.
        
        Args:
            instance_name: Instance name
            sutarti_config: Sutarti configuration
            chorais_config: Chorais configuration
            
        Returns:
            Launcher instance
        """
        launcher = SutartiLauncher(sutarti_config, chorais_config)
        self.launchers[instance_name] = launcher
        return launcher
    
    def get_launcher(self, instance_name: str) -> Optional[SutartiLauncher]:
        """
        Get launcher instance.
        
        Args:
            instance_name: Instance name
            
        Returns:
            Launcher instance or None
        """
        return self.launchers.get(instance_name)
    
    def list_instances(self) -> Mapping[str, Any]:
        """
        List all instances.
        
        Returns:
            Instances dictionary
        """
        instances = {}
        for name, launcher in self.launchers.items():
            instances[name] = launcher.get_status()
        return instances
    
    def start_all(self) -> bool:
        """
        Start all instances.
        
        Returns:
            True if all started successfully
        """
        success = True
        for launcher in self.launchers.values():
            if not launcher.start():
                success = False
        return success
    
    def stop_all(self) -> bool:
        """
        Stop all instances.
        
        Returns:
            True if all stopped successfully
        """
        success = True
        for launcher in self.launchers.values():
            if not launcher.stop():
                success = False
        return success
