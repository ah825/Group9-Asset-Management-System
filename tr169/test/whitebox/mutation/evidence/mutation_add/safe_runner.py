from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from src.storage import add_asset


def random_add_asset(
    asset_id: str,
    name: str,
    category: str,
    value: str,
    status: str,
    location: str
) -> bool:

    inputs = [
        asset_id,
        name,
        category,
        value,
        status,
        location
    ]

    if not all(isinstance(item, str) for item in inputs):
        return False

    with TemporaryDirectory() as directory:
        root = Path(directory)
        path = root / "data" / "assets.json"

        path.parent.mkdir()
        path.write_text('{"assets": []}')

        with patch("src.storage.PROJECT_ROOT", root):
            with patch("builtins.input", side_effect=inputs):
                return add_asset()