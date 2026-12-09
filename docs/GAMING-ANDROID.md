# Windows games and Android apps

## Steam and Proton

Steam comes from the Bazzite base. Official Proton versions are installed and updated by Steam as needed; they are not a separate ForgeOS RPM. Configure Steam Play compatibility and per-game compatibility settings inside Steam. Every ForgeOS edition now configures Heroic, Lutris, Bottles, ProtonUp-Qt, OBS Studio, Kdenlive, Krita, Blender, and Pika Backup as default per-user Flatpaks. ProtonUp-Qt manages compatible community runners such as GE-Proton; restart the relevant launcher after adding a runner. Do not force the same runner on every game.

These Flatpaks are automatically downloaded on login by BlueBuild default-flatpaks v2; their binaries are not embedded as an offline payload in the ISO. Internet access and sufficient disk space are required. The Hub uses the same user installation scope. Steam and the Waydroid host tools are inherited from Bazzite, and the image build now checks that their commands exist. Steam downloads Proton runners as needed. Android images still require initialization after installation. No ISO has been built or boot-tested yet.

## Waydroid

In ForgeOS Hub choose **Set up Android**, or run `forgeos android-setup`. This opens Bazzite's `ujust configure-waydroid` menu. Choose initialization and review the offered image options. Android images are downloaded separately and may need administrator authentication. After initialization, use **Open Android** or `forgeos open android`.

Initialization, Google services, ARM translation, account registration, and licensing decisions are not performed automatically. Do not assume Google Play, ARM-only apps, banking apps, DRM video, or games will work. Hardware acceleration depends on your GPU, drivers, and Wayland session. This project targets AMD/Intel desktop hardware; NVIDIA and other configurations need separate verification.

Install Android applications through a trusted Android app store in your configured container, or use Waydroid's documented APK workflow with APKs you trust. Back up important Android data separately before resetting or replacing its container. The upstream setup menu includes reset operations that can remove Android data; review the menu before selecting one.

Official sources: [Bazzite Waydroid setup](https://docs.bazzite.gg/Installing_and_Managing_Software/Waydroid_Setup_Guide/), [Valve Proton](https://github.com/ValveSoftware/Proton), [ProtonUp-Qt](https://davidotek.github.io/protonup-qt/), [Bottles](https://usebottles.com/), [Lutris](https://lutris.net/).
