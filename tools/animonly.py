"""Aus einem Meshy-GLB nur Knoten + Animation behalten (kein Mesh, keine Textur).
Aufruf: python -I animonly.py eingabe.glb ausgabe.glb"""
import json, struct, sys

src, dst = sys.argv[1], sys.argv[2]
d = open(src, 'rb').read()
L = struct.unpack('<I', d[12:16])[0]
j = json.loads(d[20:20 + L])
B = d[20 + L + 8:]

keep_acc = sorted({s[k] for a in j['animations'] for s in a['samplers'] for k in ('input', 'output')})
acc_map = {old: new for new, old in enumerate(keep_acc)}
keep_bv = sorted({j['accessors'][a]['bufferView'] for a in keep_acc})
bv_map = {old: new for new, old in enumerate(keep_bv)}

out = bytearray()
views = []
for old in keep_bv:
    v = dict(j['bufferViews'][old])
    data = B[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]
    while len(out) % 4:
        out.append(0)
    v['byteOffset'] = len(out)
    v['buffer'] = 0
    v.pop('target', None)
    out += data
    views.append(v)
while len(out) % 4:
    out.append(0)

accs = []
for old in keep_acc:
    a = dict(j['accessors'][old])
    a['bufferView'] = bv_map[a['bufferView']]
    accs.append(a)

nodes = []
for n in j['nodes']:
    n = {k: v for k, v in n.items() if k not in ('mesh', 'skin')}
    nodes.append(n)

anims = []
for a in j['animations']:
    a = json.loads(json.dumps(a))
    for s in a['samplers']:
        s['input'] = acc_map[s['input']]
        s['output'] = acc_map[s['output']]
    anims.append(a)

nj = {'asset': j['asset'], 'scene': j.get('scene', 0), 'scenes': j['scenes'], 'nodes': nodes,
      'animations': anims, 'accessors': accs, 'bufferViews': views,
      'buffers': [{'byteLength': len(out)}]}
js = json.dumps(nj, separators=(',', ':')).encode()
while len(js) % 4:
    js += b' '
total = 12 + 8 + len(js) + 8 + len(out)
open(dst, 'wb').write(b'glTF' + struct.pack('<II', 2, total) + struct.pack('<I', len(js)) + b'JSON' + js
                      + struct.pack('<I', len(out)) + b'BIN\x00' + bytes(out))
print(dst, total, 'Bytes,', [a.get('name') for a in anims])
