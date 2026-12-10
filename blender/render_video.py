import bpy
import os
import math
import sys

OUTPUT_PATH = "output/happy_alphabet_adventure.mp4"
args = sys.argv
if "--" in args:
    extra = args[args.index("--") + 1:]
    if "--output" in extra:
        i = extra.index("--output")
        if i + 1 < len(extra):
            OUTPUT_PATH = extra[i + 1]

scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE_NEXT'
scene.render.resolution_x = 3840
scene.render.resolution_y = 2160
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'FFMPEG'
scene.render.ffmpeg.format = 'MPEG4'
scene.render.ffmpeg.codec = 'H264'
scene.render.ffmpeg.constant_rate_factor = 'MEDIUM'
scene.render.ffmpeg.audio_codec = 'AAC'
scene.render.ffmpeg.audio_mixrate = 48000
scene.render.ffmpeg.audio_bitrate = 320
scene.render.fps = 30
scene.frame_start = 1
scene.frame_end = 9000

world = bpy.data.worlds.new("Sunrise World")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.32, 0.72, 1.0, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.5
scene.world = world

bpy.ops.object.light_add(type='SUN', location=(0, -4, 12))
sun = bpy.context.object
sun.name = "Soft Sunrise Sun"
sun.data.energy = 2.0
sun.rotation_euler = (math.radians(25), 0, math.radians(-35))

bpy.ops.object.light_add(type='AREA', location=(-8, -8, 8))
key = bpy.context.object
key.data.energy = 800
key.data.shape = 'DISK'
key.data.size = 6

bpy.ops.mesh.primitive_plane_add(size=100, location=(0, 0, 0))
ground = bpy.context.object
ground.name = "Rainbow Playground"
mat = bpy.data.materials.new("Green Meadow")
mat.diffuse_color = (0.20, 0.72, 0.30, 1)
mat.use_nodes = True
ground.data.materials.append(mat)

bpy.ops.object.camera_add(location=(0, -18, 8), rotation=(math.radians(72), 0, 0))
camera = bpy.context.object
camera.name = "Main Camera"
camera.data.lens = 35
scene.camera = camera


def make_uv(name, loc, color, scale=1.0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1.0, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.scale = (scale, scale, scale)
    mat = bpy.data.materials.new(name + " Material")
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    obj.data.materials.append(mat)
    return obj

benny = make_uv("Benny the Bear", (-3, 0, 2), (0.55, 0.30, 0.12), 1.25)
benny_overalls = make_uv("Benny Blue Overalls", (-3, 0, 1.15), (0.08, 0.35, 0.75), 1.25)
benny_overalls.scale.z = 0.65
make_uv("Benny Left Ear", (-3.75, -0.05, 3.25), (0.55, 0.30, 0.12), 0.38)
make_uv("Benny Right Ear", (-2.25, -0.05, 3.25), (0.55, 0.30, 0.12), 0.38)

coco = make_uv("Coco the Bunny", (3, 0, 2), (0.96, 0.96, 0.94), 1.12)
coco_dress = make_uv("Coco Yellow Dress", (3, 0, 1.15), (1.0, 0.72, 0.12), 1.15)
coco_dress.scale.z = 0.72
left_ear = make_uv("Coco Left Ear", (2.55, -0.05, 3.8), (1.0, 0.58, 0.72), 0.50)
right_ear = make_uv("Coco Right Ear", (3.45, -0.05, 3.8), (1.0, 0.58, 0.72), 0.50)
left_ear.scale.z = 1.7
right_ear.scale.z = 1.7

bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 5, 1.5))
toto = bpy.context.object
toto.name = "Toto the Train"
toto.scale = (2.2, 1.2, 1.2)
toto_mat = bpy.data.materials.new("Toto Rainbow")
toto_mat.diffuse_color = (0.95, 0.25, 0.20, 1)
toto_mat.use_nodes = True
toto.data.materials.append(toto_mat)

letters = []
def add_letter(letter, frame, x):
    bpy.ops.object.text_add(location=(x, 1.0, 5.0))
    txt = bpy.context.object
    txt.name = "Letter " + letter
    txt.data.body = letter
    txt.data.align_x = 'CENTER'
    txt.data.align_y = 'CENTER'
    txt.data.size = 2.2
    txt.data.extrude = 0.12
    mat = bpy.data.materials.new("Letter " + letter)
    mat.diffuse_color = (1.0, 0.5, 0.05, 1)
    mat.use_nodes = True
    txt.data.materials.append(mat)
    txt.hide_render = True
    txt.hide_viewport = True
    txt.keyframe_insert(data_path="hide_render", frame=1)
    txt.keyframe_insert(data_path="hide_viewport", frame=1)
    txt.hide_render = False
    txt.hide_viewport = False
    txt.keyframe_insert(data_path="hide_render", frame=frame)
    txt.keyframe_insert(data_path="hide_viewport", frame=frame)
    letters.append(txt)

letter_start = 361
for i, letter in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
    add_letter(letter, letter_start + i * 240, (i % 9 - 4) * 2.1)

for obj in [benny, coco, toto]:
    obj.keyframe_insert("location", frame=1)
    for frame in range(30, 9001, 60):
        base_z = obj.location.z
        obj.location.z = base_z + 0.12
        obj.keyframe_insert("location", frame=frame)
        obj.location.z = base_z
        obj.keyframe_insert("location", frame=frame + 15)

camera.location = (0, -18, 8)
camera.keyframe_insert("location", frame=1)
camera.location = (0, -14, 7)
camera.keyframe_insert("location", frame=9000)

os.makedirs(os.path.dirname(OUTPUT_PATH) if os.path.dirname(OUTPUT_PATH) else ".", exist_ok=True)
scene.render.filepath = OUTPUT_PATH
bpy.ops.wm.save_as_mainfile(filepath="happy_alphabet_adventure.blend")
bpy.ops.render.render(animation=True)
print("Rendered to:", OUTPUT_PATH)
