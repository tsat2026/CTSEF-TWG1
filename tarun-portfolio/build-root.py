#!/usr/bin/env python3
"""Regenerate the site root from think-2 so localhost:8787 shows the same page.

    python build-root.py

think-2/index.html is the single source of truth. This copies it to index.html
and rewrites the relative asset paths, since the root sits one level up.
"""
import pathlib, re, sys

src = pathlib.Path(__file__).parent / 'think-2' / 'index.html'
dst = pathlib.Path(__file__).parent / 'index.html'
if not src.exists():
    sys.exit(f'missing {src}')

t = src.read_text(encoding='utf-8')
t = t.replace('src="../assets/', 'src="assets/')
t = t.replace('href="../assets/', 'href="assets/')
t = t.replace('../media/walkthrough', 'media/walkthrough')
t = t.replace('src="../video/', 'src="video/')
t = t.replace('href="../proposal/', 'href="proposal/')
t = t.replace('<title>Tarun Sathya — Research Portfolio (THINK 2)</title>',
              '<title>Tarun Sathya — Research Portfolio</title>')
t = t.replace('<head>', '<head>\n<!-- GENERATED from think-2/index.html by build-root.py — do not edit directly -->', 1)
dst.write_text(t, encoding='utf-8')
print(f'wrote {dst} ({len(t)} bytes) from {src.name}')
