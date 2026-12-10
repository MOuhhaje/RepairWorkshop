#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
[ -f .env ] || { echo 'Run sh docker/scripts/init-env.sh first.' >&2; exit 1; }
docker compose version
docker compose config --quiet
mode=${1:-all}
case "$mode" in
  all) docker compose build --pull db backend frontend gateway ;;
  backend) docker compose build --pull backend ;;
  frontend) docker compose build --pull frontend ;;
  *) echo 'Usage: bootstrap.sh [all|backend|frontend]' >&2; exit 2 ;;
esac
if [ "$mode" != frontend ]; then
# Set ownership only on named volumes, never the source tree.
docker compose run --rm --no-deps --user root backend sh -ec '
  mkdir -p storage/app/private storage/app/public storage/framework/cache/data storage/framework/cache/locks storage/framework/sessions storage/framework/views storage/framework/testing storage/logs bootstrap/cache vendor
  chown -R www-data:www-data storage bootstrap/cache
  chmod -R g+rwX storage bootstrap/cache
  find storage bootstrap/cache -type d -exec chmod g+s {} +
  chown -R "$1:33" vendor
' sh "$(id -u)"
# Resolve only when lockfile is absent; no migrations or automatic schema changes.
docker compose run --rm --no-deps --user "$(id -u):33" backend sh -ec '
  umask 002
  php -v
  composer --version
  composer validate --no-check-publish
  if [ ! -f composer.lock ]; then composer update --no-interaction --no-install --no-scripts; fi
  composer audit --locked
  composer install --no-interaction
  composer check-platform-reqs
'
fi
if [ "$mode" != backend ]; then
  docker compose run --rm --no-deps --user root frontend chown -R "$(id -u):$(id -g)" /app/node_modules
  docker compose run --rm --no-deps --user "$(id -u):$(id -g)" frontend sh -ec '
  node -v
  npm -v
  if [ ! -f package-lock.json ]; then npm install --package-lock-only --ignore-scripts; fi
  npm audit
  npm ci
'
fi
echo 'Selected dependencies installed. Review lockfiles and test before starting services.'
