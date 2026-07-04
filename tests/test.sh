#!/bin/bash
# Verifier entrypoint. Copied to /tests/test.sh and run after the agent finishes.
#
# pytest and pytest-json-ctrf are baked into environment/Dockerfile, so this
# runs plain pytest with no verify-time installs. --ctrf writes the standard
# CTRF report and the 0/1 reward goes to /logs/verifier/, both of which Harbor
# reads.

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
