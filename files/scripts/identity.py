#!/usr/bin/python3
"""ForgeOS KDE image defaults. Run inside the build root only."""
from pathlib import Path
import re
import shutil

def edit(name, old, new):
    path = Path(name)
    if path.is_file():
        path.write_text(path.read_text().replace(old, new))

site = 'https://forgeos-studio.pages.dev'
repo = 'https://github.com/bobby47273491287/forgeos'
release = Path('/usr/lib/os-release')
fields = dict(NAME='ForgeOS', PRETTY_NAME='ForgeOS 0.5.1 KDE Alpha', ID='forgeos',
              ID_LIKE='fedora', VERSION='0.5.1 (KDE Alpha)', VERSION_CODENAME='',
              LOGO='forgeos', DEFAULT_HOSTNAME='forgeos', HOME_URL=site,
              DOCUMENTATION_URL=site+'/guide', SUPPORT_URL=repo+'/issues',
              BUG_REPORT_URL=repo+'/issues', VARIANT='KDE Plasma', VARIANT_ID='kde',
              BUILD_ID='0.5.1-alpha', BOOTLOADER_NAME='ForgeOS 0.5.1', IMAGE_ID='forgeos')
# Keep VERSION_ID aligned with Fedora RPM release detection.
keep = [s for s in release.read_text().splitlines() if s.partition('=')[0] not in fields and not s.startswith('CPE_NAME=')]
release.write_text('\n'.join([f'{k}="{v}"' for k,v in fields.items()]+keep)+'\n')
edit('/etc/xdg/kcm-about-distrorc','Alpha 0.4','Alpha 0.5.1')
edit('/etc/xdg/kdeglobals','DefaultProfile=Vapor.profile','DefaultProfile=ForgeOS.profile')
edit('/usr/share/bluebuild/default-flatpaks/configuration.yaml','  - org.kde.krita\n','')
for name in ('bazzite-documentation','io.github.rfrench3.bazzite-updater','io.github.ublue_os.yafti_gtk','discourse'):
    path = Path('/usr/share/applications',name+'.desktop')
    if path.exists():
        path.write_text('[Desktop Entry]\nType=Application\nName=Legacy shortcut\nHidden=true\nNoDisplay=true\nExec=/usr/bin/false\n')
for name in ('/etc/xdg/autostart/bazzite-announcement.desktop','/etc/skel/.config/autostart/bazzite-portal.desktop'):
    path = Path(name)
    if path.exists():
        path.write_text('[Desktop Entry]\nType=Application\nName=Announcements\nHidden=true\nExec=/usr/bin/false\n')
for path in Path('/usr/share/ublue-os/motd').glob('template*.md'):
    path.write_text('# ForgeOS 0.5.1 · KDE\n\nOpen ForgeOS Hub for games, creative tools and backups.\n\n`forgeos --help` · [Installation guide]('+site+'/install)\n')
aliases = Path('/etc/profile.d/bazzite-neofetch.sh')
if aliases.exists():
    aliases.write_text("alias neofetch='fastfetch'\nalias neowofetch='fastfetch'\n")
for name in ('bazzite-blue.png','bazzite-glass.png','bazzite'):
    path = Path('/usr/share/wallpapers',name)
    if path.exists():
        target = Path('/usr/share/forgeos/upstream-art',name)
        target.parent.mkdir(exist_ok=True)
        if not target.exists():
            shutil.move(str(path), str(target))
for path in Path('/usr/share/ublue-os/bazaar').glob('main.yaml'):
    edit(path,'Bazzite','The upstream project')
