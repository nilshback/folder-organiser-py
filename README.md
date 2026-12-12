# Folder Organiser

Folder Organiser is a Python command-line tool that moves files into subfolders based on their extensions. It checks only the top level of the folder you choose and prints which files it moves or skips.

## Usage

You need Python 3.6 or newer. The tool uses only the Python standard library.

From the project root, run

```bash
python3 scripts/main.py
```

At the prompt, enter the path to an existing folder. For example, enter `./sample` for a folder named `sample` in your current working directory. On macOS and Linux, you can also enter an absolute path such as `/Users/alex/Downloads`.

**Files move immediately.** If a destination file already has the same name, the organiser may overwrite it. Try the tool on a folder of copies first.

## Supported file types

| Destination | Extensions |
| --- | --- |
| `images/` | `.png`, `.svg`, `.jpg` |
| `scripts/` | `.py`, `.js`, `.java`, `.rs` |

The organiser creates each destination folder as needed and reuses it on later runs. It ignores case when matching extensions, so `photo.JPG` goes into `images/`. Files with other extensions stay in place.

## Example

Running the organiser on a folder containing `photo.JPG`, `app.py`, and `notes.txt` produces this layout.

```text
sample/
├── images/
│   └── photo.JPG
├── scripts/
│   └── app.py
└── notes.txt
```

## Add a file type

Edit the `exts` dictionary in [scripts/exts.py](scripts/exts.py). Each key is a lowercase extension including the leading dot. Its value is the destination folder name.

For example, add this entry at the start of the dictionary to sort PDFs into `documents/`.

```python
".pdf": "documents",
```
