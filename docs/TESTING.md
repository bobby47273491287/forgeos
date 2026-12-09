# Testing ForgeOS

**Source checks, image builds, VM boots, and physical-hardware tests are separate results.** At this source-alpha stage, the operating-system image and ISO have not been built or boot-tested. Do not treat the checklist below as completed test evidence.

## Source validation

Install `requirements-dev.txt` in a Python virtual environment, then run from the project root:

```bash
python scripts/validate.py
python -m unittest discover -s tests -v
```

Record the command output and exact source revision. Check the recipe and supporting files, command construction, app-pack behavior, cancellation handling, and error reporting. Python tests can validate application logic without executing real package installs or changing the host operating system.

Linux-specific checks should also cover shell syntax, desktop launchers, executable permissions, and the Qt application with the dependencies installed. A Windows Python pass cannot establish that Linux integration works.

## Container build

- Build the recipe with the pinned BlueBuild CLI and capture the complete log.
- Confirm that the expected Bazzite base and ForgeOS files are present.
- Confirm that the Hub and CLI dependencies resolve and that their entry points launch in the intended environment.
- Record the source revision, base-image digest, resulting image digest, and tool versions.
- For a published image, verify its cosign signature using the public key you independently trust. Confirm the image's installed policy refers to the intended registry namespace and public key.

A successful build is required before calling the project installable. A boot test is required before calling the image bootable in practice.

## UEFI virtual-machine test

Use a disposable virtual disk, UEFI firmware, at least 8 GB RAM where possible, and sufficient storage for the OS and test apps. VM graphics are suitable for checking basic UI behavior; they do not establish gaming performance or physical GPU compatibility.

| Check | Expected result |
| --- | --- |
| ISO boot | Installer opens without an emergency shell |
| Installation | Installation completes on the selected virtual disk |
| First boot | User reaches KDE, can sign in, and has working networking |
| Hub launch | ForgeOS Hub opens from the application menu without a traceback |
| App packs | Selected Flatpak apps install, progress and failures are visible, and cancellation does not falsely report success |
| Repeat operation | Reinstalling an existing pack behaves sensibly and does not reinstall unrelated apps |
| Update | The update action starts the upstream updater and reports its actual result |
| Rollback cancellation | Declining confirmation leaves deployments unchanged |
| Rollback confirmation | With two deployments available, rollback selects the previous OS deployment without silently rebooting |
| Backup access | The backup action opens Pika or clearly explains that the app must be installed |
| Offline behavior | Network-dependent operations fail clearly while local Hub navigation remains usable |
| Restart | A normal reboot returns to a working desktop |

For rollback testing, first create two known image deployments in the VM. Record deployment status before and after the action. Confirm personal files remain separate from the OS rollback mechanism.

## Backup and restore test

Install the protect pack and open Pika Backup. Create a test folder with a few disposable files, choose a separate backup destination, and complete a backup. Change or remove a test file, then restore it to a temporary location and compare its contents. Confirm the user can find the backup destination and understand its password or recovery requirements.

Backup software being installed is not evidence of a backup. An OS rollback is not a restore of game saves, documents, or application data. Do not mark backup support verified until the restore test succeeds.

## AMD/Intel hardware test

After the VM checks pass, test a spare machine or a clearly selected spare drive. Record CPU, GPU, device model, firmware mode, and image digest. Check graphics acceleration, a representative Proton game, audio, controller input, networking, display scaling, external displays, and suspend/resume. On a laptop, also check brightness, battery reporting, and power management.

Test Steam Big Picture as a desktop application. A dedicated Gamescope/Steam Gaming Mode session is outside this edition's scope. The current [Bazzite hardware guide](https://docs.bazzite.gg/Gaming/Hardware_compatibility_for_gaming/) describes hardware requirements and device caveats; upstream support does not substitute for testing this custom image.

## Release record

For every release candidate, keep a short record of which checks ran, their results, the test hardware, and any unresolved failures. Include build logs, signatures, image digests, and ISO checksums. Until those records exist, label the deliverable **source alpha; image and hardware validation pending**.
