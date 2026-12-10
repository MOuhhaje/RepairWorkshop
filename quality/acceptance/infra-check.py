"""Disposable infrastructure checks; no schema or business data writes."""
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

mode, evidence = sys.argv[1], Path(sys.argv[2])
def run(*args):
    return subprocess.check_output(args, text=True, stderr=subprocess.PIPE).strip()

def compose(*args):
    return run("docker", "compose", *args)

def inspect(service, expression):
    return json.loads(run("docker", "inspect", "--format", "{{json " + expression + "}}",
                          compose("ps", "-q", service)))

def db_identity():
    return compose("exec", "-T", "backend", "php", "-r", '''
$pdo = new PDO("mysql:host=db;dbname=".getenv("DB_DATABASE"),getenv("DB_USERNAME"),getenv("DB_PASSWORD"));
$row=$pdo->query("SELECT @@server_uuid, @@session.time_zone, @@default_storage_engine")->fetch(PDO::FETCH_NUM);
$count=$pdo->query("SELECT COUNT(*) FROM information_schema.tables WHERE table_schema=DATABASE()")->fetchColumn();
echo json_encode([$row,$count]);''')

if mode == "db":
    gateway = set(inspect("gateway", ".NetworkSettings.Networks"))
    db = set(inspect("db", ".NetworkSettings.Networks"))
    backend = set(inspect("backend", ".NetworkSettings.Networks"))
    assert not (gateway & db), "Gateway shares database network"
    assert db & backend and gateway & backend
    assert not any(inspect("db", ".HostConfig.PortBindings").values()), "Database host port published"
    # Only a targeted connection check, not an inspection of secret-bearing env.
    result = subprocess.run(["docker", "compose", "exec", "-T", "gateway", "sh", "-c",
                             "nc -w 2 db 3306 </dev/null"], capture_output=True, timeout=15)
    assert result.returncode != 0, "Gateway reached DB directly"
    mounts = inspect("db", ".Mounts")
    assert any(m["Type"] == "volume" and m["Destination"] == "/var/lib/mysql" for m in mounts)
    before = db_identity()
    assert json.loads(before)[1] == 0, "Unexpected schema objects"
    compose("restart", "db")
    compose("up", "-d", "--wait", "--wait-timeout", "180")
    after = db_identity()
    assert before == after, "Server identity or empty schema changed after restart"
    result = {"private_network": True, "host_port_unpublished": True, "gateway_connection_denied": True,
              "named_volume": True, "server_identity_survives_restart": True, "tables_before_after": 0,
              "row_persistence": "BLOCKED: no authorized DDL"}
elif mode == "smtp":
    compose("exec", "-T", "backend", "php", "-r", '''
require "vendor/autoload.php";
$app = require "bootstrap/app.php";
$app->make(Illuminate\\Contracts\\Console\\Kernel::class)->bootstrap();
Illuminate\\Support\\Facades\\Mail::raw("Disposable FT-12 SMTP smoke", function ($m) {
    $m->to("foundation@example.test")->subject("RepairFlow FT-12 SMTP");
});''')
    for _ in range(20):
        with urllib.request.urlopen("http://localhost:8025/api/v1/messages", timeout=5) as reply:
            data = json.load(reply)
        if any(m.get("Subject") == "RepairFlow FT-12 SMTP" for m in data.get("messages", [])):
            break
        time.sleep(1)
    else:
        raise AssertionError("SMTP smoke not received by Mailpit")
    result = {"laravel_smtp": "PASS", "mailpit_reception": "PASS",
              "worker_scheduler": "BLOCKED: technical DDL not authorized"}
else:
    raise SystemExit("Unknown mode")
(evidence / (mode + "-results.json")).write_text(json.dumps(result, indent=2))
print(json.dumps(result))
