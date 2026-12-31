# Duelo de stickmen: poses por angulo, amostradas em quadros e animadas com SMIL.
import math, random

FPS, DUR, GROUND = 20, 15, 268
# angulos em graus a partir de "para baixo" (positivo = para a frente); torso a partir de "para cima"
#        torso | braco da espada | outro braco | perna da frente | perna de tras | espada
P = {
 'guard': (8,   35, 95,   -35, 40,    28, 5,     -28, -12,   140),
 'crouch':(30,  -20, 40,  -50, 10,    75, -15,    25, -75,   110),
 'runA':  (25,  -45, 10,   60, 120,   60, 20,    -35, -105,   40),
 'runB':  (25,   50, 110, -45, 10,   -35, -105,   60, 20,    120),
 'tuck':  (35,   60, 130,  50, 120,  115, -20,   100, -35,   170),
 'wind':  (-18, 165, 200,  100, 130,  60, -30,   -45, -100,  235),
 'slash': (38,   70, 55,  -70, -40,   65, 10,    -45, -50,    45),
 'cut':   (24,    88, 96,   -60, -35,    60, 8,     -45, -40,   102),
 'high':  (20,   125, 112,  -55, -30,    55, 5,     -40, -45,    78),
 'fly':   (-22,   95, 115,  70, 95,     75, 35,     48, 12,    120),
 'flat':  (0,      6,  3,   18, 8,      24, -8,     3, 0,       30),
 'sit':   (18,   -20, 0,    35, 60,     85, 5,      45, -40,    60),
 'block': (-5,   80, 140,   60, 130,  35, -5,    -35, -20,   185),
 'kick':  (-35, -40, 20,   120, 150,  100, 100,  -12, -5,     60),
 'split': (5,   120, 150, -120, -150,  92, 92,   -92, -92,   150),
 'slide': (-55,  95, 100, -100, -70,   82, 85,    60, -60,    95),
 'hurt':  (-35, -100, -60, -130, -90,  45, 0,     10, -40,   -60),
 'hurtB': (40,   -20, 10,  -50, -20,   30, -20,   -45, -60,    40),
 'kneel': (30,    10, 30,   20, 45,    90, 0,     -5, -92,     60),
 'raise': (8,    -30, -10,  92, 150,   90, 0,     -5, -92,     60),
 'snap':  (-6,   -35, -15, 112, 158,   30, 0,     -28, -8,     60),
}

