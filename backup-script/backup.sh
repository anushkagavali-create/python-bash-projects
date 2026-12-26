#!/bin/bash
# Usage: ./backup.sh <source_folder> [backup_folder]
set -e
SRC=${1:?Usage: $0 <source_folder> [backup_folder]}
DEST=${2:-$HOME/backups}
STAMP=$(date +%Y-%m-%d_%H-%M-%S)
FILE="$DEST/backup_$STAMP.tar.gz"
if [ ! -d "$SRC" ]; then
    echo "Error: $SRC is not a folder"
    exit 1
fi
mkdir -p "$DEST"
case "$(realpath "$DEST")/" in "$(realpath "$SRC")"/*) echo "Error: backup folder is inside source"; exit 1 ;; esac
tar -czf "$FILE" -C "$(dirname "$SRC")" "$(basename "$SRC")"
echo "Backup created: $FILE"
# delete backups older than 7 days
find "$DEST" -name "backup_*.tar.gz" -mtime +7 -delete
echo "Old backups cleaned."
