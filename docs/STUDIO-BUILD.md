# Studio 0.3 local build

Built 9 December 2026 for x86-64 AMD/Intel desktops, KDE edition.

- ISO: `forgeos-0.3-studio-kde-alpha.iso`
- Size: 7,319,126,016 bytes. Desktop copy SHA-256 matches the builder artifact.
- SHA-256: `cf11370b8a9c811b6a6174c60927b35e2549c4dc1143f7d6ecaa7432a2dfc03b`
- Local image ID: `e679542d7c1d8f61392c649874bd25e9359761073b2e05c5b8f35c9e727fd29e`
- BIOS and UEFI boot entries present; installer media checksum embedded.
- UEFI VM boot reached the ForgeOS Studio graphical installer after media
  checking. Navigated through setup to the Create account page; username and
  passphrase fields are visible. No account was created by the agent.
- Native GIMP, Inkscape, Audacity, VLC, Kate, and Filelight packages verified.
- 14 bootc checks passed, one skipped, no warnings; 24 source tests passed.
- ForgeOS Plymouth theme verified in the rebuilt initramfs.

The original 0.2 ISO must not be used for new installations because it hides
account creation. This build carries the corrected installer profile and
ForgeOS Studio appearance. Create your own account during installation.

The ISO retains its internal 0.2 volume label for compatibility with the
existing bootloader stage-two references; the payload is Studio 0.3.

Full installed-desktop, gaming, Android, suspend, hardware, and update testing
remain outstanding. GNOME and Hyprland are unbuilt recipes. There is no public
ISO download or published ForgeOS update feed yet.
