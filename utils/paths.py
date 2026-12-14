from pathlib import Path
from sys import platform

APP_NAME = "PyArt"
APP_DIR = Path.home() / f".{APP_NAME}"
DATA_DIR = APP_DIR / "data"
IMG_DIR = APP_DIR / "img"


def ensure_dirs() -> None:
    for dir in [APP_DIR, DATA_DIR, IMG_DIR]:
        dir.mkdir(parents=True, exist_ok=True)


ensure_dirs()
