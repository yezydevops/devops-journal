# Day 01: Lab setup, users and permissions
Date: 15/12/2026          

## What I built
- Created a vm using Oracle VirtualBox as Lab

## Key commands
| Command | What it does |
|---|---|
|`sudo useradd -m -s` | creates a user, user's home directory(-m) and shell(-s)  |
|`sudo chmod` | changes file permission |
|`sudo chown` | changes file ownership |
|`sudo groupadd` | creates group |
|`sudo usermod -aG` | usermod modifies a user, -a appends the user to a group, -G the group the user is added to |
|`sudo passwd` | set a password for a user |

## Proof
- [x] alice creates a file - `echo hello > /srv/project/test.txt` while logged in as alice.
- [x] bob edits it - with bob as a member of devs group, `echo edit >> /srv/project/test.txt`
- [x] carol cannot read it - carol is not the owner of the file nor part of devs group.
- [x] bob can run only the one sudo command - `sudo visudo -f /etc/sudoers.d/bob-nginx` with 'bob ALL=(root) /usr/bin/systemctl restart nginx' written inside the file.
- [x] while logged in is bob, `sudo systemctl restart nginx` works but `sudo systemctl restart nginx.service` doesn't.
 
## In my own words
- 2775 means: 2 means files and directories created inside the directory inherits the parent directory's group and setgid permission, 77 means owner and group have rwx permission, 5 has r-x permissions.
- /tmp has the sticky bit so user's can't delete or rename each others file.

