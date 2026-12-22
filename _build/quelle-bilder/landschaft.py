"""Pixel-Landschaften für die Abschnittskanten (gleicher Stil wie die Bilder auf den Pixelkarten).
Ausgabe: bilder/land-*.png, 240 x 44 Zellen, nahtlos nebeneinander. Vorderste Ebene = Farbe des nächsten Abschnitts."""
import random, math, sys
from PIL import Image
W, H = 240, 44
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def kamm(r, basis, hub, rauh):
    """Höhenlinie aus wenigen Wellen (nahtlos) plus stufigem Rauschen"""
    ph = [(r.uniform(0, 6.28), k, r.uniform(.4, 1)/k**.6) for k in (2, 3, 5, 8, 13)]
    s = sum(a for _, _, a in ph); aus = []; n = 0
    for x in range(W):
        if x % r.choice((2, 3, 4)) == 0: n = r.choice((-1, 0, 0, 1))*rauh
        aus.append(basis + hub*sum(a*math.sin(k*2*math.pi*x/W+p) for p, k, a in ph)/s + n)
    return [round(v) for v in aus]
def land(name, seed, hinten, mitte, vorn, sonne=None, sx=170):
    r = random.Random(seed); a = Image.new("RGBA", (W, H), (0, 0, 0, 0)); p = a.load()
    for _ in range(46):
        p[r.randrange(W), r.randrange(0, 24)] = (255, 255, 255, r.choice((90, 140, 200)))
    if sonne:
        R = 8.3; cy = 12
        for y in range(H):
            for x in range(W):
                if (x+.5-sx)**2+(y+.5-cy)**2 < R*R: p[x, y] = rgb(sonne)+(255,)
    for c, basis, hub, al in ((hinten, 19, 6, 255), (mitte, 27, 5, 255), (vorn, 36, 4, 255)):
        k = kamm(r, basis, hub, 1)
        for x in range(W):
            for y in range(max(0, k[x]), H):
                p[x, y] = rgb(c)+(al,)
    a.quantize(32).save(f"bilder/land-{name}.png", optimize=True)
land("nacht", 5, "#3350cf", "#22258a", "#083a2a", "#a9e8ff", 176)
land("abend", 12, "#d9742f", "#8a3a1c", "#e6f6ee", "#ffd48a", 112)
land("wald", 21, "#2f9a80", "#12574b", "#0b0410", "#c5f295", 176)
land("violett", 33, "#8a5cf0", "#3f1a9c", "#0b0410", "#e6dcff", 120)
land("karte-warm", 41, "#e2603f", "#7a1f2b", "#1d0b1c", "#ffb45c", 60)
land("karte-gruen", 47, "#3aae8c", "#12574b", "#08211d", "#c5f295", 60)
