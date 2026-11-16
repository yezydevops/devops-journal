# Day 02: Packages, Services and SSH Keys

## Block 1: Package management (apt)
### What I learned
- apt update vs apt upgrade: apt update updates the list of packages that can be installed while upgrade installs the latest version of the upgradable packages.
- remove vs purge: remove remove/uninstall packages while purge removes/uninstalls the package including its configurations.
- where apt gets its sources (and what a drop-in dir is): apt downloads from repositories listed in /etc/apt/sources.list and /etc/apt/sources.list.d. a drop-in directory holds small separate files that the main config reads in addition to itself.

### Commands I used
| Command | What it does |
|---|---|
| sudo apt update | it updates the list of available packages |
| sudo apt install nginx | it installs the nginx package |
| apt show nginx | shows nginx package info |
| dpkg -L nginx | it lists files owned by the package(nginx) |
| dpkg -S /usr/sbin/nginx | it shows the package owning the file |

## Block 2: Services and processes (systemctl)
### What I learned
- start vs enable: it starts a stopped service while enable sets the service to start on boot.
- reload vs restart: reload applies config changes without stopping/killing the active service while restart stops then runs the service.
- where unit files live, and where my overrides go: unit file lives in /lib/systemd/system while overrides go inside `/etc/systemd/system/<name>.service.d/`

### Commands I used
| Command | What it does |
|---|---|
| systemctl status nginx | it shows the status of the service |
| sudo systemctl enable nginx | it enables nginx making sure it starts on boot |
| journalctl -u nginx | it shows logs for the nginx service |
| ss -tlnp | it shows info about socket connections |
| sudo nginx -t | it tests for errors on nginx's config |

## Block 3: SSH keys
### What I learned
- public key vs private key (which one goes where): public is shared while private is kept in private
- why ~/.ssh must be 700 and authorized_keys 600: because of sshd's StrictModes, keys should only be made accessible to its owner.

### Commands I used
| Command | What it does |
|---|---|
| ssh-keygen -t ed25519 | generate ssh kep pairs |
| ssh-copy-id user@host | copies the public key to the server |
| sudo sshd -t | config syntax testing |


