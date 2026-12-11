# Day 08: Storage and Filesystems

- **Date:** 2026-12-11
- **Environment:** (Oracle VM, Ubuntu 24.04.5 LTS, disk sizes: 25G & 5G)
- **Confidence (1-5):** start __ → end __

## Goal
Add, mount and rescue storage, and diagnose a full disk.

## Learn
**New concepts (in my own words)**
- Block device / partition / filesystem: Block device is anything the kernel see as storege (can be virtual or hardware), a partition is a chunk of a block device that works like an actual separate device, a filesystem is how contents of a storage is organized. 
- Inode: Contains a files metadata.
- Mount and fstab: mount is like attaching a partition/storage to a directory. File located inside the mounting directory are saved on the mounted storage. fstab contains the list of devices that survices a reboot.
- Swap: swap is a part of disk/storage that acts as RAM if RAM is fully utilized or not enough.

**Commands I ran and what they showed**
| Command | What I learned |
|---|---|
| `lsblk -f` | it show the list of block devices with its UUID, mountpoints, capacity and others.|
| `blkid` | shows information about the block devices including but not limited to the it's UUID and filesystem type|
| `df -h` / `df -i` | df is disk free, -h shows output in human readable form and -i shows inode utilization for each block listed.|
| `du -sh | shows disk usage|

## Lab
- [x] Attached second virtual disk (device name: `/dev/sdb`)
- [x] Partitioned with `parted`
- [x] Mounted at `/data`
- [x] Added fstab entry (UUID: `46614690-920a-42b8-95ee-8ac8a7828cd6`)
- [x] `mount -a` ran with no errors
- [x] Rebooted and `/data` was still mounted

## Break it
**Scenario A: disk full (space)**
- How I filled it: used fallocate -l
- How I found the culprit (commands, in order): df -h to check which disk is full then du -h  /fulldisk | sort


## Proof checklist
- [x] Mount survives a reboot
- [ ] I can explain every fstab field without notes
- [x] Diagnosed full disk in under 5 minutes
- [x] Diagnosed inode exhaustion in under 5 minutes

## Interview-style takeaway
*If asked "a server says No space left on device, what do you do?", my answer:* 

> I'll check which device is full using the df command and know which files makes the device full with du and sort.




