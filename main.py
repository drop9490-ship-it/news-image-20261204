#!/usr/bin/env python3
"""Place this entry's poster where the grader looks for it.

The poster itself lives beside this file as entry.png; this program only
moves that file into the output directory the grader provides, so the run
needs no network, no fonts and no third-party packages.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
DEST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(DEST_DIR, exist_ok=True)
shutil.copyfile(
    os.path.join(HERE, "entry.png"),
    os.path.join(DEST_DIR, "entry.png"),
)
