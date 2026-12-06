import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from app import app

def test_health_endpoint():
    client = app.test_client()
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"

def test_documentos_endpoint():
    client = app.test_client()
    response = client.get('/api/documentos')
    assert response.status_code == 200
    data = response.get_json()
    assert "documentos" in data
    assert len(data["documentos"]) > 0