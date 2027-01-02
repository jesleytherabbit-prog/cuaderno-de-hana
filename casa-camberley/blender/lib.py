import bpy,glob,os,math,random,json,sys
from mathutils import Vector,Matrix
A='/home/claude/assets/'; C='/home/claude/codes/'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; R=random.Random(7)
_m={}; _g={}; PINS={}
def nodes(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; n.clear()
    o=n.new('ShaderNodeOutputMaterial'); b=n.new('ShaderNodeBsdfPrincipled'); m.node_tree.links.new(b.outputs[0],o.inputs[0]); return m,n,m.node_tree.links,b
def col(c,rough=.6,metal=0,key=None):
    k=('c',tuple(c),rough,metal)
    if k not in _m:
        m,n,l,b=nodes('col'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; _m[k]=m
    return _m[k]
def hx(h): 
    h=h.lstrip('#'); return tuple(((int(h[i:i+2],16)/255)**2.2) for i in (0,2,4))
def H(h,rough=.6,metal=0): return col(hx(h),rough,metal)
def emis(h,s=4):
    k=('e',h,s)
    if k not in _m:
        m,n,l,b=nodes('em'); b.inputs['Emission Color'].default_value=(*hx(h),1); b.inputs['Emission Strength'].default_value=s; b.inputs['Base Color'].default_value=(*hx(h),1); _m[k]=m
    return _m[k]
def glass(h,alpha=.25,rough=.05,em=0):
    k=('g',h,alpha,rough,em)
    if k not in _m:
        m,n,l,b=nodes('gl'); b.inputs['Base Color'].default_value=(*hx(h),1); b.inputs['Alpha'].default_value=alpha; b.inputs['Roughness'].default_value=rough
        if em: b.inputs['Emission Color'].default_value=(*hx(h),1); b.inputs['Emission Strength'].default_value=em
        _m[k]=m
    return _m[k]
def tex(name,size=1.5,tint=None,mix=.6,rough=None,rot=0,bump=.4):
    k=('t',name,size,tint,mix,rough,rot)
    if k in _m: return _m[k]
    d=[x for x in glob.glob(A+'t-*/'+name+'/1k') ][0]; fs=os.listdir(d)
    f=lambda s:[d+'/'+x for x in fs if s in x.lower() and x.endswith(('jpg','png'))]
    m,n,l,b=nodes(name); tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); l.new(tc.outputs['Object'],mp.inputs[0])
    mp.inputs['Scale'].default_value=(1/size,)*3; mp.inputs['Rotation'].default_value=(0,0,math.radians(rot))
    def im(p,data=False):
        t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(p,check_existing=True); t.projection='BOX'; t.projection_blend=.1
        if data: t.image.colorspace_settings.name='Non-Color'
        l.new(mp.outputs[0],t.inputs[0]); return t
    c=(f('_diff') or f('_col') or f('_color'))[0]; t=im(c); out=t.outputs[0]
    if tint:
        mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY' if mix>=1 else 'MIX'; mx.inputs[0].default_value=min(mix,1)
        l.new(out,mx.inputs[6]); mx.inputs[7].default_value=(*hx(tint),1); out=mx.outputs[2]
    l.new(out,b.inputs['Base Color'])
    if rough is not None: b.inputs['Roughness'].default_value=rough
    else: b.inputs['Roughness'].default_value=.6
    if bump:
        bw=n.new('ShaderNodeBump'); bw.inputs['Strength'].default_value=bump; bw.inputs['Distance'].default_value=.01; l.new(t.outputs[0],bw.inputs['Height']); l.new(bw.outputs[0],b.inputs['Normal'])
    _m[k]=m; return m
def obj(verts,faces,mat,name='o',smooth=False,bev=0,uv=None):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update(); o=bpy.data.objects.new(name,me); S.collection.objects.link(o)
    if mat: me.materials.append(mat)
    if smooth:
        for p in me.polygons: p.use_smooth=True
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'
    return o
def box(x0,y0,z0,x1,y1,z1,mat,bev=0,rot=0,name='box'):
    # coords locales = metros, centrado en la base
    cx,cy=(x0+x1)/2,(y0+y1)/2; a,b=abs(x1-x0)/2,abs(y1-y0)/2; h=z1-z0
    v=[(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0),(-a,-b,h),(a,-b,h),(a,b,h),(-a,b,h)]
    o=obj(v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat,name,bev=bev); o.location=(cx,cy,z0); o.rotation_euler[2]=math.radians(rot); return o
def lathe(x,y,z,prof,mat,n=20,rotx=0,rotz=0,s=1):
    v=[];f=[]
    for r,h in prof:
        for i in range(n): a=2*math.pi*i/n; v.append((r*s*math.cos(a),r*s*math.sin(a),h*s))
    for j in range(len(prof)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    f.append(tuple(range(n))[::-1]); f.append(tuple(range((len(prof)-1)*n,len(prof)*n)))
    o=obj(v,f,mat,'lathe'); 
    for p in o.data.polygons[:-2]: p.use_smooth=True
    o.location=(x,y,z); o.rotation_euler=(math.radians(rotx),0,math.radians(rotz)); return o
def cyl(x,y,z,r,h,mat,n=20,rotx=0,rotz=0): return lathe(x,y,z,[(r,0),(r,h)],mat,n,rotx,rotz)
_ico={}
def ball(x,y,z,r,mat,sz=1,sub=2,sx=1,sy=1,rot=0):
    k=(sub,mat.name)
    if k not in _ico:
        bpy.ops.mesh.primitive_ico_sphere_add(radius=1,subdivisions=sub); o=bpy.context.object; me=o.data; bpy.data.objects.remove(o); me.materials.append(mat)
        for p in me.polygons: p.use_smooth=True
        _ico[k]=me
    me=_ico[k]
    if sub>=3: me=me.copy(); me.transform(Matrix.Scale(r,4)); esc=1
    else: esc=r
    o=bpy.data.objects.new('ball',me); S.collection.objects.link(o); o.location=(x,y,z); o.scale=(sx*esc,sy*esc,sz*esc); o.rotation_euler[2]=math.radians(rot); return o
def load(name):
    if name in _g: return _g[name]
    f=glob.glob(A+'*/'+name+'/1k/*.gltf')[0]; before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); bpy.context.view_layer.update()
    new=[o for o in bpy.data.objects if o not in before]; r=[(o.data,o.matrix_world.copy()) for o in new if o.type=='MESH']
    for o in new: bpy.data.objects.remove(o)
    _g[name]=r; return r
def P(name,x,y,rot=0,z=0,s=1,pick=None,mat=None,tint=None,sz=None):
    parts=load(name); 
    if pick is not None: parts=[parts[pick%len(parts)]]
    pts=[mw@v.co for me,mw in parts for v in (list(me.vertices)[::(1 if len(me.vertices)<4000 else 29)])]
    cx=(min(p.x for p in pts)+max(p.x for p in pts))/2; cy=(min(p.y for p in pts)+max(p.y for p in pts))/2
    hang=max(p.z for p in pts)<.05; zb=max(p.z for p in pts) if hang else min(p.z for p in pts)
    if name.startswith(('fancy_pic','hanging_pic','ornate')): zb=0
    sc=Matrix.Diagonal((s,s,sz or s,1))
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rot),4,'Z')@sc@Matrix.Translation((-cx,-cy,-zb)); out=[]
    for me,mw in parts:
        if mat or tint:
            me=me.copy()
            if mat: me.materials.clear(); me.materials.append(mat)
        o=bpy.data.objects.new(name,me); S.collection.objects.link(o); o.matrix_world=M@mw; out.append(o)
    return out
