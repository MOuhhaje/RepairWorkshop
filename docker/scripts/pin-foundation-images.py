#!/usr/bin/env python3
"""Verify the six committed base/build image pins; never rewrite tracked files."""
import argparse
import pathlib
import re
import subprocess

root = pathlib.Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--registry", action="store_true", help="also verify remote immutable manifests")
args = parser.parse_args()
env = dict(line.split("=", 1) for line in (root / ".env.example").read_text().splitlines()
           if line and not line.startswith("#") and "=" in line)
locations = {
    "ALPINE_IMAGE": "docker/php/Dockerfile",
    "NODE_IMAGE": "docker/node/Dockerfile",
    "MYSQL_IMAGE": "docker/mysql/Dockerfile",
    "GO_IMAGE": "docker/mysql/Dockerfile",
    "HTTPD_IMAGE": "docker/apache/Dockerfile",
    "MAILPIT_IMAGE": None,
}
compose = (root / "compose.yaml").read_text()
for name, path in locations.items():
    ref = env[name]
    if not re.fullmatch(r"[^@\s]+@sha256:[a-f0-9]{64}", ref):
        raise SystemExit("Unpinned image: " + name)
    if "${" + name + ":-" + ref + "}" not in compose:
        raise SystemExit("Compose pin mismatch: " + name)
    if path and "ARG " + name + "=" + ref not in (root / path).read_text().splitlines():
        raise SystemExit("Dockerfile pin mismatch: " + name)
    if args.registry:
        manifest = subprocess.check_output(["docker", "buildx", "imagetools", "inspect", ref], text=True)
        match = re.search(r"^Digest:\s+(sha256:[a-f0-9]{64})\s*$", manifest, re.M)
        if not match or match.group(1) != ref.split("@", 1)[1]:
            raise SystemExit("Registry digest mismatch: " + name)
    print(name + "=" + ref)
