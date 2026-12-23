# Karte für Mission 8 „Die Kanäle“ (28×17) – Rohfassung vom 23.12.2026
# Neue Zeichen: a Kanal (Hochwasser: schwimmen/tauchen, Niedrigwasser: trockener Grund), y Wassertor, o Durchlass (nur bei
# Niedrigwasser), u Rohröffnung (Versteck, nur bei Niedrigwasser), m Schleusenrad, c Zellengitter, n Uferkante (nicht begehbar)
# E ist hier Wasser (Kanalmündung am Fluss)
# Runde: Flussmündung (SW) → Hauptkanal → Schleusenkammer (Rad 1) → trockener Kanal → Durchlass → altes Becken (O)
#        → Zellengang mit Ritter (N) → Zelle (NW) → Rad 2 → mit dem Floß durch alle Kanäle hinaus
from collections import deque
W, H = 28, 17
g = [['.'] * W for _ in range(H)]
def put(i, j, c): g[j][i] = c
def rect(i, j, w, h, c):
    for b in range(h):
        for a in range(w): put(i + a, j + b, c)
rect(0, 0, W, 1, '#'); rect(0, 0, 1, H, '#'); rect(27, 1, 1, H - 1, 'w')
rect(0, 6, 19, 2, 'w'); put(0, 6, '#'); put(0, 7, '#')          # Zellengang | Mitte
rect(17, 8, 2, 4, 'w'); rect(0, 12, 19, 1, 'w'); put(0, 12, '#')
rect(7, 8, 1, 4, 'w'); put(7, 10, '.')                          # Trockenraum | Schleusenkammer
rect(1, 13, 7, 1, 'w'); put(1, 13, 'S'); put(2, 13, '.')        # Startsims
rect(0, 16, W, 1, 'n'); rect(21, 6, 1, 10, 'n'); rect(22, 6, 1, 10, 'w'); rect(22, 6, 5, 1, 'w'); rect(22, 15, 5, 1, 'w')
put(25, 6, '.'); put(21, 6, 'w'); rect(21, 14, 1, 3, 'n')
rect(4, 4, 17, 2, 'a'); rect(19, 6, 2, 10, 'a'); rect(1, 14, 20, 2, 'a'); put(0, 14, 'E'); put(0, 15, 'E')
put(19, 7, 'y'); put(20, 7, 'y')
put(18, 9, 'u'); put(21, 11, 'o'); put(22, 11, 'o')
put(9, 12, '.'); put(15, 12, '.'); put(12, 12, 'v')             # Schleusenkammer | Steg
put(15, 7, 'v'); put(22, 9, 'v'); put(5, 7, 'v')
put(12, 8, 'm'); put(1, 3, 'm')
put(2, 0, 'c'); put(3, 0, 'c'); put(5, 0, 'v'); put(10, 0, 'v'); put(16, 0, 'v'); put(22, 0, 'v')
put(6, 1, 'w'); put(6, 2, 'w')
put(2, 8, 'F'); put(1, 11, 'R'); put(4, 11, 'C'); put(12, 10, 'C'); put(13, 10, 'C'); put(8, 8, 'R'); put(16, 11, 'R')
put(25, 10, 'C'); put(25, 11, 'C'); put(26, 14, 'R'); put(26, 1, 'C')
def walk(c, low): return c not in '#wtCRFmcny' and (low or c not in 'ou')
def reach(src, low, ban=''):
    seen = {src}; q = deque([src])
    while q:
        i, j = q.popleft()
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x, y = i + a, j + b
            if 0 <= x < W and 0 <= y < H and (x, y) not in seen and walk(g[y][x], low) and g[y][x] not in (ban or ' '):
                seen.add((x, y)); q.append((x, y))
    return seen
hi, lo = reach((1, 13), False), reach((1, 13), True)
for p in [(12, 9), (3, 9), (12, 12), (15, 7), (18, 13)]: assert p in hi, p
for p in [(24, 11), (3, 1), (22, 0), (22, 9), (18, 9), (4, 4)]: assert p in lo and p not in hi, p
assert (12, 9) not in reach((1, 13), False, 'a'), 'ohne Schwimmen darf man nicht zur Schleuse kommen'
if __name__ == '__main__':
    for row in g: print('"' + ''.join(row) + '",')
