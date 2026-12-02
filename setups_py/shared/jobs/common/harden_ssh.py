import shutil
import subprocess
from pathlib import Path

CONF_DIR = Path("/etc/ssh/sshd_config.d")
CONF_PATH = CONF_DIR / "20-deny_root.conf"

SETTING = "PermitRootLogin no"


def harden_ssh() -> None:
    if shutil.which("sshd") is None:
        print("sshd is not installed. Skipping...")
        return

    if _is_hardened():
        print("SSH already hardened, skipping.")
        return

    subprocess.run(["sudo", "mkdir", "-p", str(CONF_DIR)], check=True)

    subprocess.run(
        ["sudo", "tee", str(CONF_PATH)],
        input=SETTING + "\n",
        text=True,
        stdout=subprocess.DEVNULL,
        check=True,
    )

    subprocess.run(["sudo", "sshd", "-t"], check=True)
    subprocess.run(["sudo", "systemctl", "restart", "sshd"], check=True)

    print("SSH hardened: root login disabled.")


def _is_hardened() -> bool:
    if not CONF_PATH.exists():
        return False

    return SETTING in CONF_PATH.read_text()
