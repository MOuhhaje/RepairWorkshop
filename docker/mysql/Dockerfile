# Disposable development/test image only; preserve the upstream server and entrypoint.
ARG MYSQL_IMAGE=mysql:8.4.13.1@sha256:32e5836cf9530d670b55a27114f647c7d6bca27efacb87b47f83b41e7362c378
ARG GO_IMAGE=golang:1.26.12-trixie@sha256:a4e5273a163a48d467ecdf092c9c56e64c3c5d239912fd283b6185c7876da915
FROM ${GO_IMAGE} AS gosu-build
ARG GOSU_REVISION=29b939aa5bd4dc588af765b8248f6e39150d2565
ENV CGO_ENABLED=0 GOTOOLCHAIN=local GOSUMDB=sum.golang.org
RUN set -eux; \
    git init /src; \
    git -C /src fetch --depth 1 https://github.com/tianon/gosu.git "$GOSU_REVISION"; \
    git -C /src checkout --detach FETCH_HEAD; \
    test "$(git -C /src rev-parse HEAD)" = "$GOSU_REVISION"; \
    cd /src; go mod download; go mod verify; \
    go build -mod=readonly -trimpath -ldflags '-d -w' -buildvcs=true -o /out/gosu .; \
    go version -m /out/gosu
FROM ${MYSQL_IMAGE}
# MySQL Shell is a separate optional client, not the server or classic mysql CLI.
# RPM dependency checking remains enabled; do not remove individual metadata files.
RUN set -eux; \
    rpm -qf /usr/lib/mysqlsh/lib/python3.13/site-packages/certifi-2026.2.25.dist-info/METADATA | grep '^mysql-shell-'; \
    rpm -e mysql-shell; \
    rpm -q mysql-community-server-minimal; \
    command -v mysqld; command -v mysql; command -v mysqladmin; command -v mysql_tzinfo_to_sql; \
    test ! -e /usr/lib/mysqlsh/lib/python3.13/site-packages/certifi-2026.2.25.dist-info/METADATA
COPY --from=gosu-build --chmod=0755 /out/gosu /usr/local/bin/gosu
RUN set -eux; gosu --version; gosu nobody true; test "$(gosu mysql id -u)" = "$(id -u mysql)"
