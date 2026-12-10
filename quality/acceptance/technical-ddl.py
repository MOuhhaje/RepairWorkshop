"""FT-DDL-01: approved DDL only in a new GitHub-hosted disposable MySQL instance."""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

evidence = Path(sys.argv[1])
project = os.environ["COMPOSE_PROJECT_NAME"]
assert os.environ.get("GITHUB_ACTIONS") == "true"
assert os.environ.get("RUNNER_ENVIRONMENT") == "github-hosted"
assert project == "repairflow-ft-" + os.environ["GITHUB_RUN_ID"] + "-" + os.environ["GITHUB_RUN_ATTEMPT"]
assert Path.cwd() == Path(os.environ["RUNNER_TEMP"]) / "ft-copy"
assert os.environ.get("MYSQL_DATABASE") == "repairflow_test"
env = dict(os.environ)
env["REPAIRFLOW_JOBS_ENABLED"] = "1"

def compose(*args, capture=False, input_text=None):
    result = subprocess.run(["docker", "compose", "--profile", "jobs", *args], env=env,
                            check=True, text=True, input=input_text,
                            stdout=subprocess.PIPE if capture else None)
    return result.stdout.strip() if capture else None

# Inspect only the project and mount metadata; never print container environment.
db = compose("ps", "-q", "db", capture=True)
assert db
label = subprocess.check_output(["docker", "inspect", "--format",
    '{{index .Config.Labels "com.docker.compose.project"}}', db], text=True).strip()
assert label == project
mounts = json.loads(subprocess.check_output(["docker", "inspect", "--format", "{{json .Mounts}}", db], text=True))
assert any(m["Type"] == "volume" and m["Name"] == project + "_mysql_data"
           and m["Destination"] == "/var/lib/mysql" for m in mounts)
probe_source = Path("quality/acceptance/technical-probe.php").read_text()
# PHP reads a named temporary script in the isolated backend source bind mount.
probe_file = Path("backend/ft-technical-probe.php")
assert not probe_file.exists()
probe_file.write_text(probe_source)

def probe(mode):
    return json.loads(compose("exec", "-T", "-e", "REPAIRFLOW_FT_DDL=1", "backend",
                             "php", "ft-technical-probe.php", mode, capture=True))

def artisan(*args):
    compose("exec", "-T", "backend", "php", "artisan", *args)

expected = {
    "sessions": ["id", "user_id", "ip_address", "user_agent", "payload", "last_activity"],
    "cache": ["key", "value", "expiration"],
    "cache_locks": ["key", "owner", "expiration"],
    "jobs": ["id", "queue", "payload", "attempts", "reserved_at", "available_at", "created_at"],
    "failed_jobs": ["id", "uuid", "connection", "queue", "payload", "exception", "failed_at"],
    "migrations": ["id", "migration", "batch"],
}
def schema_names(s):
    return {t["name"] for t in s["tables"]}

def validate_schema(s):
    assert schema_names(s) == set(expected)
    assert all(t["engine"].lower() == "innodb" for t in s["tables"])
    for name, cols in expected.items():
        assert [c["col"] for c in s["columns"] if c["name"] == name] == cols
    indexes = {}
    for i in s["indexes"]:
        key = (i["name"], i["idx"], int(i["non_unique"]))
        indexes.setdefault(key, []).append(i["col"])
    for table, columns, non_unique in [
        ("sessions", ["id"], 0), ("sessions", ["user_id"], 1), ("sessions", ["last_activity"], 1),
        ("cache", ["key"], 0), ("cache", ["expiration"], 1),
        ("cache_locks", ["key"], 0), ("cache_locks", ["expiration"], 1),
        ("jobs", ["id"], 0), ("jobs", ["queue"], 1),
        ("failed_jobs", ["id"], 0), ("failed_jobs", ["uuid"], 0),
        ("failed_jobs", ["connection", "queue", "failed_at"], 1),
    ]:
        assert any(k[0] == table and k[2] == non_unique and v == columns for k, v in indexes.items()), (table, columns)
    cols = {(c["name"], c["col"]): c for c in s["columns"]}
    assert cols["sessions", "id"]["collation"] == "ascii_bin"
    assert cols["sessions", "user_id"]["type"] == "bigint unsigned"
    assert cols["sessions", "user_id"]["nullable"] == "YES"
    for k in [("cache", "key"), ("cache_locks", "key"), ("cache_locks", "owner")]:
        assert cols[k]["collation"] == "utf8mb4_0900_bin"
    assert cols["jobs", "attempts"]["type"] == "smallint unsigned"
    assert cols["jobs", "reserved_at"]["nullable"] == "YES"
    assert cols["failed_jobs", "failed_at"]["type"].startswith("timestamp")
    assert s["server"]["version"].startswith("8.4.")
    assert s["server"]["timezone"] == "+00:00"

