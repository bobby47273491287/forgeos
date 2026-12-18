# ForgeOS development log

## 0.5.1 public alpha

All four installers passed media checks and reached user creation in QEMU text mode. The images are unsigned and full graphical installation remains unverified. See [release notes](https://forgeos-studio.pages.dev/release.html) and [checksums](docs/SHA256SUMS.txt).

## 16 December 2026 - 0.5 desktop editions

GNOME, Hyprland and Harbour passed media checks and reached user creation in QEMU text mode via the installer kernel and initrd. Full graphical installs remain unverified. Hyprland passed configuration validation but had rendering errors in a nested session. See [edition notes](docs/EDITIONS.md).

## 14 December 2026 — installer revision 2

Added basic graphics and startup messages to the main boot menu. The installed OS remains at 0.4.1. See the [revision notes](docs/RELEASE-0.4.1-r2.md) for verification and recovery instructions.


## 13 December 2026 — website privacy and security

- Added an optional notice preference cookie, with a no-storage choice and removal control.
- Added a descriptive privacy notice; project email is awaiting the maintainer.
- Added a restrictive CSP, framing protection, HTTPS and browser-permission headers.
- Removed inline website styles to support the CSP. Cookie controls passed browser checks.
- Cloudflare receives HTTP headers; GitHub Pages receives the HTML policy subset.
- These measures are not a legal-compliance certification.

## 13 December 2026 — 0.4.1 usability and reliability

- Added saved setup guidance, desktop settings access and copyable local reports.
- Added storage capacity and Android setup information.
- Added timeout recovery for read-only Hub checks and corrected app errors.
- Passed 27 source tests, Qt interaction checks and 14 bootc checks (one skipped).
- Image and ISO built; payload selection verified. New ISO boot testing is pending. See [build notes](docs/RELEASE-0.4.1.md).


## 13 December 2026 — 0.4 appearance

- Built a KDE image with a single bottom panel, neutral colors, muted blue
  accents, standard window controls and a plain wallpaper.
- Simplified the native Hub and the website; the website uses an actual
  application capture rather than an illustrated desktop.
- Passed 24 source tests and 14 bootc integrity checks (one skipped).
- Existing websites are live on Cloudflare Pages and GitHub Pages.
- ISO packaging and publication of the new design are being completed.
- Full installed-desktop, Android, first-login downloads and hardware tests
  remain outstanding. See [0.4 release notes](docs/RELEASE-0.4.md).


## 9 December 2026 — Studio 0.3

- Built the KDE Studio image and ISO with original mint/charcoal styling,
  icons, panel layout, splash, login background, terminal, and boot branding.
- Included GIMP, Inkscape, Audacity, VLC, Kate, and Filelight in the image;
  added direct launch buttons to the native Hub.
- Verified the branded graphical installer and Create account fields by
  booting the Studio ISO in a fresh UEFI VM. No default password or account.
- Desktop ISO copy checksum matches the builder artifact.
- Passed 24 source tests and 14 bootc integrity checks (one skipped).
- Updated and visually reviewed the website, with clear app download and
  release limitations. GitHub and Cloudflare publication remain pending.
- See [Studio build details](docs/STUDIO-BUILD.md). Full installed desktop and
  hardware validation remain outstanding.

## 8 December 2026 — installer accounts and website completion

- Found the account lockout cause: Fedora Kinoite inherits the KDE profile,
  which hides Anaconda account creation and expects a first-boot wizard.
- Added an installer-only override exposing account creation in both Web UI
  and GTK. No default credentials or automatic login are introduced.
- Added regression tests for profile overrides and repeated Lorax generation.
- Added website installation guidance, mobile navigation, a 404 page, and
  Cloudflare Pages publishing instructions and response headers.
- Source checks and 21 tests pass. Website navigation and feature tabs were
  checked in the browser. A corrected ISO is being rebuilt and verified.
- GitHub and Cloudflare deployment are not yet complete; no live deployment
  URL or public ISO download is claimed.

## 5 December 2026 — 0.2 improvements

- Added GNOME recipe and experimental Hyprland recipe with KDE fallback.
- Added the optional Forge Studio KDE Global Theme: top bar, centered dock, and left-side window controls. Plasma session testing is pending.
- Added Lutris, Bottles, and guided Waydroid initialization/launch; official Proton remains managed by Steam.
- Expanded automated checks to 19 passing tests. Website feature tabs, keyboard navigation, NVIDIA guidance, and mobile overflow were checked in a real browser.

- Added individual-app selection with bundle allowlist validation and duplicate removal.
- Added a bundled offline backup and recovery guide with restore instructions.
- Added original Mint Orbit wallpaper as a KDE wallpaper package.
- Refined Hub labels and collection controls; inspected actual Qt rendering at 1100px and 600px widths.
- Added a responsive project website, interactive feature tabs, hardware guidance, and GitHub Pages workflow.
- All 16 backend tests passed. Qt status subprocess completed and both layouts rendered under the Windows offscreen platform. Linux actions remain untested.
- GitHub publishing is being attempted through the user's browser. Deployment is not yet verified.

The first full OS image and ISO still require signing setup and a Linux container build. No performance improvements, boot success, or completed backup are claimed.

## 5 December 2026 — source alpha

Confirmed direction: Bazzite-based Fedora desktop, KDE Plasma, x86-64 AMD/Intel desktop and laptop graphics. Priorities are gaming, creator tools, and easy file backups. ForgeOS is a working name.

Implemented:
- BlueBuild recipe inheriting Bazzite stable, with independent display branding.
- Native PySide6 Hub and CLI for optional Gaming, Create, Protect, and Develop app packs.
- Steam and Big Picture shortcuts; Pika Backup setup entry point.
- Existing Bazzite update tooling and explicitly confirmed OS rollback without automatic reboot.
- Source validation and manually triggered signed-image build workflows.
- Build, signing, installer, and test documentation.

Validation performed locally:
- Configuration and Python syntax validation passed.
- All 12 backend unit tests passed, covering command construction, input rejection, dry-run isolation, error handling, and rollback confirmation.
- Linux payload line endings normalized to LF.

Not yet verified:
- Qt GUI runtime and visual behavior on Linux.
- Full OCI image build, signed publication, and installer generation.
- UEFI boot, graphics acceleration, audio, Wi-Fi, controllers, suspend, and update/rollback behavior on real hardware.
- Backup scheduling and a restore into a separate destination.

The Windows development host has no usable Docker/Podman runtime; WSL reported REGDB_E_CLASSNOTREG. No bootable ForgeOS image or ISO exists yet. App packs are optional downloads, not preinstalled applications. Pika Backup must be configured before it protects files; OS rollback is not a personal-file backup.

## Next milestones

- [x] Establish a private GitHub repository for source and progress tracking.
- [x] Validate configuration and backend behavior locally.
- [ ] Complete source upload and verify repository contents.
- [ ] Run GitHub source validation.
- [ ] Generate the project signing key and configure SIGNING_SECRET; commit only cosign.pub.
- [ ] Build and publish the first signed container image.
- [ ] Generate the installer on a Linux builder and record SHA-256.
- [ ] Complete VM tests, then AMD/Intel hardware tests.
- [ ] Test backup restoration before promoting the alpha.

Keep this file updated with actual results. A successful source check does not mean the operating system has been built or boot-tested.

## Default image applications

All three desktop recipes now include automatic per-user installation of Heroic, ProtonUp-Qt, Lutris, Bottles, OBS Studio, Kdenlive, Krita, Blender, and Pika Backup. These Flatpaks download on login and are not an offline ISO payload. Steam and Waydroid commands are checked during image construction; Android setup and launch menu entries are included. Android images and Proton runners download separately. This is source configuration, pending an actual image build and boot test.

## 6 December 2026 — Linux builder

Installed WSL 3.0.5 and Windows Podman 6.2.1, enabled Virtual Machine Platform, and imported an official checksum-verified Ubuntu 24.04 image as ForgeOS-Builder. Installed Linux Podman 4.9.3, Buildah, Skopeo, and BlueBuild 0.9.42. All 19 tests and BlueBuild recipe validation pass in Linux. Generated a signing key with Cosign 3.1.4; only cosign.pub is included in source. Private key remains under /root/forgeos-signing inside WSL. First KDE ISO build is in progress.

## 7 December 2026 — KDE installer built

The 6.78 GB KDE alpha ISO was built successfully. SHA-256 verification passed, BIOS and UEFI boot entries are present, and a KVM test loaded the installer runtime from the ISO and reached the Anaconda menu. No disks were attached to the test VM. See docs/BUILD-RESULTS.md for artifact details, test limits, and the missing OS update feed. Installer scripts now preserve the local image origin and include post-install helpers only once. GitHub publication remains unfinished.
