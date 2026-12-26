#!/bin/bash
# Usage: ./disk_check.sh [threshold_percent]
THRESHOLD=${1:-80}
df -P | tail -n +2 | while read -r fs size used avail pcent mount; do
    usage=${pcent%\%}
    if [ "$usage" -ge "$THRESHOLD" ]; then
        echo "WARNING: $mount is ${usage}% full"
    else
        echo "OK: $mount is ${usage}% full"
    fi
done
