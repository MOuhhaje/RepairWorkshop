#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
failed=0
run_check() {
    label=$1
    shift
    if "$@"; then
        printf 'CHECK %s PASS\n' "$label"
    else
        printf 'CHECK %s FAIL\n' "$label" >&2
        failed=1
    fi
}
docker compose config --quiet
run_check backend-tests docker compose run --rm --no-deps --user "$(id -u):33" backend composer test
run_check backend-lint docker compose run --rm --no-deps --user "$(id -u):33" backend composer lint
run_check backend-analysis docker compose run --rm --no-deps --user "$(id -u):33" backend composer analyse
for task in typecheck lint format:check build; do
    run_check "frontend-$task" docker compose run --rm --no-deps --user "$(id -u):$(id -g)" frontend npm run "$task"
done
run_check frontend-tests docker compose run --rm --no-deps --user "$(id -u):$(id -g)" frontend npm test
# Five default services; jobs remain gated on authorized DDL.
if docker compose up -d --wait --wait-timeout 180; then
    docker compose ps
    run_check gateway-http docker compose exec -T backend php < docker/scripts/gateway-smoke.php
    run_check mysql docker compose exec -T backend php -r '
      $pdo = new PDO("mysql:host=db;dbname=".getenv("DB_DATABASE"),getenv("DB_USERNAME"),getenv("DB_PASSWORD"));
      $row=$pdo->query("SELECT VERSION(), @@session.time_zone, @@default_storage_engine")->fetch(PDO::FETCH_NUM);
      if (!str_starts_with($row[0],"8.4.") || $row[1]!=="+00:00" || strtolower($row[2])!=="innodb") exit(1);
      echo implode(" | ",$row),PHP_EOL;
    '
else
    printf 'CHECK startup FAIL\n' >&2
    docker compose ps
    failed=1
fi
exit "$failed"
