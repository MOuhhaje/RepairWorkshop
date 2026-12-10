#!/usr/bin/env python3
"""Pin the five base image references, not the derived development builds."""
import pathlib
import re
import subprocess

root = pathlib.Path(__file__).resolve().parents[2]
images = {
    "php:8.5.13-apache-bookworm": "sha256:d957bad3ee176f590dd7585c24cbd995e1635d203225d82d0cace11422793e34",
    "node:24.23.0-bookworm-slim": "sha256:f3690d9da7fcdea20facb2f14f08cbd0f6e442164d8b4bae44f11e850597b48f",
    "httpd:2.4.71-alpine": "sha256:1552368e778f980c8efecc72dbe224ce3bdb6d79fa15c622bfd1f19ee0912cbc",
    "mysql:8.4.13.1": None,
    "axllent/mailpit:v1.34.1": None,
}
for image, digest in images.items():
    ref = image + "@" + digest if digest else image
    manifest = subprocess.check_output(
        ["docker", "buildx", "imagetools", "inspect", ref], text=True
    )
    match = re.search(r"^Digest:\s+(sha256:[a-f0-9]{64})\s*$", manifest, re.M)
    if not match or (digest and digest != match.group(1)):
        raise SystemExit("Digest verification failed: " + image)
    images[image] = match.group(1)

for relative in [".env.example", "compose.yaml", "docker/php/Dockerfile",
                 "docker/node/Dockerfile", "docker/apache/Dockerfile"]:
    file = root / relative
    content = file.read_text()
    for image, digest in images.items():
        content = re.sub(re.escape(image) + r"(?!@sha256:)", image + "@" + digest, content)
    content = content.replace(
        "# Candidate patch tags; replace with verified tag@sha256 digests before release.",
        "# Verified base image digests. Local development; derived builds still need release attestations."
    )
    file.write_text(content)

for image, digest in images.items():
    print(image + "@" + digest)
