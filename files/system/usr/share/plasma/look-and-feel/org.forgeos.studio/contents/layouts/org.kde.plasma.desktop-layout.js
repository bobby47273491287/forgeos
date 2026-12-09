// Initial layout for new ForgeOS accounts; existing profiles keep their choices.
var top = new Panel;
top.location = 'top';
top.height = 36;
top.addWidget('org.kde.plasma.kickoff');
top.addWidget('org.kde.plasma.pager');
top.addWidget('org.kde.plasma.panelspacer');
top.addWidget('org.kde.plasma.systemtray');
top.addWidget('org.kde.plasma.digitalclock');
var dock = new Panel;
dock.location = 'bottom';
dock.alignment = 'center';
dock.height = 60;
dock.minimumLength = 420;
dock.maximumLength = 760;
dock.length = 620;
dock.hiding = 'dodgewindows';
var tasks = dock.addWidget('org.kde.plasma.icontasks');
tasks.currentConfigGroup = ['General'];
tasks.writeConfig('launchers', ['applications:forgeos-hub.desktop', 'applications:steam.desktop',
    'applications:org.kde.dolphin.desktop', 'applications:gimp.desktop',
    'applications:org.inkscape.Inkscape.desktop', 'applications:org.kde.konsole.desktop']);
var allDesktops = desktops();
for (var i = 0; i < allDesktops.length; i++) {
    allDesktops[i].wallpaperPlugin = 'org.kde.image';
    allDesktops[i].currentConfigGroup = ['Wallpaper', 'org.kde.image', 'General'];
    allDesktops[i].writeConfig('Image', 'file:///usr/share/wallpapers/ForgeOS/contents/images/3840x2160.jpg');
}