results = {}
console = Path("backend/routes/console.php")
original = console.read_text()
try:
    assert schema_names(probe("schema")) == set(), "Refusing DDL on nonempty database"
    migration_files = list(Path("backend/database/migrations").glob("*.php"))
    assert len(migration_files) == 5 and {p.stem.split("_create_", 1)[1] for p in migration_files} == {
        "sessions_table", "cache_table", "cache_locks_table", "jobs_table", "failed_jobs_table"}
    artisan("migrate", "--force", "--no-interaction")
    schema = probe("schema")
    validate_schema(schema)
    artisan("migrate", "--force", "--no-interaction")
    assert probe("schema") == schema
    # Explicit approval permits rollback only on this empty-of-fixtures test schema.
    artisan("migrate:rollback", "--step=5", "--force", "--no-interaction")
    assert schema_names(probe("schema")) == {"migrations"}
    artisan("migrate", "--force", "--no-interaction")
    schema = probe("schema")
    validate_schema(schema)
    (evidence / "technical-schema.json").write_text(json.dumps(schema, indent=2))
    results["DDL"] = "PASS: 5 migrations, registry, no drift, rollback and reapply"
    compose("exec", "-T", "-e", "REPAIRFLOW_FT_DDL=1", "backend", "php", "vendor/bin/phpunit",
            "tests/Acceptance/TechnicalInfrastructureTest.php")
    results["FT-15"] = "PASS: isolated MySQL PHPUnit session, cache, lock, transaction and queue schema"
    assert probe("put") is True and probe("get") == "fixture"
    compose("restart", "db")
    # Start only the five normal services until the smoke scheduler is installed.
    subprocess.run(["docker", "compose", "up", "-d", "--wait", "--wait-timeout", "180"],
                   check=True)
    assert probe("get") == "fixture"
    results["FT-11"] = "PASS: fictional cache row survived MySQL restart"
    # This schedule exists only in the disposable git archive, never in the repository.
    console.write_text(original + """
if (getenv('DB_DATABASE') === 'repairflow_test' && getenv('DB_HOST') === 'db' && getenv('REPAIRFLOW_JOBS_ENABLED') === '1') {
    \\Illuminate\\Support\\Facades\\Schedule::call(static function (): void {
        \\Illuminate\\Support\\Facades\\Cache::store('database')->put('ft-scheduled', 'ran', 300);
    })->name('ft-infrastructure-smoke')->everyMinute()->withoutOverlapping();
}
""")
    compose("up", "-d", "--wait", "--wait-timeout", "180")
    services = json.loads("[" + ",".join(compose("ps", "--format", "json", capture=True).splitlines()) + "]")
    # Compose releases may return a single JSON array instead of NDJSON.
    if len(services) == 1 and isinstance(services[0], list):
        services = services[0]
    assert {s["Service"] for s in services if s["State"] == "running" and s["Health"] == "healthy"} == {
        "gateway", "backend", "frontend", "db", "worker", "scheduler", "mailpit"}
    results["FT-09"] = "PASS: all seven services running and healthy"
    assert probe("dispatch") is True

    def wait_for(predicate, seconds):
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            state = probe("status")
            if predicate(state):
                return state
            time.sleep(2)
        raise AssertionError("Timed out waiting for technical fixture: " + json.dumps(state))

    state = wait_for(lambda s: s["success"] == "processed" and len(s["failed"]) == 1
                     and s["queued"] == 0, 60)
    assert state["failed"][0]["intentional"]
    uuid = state["failed"][0]["uuid"]
    assert re.fullmatch(r"[0-9a-f-]{36}", uuid)
    assert probe("authorize-recovery") is True
    artisan("queue:retry", uuid)
    wait_for(lambda s: s["recovered"] == "processed" and s["queued"] == 0 and not s["failed"], 60)
    wait_for(lambda s: s["scheduled"] == "ran", 100)
    assert probe("get") == "fixture"
    compose("stop", "scheduler", "worker")
    assert probe("cleanup") is True
    results["FT-12"] = "PASS: actual worker, failed job, controlled retry and scheduler (SMTP separately)"
finally:
    console.write_text(original)
    probe_file.unlink(missing_ok=True)
    (evidence / "technical-results.json").write_text(json.dumps(results, indent=2))
    print(json.dumps(results, indent=2))
