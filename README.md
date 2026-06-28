# Umvirt WebPulse VM Backend

Python scripts allowing to interact WebPulse Frontend with Weblulse VM and firewall.

## License

GPL

## Installation

Install packaes:

- qemu
- libvirt
- virt-manager
- python-pillow
- fcron

Deploy a VM to use as WebPulseVM.

Place scripts on virtualization server in writable directory.

Place scripts in fcron task scheduler to execute every minute.

Copy config.json.sample to config.json and edit it.

To use firewall copy firewall.tpl.sample to firewall.tpl end edit it.

## Scripts

- dispatcher.py - get tasks from Frontend
- firewall.py - Firewall configuration
- isolist.py - send ISO-files list to Frontend
- restart.py - restart Webpulse VM
- screenshot.py - send screenshot to Frontend