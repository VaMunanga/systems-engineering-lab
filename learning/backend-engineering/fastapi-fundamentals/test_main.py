from fastapi import FastAPI
from fastapi.testclient import TestClient
from main import app 

client = TestClient(app)

def test_get_vendors():
    response = client.get("/vendors")

    assert response.status_code == 200
    assert isinstance(response.json(),list)

