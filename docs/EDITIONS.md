# ForgeOS 0.5 desktop editions

These x86-64 test installers are built from the ForgeOS 0.5 KDE image. Both include the same gaming, creative and backup tools and retain Plasma for recovery. The recipes describe future source builds. The local installers use new OCI layers on the existing image. They are unsigned. There is no OS update feed.

## GNOME

Choose GNOME using the gear menu in GDM. Press Super to open Activities. The favourites include Files, Ptyxis, Steam, Krita and ForgeOS Hub. The desktop uses the ForgeOS evening landscape and dark appearance. The Fedora Xwayland package replaces the Terra variant to meet GNOME session dependencies.

## Hyprland

Select ForgeOS Hyprland from the SDDM session list. Waybar shows workspaces, time, audio and connectivity. Wofi opens with Super+D. Super+Enter starts Konsole, Super+H opens ForgeOS Hub, Super+L locks and Super+Shift+E exits. See [all shortcuts](hyprland.txt). A custom Lua file can override settings in `~/.config/hypr/local.lua`.

Hyprland and its companion components come from the [ashbuk Fedora COPR](https://github.com/AshBuk/Hyprland-Fedora). Use a Wayland-capable GPU. Basic graphics can help the installer but may prevent the compositor from running. If the session fails, choose Plasma. Verify screen locking, suspend and resume before leaving a machine unattended.

## Testing

Start with a clean virtual disk and create your own account. No default password is configured. The local launchers use different virtual disks for each desktop. Eject the installation media after setup. Test on spare hardware before making these your main OS.

## Harbour

This Plasma edition uses an original coastal wallpaper, a floating dock and a global menu for compatible apps. See [Harbour controls](harbour.txt). It runs Linux software.

## Download format

The website serves one ISO per edition. GitHub hosts the shared KDE parts and the additional bytes for each edition. The download worker streams them in the order recorded in scripts/release.json. Each span gives the source index, byte offset and length. Source 4 is the edition delta. Do not flash individual parts or delta files.
