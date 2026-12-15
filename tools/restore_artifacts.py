"""Restore only manifest-listed files from an exact original archive."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def safe_path(root, relative):
    path = PurePosixPath(relative)
    if not path.parts or path.is_absolute() or ".." in path.parts or "\\" in relative:
        raise ValueError("Invalid manifest destination")
    target = root.joinpath(*path.parts)
    if not target.resolve().is_relative_to(root.resolve()):
        raise ValueError("Destination escapes repository")
    if any(p.is_symlink() for p in [target, *target.parents] if p == root or root in p.parents):
        raise ValueError("Symlink destination is not allowed")
    return target


def restore(root, archive):
    root = Path(root).resolve()
    archive = Path(archive)
    manifest = json.loads((root / "artifact-manifest.json").read_text(encoding="utf-8"))
    if sha256(archive.read_bytes()) != manifest["archive_sha256"]:
        raise ValueError("Original archive SHA-256 mismatch")
    pending = []
    with zipfile.ZipFile(archive) as handle:
        for entry in manifest["files"]:
            info = handle.getinfo(entry["member"])
            if info.file_size != entry["size_bytes"]:
                raise ValueError("Artifact size mismatch")
            content = handle.read(info)
            if sha256(content) != entry["sha256"]:
                raise ValueError("Artifact SHA-256 mismatch")
            target = safe_path(root, entry["path"])
            if target.exists():
                if not target.is_file() or sha256(target.read_bytes()) != entry["sha256"]:
                    raise FileExistsError(f"Refusing to overwrite different file: {entry['path']}")
            else:
                pending.append((target, content))
    # Validate everything before writing; exclusive open prevents replacement.
    for target, content in pending:
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as stream:
            stream.write(content)
    return len(pending)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    count = restore(Path(__file__).resolve().parents[1], args.archive)
    print(f"Restored {count} files; all manifest-listed artifacts verified.")
