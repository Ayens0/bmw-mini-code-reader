# VO-配置查询 — VO Configuration Lookup

[简体中文](README.md) | [English](README.en.md)

An offline vehicle configuration code lookup APP for 64-bit Windows. Switch between Simplified Chinese and English inside the app. No Python installation or sign-in is required for the packaged EXE.

## Download and use

1. Download and extract the ZIP.
2. Run `VO-配置查询.exe` (Chinese by default) or `VO-配置查询_English.exe` (English by default).
3. Select **简体中文 / English** at the bottom to change language.
4. Search a three-character code, a full VO code or description keywords. All distinct interpretations of a matching code are listed directly. Select entries to read the full text or copy them.
5. The **GitHub project** button opens this repository. Only clicking that button opens the browser; lookup itself works entirely offline.

This is a Windows desktop app and does not run directly on phones. The two executables differ only in their default language; either one can switch languages.

## Features and data

- One unified library without brand filters: 3,736 distinct codes and 6,388 Chinese descriptions.
- Multiple interpretations retained. `S205A` and `205` both resolve to code `205`.
- Chinese and English UI and descriptions; the current search is preserved when switching.
- Pagination, full-description preview, multi-select copying, Ctrl+F and Esc shortcuts.
- The information provided for entries does not imply that every entry has been certified by the manufacturer or manually verified.

Data was collected from public English code lists, translated and checked; translation discrepancies may remain. Existing English source wording is preferred; 63 supplemental descriptions were machine translated. Internal data retains provenance and translation records. Interpretations may relate to different models or years and should be checked against original references.

## Windows security prompts

These executables are **not digitally signed**. After an Internet download, Microsoft Defender SmartScreen may show “Windows protected your PC” or an unrecognized-app warning. Windows 11 Smart App Control or managed-device policies may also block execution.

## Source and build

`app.py` contains the UI and search logic; `library.json` contains bilingual data. Install Python 3 and the dependencies in `requirements-build.txt`, then run `python build.py` on Windows. Output is written to `dist/`.

`python app.py --self-test` checks the data and search logic. `python app.py --ui-self-test` checks the title, Reference labels, language switching and query preservation. Use `python app.py --english` to start the source version in English.

## Disclaimer

This project provides lookup and reading services only. The author accepts no liability for equipment damage, data loss, warranty impairment or other losses arising from use of the project. BMW and MINI are trademarks of their respective owners. This project is not affiliated with BMW AG.
