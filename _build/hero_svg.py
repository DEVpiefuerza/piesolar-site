#!/usr/bin/env python3
"""Draws the home page hero: an isometric house with rooftop solar, inverter,
wall battery, meter and utility pole, at realistic relative sizes.
Units are feet. Writes _build/hero.svg, which build.py inlines into the home page.
"""
import math, pathlib

S = 7.2                  # px per foot
CX, CY = 268, 214        # screen position of world origin
C30, S30 = math.cos(math.radians(30)), 0.5

def P(x, y, z):
    """world (x right-back, y left-front, z up) -> screen"""
    return (CX + (x - y) * C30 * S, CY + (x + y) * S30 * S - z * S)

def poly(pts, fill, stroke="#1c1622", sw=1.6, extra=""):
    d = " ".join(f"{a:.1f},{b:.1f}" for a, b in (P(*p) for p in pts))
    return f'<polygon points="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{extra}/>'

def line(a, b, stroke="#1c1622", sw=1.6, extra=""):
    (x1, y1), (x2, y2) = P(*a), P(*b)
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"{extra}/>'

def box(x0, y0, z0, dx, dy, dz, top, left, right, sw=1.4, stroke="#1c1622"):
    """axis-aligned box; draws the three visible faces (top, front y-face, right x-face)"""
    x1, y1, z1 = x0 + dx, y0 + dy, z0 + dz
    return "".join([
        poly([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], left, stroke, sw),   # front face (y = y1)
        poly([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], right, stroke, sw),  # right face (x = x1)
        poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top, stroke, sw),    # top
    ])

out = []
# ground pad
out.append(poly([(-4, -4, 0), (46, -4, 0), (46, 28, 0), (-4, 28, 0)], "url(#lawn)", "none", 0))

# house: 30 ft wide (x), 22 ft deep (y), 10 ft walls, gable ridge along x, 7 ft rise
W, D, H, R = 30, 22, 10, 7
WALL_F, WALL_R = "#ffffff", "#e6e1ec"
out.append(poly([(0, D, 0), (W, D, 0), (W, D, H), (0, D, H)], WALL_F))           # front wall
out.append(poly([(W, 0, 0), (W, D, 0), (W, D, H), (W, D / 2, H + R), (W, 0, H)], WALL_R))  # gable end (right)
# door + windows on front wall
out.append(poly([(4, D, 0), (7.2, D, 0), (7.2, D, 7), (4, D, 7)], "#5b2a8c"))
for wx in (11, 20):
    out.append(poly([(wx, D, 3.5), (wx + 5, D, 3.5), (wx + 5, D, 7), (wx, D, 7)], "#cfe7ff"))
    out.append(line((wx + 2.5, D, 3.5), (wx + 2.5, D, 7), sw=1.2))
# gable vent
out.append(poly([(W, D / 2 - 1.2, H + 2.2), (W, D / 2 + 1.2, H + 2.2), (W, D / 2, H + 4.2)], "#cfc6da", sw=1.2))

# roof: front slope (visible), overhang 1.2 ft
o = 1.2
roof = [(-o, D + o, H - 0.8), (W + o, D + o, H - 0.8), (W + o, D / 2, H + R), (-o, D / 2, H + R)]
out.append(poly(roof, "#4a4f5c", sw=1.8))
# solar array on front slope: 3 rows x 9 panels, each ~3.4 ft wide, ~5.6 ft along slope
def on_slope(u, v):
    """u along x, v from eave (0) toward ridge (1) on the front slope"""
    y = (D + o) + (D / 2 - (D + o)) * v
    z = (H - 0.8) + (H + R - (H - 0.8)) * v
    return (u, y, z)
