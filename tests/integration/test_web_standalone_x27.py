"""
Integration tests for standalone web server.
"""

import pytest
import time
import subprocess
import sys
import json
import requests
from pathlib import Path


@pytest.mark.slow
class TestStandaloneMode:
    """Tests for standalone web server mode."""
    
    def test_standalone_start_and_health(self, tmp_path):
        """Test starting standalone server and checking health."""
        # Create a minimal config
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
web:
  enabled: true
  mode: standalone
  port: 28080
  host: 127.0.0.1
  reload: false
""")
        
        # Start the server using the standalone CLI
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.standalone_cli", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            # Wait for server to start
            time.sleep(2)
            
            # Check health
            response = requests.get("http://127.0.0.1:28080/api/health", timeout=5)
            
            assert response.status_code == 200
            data = response.json()
            assert "status" in data
        finally:
            # Kill the server
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
    
    def test_standalone_root_endpoint(self, tmp_path):
        """Test standalone server root endpoint."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
web:
  enabled: true
  mode: standalone
  port: 28081
  host: 127.0.0.1
  reload: false
""")
        
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.standalone_cli", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            time.sleep(2)
            
            response = requests.get("http://127.0.0.1:28081/", timeout=5)
            
            assert response.status_code == 200
            data = response.json()
            assert data["status"] == "ok"
            assert "message" in data
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
    
    def test_standalone_runtime_story_endpoint(self, tmp_path):
        """Test standalone server runtime story endpoint."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
web:
  enabled: true
  mode: standalone
  port: 28082
  host: 127.0.0.1
  reload: false
""")
        
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.standalone_cli", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            time.sleep(2)
            
            response = requests.get("http://127.0.0.1:28082/api/runtime/story", timeout=5)
            
            assert response.status_code == 200
            data = response.json()
            assert data["status"] == "ok"
            assert "story" in data
            assert "human_readable" in data
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
    
    def test_standalone_artifacts_endpoint(self, tmp_path):
        """Test standalone server artifacts endpoint."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
web:
  enabled: true
  mode: standalone
  port: 28083
  host: 127.0.0.1
  reload: false
""")
        
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.standalone_cli", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            time.sleep(2)
            
            response = requests.get("http://127.0.0.1:28083/api/runtime/artifacts", timeout=5)
            
            assert response.status_code == 200
            data = response.json()
            assert data["status"] == "ok"
            assert "artifacts" in data
            
            artifacts = data["artifacts"]
            assert "determinism" in artifacts
            assert "governance" in artifacts
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
    
    def test_standalone_ready_endpoint(self, tmp_path):
        """Test standalone server ready endpoint."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
web:
  enabled: true
  mode: standalone
  port: 28084
  host: 127.0.0.1
  reload: false
""")
        
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.standalone_cli", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            time.sleep(2)
            
            response = requests.get("http://127.0.0.1:28084/api/ready", timeout=5)
            
            assert response.status_code == 200
            data = response.json()
            assert "ready" in data
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
