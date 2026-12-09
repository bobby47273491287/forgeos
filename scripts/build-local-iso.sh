#!/usr/bin/env bash
set -euo pipefail
if [[ $# != 2 ]]; then
    echo "Usage: $0 /absolute/path/forgeos.oci.tar /absolute/output/directory" >&2
    exit 2
fi
source_image=$(realpath "$1")
test -f "$source_image"
mkdir -p "$2"
output_dir=$(realpath "$2")
script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
export GOMAXPROCS=${GOMAXPROCS:-2}
podman build -t localhost/forgeos-iso-builder:v1.5.0 "$script_dir/iso-builder"
# The caller supplies an existing image archive. This does not publish an image,
# configure a remote update feed, or write to a physical disk.
podman run --name forgeos-iso-build-0-3 --privileged --network=host \
  --volume "$source_image:/img_src/forgeos.oci.tar:ro" \
  --volume "$output_dir:/build-container-installer/build" \
  --volume dnf-cache:/cache/dnf \
  localhost/forgeos-iso-builder:v1.5.0 \
  VARIANT=Kinoite VERSION=45 IMAGE_NAME=forgeos IMAGE_TAG=0.3-alpha \
  IMAGE_REPO=ghcr.io/bobby47273491287 IMAGE_SIGNED=true \
  IMAGE_SRC=oci-archive:/img_src/forgeos.oci.tar \
  ISO_NAME=build/forgeos-0.3-studio-kde-alpha.iso DNF_CACHE=/cache/dnf \
  SECURE_BOOT_KEY_URL=https://github.com/ublue-os/bazzite/raw/main/secure_boot.der \
  ENROLLMENT_PASSWORD=universalblue WEB_UI=false
