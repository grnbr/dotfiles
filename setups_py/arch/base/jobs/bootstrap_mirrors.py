import logging
import shutil
import subprocess

logger = logging.getLogger(__name__)

COUNTRIES: list[str] = [
    "Germany",
    "Finland",
    "Netherlands",
    "Poland",
    "Czechia",
    "Kazakhstan",
]


def bootstrap_mirrors() -> None:
    logger.info("Setting up mirrors...")
    _ensure_reflector()
    subprocess.run(
        [
            "sudo",
            "reflector",
            "--country",
            ",".join(COUNTRIES),
            "--latest",
            "30",
            "--protocol",
            "https",
            "--download-timeout",
            "10",
            "--save",
            "/etc/pacman.d/mirrorlist",
        ],
        check=True,
    )


def _ensure_reflector() -> None:
    if shutil.which("reflector") is None:
        logger.info("Installing reflector...")

        subprocess.run(
            ["sudo", "pacman", "-S", "--needed", "--noconfirm", "reflector"], check=True
        )
