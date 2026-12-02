import logging
from pathlib import Path

from setups_py.shared.jobs.manage_systemd import apply_systemd
from setups_py.shared.utils.enable_service import enable_service

logger = logging.getLogger(__name__)

OPTIONAL_SYSTEMD: list[str] = []
SYSTEMD_SERVICES: list[str] = ["NetworkManager", "bluetooth", "sshd", "sing-box"]
USER_SYSTEMD_SERVICES: list[str] = [
    "pipewire",
    "pipewire-pulse",
    "wireplumber",
    "xdg-desktop-portal",
    "cleanup-old-files.timer",
]
SYSTEMD_RUNTIME_DIR = Path("/run/systemd/system")


def setup_systemd() -> None:
    if not SYSTEMD_RUNTIME_DIR.exists():
        logger.warning("SKIP: systemd is not running")
        return

    apply_systemd(OPTIONAL_SYSTEMD)

    _enable_services()
    _enable_user_services()


def _enable_services() -> None:
    logger.info("Enabling systemd services...")

    for service in SYSTEMD_SERVICES:
        enable_service(service)


def _enable_user_services() -> None:
    logger.info("Enabling user systemd services...")

    for service in USER_SYSTEMD_SERVICES:
        enable_service(
            service,
            user=True,
        )
