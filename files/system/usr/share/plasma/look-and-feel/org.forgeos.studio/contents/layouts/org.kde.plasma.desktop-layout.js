// Default layout for new accounts. Existing user layouts are preserved.
var panel = new Panel;
panel.location = 'bottom';
panel.height = 42;
panel.addWidget('org.kde.plasma.kickoff');
var tasks = panel.addWidget('org.kde.plasma.icontasks');
tasks.currentConfigGroup = ['General'];
tasks.writeConfig('launchers', ['applications:org.kde.dolphin.desktop', 'applications:org.kde.krita.desktop', 'applications:org.kde.konsole.desktop', 'applications:steam.desktop', 'applications:forgeos-hub.desktop']);
panel.addWidget('org.kde.plasma.systemtray');
panel.addWidget('org.kde.plasma.digitalclock');
var screens = desktops();
for (var i = 0; i < screens.length; i++) {
    screens[i].wallpaperPlugin = 'org.kde.image';
    screens[i].currentConfigGroup = ['Wallpaper', 'org.kde.image', 'General'];
    screens[i].writeConfig('Image', 'file:///usr/share/wallpapers/ForgeOS/contents/images/3840x2160.jpg');
}
