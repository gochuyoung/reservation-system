"""Print the OpenAPI spec. Usage: uv run python -m reservations.export_openapi > openapi/openapi.json"""

import json

from reservations.app import create_app
from reservations.config import Settings

print(json.dumps(create_app(Settings()).openapi(), indent=2, sort_keys=True))
