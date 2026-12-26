# Disk Space Checker

## What it does
Warns when a disk is almost full.

## Requirements
Bash

## How to run
`bash disk_check.sh 50`

The number is the warning limit. Default is 80.

## Example output
```
OK: /mnt/ios is 42% full
OK: / is 42% full
```

## How it works
It reads `df -P` line by line, removes the % sign and compares usage with the limit.

## What I learned
Variables, arguments, loops, conditions and pipes.
