"""Bewegung einer Meshy-Figur auf eine andere übertragen (spart 8 Credits je Clip).
Alle Meshy-Skelette haben dieselben Knochennamen, aber jeder Knochen ist anders verdreht. Deshalb wird die
Drehung im Weltraum gegenüber der Bindepose der Quelle genommen und auf die Bindepose des Ziels gelegt.
Aufruf: python -I retarget.py clip.glb quellfigur.glb zielfigur.glb ausgabe.glb [von bis]
von/bis (0..1): nur diesen Ausschnitt nehmen und vor und zurück laufen lassen (ruhige Schleife).
(clip.glb darf eine reine Bewegungsdatei aus animonly.py sein; Ausgabe ebenfalls ohne Mesh)"""
import json, math, struct, sys

F = {5126: ('f', 4), 5123: ('H', 2), 5125: ('I', 4), 5121: ('B', 1)}
N = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}


def load(f):
    d = open(f, 'rb').read()
    n = struct.unpack('<I', d[12:16])[0]
    return json.loads(d[20:20 + n]), d[28 + n:]


def acc(j, B, i):
    a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]
    c, s = F[a['componentType']]; w = N[a['type']]
    o = v.get('byteOffset', 0) + a.get('byteOffset', 0); st = v.get('byteStride', w * s)
    return [struct.unpack_from('<%d%s' % (w, c), B, o + k * st) for k in range(a['count'])]


def mul(a, b):
    ax, ay, az, aw = a; bx, by, bz, bw = b
    return (aw * bx + ax * bw + ay * bz - az * by, aw * by - ax * bz + ay * bw + az * bx,
            aw * bz + ax * by - ay * bx + az * bw, aw * bw - ax * bx - ay * by - az * bz)


def inv(q): return (-q[0], -q[1], -q[2], q[3])


def norm(q):
    l = math.sqrt(sum(c * c for c in q)); return tuple(c / l for c in q)


def quat(m):  # 3x3 (Zeilen) -> Quaternion
    t = m[0][0] + m[1][1] + m[2][2]
    if t > 0:
        s = math.sqrt(t + 1) * 2
        return norm(((m[2][1] - m[1][2]) / s, (m[0][2] - m[2][0]) / s, (m[1][0] - m[0][1]) / s, s / 4))
    i = max(range(3), key=lambda k: m[k][k]); k, l = (i + 1) % 3, (i + 2) % 3
    s = math.sqrt(max(1e-12, 1 + m[i][i] - m[k][k] - m[l][l])) * 2
    q = [0, 0, 0, (m[l][k] - m[k][l]) / s]
    q[i] = s / 4; q[k] = (m[k][i] + m[i][k]) / s; q[l] = (m[l][i] + m[i][l]) / s
    return norm(q)


def bind(j, B):
    """Weltdrehung und Hüfthöhe jedes Knochens in der Bindepose"""
    s = j['skins'][0]; W = {}; H = 0
    for n, m in zip(s['joints'], acc(j, B, s['inverseBindMatrices'])):
        R = [[m[c * 4 + r] for c in range(3)] for r in range(3)]       # inverse Drehung (mit Maßstab)
        sc = math.sqrt(sum(R[r][0] ** 2 for r in range(3)))
        W[j['nodes'][n]['name']] = inv(quat([[x / sc for x in r] for r in R]))
        if j['nodes'][n]['name'] == 'Hips':
            t = m[12:15]; H = -sum(R[r][1] * t[r] for r in range(3)) / sc ** 2
    return W, H


