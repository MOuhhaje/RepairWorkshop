#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
if [ -e .env ]; then
    printf '%s\n' '.env already exists; no changes made.'
    exit 0
fi
umask 077
password=$(od -An -N32 -tx1 /dev/urandom | tr -d ' \n')
root_password=$(od -An -N32 -tx1 /dev/urandom | tr -d ' \n')
key=$(head -c 32 /dev/urandom | base64 | tr -d '\n')
[ "${#password}" -eq 64 ] && [ "${#root_password}" -eq 64 ] && [ "${#key}" -eq 44 ]
[ "$password" != "$root_password" ]
set -C
sed -e "s/^LOCAL_UID=.*/LOCAL_UID=$(id -u)/" \
    -e "s/^LOCAL_GID=.*/LOCAL_GID=$(id -g)/" \
    -e "s/^MYSQL_PASSWORD=$/MYSQL_PASSWORD=$password/" \
    -e "s/^MYSQL_ROOT_PASSWORD=$/MYSQL_ROOT_PASSWORD=$root_password/" \
    -e "s|^APP_KEY=$|APP_KEY=base64:$key|" .env.example > .env
printf '%s\n' 'Local .env created. Keep it private.'