cols, rows = 7, 3
u0, u1, v0, v1 = 3.0, 27.0, 0.12, 0.90
pu, pv = (u1 - u0) / cols, (v1 - v0) / rows
panels = []
for r in range(rows):
    for c in range(cols):
        a, b = u0 + c * pu + 0.12, u0 + (c + 1) * pu - 0.12
        m, n = v0 + r * pv + 0.015, v0 + (r + 1) * pv - 0.015
        panels.append(poly([on_slope(a, m), on_slope(b, m), on_slope(b, n), on_slope(a, n)], "#22305e", "#8fb5ff", 0.9))
        # cell lines
        for k in (1, 2):
            t = a + (b - a) * k / 3
            panels.append(line(on_slope(t, m), on_slope(t, n), "#5d7fd0", 0.6))
        mid = (m + n) / 2
        panels.append(line(on_slope(a, mid), on_slope(b, mid), "#5d7fd0", 0.6))
out.append(f'<g id="hs-panels" class="hs">{"".join(panels)}</g>')
# ridge cap
out.append(line((-o, D / 2, H + R), (W + o, D / 2, H + R), "#2c303a", 3))

# equipment on the right (gable) wall, sizes in feet
eq = []
# inverter: 1.6 w x 0.6 d x 2.2 h, mounted at 4.5 ft
eq.append(f'<g id="hs-inverter" class="hs">{box(W, 3.0, 4.4, 0.6, 1.6, 2.2, "#efe9f6", "#5b2a8c", "#6d38a3")}'
          f'{line((W + 0.6, 3.5, 5.9), (W + 0.6, 4.2, 5.9), "#f5b301", 2)}</g>')
# battery: stacked modular unit, 2.3 w x 0.8 d x 4.6 h, on the ground (about chest high)
bx, by = W, 8.0
b = [box(bx, by, 0, 0.8, 2.3, 0.35, "#a9b0b8", "#8d949b", "#7c838a", 1.1)]
z = 0.35
for i in range(3):
    b.append(box(bx, by, z, 0.8, 2.3, 1.15, "#ffffff", "#fafbfc", "#cfd5db", 1.2, "#6f7881"))
    z += 1.15
b.append(box(bx, by, z, 0.8, 2.3, 0.75, "#ffffff", "#ffffff", "#dde2e7", 1.2, "#6f7881"))
b.append(line((bx + 0.8, by + 0.6, z + 0.4), (bx + 0.8, by + 1.7, z + 0.4), "#2b98b5", 2.6))
eq.append(f'<g id="hs-battery" class="hs">{"".join(b)}</g>')
# meter: small box + dial at 5 ft
mx, my = W, 14.5
eq.append(f'<g id="hs-meter" class="hs">{box(mx, my, 4.6, 0.5, 1.1, 1.6, "#e7e7e7", "#c9ccd1", "#b9bdc3", 1.1)}'
          f'{line((mx + 0.5, my + 0.55, 5.4), (mx + 0.5, my + 0.85, 5.75), "#c8371e", 1.6)}</g>')
# conduit runs
eq.append(line((W + 0.3, 4.6, 4.4), (W + 0.3, 4.6, 2.2), "#8d949b", 1.4))
eq.append(line((W + 0.3, 4.6, 2.2), (W + 0.3, 8.0, 2.2), "#8d949b", 1.4))
eq.append(line((W + 0.3, 10.3, 2.2), (W + 0.3, 14.5, 2.2), "#8d949b", 1.4))
eq.append(line((W + 0.3, 14.5, 2.2), (W + 0.3, 14.5, 4.6), "#8d949b", 1.4))
out.extend(eq)

# utility pole: ~32 ft tall, set back to the right
px, py = 45, 1
pole = [line((px, py, 0), (px, py, 32), "#6b4a2b", 5),
        line((px, py - 3, 29.5), (px, py + 3, 29.5), "#6b4a2b", 3.2),
        box(px - 0.6, py + 0.8, 24.5, 1.2, 1.2, 2.4, "#b9bdc3", "#9aa1a8", "#8a9198", 1),   # transformer can
        ]
