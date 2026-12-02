import logging
import shutil
from pathlib import Path

from setups_py.shared.utils.enable_service import enable_service

logger = logging.getLogger(__name__)


def setup_mpd() -> None:
    mpd_home = Path.home() / ".config" / "mpd"

    (mpd_home / "playlists").mkdir(parents=True, exist_ok=True)
    (Path.home() / ".local" / "state" / "mpd").mkdir(parents=True, exist_ok=True)

    if shutil.which("mpd") is None:
        logger.warning("SKIP: mpd is not installed")
        return

    enable_service("mpd", user=True)
