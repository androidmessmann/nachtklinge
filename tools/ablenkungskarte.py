# Karte für Mission 9 „Die Ablenkung“ (28×18) – Rohfassung vom 23.12.2026
# Neue Zeichen: q Pferdebox (nicht begehbar, man sieht hindurch), x Heuhaufen (Versteck), i Winde (Unterstand, Versteck),
# j Fallgitter (begehbar, solange es oben ist). Der Heuwagen steht nicht in der Karte (duo.cart: Felder 3 → 6 → 10, Reihen 3+4).
from collections import deque
W, H = 28, 18
g = [['.'] * W for _ in range(H)]
def put(i, j, c): g[j][i] = c
def row(i, j, s):
    for k, c in enumerate(s): put(i + k, j, c)
def rect(i, j, w, h, c):
    for b in range(h): row(i, j + b, c * w)
rect(0, 0, W, 1, '#'); rect(0, 0, 1, 14, '#'); rect(27, 0, 1, 14, '#')
row(0, 1, '#CCwqqwwqqwwCCw'); row(0, 2, '#xxwqqwxqqwxCCw')      # Stallungen: zwei Pferdeboxen, Stallgasse Reihe 3+4
rect(14, 1, 1, 8, 'w'); row(1, 5, 'w.wwwwwwwwww.w')
row(14, 8, 'wwwGjjGwwwwww'); rect(20, 1, 4, 2, 'Z'); put(21, 3, 'L')  # Glockenhof mit Fallgitter
put(16, 5, 'B'); put(24, 6, 'B'); put(19, 3, 'x'); put(22, 7, 'C'); put(26, 4, 'T'); put(26, 1, 'R'); put(15, 1, 'C')
put(16, 9, 'i')                                                  # Winde im Unterstand
rect(1, 13, 26, 1, 'w'); row(4, 13, 'G..G'); put(11, 13, 'd')    # Hoftor und Seitentür
for p in [(3, 12), (9, 12), (13, 12), (6, 6), (11, 7), (13, 9), (20, 9), (23, 9)]: put(*p, 'x')
put(8, 8, 'W'); put(1, 6, 'R'); put(20, 12, 'T'); put(1, 11, 'T'); put(25, 9, 'C'); put(26, 9, 'C'); put(26, 12, 'R')
rect(0, 14, W, 4, ','); rect(0, 17, W, 1, 'H'); rect(27, 14, 1, 3, 'H'); put(0, 14, 'H')
rect(0, 15, 18, 1, '.'); rect(5, 14, 2, 1, '.'); rect(0, 14, 1, 3, 'H'); put(1, 16, 'S')
put(18, 14, 'E'); put(18, 15, 'E'); put(18, 16, 'E')              # Ausgang im Osten, weg von der Torwache
for p in [(3, 14), (2, 16), (10, 16), (13, 14), (15, 16)]: put(*p, 'B')
rect(19, 14, 8, 3, 'H')
def walk(c, opn=''): return c in '.,BxiLSE' + opn
def reach(src, opn=''):
    seen = {src}; q = deque([src])
    while q:
        i, j = q.popleft()
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x, y = i + a, j + b
            if 0 <= x < W and 0 <= y < H and (x, y) not in seen and walk(g[y][x], opn): seen.add((x, y)); q.append((x, y))
    return seen
r = reach((1, 16)); r2 = reach((1, 16), 'j')
for p in [(11, 12), (11, 14), (5, 3), (9, 3), (12, 3), (16, 9), (18, 9)]: assert p in r, p
for p in [(21, 3), (17, 7), (19, 3)]: assert p in r2 and p not in r, p
if __name__ == '__main__':
    for z in g: print('"' + ''.join(z) + '",')
