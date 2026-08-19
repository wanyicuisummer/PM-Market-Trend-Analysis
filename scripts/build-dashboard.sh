#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
src="$root/dashboard"
out="$root/dist"

rm -rf "$out"
mkdir -p "$out"

for file in index.html styles.css app.js data.js; do
  if [[ ! -f "$src/$file" ]]; then
    echo "Missing dashboard/$file" >&2
    exit 1
  fi
  cp "$src/$file" "$out/$file"
done

echo "Built static site to dist/"
ls -l "$out"
