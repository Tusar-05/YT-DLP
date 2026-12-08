#!/usr/bin/env bash
#
# package.sh — Create a self-contained distributable .zip bundle (extension + native host + setup)
#
set -euo pipefail

REPO_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
DIST_DIR="${1:-$REPO_ROOT/dist}"
OUTPUT_ZIP="$DIST_DIR/yt-dlp-extension.zip"

mkdir -p "$DIST_DIR"
rm -f "$OUTPUT_ZIP"

echo "==> Packaging yt-dlp Extension bundle..."

python3 - "$REPO_ROOT" "$OUTPUT_ZIP" <<'PY'
import os
import sys
import zipfile

repo_root = os.path.abspath(sys.argv[1])
dst = os.path.abspath(sys.argv[2])

include_dirs = ["extension", "native-host", "scripts"]
include_files = ["setup.sh", "README.md", "LICENSE"]

def add_file(z: zipfile.ZipFile, abs_path: str) -> None:
    rel_path = os.path.relpath(abs_path, repo_root)
    info = zipfile.ZipInfo.from_file(abs_path, arcname=rel_path)
    info.create_system = 3  # Unix permissions preserved on unzip
    info.compress_type = zipfile.ZIP_DEFLATED
    with open(abs_path, "rb") as fh:
        z.writestr(info, fh.read())
    print(f"   + {rel_path}")

with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
    for fname in include_files:
        fpath = os.path.join(repo_root, fname)
        if os.path.isfile(fpath):
            add_file(z, fpath)

    for dname in include_dirs:
        dpath = os.path.join(repo_root, dname)
        if not os.path.isdir(dpath):
            continue
        for root, dirs, files in os.walk(dpath):
            dirs[:] = sorted(
                d for d in dirs
                if not d.startswith(".") and d != "__pycache__"
            )
            for f in sorted(files):
                if f.startswith(".") or f.endswith((".pyc", ".pyo", ".tmp", ".swp")):
                    continue
                add_file(z, os.path.join(root, f))

print(f"\n✓ Package created: {dst} ({os.path.getsize(dst)} bytes)")
PY
