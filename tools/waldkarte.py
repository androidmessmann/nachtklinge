# Erzeugt die Karte für Mission 2 „Der Nachtwald“ und prüft, ob alle Wege begehbar sind.
# Aufruf: python -I tools/waldkarte.py   → gibt die Kartenzeilen für index.html aus.
import random, math
from collections import deque

W, H = 28, 25
# Zweite Fassung (23.12.2026): Schlucht (%, Reihen 13-15) quer durch den Wald. 1 = Kletterbaum, = = Klappbrücke (oben, bis Ryn das Seil löst),
# ! = Pfosten mit dem Brückenseil. Die Werte stehen auch in canopy:{...} der Mission.
G0, G1 = 13, 15
TREES = [(16,11),(15,17),(18,19),(23,17)]   # Baumweg: Nordseite -> Südseite
BRIDGE = (18,19); POST = (20,16)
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

MAIN = poly([(2,2),(9,3),(12,6),(13,9),(17,12),(18,12)])
WEST = poly([(2,2),(3,8),(5,11),(11,12),(17,12)])
EAST = poly([(9,3),(15,4),(20,7),(22,10),(19,12)])
SOUTH = poly([(18,16),(18,17),(22,20),(24,22)]) + poly([(13,18),(18,17)])
CLEAR =[(9,9,2.6),(5,11,1.9),(20,7,2.6),(24,21,2.6),(2,2,1.8),(17,18,3.2),(18,11,2)]  # Lager, Mondlichtung W und O, Dorfrand, Start, Südufer, Brückenkopf

keep = set()
for (x, y) in MAIN + WEST + EAST + SOUTH:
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
for (x, y) in MAIN + WEST + EAST + SOUTH:
    g[y][x] = 'p'
# Unterholz (Verstecke) am Wegrand, Felsen
for (x, y) in MAIN + WEST + EAST + SOUTH:
    for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
        i, j = x+dx, y+dy
        if 0 < i < W-1 and 0 < j < H-1 and g[j][i] == ',' and rnd.random() < .16: g[j][i] = 'B'
for (i, j) in [(8,5),(24,8)]:
    if g[j][i] in ',Y': g[j][i] = 'O'
# Lager: Feuer, Zelte
g[9][10] = 'F'; g[7][8] = 'A'; g[10][7] = 'A'
for (i, j) in [(9,9),(8,9),(10,8),(10,10),(9,8),(9,10),(11,9)]:
    if g[j][i] in 'BY': g[j][i] = ','
# Schlucht, Kletterbäume, Brücke, Seilpfosten
for j in range(G0, G1+1):
    for i in range(W): g[j][i] = '%'
    for i in BRIDGE: g[j][i] = '='
for j in (12, 16):
    for i in range(12, 23):
        if g[j][i] == 'Y': g[j][i] = ','
for (i, j) in TREES: g[j][i] = '1'
g[POST[1]][POST[0]] = '!'
for (i, j) in [(17,16),(19,16),(21,16),(16,12),(21,17),(20,18),(23,18),(22,18),(24,18),(20,17)]: g[j][i] = ',' if g[j][i] in 'BY' else g[j][i]
for (i, j) in [(15,11),(20,11),(22,17),(14,16),(19,20),(17,21)]: g[j][i] = 'B'
# Dorfrand: Ausgang, Fackeln
g[H-1][24] = g[H-1][25] = 'E'
g[23][24] = g[23][25] = 'p'
g[21][23] = 'T'; g[21][26] = 'T'
g[2][2] = 'S'

BR = False
def walk(c): return c not in 'YOFATI#1%!' and (BR or c != '=')
def bfs(s):
    seen = {s}; q = deque([s])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            n = (x+dx, y+dy)
            if 0 <= n[0] < W and 0 <= n[1] < H and n not in seen and walk(g[n[1]][n[0]]):
                seen.add(n); q.append(n)
    return seen
north, south = bfs((2,2)), bfs((23,18))
assert not north & south, 'Schlucht hat ein Loch'
for p in [(16,12),(15,11),(18,12),(5,11),(20,7)]: assert p in north, p
for p in [(19,16),(21,16),(23,18),(20,17),(24,24),(25,24)]: assert p in south, p
BR = True; reach = bfs((2,2))
assert (24,24) in reach and (25,24) in reach, 'Ausgang nicht erreichbar'
# abgeschnittene freie Inseln zu Bäumen machen
for j in range(H):
    for i in range(W):
        if walk(g[j][i]) and (i, j) not in reach: g[j][i] = 'Y'
for row in g:
    print('"' + ''.join(row) + '",')