# (tempo, pose, x, altura, giro acumulado, direcao)
IGOR = [
 (0,'guard',190,0,0,1),(.4,'crouch',190,0,0,1),(.7,'runA',270,0,0,1),(.95,'wind',340,20,0,1),(1.15,'slash',352,0,0,1),(1.27,'slash',352,0,0,1),
 (1.5,'block',350,0,0,1),(1.85,'crouch',340,0,0,1),(2.2,'tuck',370,100,180,1),(2.5,'wind',400,95,360,1),(2.7,'slash',372,85,360,1),(2.82,'slash',372,85,360,1),
 (3.1,'crouch',340,0,360,1),(3.4,'runB',380,0,360,1),(3.65,'cut',362,0,360,1),(3.77,'cut',362,0,360,1),
 (4.15,'guard',390,0,360,1),(4.4,'guard',356,0,360,1),(4.5,'guard',356,0,360,1),(4.65,'hurt',355,0,360,1),(4.95,'guard',345,0,360,1),
 (5.5,'guard',340,0,360,1),(5.6,'guard',340,0,360,1),(5.74,'hurt',312,0,360,1),(5.95,'guard',305,0,360,1),
 (6.05,'guard',305,0,360,1),(6.15,'guard',305,0,360,1),(6.29,'hurtB',275,0,360,1),(6.5,'guard',270,0,360,1),
 (6.6,'guard',270,0,360,1),(6.7,'guard',270,0,360,1),(6.86,'fly',240,20,320,1),(7.04,'flat',200,-4,270,1),(7.17,'flat',186,6,273,1),(7.3,'flat',178,-4,270,1),(7.5,'flat',172,-4,270,1),(8.0,'flat',172,-4,270,1),
 (8.35,'sit',188,0,315,1),(8.65,'kneel',208,0,360,1),(8.8,'kneel',210,0,360,1),
 (9.15,'raise',210,0,360,1),(10.2,'raise',210,0,360,1),(10.4,'snap',212,0,360,1),(13.6,'snap',212,0,360,1),(14.3,'guard',190,0,360,1),(15,'guard',190,0,360,1),
]
BOSS = [
 (0,'guard',710,0,0,-1),(.4,'crouch',710,0,0,-1),(.7,'runB',600,0,0,-1),(.95,'wind',540,20,0,-1),(1.15,'slash',533,0,0,-1),(1.27,'slash',533,0,0,-1),
 (1.5,'block',540,0,0,-1),(1.85,'crouch',560,0,0,-1),(2.2,'tuck',545,100,180,-1),(2.5,'wind',525,95,360,-1),(2.7,'slash',553,85,360,-1),(2.82,'slash',553,85,360,-1),
 (3.1,'crouch',560,0,360,-1),(3.4,'runA',535,0,360,-1),(3.65,'high',568,0,360,-1),(3.77,'high',568,0,360,-1),
 (4.15,'wind',500,0,360,-1),(4.4,'cut',514,0,360,-1),(4.5,'cut',514,0,360,-1),(4.95,'guard',470,0,360,-1),
 (5.25,'wind',450,0,360,-1),(5.5,'cut',453,0,360,-1),(5.6,'cut',453,0,360,-1),(5.85,'wind',410,0,360,-1),
 (6.05,'high',411,0,360,-1),(6.15,'high',411,0,360,-1),(6.38,'wind',375,30,360,-1),(6.6,'cut',383,0,360,-1),(6.7,'cut',383,0,360,-1),
 (7.0,'guard',345,0,360,-1),(7.5,'guard',420,0,360,-1),
 (8.3,'guard',400,0,360,-1),(9.0,'runA',350,0,360,-1),(9.6,'wind',320,0,360,-1),(10.1,'wind',320,0,360,-1),
 (10.5,'hurt',340,0,360,-1),(13.9,'hurt',340,0,360,-1),(13.95,'guard',710,0,360,-1),(15,'guard',710,0,360,-1),
]
IMPACTS = [(1.15,'clash'),(2.7,'clash'),(3.65,'clash'),(4.4,'clash'),(5.5,'hit'),(6.05,'hit'),(6.6,'hit')]
DISARM, SNAP, GONE, BACK = 4.4, 10.4, 12.5, 14.0
def sample(keys, t):
    i = max(k for k in range(len(keys) - 1) if keys[k][0] <= t)
    a, b = keys[i], keys[i + 1]
    u = min(1, (t - a[0]) / (b[0] - a[0]))
    if b[1] == 'fly':
        s = 1 - (1 - u) ** 2
    elif b[1] == 'flat' and a[1] == 'fly':
        s = u * u
    else:
        s = u ** 2.6 if b[1] in ('slash', 'cut', 'high', 'kick', 'hurt', 'hurtB') else u * u * (3 - 2 * u)
    pose = [p + (q - p) * s for p, q in zip(P[a[1]], P[b[1]])]
    lift_u = math.sin(u * math.pi / 2) if b[3] > a[3] else 1 - math.cos(u * math.pi / 2)
    return pose, a[2] + (b[2] - a[2]) * u, a[3] + (b[3] - a[3]) * lift_u, a[4] + (b[4] - a[4]) * u, a[5]

def skeleton(keys, t):
    pose, x, lift, rot, face = sample(keys, t)
    tor, a1, a2, b1, b2, l1, l2, r1, r2, sw = pose
    def go(p, ang, n, up=False):
        r = math.radians(ang)
        return (p[0] + n * math.sin(r), p[1] + n * math.cos(r) * (-1 if up else 1))
    hip = (0, 0); neck = go(hip, tor, 44, True); head = go(neck, tor, 17, True)
    sh = go(hip, tor, 38, True)
    e1 = go(sh, a1, 23); h1 = go(e1, a2, 23); e2 = go(sh, b1, 23); h2 = go(e2, b2, 23)
    k1 = go(hip, l1, 30); f1 = go(k1, l2, 30); k2 = go(hip, r1, 30); f2 = go(k2, r2, 30)
    pts = dict(hip=hip, neck=neck, head=head, sh=sh, e1=e1, h1=h1, e2=e2, h2=h2, k1=k1, f1=f1, k2=k2, f2=f2,
               tip=go(h1, sw, 62), g1=go(go(h1, sw, 9), sw + 90, 9), g2=go(go(h1, sw, 9), sw - 90, 9))
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    cy = -12
    pts = {n: (p[0] * c - (p[1] - cy) * s, p[0] * s + (p[1] - cy) * c + cy) for n, p in pts.items()}
    low = max(p[1] for n, p in pts.items() if n not in ('tip', 'g1', 'g2'))
    low = max(low, pts['head'][1] + 10)
    return {n: (x + face * p[0], GROUND - low - lift + p[1]) for n, p in pts.items()}

