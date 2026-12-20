# Day 02: Processes, systemd, logging

- **Date:** 2026-12-20

## Key commands
| Command | What it does |
|---|---|
| `ps aux` / `ps -o user,pid,cmd -p PID` | `ps aux` in general shows a snapshot of all running processes.|
| `kill PID` / `kill -9 PID` | `kill PID` is graceful termination while `kill -9 PID` is "kill the process immediately(works like force stop/terminate).|
| `systemctl start / stop / status` | `start`- starts the service now;doesn't affect boot, `stop` - stops the service, `status` - shows the status of the service including but not limited to it's description and it's PID|
| `systemctl enable` | enables the service to start on boot/reboot|
| `systemctl daemon-reload` | reloads unit files|
| `journalctl -u NAME -f --since "..."` | shows journal entry of a particular unit since the provided timeframe.|

## Proof
- [x] After a VM reboot, `curl localhost:8000` works
- [x] `ps -o user` shows `appuser`, not root
- [x] Found the crash reason with one journalctl command (command: `...`)
- [x] Can explain `enable` vs `start`

## In my own words
- `enable` vs `start`: `enable` start the service on every boot/reboot while `start` starts the service but doesn't survive a boot.
- SIGTERM vs SIGKILL: SIGTERM is graceful termination while SIGKILL is force kill
- Why `Restart=on-failure` restarted after `kill -9` but not after plain kill: systemd treats SIGKILL as an unclean death, so on-failure restarts it. It treats SIGTERM as a deliberate stop, so it doesn't restart.
- What `StartLimitBurst` does and why my 20 s crash needed `StartLimitIntervalSec=120`: StartLimitBurst is the maximum number of starts allowed within StartLimitIntervalSec, and systemd refuses more after that. 
- Why the service runs as `appuser` and the code is owned by root: appuser(least privilege/644 permission) can read and run the code but can't modify it, and it can't touch anything else on the system.

## Next steps
- [x] Copy `app.py` and `hello-app.service` into this folder (no secrets)
- [x] Commit and push
- [x] Review open P1 gaps first; P2/P3 gaps only when they block something
