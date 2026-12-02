"""Build every page of a funnel. Template: copy next to your src/ folder and edit the URLs and PAGES.

Funnel order: opt-in -> workshop -> upsell -> thank-you. Each page links to the next one through placeholders.
Keep every URL here, in one place; swap the previews for the ClickFunnels URLs at launch and rebuild.

  python3 -I build.py
"""
import base64
import mimetypes
import pathlib
import re
import shutil

OPTIN_URL    = '#'   # e.g. a private artifact preview, later the CF URL
WORKSHOP_URL = '#'
UPSELL_URL   = '#'
THANKS_URL   = '#'
ICON_SVG     = 'icon.svg'   # the product's icon

# source file -> (output name, also write an images-inlined copy?, extra replacements)
PAGES = {
    'optin.html':    ('optin',    False, {}),
    'workshop.html': ('workshop', True,  {}),
    'upsell.html':   ('upsell',   True,  {}),
    'thankyou.html': ('thankyou', False, {}),
}

H = pathlib.Path(__file__).parent
SRC, OUT = H / 'src', H / 'pages'
OUT.mkdir(exist_ok=True)
if (SRC / 'img').exists():
    shutil.copytree(SRC / 'img', OUT / 'img', dirs_exist_ok=True)
icon = (H / ICON_SVG).read_text().strip() if (H / ICON_SVG).exists() else ''


def fill(name, extra):
    s = (SRC / name).read_text()
    for k, v in {'%%ICON%%': icon, '%%WORKSHOP_URL%%': WORKSHOP_URL, '%%UPSELL_URL%%': UPSELL_URL,
                 '%%SALES_URL%%': UPSELL_URL, '%%THANKS_URL%%': THANKS_URL, '%%OPTIN_URL%%': OPTIN_URL, **extra}.items():
        s = s.replace(k, v)
    left = sorted(set(re.findall(r'%%[A-Z_]+%%', s)) - {'%%SUBMIT%%', '%%CHECKOUT%%'})
    if left:
        print(f'  {name}: unreplaced {", ".join(left)}')
    return s


IMG = re.compile(r"""(?<=['"])(img/[\w./-]+\.(?:jpe?g|png|webp|gif|svg))(?=['"])""")


def inline(s):
    def uri(m):
        p = SRC / m.group(1)
        if not p.exists():
            return m.group(1)
        return f'data:{mimetypes.guess_type(p.name)[0]};base64,' + base64.b64encode(p.read_bytes()).decode()
    return IMG.sub(uri, s)


for src, (out, with_inline, extra) in PAGES.items():
    if not (SRC / src).exists():
        print(f'skip {src} (missing)')
        continue
    s = fill(src, extra)
    (OUT / f'{out}.html').write_text(s)
    msg = f'{out:9} {len(s) // 1024} KB'
    if with_inline:
        i = inline(s)
        (OUT / f'{out}.inline.html').write_text(i)
        msg += f' / {len(i) // 1024} KB inline'
    print(msg)
