Vanilla OS Apx v3.1.2 on ForgeOS
Use Apx as a regular user with Podman and Distrobox.
Internet access is required to create a subsystem and install packages.
Containers share access to your files. Use trusted software and keep backups.

Example in a host terminal
  apx stacks list
  apx subsystems new --stack debian --name tools
  apx tools update
  apx tools install htop
  apx tools enter
In the subsystem type htop to run it. Type exit to return to ForgeOS.
For more options use apx --help and apx tools --help.

Apx by Vanilla OS contributors. Unmodified upstream amd64 binary.
Source and build instructions at https://github.com/Vanilla-OS/apx/tree/v3.1.2
See /usr/share/licenses/apx/COPYING.md for license terms.