def path(p, *chains):
    return ''.join('M' + 'L'.join(f'{p[n][0]:.1f} {p[n][1]:.1f}' for n in c.split()) for c in chains)

def capsule(a, z, r1, r2):
    ang = math.atan2(z[1] - a[1], z[0] - a[0]) + math.pi / 2
    c, s = math.cos(ang), math.sin(ang)
    p = lambda q, r, k: f'{q[0]+k*c*r:.1f} {q[1]+k*s*r:.1f}'
    return f'M{p(a, r1, 1)}L{p(z, r2, 1)}A{r2} {r2} 0 0 0 {p(z, r2, -1)}L{p(a, r1, -1)}A{r1} {r1} 0 0 0 {p(a, r1, 1)}Z'

def glove(snapped):
    """manopla (dorso da mao) em caixa de 200x260; snapped = dedos fechados depois do estalo"""
    edge = 'fill="url(#ouro)" stroke="#3d2703" stroke-width="2.6" stroke-linejoin="round"'
    shine = 'fill="none" stroke="#fff6c9" stroke-width="2.4" stroke-linecap="round" opacity=".8"'
    dark = 'fill="none" stroke="#6b4706" stroke-width="2.6" stroke-linecap="round"'
    def plate(x, y, w, h, r):
        return (f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" rx="{r}" {edge}/>'
                f'<path d="M{x-w/2+4.5} {y+5}V{y+h-5}" {shine}/>')
    def thumb(joints, radii):
        out = ''
        for i in range(len(joints) - 1):
            out += f'<path d="{capsule(joints[i], joints[i+1], radii[i], radii[i+1])}" {edge}/>'
        return out + f'<circle cx="{joints[1][0]}" cy="{joints[1][1]}" r="{radii[1]*.62:.1f}" {edge}/>'
    # punho
    out = f'<path d="M66 186H134L150 250Q100 266 50 250Z" {edge}/>'
    out += f'<path d="M62 204Q100 216 138 204M55 232Q100 248 145 232" {dark}/><path d="M68 210L60 243" {shine}/>'
    out += ''.join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#fbe9a6" stroke="#3d2703" stroke-width="1.4"/>' for x, y in [(70, 221), (90, 227), (110, 227), (130, 221)])
    fingers = [(70, -5, 66), (90, -1.5, 76), (110, 1.5, 72), (130, 6, 56)]  # x, abertura, comprimento
    if not snapped:
        for x, ang, n in fingers:
            a, b, c = n * .40, n * .32, n * .28
            g = plate(x, 114 - a, 18.5, a + 6, 5) + plate(x, 114 - a - b, 17, b + 2, 5) + plate(x, 114 - n - 4, 15.5, c + 5, 7.5)
            out += f'<g transform="rotate({ang} {x} 118)">{g}</g>'
    out += f'<path d="M60 116Q100 102 141 117L137 176Q134 192 100 194Q66 192 63 176Z" {edge}/>'
    out += f'<path d="M66 137Q100 128 135 138M74 182Q100 190 127 181" {dark}/><path d="M66 122Q65 155 70 176" {shine}/>'
    out += f'<circle cx="101" cy="158" r="23" fill="url(#ouro)" stroke="#3d2703" stroke-width="2.6"/>'
    if snapped:
        for x, ang, n in fingers:
            out += f'<g transform="rotate({ang*.5} {x} 118)">' + plate(x, 98, 18.5, 32, 8) + '</g>'
        out += thumb([(68, 176), (48, 146), (84, 134)], [15, 11, 8])
    else:
        out += thumb([(68, 178), (44, 146), (36, 112)], [15, 11, 8])
    return out

def contact(a, b, kind):
    """a=Igor, b=Claude. Devolve (x, y, erro) do ponto de contato, ou None."""
    def lerp(p, q, u):
        return (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)
    best = None
    us = [i / 40 for i in range(14, 39)]
    for v in us:
        q = lerp(b['h1'], b['tip'], v)
        if kind == 'clash':
            for u in us:
                p = lerp(a['h1'], a['tip'], u)
                if math.dist(p, q) < 4:
                    err = abs(u - .65) + abs(v - .65)
                    if best is None or err < best[2]:
                        best = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, err)
        elif v > .7:
            for seg in (('hip', 'neck'), ('neck', 'head')):
                for k in range(11):
                    p = lerp(a[seg[0]], a[seg[1]], k / 10)
                    if math.dist(p, q) < 5:
                        err = abs(v - .85)
                        if best is None or err < best[2]:
                            best = (p[0], p[1], err)
    return best

