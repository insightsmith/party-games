#!/usr/bin/env python3
"""Puts the shared sound block (xmas-sound.html) into each game page, right after <body>.
Run from anywhere: python3 tools/sound/inject.py. Running it again replaces the old block."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
BLOCK = open(os.path.join(HERE, 'xmas-sound.html'), encoding='utf-8').read().strip()
PAGES = ['trivia/index.html', 'forehead/index.html', 'emoji/index.html', 'bingo/index.html', 'tools/mystery/engine.html']
for p in PAGES:
    path = os.path.join(ROOT, p)
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'\n?<!--xa-start.*?<!--xa-end-->', '', s, flags=re.S)
    m = re.search(r'<body[^>]*>', s)
    s = s[:m.end()] + '\n' + BLOCK + s[m.end():]
    open(path, 'w', encoding='utf-8').write(s)
    print('sound added to', p)
