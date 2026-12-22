# Harari data

Filled workbooks and recordings for the [Harari Dictionary](https://github.com/Obssah/dictionary).

> **This repository is public for now.** The owner will make it private later.
> Until then, anyone can copy what is added here, and it cannot be taken back. Tell contributors this before they agree.

## What is here

| Item | About |
|---|---|
| [start/](start/README.md) | **Begin here:** invitations and the first meeting |
| `harari-content.xlsx` | The workbook to fill in. Every Harari cell is still empty |
| [recordings/](recordings/README.md) | Voice recordings, as WAV files |
| [consent/](consent/README.md) | The consent form to translate, sign and keep |
| [credits.txt](credits.txt) | Names to thank in the app, only of people who want it |
| `check.py` | Checks the workbook and the recordings |

## Rules

1. **Only native speakers write the Harari.** No AI, no machine translation, no copying from websites.
2. **An empty cell is better than a guess.** Say why in `notes`.
3. **Consent first.** Nobody's words or voice go in before they have agreed in writing.
4. **Do not put signed forms, phone numbers or signing keys here.**

## How to work

1. Read [how to fill in the workbook](https://github.com/Obssah/dictionary/blob/main/content/templates/HOW-TO-FILL.md).
2. Start with the sheet **Latin spelling**, then **Alphabet**, then unit **U01** in **Words** and **Sentences**.
3. One person edits the workbook at a time. Two edited copies cannot be joined automatically.
4. Check your work, then commit:

```bash
pip install openpyxl==3.1.5
```

```bash
python3 check.py
```

The check downloads the tools from the main project the first time. GitHub runs it again on every push.
