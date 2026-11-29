#!/bin/sh
set -eu
sdk=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd -P)
command -v openapi-python-client >/dev/null
version=$(openapi-python-client --version)
case "$version" in *'0.28.3') ;; *) echo 'Use the qualified openapi-python-client 0.28.3'; exit 1 ;; esac
work=$(mktemp -d "${TMPDIR:-/tmp}/orbitspace-python-generate.XXXXXX")
trap 'rm -rf -- "$work"' EXIT HUP INT TERM
openapi-python-client generate --path "$sdk/api/python-input.yaml" --config "$sdk/scripts/generator.json" --meta none --output-path "$work/generated" > "$work/generation.log" 2>&1 || { cat "$work/generation.log"; exit 1; }
if grep -iE 'warning|error' "$work/generation.log" >/dev/null; then cat "$work/generation.log"; exit 1; fi
rm -f "$work/generated/.gitignore"
if [ "${1:-}" = --check ]; then
  diff -ru --exclude=__pycache__ "$sdk/src/orbitspace/generated" "$work/generated"
else
  rm -rf -- "$sdk/src/orbitspace/generated"
  cp -R "$work/generated" "$sdk/src/orbitspace/generated"
fi
python3 -B "$sdk/scripts/generate-sync.py" "$@"
