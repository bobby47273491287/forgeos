# ForgeOS 0.4.1 alpha

13 December 2026. KDE / x86-64; AMD and Intel graphics target.

## Changes

First steps in the Hub saves a local checklist for display settings, initial
app downloads, Steam, backups and optional Android setup. These are manual
reminders, not a claim that the tasks have been completed automatically.

The local system report now includes free space and Android configuration.
Copy report puts the visible report on the clipboard; it does not upload it.
Desktop settings opens KDE's settings app. Missing-app errors identify the
requested app. Read-only checks time out after 15 seconds and can be retried.
The timeout does not cancel detached installations, updates or app sessions.

Version numbers and the KDE theme descriptions now match the simpler design.
The existing included apps and corrected account-creation installer remain.

## Verification

- 27 source tests passed, including low-space and unavailable-storage cases.
- Qt checks in the Linux image passed for timeout recovery, saved checklist
  choices, clipboard copying and actual application rendering.
- 14 bootc integrity checks passed; one skipped.
- Image ID: `9025a1836cd5175c2f9e1f67bd3b45e5bc7406e5b4afe4ccf7567fe3d7b4d4ef`.
- ISO: `forgeos-0.4.1-kde-alpha.iso` (7,650,148,352 bytes).
- SHA-256: `4e4066b8ab1e6c50a636a38f02a077b3608d207a9d414c4e8f004de42f067ad9`.
- Verified the ISO contains exactly one OCI image reference, selecting 0.4.1.
- New ISO boot testing has not yet been completed.

This local build layers the updated Hub and theme metadata onto the verified
0.4 image. The installer runtime remains the corrected 0.4 runtime. Its internal
boot volume label is retained so the installer can find its second stage.
Full installation, first desktop login, Android apps and physical hardware
remain unverified. There is no public ForgeOS update feed or public ISO download.
