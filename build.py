#!/usr/bin/env python3
"""Gera os SVGs do perfil. Uso: python3 build.py"""
import json, math, os, re, sys, subprocess, urllib.request
from xml.sax.saxutils import escape

FONT = "font-family:'Segoe UI',Inter,Ubuntu,Helvetica,Arial,sans-serif"
MONO = "font-family:'JetBrains Mono','Fira Code',Consolas,'DejaVu Sans Mono',monospace"
W = 900

def save(name, h, css, body):
    open(f'assets/{name}.svg', 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}">'
        f'<style>text{{{FONT}}}.m{{{MONO}}}{css}</style>'
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22d3ee"/>'
        f'<stop offset=".5" stop-color="#818cf8"/><stop offset="1" stop-color="#e879f9"/></linearGradient>'
        f'<filter id="blur" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="60"/></filter>'
        f'<clipPath id="card"><rect width="{W}" height="{h}" rx="18"/></clipPath></defs>'
        f'<g clip-path="url(#card)"><rect width="{W}" height="{h}" fill="#080a12"/>{body}</g></svg>')

def t(x, y, s, size, fill='#e6edf3', weight=400, extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{escape(s)}</text>'

def box(x, y, w, h, fill, r=8, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'

# ---------- esteira de tecnologias ----------
def icon(slug):
    for ver in ('latest', '11', '9'):
        try:
            s = urllib.request.urlopen(f'https://cdn.jsdelivr.net/npm/simple-icons@{ver}/icons/{slug}.svg', timeout=30).read().decode()
            return re.search(r' d="([^"]+)"', s).group(1)
        except OSError:
            pass
    raise SystemExit(f'icone nao encontrado: {slug}')

ROWS = [
 [('React Native','react','#61DAFB'),('Expo','expo','#f8fafc'),('Expo Router','expo','#a5b4fc'),('Flutter','flutter','#54c5f8'),('Swift','swift','#fb7155'),('Kotlin','kotlin','#a78bfa')],
 [('TypeScript','typescript','#60a5fa'),('Java','openjdk','#fb923c'),('Spring Boot','springboot','#86efac'),('Python','python','#facc15'),('FastAPI','fastapi','#2dd4bf')],
 [('PostgreSQL','postgresql','#93c5fd'),('MySQL','mysql','#7dd3fc'),('Firebase','firebase','#FFCA28'),('RevenueCat','revenuecat','#f87171'),],
]

def stack():
    css, b = '', t(36, 46, 'STACK', 14, '#94a3b8', 700, 'letter-spacing="6"')
    for r, row in enumerate(ROWS):
        items, x = '', 0
        widths = [62 + len(n) * 10 for n, _, _ in row]
        span = sum(widths) + 14 * len(row)
        reps = math.ceil(W / span) + 1
        for n, slug, c in row * reps:
            w = 62 + len(n) * 10
            items += box(x, 0, w, 46, '#121729', 23, f'stroke="{c}" stroke-opacity=".45"')
            mark = (f'<path transform="translate({x+18} 12) scale(.92)" fill="{c}" d="{icon(slug)}"/>' if slug
                    else f'<circle cx="{x+29}" cy="23" r="8" fill="none" stroke="{c}" stroke-width="4"/>')
            items += mark + t(x+50, 29, n, 16, '#e6edf3', 600)
            x += w + 14
        a, z = (0, -span) if r % 2 == 0 else (-span, 0)
        css += f'.r{r}{{animation:m{r} {span/32:.0f}s linear infinite}}@keyframes m{r}{{from{{transform:translateX({a}px)}}to{{transform:translateX({z}px)}}}}'
        b += f'<g transform="translate(0 {70+r*62})"><g class="r{r}">{items}</g></g>'
    b += ('<linearGradient id="l"><stop stop-color="#080a12"/><stop offset="1" stop-color="#080a12" stop-opacity="0"/></linearGradient>'
          '<rect y="60" width="90" height="200" fill="url(#l)"/><rect y="60" width="90" height="200" fill="url(#l)" transform="translate(900 0) scale(-1 1)"/>')
    save('stack', 264, css, b)

# ---------- apresentacao ----------
def about():
    body = '<circle cx="760" cy="0" r="150" fill="#7c3aed" opacity=".28" filter="url(#blur)"/>'
    body += t(36, 58, 'From idea to production.', 36, '#fff', 800, 'letter-spacing="-.5"')
    body += t(36, 90, 'Mobile apps, back-end services and AI, built end to end.', 17, '#94a3b8')
    cards = [('MOBILE', '#22d3ee', ['React Native · Expo · Flutter', 'TypeScript · Dart', 'Swift · Kotlin', 'iOS and Android']),
             ('BACK END & CLOUD', '#818cf8', ['Java · Python · TypeScript', 'Spring Boot · FastAPI', 'PostgreSQL · MySQL', 'Cloud and serverless']),
             ('ARTIFICIAL INTELLIGENCE', '#e879f9', ['Academic background in AI', 'Deep Learning · Neural Networks', 'Machine Learning', 'NLP · Computer Vision', 'Generative AI · LLMs'])]
    for i, (title, c, lines) in enumerate(cards):
        x = 36 + i * 282
        body += box(x, 118, 264, 184, '#10152a', 14, f'stroke="{c}" stroke-opacity=".35"') + box(x + 20, 118, 40, 3, c, 1)
        body += t(x + 20, 152, title, 13, c, 800, 'letter-spacing="1.5"')
        for n, line in enumerate(lines):
            body += t(x + 20, 182 + n * 25, line, 14, '#e6edf3' if n == 0 else '#aab4c5', 600 if n == 0 else 400)
    body += '<circle cx="42" cy="329" r="4" fill="#34d399"/>' + t(56, 334, 'Currently going deeper into MLOps and cloud architecture', 14, '#cbd5e1')
    save('about', 358, '', body)

# ---------- progresso ----------
def activity():
    q = '{viewer{contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}}}}'
    cal = json.loads(subprocess.check_output(['gh', 'api', 'graphql', '-f', 'query=' + q]))['data']['viewer']['contributionsCollection']['contributionCalendar']
    months = {}
    for w in cal['weeks']:
        for d in w['contributionDays']:
            months[d['date'][:7]] = months.get(d['date'][:7], 0) + d['contributionCount']
    months = list(months.items())[-12:]
    total = sum(v for _, v in months)
    names = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
    pts, acc = [], 0
    for i, (m, v) in enumerate(months):
        acc += v
        pts.append((310 + i * 50, 176 - 138 * acc / total))
    line = 'M' + 'L'.join(f'{x:.0f} {y:.1f}' for x, y in pts)
    css = '.l{stroke-dasharray:1000;animation:draw 2.5s ease-out backwards}@keyframes draw{from{stroke-dashoffset:1000}}'
    body = t(36, 46, 'ALWAYS SHIPPING', 14, '#94a3b8', 700, 'letter-spacing="4"')
    body += t(36, 108, f"{cal['totalContributions']:,}", 48, 'url(#g)', 800) + t(36, 134, 'contributions in the last year', 14, '#94a3b8')
    body += f'<path d="{line}V176H310Z" fill="url(#g)" opacity=".14"/><path class="l" d="{line}" fill="none" stroke="url(#g)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    body += f'<circle cx="{pts[-1][0]}" cy="{pts[-1][1]:.1f}" r="6" fill="#e879f9"/>'
    for (x, _), (m, _v) in zip(pts, months):
        body += t(x, 198, names[int(m[5:]) - 1], 12, '#64748b', 400, 'text-anchor="middle"')
    save('activity', 216, css, body)

# ---------- duelo ----------
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import duelo
def fight(still=None, name='duelo'):
    save(name, 300, '', duelo.build(icon('claude'), still))

about(); stack(); activity(); fight()
