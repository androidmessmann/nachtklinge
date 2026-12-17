# Karte für Mission 4 „Der Turm“: Vorhof der Burg, Wachturm (Z) im Norden mit Kletterstelle (L),
# Wachgerüst (V), Mauerloch im Südwesten als Ein- und Ausgang.
# Aufruf: python -I tools/turmkarte.py  → Kartenzeilen für index.html; prüft die Erreichbarkeit.
from collections import deque

W, H = 24, 20
g = [['#' if i in (0, W-1) or j in (0, H-1) else '.' for i in range(W)] for j in range(H)]
def put(i, j, c): g[j][i] = c
def rect(x0, z0, w, d, c):
    for j in range(z0, z0+d):
        for i in range(x0, x0+w): put(i, j, c)

rect(15, 1, 4, 4, 'Z')            # Wachturm
put(16, 5, 'L')                   # Kletterstelle an der Turmwand
rect(2, 2, 5, 3, 'X')             # Kaserne
rect(20, 11, 3, 4, 'X')           # Stall
rect(8, 15, 4, 3, 'X')            # Speicher
put(13, 7, 'V')                   # Wachgerüst
for (i, j) in [(10, 8), (20, 8), (5, 12), (15, 13), (18, 17)]: put(i, j, 'T')
for (i, j) in [(12, 5), (19, 6), (7, 9), (14, 10), (3, 16), (21, 16)]: put(i, j, 'C')
for (i, j) in [(21, 6), (9, 11), (17, 11), (12, 14)]: put(i, j, 'R')
for (i, j) in [(14, 6), (6, 7), (16, 15), (2, 10), (12, 12), (19, 9), (4, 6), (13, 4), (10, 5), (8, 9)]: put(i, j, 'B')
# Rasenflecken
for (x0, z0, w, d) in [(2, 12, 3, 3), (13, 16, 4, 3), (8, 6, 3, 2)]:
    for j in range(z0, z0+d):
        for i in range(x0, x0+w):
            if g[j][i] == '.': put(i, j, ',')
put(0, 17, 'E'); put(0, 18, 'E'); put(1, 18, 'S')

def walk(c): return c not in '#ZXTCRVW'
def bfs(s):
    seen = {s}; q = deque([s])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x+dx, y+dy)
            if 0 <= n[0] < W and 0 <= n[1] < H and n not in seen and walk(g[n[1]][n[0]]):
                seen.add(n); q.append(n)
    return seen
r = bfs((1, 18))
assert (16, 5) in r, 'Kletterstelle nicht erreichbar'
assert (0, 17) in r, 'Ausgang nicht erreichbar'
for row in g: print('"' + ''.join(row) + '",')
