# ForgeOS 0.5.1 alpha

**Public alpha for testing.** [Release notes and known issues](https://forgeos-studio.pages.dev/release.html) · [SHA-256 checksums](docs/SHA256SUMS.txt)

All four installers include [Apx Subsystems](https://forgeos-studio.pages.dev/help.html#apx) from Vanilla OS, ForgeOS wallpaper fallbacks and a text installer option. Apx uses Podman and Distrobox. Images download on demand. See [source and license](https://github.com/Vanilla-OS/apx/tree/v3.1.2).

[Desktop comparison](https://forgeos-studio.pages.dev/#editions) · [Download installers](https://forgeos-studio.pages.dev/downloads.html) · [Install guide](https://forgeos-studio.pages.dev/install.html) · [AI Q&A](#ai-in-forgeos)

**Account setup corrected:** the original KDE ISO inherited a
Fedora profile that hid user account creation. Do not reinstall from that ISO.
The corrected installer restores the account page; there is no default username
or password. See [installation guidance](docs/install.html).

A Fedora-based gaming desktop with creator tools, straightforward backup setup, and a small control hub. **ForgeOS is a working name.** The four desktop editions target x86-64 desktops and laptops with AMD or Intel graphics and share a Bazzite base.

**[Download ForgeOS 0.5.1 Alpha](https://forgeos-studio.pages.dev/#editions)** in KDE Plasma, GNOME, Hyprland or Harbour (macOS-inspired Plasma). This repository contains the build recipe, application source, validation tools, and CI workflows. The source ZIP is not an installer; the ISO is a separate artifact. See [current release notes](https://github.com/bobby47273491287/forgeos/releases/tag/v0.5.0-alpha) for its checksum and test limits. An image-signing public key is included; the previous builder disk is missing and the private key is unavailable. See [STATUS.md](STATUS.md) for verified results and remaining milestones.

## Begin in three steps

1. Read the default application list below; internet access is required for first-login app downloads.
2. Follow [BUILD.md](docs/BUILD.md) to build locally on Linux or publish your image using GitHub Actions.
3. Build an ISO and follow [TESTING.md](docs/TESTING.md) in a virtual machine before installing on your computer.

## Changes in 0.5

The new image includes Krita, LMMS, SuperTux, KeePassXC, Okular, KolourPaint, KCalc, KCharSelect and KColorChooser. The ForgeOS Hub opens on first login. The desktop uses a new evening wallpaper and ForgeOS system identity. The base remains Bazzite.

## Changes in 0.4.1

- A saved First steps checklist for desktop setup, app downloads and backups.
- Local free-space and Android setup information, plus a Copy report button.
- A Desktop settings shortcut and clearer missing-application messages.
- Read-only Hub checks stop after 15 seconds instead of remaining stuck.
- Corrected version and theme descriptions.

See [0.4.1 build notes](docs/RELEASE-0.4.1.md).

## Changes in 0.4

The KDE default now uses a single bottom panel, standard window controls,
muted blue accents and a plain charcoal wallpaper. The Hub follows the system
palette and uses compact controls. The website has a simpler layout and an
actual application capture from the Linux image.

GIMP, Inkscape, Audacity, VLC, Kate and Filelight remain included in the image.
Steam and Waydroid come from Bazzite. Games, Android images, compatibility
runners and the Flatpak collections download separately.

The 0.4 image passed 14 bootc integrity checks (one skipped, no warnings).
27 source tests pass. Full installed-desktop and hardware validation remain
outstanding. See [release notes](docs/RELEASE-0.4.md).

Website: https://forgeos-studio.pages.dev/

GitHub Pages: https://bobby47273491287.github.io/forgeos/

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

All desktop recipes now include automatic per-user installation of Heroic, ProtonUp-Qt, Lutris, Bottles, OBS Studio, Kdenlive, Krita, Blender, and Pika Backup. These Flatpaks download on login and are not an offline ISO payload. Steam and Waydroid commands are checked during image construction; Android setup and launch menu entries are included. Android images and Proton runners download separately. The KDE image is built; first-login downloads and Android app compatibility still need end-to-end testing.

## AI in ForgeOS

### Was AI used to build ForgeOS?

Yes. The project owner chose the goals, desktop editions and design direction. OpenAI Codex helped write and edit build scripts, desktop settings, the website, documentation and tests. It also ran build and publishing tools.

### Did AI create the whole operating system?

ForgeOS builds on Fedora and Bazzite. The Linux kernel, desktop environments and bundled applications come from their respective developers. The ForgeOS work combines and customizes those projects.

### Are the desktop previews real screenshots?

The desktop previews are layout illustrations made with ForgeOS wallpapers. The Hub image is a capture of the application. It does not show a full installed session.

### Do I need an AI account to use ForgeOS?

No AI account is required to download the ISO or run the installer. The website has no AI chat or AI tracking feature. Individual apps and online services may have their own account requirements.

### How was the AI-assisted work checked?

Checks included source tests, ISO checksums and download tests. The GNOME, Hyprland and Harbour installers reached user creation in QEMU text mode. Full graphical installs remain unverified. Hyprland had rendering problems in a nested display test.

### Can AI make mistakes here?

Yes. Generated code and instructions can be wrong even when automated tests pass. These unsigned alpha builds have no public OS update feed. Test in a VM, keep backups and report errors with your edition and the steps that triggered them. Remove personal information from logs before posting.

[Report an issue](https://github.com/bobby47273491287/forgeos/issues)
