#!/usr/bin/python3
from pathlib import Path
import configparser
from PySide6.QtGui import QGuiApplication, QImage, QPainter
from PySide6.QtSvg import QSvgRenderer

def edit(file, changes):
    p=Path(file)
    if not p.exists():return
    s=p.read_text()
    for k,v in changes.items():s=s.replace(k,v)
    p.write_text(s)

for fn in ['kdeglobals','ksplashrc']:
    edit('/etc/xdg/'+fn,{'org.forgeos.studio':'org.forgeos.harbour','ForgeStudio':'ForgeHarbour','139,166,194':'156,164,255'})
edit('/etc/xdg/kcm-about-distrorc',{'Alpha 0.5.1':'Harbour 0.5.1 Alpha','Alpha 0.4':'Harbour 0.5.1 Alpha'})
edit('/usr/share/forgeos/greeter-kdeglobals',{'org.forgeos.studio':'org.forgeos.harbour','ForgeStudio':'ForgeHarbour'})
edit('/usr/lib/os-release',{'0.5.1 KDE Alpha':'0.5.1 Harbour Alpha','(KDE Alpha)':'(Harbour Alpha)','VARIANT_ID="kde"':'VARIANT_ID="harbour"','VARIANT="KDE Plasma"':'VARIANT="Harbour"','IMAGE_ID="forgeos"':'IMAGE_ID="forgeos-harbour"','BOOTLOADER_NAME="ForgeOS 0.5.1"':'BOOTLOADER_NAME="ForgeOS 0.5.1 Harbour"'})
for p in Path('/usr/share/ublue-os/motd').glob('template*.md'):
    edit(p,{'0.5.1 · KDE':'0.5.1 · Harbour'})
cfg=configparser.ConfigParser(interpolation=None,strict=False)
cfg.optionxform=str
cfg.read('/etc/xdg/kwinrc')
cfg['org.kde.kdecoration2']={'library':'org.kde.breeze','theme':'Breeze','ButtonsOnLeft':'XIA','ButtonsOnRight':''}
with open('/etc/xdg/kwinrc','w') as f:cfg.write(f,space_around_delimiters=False)
app=QGuiApplication([])
p=Path('/usr/share/wallpapers/ForgeOS/contents/images')
art=QSvgRenderer(str(p/'forgeos.svg'))
assert art.isValid()
img=QImage(3840,2160,QImage.Format.Format_RGB32)
painter=QPainter(img)
art.render(painter)
painter.end()
assert img.save(str(p/'3840x2160.jpg'),'JPEG',96)
