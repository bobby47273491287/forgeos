# Website deployment

The website is static HTML, CSS, JavaScript, and bundled images in `docs/`.

For Cloudflare Pages, import the GitHub repository, choose the `main` production
branch, use no framework preset, leave the build command empty, and set the
output directory to `docs`. Use the free assigned `pages.dev` hostname.
No application secrets or backend services are required.

The GitHub Pages workflow also publishes `docs/` when Pages is configured to
use GitHub Actions. Only report either deployment as live after its deployment
has succeeded and the returned URL has been checked.

The OS build is separate from website publishing. Do not publish private
signing keys, virtual machine disks, or an ISO as repository source files.
The website must not advertise an ISO download until the artifact is actually
hosted and its checksum and release notes are available.