def val(pts, t):
    for (a, p), (z, q) in zip(pts, pts[1:]):
        if a <= t <= z:
            return p + (q - p) * ((t - a) / (z - a) if z > a else 1)
    return pts[-1][1]

def build(logo, still=None):
    frames = [still] if still is not None else [i / FPS for i in range(DUR * FPS + 1)]
    timing = f'dur="{DUR}s" repeatCount="indefinite"'

    def A(attr, pts):
        """atributo animado por uma lista de (tempo, valor); devolve (valor inicial, tag)"""
        pts = [(0, pts[0][1])] + pts + [(DUR, pts[-1][1])]
        if still is not None:
            return round(val(pts, still), 2), ''
        return pts[0][1], (f'<animate attributeName="{attr}" {timing} values="{";".join(str(v) for _, v in pts)}" '
                           f'keyTimes="{";".join(f"{t/DUR:.4f}" for t, _ in pts)}"/>')

    def fade(pts, body):
        v, tag = A('opacity', pts)
        return f'<g opacity="{v}">{tag}{body}</g>'

    def show(a, z, body, f=.05):
        return fade([(max(0, a - f), 0), (a, 1), (z, 1), (min(DUR, z + f), 0)], body)

    def frames_attr(name, values):
        return f'<animate attributeName="{name}" {timing} values="{";".join(values)}"/>' if len(values) > 1 else ''

    def follow(points, body):
        pos = [f'{x:.1f} {y:.1f}' for x, y in points]
        move = f'<animateTransform attributeName="transform" type="translate" {timing} values="{";".join(pos)}"/>' if len(pos) > 1 else ''
        return f'<g transform="translate({pos[0]})">{move}{body}</g>'

    ig = [skeleton(IGOR, t) for t in frames]
    bo = [skeleton(BOSS, t) for t in frames]

    def shape(values, fill, extra=''):
        return f'<path d="{values[0]}" fill="{fill}" {extra}>{frames_attr("d", values)}</path>'

    def limb(sk, chain, radii, fill):
        out = ''
        for (a, z), (r1, r2) in zip(zip(chain.split(), chain.split()[1:]), zip(radii, radii[1:])):
            out += shape([capsule(p[a], p[z], r1, r2) for p in sk], fill, 'stroke="#05060c" stroke-width="1.6"')
        return out

    def body(sk, c):
        return (limb(sk, 'sh e2 h2', (6, 4.8, 3.8), c['back']) + limb(sk, 'hip k2 f2', (7.5, 5.8, 4), c['back']) +
                limb(sk, 'hip neck', (7.5, 11), c['torso']) + limb(sk, 'hip k1 f1', (8, 6.2, 4.2), c['front']) +
                limb(sk, 'sh e1 h1', (6.5, 5.2, 4.2), c['front']))

    def sword(sk, glow):
        def blade(p, w, start, end):
            (x, y), (tx, ty) = p['h1'], p['tip']
            dx, dy = (tx - x) / 62, (ty - y) / 62
            pt = lambda d, side: f'{x+dx*d-dy*side:.1f} {y+dy*d+dx*side:.1f}'
            return f'M{pt(start, w)}L{pt(end-12, w*.8)}L{pt(end, 0)}L{pt(end-12, -w*.8)}L{pt(start, -w)}Z'
        return (shape([blade(p, 8, 8, 68) for p in sk], glow, 'opacity=".22"') +
                shape([blade(p, 3.6, 8, 64) for p in sk], '#dbe4ee', f'stroke="{glow}" stroke-width="1"') +
                shape([blade(p, 1.1, 10, 56) for p in sk], '#7c8ba1') +
                shape([capsule(p['g1'], p['g2'], 3, 3) for p in sk], '#e8b923') +
                shape([capsule(p['h1'], (2*p['h1'][0]-(p['h1'][0]*.82+p['tip'][0]*.18), 2*p['h1'][1]-(p['h1'][1]*.82+p['tip'][1]*.18)), 3, 3.4) for p in sk], '#6b3f1d'))

    def past(keys, k):
        return [skeleton(keys, max(0, t - k / FPS)) for t in frames]

    def trail(sks, color):
        a, b1, c1 = sks
        v = []
        for p, q, r in zip(a, b1, c1):
            fast = math.dist(p['tip'], r['tip']) > 26
            tips = [p['tip'], q['tip'], r['tip']] if fast else [p['tip']] * 3
            hands = [p['h1'], q['h1'], r['h1']] if fast else [p['tip']] * 3
            m = [((t[0]+h[0])/2, (t[1]+h[1])/2) for t, h in zip(tips, hands)]
            v.append('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in tips + m[::-1]) + 'Z')
        return shape(v, color, 'opacity=".2"')

    def scarf(keys):
        sks = [past(keys, k) for k in (0, 2, 4, 6)]
        v = []
        for i, t in enumerate(frames):
            face = sample(keys, t)[4]
            pts = []
            for n, sk in enumerate(sks):
                x, y = sk[i]['neck']
                pts.append((x - face * n * 13, y + n * 2 + math.sin(t * 11 - n * 1.6) * n * 2.4))
            for n in range(1, len(pts)):
                d = math.dist(pts[n-1], pts[n])
                if d > 15:
                    pts[n] = tuple(p + (q - p) * 15 / d for p, q in zip(pts[n-1], pts[n]))
            pts = [(x, min(y, GROUND)) for x, y in pts]
            up = [(x, y - 4 + n) for n, (x, y) in enumerate(pts)]
            dn = [(x, y + 4 - n) for n, (x, y) in enumerate(pts)]
            v.append('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in up + dn[::-1]) + 'Z')
        return shape(v, '#f43f5e', 'stroke="#05060c" stroke-width="1"')

    def shadow(keys):
        out = []
        for t in frames:
            _, x, lift, _, _ = sample(keys, t)
            out.append((x, GROUND + 3, max(8, 32 - lift * .2)))
        cx = f'<ellipse cx="{out[0][0]:.1f}" cy="{GROUND+3}" rx="{out[0][2]:.1f}" ry="4" fill="#000" opacity=".6">'
        return cx + frames_attr('cx', [f'{o[0]:.1f}' for o in out]) + frames_attr('rx', [f'{o[2]:.1f}' for o in out]) + '</ellipse>'

    ORANGE = dict(front='#e58a6a', torso='#c9684a', back='#8a4533')
    WHITE = dict(front='#f1f5f9', torso='#4f46e5', back='#8b95ab')

    # ---- Claude: congela no estalo e se desfaz da esquerda para a direita ----
    frozen = skeleton(BOSS, SNAP)
    xs = [p[0] for p in frozen.values()]
    left, right = min(xs) - 25, max(xs) + 25
    claude = body(bo, ORANGE) + sword(bo, '#fb923c') + follow([p['head'] for p in bo],
             f'<path transform="scale(1.95) translate(-12 -12)" fill="#e58a6a" stroke="#140c10" stroke-width="1" paint-order="stroke" d="{logo}"/>')
    sweep, stag = A('x', [(SNAP + .35, round(left)), (GONE, round(right)), (BACK - .1, round(right)), (BACK, 0)])
    b_clip = f'<clipPath id="po"><rect x="{sweep if still is None or still > SNAP + .35 else 0}" y="0" width="1000" height="300">{stag}</rect></clipPath>'
    claude = f'<g clip-path="url(#po)">{claude}</g>'
    claude = fade([(GONE, 1), (GONE + .05, 0), (BACK + .1, 0), (BACK + .6, 1)], claude)

    rnd = random.Random(7)
    segs = [('hip', 'neck'), ('hip', 'k1'), ('k1', 'f1'), ('hip', 'k2'), ('k2', 'f2'), ('sh', 'e1'), ('e1', 'h1'),
            ('sh', 'e2'), ('e2', 'h2'), ('h1', 'tip')]
    pts = []
    for a, z in segs:
        for i in range(12):
            u = i / 11
            pts.append((frozen[a][0] + (frozen[z][0] - frozen[a][0]) * u, frozen[a][1] + (frozen[z][1] - frozen[a][1]) * u))
    pts += [(frozen['head'][0] + rnd.uniform(-17, 17), frozen['head'][1] + rnd.uniform(-17, 17)) for _ in range(45)]
    dust = ''
    for x, y in pts:
        born = SNAP + .35 + (x - left) / (right - left) * (GONE - SNAP - .35)
        die = born + rnd.uniform(.9, 1.5)
        dx, dy = rnd.uniform(50, 230), rnd.uniform(-130, 15)
        px, t1 = A('cx', [(born, round(x, 1)), (die, round(x + dx, 1))])
        py, t2 = A('cy', [(born, round(y, 1)), (die, round(y + dy, 1))])
        col = rnd.choice(['#D97757', '#D97757', '#f0a080', '#9a5540', '#fde68a'])
        dust += fade([(born - .05, 0), (born, 1), (die, 0)], f'<circle cx="{px}" cy="{py}" r="{rnd.uniform(1.5, 4):.1f}" fill="{col}">{t1}{t2}</circle>')

    # ---- Igor, espada arremessada e manopla ----
    igor = scarf(IGOR) + body(ig, WHITE) + follow([p['head'] for p in ig],
           '<circle r="14" fill="url(#pele)" stroke="#05060c" stroke-width="1.6"/>'
           '<path d="M-14 -3Q-12 -17 3 -16Q15 -15 14 -2Q6 -11 -3 -8Q-10 -6 -14 -3Z" fill="#2b1d16"/>'
           '<path d="M-13.5 -4Q0 -9 13.5 -4" fill="none" stroke="#f43f5e" stroke-width="4.5"/>')
    igor += fade([(DISARM, 1), (DISARM + .02, 0), (BACK, 0), (BACK + .3, 1)], trail([past(IGOR, k) for k in (0, 1, 2)], '#67e8f9') + sword(ig, '#38bdf8'))
    claude = fade([(SNAP, 1), (SNAP + .1, 0), (BACK, 0), (BACK + .1, 1)], trail([past(BOSS, k) for k in (0, 1, 2)], '#fdba74')) + claude

    hand = skeleton(IGOR, DISARM)['h1']
    flight = [(DISARM, hand[0], hand[1], 40), (DISARM + .3, 250, 70, 420), (DISARM + .55, 130, 80, 760), (DISARM + .85, 90, 240, 810)]
    def at(i, t):
        return round(val([(f[0], f[i]) for f in flight], t), 1)
    blade = ('<path d="M-31 0H26" stroke="#67e8f9" stroke-width="4" stroke-linecap="round"/>'
             '<path d="M-22 -9V9" stroke="#facc15" stroke-width="5" stroke-linecap="round"/>')
    if still is None:
        k = [0] + [f[0] for f in flight] + [DUR]
        tv = [f'{f[1]:.0f} {f[2]:.0f}' for f in flight]
        rv = [str(f[3]) for f in flight]
        kt = ";".join(f"{t/DUR:.4f}" for t in k)
        flying = (f'<g><animateTransform attributeName="transform" type="translate" {timing} keyTimes="{kt}" values="{";".join([tv[0]] + tv + [tv[-1]])}"/>'
                  f'<g><animateTransform attributeName="transform" type="rotate" {timing} keyTimes="{kt}" values="{";".join([rv[0]] + rv + [rv[-1]])}"/>{blade}</g></g>')
    else:
        flying = f'<g transform="translate({at(1, still)} {at(2, still)}) rotate({at(3, still)})">{blade}</g>'
    flying = show(DISARM + .03, BACK - .1, flying, .02)

    def gems():
        out = ''
        spots = [(70, 124, 7.5, 'roxo'), (90, 120, 7.5, 'azul'), (110, 120, 7.5, 'verm'), (130, 125, 7, 'lara'), (50, 149, 7, 'verd'), (101, 158, 17, 'amar')]
        for i, (x, y, r, g) in enumerate(spots):
            on = 9.1 + i * .17
            out += f'<circle cx="{x}" cy="{y}" r="{r+3.5}" fill="url(#ouro)" stroke="#4a3004" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{r}" fill="#2a1d05"/>'
            out += fade([(on, 0), (on + .1, 1), (13.6, 1), (13.7, 0)],
                        f'<circle cx="{x}" cy="{y}" r="{r*3}" fill="url(#h-{g})"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#g-{g})" stroke="#fff3c4" stroke-width="1"/>'
                        f'<path d="M{x-r*.6} {y}L{x} {y-r*.7}L{x+r*.6} {y}L{x} {y+r*.7}Z" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1.2"/>'
                        f'<ellipse cx="{x-r*.3:.1f}" cy="{y-r*.35:.1f}" rx="{r*.3:.1f}" ry="{r*.19:.1f}" fill="#fff"/>')
        return out

    hand_pts = [p['h2'] for p in ig]
    angles = [f'{math.degrees(math.atan2(p["h2"][0]-p["e2"][0], p["e2"][1]-p["h2"][1])):.1f}' for p in ig]
    turn = f'<animateTransform attributeName="transform" type="rotate" {timing} values="{";".join(angles)}"/>' if len(angles) > 1 else ''
    hand_art = fade([(SNAP, 1), (SNAP + .02, 0), (13.9, 0), (14, 1)], glove(False)) + fade([(SNAP, 0), (SNAP + .02, 1), (13.9, 1), (14, 0)], glove(True))
    gauntlet = show(8.6, 13.6, follow(hand_pts, f'<g transform="rotate({angles[0]})">{turn}'
                    f'<g transform="scale(.25) translate(-100 -188)">{hand_art}{gems()}</g></g>'), .2)

    # ---- efeitos e textos ----
    def word(a, z, x, y, s, size, color):
        return show(a, z, f'<text x="{x}" y="{y}" font-size="{size}" font-weight="900" fill="{color}" text-anchor="middle" '
                          f'stroke="#080a12" stroke-width="5" paint-order="stroke">{s}</text>')
    def spark(t, x, y, color='#fde68a'):
        rays = ''.join(f'<path d="M{x+12*math.cos(i*math.pi/4):.0f} {y+12*math.sin(i*math.pi/4):.0f}L{x+34*math.cos(i*math.pi/4):.0f} {y+34*math.sin(i*math.pi/4):.0f}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>' for i in range(8))
        return show(t, t + .22, rays)
    def point(t, kind):
        a, z = skeleton(IGOR, t), skeleton(BOSS, t)
        c = contact(a, z, kind) or (*a['neck'], 0)
        return round(c[0]), round(c[1])
    fx_ = ''
    for t, label in [(1.15, 'CLANG!'), (2.7, 'CLASH!'), (3.65, 'CLANG!'), (4.4, '')]:
        x, y = point(t, 'clash')
        fx_ += spark(t, x, y) + word(t, t + .35, x, max(90, y - 55), label, 24, '#fde68a')
    fx_ += word(4.45, 5.2, 450, 105, 'DISARMED!', 30, '#f87171')
    for t, dmg in [(5.5, '-30'), (6.05, '-30'), (6.6, '-35')]:
        x, y = point(t, 'hit')
        fx_ += spark(t, x, y, '#f87171') + word(t, t + .4, x - 30, y - 45, dmg, 26, '#f87171')
        fx_ += show(t, t + .1, '<rect width="900" height="300" fill="#ef4444" opacity=".18"/>')
    fx_ += word(7.5, 8.3, 210, 130, '...', 40, '#94a3b8')
    gx, gy = point_hand = tuple(round(v) for v in skeleton(IGOR, SNAP)['h2'])
    fx_ += spark(SNAP, gx, gy - 45, '#fff')
    r, rt = A('r', [(SNAP, 10), (SNAP + .9, 700)])
    fx_ += fade([(SNAP, 0), (SNAP + .05, .8), (SNAP + .9, 0)], f'<circle cx="{gx}" cy="{gy-20}" r="{r}" fill="none" stroke="#fde68a" stroke-width="6">{rt}</circle>')
    fx_ += fade([(SNAP, 0), (SNAP + .08, .65), (SNAP + .5, 0)], '<rect width="900" height="300" fill="#fff"/>')
    fx_ += word(12.6, 13.8, 450, 150, 'VICTORY', 56, 'url(#g)')

    def bar(x, color, pts, flip=False):
        w, tag = A('width', pts)
        r = f'<rect width="{w}" height="9" rx="4" fill="{color}">{tag}</rect>'
        tr = f'translate({x} 44) scale(-1 1)' if flip else f'translate({x} 44)'
        return f'<rect x="{x-250 if flip else x}" y="44" width="250" height="9" rx="4" fill="#1e293b"/><g transform="{tr}">{r}</g>'

    defs = ('<linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#070914"/><stop offset="1" stop-color="#2a1748"/></linearGradient>'
            '<radialGradient id="pele" cx=".35" cy=".35"><stop stop-color="#ffd9b5"/><stop offset="1" stop-color="#d89a72"/></radialGradient>'
            '<radialGradient id="aura"><stop stop-color="#f59e0b" stop-opacity=".45"/><stop offset="1" stop-color="#f59e0b" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="ouro" x1="0" y1="0" x2="1" y2=".4"><stop stop-color="#7a5209"/><stop offset=".3" stop-color="#f7d774"/>'
            '<stop offset=".55" stop-color="#c8920f"/><stop offset=".8" stop-color="#fbe9a6"/><stop offset="1" stop-color="#8a5c0a"/></linearGradient>')
    for n, c in dict(roxo='#a855f7', azul='#2563eb', verm='#dc2626', lara='#ea580c', verd='#16a34a', amar='#eab308').items():
        defs += (f'<radialGradient id="g-{n}" cx=".4" cy=".35"><stop stop-color="#fff"/><stop offset=".35" stop-color="{c}"/><stop offset="1" stop-color="{c}"/></radialGradient>'
                 f'<radialGradient id="h-{n}"><stop stop-color="{c}" stop-opacity=".75"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>')
    rnd2 = random.Random(3)
    scene = '<rect width="900" height="300" fill="url(#ceu)"/>'
    scene += ''.join(f'<circle cx="{rnd2.randint(0,900)}" cy="{rnd2.randint(0,170)}" r="{rnd2.uniform(.4,1.4):.1f}" fill="#fff" opacity="{rnd2.uniform(.25,.8):.2f}"/>' for _ in range(70))
    scene += '<circle cx="700" cy="112" r="62" fill="#c4b5fd" opacity=".12"/><circle cx="700" cy="112" r="38" fill="#ddd6fe" opacity=".85"/><circle cx="688" cy="102" r="7" fill="#b9aef0"/><circle cx="713" cy="124" r="10" fill="#b9aef0"/>'
    for color, lo, hi, base in [('#1b1438', 45, 105, GROUND), ('#100c24', 20, 62, GROUND)]:
        x = 0
        while x < 900:
            w, h = rnd2.randint(30, 66), rnd2.randint(lo, hi)
            scene += f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{color}"/>'
            scene += ''.join(f'<rect x="{x+6+i*9}" y="{base-h+8+j*11}" width="3" height="4" fill="#fde68a" opacity=".28"/>' for i in range((w-8)//9) for j in range((h-10)//11) if rnd2.random() < .16)
            x += w + 2
    scene += f'<rect y="{GROUND+3}" width="900" height="{300-GROUND}" fill="#0a0815"/><path d="M0 {GROUND+4}H900" stroke="url(#g)" stroke-width="2.5"/>'

    def puff(t, x):
        out = ''
        for i in range(9):
            dx = (i - 4) * 9
            px, t1 = A('cx', [(t, round(x + dx * .3)), (t + .5, round(x + dx * 1.6))])
            py, t2 = A('cy', [(t, GROUND), (t + .5, GROUND - 6 - (i % 3) * 8)])
            out += f'<circle cx="{px}" cy="{py}" r="{4+i%3*2}" fill="#a5a3c7">{t1}{t2}</circle>'
        return fade([(t - .03, 0), (t, .55), (t + .5, 0)], out)

    hits = [(1.15, 5), (2.7, 7), (3.65, 5), (4.4, 6), (5.5, 9), (6.05, 9), (6.6, 12), (7.04, 13), (7.3, 4), (SNAP + .1, 7)]
    shake = [(0, '0 0')]
    for t, m in hits:
        shake += [(t, '0 0')] + [(t + .04 * (i + 1), f'{m*(-1)**i*(1-i/6):.1f} {m*.6*(-1)**(i//2)*(1-i/6):.1f}') for i in range(6)] + [(t + .28, '0 0')]
    shake.append((DUR, '0 0'))
    tremor = '' if still is not None else (f'<animateTransform attributeName="transform" type="translate" {timing} '
              f'values="{";".join(v for _, v in shake)}" keyTimes="{";".join(f"{t/DUR:.4f}" for t, _ in shake)}"/>')
    dirt = ''.join(puff(t, x) for t, x in [(3.1, 340), (3.1, 560), (7.04, 165), (7.04, 235)])

    b = ''
    b += bar(36, '#22d3ee', [(1.15, 250), (1.3, 225), (3.65, 225), (3.8, 200), (5.5, 200), (5.6, 125), (6.05, 125), (6.15, 70), (6.6, 70), (6.7, 12), (BACK, 12), (BACK + .5, 250)])
    b += bar(864, '#D97757', [(1.15, 250), (1.3, 225), (2.7, 225), (2.85, 190), (SNAP + .35, 190), (GONE, 0), (BACK, 0), (BACK + .5, 250)], True)
    world = scene + shadow(IGOR) + fade([(SNAP + .5, 1), (GONE, 0), (BACK, 0), (BACK + .5, 1)], shadow(BOSS)) + claude + flying + igor + gauntlet + dust + dirt + fx_
    return f'<defs>{defs}</defs>{b_clip}<g>{tremor}{world}</g>{b}'
