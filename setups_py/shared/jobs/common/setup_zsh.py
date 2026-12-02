import platform
import shutil
import subprocess
from pathlib import Path

from setups_py.shared.paths import REPO_ROOT

OH_MY_ZSH_URL = (
    "https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh"
)

OH_MY_ZSH_DIR = Path.home() / ".oh-my-zsh"
PLUGINS_DIR = Path.home() / ".oh-my-zsh/custom/plugins"

PLUGINS = {
    "zsh-autosuggestions": "https://github.com/zsh-users/zsh-autosuggestions",
    "zsh-syntax-highlighting": "https://github.com/zsh-users/zsh-syntax-highlighting",
}

STARSHIP_INSTALL = {
    "arch": [["sudo", "pacman", "-S", "--needed", "--noconfirm", "starship"]],
}

ZSHRC_SOURCE = REPO_ROOT / "shell/zshrc"
ZSHRC_LINK = Path.home() / ".zshrc"


def setup_zsh() -> None:
    _install_oh_my_zsh()
    _install_plugins()
    _install_starship()
    _set_default_shell()
    _link_zshrc()


def _install_oh_my_zsh() -> None:
    if OH_MY_ZSH_DIR.exists():
        return

    script = subprocess.run(
        ["curl", "-fsSL", OH_MY_ZSH_URL],
        check=True,
        capture_output=True,
        text=True,
    ).stdout

    subprocess.run(["sh", "-c", script, "", "--unattended"], check=True)


def _install_plugins() -> None:
    for name, url in PLUGINS.items():
        target = PLUGINS_DIR / name

        if target.exists():
            continue

        subprocess.run(["git", "clone", url, str(target)], check=True)


def _install_starship() -> None:
    distro = platform.freedesktop_os_release()["ID"]

    commands = STARSHIP_INSTALL.get(distro)

    if commands is None:
        raise RuntimeError(f"Unsupported distro: {distro}")

    for command in commands:
        subprocess.run(command, check=True)


def _set_default_shell() -> None:
    zsh_path = shutil.which("zsh")

    if zsh_path is None:
        raise RuntimeError("zsh not found in PATH")

    zsh_path = str(Path(zsh_path).resolve())

    subprocess.run(["chsh", "-s", zsh_path], check=True)


def _link_zshrc() -> None:
    ZSHRC_LINK.unlink(missing_ok=True)

    ZSHRC_LINK.symlink_to(ZSHRC_SOURCE)
