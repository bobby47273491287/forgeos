#!/usr/bin/env bash
set -euo pipefail
command -v podman
command -v distrobox
command -v magick
temp=$(mktemp -d)
trap 'rm -f "$temp/apx.tgz" "$temp/apx" "$temp/COPYING.md"; rmdir "$temp"' EXIT
curl -fsSL --retry 3 https://github.com/Vanilla-OS/apx/releases/download/v3.1.2/apx-amd64.tar.gz -o "$temp/apx.tgz"
curl -fsSL --retry 3 https://raw.githubusercontent.com/Vanilla-OS/apx/v3.1.2/COPYING.md -o "$temp/COPYING.md"
echo "3cc5b4cdecd7676640b8db1377be775dcc06bf84880a347c9009c72e4e3826fb  $temp/apx.tgz" | sha256sum -c
echo "e3f962b6c7b77b062ccf9c1509a4541d1e051b850330eb3b461e9b487463b509  $temp/COPYING.md" | sha256sum -c
tar xzf "$temp/apx.tgz" -C "$temp" apx
install -Dm755 "$temp/apx" /usr/bin/apx
install -Dm644 "$temp/COPYING.md" /usr/share/licenses/apx/COPYING.md
chmod 755 /usr/bin/forgeos-apx
python3 "$(dirname "$0")/wallpaper-defaults.py"
