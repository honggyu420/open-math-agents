#!/usr/bin/env bash
set -euo pipefail
if [[ $# != 1 ]]; then
  echo "Usage: bash replay.sh /path/to/open-math-agents" >&2
  exit 2
fi
source_dir=$(cd "$(dirname "$0")" && pwd)
upstream=$(cd "$1" && pwd)
build_dir=$(mktemp -d "${TMPDIR:-/tmp}/debruijn-order16.XXXXXXXX")
printf 'Checking in %s\n' "$build_dir"
mkdir -p "$build_dir/OMAStatements"
cp "$upstream/statements/oeis-a006946.lean" "$build_dir/OMAStatements/S_oeis_a006946.lean"
for unit in Cert Upper Instance16 Upper16 Exact16; do
  cp "$source_dir/$unit.lean" "$build_dir/"
done
cd "$build_dir"
export LEAN_PATH="$build_dir${LEAN_PATH:+:$LEAN_PATH}"
for unit in OMAStatements/S_oeis_a006946 Cert Upper Instance16 Upper16 Exact16; do
  lean -j 1 -o "$unit.olean" "$unit.lean"
done
