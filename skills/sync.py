"""Copy the shared skills into another project: python skills/sync.py <project folder>

Writes skills/SOURCE.json there: the commit that the copy came from and a hash of each file. The tests of that project
compare the files with it, so a copy that was edited by itself is noticed.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPOSITORY = "https://github.com/bbartling/open-building-twin"


def digest(data: bytes) -> str:
    """The hash of a text file, the same with Windows and Linux line ends."""
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def shared_files() -> list[Path]:
    return sorted(p for p in HERE.rglob("*.md") if p.is_file())


def sync(project: Path, commit: str) -> dict:
    target = project / "skills"
    if target.resolve() == HERE:
        raise SystemExit("That is the master itself.")
    source = target / "SOURCE.json"
    if target.exists() and not source.is_file():
        raise SystemExit(f"{target} exists and is no copy of these skills. Nothing was changed.")
    if source.is_file():
        for name in json.loads(source.read_text(encoding="utf-8"))["files"]:
            (target / name).unlink(missing_ok=True)
    files = {}
    for path in shared_files():
        name = path.relative_to(HERE).as_posix()
        (target / name).parent.mkdir(parents=True, exist_ok=True)
        (target / name).write_bytes(path.read_bytes().replace(b"\r\n", b"\n"))
        files[name] = digest(path.read_bytes())
    record = {"note": "Exact copies. Edit the master and run its skills/sync.py, never these files.",
              "repository": REPOSITORY, "commit": commit, "files": files}
    source.write_bytes((json.dumps(record, indent=2) + "\n").encode())
    for folder in sorted((p for p in target.rglob("*") if p.is_dir()), reverse=True):
        if not any(folder.iterdir()):
            folder.rmdir()
    return record


def main() -> None:
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        raise SystemExit(__doc__)
    git = ["git", "-C", str(HERE)]
    if subprocess.run([*git, "status", "--porcelain", "--", "."], capture_output=True, text=True, check=True).stdout:
        raise SystemExit("The skills have changes that are not committed. Commit and merge them first.")
    commit = subprocess.run([*git, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    record = sync(Path(sys.argv[1]), commit)
    print(f"{len(record['files'])} files from {commit[:7]}")


if __name__ == "__main__":
    main()
