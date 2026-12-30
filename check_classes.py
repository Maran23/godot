#!/usr/bin/env python3
"""Lists the engine classes a project uses that a template leaves out: check_classes.py <template> <project>"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKIPPED_FOLDERS = {"addons", "android", "other"}
SUFFIXES = {".gd", ".tscn", ".tres", ".gdshader", ".godot"}


def load_parents():
    parents = {}
    for folder in ("doc/classes", "modules/*/doc_classes"):
        for path in ROOT.parent.glob(f"{folder}/*.xml"):
            name, parent = re.search(r'<class name="([^"]+)"(?: inherits="([^"]+)")?', path.read_text()).groups()
            parents[name] = parent
    return parents


def is_disabled(name, parents, disabled):
    while name:
        if name in disabled:
            return True
        name = parents.get(name)
    return False


def project_files(project):
    for path in project.rglob("*"):
        folders = path.relative_to(project).parts[:-1]
        hidden = any(folder.startswith(".") for folder in folders)
        if path.suffix in SUFFIXES and path.is_file() and not hidden and not SKIPPED_FOLDERS & set(folders):
            yield path


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    disabled = set(json.loads((ROOT / sys.argv[1] / "build.gdbuild").read_text())["disabled_classes"])
    project = Path(sys.argv[2]).resolve()
    parents = load_parents()
    missing = {name for name in parents if is_disabled(name, parents, disabled)}

    found = {}
    for path in project_files(project):
        for name in missing & set(re.findall(r"\w+", path.read_text(errors="ignore"))):
            found.setdefault(name, []).append(str(path.relative_to(project)))
    for name, files in sorted(found.items()):
        print(f"{name}: {' '.join(sorted(files))}")


main()
