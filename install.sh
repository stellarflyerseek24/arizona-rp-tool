#!/bin/sh
set -eu
python -m venv .venv
. .venv/bin/activate
pip install -e .
echo installed arizona-rp-tool
# 8gs2-54fe