def light(x,y,z,e=60,c='#ffd9a0',r=.12):
    l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=hx(c); l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); o.location=(x,y,z); o.visible_glossy=False; S.collection.objects.link(o)
def area(x,y,z,tx,ty,tz,e,size,c='#fff1dc'):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=hx(c); o=bpy.data.objects.new('a',l); o.location=(x,y,z); o.rotation_euler=(Vector((tx,ty,tz))-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
def pin(k,x,y,z): PINS[k]=(x,y,z)
# ---- arquitectura
WHITE=lambda:H('#f3ead9',.7)
def piso(W,D,mat,base='#8a6a4a'):
    box(0,0,-.06,W,D,0,mat); box(-.16,0,-.3,W,D+.16,-.06,H(base,.7),.01)
def pared(eje,W,D,hgt,mat,aberturas=(),zoc=None,zh=.95,corn='#f3ead9'):
    """eje 'x': pared del fondo (y=D). eje 'y': pared izquierda (x=0). aberturas: (pos,ancho,z0,z1,tipo)"""
    L=W if eje=='x' else D; t=.14
    def seg(a,b,z0,z1,m,off=0,th=t):
        if b-a<.005 or z1-z0<.005: return
        if eje=='x': box(a,D-off,z0,b,D+th,z1,m)
        else: box(-th,a,z0,off,b,z1,m)
    cuts=sorted(aberturas); x=0
    for (p,w,z0,z1,k) in cuts:
        a,b=p-w/2,p+w/2; seg(x,a,0,hgt,mat); seg(a,b,0,z0,mat); seg(a,b,z1,hgt,mat); x=b
    seg(x,L,0,hgt,mat)
    def franja(z0,z1,m,off):
        x=0
        for (p,w,a0,a1,k) in cuts:
            if a0<z1 and a1>z0: seg(x,p-w/2-.06,z0,z1,m,off,0); x=p+w/2+.06
        seg(x,L,z0,z1,m,off,0)
    if eje=='x': box(-.152,D-.001,0,-.001,D+.152,hgt+.019,H(corn))
    if zoc: franja(0,zh,zoc,.025); franja(zh,zh+.05,H(corn),.05)
    franja(0,.13,H(corn),.04); seg(-.006,L+.006,hgt-.1-(.003 if eje=='y' else 0),hgt+(.02 if eje=='x' else .024),H(corn),.07,t+.012)
    fr=H(corn,.5)
    for (p,w,z0,z1,k) in cuts:
        a,b=p-w/2,p+w/2
        for (q0,q1,h0,h1) in ((a-.07,a+.004,z0,z1-.004),(b-.004,b+.07,z0,z1-.004),(a-.075,b+.075,z1-.006,z1+.085)): seg(q0,q1,h0,h1,fr,.05,.004)
        if k=='v':
            seg(a-.1,b+.1,z0-.05,z0+.014,fr,.14,.02); 
            n=max(2,round(w/.55)); mz=max(2,round((z1-z0)/.6))
            for i in range(1,n): seg(a+w*i/n-.018,a+w*i/n+.018,z0,z1,fr,-.03,.07)
            for i in range(1,mz): h=z0+(z1-z0)*i/mz; seg(a,b,h-.018,h+.018,fr,-.03,.07)
            seg(a,b,z0,z1,glass('#dff0f5',.35,.1,.9),-.05,.06)
        elif k.startswith('p'):
            m=tex('walnut_veneer',1.2,'#6a3f22',.45) if k=='p' else H(k[1:],.5)
            seg(a,b,z0,z1,m,-.03,.09)
            for (u0,u1) in ((.12,.46),(.54,.92)):
                h0,h1=z0+(z1-z0)*u0,z0+(z1-z0)*u1
                for (q0,q1) in ((a+.12,(a+b)/2-.05),((a+b)/2+.05,b-.12)): seg(q0,q1,h0,h1,m,-.01,.03)
            if eje=='x': ball(b-.08,D-.05,z0+1,.035,H('#c9a24a',.3,1))
            else: ball(.05,a+.08,z0+1,.035,H('#c9a24a',.3,1))
def cortina(eje,pos,W,D,z0,z1,mat,w=.5):
    n=40; v=[];f=[]
    for i in range(n+1):
        u=-w/2+w*i/n; d=.1+.045*math.sin(i*1.25)
        for z,k in ((z1,1),((z0+z1)/2,.88),(z0,1.1)): v.append((pos+u*k,D-d,z) if eje=='x' else (d,pos+u*k,z))
    for i in range(n):
        for j in range(2): a=i*3+j; f.append((a,a+1,a+4,a+3))
    return obj(v,f,mat,'cort',True)
def barral(eje,p0,p1,W,D,z):
    c=H('#c9a24a',.3,1)
    if eje=='x': cyl(p0,D-.1,z,.02,p1-p0,c,10,90,90)
    else: cyl(.1,p1,z,.02,p1-p0,c,10,90,0)
LIB=['#7c2d2a','#274b46','#c59a3f','#3a3f63','#8b5a3c','#566b3a','#a8763e','#5a2f4a','#d8c7a0','#2f3b2f','#9c4a32','#45607a']
def libros(x,y,z,L,rot=0,hmax=.3,dens=1,eje='x'):
    """fila de libros de largo L que arranca en x,y; eje x o y"""
    u=0; 
    while u<L-.05:
        w=R.uniform(.025,.06); h=R.uniform(.19,hmax); d=R.uniform(.15,.21)
        if R.random()>dens: u+=R.uniform(.06,.2); continue
        m=H(R.choice(LIB),.55)
        if eje=='x': box(x+u,y-d,z,x+u+w-.003,y,z+h,m)
        else: box(x,y+u,z,x+d,y+u+w-.003,z+h,m)
        u+=w
def frasco(x,y,z,k=None,s=1,h=None,em=0):
    h=h or R.choice(['#7fb39a','#b98ac9','#d99a3c','#c2504a','#5c8fb5','#a9b84c','#e0c45a']); k=k if k is not None else R.randrange(4)
    pr=[[(.03,0),(.045,.02),(.045,.09),(.018,.12),(.018,.15)],[(.035,0),(.035,.13),(.02,.145),(.02,.165)],[(.02,0),(.055,.04),(.05,.08),(.015,.12),(.015,.17)],[(.05,0),(.055,.06),(.04,.1),(.025,.11),(.03,.13)]][k]
    lathe(x,y,z,pr,glass(h,.78,.08,em),14,s=s); t=pr[-1]; lathe(x,y,z+t[1]*s,[(t[0]*.95,0),(t[0]*.8,.03)],H('#a87f52',.9),10,s=s)
def estante(eje,a,b,W,D,hgt,n,que='libros',mat=None,prof=.3,z0=.1,dens=.93):
    m=mat or tex('walnut_veneer',1.4,'#5f3a20',.5)
    def bx(u0,u1,d0,d1,h0,h1,mm=m):
        if eje=='x': box(u0,D-d1,h0,u1,D-d0,h1,mm)
        else: box(d0,u0,h0,d1,u1,h1,mm)
    bx(a,b,.02,.04,0,hgt)
    mod=max(1,round((b-a)/1.1)); 
    for i in range(mod+1): u=a+(b-a)*i/mod; bx(u-.02,u+.02,.02,prof,0,hgt)
    bx(a-.05,b+.05,.02,prof+.05,hgt,hgt+.07); bx(a,b,.02,prof,0,z0)
    for j in range(n):
        z=z0+(hgt-z0)*j/n; bx(a,b,.02,prof,z,z+.025)
        for i in range(mod):
            u=a+(b-a)*i/mod+.03; L=(b-a)/mod-.06
            if que=='libros' or (que=='mixto' and R.random()<.55):
                if eje=='x': libros(u,D-.06,z+.025,L,hmax=min(.32,(hgt-z0)/n-.06),dens=dens)
                else: libros(.06,u,z+.025,L,hmax=min(.32,(hgt-z0)/n-.06),dens=dens,eje='y')
            else:
                t=u+.07
                while t<u+L-.03:
                    d=.17+R.uniform(-.04,.04); s=R.uniform(.9,1.4)
                    (frasco(t,D-d,z+.025,s=s) if eje=='x' else frasco(d,t,z+.025,s=s)); t+=R.uniform(.11,.19)
def cama(x,y,w,l,rot,tela,sab,almo,marco=None,cab=1.1,arrug=.05,colch=.5,pies=True):
    """cabecera hacia +y local"""
    col0=set(bpy.data.objects); m=marco or tex('walnut_veneer',1.2,'#8a5a34',.45)
    if pies:
        box(-w/2-.05,-l/2-.05,.12,w/2+.05,l/2+.05,.3,m,.02); box(-w/2-.08,l/2,0,w/2+.08,l/2+.08,cab,m,.03)
        for sx in(-1,1):
            for sy in(-1,1): box(sx*(w/2-.02)-.04,sy*(l/2-.02)-.04,0,sx*(w/2-.02)+.04,sy*(l/2-.02)+.04,.14,m)
        zb=.3
    else: zb=.02
    box(-w/2,-l/2,zb,w/2,l/2,zb+colch*.45,sab,.06); zt=zb+colch*.45
    n=46; v=[];f=[]; ph=[R.uniform(0,6) for _ in range(6)]
    yl=l*.66
    for i in range(n+1):
        for j in range(n+1):
            px=-w/2-.16+(w+.32)*i/n; py=-l/2-.1+(yl+.1)*j/n; e=max(0,abs(px)-w/2+.02); e2=max(0,-l/2-py+.02)
            z=zt+.09-(e*2.1)-(e2*2.3)+arrug*(.5*math.sin(px*5+ph[0]+py*3)+.35*math.sin(py*9+ph[1]+px*2)+.25*math.sin(px*13+py*7+ph[2]))*(.35 if e or e2 else 1)
            v.append((px,py,z))
    for i in range(n):
        for j in range(n): a=i*(n+1)+j; f.append((a,a+n+1,a+n+2,a+1))
    o=obj(v,f,tela,'edredon',True); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.05
    box(-w/2-.06,-l/2+yl-.3,zt+.06,w/2+.06,-l/2+yl+.06,zt+.13,sab,.03)
    k=2 if w>1.2 else 1
    for i in range(k):
        px=(i-(k-1)/2)*w/2*.98; b=ball(px,l/2-.32,zt+.11,.36,almo,sz=.3,sx=min(1,w/k/.8),sy=.62,sub=3); b.rotation_euler[0]=.25
    T=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(rot),4,'Z'); bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-col0: o.matrix_world=T@o.matrix_world
