# ForgeOS installer correction 0.2.1

The original 0.2 KDE alpha used the Fedora Kinoite Anaconda profile, which
inherits KDE settings that hide user creation. ForgeOS did not provide the
matching first-boot account wizard, leaving installations without a login.

The correction adds an installer-only configuration override restoring the
account page and timezone page. It also restores user and password spokes for
the GTK interface. Users choose their own credentials; no default account,
password, or automatic login is introduced.

The OS payload remains the original 0.2 image. This is an installer revision,
not a new OS deployment. Existing installations are not modified automatically.

- File: `forgeos-0.2.1-kde-alpha.iso`
- Size: 6,778,847,232 bytes
- SHA-256: `2cf65a9d02f75193a83c587f1b3ec1eee7674e30f708d776121cf424c62ea673`
- BIOS and UEFI boot entries preserved; installer media checksum regenerated.
- Source configuration validation and 21 regression tests pass.
- Graphical account-page verification is in progress.

The original ISO should not be used for new installations. Keep any existing
VM disk containing needed files before reinstalling. A full installed-desktop
login test and hardware validation remain outstanding.
