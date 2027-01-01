#!/usr/bin/env bash
set -eu
mkdir spectrum
mkdir spectrum/posters
python3 sphere.py
for i in $(seq 0 8); do python3 finals.py "$i"; done
python3 validate.py
