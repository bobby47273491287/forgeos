#!/usr/bin/env bash
set -euo pipefail
QT_QPA_PLATFORM=offscreen python3 "$(dirname "$0")/harbour.py"
