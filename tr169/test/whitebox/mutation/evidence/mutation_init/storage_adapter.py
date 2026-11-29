from pathlib import Path
from tempfile import TemporaryDirectory
from src.storage import init_storage


def random_init_storage(filename: str) -> bool:
    if not isinstance(filename, str):
        return False

    if "\x00" in filename:
        return False

    with TemporaryDirectory() as directory:
        safe_name = Path(filename).name

        if safe_name in ("", ".", "..", "/"):
            return False

        path = Path(directory) / safe_name

        return init_storage(path)


def random_init_storage_state(filename: str, state: int) -> bool:
    if not isinstance(filename, str):
        return False

    if "\x00" in filename:
        return False

    safe_name = Path(filename).name

    if safe_name in ("", ".", "..", "/"):
        return False

    if type(state) is not int or state not in (0, 1, 2, 3):
        return False

    with TemporaryDirectory() as directory:
        path = Path(directory) / safe_name

        if state == 1:
            path.write_text('{"assets": []}', encoding="utf-8")

        elif state == 2:
            path.mkdir()

        elif state == 3:
            path.write_text("invalid JSON", encoding="utf-8")

        return init_storage(path)