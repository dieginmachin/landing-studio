"""Build every Hub de Contenido funnel page.

Funnel order: opt-in -> workshop ($47 USD, every 2 weeks, includes the Hub) -> upsell (6-week program, $5,497 MXN) -> thank-you.
Each page links to the next one. The URLs below are the public demos; swap them for the
ClickFunnels URLs at launch and rebuild.

  src/optin.html     -> pages/optin.html
  src/workshop.html  -> pages/workshop.html (relative img/) + pages/workshop.inline.html (images inlined)
  src/index.html     -> pages/index.html (relative img/)    + pages/inline.html (images inlined)   [the upsell]
  src/thankyou.html  -> pages/thankyou.html
"""
import base64, json, pathlib, re, shutil

OPTIN_URL    = 'https://dieginmachin.github.io/landing-studio/demos/hub/optin.html'
WORKSHOP_URL = 'https://dieginmachin.github.io/landing-studio/demos/hub/workshop.html'
UPSELL_URL   = 'https://dieginmachin.github.io/landing-studio/demos/hub/upsell.html'
THANKS_URL   = 'https://dieginmachin.github.io/landing-studio/demos/hub/thankyou.html'

H = pathlib.Path(__file__).parent
icon = (pathlib.Path.home() / 'HubContenido/public/icon.svg').read_text().strip()
out = H / 'pages'; out.mkdir(exist_ok=True)
shutil.copytree(H / 'src/img', out / 'img', dirs_exist_ok=True)

def fill(name):
    return ((H / 'src' / name).read_text()
            .replace('%%ICON%%', icon)
            .replace('%%WORKSHOP_URL%%', WORKSHOP_URL)
            .replace('%%UPSELL_URL%%', UPSELL_URL)
            .replace('%%SALES_URL%%', UPSELL_URL)
            .replace('%%THANKS_URL%%', THANKS_URL))

def b64(m):
    return 'data:image/jpeg;base64,' + base64.b64encode((H / 'src' / m.group(1)).read_bytes()).decode()

def inline(s):
    return re.sub(r"(?<=['\"])(img/[\w.-]+\.jpg)(?=['\"])", b64, s)

# upsell: the 6-week program page
src = fill('index.html')
(out / 'index.html').write_text(src)
inl = inline(src)
table = {p.name: 'data:image/jpeg;base64,' + base64.b64encode(p.read_bytes()).decode()
         for p in (H / 'src/img').glob('*-*.jpg') if not p.name.startswith('lamina')}
inl = inl.replace("im.src='img/'+th+'-'+k+'.jpg'", "im.src=IMG[th+'-'+k+'.jpg']").replace(
    '<script>\n(function(){', '<script>\nvar IMG=' + json.dumps(table) + ';\n(function(){', 1)
(out / 'inline.html').write_text(inl)
print('upsell  ', len(src) // 1024, 'KB /', len(inl) // 1024, 'KB inline')

# opt-in: its success button goes to the workshop
opt = fill('optin.html').replace(THANKS_URL, WORKSHOP_URL)
(out / 'optin.html').write_text(opt)
print('optin   ', len(opt) // 1024, 'KB')

# workshop ($47 USD): CTA and "Ver las 6 semanas" go to the upsell
ws = fill('workshop.html')
(out / 'workshop.html').write_text(ws)
(out / 'workshop.inline.html').write_text(inline(ws))
print('workshop', len(ws) // 1024, 'KB')

# thank-you
ty = fill('thankyou.html')
(out / 'thankyou.html').write_text(ty)
print('thankyou', len(ty) // 1024, 'KB')
