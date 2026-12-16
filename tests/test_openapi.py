import json
from pathlib import Path

from reservations.app import create_app
from reservations.config import Settings

SPEC = Path(__file__).parents[1] / "openapi" / "openapi.json"


def test_openapi_matches_committed_spec():
    committed = json.loads(SPEC.read_text())
    assert create_app(Settings()).openapi() == committed, (
        "API changed: run `uv run python -m reservations.export_openapi > openapi/openapi.json` and commit it"
    )
