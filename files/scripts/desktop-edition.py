#!/usr/bin/python3
"""Apply desktop defaults to an offline ForgeOS image."""
import sys
import subprocess
from pathlib import Path

edition = sys.argv[1]
name, manager = {'gnome':('GNOME', 'gdm'), 'hyprland':('Hyprland','sddm')}[edition]

def write(path, content):
    path = Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(content)

def change(path, old, new):
    p = Path(path)
    if p.exists():
        p.write_text(p.read_text().replace(old,new))

unit = '/usr/lib/systemd/system/'+manager+'.service'
assert Path(unit).exists()
dm = Path('/etc/systemd/system/display-manager.service')
if dm.is_symlink():
    dm.unlink()
dm.symlink_to(unit)
write('/usr/lib/systemd/system-preset/01-forgeos-desktop.preset',
      'enable '+manager+'.service\ndisable plasmalogin.service\n')
change('/usr/lib/os-release', '0.5.1 KDE Alpha', '0.5.1 '+name+' Alpha')
change('/usr/lib/os-release', '(KDE Alpha)', '('+name+' Alpha)')
change('/usr/lib/os-release', 'VARIANT="KDE Plasma"', 'VARIANT="'+name+'"')
change('/usr/lib/os-release', 'VARIANT_ID="kde"', 'VARIANT_ID="'+edition+'"')
change('/usr/lib/os-release','IMAGE_ID="forgeos"',f'IMAGE_ID="forgeos-{edition}"')
change('/usr/lib/os-release','BOOTLOADER_NAME="ForgeOS 0.5.1"',f'BOOTLOADER_NAME="ForgeOS 0.5.1 {name}"')
for p in Path('/usr/share/ublue-os/motd').glob('template*.md'):
    change(p, '0.5.1 · KDE', '0.5.1 · '+name)
if edition == 'gnome':
    assert Path('/usr/share/wayland-sessions/gnome.desktop').exists()
    change('/etc/xdg/autostart/forgeos-welcome.desktop','OnlyShowIn=KDE;', 'OnlyShowIn=GNOME;KDE;')
    for old,new in [('systemsettings','gnome-control-center'), ('dolphin','nautilus')]:
        change('/usr/share/forgeos/forgeos_core.py', '("'+old+'",)', '("'+new+'",)')
    change('/etc/gdm/custom.conf','[daemon]\n','[daemon]\nDefaultSession=gnome.desktop\n')
    subprocess.run(['glib-compile-schemas','--strict','/usr/share/glib-2.0/schemas'],check=True)
else:
    assert Path('/usr/bin/Hyprland').exists()
    sessions = Path('/usr/share/forgeos-sessions')
    sessions.mkdir(exist_ok=True)
    for src in ('forgeos-hyprland.desktop','plasma.desktop'):
        write(sessions/src,(Path('/usr/share/wayland-sessions')/src).read_text())
    write('/etc/sddm.conf.d/99-forgeos.conf','[Wayland]\nSessionDir=/usr/share/forgeos-sessions\n[Users]\nRememberLastSession=true\n')
    change('/etc/yum.repos.d/forgeos-hyprland.repo','enabled=1','enabled=0')
subprocess.run(['python3','-m','compileall','-q','/usr/share/forgeos'],check=True)
