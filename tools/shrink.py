"""Meshy-GLB fürs Spiel verkleinern: alle Texturen auf höchstens 1024 px als JPEG,
Normal-/Rauheits-Texturen weglassen (das Spiel nutzt nur die Farbtextur).
Aufruf: python -I shrink.py eingabe.glb ausgabe.glb [max_px]"""
import io, json, struct, sys
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]
MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 1024
d = open(src, 'rb').read()
L = struct.unpack('<I', d[12:16])[0]
j = json.loads(d[20:20 + L])
B = d[20 + L + 8:]

# nur Farbtexturen behalten
for m in j.get('materials', []):
    for k in ('normalTexture', 'occlusionTexture', 'emissiveTexture'):
        m.pop(k, None)
    pbr = m.get('pbrMetallicRoughness', {})
    pbr.pop('metallicRoughnessTexture', None)
used_tex = {m['pbrMetallicRoughness']['baseColorTexture']['index']
            for m in j.get('materials', []) if 'baseColorTexture' in m.get('pbrMetallicRoughness', {})}
used_img = {j['textures'][t]['source'] for t in used_tex}

new_img_data = {}
for i, im in enumerate(j.get('images', [])):
    if i not in used_img:
        continue
    v = j['bufferViews'][im['bufferView']]
    raw = B[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]
    p = Image.open(io.BytesIO(raw)).convert('RGB')
    if max(p.size) > MAX:
        p = p.resize((MAX, MAX * p.height // p.width), Image.LANCZOS)
    o = io.BytesIO()
    p.save(o, 'JPEG', quality=85)
    new_img_data[i] = o.getvalue()

img_views = {im['bufferView'] for im in j.get('images', [])}
out = bytearray()
view_map = {}
views = []
for idx, v in enumerate(j['bufferViews']):
    if idx in img_views:
        continue
    data = B[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]
    while len(out) % 4:
        out.append(0)
    nv = dict(v); nv['byteOffset'] = len(out); nv['buffer'] = 0
    out += data
    view_map[idx] = len(views); views.append(nv)
images = []
img_map = {}
for i, im in enumerate(j.get('images', [])):
    if i not in new_img_data:
        continue
    while len(out) % 4:
        out.append(0)
    views.append({'buffer': 0, 'byteOffset': len(out), 'byteLength': len(new_img_data[i])})
    out += new_img_data[i]
    img_map[i] = len(images)
    images.append({'bufferView': len(views) - 1, 'mimeType': 'image/jpeg'})
while len(out) % 4:
    out.append(0)
for a in j.get('accessors', []):
    if 'bufferView' in a:
        a['bufferView'] = view_map[a['bufferView']]
tex_map = {}
textures = []
for t, tx in enumerate(j.get('textures', [])):
    if t in used_tex:
        tex_map[t] = len(textures)
        tx = dict(tx); tx['source'] = img_map[tx['source']]; textures.append(tx)
for m in j.get('materials', []):
    bt = m.get('pbrMetallicRoughness', {}).get('baseColorTexture')
    if bt:
        bt['index'] = tex_map[bt['index']]
j['bufferViews'] = views
j['images'] = images
j['textures'] = textures
j['buffers'] = [{'byteLength': len(out)}]
js = json.dumps(j, separators=(',', ':')).encode()
while len(js) % 4:
    js += b' '
total = 12 + 8 + len(js) + 8 + len(out)
open(dst, 'wb').write(b'glTF' + struct.pack('<II', 2, total) + struct.pack('<I', len(js)) + b'JSON' + js
                      + struct.pack('<I', len(out)) + b'BIN\x00' + bytes(out))
print(dst, total, 'Bytes,', len(images), 'Textur(en),', [a.get('name') for a in j.get('animations', [])])
