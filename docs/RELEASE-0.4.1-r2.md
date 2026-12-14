# ForgeOS 0.4.1 installer revision 2

14 December 2026 · KDE · x86-64

The first menu now offers a media check, standard installation, basic
graphics and startup messages. The media check starts after 15 seconds.
The recovery submenu retains the rescue option. START-HERE.txt on the
disc explains the first boot and account setup.

The installed OS, kernel and apps are the same as 0.4.1. The installer
runtime may display 0.4 and the internal stage-two volume label is unchanged.
Existing systems do not need to reinstall for this menu update.

- File `forgeos-0.4.1-r2-kde-alpha.iso`
- SHA-256 `0c7225dd02fb031c2e25ce2ab2ada46ff244fc2df7aeedfb4c84201e0cd2ee53`
- Embedded media check passed. UEFI startup in QEMU displayed the revised boot menu.
- Full installation, desktop login and physical hardware remain unverified.

## Rebuild from a surviving 0.4.1 ISO

On Linux with Python 3.11+, xorriso and isomd5sum installed, run

    python3 scripts/remaster-r2.py forgeos-0.4.1-kde-alpha.iso forgeos-0.4.1-r2-kde-alpha.iso

The script checks the input hash, replaces both GRUB menus, replays the
boot configuration and verifies the embedded media checksum. Rebuilding at
a different time can change the output hash.

## VM recovery

The example scripts/start-r2-vm.sh uses QEMU, KVM, OVMF and WSLg on Ubuntu
24.04. It expects the r2 ISO under /root and allocates a fresh sparse 64 GiB
disk on first run. Keep separate backups of your virtual disk, firmware
variables and project files. An ISO alone cannot restore an installed VM.
