# Log Analyzer

## What it does
Counts INFO, WARNING and ERROR lines and shows the most repeated errors.

## Requirements
Python 3

## How to run
`python3 log_analyzer.py sample/app.log`

## Example output
```
--- Log Summary ---
INFO: 2
ERROR: 3
WARNING: 1
--- Top 3 errors ---
2x Disk full
1x Connection timeout
```

## How it works
It splits each line, counts the log level and uses Counter to rank error messages.

## What I learned
File handling, try/except and Counter.
