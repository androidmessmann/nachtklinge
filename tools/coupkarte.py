# Karten für Mission 10 „Die Schatzkammer“ (drei Kapitel, 24.12.2026)
# Zeichen: a Wasser (Ryn/Bram schwimmen, stillhalten = getaucht), v Nische mit Vorhang (Versteck), o Säule, d Tür,
# i Kurbel im Alkoven (Versteck), c Zelle, h Sockel mit dem Diadem, E Ausgang, S Start
from collections import deque
K1 = """
##########################
#RR....v....w..CC..v....E#
#..........tw...........E#
#....oo.....w..o....o...E#
#....oo.................##
#v..........w..o....o...v#
#.......CC..w...........C#
#T......CC.vw.v.......CCR#
#wwwwww.wwwwwwwwwwwww.www#
#v.......v.......v......v#
#........................#
#R..........C...........C#
#aaaaaaaaaaaaaaaaaaaaaaaa#
Saaaaaaaaaaaaaaaaaaaaaaaa#
##########################"""
K2 = """
############################
#v.........wv.~.vw....EE...#
#.........vw..~..w.........#
#....tt....d..~..w..o...o..#
#....tt....w..~..w........v#
#v...tt....wv.~..wv........#
#....tt....w..~..w.........#
#....tt...vw..~.vw..o...o..#
#....tt....w..~..w.........#
#v...tt....w..~..w........v#
#....tt....w..~..w.........#
#..........wv.~..w..o...o..#
#.........vw..~.vw.........#
#v.........w..~..w.........#
#..........w..~..d.........#
#S........vwv.~..wv.......v#
#..........w..~..w.........#
############################"""
K3 = """
########################
#CR........hh........RC#
#C....................C#
#......................#
#....o....o..o....o....#
#......................#
#...o....o....o....o...#
#......................#
#.....o....o....o......#
#......................#
#......................#
#wwwwwwwwwwdwwwwwwwwwww#
#wwwwwwwwwv.wwwwwvwwwcc#
#v.....................#
#i....................v#
#......................#
#......................#
#S.......vR......vC...v#
########################"""
def rows(s): return s.strip('\n').split('\n')
def fix(r):
    w = max(map(len, r)); assert all(len(x) == w for x in r), [(k, len(x)) for k, x in enumerate(r)]; return r
M1, M2, M3 = fix(rows(K1)), fix(rows(K2)), fix(rows(K3))
def reach(m, src, opn=''):
    seen = {src}; q = deque([src])
    while q:
        i, j = q.popleft()
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x, y = i + a, j + b
            if 0 <= y < len(m) and 0 <= x < len(m[0]) and (x, y) not in seen and m[y][x] in '.~avxiSE' + opn: seen.add((x, y)); q.append((x, y))
    return seen
def free(m, src, pts, opn=''):
    r = reach(m, src, opn)
    for p in pts: assert p in r, (p, m[p[1]][p[0]])
    return r
def niches(m, r):
    for j, z in enumerate(m):
        for i, c in enumerate(z):
            if c == 'v': assert (i, j) in r, ('Nische zu', i, j)
niches(M1, free(M1, (0, 13), [(24, 1), (24, 3), (7, 1), (13, 4)]))
r = free(M2, (1, 15), [(10, 3)]); assert (12, 3) not in r
r = free(M2, (1, 15), [(12, 3), (16, 14), (22, 1)], 'd'); niches(M2, r)
r = free(M3, (1, 17), [(11, 12), (1, 14), (21, 13)]); assert (11, 9) not in r
niches(M3, free(M3, (1, 17), [(11, 2), (12, 2)], 'd'))
if __name__ == '__main__':
    for m in (M1, M2, M3): print(' map:[\n' + ',\n'.join('"' + z + '"' for z in m) + '],')
