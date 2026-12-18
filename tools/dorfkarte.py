# Karte für Mission 3 „Die Schmiede“: besetztes Dorf, Werkstatt mit Truhe (Schleuder), Wachsperre im Norden.
# Aufruf: python -I tools/dorfkarte.py  → Kartenzeilen für index.html; prüft, dass Truhe und Ausgang erreichbar sind.
from collections import deque

W, H = 26, 20
g = [['Y' if i in (0, W-1) or j in (0, H-1) else ',' for i in range(W)] for j in range(H)]
def put(i, j, c): g[j][i] = c
def rect(x0, z0, w, d, c):
    for j in range(z0, z0+d):
        for i in range(x0, x0+w): put(i, j, c)

# Wald hinter der Sperre (nur der Weg führt hindurch)
rect(1, 1, 24, 3, 'Y')
for i, c in enumerate('YYYYYYYYYYYYYYYllUppUllYYY'): put(i, 3, c)
for i, c in enumerate('YYYYYYYYYYYYYYYY,,pp,,YYYY'): put(i, 2, c)
for i, c in enumerate('YYYYYYYYYYYYYYYYY,pp,YYYYY'): put(i, 1, c)
for i, c in enumerate('YYYYYYYYYYYYYYYYYYEEYYYYYY'): put(i, 0, c)
# Waldrand an den Seiten des Dorfes
for j in range(4, H-1):
    for i in (1,):
        put(i, j, 'Y')
for i in range(1, 10): put(i, 4, 'Y')
for i in range(23, 25): put(i, 4, 'Y')

# Wege: vom Start im Südwesten über den Brunnenplatz zur Sperre, Abzweig zur Werkstatt
def path(pts):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(abs(x1-x0), abs(y1-y0))
        for k in range(n+1):
            x, y = round(x0+(x1-x0)*k/n), round(y0+(y1-y0)*k/n)
            if g[y][x] == ',': put(x, y, 'p')
path([(3, 18), (7, 14), (10, 11), (14, 8), (18, 5), (18, 4)])
path([(10, 11), (14, 12), (18, 13)])
path([(19, 4), (19, 5), (18, 6), (18, 13)])

# Häuser (X = Hausblock)
for (x0, z0, w, d) in [(3, 5, 4, 3), (10, 5, 3, 3), (3, 10, 3, 3), (13, 9, 3, 2), (7, 15, 3, 3), (14, 15, 3, 3), (21, 8, 3, 2)]:
    rect(x0, z0, w, d, 'X')

# Werkstatt: niedrige Mauer an drei Seiten, offen nach Westen; Truhe Q, Amboss N, Esse M (Schmiedefeuer mit Kamin), Löschfass
for i in range(19, 24): put(i, 11, 'l'); put(i, 15, 'l')
for j in range(11, 16): put(23, j, 'l')
put(22, 13, 'Q'); put(22, 12, 'M'); put(21, 14, 'R'); put(20, 12, 'N')

# Brunnen, Fackeln, Deckung
put(9, 10, 'W')
for (i, j) in [(8, 8), (12, 13), (17, 9), (17, 15), (6, 16)]: put(i, j, 'T')
for (i, j) in [(2, 8), (7, 11), (16, 6), (20, 9), (11, 17), (19, 17), (2, 15), (12, 8), (8, 4), (24, 12)]:
    if g[j][i] == ',': put(i, j, 'B')
for (i, j) in [(7, 7), (13, 11), (16, 12), (20, 16), (5, 13)]:
    if g[j][i] == ',': put(i, j, 'C')
for (i, j) in [(10, 8), (16, 14)]:
    if g[j][i] == ',': put(i, j, 'R')
put(3, 18, 'S')
# Wachtürme links und rechts der Sperre (V): Wachen dort sind nicht erreichbar
put(13, 7, 'V'); put(24, 7, 'V')

def walk(c): return c not in 'YXlTWCRQUNVIFM#'
def bfs(s):
    seen = {s}; q = deque([s])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x+dx, y+dy)
            if 0 <= n[0] < W and 0 <= n[1] < H and n not in seen and walk(g[n[1]][n[0]]):
                seen.add(n); q.append(n)
    return seen
r = bfs((3, 18))
assert (18, 0) in r and (19, 0) in r, 'Ausgang nicht erreichbar'
assert (21, 13) in r or (22, 14) in r or (21, 12) in r, 'Truhe nicht erreichbar'
for row in g: print('"' + ''.join(row) + '",')
