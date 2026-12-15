#!/usr/bin/env bash
set -euo pipefail

script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
QT_QPA_PLATFORM=offscreen python3 "$script_dir/studio-theme.py"

python3 "$script_dir/identity.py"
chmod 0755 /usr/bin/forgeos-welcome /usr/bin/forgeos /usr/bin/forgeos-hub
python3 -m compileall -q /usr/share/forgeos
python3 -c 'from PySide6 import QtCore, QtGui, QtWidgets'
test -x /usr/bin/flatpak
test -x /usr/bin/konsole
command -v steam
command -v waydroid
command -v waydroid-launcher
command -v ujust
command -v rpm-ostree
QT_QPA_PLATFORM=offscreen python3 -c 'from PySide6.QtWidgets import QApplication; app = QApplication([])'
/usr/bin/forgeos --help
/usr/bin/forgeos --dry-run install create

# Validate desktop integration when the upstream validator is available.
if command -v desktop-file-validate >/dev/null 2>&1; then
    desktop-file-validate /usr/share/applications/forgeos-hub.desktop
fi

# The boot splash lives in the initramfs, so include the new theme there too.
mkdir -p /var/roothome
for kernel in /usr/lib/modules/*; do
    test -d "$kernel" || continue
    dracut --force --no-hostonly "$kernel/initramfs.img" "${kernel##*/}"
done
