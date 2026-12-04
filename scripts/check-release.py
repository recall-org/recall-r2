import argparse
import json
import re
import subprocess
import tomllib
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--tag")
parser.add_argument("--manifest", type=Path)
args = parser.parse_args()
version_pattern = r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:-(alpha|beta|rc)\.[1-9][0-9]*)?"
package = tomllib.loads(Path("Cargo.toml").read_text())["package"]
if package["name"] != "recall-r2" or not re.fullmatch(version_pattern, package["version"]):
    raise SystemExit("Invalid package identity or version")
if args.tag is not None:
    if not re.fullmatch("v" + version_pattern, args.tag):
        raise SystemExit("Invalid release tag")
    if args.tag[1:] != package["version"]:
        raise SystemExit("Release tag differs from Cargo.toml")
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    tagged = subprocess.check_output(
        ["git", "rev-parse", f"refs/tags/{args.tag}^{{commit}}"], text=True
    ).strip()
    if head != tagged:
        raise SystemExit("HEAD differs from the release tag")
if args.manifest is not None:
    manifest = json.loads(args.manifest.read_text())
    expected = {"name": "r2", "version": package["version"], "protocol": 2, "transport_version": 1}
    for key, value in expected.items():
        if type(manifest.get(key)) is not type(value) or manifest[key] != value:
            raise SystemExit(f"Invalid manifest field: {key}")
    minimum = manifest.get("min_recall")
    if not isinstance(minimum, str) or not re.fullmatch(version_pattern, minimum):
        raise SystemExit("Invalid manifest field: min_recall")
