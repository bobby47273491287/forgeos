# ForgeOS KDE appearance (0.4)

Forge Studio is the name of the KDE theme shipped with ForgeOS.
The Fedora and Bazzite foundations remain credited in project documentation.

## Appearance

- Forge Studio is the default global theme for new KDE accounts.
- Charcoal surfaces, muted blue accents, a single bottom panel and standard
  window controls replace the earlier top-bar and dock layout.
- ForgeOS wallpaper, Plasma splash, terminal palette, About page branding,
  login wallpaper and greeter colors, and lock-screen wallpaper match the theme.
- The existing Plasma Login Manager handles authentication; its PAM policy and
  password requirements are unchanged. No shared account or autologin is added.
- The Plymouth boot theme preserves upstream encrypted-disk prompts, with
  ForgeOS branding and colors included in the rebuilt initramfs.
- The installer has ForgeOS display branding and exposes account creation.

Existing users keep their personal appearance choices. To apply the complete
new layout to an existing account, select Forge Studio in KDE Global Theme and
review its desktop-layout option. Applying a layout changes panels and widgets.

## Included apps

The Studio image adds native GIMP, Inkscape, Audacity, and VLC packages. Kate
and Filelight are also available. ForgeOS Hub has direct launch buttons for all
six; these apps do not require an additional first-launch download.

Steam and Waydroid continue to come from the Bazzite base. Games, Proton runners,
Android images, and optional Flatpak app collections still download separately.

## Verification

The built Studio image passed 14 bootc container integrity checks (one check
was skipped by the tool), with no warnings. All six app packages were verified
inside the built image. The Hub was rendered from that image, and the ForgeOS
Plymouth files were found inside its rebuilt initramfs. 24 source tests pass.

The previous 0.3 ISO reached the graphical installer and Create account page.
See [0.4 release notes](RELEASE-0.4.md) for the current build status. Full installation and first login remain unverified.
GNOME and Hyprland remain separate, unbuilt recipes; this KDE appearance should
not be described as a tested redesign of those editions.
