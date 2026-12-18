# Faust für die Wachen: Einheiten = Handlänge 1, Handgelenk bei y=0, Finger zeigen nach +y,
# Breite x (Daumen auf -x = rechte Hand), Handfläche Richtung -z. Export ohne Achsentausch.
import bpy, sys, bmesh
out = sys.argv[sys.argv.index('--') + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)
def box(x0, x1, y0, y1, z0, z1, bev):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0+x1)/2, (y0+y1)/2, (z0+z1)/2))
    o = bpy.context.object; o.scale = (x1-x0, y1-y0, z1-z0); bpy.ops.object.transform_apply(scale=True)
    m = o.modifiers.new('b', 'BEVEL'); m.width = bev; m.segments = 2; m.limit_method = 'NONE'
    bpy.ops.object.modifier_apply(modifier='b'); return o
parts = [box(-.29, .29, -.02, .48, -.17, .2, .07)]                       # Handrücken / Mittelhand
for k, x in enumerate((-.21, -.07, .07, .21)):                           # vier eingerollte Finger
    dy = (.0, .02, .01, -.02)[k]
    parts.append(box(x-.066, x+.066, .4+dy, .6+dy, -.18, .19, .055))     # Grundglieder (Knöchelreihe)
    parts.append(box(x-.062, x+.062, .3+dy, .52+dy, -.31, -.12, .05))    # eingeschlagene Fingerspitzen
parts.append(box(-.4, -.25, .06, .36, -.24, .06, .05))                   # Daumenballen an der Seite
parts.append(box(-.33, .03, .3, .44, -.37, -.22, .05))                   # Daumen quer über den Fingern
bpy.ops.object.select_all(action='DESELECT')
for p in parts: p.select_set(True)
bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join()
f = bpy.context.object; f.name = 'Faust'
for p in f.data.polygons: p.use_smooth = False
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', export_yup=False, use_selection=True, export_materials='NONE')
print('FACES', len(f.data.polygons))
