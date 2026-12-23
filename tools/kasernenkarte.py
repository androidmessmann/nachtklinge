# Karte für Mission 7 „Die Kaserne“ (26×18) – Rohfassung vom 23.12.2026
# Neue Zeichen: e/f Bett (Kopf/Fuß, belegt), s leeres Bett (Versteck, f daran = Kopfkissen), _ knarrende Diele, r Rüstungsständer
# Runde: Waschküche (Start, SW) → Schlafsaal (N) → Wachstube mit Würfelspielern (SO) → Hauptmannsstube (NO)
#        → Wachstube → Waffenkammer → Riegeltür (nur von der Waffenkammer aus) → Waschküche; oder zurück durch den Schlafsaal
from collections import deque
W, H = 26, 18
g = [['.'] * W for _ in range(H)]
def put(i, j, c): g[j][i] = c
def rect(i, j, w, h, c):
    for b in range(h):
        for a in range(w): put(i + a, j + b, c)
rect(0, 0, W, 1, '#'); rect(0, 0, 1, H, '#'); rect(0, H - 1, W, 1, 'w'); rect(W - 1, 0, 1, H, 'w')
rect(16, 1, 1, 16, 'w'); put(16, 6, '.'); put(16, 14, '.')      # Schlafsaal/Waffenkammer | Wachstube
rect(1, 9, 15, 1, 'w'); put(3, 9, '.')                          # Schlafsaal | Süden
rect(7, 10, 1, 7, 'w'); put(7, 14, 'd')                         # Riegeltür
rect(17, 5, 8, 1, 'w'); put(22, 5, '.')                         # Hauptmannsstube
SLEEP = []
for i, c in ((2, 'e'), (4, 'e'), (6, 's'), (8, 'e'), (10, 's'), (12, 'e'), (14, 'e')):
    if c == 'e': put(i, 1, 'e'); put(i, 2, 'f'); SLEEP.append((i, 1))
    else: put(i, 1, 'f'); put(i, 2, 's')
for i, c in ((5, 'e'), (7, 'e'), (9, 'e'), (11, 's'), (13, 'e'), (15, 's')):
    if c == 'e': put(i, 8, 'e'); put(i, 7, 'f'); SLEEP.append((i, 8))
    else: put(i, 8, 'f'); put(i, 7, 's')
rect(7, 3, 2, 4, '_'); rect(12, 3, 2, 4, '_')                   # zwei Bänder knarrender Dielen quer durch den Schlafsaal
rect(21, 6, 3, 1, '_')                                          # vor der Tür des Hauptmanns
put(1, 7, 'C'); put(1, 8, 'C')
put(20, 5, 'v'); put(20, 4, 'C')                                 # Nische in der Wachstube, zur Stube hin mit Kiste zugestellt
put(20, 1, 'h'); put(21, 1, 'h'); put(17, 1, 'b'); put(18, 1, 'b'); put(25, 3, 'v'); put(17, 4, 'R')
rect(20, 10, 2, 2, 't'); put(17, 9, 'C'); put(17, 10, 'R'); put(24, 13, 'C'); put(25, 8, 'v'); put(24, 16, 'R')
for p in ((9, 10), (11, 10), (13, 10), (15, 10), (10, 16), (14, 16)): put(*p, 'r')
put(20, 17, 'v'); put(12, 17, 'v'); put(8, 10, 'C'); put(8, 16, 'R')
put(1, 11, 'R'); put(1, 12, 'R'); put(5, 11, 't'); put(5, 12, 't'); put(6, 16, 'C')
put(0, 14, 'E'); put(0, 15, 'E'); put(1, 15, 'S')
def walk(c): return c not in '#whtCRbdefr'
def reach(src, door=False, ban=()):
    seen = {src}; q = deque([src])
    while q:
        i, j = q.popleft()
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x, y = i + a, j + b
            if 0 <= x < W and 0 <= y < H and (x, y) not in seen and (x, y) not in ban and (walk(g[y][x]) or door and g[y][x] == 'd'):
                seen.add((x, y)); q.append((x, y))
    return seen
r = reach((1, 15))
for p in [(6, 2), (10, 2), (11, 7), (15, 7), (20, 2), (25, 3), (25, 8), (20, 17), (12, 17), (8, 14)]: assert p in r, p
planks = {(i, j) for j in range(H) for i in range(W) if g[j][i] == '_'}
assert (15, 5) not in reach((1, 15), ban=planks), 'Dielen dürfen nicht umgehbar sein'
assert (20, 2) not in reach((17, 6), ban=planks | {(16, 6)}), 'Dielen vor der Hauptmannsstube'
for row in g: print('"' + ''.join(row) + '",')
