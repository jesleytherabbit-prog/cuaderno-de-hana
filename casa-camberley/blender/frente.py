import sys; sys.path.insert(0,'.')
from lib import *
def fr(n,f,res=520):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    f(); bpy.context.view_layer.update(); pts=[o.matrix_world@Vector(c) for o in bpy.data.objects if o.type=='MESH' for c in o.bound_box]
    a=[min(p[i] for p in pts) for i in range(3)];b=[max(p[i] for p in pts) for i in range(3)]
    area(-2,-3,3,0,0,.4,160,2); area(2.5,-2,1,0,0,.4,45,2,'#dfe8ff')
    cam=bpy.data.cameras.new('c');cam.type='ORTHO';o=bpy.data.objects.new('c',cam);S.collection.objects.link(o);S.camera=o;o.location=((a[0]+b[0])/2,-20,(a[2]+b[2])/2+1.5);o.rotation_euler=(math.radians(90-4.3),0,0);cam.ortho_scale=max(b[0]-a[0],b[2]-a[2])*1.12
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;[x for x in w.node_tree.nodes if x.type=='BACKGROUND'][0].inputs[1].default_value=.7
    r=S.render;r.engine='CYCLES';S.cycles.samples=48;S.cycles.use_denoising=True;r.film_transparent=True;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';r.resolution_x=r.resolution_y=res;S.view_settings.exposure=.3;r.filepath=f'/home/claude/casa3d/out/fr_{n}.png';bpy.ops.render.render(write_still=True)
fr('planta1',lambda:P('potted_plant_01',0,0)); fr('planta2',lambda:P('potted_plant_02',0,0)); fr('helecho',lambda:P('fern_02',0,0,0,0,1,0)); fr('leon',lambda:P('lion_head',0,0)); fr('farol',lambda:P('wooden_lantern_01',0,0)); fr('gnomo',lambda:P('garden_gnome',0,0)); fr('cala',lambda:maceta(0,0,'calathea_orbifolia_01',2,1.3,1.2)); fr('antu',lambda:maceta(0,0,'anthurium_botany_01',2,1.3,1.2)); fr('arbusto',lambda:P('shrub_02',0,0,0,0,1,0))
