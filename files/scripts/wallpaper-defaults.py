"""Make system fallbacks and Plasma Login use the edition artwork."""
import configparser
from pathlib import Path
import subprocess
import json

wall = Path('/usr/share/wallpapers')
jpg = wall/'ForgeOS/contents/images/3840x2160.jpg'
assert jpg.stat().st_size > 10000
uri = jpg.as_uri()
def update(path, section, **keys):
    config = configparser.ConfigParser(interpolation=None, strict=False)
    config.optionxform = str
    config.read(path)
    if section not in config:
        config.add_section(section)
    config[section].update(keys)
    with open(path, 'w') as out:
        config.write(out, space_around_delimiters=False)

for target in ['/etc/plasmalogin.conf', '/usr/lib/plasmalogin/defaults.conf', '/etc/xdg/kscreenlockerrc']:
    if not Path(target).exists():
        continue
    update(target,'Greeter',WallpaperPlugin='org.kde.image')
    update(target,'Greeter][Wallpaper][org.kde.image][General',Image=uri,PreviewImage=uri)
    if target == '/etc/plasmalogin.conf':
        update(target,'Greeter][Wallpaper][org.kde.image',Image=uri,PreviewImage=uri)
# Replace both formats to cover old profiles and consumers that assume JXL.
for ext in ('jxl','png'):
    target = wall/('convergence.' + ext)
    target.unlink(missing_ok=True)
    subprocess.run(['magick','-limit','thread','2',str(jpg),'-quality','90',str(target)],check=True)
    assert subprocess.check_output(['magick','identify','-format','%wx%h',str(target)]) == b'3840x2160'
for name in ('default.jxl','default-dark.jxl'):
    link = Path('/usr/share/backgrounds')/name
    link.unlink(missing_ok=True)
    link.symlink_to('../wallpapers/convergence.jxl')
for theme in (wall.parent/'plasma/look-and-feel').glob('org.forgeos.*'):
    folder = theme/'contents/plasmoidsetupscripts'
    folder.mkdir(exist_ok=True)
    (folder/'org.kde.plasma.folder.js').write_text(
        'applet.wallpaperPlugin = "org.kde.image";\n'
        'applet.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];\n'
        'applet.writeConfig("Image", "'+uri+'");\n'
        'applet.writeConfig("PreviewImage", "'+uri+'");\n'
        'applet.reloadConfig();\n')
meta = wall/'ForgeOS/metadata.json'
info = json.loads(meta.read_text())
info['KPlugin']['Name'] = 'ForgeOS'
meta.write_text(json.dumps(info)+'\n')
