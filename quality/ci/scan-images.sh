#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
evidence=$1
mkdir -p "$evidence"
failed=0
# Inspect exact images backing the five running services, not mutable tags.
# Backend image is shared by the disabled worker/scheduler.
for service in gateway backend frontend db mailpit; do
    cid=$(docker compose ps -q "$service")
    test -n "$cid"
    image=$(docker inspect --format '{{.Image}}' "$cid")
    printf '%s %s\n' "$service" "$image" | tee -a "$evidence/images.txt"
    # All severity findings recorded; no ignore-unfixed/ignore file.
    if trivy image --image-src docker --scanners vuln --exit-code 0 --format json --output "$evidence/$service.vulnerabilities.json" "$image"; then
        if python3 - "$evidence/$service.vulnerabilities.json" <<'PY'
import collections, json, sys
report = json.load(open(sys.argv[1]))
counts = collections.Counter(v["Severity"] for r in report.get("Results", []) for v in (r.get("Vulnerabilities") or []))
print("Vulnerability occurrences:", dict(sorted(counts.items())))
sys.exit(1 if counts["CRITICAL"] else 0)
PY
        then echo "IMAGE $service critical gate PASS"; else echo "IMAGE $service critical gate FAIL"; failed=1; fi
    else
        echo "IMAGE $service scan ERROR"; failed=1
    fi
    if ! SYFT_CHECK_FOR_APP_UPDATE=false syft "docker:$image" -o "cyclonedx-json=$evidence/$service.cdx.json"; then
        failed=1
    fi
done
# These are dependency inventories from tracked lockfiles, separate from the
# dev runtime images (application dependencies are mounted, not baked in).
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for area in backend frontend quality; do
    mkdir -p "$tmp/$area"
    case "$area" in
        backend) cp backend/composer.json backend/composer.lock "$tmp/$area/" ;;
        *) cp "$area/package.json" "$area/package-lock.json" "$tmp/$area/" ;;
    esac
    if ! SYFT_CHECK_FOR_APP_UPDATE=false syft "dir:$tmp/$area" -o "cyclonedx-json=$evidence/$area.dependencies.cdx.json"; then
        failed=1
    fi
done
python3 - "$evidence" <<'PY'
import json, pathlib, sys
root = pathlib.Path(sys.argv[1])
files = list(root.glob("*.cdx.json"))
assert len(files) == 8, f"Expected 8 SBOMs, got {len(files)}"
for f in files:
    doc = json.loads(f.read_text())
    assert doc["bomFormat"] == "CycloneDX"
    assert doc.get("components"), f"Empty inventory: {f.name}"
    print(f.name, len(doc["components"]), "components")
PY
exit "$failed"
