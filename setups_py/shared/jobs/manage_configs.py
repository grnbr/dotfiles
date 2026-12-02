import logging
import shutil
import time
from pathlib import Path

from setups_py.shared.paths import REPO_ROOT

logger = logging.getLogger(__name__)

CONFIGS_DIR = REPO_ROOT / "configs"
DEST_DIR = Path.home() / ".config"
BACKUP_DIR = Path.home() / ".config.bak"

SKIPPED_MAIN = {"systemd"}


def apply_config(config_name: str) -> None:
    source = CONFIGS_DIR / config_name
    target = DEST_DIR / source.name

    if not source.exists():
        logger.warning("SKIP: %s not found", source.name)
        return

    if target.is_symlink() and target.resolve() == source.resolve():
        logger.info("OK: %s already linked", target.name)
        return

    DEST_DIR.mkdir(parents=True, exist_ok=True)
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)

    _backup(target)
    _remove(target)

    target.symlink_to(source)
    logger.info("LINKED: %s -> %s", target, source)


def _backup(target: Path) -> None:
    if not target.exists() and not target.is_symlink():
        return

    backup = BACKUP_DIR / f"{target.name}.{time.time_ns()}"

    if target.is_dir() and not target.is_symlink():
        shutil.copytree(target, backup, symlinks=True)
    else:
        shutil.copy2(target, backup, follow_symlinks=False)


def _remove(target: Path) -> None:
    if target.is_symlink() or target.is_file():
        target.unlink()
    elif target.is_dir():
        shutil.rmtree(target)


def apply_configs(*optional_names: str) -> None:
    for name in _main_config_names():
        apply_config(f"main/{name}")

    for name in optional_names:
        apply_config(f"optional/{name}")


def _main_config_names() -> list[str]:
    return sorted(
        item.name
        for item in (CONFIGS_DIR / "main").iterdir()
        if item.name not in SKIPPED_MAIN
    )


def unlink_config(config_name: str) -> None:
    source = CONFIGS_DIR / config_name
    target = DEST_DIR / source.name

    if not target.is_symlink():
        logger.warning("SKIP: %s is not a symlink", target)
        return

    if target.resolve() != source.resolve():
        logger.warning("SKIP: %s points somewhere else", target)
        return

    target.unlink()
    logger.info("UNLINKED: %s -> %s", target, source)
