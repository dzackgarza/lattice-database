#!/usr/bin/env bash
set -euo pipefail
umask 077
directory="$(mktemp -d "$RUNNER_TEMP/lattice.XXXXXXXX")"
printf '%s\n' "$LATTICE_SSH_KEY" > "$directory/key"
printf '%s\n' "$LATTICE_HOST_KEY" > "$directory/hosts"
ssh -fNT -o ConnectTimeout=15 -o BatchMode=yes -o IdentitiesOnly=yes -o ExitOnForwardFailure=yes \
    -o ServerAliveInterval=15 -o ServerAliveCountMax=3 -o StrictHostKeyChecking=yes \
    -o HostKeyAlias=lattice-db -o "UserKnownHostsFile=$directory/hosts" -i "$directory/key" \
    -L 127.0.0.1:15447:127.0.0.1:5447 "lattice-forward@$LATTICE_HOST"
printf 'PGHOST=127.0.0.1\nPGPORT=15447\nPGDATABASE=latticedb\n' >> "$GITHUB_ENV"
