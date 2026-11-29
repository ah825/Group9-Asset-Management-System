import json
from pathlib import Path
from tempfile import TemporaryDirectory
from src.storage import save_asset


def random_save_asset(asset: dict) -> bool:
    with TemporaryDirectory() as directory:
        path = Path(directory) / "assets.json"

        path.write_text(
            json.dumps({"assets": []}),
            encoding="utf-8"
        )

        return save_asset(asset, path)