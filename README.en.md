# VO-配置查询 — VO Configuration Lookup

[简体中文](README.md) | [English](README.en.md)

An offline vehicle configuration code lookup APP for 64-bit Windows. Switch between Simplified Chinese and English inside the app. No Python installation or sign-in is required for the packaged EXE.

## Download and use

[Download the Windows desktop ZIP](https://github.com/Ayens0/bmw-mini-code-reader/raw/refs/heads/main/VO-CodeLookup-Windows-x64.zip)

1. Download and extract the ZIP.
2. Run `VO-配置查询.exe` (Chinese by default) or `VO-配置查询_English.exe` (English by default).
3. Select **简体中文 / English** at the bottom to change language.
4. Search a three-character code, a full VO code or description keywords. All distinct interpretations of a matching code are listed directly. Select entries to read the full text or copy them.
5. The **GitHub project** button opens this repository. Only clicking that button opens the browser; lookup itself works entirely offline.

This is a Windows desktop app and does not run directly on phones. Both executables support both languages and can be shared independently.

## Features and data

- One unified library without brand filters: 3,736 distinct codes and 6,388 Chinese descriptions.
- Multiple interpretations retained. `S205A` and `205` both resolve to code `205`.
- Chinese and English UI and descriptions; the current search is preserved when switching.
- Pagination, full-description preview, multi-select copying, Ctrl+F and Esc shortcuts.
- Every entry displays **Reference**. This display label does not imply manufacturer certification or manual verification of every entry.

Data was collected from public English code lists, translated and checked; translation discrepancies may remain. Existing English source wording is preferred; 63 supplemental descriptions were machine translated. Internal data retains provenance and translation records. Interpretations may relate to different models or years and should be checked against original references.

## Windows security prompts

These executables are **not digitally signed**. After an Internet download, Microsoft Defender SmartScreen may show “Windows protected your PC” or an unrecognized-app warning. Windows 11 Smart App Control or managed-device policies may block execution. GitHub hosting, a ZIP archive and checksum files do not guarantee that these prompts disappear.

Verify the repository URL and the hashes in `SHA256.txt`. A checksum verifies file integrity; it is not a digital signature or security certification. Disabling Windows protection is not recommended. The app does not request administrator privileges, connect to vehicles or modify vehicle configuration.

[Microsoft: SmartScreen and application reputation](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation)

## Source and build

`app.py` contains the UI and search logic; `library.json` contains bilingual data. Install Python 3 and the dependencies in `requirements-build.txt`, then run `python build.py` on Windows. Output is written to `dist/`.

`python app.py --self-test` checks the data and search logic. `python app.py --ui-self-test` checks the title, Reference labels, language switching and query preservation. Use `python app.py --english` to start the source version in English.

## Disclaimer

This project provides lookup and reading services only. The author accepts no liability for equipment damage, data loss, warranty impairment or other losses arising from use of the project. BMW and MINI are trademarks of their respective owners. This project is not affiliated with BMW AG.
