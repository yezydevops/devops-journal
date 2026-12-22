# Day 3: Packages, pipes, text processing

- Date: 2026-12-22

## Key commands (from memory, no copying)
- apt: package management command for debian linux distros.
- redirection and pipes: > writes STDOUT to a file, 2> writes STDERR to a file, 2>&1 writes STDERR to where STDOUT goes, >> appends to the end of a file, | pipes a commands STDOUT to the next command.
- text tools: grep is used for pattern filtering, sed is used for text manipulation, awk can be used for both filtering and text manipulation. other commands used on text are sort, uniq, etc..
- find: find is used to find a file using flags/options to narrow down the search.

## In my own words
- > vs 2>&1, and why order matters: > first to establish where STROUT goes then 2>&1 to send STDERR to where STDOUT goes.
- Why sort comes before uniq -c: sort first so entries get sorted first then uniq -c to eliminate copies only listing 1 copy of each unique entry. unique -c also shows the number of occurences the line originally have.
- apt update vs apt upgrade: update - updates the list of packages thet can be installed. upgrade - upgrades all installed package to the latest version listed.
- apt vs snap in one sentence: apt offers shared libraries while snap is sandboxed.
