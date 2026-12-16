// Top menu and a centered floating dock for a fresh Plasma profile.
var menu = new Panel;
menu.location = "top";
menu.height = 32;
menu.floating = false;
var launcher = menu.addWidget("org.kde.plasma.kickoff");
launcher.currentConfigGroup = ["General"];
launcher.writeConfig("icon", "forgeos");
menu.addWidget("org.kde.plasma.appmenu");
menu.addWidget("org.kde.plasma.panelspacer");
menu.addWidget("org.kde.plasma.systemtray");
var clock = menu.addWidget("org.kde.plasma.digitalclock");
clock.currentConfigGroup = ["Appearance"];
clock.writeConfig("showDate", true);
clock.writeConfig("dateFormat", "custom");
clock.writeConfig("customDateFormat", "ddd d MMM");
var dock = new Panel;
dock.location = "bottom";
dock.height = 64;
dock.floating = true;
dock.alignment = "center";
var width = Math.min(544, Math.floor(screenGeometry(0).width * 0.88));
dock.minimumLength = width;
dock.maximumLength = width;
var tasks = dock.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", ["applications:org.kde.dolphin.desktop", "applications:forgeos-hub.desktop", "applications:org.kde.krita.desktop", "applications:org.kde.kate.desktop", "applications:steam.desktop", "applications:org.kde.konsole.desktop", "applications:kdesystemsettings.desktop"]);
var screens = desktops();
for (var i=0; i<screens.length; i++) {
    screens[i].wallpaperPlugin = "org.kde.image";
    screens[i].currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    screens[i].writeConfig("Image", "file:///usr/share/wallpapers/ForgeOS/contents/images/3840x2160.jpg");
}
