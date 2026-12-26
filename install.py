# SPDX-License-Identifier: MIT
"""Install the bundled pet without replacing an existing pet."""
import hashlib
import os
from pathlib import Path
import shutil

source = Path(__file__).resolve().parent / "pets" / "huayuqi"
home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
target = home / "pets" / "huayuqi"
for line in (source.parents[1] / "SHA256SUMS").read_text().splitlines():
    digest, path = line.split()
    if hashlib.sha256((source.parents[1] / path).read_bytes()).hexdigest() != digest:
        raise SystemExit("Checksum mismatch. Download the release again.")
if target.exists():
    raise SystemExit(f"Already exists: {target}. Nothing was replaced.")
target.mkdir(parents=True)
for name in ("pet.json", "spritesheet.webp"):
    shutil.copyfile(source / name, target / name)
print(f"Installed in {target}. Refresh Settings > Pets and select BerryUIKI.")
