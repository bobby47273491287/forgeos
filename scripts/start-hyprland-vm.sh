#!/usr/bin/env bash
set -euo pipefail
vm_dir=/root/forgeos-051-hyprland-vm
mkdir -p "$vm_dir"
exec 9>"$vm_dir/run.lock"
if ! flock -n 9; then
    echo 'ForgeOS VM is already running.' >&2
    exit 0
fi
test -f "$vm_dir/OVMF_VARS.fd" || cp /usr/share/OVMF/OVMF_VARS_4M.fd "$vm_dir/OVMF_VARS.fd"
test -f "$vm_dir/forgeos.qcow2" || qemu-img create -f qcow2 "$vm_dir/forgeos.qcow2" 64G
exec >>"$vm_dir/console.log" 2>&1
exec qemu-system-x86_64 \
  -name "ForgeOS 0.5.1 Hyprland Alpha" \
  -machine q35,accel=kvm -cpu host -m 4096 -smp 2 \
  -drive if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/OVMF_CODE_4M.fd \
  -drive if=pflash,format=raw,file="$vm_dir/OVMF_VARS.fd" \
  -drive file="$vm_dir/forgeos.qcow2",if=virtio,format=qcow2 \
  -cdrom /root/forgeos-0.5.1-hyprland-alpha.iso \
  -boot order=cd,menu=on \
  -nic user,model=virtio-net-pci \
  -device virtio-vga -display gtk,show-cursor=on \
  -device qemu-xhci -device usb-tablet \
  -audiodev pa,id=audio0,server=unix:/mnt/wslg/PulseServer \
  -device intel-hda -device hda-duplex,audiodev=audio0 \
  -serial file:"$vm_dir/serial.log" -monitor none
