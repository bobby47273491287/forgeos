#!/usr/bin/env bash
set -euo pipefail
if rpm -q terra-xorg-x11-server-Xwayland >/dev/null; then
    dnf5 -y --repo=fedora --repo=updates swap terra-xorg-x11-server-Xwayland xorg-x11-server-Xwayland
fi
