# ForgeOS 0.4 alpha

13 December 2026. KDE edition, x86-64, AMD/Intel graphics target.

The desktop has a single bottom panel, standard window controls, subdued
colors and a plain wallpaper. The Qt Hub uses the system palette, with compact
application controls. Boot, splash, login and installer branding are retained.
The website uses plain documentation-style pages and a real Hub capture.

GIMP, Inkscape, Audacity, VLC, Kate and Filelight are included. Steam and
Waydroid are inherited from Bazzite. Android images, games, compatibility
runners and the configured Flatpak collections require separate downloads.

## Build and checks

- Image: `localhost/forgeos:0.4-final`
- Image ID: `2173adf93af0e6e342243cb90170f76bd17eb9c7ded192861f4e2b0ebfb16d81`
- Base: Fedora 45 through the previously built Bazzite-derived 0.3 image.
- 14 bootc checks passed, one skipped, no warnings.
- 24 source tests passed.
- ISO: `forgeos-0.4-kde-alpha.iso` (7,649,951,744 bytes).
- SHA-256: `c3abebdc3a85ff577aedb12cdb2b352849bc8054aba4a89d5df8e19c05144eff`.
- BIOS and UEFI boot entries are present. VM startup testing is in progress.
- No public ISO download is offered; the local copy is in the Desktop ForgeOS folder.

## Limits

Full installation, first desktop login, app downloads, Waydroid and physical
hardware testing are incomplete. GNOME and Hyprland are separate unbuilt
recipes. A signed public ForgeOS update feed is not yet published. Use a VM
for testing. The installer asks you to create your own account; there is no
shared default username or password.
