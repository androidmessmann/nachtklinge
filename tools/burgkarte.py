# Karte für Mission 5 „Zurück in die Burg“ (Innenräume, 26×18) – 2. Fassung nach dem Test des Besitzers
# Zeichen: # hohe Außenmauer (Norden/Westen), w niedrige Innenwand (Schnittansicht), ~ Teppich (lautlos rennen),
# v Vorhang-Nische (Versteck), d verschlossene Tür (Dietrich), h Schreibtisch mit den Notizen des Vogts,
# b Bücherregal, t Tisch, T Fackel, F Herdfeuer, C Kiste, R Fass, E Ausgang, S Start
# Räume: Küche (Start, SW) – Speisekammer (W) – Gang mit Ritter (N) – Halle (Mitte) – Wachstube (O) – Schreibstube (NO)
# Zwei Wege in die Schreibstube: Haupttür vom Gang (3 Stifte, Ritter) oder Dienstbotentür aus der Wachstube (4 Stifte)
from collections import deque

W, H = 26, 18
g = [['.'] * W for _ in range(H)]
def put(i, j, c): g[j][i] = c
def rect(i, j, w, h, c):
    for b in range(h):
        for a in range(w): put(i + a, j + b, c)

# Außenmauern: Norden/Westen hoch, Süden/Osten niedrig (sonst verdecken sie alles)
rect(0, 0, W, 1, '#'); rect(0, 0, 1, H, '#')
rect(0, H - 1, W, 1, 'w'); rect(W - 1, 0, 1, H, 'w')

# Gang (z 1–2, x 1–19) mit Teppich, Vorhang-Nischen in der Nordmauer
rect(1, 2, 19, 1, '~')
for i in (4, 9, 14): put(i, 0, 'v')
rect(1, 3, 19, 1, 'w')                 # Südwand des Gangs
put(2, 3, '.')                          # Durchgang Speisekammer → Gang (Westende, wo der Ritter wendet)
put(12, 3, '.')                         # Bogen Halle → Gang

# Schreibstube (x 21–24, z 1–6): Haupttür im Westen, Dienstbotentür im Süden
rect(20, 0, 1, 8, 'w'); put(20, 2, 'd')
rect(16, 7, 9, 1, 'w'); put(22, 7, 'd')
for i in (21, 22, 23, 24): put(i, 1, 'b')
put(22, 4, 'h'); put(23, 4, 'h')
rect(21, 5, 4, 2, '~')
put(24, 6, 'v')                         # Vorhang in der Schreibstube: dort wartet man, wenn jemand nachsieht

# Speisekammer (x 1–5, z 4–9) und Küche (x 1–5, z 11–16)
rect(6, 3, 1, 14, 'w'); put(6, 13, '.')  # Wand Küche/Speisekammer ↔ Halle, Küchentür zur Halle
rect(1, 10, 5, 1, 'w'); put(5, 10, '.')  # Wand Küche ↔ Speisekammer, Durchgang an der Ostecke
for (i, j) in [(1, 5), (4, 6), (1, 8), (2, 9)]: put(i, j, 'C')
for (i, j) in [(5, 4), (5, 5), (1, 9)]: put(i, j, 'R')
put(1, 11, 'F')                          # Herdfeuer: leuchtet die Küche aus, nicht zu löschen
rect(3, 13, 2, 1, 't'); put(5, 16, 'R'); put(1, 12, 'R')

# Halle (x 7–19, z 4–16): Säulen, lange Tafel, Teppich vom Bogen nach Süden
for (i, j) in [(8, 6), (14, 6), (8, 14), (14, 14)]: put(i, j, 'w')
rect(10, 9, 2, 3, 't')
rect(12, 4, 1, 12, '~')
put(13, 4, 'v')                          # Vorhang-Ecke am Bogen zum Gang
put(16, 16, 'T'); put(7, 15, 'T')   # Fackel neben der Küchentür (von Hand löschbar)

# Wachstube (x 17–24, z 8–16): Tür zur Halle bei z 12, Kisten an der Dienstbotentür
rect(16, 8, 1, 9, 'w'); put(16, 12, '.')
for (i, j) in [(20, 8), (24, 8), (18, 10), (24, 14)]: put(i, j, 'C')
for (i, j) in [(17, 16), (24, 16)]: put(i, j, 'R')
rect(20, 12, 2, 2, 't')
put(17, 8, 'v')
put(23, 9, 'T')                          # Fackel neben der Dienstbotentür (von Hand löschbar)

# Ausgang (Küchentür nach draußen) und Start
put(0, 14, 'E'); put(0, 15, 'E'); put(1, 15, 'S')

def walk(c): return c not in '#wbhtCRTdF'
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
r0 = reach((1, 15), False); r1 = reach((1, 15), True)
assert (22, 3) not in r0, 'Schreibstube darf ohne Schloss nicht erreichbar sein'
assert (22, 5) in r1, 'Schreibtisch muss nach dem Öffnen erreichbar sein'
for p in [(19, 2), (22, 8), (2, 2), (4, 0), (9, 0), (14, 0), (13, 4), (17, 8), (2, 6), (18, 5), (23, 12)]: assert p in r0, p
for row in g: print('"' + ''.join(row) + '",')