# service drop to the house (sagging curve from pole crossarm to gable)
(a1, a2), (b1, b2) = P(px, py + 2.5, 29.5), P(W, D / 2 - 2, H + 4.5)
mx_, my_ = (a1 + b1) / 2, max(a2, b2) + 18
pole.append(f'<path d="M{a1:.1f},{a2:.1f} Q{mx_:.1f},{my_:.1f} {b1:.1f},{b2:.1f}" fill="none" stroke="#1c1622" stroke-width="1.4"/>')
out.append(f'<g id="hs-grid" class="hs">{"".join(pole)}</g>')

# callouts: numbered pins linking to the guide
pins = [
    ("hs-panels", "/how-solar-works/#path", "Solar panels", on_slope(15, 0.95), (-96, -40)),
    ("hs-inverter", "/how-solar-works/#inverters", "Inverter", (W + 0.6, 3.8, 6.6), (22, -62)),
    ("hs-battery", "/how-solar-works/#batteries", "Battery", (W + 0.8, by + 1.15, 4.6), (40, -8)),
    ("hs-meter", "/how-solar-works/#billing", "Meter &amp; net billing", (W + 0.5, my + 0.55, 6.2), (-60, 70)),
]
callouts = []
for i, (tgt, href, label, anchor, (dx, dy)) in enumerate(pins, 1):
    ax, ay = P(*anchor)
    lx, ly = ax + dx, ay + dy
    tw = len(label.replace("&amp;", "&")) * 8.4 + 44
    left = dx < 0
    rx = lx - tw if left else lx
    callouts.append(
        f'<a href="{href}" class="pin" data-target="{tgt}">'
        f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="#1c1622" stroke-width="1.2" stroke-dasharray="3 3"/>'
        f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="4" fill="#f5b301" stroke="#1c1622" stroke-width="1.2"/>'
        f'<rect x="{rx:.1f}" y="{ly - 17:.1f}" width="{tw:.1f}" height="34" rx="17" fill="#fff" stroke="#5b2a8c" stroke-width="1.6"/>'
        f'<circle cx="{rx + 17:.1f}" cy="{ly:.1f}" r="11.5" fill="#5b2a8c"/>'
        f'<text x="{rx + 17:.1f}" y="{ly + 4.5:.1f}" text-anchor="middle" fill="#fff" font-size="13.5" font-weight="700">{i}</text>'
        f'<text x="{rx + 35:.1f}" y="{ly + 5.5:.1f}" fill="#1c1622" font-size="15.5" font-weight="600">{label}</text>'
        f'</a>')

# sun
sx, sy = 512, 76
sun = [f'<circle cx="{sx}" cy="{sy}" r="30" fill="#f5b301"/>']
for k in range(8):
    a = k * math.pi / 4
    sun.append(f'<line x1="{sx + 40 * math.cos(a):.1f}" y1="{sy + 40 * math.sin(a):.1f}" x2="{sx + 52 * math.cos(a):.1f}" y2="{sy + 52 * math.sin(a):.1f}" stroke="#f5b301" stroke-width="5" stroke-linecap="round"/>')

svg = f'''<svg class="art" viewBox="44 20 556 470" role="img" aria-label="A house in 3D with solar panels on the roof, an inverter, a wall battery and an electric meter on the side wall, and a utility pole. Numbered labels link to explanations of each part.">
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3ecfb"/><stop offset="1" stop-color="#fff8e6"/></linearGradient>
  <linearGradient id="lawn" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9efd9"/><stop offset="1" stop-color="#bfe3c4"/></linearGradient>
</defs>
<rect x="44" y="20" width="556" height="470" rx="28" fill="url(#sky)"/>
{"".join(sun)}
<g font-family="Figtree,system-ui,sans-serif">
{"".join(out)}
{"".join(callouts)}
</g>
</svg>'''
pathlib.Path(__file__).with_name("hero.svg").write_text(svg)
print("wrote hero.svg", len(svg), "bytes")
