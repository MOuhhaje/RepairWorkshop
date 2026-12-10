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
run_check backend-tests docker compose run --rm --no-deps --user "$(id -u):33" backend composer test
run_check backend-lint docker compose run --rm --no-deps --user "$(id -u):33" backend composer lint
run_check backend-analysis docker compose run --rm --no-deps --user "$(id -u):33" backend composer analyse
# Deliberately do not install/start frontend or enable jobs when npm audit blocks.
if docker compose up -d --wait --wait-timeout 180 db backend mailpit; then
    docker compose ps
    run_check backend-health docker compose exec -T backend php -r 'exit(@file_get_contents("http://127.0.0.1/up") === false ? 1 : 0);'
    run_check mysql-empty-schema docker compose exec -T backend php -r '
      $pdo = new PDO("mysql:host=db;dbname=".getenv("DB_DATABASE"),getenv("DB_USERNAME"),getenv("DB_PASSWORD"));
      $row=$pdo->query("SELECT VERSION(), @@session.time_zone, @@default_storage_engine")->fetch(PDO::FETCH_NUM);
      $count=(int)$pdo->query("SELECT COUNT(*) FROM information_schema.tables WHERE table_schema=DATABASE()")->fetchColumn();
      echo implode(" | ",$row)," | tables=",$count,PHP_EOL;
      if (!str_starts_with($row[0],"8.4.") || $row[1]!=="+00:00" || strtolower($row[2])!=="innodb" || $count!==0) exit(1);
    '
    run_check mailpit-ready docker compose exec -T mailpit /mailpit readyz
else
    printf 'CHECK backend-startup FAIL\n' >&2
    docker compose ps
    failed=1
fi
exit "$failed"
