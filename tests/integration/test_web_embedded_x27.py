"""
Integration tests for embedded web server.
"""

import pytest
import time
import subprocess
import sys
import json
import requests
from pathlib import Path


@pytest.mark.slow
class TestEmbeddedMode:
    """Tests for embedded web server mode."""
    
    def test_embedded_start_and_health(self, tmp_path):
        """Test starting embedded server and checking health."""
        # Create a minimal config
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
web:
  enabled: true
  mode: embedded
  port: 18080
  host: 127.0.0.1
  reload: false
""")
        
        # Start the server
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.embedded", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            # Wait for server to start
            time.sleep(2)
            
            # Check health
            response = requests.get("http://127.0.0.1:18080/api/health", timeout=5)
            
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
    
    def test_embedded_root_endpoint(self, tmp_path):
        """Test embedded server root endpoint."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
web:
  enabled: true
  mode: embedded
  port: 18081
  host: 127.0.0.1
  reload: false
""")
        
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.embedded", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            time.sleep(2)
            
            response = requests.get("http://127.0.0.1:18081/", timeout=5)
            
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
    
    def test_embedded_runtime_summary_endpoint(self, tmp_path):
        """Test embedded server runtime summary endpoint."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
web:
  enabled: true
  mode: embedded
  port: 18082
  host: 127.0.0.1
  reload: false
""")
        
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.embedded", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            time.sleep(2)
            
            response = requests.get("http://127.0.0.1:18082/api/runtime/summary", timeout=5)
            
            assert response.status_code == 200
            data = response.json()
            assert data["status"] == "ok"
            assert "summary" in data
            assert "human_readable" in data
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
    
    def test_embedded_ready_endpoint(self, tmp_path):
        """Test embedded server ready endpoint."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
web:
  enabled: true
  mode: embedded
  port: 18083
  host: 127.0.0.1
  reload: false
""")
        
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.embedded", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            time.sleep(2)
            
            response = requests.get("http://127.0.0.1:18083/api/ready", timeout=5)
            
            assert response.status_code == 200
            data = response.json()
            assert "ready" in data
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
