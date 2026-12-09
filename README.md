# ForgeOS Studio 0.3 alpha

**Account setup corrected:** the original KDE ISO inherited a
Fedora profile that hid user account creation. Do not reinstall from that ISO.
The corrected installer restores the account page; there is no default username
or password. See [installation guidance](docs/install.html).

A Fedora-based gaming desktop with creator tools, straightforward backup setup, and a small control hub. **ForgeOS is a working name.** This first edition targets x86-64 desktops and laptops with AMD or Intel graphics and uses KDE Plasma through Bazzite.

**Status: local KDE alpha ISO built; installer startup smoke test passed. Full installation and hardware validation remain outstanding.** This repository contains the build recipe, application source, validation tools, and CI workflows. The source ZIP is not an installer; the ISO is a separate artifact. See [build results](docs/BUILD-RESULTS.md) for its checksum and test limits. An image-signing public key is included; the private key stays in the local Linux builder. See [STATUS.md](STATUS.md) for verified results and remaining milestones.

## Begin in three steps

1. Read the default application list below; internet access is required for first-login app downloads.
2. Follow [BUILD.md](docs/BUILD.md) to build locally on Linux or publish your image using GitHub Actions.
3. Build an ISO and follow [TESTING.md](docs/TESTING.md) in a virtual machine before installing on your computer.

## New in Studio 0.3

Forge Studio is the default KDE appearance for new accounts: charcoal and mint
colors, original icons, a top workspace bar, a centered dock, and matching boot,
splash, login, lock-screen, and terminal styling. GIMP, Inkscape, Audacity, VLC,
Kate, and Filelight are included in the system image and launch from the Hub.
See [Studio details and verification](docs/STUDIO.md).

The built image passed 14 bootc integrity checks with no warnings (one skipped).
GitHub and Cloudflare publication remain pending.

## Earlier additions in 0.2

- Select individual apps within a collection instead of installing every app.
- Choose KDE, GNOME, or an experimental Hyprland recipe. Forge Studio is now the default theme on KDE; this is Linux, not macOS. See [desktop editions](docs/EDITIONS.md).
- Add Lutris and Bottles alongside Heroic and ProtonUp-Qt, and initialize Waydroid using the Hub's guided Android setup. See [gaming and Android](docs/GAMING-ANDROID.md).
- Read the backup and recovery guide offline from the Hub.
- Choose the original Mint Orbit wallpaper from KDE wallpaper settings.
- Explore the responsive website in `docs/index.html`, with keyboard-accessible feature tabs and hardware guidance.
- Publish the website with the included GitHub Pages workflow. In repository Settings → Pages, select GitHub Actions. Private-repository Pages requires an eligible GitHub plan; public repositories support Pages on GitHub Free.

The source checks and 24 automated tests pass locally. The Qt Hub was rendered and inspected at wide and narrow sizes on Windows; this does not validate Linux graphics or OS actions. The website was checked in a browser at desktop and phone widths. It is prepared for GitHub Pages but deployment is not yet verified.

A dedicated Ubuntu 24.04 WSL2 workspace named ForgeOS-Builder now provides Podman and BlueBuild 0.9.42. The KDE ISO has been built and reached the installer menu in a VM startup test. Full installation and hardware validation remain incomplete.

## What you get

| Area | Included or provided |
| --- | --- |
| Gaming foundation | Bazzite's Fedora-based KDE desktop, Steam integration, graphics stack, gaming utilities, and image-based update tooling; a ForgeOS update feed is not yet published |
| ForgeOS Hub | A native Qt application for app packs, updates, backup access, and system-management shortcuts |
| Default app packs | Gaming, creator, and backup apps download automatically on login; developer tools remain optional |
| Creator workflow | OBS Studio, Kdenlive, Krita, and Blender configured as default Flatpaks |
| Backups | A shortcut to Pika Backup, with setup and restore guidance |
| Recovery | A confirmed operating-system rollback action; reboot remains a separate user choice |
| Command line | The `forgeos` helper; run `forgeos --help` for available commands |
| Image maintenance | A BlueBuild recipe, validation workflow, and manually triggered signed-image build workflow |

The gaming and hardware foundation comes from Bazzite. ForgeOS adds its own Hub, curated app-pack integration, branding, and build configuration. It does not introduce a new kernel or claim improved frame rates. Bazzite documents deriving custom images as a supported customization approach: [Creating a custom Bazzite image](https://docs.bazzite.gg/Advanced/creating_custom_image/).

App packs are optional downloads. Installing Pika Backup does **not** create a backup: choose a destination, select your files, configure a schedule if desired, and test a restore. Operating-system rollback does **not** restore personal files, game saves, or Flatpak data.

This desktop edition can use Steam Big Picture. That is different from a dedicated Steam Gaming Mode session. A future handheld or console edition would use a separate Bazzite Deck recipe and require its own hardware testing. Game compatibility still depends on the game, Proton, anti-cheat support, and your hardware. See [Bazzite hardware compatibility](https://docs.bazzite.gg/Gaming/Hardware_compatibility_for_gaming/).

## Project map

| File or directory | Purpose |
| --- | --- |
| `recipes/recipe.yml` | ForgeOS image definition, based on `ghcr.io/ublue-os/bazzite:stable` |
| `files/` | Hub, helper, desktop integration, and image customizations |
| `files/scripts/finalize.sh` | Final image setup and checks |
| `.github/workflows/ci.yml` | Source validation |
| `.github/workflows/build.yml` | Manual image build and publication |
| `scripts/validate.py` | Local configuration validation |
| `tests/` | Automated application checks |
| `docs/BUILD.md` | Build, signing, and ISO instructions |
| `docs/TESTING.md` | Source checks and required boot/hardware checks |

The `stable` base tag follows Bazzite updates. This is a repeatable build process, not a promise of bit-for-bit identical output: record the base-image digest and resulting image digest when preparing a release.

## Licensing and attribution

Original ForgeOS source is provided under the MIT license in `LICENSE`. Fedora, Bazzite, BlueBuild, Steam, drivers, and optional applications keep their own licenses and trademarks. ForgeOS is an independent customization and is not an official Fedora or Bazzite edition. A distributable image must retain the notices and satisfy the licenses of all included components.

## Default image applications

All three desktop recipes now include automatic per-user installation of Heroic, ProtonUp-Qt, Lutris, Bottles, OBS Studio, Kdenlive, Krita, Blender, and Pika Backup. These Flatpaks download on login and are not an offline ISO payload. Steam and Waydroid commands are checked during image construction; Android setup and launch menu entries are included. Android images and Proton runners download separately. This is source configuration, pending an actual image build and boot test.
