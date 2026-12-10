"""Check actual standalone build and scan public build assets for disposable secrets."""
from pathlib import Path

root = Path("frontend/.next")
assert (root / "standalone/server.js").is_file(), "Next standalone server missing"
assets = [p for p in (root / "static").rglob("*") if p.is_file()]
assert assets, "No public static assets"
env = dict(line.split("=", 1) for line in Path(".env").read_text().splitlines()
           if "=" in line and not line.startswith("#"))
secrets = [env[k].encode() for k in ("APP_KEY", "MYSQL_PASSWORD", "MYSQL_ROOT_PASSWORD")]
secrets.append(env["APP_KEY"].removeprefix("base64:").encode())
assert all(len(s) >= 32 for s in secrets)
for p in assets:
    raw = p.read_bytes()
    assert not any(s in raw for s in secrets), "Disposable secret detected in public build asset"
print(f"FT-07: standalone server present, {len(assets)} public assets checked, no fixture secret detected")
