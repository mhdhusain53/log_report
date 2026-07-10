#!/bin/bash
set -euo pipefail

mkdir -p /logs/verifier

# Runs plain pytest using pre-baked dependencies and pipes to ctrf.json
pytest /tests/test_outputs.py --json-ctrf=/logs/verifier/ctrf.json -rA

if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
