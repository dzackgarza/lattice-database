#!/usr/bin/env bash
set -euo pipefail

label="$1"
final="${2:-}"
state="$GITHUB_WORKSPACE/.persist"
mkdir -p "$state/merge"
workspace="$(git rev-parse --show-toplevel)"
python_path="$workspace/research/src:$workspace/src"
if [ -z "$(git config --get merge.keyed-map.driver || true)" ]; then
  git config merge.keyed-map.driver "docker exec -i --workdir \"\$PWD\" --env PYTHONPATH=$python_path sage-env /sage/.venv/bin/python -m latticedb merge-keyed-map %O %A %B"
fi
if [ -z "$(git config --get merge.card-map.driver || true)" ]; then
  git config merge.card-map.driver "docker exec -i --workdir \"\$PWD\" --env PYTHONPATH=$python_path sage-env /sage/.venv/bin/python -m latticedb card_merge %O %A %B"
fi
exec 9>"$state/lock"
flock 9
grep -qxF '/.persist/' .git/info/exclude || echo '/.persist/' >> .git/info/exclude
previous="$(cat "$state/previous-tree" 2>/dev/null || git rev-parse 'HEAD^{tree}')"

git fetch --quiet origin main
selection=()
skipped=()
for path in lattices certificates exceeded.yaml failures failures.yaml; do
  [ -e "$path" ] || continue
  if git rev-parse --quiet --verify "FETCH_HEAD:$path" >/dev/null; then
    selection+=("$path")
  else
    skipped+=("$path")
  fi
done
if [ "${#skipped[@]}" -gt 0 ]; then
  echo "::warning::main no longer tracks ${skipped[*]}; this run started before it was retired, so the snapshot does not carry it."
fi
if [ "${#selection[@]}" -eq 0 ]; then
  echo "No path this checkout holds is on main; nothing to push."
  exit 0
fi

mapfile -t written < <(
  git diff --name-only --no-renames HEAD -- "${selection[@]}"
  git ls-files --others --exclude-standard -- "${selection[@]}"
)
mapfile -t mine < <(
  {
    printf '%s\n' "${written[@]}"
    cat "$state/written" 2>/dev/null || true
  } | sed '/^$/d' | sort -u
)
if [ "${#mine[@]}" -gt 0 ]; then
  printf '%s\n' "${mine[@]}" > "$state/written"
fi
GIT_INDEX_FILE="$state/local-index" git read-tree "$previous"
if [ "${#mine[@]}" -gt 0 ]; then
  printf '%s\n' "${mine[@]}" | GIT_INDEX_FILE="$state/local-index" git update-index --add --remove --stdin
fi
current="$(GIT_INDEX_FILE="$state/local-index" git write-tree)"
git diff-tree -r --name-only --no-renames "$previous" "$current" -- "${selection[@]}" > "$state/changed"
mapfile -t changed < "$state/changed"
if [ "${#changed[@]}" -eq 0 ]; then
  echo "No newly completed computations."
  exit 0
fi

driver_command() {
  local path="$1" base="$2" ours="$3" theirs="$4" driver command
  driver="$(git check-attr merge -- "$path" | sed 's/^[^:]*: merge: //')"
  if [ -z "$driver" ] || [ "$driver" = "unspecified" ] || [ "$driver" = "unset" ]; then
    echo "no merge driver is named for it by .gitattributes"
    return 1
  fi
  command="$(git config --get "merge.$driver.driver" || true)"
  if [ -z "$command" ]; then
    echo "the $driver merge driver is not configured: set merge.$driver.driver"
    return 1
  fi
  command="${command//%O/\"$base\"}"
  command="${command//%A/\"$ours\"}"
  command="${command//%B/\"$theirs\"}"
  printf '%s' "$command"
}

