#!/usr/bin/env python3
"""Generate index.json directly from Git HEAD blobs under localized_data/.

Always hashes the exact raw bytes stored in Git (matching what GitHub raw/zip
serves to Hachimi), never reading files from the local working tree.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import threading

from blake3 import blake3

try:
    import pygit2
except ImportError:
    pygit2 = None

ROOT = Path(__file__).resolve().parents[1]
INDEX_BASE_PATH = ROOT / "index_base.json"
DEFAULT_OUTPUT_PATH = ROOT / "index.json"
DATA_DIR = "localized_data"


def iter_blobs_pygit2(repo_root: Path, ref: str):
    repo = pygit2.Repository(str(repo_root))
    root_tree = repo.revparse_single(ref).peel(pygit2.Tree)
    if DATA_DIR not in root_tree:
        raise RuntimeError(f"Tree '{DATA_DIR}' not found at ref '{ref}'")
    ld_tree = repo[root_tree[DATA_DIR].id].peel(pygit2.Tree)

    def walk(tree: "pygit2.Tree", parent: str = ""):
        for entry in tree:
            rel_path = f"{parent}/{entry.name}" if parent else entry.name
            obj = repo[entry.id]
            if isinstance(obj, pygit2.Tree):
                yield from walk(obj, rel_path)
            elif isinstance(obj, pygit2.Blob):
                yield rel_path, obj.data

    yield from walk(ld_tree)


def iter_blobs_git_cli(repo_root: Path, ref: str):
    out = subprocess.check_output(
        ["git", "-C", str(repo_root), "ls-tree", "-r", "-z", ref, DATA_DIR]
    )
    entries = []
    prefix = f"{DATA_DIR}/"
    for record in out.decode("utf-8").split("\0"):
        if not record:
            continue
        meta, full_path = record.split("\t", 1)
        _mode, obj_type, sha = meta.split(" ")
        if obj_type != "blob" or not full_path.startswith(prefix):
            continue
        entries.append((full_path[len(prefix):], sha))

    if not entries:
        raise RuntimeError(f"No blobs found under '{DATA_DIR}' at ref '{ref}'")

    proc = subprocess.Popen(
        ["git", "-C", str(repo_root), "cat-file", "--batch"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
    )

    def feed():
        assert proc.stdin is not None
        for _rel_path, sha in entries:
            proc.stdin.write((sha + "\n").encode("ascii"))
        proc.stdin.close()

    feeder = threading.Thread(target=feed, daemon=True)
    feeder.start()

    assert proc.stdout is not None
    try:
        for rel_path, _sha in entries:
            header = proc.stdout.readline().decode("utf-8").strip()
            parts = header.split(" ")
            if len(parts) != 3 or parts[1] != "blob":
                raise RuntimeError(f"Unexpected git cat-file header: {header!r}")
            size = int(parts[2])
            data = proc.stdout.read(size)
            proc.stdout.read(1)  # trailing LF
            yield rel_path, data
    finally:
        feeder.join()
        rc = proc.wait()
        if rc != 0:
            raise RuntimeError(f"git cat-file exited with status {rc}")


def warn_if_dirty(repo_root: Path):
    try:
        status = subprocess.check_output(
            ["git", "-C", str(repo_root), "status", "--porcelain", "--", DATA_DIR],
            text=True,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return
    if status:
        print(
            f"[Warning] Uncommitted changes detected in '{DATA_DIR}/'. "
            "gen_index.py reads strictly from Git blobs; commit changes first if you want them included.",
            file=sys.stderr,
        )


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--ref",
        default="HEAD",
        help="Git ref/commit to read blobs from (default: HEAD)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Output path for index.json (default: <repo>/index.json)",
    )
    args = parser.parse_args()

    if args.ref == "HEAD":
        warn_if_dirty(ROOT)

    with INDEX_BASE_PATH.open("r", encoding="utf-8") as f:
        index = json.load(f)

    blob_iter = (
        iter_blobs_pygit2(ROOT, args.ref)
        if pygit2 is not None
        else iter_blobs_git_cli(ROOT, args.ref)
    )

    files = []
    hasher = blake3(max_threads=blake3.AUTO)
    for rel_path, data in blob_iter:
        if Path(rel_path).name == ".gitignore":
            continue

        hasher.update(data)
        file_hash = hasher.hexdigest()
        hasher.reset()

        files.append({
            "path": rel_path,
            "hash": file_hash,
            "size": len(data),
        })

    files.sort(key=lambda entry: entry["path"])
    index["files"] = files

    with args.output.open("w", encoding="utf-8", newline="\n") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)

    print(f"Generated {args.output} with {len(files)} entries from Git ref '{args.ref}'.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
