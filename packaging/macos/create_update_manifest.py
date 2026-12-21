#!/usr/bin/env python3
"""Create the release metadata asset next to a built ObsPlanner ZIP."""

import argparse
import hashlib
import json
import re
from pathlib import Path


def create_manifest(zip_path: Path, notes: str = "") -> Path:
    match = re.fullmatch(r"ObsPlanner-(\d+(?:\.\d+)+)-macOS-arm64\.zip", zip_path.name)
    if not match:
        raise ValueError("Expected ObsPlanner-X.Y.Z-macOS-arm64.zip")
    tag = f"v{match.group(1)}"
    with zip_path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    release = {
        "tag_name": tag,
        "body": notes,
        "assets": [{
            "name": zip_path.name,
            "size": zip_path.stat().st_size,
            "digest": f"sha256:{digest}",
            "browser_download_url": (
                "https://github.com/jyshangguan/ObsPlanner/releases/download/"
                f"{tag}/{zip_path.name}"
            ),
        }],
    }
    output = zip_path.with_name("obsplanner-update.json")
    output.write_text(json.dumps(release, indent=2) + "\n", encoding="utf-8")
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zip_path", type=Path)
    parser.add_argument("--notes", default="", help="Optional release notes")
    args = parser.parse_args()
    print(create_manifest(args.zip_path, args.notes))
