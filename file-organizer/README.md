# File Organizer

## What it does
Moves files into Images, Documents, Videos, Audio, Archives, Code or Others folders.

## Requirements
Python 3

## How to run
`python3 file_organizer.py <folder>`

## Example output
```
Moved c.mp3 -> Audio/
Moved e.py -> Code/
Moved d.xyz -> Others/
Moved a.jpg -> Images/
Moved b.pdf -> Documents/
Done. 5 file(s) moved.
```

## How it works
It reads each file extension, finds its category and moves the file with shutil. Existing files are skipped.

## What I learned
Dictionaries, functions, pathlib and shutil.
