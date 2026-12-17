# Erzeugt die Karte für Mission 2 „Der Nachtwald“ und prüft, ob alle Wege begehbar sind.
# Aufruf: python -I tools/waldkarte.py   → gibt die Kartenzeilen für index.html aus.
import random, math
from collections import deque

W, H = 28, 22
rnd = random.Random(7)
g = [['Y' if i in (0, W-1) or j in (0, H-1) else ',' for i in range(W)] for j in range(H)]

def line(a, b):
    (x0, y0), (x1, y1) = a, b
    n = max(abs(x1-x0), abs(y1-y0))
    for k in range(n+1):
        yield round(x0+(x1-x0)*k/n), round(y0+(y1-y0)*k/n)

def poly(pts):
    out = []
    for a, b in zip(pts, pts[1:]):
        out += list(line(a, b))
    return out

MAIN = poly([(2,2),(9,3),(12,7),(13,10),(17,13),(22,16),(24,19)])
WEST = poly([(2,2),(3,8),(5,13),(9,17),(15,18),(21,19),(24,19)])
EAST = poly([(9,3),(15,4),(20,7),(24,11),(22,16)])
CLEAR =[(13,10,3.2),(5,13,2.3),(20,7,2.6),(24,18,2.6),(2,2,1.8)]  # Lager, Mondlichtung W, Mondlichtung O, Dorfrand, Start

keep = set()
for (x, y) in MAIN + WEST + EAST:
    for dx in (-1,0,1):
        for dy in (-1,0,1):
            keep.add((x+dx, y+dy))
for cx, cy, r in CLEAR:
    for j in range(H):
        for i in range(W):
            if math.hypot(i-cx, j-cy) <= r: keep.add((i, j))

# Wald: Bäume dicht, aber mit Schneisen
for j in range(1, H-1):
    for i in range(1, W-1):
        if (i, j) in keep: continue
        if rnd.random() < .62: g[j][i] = 'Y'
# Pfade
for (x, y) in MAIN + WEST + EAST:
    g[y][x] = 'p'
# Unterholz (Verstecke) am Wegrand, Felsen
for (x, y) in MAIN + WEST + EAST:
    for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
        i, j = x+dx, y+dy
        if 0 < i < W-1 and 0 < j < H-1 and g[j][i] == ',' and rnd.random() < .16: g[j][i] = 'B'
for (i, j) in [(8,6),(16,15),(10,14),(19,10)]:
    if g[j][i] in ',Y': g[j][i] = 'O'
# Lager: Feuer, Zelte
g[10][14] = 'F'; g[8][12] = 'A'; g[12][11] = 'A'
for (i, j) in [(13,10),(12,10),(14,9),(14,11),(13,9),(13,11),(15,10)]:
    if g[j][i] in 'B': g[j][i] = ','
# Dorfrand: Ausgang, Fackeln
g[H-1][24] = g[H-1][25] = 'E'
g[20][24] = g[20][25] = 'p'
g[18][23] = 'T'; g[18][26] = 'T'
g[2][2] = 'S'

def walk(c): return c not in 'YOFATI#'
def bfs(s):
    seen = {s}; q = deque([s])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            n = (x+dx, y+dy)
            if 0 <= n[0] < W and 0 <= n[1] < H and n not in seen and walk(g[n[1]][n[0]]):
                seen.add(n); q.append(n)
    return seen
reach = bfs((2,2))
assert (24,21) in reach and (25,21) in reach, 'Ausgang nicht erreichbar'
# abgeschnittene freie Inseln zu Bäumen machen
for j in range(H):
    for i in range(W):
        if walk(g[j][i]) and (i, j) not in reach: g[j][i] = 'Y'
for row in g:
    print('"' + ''.join(row) + '",')
