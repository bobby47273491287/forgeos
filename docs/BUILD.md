# Building ForgeOS

These instructions produce an image from the source project. **A local KDE ISO has now been built. The source ZIP does not include it; see [BUILD-RESULTS.md](BUILD-RESULTS.md) for the separate artifact and verification limits.** The current recipe targets AMD/Intel x86-64 desktops and laptops. Do not use it as an NVIDIA or handheld-specific image.

## Requirements

Use a Linux build host with a working Podman or Docker installation and enough disk space for the Bazzite base, image layers, and installer files. ISO generation uses a privileged container. The development machine now has a working Ubuntu 24.04 WSL2 distribution named ForgeOS-Builder with Linux Podman and BlueBuild 0.9.42. WSL is limited to 6 GB RAM, four processors, and 8 GB swap to keep Windows responsive.

Install BlueBuild CLI **v0.9.42** using its [official installation instructions](https://github.com/blue-build/cli#installation). The checked-in GitHub workflow pins the BlueBuild action to the v1.13 commit and selects this CLI version. Review future version updates before changing those pins.

The recipe schema is [recipe-v1.json](https://schema.blue-build.org/recipe-v1.json). BlueBuild documents its local build commands in [Building and testing locally](https://blue-build.org/how-to/local/).

## Validate the source

From the project directory, create a Python virtual environment and install the development requirements. On Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python scripts/validate.py
python -m unittest discover -s tests -v
```

On Windows, use `python -m venv .venv`, then `.venv\Scripts\Activate.ps1`; the remaining Python commands are the same. These checks do not build or boot an operating system. Any validation that fetches the upstream JSON schema requires network access.

## Prepare image signing

Install cosign using [Sigstore's instructions](https://docs.sigstore.dev/cosign/system_config/installation/). In the project directory:

```bash
cosign generate-key-pair
```

For the supplied BlueBuild GitHub action, leave the password empty as described in the [BlueBuild signing guide](https://blue-build.org/how-to/cosign/). Store `cosign.key` securely outside the published project; never commit it. Commit `cosign.pub` at the repository root. The project's ignore rules should exclude private keys, but inspect staged files before committing.

The recipe's signing module installs image verification policies. The GitHub build signs the published image using your key. This image signature is distinct from firmware Secure Boot and does not replace kernel-signing requirements. See the [signing module reference](https://blue-build.org/reference/modules/signing/).

## Build locally on Linux

After adding your public signing key, inspect the generated Containerfile and build:

```bash
bluebuild generate recipes/recipe.yml -o Containerfile.generated
bluebuild build recipes/recipe.yml
```

Review the build output for the resulting image reference and digest. A successful container build is only the first stage of validation. It does not verify booting, graphics acceleration, updates, or backup recovery.

To create an installer directly from the recipe:

```bash
sudo bluebuild generate-iso --iso-name forgeos-0.2-alpha.iso recipe recipes/recipe.yml
```

This command builds the image and then generates the installer; it can repeat image-building work. Use a Linux machine with sufficient free space, and keep the complete log. The output is an installer ISO, not a promise of a live desktop session. The command is documented in [BlueBuild's ISO guide](https://blue-build.org/how-to/generate-iso/).

## Build and publish with GitHub Actions

1. Create a repository under your own GitHub account and upload or commit this complete project, including `.github/`. Keep private keys out of Git.
2. Add the contents of `cosign.key` to the repository's Actions secret named `SIGNING_SECRET`. Commit the matching `cosign.pub`.
3. Enable Actions if required. Run the source-validation workflow and resolve its failures.
4. Manually run the image-build workflow from the Actions tab. Its preflight requires the public key and signing secret. Publishing needs the workflow's package-write permission.
5. After a successful build, inspect the logs and the GHCR package. Set package visibility to public if unauthenticated installer downloads are intended.

The expected published reference is `ghcr.io/YOUR-LOWERCASE-OWNER/forgeos:latest`; use the actual reference and digest reported by the build. Building this source has not created that package for you.

On your Linux ISO-building host, substitute your actual registry owner:

```bash
sudo bluebuild generate-iso --iso-name forgeos-0.2-alpha.iso image ghcr.io/YOUR-LOWERCASE-OWNER/forgeos:latest
```

This project does not automatically create an ISO when it publishes the container image. Record a checksum for the resulting ISO and keep it with the build log. Test it according to [TESTING.md](TESTING.md).

## Installing, updates, and trust

Begin with a disposable UEFI virtual machine. Use the ISO's installer only on the intended virtual disk. Once installed, the Hub's update action calls Bazzite's `ujust update` workflow. Reboot when you choose to activate a staged operating-system update.

An existing Fedora Atomic/Bazzite installation can be rebased to a custom image, but the new signing key must first be trusted. The upstream [BlueBuild installation guide](https://blue-build.org/learn/universal-blue/) describes a two-stage bootstrap that temporarily bypasses image-signature verification. This project does not run that bootstrap automatically. Verify ownership, the public key, and the exact image digest before considering a rebase; use the VM ISO path for initial testing.

ForgeOS follows Bazzite's stable base rather than maintaining its own drivers. Preserve upstream OS identification fields used for package compatibility. Release promotion should record the source commit, base digest, output digest, CLI version, signatures, test results, and ISO checksum. The current moving `stable` tag alone cannot reproduce an old release exactly.

## Other desktops

Choose the recipe in the manual build workflow: `recipe.yml` for KDE, `gnome.yml` for GNOME, or `hyprland.yml` for the experimental session. The last two publish as `forgeos-gnome` and `forgeos-hyprland`. Use the corresponding recipe/image in local build and ISO commands. See [EDITIONS.md](EDITIONS.md) for differences and outstanding validation.

## Local alpha installer workflow

The first local OS image was built successfully using the KDE recipe. Installer packaging uses `scripts/build-local-iso.sh` and a small customization of build-container-installer v1.5.0. This keeps the ForgeOS name, avoids its placeholder update repository, and prevents duplicate post-install script inclusion on resumed builds.

For a new build, work in the Linux filesystem, with the public signing key at the project root:

```bash
export GOMAXPROCS=2
bluebuild generate recipes/recipe.yml -o Containerfile.generated
podman build --layers -f Containerfile.generated -t localhost/forgeos:alpha .
podman save --format oci-archive -o /absolute/path/forgeos.oci.tar localhost/forgeos:alpha
bash scripts/build-local-iso.sh /absolute/path/forgeos.oci.tar /absolute/path/iso-output
```

The installer script retains its container as `forgeos-iso-build` for troubleshooting. Resume an interrupted run with `podman start --attach forgeos-iso-build`; do not start a second build with the same container name. Rename the old container before starting a distinct clean build.

**This local alpha has no published operating-system update feed.** The normal Hub update button is not a configured ForgeOS OS update service. App downloads and app updates still require internet access. Test this ISO in a disposable virtual machine before considering hardware installation. Publishing a signed GHCR image and verifying updates remain separate release requirements.

The private signing key is stored only under `/root/forgeos-signing` in the local builder. Keep that directory private and backed up securely; only `cosign.pub` belongs in the source repository. The generated ISO is not itself claimed to have a detached cryptographic signature; its SHA-256 checksum verifies file integrity.
