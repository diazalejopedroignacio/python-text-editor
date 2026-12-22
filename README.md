# 📝 Python Text Editor

**English** | [Español](README.es.md)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-Tkinter-blue)
![Tests](https://img.shields.io/badge/Tests-19%20passed-brightgreen)
![Version](https://img.shields.io/badge/Version-1.0-blue)

A desktop editor for UTF-8 plain text files, built with Python and Tkinter. It tracks unsaved changes, shows word and character counts as you type, and asks before you replace or close a modified document.

## Screenshots

### Editing a document

![Open document with word count, character count and cursor position](screenshots/editor.png)

### File menu

![File commands and their keyboard shortcuts](screenshots/file_menu.png)

### Edit menu

![Text selection and editing commands](screenshots/edit_menu.png)

### Unsaved changes

![Confirmation dialog with options to save, discard or cancel](screenshots/unsaved_changes.png)

## Features

- Create, open and save plain text documents. Use **Save As** to choose a different file.
- Undo and redo edits, cut, copy, paste and select all.
- See the current filename and an asterisk when there are unsaved changes.
- Track words, characters, line and column in the status bar.
- Keep the current text in the editor if a file cannot be opened or a save dialog is cancelled.

## Technologies

| Technology | Purpose |
| --- | --- |
| Python 3.10+ | Application logic and type hints |
| Tkinter · `ScrolledText` | Menus, keyboard events and a scrollable editing area |
| `pathlib` | File paths and UTF-8 text handling |
| `unittest` · `unittest.mock` | Automated tests and simulated dialogs |
| `tempfile` | Isolated test files |
| Git | Version control |

## Installation

Download or clone the repository and open a terminal in its root directory. You need Python 3.10 or later with Tkinter. All modules come from the standard library, so there is nothing to install with pip.

### Linux and macOS

On Ubuntu, install these packages first if Tkinter or virtual environment support is missing.

```bash
sudo apt install python3-tk python3-venv
```

Create and activate a virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Usage

```bash
python main.py
```

The interface is in Spanish. Start typing in the blank document or choose **Archivo → Abrir** to open a file. The first time you save a new document, the editor asks for a filename and location.

### Keyboard shortcuts

Use these shortcuts while the text area has focus.

| Action | Shortcut |
| --- | --- |
| New document | Ctrl + N |
| Open | Ctrl + O |
| Save | Ctrl + S |
| Save As | Ctrl + Shift + S |
| Exit | Ctrl + Q |
| Undo / Redo | Ctrl + Z / Ctrl + Y |
| Cut / Copy / Paste | Ctrl + X / Ctrl + C / Ctrl + V |
| Select all | Ctrl + A |

### Protecting unsaved work

Before starting a new document, opening another file or closing the window, the editor checks for unsaved changes.

- **Yes** saves the document first. If you cancel the save dialog or the write fails, the document stays open.
- **No** continues without saving.
- **Cancel** returns to the current document.

### Status bar

Words are separated by whitespace. The character count includes spaces and line breaks. Lines and columns start at 1. Wrapping a long line to fit the window does not increase the line number.

## Automated testing

```bash
python -m unittest discover -v
```

| Area | Tests |
| --- | ---: |
| Word count, character count and cursor position | 5 |
| Saving, cancellation and write errors | 4 |
| Opening files, cancellation and read errors | 4 |
| New documents and closing the editor | 4 |
| Window title and shortcut handling | 2 |
| **Total** | **19** |

The tests use temporary files and simulate widgets and dialogs. They run without opening a window. Check the layout and keyboard shortcuts manually on your desktop.

### Test results

```text
Ran 19 tests

OK
```

## Project structure

| Path | Description |
| --- | --- |
| `main.py` | Application entry point, editor class and text utilities |
| `test_editor.py` | Automated tests |
| `screenshots/` | Four screenshots shared by both guides |
| `.gitignore` | Files excluded from version control |
| `README.md` | English documentation |
| `README.es.md` | Spanish documentation |

## Privacy

The editor works offline and saves files to the location you choose. It does not send documents to external services or keep a list of recently opened files.

## Limitations

- The editor supports one UTF-8 plain text document at a time.
- There is no autosave or crash recovery. Save regularly to avoid losing work.
- Word and character counts scan the full document, which may slow down editing very large files.

## Learning objectives

- Organize a desktop application around a Python class and instance attributes.
- Reuse the same methods for menu commands and keyboard shortcuts.
- Track document changes and handle cancelled operations and file errors.
- Update the status bar with Tkinter events and scheduled callbacks.
- Test file operations in isolation with temporary directories and mocks.
