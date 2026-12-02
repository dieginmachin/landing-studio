#!/usr/bin/env python3
"""Build a landing page into two files.

  python3 -I build_inline.py src/index.html --icon icon.svg --out pages

- pages/<name>.html        %%ICON%% replaced, images stay as relative img/ paths (copied next to it), for hosting/CDN.
- pages/<name>.inline.html  same, with every quoted 'img/...' literal turned into a base64 data URI:
                            one self-contained file for an artifact preview or a Slack/email handoff.

Images are looked up relative to the source file. Only quoted literals are inlined ('img/x.jpg', "img/x.png"),
so keep image paths literal in JS too.
"""
import argparse
import base64
import mimetypes
import pathlib
import re
import shutil
import sys

ap = argparse.ArgumentParser()
ap.add_argument('src', help='source html (uses %%ICON%% and img/ paths)')
ap.add_argument('--icon', help='svg file to inline at %%ICON%%')
ap.add_argument('--out', default='pages', help='output folder (default: pages)')
ap.add_argument('--name', help='output base name (default: source name)')
a = ap.parse_args()

src = pathlib.Path(a.src).resolve()
html = src.read_text(encoding='utf-8')
if '%%ICON%%' in html:
    if not a.icon:
        sys.exit('the page uses %%ICON%%: pass --icon <file.svg>')
    html = html.replace('%%ICON%%', pathlib.Path(a.icon).read_text(encoding='utf-8').strip())

out = pathlib.Path(a.out).resolve()
out.mkdir(parents=True, exist_ok=True)
name = a.name or src.stem
(out / f'{name}.html').write_text(html, encoding='utf-8')

pat = re.compile(r"""(?<=['"])(img/[\w./-]+\.(?:jpe?g|png|webp|gif|svg|avif))(?=['"])""")
refs = sorted(set(pat.findall(html)))
missing = []
for r in refs:
    p = src.parent / r
    if p.exists():
        dest = out / r
        dest.parent.mkdir(parents=True, exist_ok=True)
        if p.resolve() != dest.resolve():
            shutil.copy2(p, dest)
    else:
        missing.append(r)


def data_uri(m):
    p = src.parent / m.group(1)
    if not p.exists():
        return m.group(1)
    mime = mimetypes.guess_type(p.name)[0] or 'application/octet-stream'
    return f'data:{mime};base64,' + base64.b64encode(p.read_bytes()).decode()


inline = pat.sub(data_uri, html)
(out / f'{name}.inline.html').write_text(inline, encoding='utf-8')
kb = lambda s: len(s.encode('utf-8')) // 1024
print(f'{out / (name + ".html")} ({kb(html)} KB, {len(refs)} images copied)')
print(f'{out / (name + ".inline.html")} ({kb(inline)} KB)')
if missing:
    print('missing images:', ', '.join(missing), file=sys.stderr)
if kb(inline) > 15 * 1024:
    print('warning: inline file is over 15 MB; artifacts cap at 16 MB', file=sys.stderr)
