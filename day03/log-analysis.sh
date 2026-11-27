#!/usr/bin/env bash
set -euo pipefail
LOG="${1:-/var/log/nginx/access.log}"

echo "== Top 5 IPs ==";             awk '{print $1}' "$LOG" | sort | uniq -c | sort -rn | head -5
echo "== Requests per status ==";   awk '{print $9}' "$LOG" | sort | uniq -c | sort -rn
echo "== Top 5 paths with 404 =="; awk '$9 == 404 {print $7}' "$LOG" | sort | uniq -c | sort -rn | head -5
echo "== Requests per minute ==";   awk '{print substr($4, 2, 17)}' "$LOG" | sort | uniq -c
echo "== Total bytes ==";          awk '{sum += $10} END {print sum}' "$LOG"
