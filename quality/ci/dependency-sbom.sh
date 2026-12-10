#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
evidence=$1
mkdir -p "$evidence"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
# Syft 1.57.2 only catalogs packages (not packages-dev) in Composer locks.
# Produce a disposable, explicitly labeled union view for the inventory.
# Never write to the tracked lockfile.
python3 - "$tmp" <<'PY'
import json, pathlib, sys
root = pathlib.Path(sys.argv[1])
target = root / "backend"
target.mkdir()
lock = json.loads(pathlib.Path("backend/composer.lock").read_text())
lock["packages"] += lock["packages-dev"]
lock["packages-dev"] = []
(target / "composer.lock").write_text(json.dumps(lock))
PY
cp backend/composer.json "$tmp/backend/"
for area in frontend quality; do
    mkdir -p "$tmp/$area"
    cp "$area/package.json" "$area/package-lock.json" "$tmp/$area/"
done
sha256sum backend/composer.lock frontend/package-lock.json quality/package-lock.json > "$evidence/dependency-sources.sha256"
printf '%s\n' 'Lock-based inventory, including dev packages; Composer uses a disposable union of packages and packages-dev. Not a production-installed inventory.' > "$evidence/scope.txt"
for area in backend frontend quality; do
    SYFT_CHECK_FOR_APP_UPDATE=false SYFT_JAVASCRIPT_INCLUDE_DEV_DEPENDENCIES=true \
        syft "dir:$tmp/$area" -o "cyclonedx-json=$evidence/$area.dependencies.cdx.json"
done
# Prove the inventory actually represents every named/versioned locked package.
python3 - "$evidence" <<'PY'
import json, pathlib, sys
root = pathlib.Path(sys.argv[1])
for area in ("backend", "frontend", "quality"):
    lock = json.loads(pathlib.Path(area, "composer.lock" if area == "backend" else "package-lock.json").read_text())
    if area == "backend":
        expected = {(x["name"], x["version"]) for x in lock["packages"] + lock["packages-dev"]}
    else:
        expected = {(x.get("name") or path.split("node_modules/")[-1], x["version"]) for path, x in lock["packages"].items() if path and "version" in x and not x.get("link")}
    doc = json.loads((root / f"{area}.dependencies.cdx.json").read_text())
    assert doc["bomFormat"] == "CycloneDX"
    actual = {(c.get("name"), c.get("version")) for c in doc["components"]}
    missing = expected - actual
    print(f"{area}: {len(expected)} distinct locked package versions, {len(expected & actual)} represented")
    if missing:
        raise SystemExit(f"Missing locked components in {area}: {sorted(missing)}")
PY
