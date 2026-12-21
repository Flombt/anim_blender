"""Épreuve en mémoire, réservée à l’instance vierge lancée par verifier.py."""
import json
import sys
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

if not (bpy.app.background and not bpy.data.filepath and "--test-vol-libre" in sys.argv
        and {"--factory-startup", "--offline-mode", "--disable-autoexec"} <= set(sys.argv)):
    raise RuntimeError("Utiliser verifier.py --blender sur une session vierge.")

scene = bpy.context.scene
scene.render.fps = 30
scene.render.fps_base = 1.0
EPS = 1e-5  # Tolérance de calcul uniquement pour les matrices de cet essai.


def new_object(name, data=None):
    item = bpy.data.objects.new(name, data)
    scene.collection.objects.link(item)
    return item


def check(ok, text):
    if not ok:
        raise RuntimeError(text)


base = new_object("SupportEssai")
foot = new_object("ContactEssai")
foot.parent = base
foot.location = (0.25, 0, 0)
cam = new_object("CameraEssai", bpy.data.cameras.new("OptiqueEssai"))
cam.location = (0, 0, 8)
for frame, x in [(1, 0.0), (2, 1.0)]:
    base.location.x = x
    base.rotation_euler.z = x * 0.5
    base.keyframe_insert(data_path="location", index=0, frame=frame)
    base.keyframe_insert(data_path="rotation_euler", index=2, frame=frame)

animation = base.animation_data
action = animation.action
if hasattr(action, "layers"):
    curves = action.layers[0].strips[0].channelbag(animation.action_slot).fcurves
else:
    curves = action.fcurves
curve = curves.find("location", index=0)
check(curve is not None, "Courbe de translation introuvable.")


def sample(k):
    scene.frame_set(1 + k // 4, subframe=(k % 4) / 4.0)
    dg = bpy.context.evaluated_depsgraph_get()
    parent_matrix = base.evaluated_get(dg).matrix_world.copy()
    world = foot.evaluated_get(dg).matrix_world.translation.copy()
    local = parent_matrix.inverted() @ world
    return parent_matrix.translation.x, world, local


def advances(values):
    return all(b - a > EPS for a, b in zip(values, values[1:]))


samples = [sample(k) for k in range(5)]
positions = [item[0] for item in samples]
check(abs(positions[0]) < EPS and abs(positions[-1] - 1) < EPS and advances(positions),
      "Le support doit avancer entre les clés.")
check((samples[-1][1] - samples[0][1]).length > 0.5, "Témoin immobile dans le monde.")
error = max(abs(curve.evaluate(1 + k / 4) - x) for k, x in enumerate(positions))
check(error < EPS, "Courbe et transformation évaluée divergent.")

reference = Vector((0.25, 0.0, 0.0))
drift = max((item[2] - reference).length for item in samples)
check(drift < EPS, "Faux glissement sur le témoin sain.")
foot.location.y += 0.05
delta = (sample(2)[2] - reference).length
check(abs(delta - 0.05) < EPS, "Glissement injecté à mi-image non détecté.")
foot.location.y = 0.0
check((sample(2)[2] - reference).length < EPS, "Contact non restauré.")

original_mode = curve.keyframe_points[0].interpolation
curve.keyframe_points[0].interpolation = 'CONSTANT'
curve.update()
action.update_tag()
held = [sample(k)[0] for k in range(5)]
check(not advances(held) and max(map(abs, held[:4])) < EPS and abs(held[-1] - 1) < EPS,
      "Le palier injecté n’a pas été retrouvé.")
# Relire la clé après update(), qui peut réorganiser les données de la courbe.
curve.keyframe_points[0].interpolation = original_mode
curve.update()
action.update_tag()
check(all(abs(sample(k)[0] - x) < EPS for k, x in enumerate(positions)),
      "La courbe initiale n’a pas été retrouvée.")

# Séparer l’effet d’une seconde action de celui d’une contrainte.
layer_source = new_object("DecalageEssai")
layer_source.location.x = 0.25
for frame in (1, 2):
    layer_source.keyframe_insert(data_path="location", index=0, frame=frame)
track = animation.nla_tracks.new()
track.strips.new("CoucheEssai", 1, layer_source.animation_data.action)
animation.action_blend_type = 'ADD'
target = new_object("CibleEssai")
target.location.x = 0.125
constraint = base.constraints.new('COPY_LOCATION')
constraint.target = target
constraint.use_offset = True
constraint.use_y = constraint.use_z = False
for track_muted, constraint_muted, offset in (
    (False, False, 0.375), (False, True, 0.25), (True, False, 0.125), (True, True, 0.0)
):
    track.mute = track_muted
    constraint.mute = constraint_muted
    for k, x in enumerate(positions):
        actual, _, local = sample(k)
        check(abs(actual - x - offset) < EPS and (local - reference).length < EPS,
              f"Décalage inattendu à {1+k/4} pour une contribution attendue de {offset}.")


def project(x, z):
    return world_to_camera_view(scene, cam, Vector((x, 0, z)))


middle = project(0, 0)
right = project(1, 0)
behind = project(0, 9)
check(abs(middle.x - 0.5) < EPS and abs(middle.y - 0.5) < EPS and
      middle.z > 0 and right.x > middle.x and behind.z < 0, "Projection incorrecte.")
print("VOL_LIBRE_TEST=" + json.dumps({
    "blender": bpy.app.version_string,
    "type": "synthétique en mémoire uniquement",
    "instants": len(samples),
    "derive_locale": round(drift, 9),
    "glissement_detecte_unites_scene": round(delta, 8),
    "erreur_courbe": round(error, 9),
    "action_et_contrainte": True,
    "palier_detecte_et_retabli": True,
    "projection_centre_et_direction": True
}))
