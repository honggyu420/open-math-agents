#!/usr/bin/env bash
set -euo pipefail
if [[ $# != 2 ]]; then
  echo "Usage: bash replay.sh /path/to/open-math-agents /new/build/directory" >&2
  exit 2
fi
source_dir=$(cd "$(dirname "$0")" && pwd)
python3 "$source_dir/prepare.py" "$1" "$2"
cd "$2/slim"
export LEAN_PATH="$PWD${LEAN_PATH:+:$LEAN_PATH}"
while IFS= read -r unit; do
  lean -j 1 -o "$unit.olean" "$unit.lean"
done < units.txt
