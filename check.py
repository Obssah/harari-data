"""Check the workbook and the recordings: python3 check.py"""
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
MAIN = HERE / ".tools" / "dictionary"
WORKBOOK = HERE / "harari-content.xlsx"


def get_tools():
    """Download the tools of the main project, or update them. Offline, use the last copy."""
    if MAIN.exists():
        if subprocess.run(["git", "-C", MAIN, "pull", "-q", "--ff-only"]).returncode: print("Note: using the last copy of the tools.")
    else:
        subprocess.run(["git", "clone", "-q", "--depth", "1", "https://github.com/Obssah/dictionary", MAIN], check=True)
    sys.path.insert(0, str(MAIN / "content" / "tools"))


def is_private():
    """True, False, or None when we cannot tell."""
    if os.environ.get("REPOSITORY_IS_PRIVATE"): return os.environ["REPOSITORY_IS_PRIVATE"] == "true"
    try:
        with urllib.request.urlopen("https://api.github.com/repos/Obssah/harari-data", timeout=10) as answer:
            return json.load(answer)["private"]
    except urllib.error.HTTPError as error:
        return True if error.code == 404 else None  # GitHub hides private repositories
    except OSError:
        return None


def cells(path):
    book = openpyxl.load_workbook(path, read_only=True)
    return {(s.title, r, c): v for s in book for r, row in enumerate(s.iter_rows(values_only=True)) for c, v in enumerate(row) if v not in (None, "")}


def approved_ids(path):
    ids = set()
    for sheet in openpyxl.load_workbook(path, read_only=True):
        rows = sheet.iter_rows(values_only=True)
        head = list(next(rows, ()))
        if "id" in head and "harari_status" in head:
            ids |= {r[head.index("id")] for r in rows if r[head.index("harari_status")] == "approved"}
    return ids


def main():
    get_tools()
    import audio
    import validate

    problems, total, approved = validate.check(WORKBOOK)
    problems = [str(p) for p in problems]
    recordings = sorted(p for p in (HERE / "recordings").rglob("*") if p.is_file() and p.name != "README.md")
    ready = approved_ids(WORKBOOK)
    for path in recordings:
        problems += audio.check(path)
        if path.name.split("_")[0] not in ready: problems.append(f"{path.name}: its row is not approved yet")

    private = is_private()
    if private is None: print("Note: could not see whether this repository is private.")
    if private is False:
        print("Warning: this repository is PUBLIC. Make it private before adding Harari.")
        if recordings or cells(WORKBOOK) != cells(MAIN / "content" / "templates" / "harari-content-template.xlsx"):
            problems.insert(0, "Harari data is in a PUBLIC repository. If you have not pushed yet, do not push. Otherwise make it private now.")

    print("\n".join(problems + [f"{total} rows, {approved} approved, {len(recordings)} recordings, {len(problems)} problems"]))
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
