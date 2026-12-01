#!/usr/bin/env python3
"""The seat's region as a picture in layers, drawn from the state's revealed map, the plot memory and the digest.

usage: render.py <records.json> <play dir> <n> [out.png] [x0 y0 x1 y1]
  default box: our cities and units with a margin of 8 plots (clipped to the map); default out: <play dir>/screens.<n>/region.png

Layers, from the bottom:
  terrain        a colour per terrain (legend at the bottom); unrevealed plots black
  hills, peaks   a dark triangle on hills, a grey filled triangle on peaks
  features       forest and jungle dots
  river          a blue stroke across the plot
  owner          a coloured frame per owner (ours red, others by player)
  resource       its first three letters, top left
  improvement    a small black square, bottom right (its first letter)
  cities         a filled disc with the size (ours white, foreign black), the owner's colour around it
  units          ours by role and count on the plot (W builds improvements, S founds cities, M military: 'M3W1'); our
                 capital marked '*'; foreign units an orange '!'
                 (red when at war)
  sites          the digest's sites as yellow rings numbered 1, 2, ... in the digest's order
  memory         plots revealed but not seen for more than 10 turns are greyed
Coordinates are written along the top (x) and the left side (y) every two plots; y grows upwards, as in the game.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import play_screens as P
import picture as PIC

TERRAIN = {'GRASS': (92, 160, 64), 'PLAINS': (190, 170, 90), 'DESERT': (232, 214, 140), 'TUNDRA': (170, 170, 150),
           'SNOW': (240, 240, 245), 'ICE': (225, 235, 245), 'MARSH': (70, 110, 80), 'COAST': (120, 180, 220), 'OCEAN': (40, 90, 170),
           'LAKE': (110, 170, 215), 'MUD': (120, 100, 70), 'SALT_FLATS': (220, 220, 210), 'DUNES': (220, 200, 120), 'SCRUB': (160, 150, 90),
           'ROCKY': (140, 130, 120), 'BARREN': (150, 140, 120), 'PERMAFROST': (200, 210, 210), 'POLAR': (245, 245, 250)}
OWNER = [(220, 20, 20), (30, 30, 230), (240, 200, 0), (150, 0, 150), (0, 160, 160), (255, 120, 0), (0, 120, 0), (120, 60, 20),
         (255, 105, 180), (90, 90, 90), (0, 200, 255), (160, 160, 0), (200, 100, 255), (100, 255, 100), (255, 200, 150),
         (80, 0, 0), (0, 0, 90), (0, 80, 80), (180, 180, 255), (255, 255, 120)]
C = 26            # pixels per plot


def font(size):
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'):
        if os.path.exists(f): return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def owner_colour(o, seat):
    if o == seat: return OWNER[0]
    return OWNER[1 + (o % (len(OWNER) - 1))]


def render(R, S, play, out, box=None):
    pic = PIC.Picture(R, S, play)
    M = pic.map
    seat, T = S['game']['seat'], S['game']['turn']
    W, Hh = S['map']['w'], S['map']['h']
    if box is None:
        pts = [(c['x'], c['y']) for c in S['cities']] + [(u['x'], u['y']) for u in S['units']]
        if not pts: pts = list(M)[:1] or [(0, 0)]
        box = (max(0, min(p[0] for p in pts) - 8), max(0, min(p[1] for p in pts) - 8),
               min(W - 1, max(p[0] for p in pts) + 8), min(Hh - 1, max(p[1] for p in pts) + 8))
    x0, y0, x1, y1 = box
    nx, ny = x1 - x0 + 1, y1 - y0 + 1
    top, left, legend = 22, 30, 100
    img = Image.new('RGB', (max(760, left + nx * C + 4), top + ny * C + legend), (255, 255, 255))
    d = ImageDraw.Draw(img)
    f_small, f_mid, f_big = font(9), font(11), font(13)

    def xy(x, y):    # top-left pixel of a plot; y grows upwards in the game
        return left + (x - x0) * C, top + (y1 - y) * C

    mem = pic.M.get('plots', {})
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            px, py = xy(x, y)
            p = M.get((x, y))
            if p is None:
                d.rectangle([px, py, px + C - 1, py + C - 1], fill=(0, 0, 0)); continue
            col = TERRAIN.get(p['terrain'], (200, 0, 200))
            seen = mem.get(f'{x},{y}', {}).get('seen')
            if seen is not None and T - seen > 10: col = tuple(int(c * 0.55 + 110 * 0.45) for c in col)
            d.rectangle([px, py, px + C - 1, py + C - 1], fill=col)
            if p['kind'] == 'h': d.polygon([(px + 3, py + C - 4), (px + C // 2, py + 6), (px + C - 4, py + C - 4)], outline=(60, 40, 20))
            if p['kind'] == 'p': d.polygon([(px + 3, py + C - 3), (px + C // 2, py + 3), (px + C - 3, py + C - 3)], fill=(110, 110, 110), outline=(40, 40, 40))
            if p['feature'] in ('FOREST', 'JUNGLE'):
                dot = (20, 80, 20) if p['feature'] == 'FOREST' else (0, 110, 60)
                for ox, oy in ((6, 14), (13, 18), (19, 12)): d.ellipse([px + ox - 2, py + oy - 2, px + ox + 2, py + oy + 2], fill=dot)
            if p['river']: d.line([px + 2, py + C - 3, px + C - 3, py + 2], fill=(20, 60, 230), width=3)
            if p['owner'] >= 0: d.rectangle([px, py, px + C - 1, py + C - 1], outline=owner_colour(p['owner'], seat), width=2)
            if p['bonus']: d.text((px + 2, py + 1), p['bonus'][:3].title(), fill=(0, 0, 0), font=f_small)
            if p['improvement']:
                d.rectangle([px + C - 9, py + C - 9, px + C - 2, py + C - 2], fill=(0, 0, 0))
                d.text((px + C - 8, py + C - 10), p['improvement'][0], fill=(255, 255, 255), font=f_small)
    for k, c in pic.M.get('cities', {}).items():
        x, y = map(int, k.split(','))
        if not (x0 <= x <= x1 and y0 <= y <= y1): continue
        px, py = xy(x, y)
        d.ellipse([px + 3, py + 3, px + C - 4, py + C - 4], fill=(20, 20, 20), outline=owner_colour(c.get('owner', 1), seat), width=3)
        d.text((px + 9, py + 6), str(c.get('size', '?')), fill=(255, 255, 255), font=f_mid)
    for c in S['cities']:
        px, py = xy(c['x'], c['y'])
        if not (x0 <= c['x'] <= x1 and y0 <= c['y'] <= y1): continue
        d.ellipse([px + 2, py + 2, px + C - 3, py + C - 3], fill=(255, 255, 255), outline=OWNER[0], width=3)
        d.text((px + 8, py + 5), str(c['pop']), fill=(0, 0, 0), font=f_big)
        if c['capital']:
            d.rectangle([px + C - 10, py, px + C - 1, py + 9], fill=(255, 255, 255), outline=(200, 0, 0))
            d.text((px + C - 9, py - 2), '*', fill=(200, 0, 0), font=f_mid)
    stacks = {}
    for u in S['units']:
        if not (x0 <= u['x'] <= x1 and y0 <= u['y'] <= y1): continue
        ui = R.rec(u['type'])
        role = 'S' if ui.get('bFound') else ('W' if ui.get('iWorkRate') else 'M')
        stacks.setdefault((u['x'], u['y']), {}).setdefault(role, 0)
        stacks[(u['x'], u['y'])][role] += 1
    for (x, y), roles in stacks.items():
        px, py = xy(x, y)
        label = ''.join(f"{r}{n if n > 1 else ''}" for r, n in sorted(roles.items()))
        d.rectangle([px + 1, py + C - 11, px + 2 + 6 * len(label), py + C - 1], fill=(255, 255, 255), outline=(0, 0, 0))
        d.text((px + 2, py + C - 11), label, fill=(0, 0, 0), font=f_small)
    for u in S['foreignUnits']:
        if not (x0 <= u['x'] <= x1 and y0 <= u['y'] <= y1): continue
        px, py = xy(u['x'], u['y'])
        d.text((px + C - 9, py + 1), '!', fill=(230, 0, 0) if u['atWar'] else (255, 140, 0), font=f_big)
    for i, s in enumerate(pic.sites()[:6], 1):
        x, y = s['xy']
        if not (x0 <= x <= x1 and y0 <= y <= y1): continue
        px, py = xy(x, y)
        d.ellipse([px + 1, py + 1, px + C - 2, py + C - 2], outline=(255, 230, 0), width=3)
        d.text((px + 9, py + 7), str(i), fill=(255, 230, 0), font=f_big)
    for x in range(x0, x1 + 2):      # a faint grid between plots
        d.line([left + (x - x0) * C, top, left + (x - x0) * C, top + ny * C], fill=(255, 255, 255), width=1)
    for y in range(y0, y1 + 2):
        d.line([left, top + (y - y0) * C, left + nx * C, top + (y - y0) * C], fill=(255, 255, 255), width=1)
    for x in range(x0, x1 + 1, 2):
        d.text((xy(x, y1)[0] + 6, 4), str(x), fill=(0, 0, 0), font=f_mid)
    for y in range(y0, y1 + 1, 2):
        d.text((4, xy(x0, y)[1] + 7), str(y), fill=(0, 0, 0), font=f_mid)
    ly = top + ny * C + 6
    used = sorted({p['terrain'] for (x, y), p in M.items() if x0 <= x <= x1 and y0 <= y <= y1})
    lx = left
    for t in used:
        d.rectangle([lx, ly, lx + 12, ly + 12], fill=TERRAIN.get(t, (200, 0, 200)))
        d.text((lx + 15, ly), t.title(), fill=(0, 0, 0), font=f_small); lx += 15 + 7 * len(t) + 10
    for i, line in enumerate((f"turn {T}; plots x{x0}-{x1}, y{y0}-{y1} (y grows upwards). Frame: owner (ours red). Disc: city, number = size (ours white).",
                              "W/S/M + count: our workers, settlers, military on the plot. *: our capital. !: foreign unit (red: at war). Yellow ring n: the digest's n-th site.",
                              "Triangle: hills; grey triangle: peak; dots: forest/jungle; blue stroke: river; black square: improvement.",
                              "Grey wash: not seen for 10+ turns; black: unrevealed. Letters top left: resource.")):
        d.text((left, ly + 18 + 14 * i), line, fill=(0, 0, 0), font=f_small)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    img.save(out)
    return out, box


def main():
    rec, d, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
    out = sys.argv[4] if len(sys.argv) > 4 else os.path.join(d, f'screens.{n}', 'region.png')
    box = tuple(map(int, sys.argv[5:9])) if len(sys.argv) > 8 else None
    S = P.load_state(d, n)
    o, b = render(P.Rules(rec), S, d, out, box)
    print(f'{o} (plots x{b[0]}-{b[2]}, y{b[1]}-{b[3]})')


if __name__ == '__main__':
    main()
