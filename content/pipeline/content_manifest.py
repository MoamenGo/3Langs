"""Write manifest.json for live content updates.

Usage: python content/pipeline/content_manifest.py <content dir> <version>

Lists every .json file under <content dir> (paths relative to it) with its
SHA-256 and size. The app compares these hashes with what it has and
downloads only the files that changed (app/lib/services/update/
content_update.dart). The schema number is read from kContentSchema in that
file, so content always says which app it needs.
"""

import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DART = ROOT / "app/lib/services/update/content_update.dart"


def schema() -> int:
    m = re.search(r"const kContentSchema = (\d+);", DART.read_text())
    if not m:
        sys.exit("kContentSchema not found in content_update.dart")
    return int(m.group(1))


def main() -> None:
    folder, version = Path(sys.argv[1]), sys.argv[2]
    files = {}
    for f in sorted(folder.rglob("*.json")):
        rel = f.relative_to(folder).as_posix()
        if rel == "manifest.json":
            continue
        if not re.fullmatch(r"[a-z0-9_]+(/[a-z0-9_]+)*\.json", rel):
            sys.exit(f"unsafe file name for the app: {rel}")
        data = f.read_bytes()
        json.loads(data)  # every file must be valid JSON
        files[rel] = {"sha256": hashlib.sha256(data).hexdigest(), "size": len(data)}
    manifest = {
        "schema": schema(),
        "version": version,
        "published": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "files": files,
    }
    (folder / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
    print(f"manifest: {len(files)} files, schema {manifest['schema']}, version {version}")


if __name__ == "__main__":
    main()
