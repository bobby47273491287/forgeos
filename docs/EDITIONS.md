# Choose your ForgeOS desktop

All editions are source alphas, not validated installers. They target AMD/Intel x86-64 PCs. Build them separately; do not layer GNOME and KDE desktop groups onto a running Atomic system.

| Edition | Recipe | What it contains |
| --- | --- | --- |
| KDE | `recipe.yml` | Bazzite KDE, ForgeOS Hub, custom wallpaper, optional Studio theme |
| GNOME | `gnome.yml` | Bazzite GNOME plus the same Hub, app packs, and Android setup; Konsole is included for interactive tasks |
| Hyprland experimental | `hyprland.yml` | Bazzite KDE fallback plus an additional Hyprland login session, Waybar, Wofi, and Mako |
| Forge Studio | Included in KDE | KDE appearance with a single bottom panel, standard window controls and muted colors |

## Forge Studio

On KDE, open System Settings → Colors & Themes → Global Theme and choose **Forge Studio**. Apply its desktop layout only if you want your panel arrangement replaced. Record or back up your existing configuration first. The theme supplies a top menu bar, centered app dock, left-side window controls, and ForgeOS artwork. It uses existing Breeze components and original layout code, not Apple assets. This layout still requires Plasma runtime testing.

## Hyprland

This optional recipe enables the `craftidore/wayblueorg-hyprland` community COPR, also referenced by Wayblue's Hyprland recipe. It is separate from Fedora's official repositories. Repository availability for the Fedora release used by Bazzite must be checked at build time; a missing package is a build failure, not something to bypass by mixing Fedora releases.

Choose **ForgeOS Hyprland (experimental)** on the login screen. KDE remains available if the session fails. Super+Enter opens a terminal, Super+D opens the launcher, Super+H opens the Hub, and Super+Shift+E exits. The sample keyboard layout is US; copy and adapt the configuration for your layout and monitor setup.

The sample does not configure a screen locker or automatic idle locking. Use KDE for normal unattended use until a locker and idle policy are integrated and tested. Screen sharing, portals, suspend, authentication, accessibility, and gaming need additional session testing. This is an experimental compositor configuration, not a completed desktop environment.

References: [Bazzite image choices](https://docs.bazzite.gg/General/FAQ/), [Wayblue Hyprland modules](https://github.com/wayblueorg/wayblue/blob/live/recipes/common/hyprland-modules.yml), [KDE Global Themes](https://develop.kde.org/docs/plasma/), [Hyprland documentation](https://wiki.hypr.land/).