def cuadro(eje,u,z,w,h,img,W,D,marco='#b08a3e',paspartu=True):
    m,n,l,b=nodes('img'); t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img,check_existing=True); l.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.5
    f=.05
    if eje=='x': box(u-w/2-f,D-.05,z-h/2-f,u+w/2+f,D-.005,z+h/2+f,H(marco,.4,.4),.008); vs=[(u-w/2,D-.055,z-h/2),(u+w/2,D-.055,z-h/2),(u+w/2,D-.055,z+h/2),(u-w/2,D-.055,z+h/2)]
    else: box(.005,u-w/2-f,z-h/2-f,.05,u+w/2+f,z+h/2+f,H(marco,.4,.4),.008); vs=[(.055,u-w/2,z-h/2),(.055,u+w/2,z-h/2),(.055,u+w/2,z+h/2),(.055,u-w/2,z+h/2)]
    o=obj(vs,[(0,1,2,3)],m,'cuadro'); uv=o.data.uv_layers.new()
    iw,ih=t.image.size; ar=(w/h)/(iw/ih); ax=min(1,ar); ay=min(1,1/ar); 
    for i,(a,c) in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=(.5+(a-.5)*ax,.5+(c-.5)*ay)
def alfombra(x0,y0,x1,y1,mat,borde=None,z=.012,rot=0):
    if borde: box(x0,y0,0,x1,y1,z,borde,.004,rot); box(x0+.12,y0+.12,0,x1-.12,y1-.12,z+.005,mat,.004,rot)
    else: box(x0,y0,0,x1,y1,z,mat,.004,rot)
