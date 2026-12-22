# Karte für Mission 6 „Das Burgfest“ (28×19) – Rohfassung vom 22.12.2026
# Zeichen wie in burgkarte.py, neu: k Kleiderschrank (Dienstmagd-Kleid), g Geländer
# Räume: Küche (Start, SW) – Gesindestube (W, Kleid) – Festsaal (Mitte) mit Podium im Norden –
#        Dienergang hinter dem Podium (N, verboten) – Galerie mit Ritter (O, verboten)
# Runde: Küche → Gesindestube (Kleid) → Küche → Festsaal (verkleidet) → Dienergang → Vorhang hinter dem Vogt
#        → Dienergang → verriegelte Tür (nur von Norden zu öffnen) → Gesindestube → Küche → Ausgang
from collections import deque
W, H = 28, 19
g = [['.'] * W for _ in range(H)]
def put(i, j, c): g[j][i] = c
def rect(i, j, w, h, c):
    for b in range(h):
        for a in range(w): put(i + a, j + b, c)
rect(0, 0, W, 1, '#'); rect(0, 0, 1, H, '#')
rect(0, H - 1, W, 1, 'w'); rect(W - 1, 0, 1, H, 'w')
rect(1, 3, W - 2, 1, 'w')                         # Südwand des Dienergangs
for i in (7, 19): put(i, 0, 'v')                  # Nischen im Dienergang
put(4, 3, 'd')                                    # Riegeltür Dienergang → Gesindestube
put(10, 3, '.'); put(24, 3, '.')                  # Durchgänge Saal/Galerie → Dienergang
put(15, 3, 'v')                                   # Vorhang genau hinter dem Redner
# Gesindetrakt
rect(8, 3, 1, 15, 'w'); put(8, 14, '.')           # Wand zum Saal, Küchentür
rect(1, 10, 7, 1, 'w'); put(6, 10, '.')           # Wand Küche ↔ Gesindestube
put(3, 10, 'v')                                   # Vorhang-Durchgang: Versteck und zweiter Weg
put(2, 5, 'k'); put(1, 7, 'C'); put(1, 8, 'C'); put(7, 4, 'R'); put(7, 7, 'v')
put(3, 7, 't'); put(4, 7, 't')
put(1, 12, 'F'); put(4, 13, 't'); put(4, 14, 't'); put(1, 13, 'R'); put(7, 17, 'C'); put(7, 11, 'R'); put(2, 17, 'R')
put(3, 17, 'v')
put(0, 4, 'v')                                    # Versteck gleich neben der Riegeltür (Rückweg)
# Festsaal x 9–21, z 4–17
rect(12, 4, 7, 2, '~')                            # Podium
rect(11, 6, 8, 1, 'g'); put(11, 4, 'g'); put(11, 5, 'g')  # Geländer: Aufgang nur im Osten beim Kamin (19,5)
for (i, j) in [(11, 7), (19, 7), (11, 15), (19, 15)]: put(i, j, 'w')
rect(13, 10, 5, 2, 't')                           # Festtafel
rect(15, 7, 1, 2, '~'); rect(15, 13, 1, 5, '~')   # Läufer
put(20, 4, 'F')                                   # Kamin an der Nordwand
put(9, 17, 'T'); put(21, 17, 'T')
# Galerie x 23–26
rect(22, 3, 1, 15, 'w'); put(22, 13, '.')
rect(24, 5, 1, 12, '~')
for (i, j) in [(26, 6), (26, 11), (26, 15)]: put(i, j, 'C')
put(27, 9, 'v'); put(23, 17, 'v')
put(0, 15, 'E'); put(0, 16, 'E'); put(1, 16, 'S')
def walk(c): return c not in '#wkhtCRTdFg'
def reach(src, door=False, ban=()):
    seen = {src}; q = deque([src])
    while q:
        i, j = q.popleft()
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x, y = i + a, j + b
            if 0 <= x < W and 0 <= y < H and (x, y) not in seen and (x, y) not in ban and (walk(g[y][x]) or door and g[y][x] == 'd'):
                seen.add((x, y)); q.append((x, y))
    return seen
r = reach((1, 16))
for p in [(0, 4), (3, 10), (3, 5), (12, 8), (15, 4), (15, 3), (10, 3), (24, 3), (4, 2), (24, 9), (7, 0), (19, 0), (7, 7), (3, 17), (27, 9)]: assert p in r, p
assert (15, 4) not in reach((1, 16), ban={(8, 14)}), 'ohne Saal darf niemand zum Podium kommen'
assert (1, 16) in reach((4, 2), True, ban={(10, 3), (24, 3), (15, 3)}), 'Rueckweg durch die Riegeltuer'
for row in g: print('"' + ''.join(row) + '",')
