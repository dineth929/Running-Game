"""Centralized path helpers for assets and saved game data."""

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = PROJECT_ROOT / "assets"
IMAGES_DIR = ASSETS_DIR / "images"
AUDIO_DIR = ASSETS_DIR / "audio"
if getattr(sys, "frozen", False):   # running as .exe
    DATA_DIR = Path(sys.executable).parent / "data"
else:
    DATA_DIR = PROJECT_ROOT / "data"


def audio_path(filename: str) -> str:
    """Return the absolute path to an audio file."""
    return str(AUDIO_DIR / filename)


def image_path(*parts: str) -> str:
    """Return the absolute path to an image file under assets/images."""
    return str(IMAGES_DIR.joinpath(*parts))


def character_image(animal: str, filename: str) -> str:
    """Return the absolute path to a character sprite for Cat or Dog."""
    return str(IMAGES_DIR / "characters" / animal.lower() / filename)


def data_path(*parts: str) -> str:
    """Return the absolute path to a save/config text file under data."""
    return str(DATA_DIR.joinpath(*parts))