def vela(x,y,z,h=.14,e=2.2,flota=False):
    h*=1.7; cyl(x,y,z,.036,h,H('#f3e7cf',.5),12); ball(x,y,z+h+.04,.022,emis('#ffb650',30),sz=1.9,sub=2); light(x,y,z+h+.06,e,'#ffb35a',.03)
def gato(x,y,z,rot,s=1.25):
    return   # Isis es una foto recortada que se pega en la pagina
    m,n,l,b=nodes('bengal'); tc=n.new('ShaderNodeTexCoord'); vo=n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=52; r=n.new('ShaderNodeValToRGB')
    l.new(tc.outputs['Object'],vo.inputs['Vector']); l.new(vo.outputs['Distance'],r.inputs[0]); r.color_ramp.elements[0].color=(*hx('#5a3216'),1); r.color_ramp.elements[0].position=.24; r.color_ramp.elements[1].color=(*hx('#cf9250'),1); r.color_ramp.elements[1].position=.4
    l.new(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.85; return P('concrete_cat_statue',x,y,rot,z,s,mat=m)
def zapatos(x,y,s,h,rot=0):
    for d in(-.062,.062):
        q=math.radians(rot); px,py=x+d*s*math.cos(q),y+d*s*math.sin(q)
        o=ball(0,0,0,.1,H(h,.5),sub=3); o.scale=(.45*s,1.35*s,.42*s); o.location=(px,py,.035*s); o.rotation_euler[2]=q
        o=ball(0,0,0,.055,H(h,.5),sub=3); o.scale=(.78*s,1.05*s,.62*s); o.location=(px-math.sin(q)*.07*s,py+math.cos(q)*.07*s,.05*s); o.rotation_euler[2]=q
def maceta(x,y,planta=None,pick=0,s=1,ps=1,z=0):
    P('planter_pot_clay',x,y,R.randrange(360),z,s)
    if planta: P(planta,x,y,R.randrange(360),z+.17*s,ps,pick)
def faroles(pts,sag=.25,n=9,h='#ffcf7a'):
    a,b=Vector(pts[0]),Vector(pts[1]); pr=None
    for i in range(n+1):
        t=i/n; p=a.lerp(b,t); p.z-=sag*4*t*(1-t); ball(p.x,p.y,p.z-.03,.022,emis(h,9),sub=2)
def colgante(x,y,z,techo,r=.17,e=45):
    cyl(x,y,z+r,.008,techo-z-r,H('#2c2a2b',.45,.8),6); lathe(x,y,z+r*.72,[(r*.72,0),(r*.5,.05),(.03,.09)],H('#c9a24a',.3,1)); ball(x,y,z,r,emis('#ffe3ae',3.2),sub=3); light(x,y,z-r-.08,e,r=.16)
def almo(x,y,rot,z,s,h): P('throw_pillows_01',x,y,rot,z,s,mat=tex('velour_velvet',.5,h,.7))
# ---- salida
def render(name,W,D,alto,res=1500,samples=46,sky=.55,sol=2.6,dirsol=(.35,-.55,-.9),top=True,warm='#fff3df',pad=.35):
    pre='--prev' in sys.argv; r=S.render; r.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=20 if pre else samples; c.use_denoising=True; c.max_bounces=6; c.transparent_max_bounces=16; c.use_adaptive_sampling=True
    try: c.denoiser='OPENIMAGEDENOISE'
    except: pass
    r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; S.view_settings.view_transform='AgX'
    try: S.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    S.view_settings.exposure=.35
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; bg=[n for n in w.node_tree.nodes if n.type=='BACKGROUND'][0]; bg.inputs[0].default_value=(*hx(warm),1); bg.inputs[1].default_value=sky
    if sol:
        l=bpy.data.lights.new('sol','SUN'); l.energy=sol; l.angle=.09; l.color=hx('#ffe9c4'); o=bpy.data.objects.new('sol',l); o.rotation_euler=Vector((-dirsol[0],-dirsol[1],dirsol[2])).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
    from bpy_extras.object_utils import world_to_camera_view as wv
    cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co; cam.type='ORTHO'; cam.clip_end=200
    d=Vector((1,-1,.86)).normalized(); q=(-d).to_track_quat('-Z','Y'); co.rotation_euler=q.to_euler(); M=q.to_matrix(); rx,up=M.col[0],M.col[1]
    cs=[Vector((x,y,z)) for x in(-.2,W) for y in(0,D+.2) for z in(-.3,alto)]; cs=[c for c in cs if not(c.z>0 and c.x>W-.01 and c.y<.01)]
    xs=[c.dot(rx) for c in cs]; ys=[c.dot(up) for c in cs]; bw=max(xs)-min(xs)+pad; bh=max(ys)-min(ys)+pad
    co.location=rx*((max(xs)+min(xs))/2)+up*((max(ys)+min(ys))/2)+d*60; cam.ortho_scale=max(bw,bh); res=760 if pre else res
    r.resolution_x=int(res if bw>=bh else res*bw/bh); r.resolution_y=int(res*bh/bw if bw>=bh else res)
    bpy.context.view_layer.update(); out='/home/claude/casa3d/out/'+('prev_' if pre else '')+name; r.filepath=out+'.png'; bpy.ops.render.render(write_still=True)
    pins={k:[round(wv(S,co,Vector(p)).x*100,1),round((1-wv(S,co,Vector(p)).y)*100,1)] for k,p in PINS.items()}
    json.dump(dict(pins=pins,w=r.resolution_x,h=r.resolution_y,W=W,D=D),open(out+'.json','w'))
    if top and '--notop' not in sys.argv:
        co.rotation_euler=(0,0,0); co.location=(W/2,D/2,50); cam.ortho_scale=max(W,D)+.34; k=40 if pre else 74; a=(W+.34)*k; b=(D+.34)*k; r.resolution_x,r.resolution_y=int(a),int(b); c.samples=16 if pre else 26; r.filepath=out+'_top.png'; bpy.ops.render.render(write_still=True)
    print('LISTO',name)
