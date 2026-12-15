# ForgeOS 0.5 KDE Alpha

The ISO is a revision of the 0.4.1 installer for x86-64 AMD and Intel graphics PCs. It keeps the existing kernel and hardware stack. The installed image uses a new Fedora RPM layer over the original Bazzite-derived OCI image. The system reports ForgeOS with Fedora 45 compatibility. The old signing key is unavailable. The SHA-256 digest checks download integrity. This is an unsigned test build.

## Included on the disc

Krita and KolourPaint cover painting and quick edits. LMMS adds a music sequencer. SuperTux runs offline. KeePassXC, Okular, KCalc, KColorChooser and KCharSelect join the desktop tools. The first login starts ForgeOS Hub once. The ForgeOS theme includes a new evening landscape and a pinned Krita launcher.

Original licences, upstream project information and hardware scripts remain in the image. Some technical tools and logs still use upstream names. There is no published OS update feed. Test in a fresh VM before using physical hardware. Full installation, desktop login and hardware support are unverified.

## How the download works

Both websites link to the same Cloudflare Pages endpoint. The release files live on GitHub. The Pages Worker opens each part in order and streams its bytes to the browser. It accepts a single byte range per request, including ranges spanning two parts. If the stream is interrupted, try resuming or follow the GitHub assembly instructions.

For a new build, update scripts/release.json and the site links and checksums together. Run `node tests/download.mjs` and `python scripts/package-pages.py site.zip` from the repository root. Upload that archive to Cloudflare Pages. GitHub Pages serves the docs directory directly.
