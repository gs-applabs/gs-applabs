#!/usr/bin/env bash
set -eu
case "${1:-GearWin}" in
 GearWin) indices=3; scope=GearWin ;;
 all) indices="0 1 2 3 4 5 6 7 8"; scope=all ;;
 *) echo "Use GearWin or all (review only)" >&2; exit 2 ;;
esac
mkdir spectrum
mkdir spectrum/posters
python3 sphere.py
for i in $indices; do python3 finals.py "$i"; done
python3 validate.py "$scope"
