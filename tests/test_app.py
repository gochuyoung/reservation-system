from fastapi.testclient import TestClient

from reservations.app import create_app
from reservations.config import Settings

ALLOWED = "https://www.yogitribe.life"
client = TestClient(create_app(Settings(cors_origins=[ALLOWED])))


def test_probes():
    assert client.get("/healthz").status_code == 200
    assert client.get("/readyz").status_code == 200


def test_meta():
    assert client.get("/v1/meta").json().keys() == {"version", "commit"}


def test_cors_allowed_origin():
    r = client.get("/v1/meta", headers={"Origin": ALLOWED})
    assert r.headers["access-control-allow-origin"] == ALLOWED


def test_cors_unknown_origin_gets_no_header():
    r = client.get("/v1/meta", headers={"Origin": "https://evil.example"})
    assert "access-control-allow-origin" not in r.headers
