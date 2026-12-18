#!/usr/bin/env python3
"""Assemble a clean source archive and cross-built Windows zip, then checksums."""
from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess
import zipfile

root = Path(__file__).resolve().parent.parent
dist = root / "dist"
dist.mkdir(exist_ok=True)
version = (root / "VERSION").read_text(encoding="utf-8").strip()
if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+-alpha\.[0-9]+", version):
    raise SystemExit("Invalid VERSION")
windows = dist / "KeyPossum-Windows-x64"
deps = windows / "KeyPossum.deps.json"
libraries = json.loads(deps.read_text(encoding="utf-8-sig"))["libraries"] if deps.exists() else {}
skip_windows = windows.exists() and (not (windows / "KeyPossum.exe").is_file() or f"KeyPossum/{version}" not in libraries)
if skip_windows:
    print("Skipping Windows output from a different or unknown build. Run build-windows.ps1 to refresh it.")
elif (windows / "KeyPossum.exe").is_file():
    shutil.copy2(root / "LICENSE", windows / "LICENSE")
    shutil.copytree(root / "third-party", windows / "third-party", dirs_exist_ok=True)
    with zipfile.ZipFile(dist / f"KeyPossum-{version}-windows-x64.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for file in sorted(windows.rglob("*")):
            if file.is_file():
                archive.write(file, Path(windows.name) / file.relative_to(windows))

tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode("utf-8").split("\0")
source = dist / f"KeyPossum-{version}-source.zip"
with zipfile.ZipFile(source, "w", zipfile.ZIP_DEFLATED) as archive:
    for relative in sorted(tracked):
        file = root / relative
        if file.is_file() and not file.is_symlink():
            archive.write(file, Path("KeyPossum") / relative)

lines = []
for suffix in ("macos-arm64.dmg", "macos-arm64.zip", "windows-x64.zip", "source.zip"):
    if skip_windows and suffix == "windows-x64.zip":
        continue
    file = dist / f"KeyPossum-{version}-{suffix}"
    if not file.is_file():
        continue
    with file.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else hashlib.sha256(stream.read()).hexdigest()
    lines.append(f"{digest}  {file.name}")
    print(f"{file.name}: {file.stat().st_size:,} bytes")
(dist / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("Wrote SHA256SUMS.txt")
