import pytest
from app.main import app
from fastapi.testclient import TestClient

def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}

def test_notify_missing_key(client):
    payload = {"title": "Test", "message": "Test", "channels": ["desktop"]}
    r = client.post("/notify", json=payload)
    assert r.status_code == 403

def test_notify_valid(client, valid_headers):
    payload = {"title": "Test", "message": "Test", "channels": ["desktop"]}
    r = client.post("/notify", json=payload, headers=valid_headers)
    assert r.status_code == 202
    assert r.json()["status"] == "accepted"

def test_notify_invalid_channel(client, valid_headers):
    payload = {"title": "Test", "message": "Test", "channels": ["invalid"]}
    r = client.post("/notify", json=payload, headers=valid_headers)
    assert r.status_code == 422

def test_notify_email_without_recipient(client, valid_headers):
    payload = {"title": "Test", "message": "Test", "channels": ["email"]}
    r = client.post("/notify", json=payload, headers=valid_headers)
    assert r.status_code == 422