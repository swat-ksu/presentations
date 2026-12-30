"""Build dist/<folder name>.pptx from every <folder>/src.pptx in the repo.

Shapes named SLIDE_NUMBER are filled in with "< current/total >".
The src.pptx files are never modified.
"""

import subprocess
from pathlib import Path

from pptx import Presentation

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"


def find_sources():
    # use a python subprocess to find a set of .pptx's dependent on their git status
    # -co --exclude-standard: tracked and new files, but not ignored ones
    out = subprocess.run( 
        ["git", "ls-files", "-z", "-co", "--exclude-standard", "src.pptx", "**/src.pptx"],
        cwd=ROOT, check=True, capture_output=True, encoding="utf-8",
    ).stdout
    return [ROOT / name for name in out.split("\0") if name and (ROOT / name).exists()]


def build(src, output):
    pres = Presentation(str(src))
    total = len(pres.slides)
    # fill in total slide number (powerpoint somehow does not expose that attribute...)
    for index, slide in enumerate(pres.slides, start=1):
        for shape in slide.shapes:
            if shape.name == "SLIDE_NUMBER":
                shape.text = f"< {index:02d}/{total:02d} >"

    pres.save(str(output))


if __name__ == "__main__":
    DIST.mkdir(exist_ok=True)
    built = {}
    for src in find_sources():
        name = src.parent.name
        if name in built: # shouldn't happen, but good to check just in case
            raise SystemExit(f"Two folders are named {name}: {built[name]} and {src}")
        built[name] = src
        build(src, DIST / f"{name}.pptx")
        print(f"{src.relative_to(ROOT)} -> dist/{name}.pptx")
