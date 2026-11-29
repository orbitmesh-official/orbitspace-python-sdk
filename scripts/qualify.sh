#!/bin/sh
set -eu
sdk=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd -P)
root=$(CDPATH= cd -- "$sdk/../.." && pwd -P)
export PYTHONDONTWRITEBYTECODE=1
if [ -f "$root/apps/developer/scripts/export-contracts.py" ]; then
  python3 -B "$sdk/scripts/verify-release.py"
  python3 -B "$sdk/scripts/export-contract.py"
fi
cmp "$sdk/api/public-contract.json" "$sdk/src/orbitspace/public-contract.json"
python3 -B "$sdk/scripts/verify-contract.py"
sh "$sdk/scripts/generate.sh" --check
PYTHONPATH="$sdk/src" python3 -m pytest -p no:cacheprovider "$sdk/tests" -q
python3 -m build --no-isolation --outdir "${TMPDIR:-/tmp}/python-sdk-dist" "$sdk"
python3 -m twine check "${TMPDIR:-/tmp}/python-sdk-dist/"*
python3 -B "$sdk/scripts/verify-install.py" "${TMPDIR:-/tmp}/python-sdk-dist"
