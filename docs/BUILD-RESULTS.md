# ForgeOS KDE 0.2 alpha build — 7 December 2026

The local installer ISO was built successfully. It is an AMD/Intel x86-64 KDE alpha for testing, not a production release.

- Filename: `forgeos-0.2-kde-alpha.iso`
- Size: 6,778,978,304 bytes (6.78 GB / 6.31 GiB)
- SHA-256: `03371af523310b5a12289ac2c138e9df300c81b1ba8af70aa4f564eefe8b25eb`
- Base: Bazzite stable, Fedora 45, digest `sha256:a6061d1f2e9399d39b4a523c1b8e85275e65f53c456ae87e778e5646ed51420d`
- Exported OS image digest: `sha256:51b7fb1f9c979d69c226b6e4e9f662c745b66c4af8714c195b499ef05697a864`
- Builder: Ubuntu 24.04 WSL2, BlueBuild 0.9.42, Linux Podman 4.9.3, build-container-installer v1.5.0 with the checked-in local-alpha installer customizations.

## Verified

The recipe schema, Python source checks, 19 automated tests, and Linux image-construction checks passed. The image contains the ForgeOS Hub, Steam, Waydroid host commands, Android shortcuts, branding, and default Flatpak configuration. All nine default app IDs passed Flathub validation.

The ISO build exited successfully and its SHA-256 checksum matched. Inspection found both BIOS and UEFI El Torito entries and the expected ForgeOS volume label. A KVM smoke test using the ISO's extracted kernel and initrd loaded its installer runtime from the attached ISO and reached Anaconda's installation menu. No virtual or physical target disk was attached or modified.

This test does not validate the firmware boot path, a completed installation, graphics, gaming performance, Secure Boot enrollment, Android application compatibility, or recovery on real hardware. The GNOME and Hyprland recipes have not been built.

## Alpha limitations

There is no published ForgeOS OS update feed. The local installer intentionally preserves its local image origin instead of using the upstream installer's placeholder repository. Do not rely on the Hub's update button for OS updates in this alpha.

The nine Flatpak apps download after login; their full app data is not embedded for offline use. Steam downloads Proton runners as needed. Waydroid needs its Android image initialized after installation. The ISO does not contain the private image-signing key, and no detached signature for the ISO is claimed.

The source and website are prepared locally; GitHub upload and public website deployment remain unfinished.
