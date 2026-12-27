"""Create a private library from the bundled starter. Requires Python 3.9+."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

SKILL = Path(__file__).resolve().parents[1]
STARTER = SKILL / "assets" / "starter-library"
FILES = ("README.md", "build.py", "sources.jsonl", "template.html", "preferences.md")


def setup(destination):
    root = destination.expanduser().resolve()
    config = Path.home() / ".steal-nothing"
    pointers = {
        config / "library.txt": root,
        config / "preferences.txt": root / "preferences.md",
    }
    # Never shadow an older installation with a second, empty library.
    legacy = Path.home() / ".codex"
    if not any(path.exists() or path.is_symlink() for path in pointers):
        for name in ("steal-nothing-library.txt", "steal-nothing-preferences.txt"):
            previous = legacy / name
            if previous.exists() or previous.is_symlink():
                raise ValueError("Existing legacy setup detected. See references/setup.md to reuse it.")
    if root == config or config in root.parents:
        raise ValueError("Keep the library outside its configuration directory.")
    if root == SKILL or SKILL in root.parents or any(c in str(root) for c in "\r\n"):
        raise ValueError("Choose a single-line path outside the skill.")
    for parent in (root, *root.parents):
        if (parent / ".git").exists():
            raise ValueError("Choose a private folder outside the Git checkout.")
    # Check both pointers before creating any files. Even a dangling link is occupied.
    for path in pointers:
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise ValueError(f"Review the existing configuration at {path}")
    if any(path.exists() for path in pointers):
        if all(path.exists() and path.read_text(encoding="utf-8").strip() == str(value)
               for path, value in pointers.items()) and all(
                (root / name).is_file() for name in (*FILES, "index.html")):
            print(f"Already configured. No changes made. {root / 'index.html'}")
            return
        raise ValueError("Existing library or preferences detected. Review the pointers before setup.")
    if root.exists():
        raise ValueError("Choose a new folder. Existing folders are left untouched.")

    root.mkdir(mode=0o700, parents=True)
    created = []
    try:
        for folder in ("records", "previews", "practice", "experiments"):
            (root / folder).mkdir()
        for name in FILES:
            shutil.copyfile(STARTER / name, root / name)
        shutil.copytree(STARTER / "typography", root / "typography")
        (root / ".gitignore").write_text("*\n", encoding="utf-8")
        (root / "practice/feedback.md").write_text("# Critique journal\n", encoding="utf-8")
        subprocess.run([sys.executable, str(root / "build.py")], check=True)
        config.mkdir(mode=0o700, parents=True, exist_ok=True)
        for path, value in pointers.items():
            with path.open("x", encoding="utf-8") as stream:
                created.append(path)
                stream.write(str(value) + "\n")
    except BaseException:
        for path in created:
            path.unlink(missing_ok=True)
        # Leave any partial folder for inspection. Never recursively delete user files.
        raise
    print(f"Open {root / 'index.html'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--library", type=Path, default=Path.home() / "Steal Nothing Library")
    if sys.version_info < (3, 9):
        parser.error("Python 3.9 or newer required.")
    if os.name == "posix":
        os.umask(0o077)
    try:
        setup(parser.parse_args().library)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Setup stopped. {error}\n")
