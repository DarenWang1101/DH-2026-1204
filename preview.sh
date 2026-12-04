#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 build.py
quarto render
for f in index.html index-ja.html slides.html slides-ja.html; do
  test -s "_output/$f" || { echo "Missing _output/$f" >&2; exit 1; }
done
exec quarto preview . --no-navigate "$@"
