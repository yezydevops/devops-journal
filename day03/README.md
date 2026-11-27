# Day 03: Packages, Pipes, Text Processing

**Date:** 2026-11-26

## Goal of the day
Learn apt as the package manager, a hands on experience on text processing and chaining text tools on a pipeline.

## What I did
- [x] Block 1: apt, dpkg, repos, GPG, apt vs snap
- [x] Block 2: redirection, pipes, text tools
- [x] Block 3: nginx lab
- [x] Proof tasks
- [x] Stretch: Bandit 11-20 (reached level: 14)

## Commands I learned today
| Command | What it does | Example I ran |
|---|---|---|
|dpkg -S | which package owns a file | `dpkg -S /usr/sbin/nginx` |
|find -size +10M -mtime -7 | big files changed in the last 7 days | in ~/sandbox |
|awk -F: '$7 == "/bin/bash"' | filter by field | on /etc/passwd |
|awk '$3 == "install"' | recent installs | on /var/log/dpkg.log |
|apt purge + autoremove --purge | full cleanup of a package | 

## Lab results
- Requests generated: 500
- Top 5 IPs: 125 127.0.0.2
    122 127.0.0.5
    121 127.0.0.3
    120 127.0.0.1
    112 127.0.0.4
- Status code counts:  542 404
     58 200
- Top 404 paths:  68 /old-page
     67 /missing
     66 /nope
     64 /favicon.ico
     61 /login.php
- Requests per minute (summary):  132 27/Nov/2026:09:32
    282 27/Nov/2026:09:33
    186 27/Nov/2026:09:34
- Total bytes served: 123474
- Link to script: `day03/log-analysis.sh` `day03/gen-traffic.sh'

## Proof tasks
- [x] 5 answers saved as single pipelines in log-analysis.sh
- [x] find: files > 10 MB modified in last 7 days, listed then deleted safely (command used: `find ~/sandbox -type f -size +10M -mtime -7 -delete`)
- [x] Explanation of `>` vs `2>&1` ('>' appends to a file while '2>&1' sends stderr to where stdout goes):

> 

## What went wrong (errors and how I fixed them)
| Error message | Cause | Fix |
|---|---|---|
|awk: not enough arguments to satisfy format string | missing comma in printf "%s" "Hello" |printf "%s", "Hello" |
|rm: missing operand | touch ... | xargs rm; touch prints nothing | pipe from find or printf |
|rm: cannot remove 'a' | xargs split a b.txt on whitespace | -print0 | xargs -0 |
|$7 == /bin/bash printed nothing | unquoted, so awk read it as a regex plus a variable | $7 == "/bin/bash" |
|find -size -1M deleted nothing | sizes round up, so it matches only empty files | -size -1024k or bytes with c | 

## Expectation check
- [x] I can install, inspect and remove packages with apt
- [x] I can turn raw logs into answers with pipelines
- [x] I am comfortable with redirection and pipes

## Tomorrow's plan
-bash scripting

