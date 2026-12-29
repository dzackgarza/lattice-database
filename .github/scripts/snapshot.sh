#!/usr/bin/env bash
set -euo pipefail
umask 077
docker run --rm --network host -e PGHOST -e PGPORT -e PGDATABASE -e PGUSER -e PGPASSWORD \
    postgres:18 pg_dump --no-owner --no-acl --format=custom > "$RUNNER_TEMP/latticedb.dump"
docker run --rm -i postgres:18 pg_restore --list < "$RUNNER_TEMP/latticedb.dump" >/dev/null