def main():
    cj, cB = load(sys.argv[1]); sj, sB = load(sys.argv[2]); tj, tB = load(sys.argv[3])
    BS, hs = bind(sj, sB); BT, ht = bind(tj, tB)
    name = lambda j, i: j['nodes'][i].get('name')
    par = {name(tj, c): name(tj, i) for i, n in enumerate(tj['nodes']) for c in n.get('children', [])}
    a = cj['animations'][0]; rot = {}; hips = times = None
    for ch in a['channels']:
        s = a['samplers'][ch['sampler']]; nm = name(cj, ch['target']['node'])
        if ch['target']['path'] == 'rotation':
            rot[nm] = acc(cj, cB, s['output'])
            if times is None or len(rot[nm]) > len(times): times = [x[0] for x in acc(cj, cB, s['input'])]
        elif ch['target']['path'] == 'translation' and nm == 'Hips':
            hips = acc(cj, cB, s['output'])
    n = len(times); out = {b: [] for b in BT if b in rot}

    def world(b, k, memo):  # Weltdrehung der Quelle im Bild k
        if b not in rot: return world(par[b], k, memo) if b in par and par[b] in BS else (0, 0, 0, 1)
        if b not in memo:
            q = rot[b][min(k, len(rot[b]) - 1)]
            memo[b] = mul(world(par[b], k, memo), q) if par.get(b) in BS else q
        return memo[b]
    for k in range(n):
        ms = {}; mt = {}

        def target(b):
            if b not in mt: mt[b] = norm(mul(mul(world(b, k, ms), inv(BS[b])), BT[b]))
            return mt[b]
        for b in out:
            p = par.get(b); q = target(b)
            q = mul(inv(target(p)), q) if p in BT else q
            if out[b] and sum(x * y for x, y in zip(q, out[b][-1])) < 0: q = tuple(-x for x in q)
            out[b].append(q)
    f = ht / hs
    # waagerechte Drift herausnehmen (Clips ohne „_inplace“ laufen sonst davon)
    x0, z0 = hips[0][0], hips[0][2]; dx = (hips[-1][0] - x0) / max(1, n - 1); dz = (hips[-1][2] - z0) / max(1, n - 1)
    hp = [((h[0] - dx * i) * f, h[1] * f, (h[2] - dz * i) * f) for i, h in enumerate(hips)]
    if len(sys.argv) > 6:
        a0, a1 = (round(float(v) * (n - 1)) for v in sys.argv[5:7]); ix = list(range(a0, a1 + 1)); ix += ix[-2::-1]
        out = {b: [r[i] for i in ix] for b, r in out.items()}; hp = [hp[i] for i in ix]
        st = (times[-1] - times[0]) / (n - 1); times = [i * st for i in range(len(ix))]; n = len(ix)
    buf = bytearray(); views = []; accs = []

    def put(rows, typ):
        views.append({'buffer': 0, 'byteOffset': len(buf), 'byteLength': len(rows) * N[typ] * 4})
        for r in rows: buf.extend(struct.pack('<%df' % N[typ], *r))
        e = {'bufferView': len(views) - 1, 'componentType': 5126, 'count': len(rows), 'type': typ}
        if typ == 'SCALAR': e['min'] = [rows[0][0]]; e['max'] = [rows[-1][0]]
        accs.append(e); return len(accs) - 1
    ti = put([(t,) for t in times], 'SCALAR'); idx = {name(tj, i): i for i in range(len(tj['nodes']))}
    sam = []; chs = []
    for b, rows in [(b, r) for b, r in out.items()] + [('Hips', hp)]:
        pos = rows is hp; sam.append({'input': ti, 'output': put(rows, 'VEC3' if pos else 'VEC4'), 'interpolation': 'LINEAR'})
        chs.append({'sampler': len(sam) - 1, 'target': {'node': idx[b], 'path': 'translation' if pos else 'rotation'}})
    nodes = [{k: v for k, v in x.items() if k not in ('mesh', 'skin')} for x in tj['nodes']]
    nj = {'asset': tj['asset'], 'scene': tj.get('scene', 0), 'scenes': tj['scenes'], 'nodes': nodes, 'accessors': accs, 'bufferViews': views,
          'animations': [{'name': a.get('name', 'clip'), 'channels': chs, 'samplers': sam}], 'buffers': [{'byteLength': len(buf)}]}
    js = json.dumps(nj, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4)
    open(sys.argv[4], 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(js) + len(buf)) + struct.pack('<I', len(js)) + b'JSON' + js
                                  + struct.pack('<I', len(buf)) + b'BIN\x00' + bytes(buf))
    print(sys.argv[4], n, 'Bilder', len(out), 'Knochen, Hüfthöhe x%.2f' % f)


main()