merged_blob() {
  local path="$1" local_blob="$2" key base ours theirs command blob
  key="$(printf '%s' "$path" | tr '/' '_')"
  base="$state/merge/$key.base"
  ours="$state/merge/$key.ours"
  theirs="$state/merge/$key.theirs"
  : > "$base"
  git show "$previous:$path" > "$base" 2>/dev/null || true
  git show "FETCH_HEAD:$path" > "$ours"
  : > "$theirs"
  if [ -n "$local_blob" ]; then
    git cat-file blob "$local_blob" > "$theirs" || return 1
  fi
  if ! command="$(driver_command "$path" "$base" "$ours" "$theirs")"; then
    printf '%s\n' "$command" >&2
    return 1
  fi
  if ! ( cd "$workspace" && eval "$command" ); then
    echo "its merge driver failed" >&2
    return 1
  fi
  blob="$(git hash-object -w --path "$path" "$ours")"
  printf '%s' "$blob"
}

stage_attempt() {
  local path blob main_blob base_blob local_blob
  GIT_INDEX_FILE="$state/index" git read-tree FETCH_HEAD || { echo "cannot read main's tree" >&2; return 3; }
  for path in "${changed[@]}"; do
    main_blob="$(git rev-parse --quiet --verify "FETCH_HEAD:$path" || true)"
    base_blob="$(git rev-parse --quiet --verify "$previous:$path" || true)"
    local_blob="$(git rev-parse --quiet --verify "$current:$path" || true)"
    if [ -z "$main_blob" ] && [ -n "$base_blob" ]; then
      echo "::warning::shard $label: main no longer tracks $path; the snapshot leaves it out, as Git cannot merge a path main retired." >&2
      continue
    elif [ -z "$local_blob" ] && [ "$main_blob" != "$base_blob" ]; then
      echo "::error::shard $label: this run deleted $path and main changed it after this shard's last push; the deletion is not on main and the run continues." >&2
      return 2
    elif [ "$main_blob" != "$base_blob" ]; then
      if ! blob="$(merged_blob "$path" "$local_blob")"; then
        echo "::error::shard $label: $path could not be merged with main, so the values this shard certified since its last push are not on main; the run continues and the path stays this shard's." >&2
        return 2
      fi
      GIT_INDEX_FILE="$state/index" git update-index --add --cacheinfo "100644,$blob,$path" || return 3
      continue
    fi
    if [ -n "$local_blob" ]; then
      GIT_INDEX_FILE="$state/index" git update-index --add --cacheinfo "100644,$local_blob,$path" || return 3
    else
      GIT_INDEX_FILE="$state/index" git update-index --force-remove -- "$path" || return 3
    fi
  done
  return 0
}

snapshot=""
for attempt in $(seq 1 30); do
  git fetch --quiet origin main
  status=0
  stage_attempt || status=$?
  if [ "$status" -eq 2 ] || [ "$status" -eq 3 ]; then
    break
  fi
  tree="$(GIT_INDEX_FILE="$state/index" git write-tree)"
  if [ "$tree" = "$(git rev-parse "FETCH_HEAD^{tree}")" ]; then
    echo "$current" > "$state/previous-tree"
    echo "No newly completed computations."
    exit 0
  fi
  snapshot="$(git commit-tree "$tree" -p FETCH_HEAD -m "feat: certify computed card values (shard $label)")"
  if git push --quiet origin "$snapshot:refs/heads/main"; then
    echo "$current" > "$state/previous-tree"
    echo "Pushed $(git diff --name-only FETCH_HEAD "$snapshot" | wc -l) changed files (attempt $attempt)."
    exit 0
  fi
  sleep $(( RANDOM % 20 + 1 ))
done
if [[ -n "$final" ]]; then
  branch="certify-${GITHUB_RUN_ID}-${GITHUB_RUN_ATTEMPT}-${label%%/*}"
  if [[ -n "$snapshot" ]] && git push --quiet origin "$snapshot:refs/heads/$branch"; then
    echo "::error::shard $label: main did not take this shard's progress; the values are on branch $branch and in the uploaded patch."
  else
    echo "::error::shard $label: the values this shard certified since its last push are not on main; recover them from the uploaded certification patch."
  fi
fi
exit 1
