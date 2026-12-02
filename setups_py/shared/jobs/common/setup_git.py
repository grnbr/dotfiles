import subprocess


def setup_git() -> None:
    subprocess.run(
        ["git", "config", "--global", "init.defaultBranch", "main"],
        check=True,
    )
