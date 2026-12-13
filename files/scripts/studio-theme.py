#!/usr/bin/python3
"""Configure image-wide appearance defaults without editing personal profiles."""
import configparser
from pathlib import Path
import shutil

def update(path, values):
    p = Path(path)
    config = configparser.ConfigParser(interpolation=None, strict=False)
    config.optionxform = str
    if p.exists():
        config.read(p)
    for section, entries in values.items():
        if not config.has_section(section):
            config.add_section(section)
        config[section].update(entries)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('w') as f:
        config.write(f, space_around_delimiters=False)

if Path('/usr/bin/plasmashell').exists():
    update('/etc/xdg/kdeglobals', {
        'KDE': {'LookAndFeelPackage': 'org.forgeos.studio'},
        'General': {'ColorScheme': 'ForgeStudio', 'AccentColor': '139,166,194'},
        'Icons': {'Theme': 'forge-studio'},
    })
    update('/etc/xdg/plasmarc', {'Theme': {'name': 'forge-studio'}})
    update('/etc/xdg/ksplashrc', {'KSplash': {'Theme': 'org.forgeos.studio', 'Engine': 'KSplashQML'}})
    update('/etc/xdg/konsolerc', {'Desktop Entry': {'DefaultProfile': 'ForgeOS.profile'}})
    update('/etc/xdg/kcm-about-distrorc', {'General': {
        'Name': 'ForgeOS', 'LogoPath': '/usr/share/icons/hicolor/scalable/apps/forgeos.svg',
        'Website': 'https://github.com/bobby47273491287/forgeos', 'Variant': 'Alpha 0.4'}})
    update('/etc/xdg/kscreenlockerrc', {'Greeter': {'WallpaperPlugin': 'org.kde.image'},
        'Greeter][Wallpaper][org.kde.image][General': {'Image': 'file:///usr/share/wallpapers/ForgeOS/contents/images/3840x2160.jpg'}})

if Path('/usr/bin/plasmalogin').exists():
    update('/etc/plasmalogin.conf', {
        'Greeter': {'WallpaperPluginId': 'org.kde.image', 'ShowClock': 'true'},
        'Greeter][Wallpaper][org.kde.image': {'Image': 'file:///usr/share/wallpapers/ForgeOS/contents/images/3840x2160.jpg'},
    })
else:
    Path('/usr/lib/tmpfiles.d/forgeos-greeter.conf').unlink(missing_ok=True)

if Path('/usr/share/themes/Breeze-Dark').exists():
    update('/etc/gtk-3.0/settings.ini', {'Settings': {
        'gtk-theme-name': 'Breeze-Dark', 'gtk-icon-theme-name': 'forge-studio',
        'gtk-application-prefer-dark-theme': 'true'}})

# Retain upstream password-prompt and progress artwork, with our own palette
# and watermark; the two-step plugin continues handling encrypted-disk prompts.
theme = Path('/usr/share/plymouth/themes/forgeos')
for asset in Path('/usr/share/plymouth/themes/spinner').glob('*.png'):
    shutil.copy2(asset, theme / asset.name)

from PySide6.QtGui import QGuiApplication, QImage, QPainter, QColor, QFont
app = QGuiApplication([])
image = QImage(640, 140, QImage.Format.Format_ARGB32_Premultiplied)
image.fill(QColor(0, 0, 0, 0))
painter = QPainter(image)
painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
painter.setPen(QColor('#8ba6c2'))
painter.setFont(QFont('Noto Sans', 32, QFont.Weight.Normal))
painter.drawText(image.rect(), 0x84, 'ForgeOS')
painter.end()
assert image.save(str(theme / 'watermark.png'))
update('/etc/plymouth/plymouthd.conf', {'Daemon': {'Theme': 'forgeos'}})

# Render the bundled vector wallpaper; no external artwork or network needed.
from PySide6.QtSvg import QSvgRenderer
wallpaper = QImage(3840, 2160, QImage.Format.Format_RGB32)
wallpaper.fill(QColor('#24282d'))
brush = QPainter(wallpaper)
QSvgRenderer('/usr/share/wallpapers/ForgeOS/contents/images/forgeos.svg').render(brush)
brush.end()
assert wallpaper.save('/usr/share/wallpapers/ForgeOS/contents/images/3840x2160.jpg', 'JPEG', 95)
