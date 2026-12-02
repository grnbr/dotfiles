import logging
import subprocess

logger = logging.getLogger(__name__)


def enable_service(service: str, user: bool = False) -> None:
    if user:
        command = ["systemctl", "--user", "enable", "--now", service]
        kind = "user service"
    else:
        command = ["sudo", "systemctl", "enable", "--now", service]
        kind = "service"

    result = subprocess.run(command, check=False)

    if result.returncode != 0:
        logger.warning("FAILED: could not enable %s %s", kind, service)
