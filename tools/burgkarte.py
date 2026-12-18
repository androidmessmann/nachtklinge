# Karte für Mission 5 „Zurück in die Burg“ (Innenräume, 20×16)
# Zeichen: # hohe Außenmauer (Norden/Westen), w niedrige Innenwand (Schnittansicht), ~ Teppich (lautlos rennen),
# v Vorhang-Nische (Versteck), d verschlossene Tür (Dietrich), h Schreibtisch mit den Notizen des Vogts,
# b Bücherregal, t Tisch, T Fackel, C Kiste, R Fass, E Ausgang, S Start
from collections import deque

W, H = 20, 16
g = [['.'] * W for _ in range(H)]
def put(i, j, c): g[j][i] = c
def rect(i, j, w, h, c):
    for b in range(h):
        for a in range(w): put(i + a, j + b, c)

# Außenmauern: Norden/Westen hoch, Süden/Osten niedrig (sonst verdecken sie alles)
rect(0, 0, W, 1, '#'); rect(0, 0, 1, H, '#')
rect(0, H - 1, W, 1, 'w'); rect(W - 1, 0, 1, H, 'w')
# Schreibstube im Nordosten (x 14–18, z 1–5), Tür in der Westwand
rect(13, 0, 1, 7, 'w'); rect(13, 6, 7, 1, 'w'); put(13, 2, 'd')
for i in (14, 15, 16, 17, 18): put(i, 1, 'b')
put(16, 3, 'h'); put(17, 3, 'h')
rect(14, 4, 5, 2, '~')
# Gang (z 1–2, x 1–12) mit Teppich, Vorhang-Nischen in der Nordmauer
rect(1, 2, 12, 1, '~')
for i in (5, 9, 12): put(i, 0, 'v')
# Südwand des Gangs mit Durchgängen: Küche (x 2), Halle (x 7 und x 11)
rect(1, 3, 12, 1, 'w')
for i in (2, 7, 11): put(i, 3, '.')
# Küche im Westen (x 1–3), Wand bei x 4 mit Tür zur Halle (z 9)
rect(4, 3, 1, 12, 'w'); put(4, 9, '.')
put(1, 5, 'C'); put(3, 5, 'R'); put(3, 6, 'R'); put(1, 11, 'C'); put(3, 12, 'R')
# Halle (x 5–12, z 4–14): Säulen, Tafel, Teppich längs der Ostseite
rect(13, 7, 1, 8, 'w'); put(13, 10, '.')
for (i, j) in [(6, 6), (10, 6), (6, 12), (10, 12)]: put(i, j, 'w')
rect(8, 8, 2, 3, 't')
rect(5, 4, 8, 1, '~'); rect(12, 5, 1, 9, '~')
put(11, 13, 'T')
put(12, 4, 'v')   # Vorhang-Ecke in der Halle, gleich am Bogen zum Gang: hier wartet man auf den Ritter
# Kammer im Osten (x 14–18, z 7–14): Kisten, Vorhang, Durchgang von der Halle
for (i, j) in [(15, 8), (17, 8), (18, 12), (15, 13)]: put(i, j, 'C')
put(18, 9, 'R'); put(18, 10, 'R'); put(14, 14, 'v')
# Ausgang (Küchentür nach draußen) und Start
put(0, 13, 'E'); put(0, 14, 'E'); put(1, 14, 'S')

def walk(c): return c not in '#wbhtCRTd'
# Erreichbarkeit prüfen (Tür als offen gedacht)
def reach(src, door_open):
    seen = {src}; q = deque([src])
    while q:
        i, j = q.popleft()
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x, y = i + a, j + b
            if 0 <= x < W and 0 <= y < H and (x, y) not in seen:
                c = g[y][x]
                if walk(c) or (door_open and c == 'd'):
                    seen.add((x, y)); q.append((x, y))
    return seen
r0 = reach((1, 14), False); r1 = reach((1, 14), True)
assert (14, 3) not in r0, 'Schreibstube darf ohne Schloss nicht erreichbar sein'
assert (15, 4) in r1 and (16, 4) in r1, 'Schreibtisch muss nach dem Öffnen erreichbar sein'
for p in [(12, 2), (2, 2), (11, 2), (5, 0), (9, 0), (12, 0), (16, 10), (14, 14), (12, 4)]: assert p in r0, p
for row in g: print('"' + ''.join(row) + '",')
