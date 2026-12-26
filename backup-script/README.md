# Backup Script

## What it does
Creates a timestamped .tar.gz backup of a folder and deletes backups older than 7 days.

## Requirements
Bash, tar, find

## How to run
`bash backup.sh <source_folder> [backup_folder]`

Backups go to `~/backups` by default.

## Example output
```
Backup created: /root/backups/backup_2026-12-26_12-48-44.tar.gz
Old backups cleaned.
```

## How it works
It checks the source folder, compresses it with tar and removes old backups with find.

## What I learned
Arguments, default values, set -e, tar and find.
