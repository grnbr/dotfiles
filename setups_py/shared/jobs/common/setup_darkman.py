import logging
import os
import shutil
import subprocess
from pathlib import Path

from setups_py.shared.utils.enable_service import enable_service

logger = logging.getLogger(__name__)

SOURCE_HANDLER = Path(__file__).parent / "darkman" / "handler.sh"

DARKMAN_DIR = Path.home() / ".local/share/darkman"
HANDLER_LINK = DARKMAN_DIR / "handler.sh"

WALLPAPER_DIR = Path.home() / "Pictures/Wallpapers"

CONFIG_DIR = Path.home() / ".config/darkman"
CONFIG_PATH = CONFIG_DIR / "config.yaml"


def setup_darkman() -> None:
    if shutil.which("darkman") is None:
        logger.warning("SKIP: darkman is not installed")
        return

    DARKMAN_DIR.mkdir(parents=True, exist_ok=True)
    WALLPAPER_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)

    if not SOURCE_HANDLER.is_file():
        raise FileNotFoundError(f"Handler not found: {SOURCE_HANDLER}")

    SOURCE_HANDLER.chmod(0o755)

    HANDLER_LINK.unlink(missing_ok=True)
    HANDLER_LINK.symlink_to(SOURCE_HANDLER)

    if not os.access(HANDLER_LINK, os.X_OK):
        logger.warning("Handler not executable: %s", HANDLER_LINK)

    if not CONFIG_PATH.exists():
        CONFIG_PATH.write_text("lat:\nlng:\n")

    enable_service("darkman", user=True)

    logger.info("darkman setup complete.")
