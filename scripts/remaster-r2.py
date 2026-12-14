#!/usr/bin/env python3
"""Rebuild the 0.4.1 installer menu on Linux without changing its OS image."""
from pathlib import Path
import hashlib
import subprocess
import sys
import tempfile

def run(*args):
    subprocess.run(args, check=True)

def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

src, dst = map(Path, sys.argv[1:])
if dst.exists() or digest(src) != '4e4066b8ab1e6c50a636a38f02a077b3608d207a9d414c4e8f004de42f067ad9':
    raise SystemExit('Expected original ForgeOS 0.4.1 ISO and a new output path')
with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)
    maps = []
    for index, target in enumerate(['/EFI/BOOT/grub.cfg', '/boot/grub2/grub.cfg']):
        cfg = folder / f'{index}.cfg'
        run('xorriso', '-osirrox', 'on', '-indev', src, '-extract', target, cfg)
        text = cfg.read_text()
        first = text.index('menuentry ')
        rescue = text.index("menuentry 'Rescue")
        prefix = text[:first].replace('set timeout=60','set timeout=15').replace('set default="1"','set default="0"')
        menu = prefix + 'set menu_color_highlight=black/light-cyan\n'
        for title, flags in [('Check media and install ForgeOS 0.4.1 (r2)', 'rd.live.check quiet'),
                             ('Install ForgeOS 0.4.1 (r2)', 'quiet'),
                             ('Install with basic graphics', 'nomodeset'),
                             ('Install with startup messages', '')]:
            menu += f"menuentry '{title}' {{\n  linux /images/pxeboot/vmlinuz inst.stage2=hd:LABEL=forgeos-x86_64-0-2-alpha {flags}\n  initrd /images/pxeboot/initrd.img\n}}\n"
        menu += "submenu 'Recovery and other drives' {\n  " + text[rescue:].replace('Rescue a forgeos system','Rescue an installed system')
        cfg.chmod(0o600)
        cfg.write_text(menu)
        maps.extend(['-map', cfg, target])
    notes = folder / 'START-HERE.txt'
    notes.write_text('ForgeOS 0.4.1 installer revision 2\nUse the default media check first. For a blank installer screen, restart with basic graphics.\nCreate a personal account during installation. There is no default password.\nAfter installation boot from the installed drive. Back up personal files separately.\nhttps://forgeos-studio.pages.dev/install\n')
    run('xorriso','-indev',src,'-outdev',dst,'-boot_image','any','replay',*maps,'-map',notes,'/START-HERE.txt')
run('implantisomd5','--force',dst)
run('checkisomd5',dst)
dst.with_name(dst.name+'-CHECKSUM').write_text(digest(dst)+'  '+dst.name+'\n')
