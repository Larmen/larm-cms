#!/usr/bin/env bash
set -euo pipefail

# Minimal start script for development
export LARM_DATA_PATH="data/posts.json"
export LARM_ADMIN_TOKEN="devtoken"
python3 -m src.app
