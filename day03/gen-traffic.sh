#!/usr/bin/env bash
paths=(/ /index.html /about /contact /missing /nope /admin /login.php /old-page /favicon.ico)
for i in $(seq 1 600); do
  p=${paths[RANDOM % ${#paths[@]}]}
  ip=127.0.0.$((RANDOM % 5 + 1))
  curl -s -o /dev/null --interface "$ip" "http://localhost$p"
  sleep 0.2
done
echo "done"
