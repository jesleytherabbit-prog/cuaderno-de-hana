import sys; sys.path.insert(0,'/home/claude/casa3d')
from lib import *
K=C+'ukiyo-'; par=lambda h,s=.35:H(h,.75)
MAD=lambda:tex('walnut_veneer',1.2,'#6a3f22',.5); ORO=lambda:H('#c9a24a',.3,1); HIE=lambda:H('#2c2a2b',.45,.8)
def entrada():
    W,D=6,5; piso(W,D,tex('diagonal_parquet',2.2,'#7a5534',.45)); pr='#dfe3cf'
    pared('x',W,D,3.1,par(pr),[(4.3,1.15,0,2.3,'p#c79a2b')],H('#8d9a78'))
    pared('y',W,D,3.1,par(pr),[(1.0,.9,1,2.2,'v')],H('#8d9a78'))
    box(3.2,4.05,0,5.4,4.75,.015,tex('rough_linen',.8,'#a8763e',.5),.005)
    # escalera contra la izquierda
    n=13; m=tex('oak_veneer_01',1.4); bl=H('#f3ead9',.6)
    for i in range(n):
        y=1.75+i*.235; z=.2*(i+1); box(.03,y,0,1.25,y+.25,z-.03,bl); box(.03,y-.03,z-.03,1.3,y+.25,z,m,.006); box(.3,y-.032,z-.001,1.0,y+.25,z+.008,H('#a63d2f',.9))
        cyl(1.24,y+.1,z,.016,.85,bl,8)
    v=Vector((1.24,1.8,1.02)); e=Vector((1.24,1.75+.235*12.6,3.5)); dd=e-v; o=cyl(1.24,1.8,1.05,.032,dd.length,m,12); o.rotation_euler=dd.to_track_quat('Z','Y').to_euler(); cyl(1.24,1.72,0,.055,1.15,m,12); ball(1.24,1.72,1.2,.08,ORO())
    P('ClassicConsole_01',2.35,4.66,0); P('ornate_mirror_01',2.35,4.95,0,1.75,1.25); P('ceramic_vase_02',2.8,4.6,0,.95); P('brass_diya_lantern',1.85,4.62,0,.95); light(1.85,4.5,1.3,7)
    P('wooden_bowl_01',2.3,4.58,0,.95,.8)
    for (x,s,h,r) in ((2.95,.95,'#3b3f52',-3),(3.45,1.75,'#4a2f22',2),(4.02,1.9,'#22272e',-2),(4.62,1.65,'#6a4a30',3),(5.1,.9,'#8a2f3a',0),(5.42,.88,'#6b5a86',14)): zapatos(x,3.72,s,h,r)
    P('vintage_grandfather_clock_01',3.42,4.7,0); P('potted_plant_02',5.35,.75,40); P('wooden_bucket_01',5.72,4.62,0)
    for a,h in ((8,'#c79a2b'),(-9,'#7b6aa8')): o=lathe(5.72+a*.006,4.62,.14,[(.01,0),(.035,.1),(.07,.62),(.02,.66),(.012,.72),(.012,.95)],H(h,.5),10); o.rotation_euler=(.1,math.radians(a),0)
    P('painted_wooden_bench',3.1,.6,0); almo(2.9,.55,0,.45,.55,'#d9a62e'); alfombra(2.0,1.2,4.9,2.9,tex('floral_jacquard',1.0,'#5f7f62',.55),H('#c59a3f',.9))
    cuadro('x',1.0,2.2,.62,.8,K+'kitsune.webp',W,D); cuadro('x',5.45,1.9,.42,.55,K+'torii.webp',W,D)
    light(3.4,2.3,2.6,50)
    pin('zapatos',4.0,3.7,.2);pin('escalera',1.2,2.8,1.9);pin('puerta',4.3,5,1.5);pin('paraguas',5.7,4.6,.9)
    gato(0.65,3.04,1.2,50,1.4); pin('gata',0.65,3.04,1.2+.2); render('entrada',W,D,3.1)
def cocina():
    W,D=8,6.4; piso(W,D,tex('patterned_terracotta_tiling',2.0)); z='#f0e2b8'
    pared('x',W,D,3.1,par(z),[(5.1,1.0,0,2.25,'p#5f7f62'),(2.7,1.7,1.15,2.45,'v')]); pared('y',W,D,3.1,par(z),[(3.9,1.3,1.2,2.3,'v')])
    ver=H('#6f8f72',.5); mar=tex('granite_tile',1.6,'#efe9dc',.55,rough=.25)
    az=tex('long_white_tiles',1.2)
    box(0,.6,.92,.03,5.6,1.2,az); box(.03,D-.03,.92,4.1,D,1.15,az)
    def mod(eje,a,b):
        if eje=='y': box(0,a,.08,.62,b,.88,ver,.004)
        else: box(a,D-.62,.08,b,D,.88,ver,.004)
        k=max(1,round((b-a)/.55))
        for i in range(k):
            u0=a+(b-a)*i/k+.03;u1=a+(b-a)*(i+1)/k-.03
            if eje=='y': box(.62,u0,.14,.64,u1,.66,ver,.01); box(.62,u0,.69,.64,u1,.85,ver,.01); ball(.66,(u0+u1)/2,.77,.018,ORO()); ball(.66,u1-.06,.58,.018,ORO())
            else: box(u0,D-.64,.14,u1,D-.62,.66,ver,.01); box(u0,D-.64,.69,u1,D-.62,.85,ver,.01); ball((u0+u1)/2,D-.66,.77,.018,ORO()); ball(u1-.06,D-.66,.58,.018,ORO())
    mod('y',.6,1.75); mod('y',2.65,D-.62); mod('x',.62,3.3)
    box(0,.56,.88,.66,1.75,.92,mar,.006); box(0,2.65,.88,.66,D,.92,mar,.006); box(.6,D-.66,.88,3.3,D,.92,mar,.006)
    # cocina de hierro con cuatro hornallas
    box(.02,1.78,0,.68,2.62,.92,HIE(),.015); box(.68,1.84,.2,.7,2.56,.68,H('#3a3536',.3,.7),.01); cyl(.74,1.92,.74,.012,.56,ORO(),10,-90)
    for (x,y,on) in ((.2,2.0,0),(.5,2.0,1),(.2,2.4,0),(.5,2.4,0)): cyl(x,y,.92,.1,.012,H('#151314')); 
    for i in range(14): a=i*math.pi/7; ball(.5+.075*math.cos(a),2.0+.075*math.sin(a),.945,.011,emis('#ff8a2a',14),sz=1.7,sub=1)
    light(.5,2.0,1.0,2.5,'#ff8a3a',.05)
    box(0,1.72,2.05,.5,2.68,2.2,H('#c9a24a',.3,1),.02); box(0,1.95,2.2,.32,2.45,3.05,H('#c9a24a',.35,1),.02)
    # las siete ollas; la del fondo negro va adelante
    lathe(.5,2.0,.955,[(.09,0),(.1,.01),(.1,.1)],H('#c7c9c8',.3,.9)); lathe(.5,2.0,.95,[(.092,0),(.102,.03)],H('#0c0a0a',.9)); box(.59,1.985,1.02,.78,2.015,1.035,HIE(),.004); cyl(.5,2.0,1.03,.095,.006,H('#8a4b22',.3))
    P('brass_pot_01',.22,2.4,0,.935,.72); P('brass_pan_01',.2,2.02,90,.935,.8)
    box(0,2.75,2.62,.03,5.5,2.66,ORO())
    for i,(s,h) in enumerate(((.13,'#b87333'),(.115,'#b87333'),(.1,'#b87333'),(.15,'#3a3a3c'))): y=.72+i*.3; box(.03,y-.005,1.75,.05,y+.005,1.95,HIE()); o=lathe(.1,y,1.62,[(s*.9,0),(s,.07)],H(h,.3,1)); o.rotation_euler=(0,math.radians(90),0)
    box(0,.6,1.93,.04,1.72,1.97,HIE())
    gato(.36,3.2,.92,62,1.35)
    P('wooden_cutting_board',.36,3.8,85,.92); P('yellow_onion',.34,3.75,0,.95); P('yellow_onion',.45,3.95,0,.92); P('wooden_bowl_01',.3,4.3,0,.92)
    for i in range(7): ball(.3+R.uniform(-.09,.09),4.3+R.uniform(-.09,.09),.99+R.uniform(0,.03),.03,H('#f1e6d2',.5),sz=1.2)
    for i in range(3): maceta(.2,4.75+i*.28,'potted_plant_04',0,.62,.9,.92) if 0 else P('potted_plant_04',.2,4.75+i*.28,i*50,.92,1.0)
    # pileta y banchan
    box(2.25,D-.55,.9,3.15,D-.12,.935,H('#f7f4ec',.2),.02); box(2.32,D-.5,.93,3.08,D-.17,.937,H('#b9c4c2',.15)); cyl(2.7,D-.1,.93,.014,.3,ORO(),10); cyl(2.7,D-.1,1.22,.012,.2,ORO(),10,90)
    for i in range(6):
        x=.85+(i%3)*.27; y=D-.42+(i//3)*.24; box(x-.11,y-.08,.92,x+.11,y+.08,1.0,H('#e9eef0',.15),.015); box(x-.115,y-.085,1.0,x+.115,y+.085,1.02,H(['#c2504a','#7a9a4a','#d99a3c'][i%3],.4),.01); box(x-.05,y-.0865,.94,x+.05,y-.0805,.985,H('#fff8d8',.8))
    # alacena alta
    box(.1,D-.34,1.75,1.55,D,2.7,ver,.01)
    for a in(.13,.86): box(a,D-.36,1.79,a+.66,D-.34,2.66,ver,.012); ball(a+(.6 if a<.5 else .06),D-.38,1.95,.02,ORO())
    # heladera
    box(3.42,D-.72,0,4.28,D-.02,2.0,H('#e9c65a',.25),.07); box(3.44,D-.735,1.28,4.26,D-.72,1.3,HIE()); box(3.5,D-.79,1.38,3.53,D-.76,1.8,ORO(),.01); box(3.5,D-.79,.7,3.53,D-.76,1.2,ORO(),.01)
    for (x,z,h,r) in ((3.8,1.62,'#fff8d8',5),(4.05,1.5,'#f3c6c0',-7),(3.9,1.05,'#cfe3d2',3),(4.08,.95,'#fff8d8',-4)): box(x-.07,D-.728,z-.08,x+.07,D-.721,z+.08,H(h,.9)).rotation_euler[1]=math.radians(r)
    # isla de marmol
    box(2.0,2.15,.06,3.0,4.15,.9,H('#5f7f62',.5),.01); box(1.85,2.0,.9,3.2,4.3,.96,mar,.012)
    for y in(2.55,3.35): P('wooden_stool_01',3.45,y,20,0,1.45)
    P('carrot_cake',2.3,3.75,0,1.0,1.1); cyl(2.3,3.75,.96,.16,.03,H('#f4efe2',.3)); P('wooden_bowl_02',2.9,3.85,0,.96,1.3); P('food_pears_asian_01',2.5,2.5,0,.96); P('jug_01',2.15,2.35,30,.96)
    # libro de recetas abierto
    for s in(-1,1): box(2.75+s*.1-.1,2.95,.965,2.75+s*.1+.1,3.25,.985,H('#f6eed8',.9),.006)
    # mesa
    al=tex('gingham_check',.7,'#e6c05a',.35)
    P('dining_table',5.7,2.5,90,0,1.05); tz=.93
    def plato(x,y,z=tz): lathe(x,y,z,[(.06,0),(.115,.012),(.12,.016)],H('#f4efe2',.25)); lathe(x,y,z+.014,[(.03,0),(.06,.04),(.058,.041),(.03,.008)],H('#dfe8e4',.25))
    for (x,y) in ((5.2,1.75),(5.2,2.5),(5.2,3.25),(6.2,1.75),(6.2,2.5),(6.2,3.25)):
        plato(x,y); [box(x+.13+i*.02,y-.1,tz,x+.137+i*.02,y+.1,tz+.006,H('#8a5a34')) for i in(0,1)]
    for y in(1.75,2.5,3.25): P('dining_chair_02',4.72,y,90)
    for y in(1.75,2.5): P('dining_chair_02',6.68,y,-90)
    P('SchoolChair_01',6.95,3.6,-150)   # la silla horrible
    lathe(5.7,2.5,tz,[(.1,0),(.2,.02),(.21,.03)],H('#f4efe2',.25))
    for i in range(12): a=i*math.pi*2/9; r=.14 if i<9 else .05; ball(5.7+r*math.cos(a),2.5+r*math.sin(a),tz+.045+(0 if i<9 else .035),.042,H('#f3e3c3',.45),sz=.62,sx=1.25,rot=math.degrees(a)+90)
    P('tea_set_01',5.7,3.3,90,tz,.55)
    cortina('y',3.2,W,D,1.15,2.5,al,.45); cortina('y',4.6,W,D,1.15,2.5,al,.45); barral('y',2.95,4.85,W,D,2.52)
    P('wicker_basket_02',7.4,5.9,20); P('potted_plant_01',7.35,5.35,0,0,1.05); P('wooden_crate_01',6.55,6.05,0)
    light(5.7,2.5,2.2,45); light(2.5,3.2,2.6,35)
    for (x,y) in ((2.5,2.6),(2.5,3.7)): lathe(x,y,2.1,[(.17,0),(.05,.16),(.03,.2)],H('#3f5d47',.4)); cyl(x,y,2.3,.008,.8,HIE(),6); ball(x,y,2.12,.05,emis('#ffdf9c',16))
    pin('gata',.36,3.2,1.2);pin('ollita',.5,2.0,1.1);pin('silla',6.95,3.6,.9);pin('mandu',5.7,2.5,1.05);pin('banchan',1.1,D-.3,1.1);pin('jardin',5.1,D,1.6);pin('isla',2.6,2.3,1.0)
    render('cocina',W,D,3.1)
def sala():
    W,D=8,7; piso(W,D,tex('herringbone_parquet',2.2)); p='#b9c8bd'
    pared('x',W,D,3.3,par(p),[(5.5,2.6,.05,2.6,'v')],H('#f0e8d6')); pared('y',W,D,3.3,par(p),[],H('#f0e8d6'))
    bl=H('#fbf7ee',.9); cortina('x',4.0,W,D,.02,2.75,bl,.75); cortina('x',7.0,W,D,.02,2.75,bl,.75); barral('x',3.6,7.4,W,D,2.78)
    # chimenea
    pi=tex('coral_stone_wall',1.4,'#e9dfca',.35); box(0,2.5,0,.5,2.85,1.25,pi,.01); box(0,4.15,0,.5,4.5,1.25,pi,.01); box(0,2.5,1.0,.5,4.5,1.25,pi,.01); box(0,2.35,1.25,.62,4.65,1.34,MAD(),.015); box(.01,2.85,0,.05,4.15,1.0,H('#1b1513',.9)); box(0,2.4,-.005,1.0,4.6,.05,tex('granite_tile',1.3,'#5a5652',.5),.01)
    for i,(y,r) in enumerate(((3.35,8),(3.6,-10),(3.5,4))): cyl(.28,y-.28,.12+.07*(i==2),.055,.6,tex('bamboo_wall_02',1,'#4a2c18',.8),10,-90,r)
    for i in range(16): ball(.28+R.uniform(-.08,.08),3.5+R.uniform(-.28,.28),.25+R.uniform(0,.22),R.uniform(.03,.06),emis(R.choice(['#ff8a22','#ffb640','#ff5a1a']),18),sz=2,sub=2)
    light(.75,3.5,.45,45,'#ff9a45',.2)
    P('mantel_clock_01',.3,3.5,90,1.34,1.3); P('brass_vase_03',.3,2.7,0,1.34,1.3); P('standing_picture_frame_01',.3,4.25,0,1.34); P('standing_picture_frame_01',.3,4.05,20,1.34,.85); cuadro('y',3.5,2.2,1.15,.75,K+'mar.webp',W,D)
    alfombra(1.6,1.7,5.4,5.0,tex('floral_jacquard',1.5,'#a63d33',.6),H('#e2c98f',.95))
    P('Sofa_01',3.4,4.55,0,0,1.35); almo(3.0,4.5,0,.58,.62,'#d9a62e'); P('ArmChair_01',4.75,3.2,-90,0,1.2)
    # manta de cuadros
    m=tex('gingham_check',.5,'#7c3f52',.45); v=[];f=[]
    for i in range(13):
        for j in range(21): u=-.4+.8*i/12; t=j/20; v.append((u+.02*math.sin(j*.7),-.02-.62*max(0,t-.25) , .62-.0*t if 0 else (.66+.02*math.sin(i*1.1+j*.5) if t<.72 else .66-(t-.72)*1.6)))
    for i in range(12):
        for j in range(20): a=i*21+j; f.append((a,a+1,a+22,a+21))
    o=obj(v,f,m,'manta',True); o.location=(4.72,3.2,-.02); o.rotation_euler[2]=math.radians(-90)
    P('GreenChair_01',1.9,2.2,140,0,1.1); P('chinese_tea_table',3.3,3.1,0,0,1.1); P('tea_set_01',3.3,3.1,20,.55,.65)
    # gayageum
    mg=tex('rosewood_veneer1',1,'#8a4a22',.3); alfombra(5.35,.5,7.6,1.9,tex('tatami_mat',1.2))
    v=[];f=[]; L=1.6
    for i in range(17):
        x=-L/2+L*i/16
        for j in range(9): y=-.14+.28*j/8; v.append((x,y,.13+.045*math.cos(y/.14*1.45)))
    for i in range(16):
        for j in range(8): a=i*9+j; f.append((a,a+9,a+10,a+1))
    o=obj(v,f,mg,'gaya',True); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.06; o.location=(6.45,1.15,.03); o.rotation_euler[2]=.12
    for k in range(12):
        y=-.12+.24*k/11; xb=-.45+.085*k; o=box(-.76,y-.001,.2,.76,y+.001,.2025,H('#f5ecd0',.4)); o.location=Vector((6.45,1.15,.215)); o.location=(6.45-math.sin(.12)*y,1.15+math.cos(.12)*y,.215); o.rotation_euler[2]=.12
        cx=6.45+math.cos(.12)*xb-math.sin(.12)*y; cy=1.15+math.sin(.12)*xb+math.cos(.12)*y; lathe(cx,cy,.17,[(.016,0),(.004,.045)],H('#e9dcc0',.5),6)
    for x in(-.68,.68): box(6.45+x-.05,1.0,.01,6.45+x+.05,1.3,.13,MAD(),.01)
    ball(6.45,.72,.07,.24,tex('velour_velvet',.6,'#d9a62e',.6),sz=.32,sub=3)
    P('chinese_screen_panels',7.35,2.9,-90,0,1.15)
    P('chinese_cabinet',1.15,6.68,0,0,.95); P('chinese_armchair',2.55,6.35,-15,0,.85); P('potted_plant_01',7.45,6.4,0,0,1.25); P('pachira_aquatica_01',.55,5.6,0,.18,.75,3); P('ceramic_pot',.55,5.6,0,0,.75); P('antique_ceramic_vase_01',.3,1.6,0,0,1.5)
    cuadro('y',1.3,1.95,.6,.85,C+'crisantemo-hana-flores.webp',W,D); P('book_encyclopedia_set_01',.25,2.95,90,1.34,.9) if 0 else None
    light(2.0,5.9,2.0,25); light(5.5,3.4,2.7,30); P('vintage_oil_lamp',5.6,4.3,0,.42); P('chinese_stool',5.6,4.3,0,0,.68); light(5.6,4.2,1.2,8)
    pin('sillon',4.75,3.2,1.2);pin('gayageum',6.45,1.15,.35);pin('chimenea',.5,3.5,.7);pin('ventanal',5.5,7,1.6);pin('retratos',.3,4.2,1.5)
    gato(1.35,3.15,0.05,70,1.4); pin('gata',1.35,3.15,0.05+.2); render('sala',W,D,3.3)
def despacho():
    W,D=5.6,5; piso(W,D,tex('dark_wood',1.8)); p='#3f5a4c'
    pared('x',W,D,3.0,par(p),[(3.9,1.3,1.0,2.4,'v')],MAD(),corn='#6a4a30'); pared('y',W,D,3.0,par(p),[],MAD(),corn='#6a4a30')
    estante('y',.5,2.9,W,D,2.5,6,'mixto'); P('drawer_cabinet',.34,3.9,90,0,1)
    for i in range(7): frasco(.3,3.45+i*.15,1.88,s=1.2)
    alfombra(1.5,1.1,4.6,3.6,tex('fabric_pattern_07',1.4,'#7c3a2a',.4),H('#c59a3f',.9))
    P('wooden_table_02',3.0,2.9,0,0,1.0,sz=1) if 0 else None
    box(2.0,2.4,.72,4.1,3.3,.78,MAD(),.01); [box(x,2.5,0,x+.6,3.2,.72,MAD(),.01) for x in(2.05,3.45)]; 
    for x in(2.05,3.45):
        for z in(.08,.3,.52): box(x+.04,2.485,z,x+.56,2.5,z+.18,MAD(),.008); ball(x+.3,2.475,z+.09,.018,ORO())
    P('dining_chair_02',3.05,3.75,0,0,1.12); box(2.82,3.5,.52,3.28,3.95,.6,tex('velour_velvet',.5,'#d9a62e',.6),.04)
    P('desk_lamp_arm_01',3.9,3.1,150,.87,.7); light(3.6,2.8,1.35,9); P('stationery_supplies',2.4,3.1,0,.85); P('standing_picture_frame_01',2.2,2.75,60,.78); P('binder_notebook',3.1,2.75,0,.78); P('magnifying_glass_01',3.5,2.7,0,.78,.1) if 0 else None
    for i in range(5): box(2.55+R.uniform(-.01,.01),2.55,.78+i*.03,2.8,2.72,.808+i*.03,H(LIB[i],.6),.003)
    P('GreenChair_01',2.3,1.3,190,0,1.05); P('side_table_01',1.3,1.1,0); P('ceramic_vase_04',1.3,1.1,0,.55)
    cuadro('x',1.6,2.0,1.0,.66,K+'koi.webp',W,D); P('potted_plant_02',5.05,4.4,0,0,1.05); P('treasure_chest',1.2,4.55,0,0,.85); box(1,4.4,.53,1.45,4.7,.56,H('#e8dfc8',.9))
    P('wicker_basket_01',4.7,1.2,20); [cyl(4.6+i*.06,1.2,.05,.03,.45,H('#efe3c6',.9),10) for i in range(4)]
    cortina('x',3.1,W,D,.9,2.6,H('#8a3b2e',.9),.4); cortina('x',4.7,W,D,.9,2.6,H('#8a3b2e',.9),.4); barral('x',2.8,5.0,W,D,2.62); light(2.5,2.4,2.5,40)
    pin('silla',3.05,3.75,1.0);pin('foto',2.2,2.75,1.0);pin('frascos',.35,1.7,1.6);pin('baul',1.2,4.55,.5)
    gato(1.2,4.5,0.56,30,1.4); pin('gata',1.2,4.5,0.56+.2); render('despacho',W,D,3.0)
def pasillo():
    W,D=10,3; piso(W,D,tex('oak_veneer_01',1.6)); p='#d9cfe3'
    am='p#c79a2b'; pared('x',W,D,2.9,par(p),[(1.5,.95,0,2.15,'p#7b6aa8'),(4.1,.95,0,2.15,am),(6.6,.95,0,2.15,'p#5f7f62'),(8.9,.95,0,2.15,'p#5f7f62')],H('#f0e8d6')); pared('y',W,D,2.9,par(p),[(1.5,1.0,.9,2.2,'v')],H('#f0e8d6'))
    alfombra(.5,.95,9.6,2.15,tex('floral_jacquard',1.3,'#3f5f8a',.6),H('#c59a3f',.9))
    colgante(5.35,1.5,1.98,2.85,.16,32)
    cuadro('x',2.8,1.75,.5,.66,C+'crisantemo-hana-noche.webp',W,D); cuadro('x',5.35,1.7,.7,.5,K+'cielo.webp',W,D,'#6a4326'); cuadro('x',7.75,1.75,.5,.66,K+'torii.webp',W,D)
    P('chinese_console_table',2.8,2.78,0,0,.72); P('ceramic_vase_01',3.1,2.78,0,.47,.8); P('vintage_oil_lamp',2.5,2.78,0,.47,.7); light(2.5,2.7,1.0,7); P('potted_plant_02',.5,2.5,0); P('painted_wooden_bench',7.75,2.66,0,0,.85); P('chinese_stool',9.6,2.6,0,0,.9); P('wicker_basket_02',5.35,2.75,0); light(8.3,1.5,2.4,25); light(1.6,1.5,2.4,20)
    pin('lampara',5.35,1.5,2.0);pin('marco',8.9,3,2.15);pin('cuartohana',4.1,3,1.2);pin('marca',6.6,3,2.2)
    gato(2.1,1.5,0.02,40,1.4); pin('gata',2.1,1.5,0.02+.2); render('pasillo',W,D,2.9)
def hana():
    W,D=7.4,6.4; piso(W,D,tex('white_oak_veneer',1.8,'#d9b98a',.2)); p='#efe0ea'
    pared('x',W,D,3.0,par(p),[(4.3,1.9,.85,2.45,'v')],H('#fbf5ea')); pared('y',W,D,3.0,par(p),[(1.1,.95,0,2.15,'p#fbf5ea')],H('#fbf5ea'))
    sed=tex('crepe_satin',.9,'#f5b400',.9,rough=.28,bump=.1); alfombra(1.2,2.1,4.3,5.5,tex('curly_teddy_natural',.9,'#fbf3e4',.4),rot=0)
    cama(1.6,4.0,1.75,2.1,90,sed,H('#fff3cf',.5),H('#f5d466',.35),tex('white_oak_veneer',1.2),1.15)
    for y in(2.65,5.35): P('ClassicNightstand_01',.34,y,90,0,.85,mat=tex('white_oak_veneer',1.2))
    P('vintage_oil_lamp',.32,2.65,0,.6,.62); light(.55,2.6,1.1,9); libros(.15,5.2,.6,.0) ; 
    for i in range(4): box(.16,5.2,.6+i*.035,.44-.02*i,5.45,.633+i*.035,H(LIB[i+2],.6),.003)
    li=H('#fbf0f4',.9); cortina('x',3.15,W,D,.1,2.75,li,.6); cortina('x',5.45,W,D,.1,2.75,li,.6); barral('x',2.8,5.8,W,D,2.77)
    # escritorio bajo la ventana
    wo=tex('white_oak_veneer',1.2); box(3.3,5.55,.72,5.35,6.3,.77,wo,.01); [box(x,5.6,0,x+.05,6.25,.72,wo) for x in(3.35,5.25)]; box(4.6,5.6,.3,5.25,6.25,.72,wo,.01)
    P('dining_chair_02',4.1,5.15,180,mat=tex('white_oak_veneer',1.2,'#e9c98f',.3)); libros(4.75,6.25,.77,.45); P('potted_plant_04',3.5,6.1,0,.77,1.2); P('stationery_supplies',4.55,6.05,0,.84)
    for s in(-1,1): box(4.05+s*.13-.13,5.7,.775,4.05+s*.13+.13,6.03,.8,H('#f3e6c6',.9),.008)
    box(3.91,5.68,.77,4.19,6.05,.776,H('#4a5d32',.6),.004)
    cyl(4.5,5.8,.77,.03,.05,H('#1f6b46',.2)); # tinta verde
    # armario
    a=H('#fbf5ea',.5); box(6.0,5.72,0,7.35,6.36,2.25,a,.02); [box(x,5.7,.15,x+.6,5.72,2.12,a,.015) for x in(6.05,6.7)]; [ball(x,5.68,1.1,.022,ORO()) for x in(6.6,6.75)]; P('wicker_basket_02',6.4,6.05,0,2.25); P('treasure_chest',6.98,6.05,0,2.25,.5)
    # tocador + zapatillas de ballet
    P('chinese_console_table',.3,1.95,90,0,.0001) if 0 else None
    P('Ottoman_01',4.75,1.7,30,0,.8,mat=tex('velour_velvet',.6,'#d9a62e',.65)); P('round_wooden_table_01',1.05,.001,0,0,.0001) if 0 else None; estante('y',1.75,2.3,W,D,.9,2,prof=.28) if 0 else None; lathe(5.0,2.1,0,[(1.35,0),(1.35,.014)],tex('fabric_pattern_07',1.1,'#9a84cf',.45),48); box(2.1,.35,0,3.9,.72,.06,H('#fbf5ea',.5)); [box(x,.355,.055,x+.04,.715,.765,H('#fbf5ea',.5)) for x in(2.105,2.98,3.855)]; [box(2.1,.35,z,3.9,.72,z+.04,H('#fbf5ea',.5)) for z in(.4,.76)]; [libros(2.17,.7,z,1.7,dens=.95) for z in(.06,.44)]; P('potted_plant_04',2.35,.55,0,.8,1.3); P('ceramic_vase_04',2.75,.55,0,.8,.8); P('carved_wooden_elephant',3.15,.55,30,.8,1.5); P('standing_picture_frame_01',3.55,.55,-60,.8,1.0); P('mid_century_lounge_chair',5.7,2.6,-70,0,.9)
    estante('y',5.75,6.3,W,D,1.5,4) if 0 else None
    for d in(0,.13): o=ball(.25+.02,1.85+d,1.55,.06,H('#eeb7bd',.4),sz=2,sx=.6,sy=.8)
    for k in range(3): cuadro('y',3.3+k*.7,1.95+(.12 if k==1 else 0),.42,.42 if k!=1 else .56,[K+'kitsune.webp',C+'crisantemo-hana-flores.webp',K+'koi.webp'][k],W,D,'#f3e0a8')
    # tablero con fotos y guirnalda
    faroles([(.12,2.2,2.72),(.12,6.2,2.72)],.18,16); box(1.5,D-.03,1.25,2.65,D,2.1,tex('hinoki_planks',1,'#b98a5a',.5),.01)
    for i in range(9): x=1.66+(i%4)*.27+R.uniform(-.02,.02); z=1.45+(i//4)*.28-(.1 if i==8 else 0); box(x-.1,D-.042,z-.11,x+.1,D-.035,z+.11,H('#fbf7ee',.8)).rotation_euler[1]=R.uniform(-.14,.14); box(x-.08,D-.05,z-.06,x+.08,D-.043,z+.09,H(R.choice(['#7fa08a','#c98a6a','#8aa0c0','#d8b25a']),.6))
    P('potted_plant_01',6.9,4.7,0,0,.95); P('potted_plant_02',2.2,5.95,0,0,.75); maceta(3.0,6.1,'fern_02',1,1,.55)
    light(3.6,3.2,2.6,40); P('chinese_chandelier',0,0) if 0 else None; lathe(3.6,3.2,2.35,[(.3,0),(.34,.12),(.3,.3),(.12,.36)],emis('#ffe7b8',2.2),24)
    pin('sabanas',2.1,3.6,.75);pin('ventana',4.3,6.4,1.9);pin('grimorio',4.05,5.86,.85);pin('fotos',2.1,6.4,1.75);pin('ballet',.3,1.9,1.5);pin('bano',0,1.1,1.3)
    gato(2.0,4.35,0.66,60,1.4); pin('gata',2.0,4.35,0.66+.2); render('hana',W,D,3.0)
def _huesped(name,p,zoc,tela,woo):
    W,D=5.4,5; piso(W,D,tex('old_wood_floor',1.8)); pared('x',W,D,2.9,par(p),[(3.4,1.2,.95,2.3,'v')],H(zoc)); pared('y',W,D,2.9,par(p),[(.9,.95,0,2.1,'p#5f7f62')],H(zoc))
    cortina('x',2.65,W,D,.85,2.5,H('#f3ead9',.9),.4); cortina('x',4.15,W,D,.85,2.5,H('#f3ead9',.9),.4); barral('x',2.35,4.45,W,D,2.52)
    alfombra(1.0,1.5,4.2,3.9,tex('fabric_pattern_07',1.3,tela,.45)); 
    if woo:
        cama(1.15,3.3,1.1,1.95,90,tex('knitted_fleece',.7,'#4a6f8f',.5),H('#f5efe2',.7),H('#fbf7ee',.7),None,1.0)
        for d in(-.13,.13): o=ball(2.42,3.25+d,.62,.085,H('#e2b48e',.6),sz=1.5,sx=.7) if 0 else None
        col0=set(bpy.data.objects); cama(3.35,2.3,1.0,2.1,8,tex('poly_wool_herringbone',.7,'#4f7a55',.5),H('#f5efe2',.7),H('#fbf7ee',.7),None,0,.05,.42,False)
        P('ClassicNightstand_01',.34,4.45,90,0,.85); zapatos(4.55,1.0,1.9,'#22272e',20); zapatos(2.2,1.2,1.75,'#8a2f2f',-15); P('boombox',0,0) if 0 else None
    else:
        cama(1.3,2.9,1.8,2.0,90,tex('quatrefoil_jacquard_fabric',.9,'#b5493a',.4),H('#f5efe2',.7),H('#fbf7ee',.7),None,1.15); P('ClassicNightstand_01',.34,4.4,90,0,.85); P('chinese_armchair',4.4,3.0,-60,0,.8); zapatos(3.0,1.6,1.9,'#4a2f22',10); zapatos(3.5,1.55,1.05,'#2a2a30',4)
    P('vintage_oil_lamp',.32,4.45,0,.6,.62); light(.6,4.4,1.1,9); P('painted_wooden_cabinet',4.65,4.65,0,0,1.0) if not woo else P('vintage_wooden_drawer_01',4.4,4.55,0,0,.62)
    P('ceramic_vase_0%d'%(3 if woo else 2),4.6,4.6,0,1.18 if not woo else .68); cuadro('y',3.1 if not woo else 3.3,1.9,.9,.6,K+('cielo' if woo else 'torii')+'.webp',W,D); maceta(2.1,4.65,'calathea_orbifolia_01',2,1.3,.8); light(2.8,2.4,2.5,38)
    lathe(2.8,2.4,2.35,[(.26,0),(.2,.2),(.06,.26)],emis('#ffe7b8',2),20)
    if woo: pin('cama',1.6,3.3,.75);pin('colchon',3.35,2.0,.35);pin('marco',0,.9,2.1)
    else: pin('cama',1.6,2.9,.8);pin('mantas',1.0,2.5,.8);pin('sillon',4.4,3.0,.9)
    gp=(3.45,1.75,.3) if woo else (1.9,2.6,.64); gato(*gp,40,1.4); pin('gata',gp[0],gp[1],gp[2]+.2)
    render(name,W,D,2.9)
def huesped1(): _huesped('huesped1','#e6d3c0','#f5ecda','#9c4a32',False)
def huesped2(): _huesped('huesped2','#c3d2da','#eef1ec','#3f5f7a',True)
def biblioteca():
    W,D=9,8; h=5.2; piso(W,D,tex('rectangular_parquet',2.0,'#6a4326',.25)); p='#5a3b2a'
    pared('x',W,D,h,par(p),[(4.5,1.7,1.0,4.6,'v')],corn='#4a2f20'); pared('y',W,D,h,par(p),corn='#4a2f20')
    estante('x',.35,3.35,W,D,4.7,13); estante('x',5.65,8.8,W,D,4.7,13); estante('y',.3,7.6,W,D,4.7,13)
    box(3.35,D-.34,0,5.65,D,.9,MAD(),.01); box(3.4,D-.55,.45,5.6,D-.3,.55,tex('velour_velvet',.7,'#2f5d4a',.6),.04)
    e=MAD()
    for s in(-.25,.25): o=box(-.025,-.025,0,.025,.025,4.9,e); o.location=(1.15,3.5+s,0); o.rotation_euler=(0,-.17,0)
    for i in range(14): z=.3+i*.33; cyl(1.15-z*math.tan(.17),3.25,z,.018,.5,e,8,-90)
    alfombra(2.3,1.6,7.4,5.8,tex('floral_jacquard',1.9,'#234c5c',.65),H('#c59a3f',.9))
    P('round_wooden_table_01',4.9,4.2,0,0,1.1,sz=.8); tz=.81
    for s in(-1,1): box(4.9+s*.19-.19,3.95,tz,4.9+s*.19+.19,4.45,tz+.04,H('#f6eed8',.9),.01)
    vela(5.45,4.4,tz); vela(4.35,4.5,tz,.1); P('ArmChair_01',3.1,3.5,110,0,1.1); P('GreenChair_01',6.5,3.4,-120,0,1.15); P('Ottoman_01',3.6,2.3,20,0,.8)
    for i in range(7): box(6.9+R.uniform(-.03,.03),2.2+R.uniform(-.03,.03),i*.055,7.25,2.5,.05+i*.055,H(LIB[i],.6),.004,R.uniform(-14,14))
    for i in range(5): box(2.0,5.9+R.uniform(-.03,.03),i*.055,2.35,6.2,.05+i*.055,H(LIB[i+5],.6),.004,R.uniform(-14,14))
    for (x,y,z) in ((2.9,5.4,2.9),(4.2,5.9,3.5),(5.6,5.6,3.0),(6.9,5.2,3.4),(3.6,3.9,2.5),(6.0,4.3,2.55),(7.9,4.6,2.8),(2.0,3.0,3.2)): vela(x,y,z,.16,9)
    for (x,y,z,r) in ((3.9,4.9,2.1,25),(5.5,5.0,2.3,-30),(7.2,4.2,1.9,15)):   # libros volando
        m=H(LIB[int(x)%9],.5); K2=1.9
        for s in(-1,1): o=box(-.0,-.25,0,.36,.25,.02,m); o.location=(x,y,z); o.rotation_euler=(0,math.radians(-28 if s>0 else 208),math.radians(r)); o=box(.0,-.235,.021,.34,.235,.05,H('#f6eed8',.9)); o.location=(x,y,z); o.rotation_euler=(0,math.radians(-28 if s>0 else 208),math.radians(r))
    P('pachira_aquatica_01',8.3,1.0,0,.25,1.05,5); P('ceramic_pot',8.3,1.0); light(4.9,3.6,3.6,120); P('wooden_lantern_01',8.3,6.9,0); light(8.2,6.6,.7,10)
    pin('velas',5.6,5.6,3.25);pin('escalera',.9,3.5,2.2);pin('mesa',4.9,4.2,.95);pin('volando',5.5,5.0,2.35);pin('ventana',4.5,8,2.6)
    gato(5.35,3.85,0.81,40,1.4); pin('gata',5.35,3.85,0.81+.2); render('biblioteca',W,D,h)
def laboratorio():
    W,D=7.6,6.4; piso(W,D,tex('cobblestone_floor_08',2.6)); p='#4d5f5a'; pared('x',W,D,3.3,tex('coral_stone_wall',2.6),[(6.3,1.0,1.3,2.5,'v')],corn='#6a4a30'); pared('y',W,D,3.3,tex('coral_stone_wall',2.6),corn='#6a4a30')
    estante('x',.4,5.3,W,D,2.8,7,'frascos',z0=.9,prof=.28); box(.35,D-.55,0,5.35,D,.9,MAD(),.01)
    for i in range(9): box(.42+i*.545,D-.57,.1,.9+i*.545,D-.55,.8,MAD(),.01); ball(.66+i*.545,D-.59,.45,.02,ORO())
    estante('y',3.9,5.7,W,D,2.5,6,'mixto',z0=.1)
    # calderos
    def caldero(x,y,s,h,em):
        lathe(x,y,.16*s,[(.14,0),(.3,.1),(.36,.28),(.31,.46),(.35,.5),(.33,.5),(.29,.46),(.29,.42)],HIE(),28,s=s); cyl(x,y,.16*s+.42*s,.3*s,.012,emis(h,em),28)
        for i in range(6): a=R.uniform(0,6.3); r=R.uniform(0,.22)*s; ball(x+r*math.cos(a),y+r*math.sin(a),.6*s,.035*s,glass(h,.7,.05,1.5))
        for i in range(3): a=i*2.1; cyl(x+.22*s*math.cos(a),y+.22*s*math.sin(a),0,.025*s,.24*s,HIE(),8)
        for i in range(9): ball(x+R.uniform(-.15,.15)*s,y+R.uniform(-.15,.15)*s,.07,.035,emis('#ff8a2a',16),sz=1.9)
        light(x,y,.95*s,14,h,.2); light(x,y-.3,.15,6,'#ff8a3a')
    caldero(1.3,1.5,1.35,'#62d6a0',1.6); caldero(2.75,1.05,.95,'#c58af0',1.8); caldero(1.0,2.95,.85,'#f2b53c',1.8)
    # mesa
    k=tex('kitchen_wood',1.5); box(3.1,2.7,.86,6.0,3.95,.94,k,.015); [box(x,y,0,x+.1,y+.1,.86,k) for x in(3.2,5.8) for y in(2.8,3.75)]; box(3.2,2.85,.25,5.9,3.85,.29,k)
    P('chemistry_set',4.3,3.55,0,.94,1.0); P('wooden_bowl_01',3.5,3.1,0,.94); P('bunsen_burner',5.2,3.5,0,.94); P('wooden_cutting_board',4.3,3.0,10,.94); P('food_ginger_01',4.3,3.0,80,.98,.5) ; P('brass_pot_01',5.65,3.1,0,.94,.9); P('brass_goblets',5.35,2.95,0,.94,.5)
    for i in range(6): frasco(3.3+i*.17,3.8,.94,s=1.3,em=.5)
    for i in range(5): P('brass_pot_0%d'%(1+i%2),3.5+i*.5,3.3,i*40,.29,.9)
    P('wooden_stool_01',4.0,2.35,0,0,1.5); P('wooden_stool_01',5.2,2.3,0,0,1.5); P('wine_barrel_01',6.85,5.75); P('wine_barrel_01',7.0,4.95,40); P('wooden_crate_01',6.9,4.2,80); 
    # hierbas secandose
    cyl(1.2,3.6,2.85,.02,5.2,MAD(),8,90,90); 
    for i in range(11):
        x=1.5+i*.46; h=R.choice(['#7d8a4a','#9a6a8a','#a89a4a','#6a7a4a','#b56a4a']); cyl(x,3.6,2.55,.012,.3,H('#8a7a5a'),6)
        for j in range(16): o=box(-.006,-.012,-.34,.006,.012,0,H(h,.9)); o.location=(x,3.6,2.58); o.rotation_euler=(R.uniform(-.3,.3),R.uniform(-.3,.3),R.uniform(0,3))
    light(4.5,2.6,2.8,75); maceta(7.1,3.3,'nettle_plant',1,1.5,2.0); light(2.5,5.5,2.6,25)
    P('chinese_armchair',6.6,1.2,-60,0,.85); [box(5.3+R.uniform(-.03,.03),1.0,i*.055,5.65,1.3,.05+i*.055,H(LIB[i],.6),.004,R.uniform(-14,14)) for i in range(6)]; alfombra(5.0,.5,7.2,2.0,tex('floral_jacquard',1.2,'#5b3f7a',.6),H('#c59a3f',.9));
    pin('calderos',1.3,1.5,1.0);pin('frascos',2.9,6.1,1.9);pin('mesa',4.3,3.5,1.35);pin('hierbas',3.5,3.6,2.4);pin('barriles',6.95,5.5,.95)
    gato(6.9,4.2,0.34,40,1.4); pin('gata',6.9,4.2,0.34+.2); render('laboratorio',W,D,3.3)
def ballet():
    W,D=10,6.6; h=3.8; piso(W,D,tex('plank_flooring_02',2.4,'#e0b67a',.25,rough=.25)); p='#f0e4d6'
    pared('x',W,D,h,par(p),[(2.0,1.5,.35,3.1,'v'),(5.0,1.5,.35,3.1,'v'),(8.0,1.5,.35,3.1,'v')],corn='#fbf7ee'); pared('y',W,D,h,par(p),corn='#fbf7ee')
    esp=H('#dfe9ea',.02,1); box(.01,.5,.25,.05,6.1,2.75,esp); 
    for y in(.45,1.57,2.69,3.81,4.93,6.05): box(.0,y,.2,.09,y+.06,2.82,ORO(),.008)
    for z in(.18,2.76): box(.0,.45,z,.09,6.11,z+.07,ORO(),.008)
    mb=tex('oak_veneer_01',1.4); cyl(.38,.5,1.05,.025,5.6,mb,12,-90); [cyl(.38,y,0,.02,1.05,ORO(),10) for y in(.7,3.3,5.9)]
    cyl(.9,6.3,1.05,.025,8.2,mb,12,90,90); [cyl(x,6.3,0,.02,1.05,ORO(),10) for x in(1.1,3.5,6.5,8.9)]
    cr=H('#f6dede',.9); [cortina('x',x+s*.95,W,D,.05,3.35,cr,.45) for x in(2,5,8) for s in(-1,1)]; [barral('x',x-1.2,x+1.2,W,D,3.37) for x in(2,5,8)]
    P('painted_wooden_bench',9.3,4.7,-90,0,1.05); ro=H('#efb3ba',.35)
    for (x,y,r) in ((9.2,4.5,20),(9.2,4.8,-25)): o=ball(x,y,.56,.1,ro,sz=.5,sx=.45,sy=1.35,sub=3,rot=r)
    for (x,y,r) in ((3.5,2.7,35),(3.95,2.4,70)): o=ball(x,y,.07,.19,ro,sz=.42,sx=.42,sy=1.4,sub=3,rot=r); 
    v=[];f=[]
    for i in range(60): t=i/59; a=t*9; x=3.9+t*1.3+.16*math.sin(a); y=2.3-t*.5+.2*math.cos(a*.8); v+=[(x,y,.012),(x+.02,y+.035,.014)]
    obj(v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(59)],ro)
    # caja de musica (con bailarina)
    P('chinese_stool',9.1,2.6,0,0,1.0); box(8.95,2.48,.63,9.25,2.72,.76,tex('rosewood_veneer1',.6),.01); o=box(8.95,2.72,.76,9.25,2.735,.98,tex('rosewood_veneer1',.6),.006); cyl(9.1,2.6,.76,.004,.08,ORO(),6); lathe(9.1,2.6,.84,[(.045,0),(.01,.02),(.012,.05)],H('#fbe3ea',.5),14); ball(9.1,2.6,.91,.011,H('#f0cdb0',.5))
    for (ra,h) in ((1.9,'#8a5a34'),(1.8,'#e9cfa0'),(1.15,'#8a5a34'),(1.08,'#d9b070')): lathe(5.3,3.3,.001+(2-ra)*.003,[(ra,0),(ra,.001)],H(h,.3),64)
    # maniqui con tutu
    tx,ty=7.6,1.5; cyl(tx,ty,0,.2,.04,ORO(),20); cyl(tx,ty,.04,.018,.95,ORO(),10); rs=H('#f7d3da',.8); lathe(tx,ty,.95,[(.17,0),(.125,.16),(.13,.24),(.175,.4),(.165,.5),(.06,.55),(.045,.62)],H('#efb3ba',.5),24); ball(tx,ty,1.6,.045,ORO())
    for k in range(6):
        v=[];f=[]
        for i in range(97):
            a=2*math.pi*i/96; rr=.56-.05*k+.015*math.sin(a*24+k); z=1.03-.028*k+.022*math.sin(a*24+k*1.7); v+=[(tx+.15*math.cos(a),ty+.15*math.sin(a),1.0-.01*k),(tx+rr*math.cos(a),ty+rr*math.sin(a),z)]
        obj(v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(96)],rs,smooth=True)
    P('antique_ceramic_vase_01',1.0,1.0,0,0,1.6); [ball(1.0+R.gauss(0,.14),1.0+R.gauss(0,.14),.95+R.uniform(-.08,.22),.055,H(R.choice(['#f6b9cc','#fbeef2','#e88aa0']),.7),sub=2) for _ in range(34)]; [cyl(1.0+R.gauss(0,.05),1.0+R.gauss(0,.05),.6,.006,.4,H('#56803a'),5) for _ in range(12)]
    P('vintage_cabinet_01',9.55,.0001+1.2,-90,0,.0001) if 0 else None; P('potted_plant_01',9.4,6.0,0,0,1.25); P('wicker_basket_02',9.3,3.9,0,0,1.2); almo(9.2,1.1,-60,0,.9,'#efb3ba')
    P('Chandelier_01',5.0,3.2,0,3.75,1.3); light(5,3.2,3.0,120,'#ffe7c0',.3)
    pin('espejo',.05,2.6,1.9);pin('zapatillas',3.7,2.5,.12);pin('barra',3.5,6.3,1.08);pin('caja',9.1,2.6,.95)
    gato(5.3,3.3,0.01,45,1.4); pin('gata',5.3,3.3,0.01+.2); render('ballet',W,D,3.8)
def onsen():
    W,D=9.6,8; h=3.2; dk=tex('hinoki_planks',1.9,'#c79a66',.25); box(0,0,-.06,W,2.6,0,dk); box(0,2.6,-.06,1.1,D,0,dk); pi=tex('dark_rock',2.4,'#8a8d88',.35)
    box(W-1.0,2.6,-.06,W,D,0,pi); box(1.1,D-1.0,-.06,W-1,D,0,pi); box(-.16,0,-.55,W,D+.16,-.5,H('#6a4a30')); [box(a,b,-.5,c,d,-.06,H('#6a4a30')) for (a,b,c,d) in((-.16,0,W,2.6),(-.16,2.6,1.1,D+.16),(W-1,2.6,W,D-1.001),(1.101,D-1,W,D+.16))]
    pared('x',W,D,h,tex('bamboo_wall_02',1.6),[(6.9,2.2,.9,2.5,'v')],corn='#5a3b28'); pared('y',W,D,h,tex('bamboo_wall_02',1.6),[(1.2,1.0,0,2.15,'p#3a5a63')],corn='#5a3b28')
    ag,n,l,b=nodes('agua'); b.inputs['Base Color'].default_value=(*hx('#5fb3ad'),1); b.inputs['Roughness'].default_value=.04; b.inputs['Alpha'].default_value=.78; no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.2; bu=n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.25; l.new(no.outputs[0],bu.inputs['Height']); l.new(bu.outputs[0],b.inputs['Normal'])
    box(1.1,2.6,-.5,W-1,D-1,-.48,tex('clean_pebbles',1.5)); box(1.1,2.6,-.48,W-1,D-1,-.1,ag)
    import itertools
    per=[(1.15+i*.47,2.62) for i in range(16)]+[(8.6,2.9+i*.5) for i in range(9)]+[(1.2+i*.5,7.02) for i in range(15)]+[(1.12,3.0+i*.5) for i in range(8)]
    ro=tex('dark_rock',1.1,'#9a9c94',.3)
    for (x,y) in per: o=ball(x+R.uniform(-.08,.08),y+R.uniform(-.08,.08),.02,R.uniform(.24,.38),ro,sz=R.uniform(.5,.8),sx=R.uniform(.9,1.3),sub=3,rot=R.uniform(0,180)); dm=o.modifiers.new('d','DISPLACE'); t=bpy.data.textures.new('n','CLOUDS'); t.noise_scale=.25; dm.texture=t; dm.strength=.14; dm.texture_coords='GLOBAL'
    for (x,y,s) in ((7.9,6.6,1),(8.5,5.7,.7),(7.1,7.15,.75)): o=ball(x,y,.3*s,.75*s,ro,sz=1.1,sub=4); dm=o.modifiers.new('d','DISPLACE'); t=bpy.data.textures.new('n','CLOUDS'); t.noise_scale=.4; dm.texture=t; dm.strength=.35; dm.texture_coords='GLOBAL'
    cyl(7.5,6.45,.75,.05,1.0,tex('bamboo_wall_02',.8,'#a9b06a',.6),12,-70,115) ; 
    for i in range(3): box(7.02+i*.03,6.05,-.1,7.05+i*.03,6.08,.72,glass('#dff5f2',.55,.05,.6))
    for (x,y) in ((3.0,4.0),(3.4,4.5),(5.3,5.6),(4.6,3.6),(6.2,4.4)): cyl(x,y,-.085,.05,.02,H('#f0b53a',.5),14)   # yuzus / patito
    o=cyl(4.1,5.2,-.1,.34,.05,tex('hinoki_planks',.8),26); P('tea_set_01',4.1,5.2,30,-.05,.0001) if 0 else None; lathe(4.1,5.2,-.05,[(.05,0),(.09,.05),(.07,.13),(.02,.15)],H('#4f6f63',.3)); [lathe(4.1+dx,5.2+dy,-.05,[(.02,0),(.035,.05)],H('#4f6f63',.3),12) for dx,dy in((.18,.05),(-.17,.08))]
    P('chinese_screen_panels',2.7,.7,0,0,1.15); P('wooden_bucket_02',4.6,1.1,0); P('wooden_bucket_02',5.3,1.6,30,0,.7); P('wooden_stool_02',5.4,.8,0,0,1.5); P('wooden_stool_02',6.1,1.2,40,0,1.5); 
    for i in range(4): box(6.9,.9,.45+i*.07,7.5,1.3,.515+i*.07,tex('knitted_fleece',.5,['#f5efe2','#f2c32e','#f5efe2','#cfe0d6'][i],.7),.025)
    P('painted_wooden_bench',0,0) if 0 else box(6.7,.8,.38,8.3,1.4,.45,dk,.01); [box(x,.9,0,x+.08,1.3,.38,dk) for x in(6.8,8.1)]
    P('wooden_lantern_01',.6,3.3); light(.6,3.3,.35,9); P('wooden_lantern_01',9.1,3.3); light(9.1,3.3,.35,9); P('wooden_lantern_01',.55,7.3); light(.6,7.2,.4,9)
    for (x,y,k,s) in ((9.1,7.4,0,1.0),(9.2,6.6,2,.9),(2.2,7.55,1,1.0),(3.6,7.6,3,.9),(9.1,4.6,1,.8)): P('fern_02',x,y,k*80,0,s*1.2,k)
    # bambu vivo
    for i in range(14): x=4.4+R.uniform(0,1.6); y=7.45+R.uniform(0,.4); hh=R.uniform(1.8,2.9); cyl(x,y,0,.025,hh,H('#7a9a4a',.4),8); [ (lambda o:(setattr(o,'rotation_euler',(R.uniform(-.5,.9),R.uniform(-.6,.6),R.uniform(0,6.3)))))(ball(x+R.uniform(-.2,.2),y+R.uniform(-.25,.05),R.uniform(.9,hh),.1,H(R.choice(['#6f9440','#8aae52']),.5),sz=.08,sx=.22,sub=2)) for _ in range(9)]
    light(5,4.8,2.7,110,'#ffe2b0',.3)
    pin('agua',5.2,4.6,0);pin('biombo',2.7,.7,1.5);pin('toallas',7.2,1.1,.75);pin('bandeja',4.1,5.2,.1);pin('cana',7.2,6.3,.8)
    gato(8.0,1.1,0.45,30,1.4); pin('gata',8.0,1.1,0.45+.2); render('onsen',W,D,h)
def invernadero():
    W,D=9.6,7.4; h=3.1; piso(W,D,tex('cobblestone_large_01',2.6)); ve=H('#3f6a55',.45,.3); lad=tex('coral_stone_wall',1.8)
    g=glass('#cfe9df',.16,.08,.12)
    box(0,D,0,W,D+.14,.7,lad); box(-.14,0,0,0,D,.7,lad)
    for i in range(9): x=i*W/8; box(x-.04,D,.7,x+.04,D+.08,h,ve)
    for i in range(7): y=i*D/6; box(-.08,y-.04,.7,0,y+.04,h,ve)
    for z in(.7,1.9,h): box(0,D,z,W,D+.08,z+.07,ve); box(-.08,0,z,0,D,z+.07,ve)
    box(0,D+.03,.7,W,D+.04,h,g); box(-.04,0,.7,-.03,D,h,g)
    for i in range(7):   # techo a dos aguas, abierto hacia el lector
        y=i*D/6; a=Vector((0,y,h)); b_=Vector((2.6,y,h+1.7)); d=b_-a; o=box(-.03,-.03,0,.03,.03,d.length,ve); o.location=a; o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    obj([(0,0,h),(0,D,h),(2.6,D,h+1.7),(2.6,0,h+1.7)],[(0,1,2,3)],g); box(2.55,0,h+1.66,2.65,D,h+1.74,ve); obj([(0,D+.03,h),(5.2,D+.03,h),(2.6,D+.03,h+1.7)],[(0,1,2)],g)
    b_=Vector((2.6,D,h+1.7)); d=Vector((5.2,D,h))-b_; o=box(-.03,-.03,0,.03,.03,d.length,ve); o.location=b_; o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    k=tex('wood_floor_deck',1.5,'#9a7a54',.3)
    def mesa(x0,y0,x1,y1,z=.82): box(x0,y0,z-.06,x1,y1,z,k,.01); [box(x,y,0,x+.08,y+.08,z-.06,k) for x in(x0+.05,x1-.13) for y in(y0+.05,y1-.13)]; box(x0+.05,y0+.08,.25,x1-.05,y1-.08,.29,k)
    mesa(.15,1.0,.95,6.9); mesa(1.4,6.5,8.6,7.25); mesa(3.3,2.9,6.9,4.2)
    PL=['fern_02','calathea_orbifolia_01','anthurium_botany_01','celandine_01','nettle_plant','periwinkle_plant']
    def pone(x,y,z,k=1): q=R.choice(PL); maceta(x,y,q,R.randrange(6),R.uniform(1.0,1.35)*k,{'fern_02':.95,'calathea_orbifolia_01':1.5,'anthurium_botany_01':1.35,'celandine_01':2.2,'nettle_plant':3.2,'periwinkle_plant':1.9}[q]*k,z)
    for i in range(14): pone(.55+R.uniform(-.12,.12),1.25+i*.41,.82)
    for i in range(16): pone(1.7+i*.43,6.9+R.uniform(-.1,.1),.82)
    for i in range(8): pone(3.6+(i%4)*.55,3.2+(i//4)*.6,.82)
    for i in range(8): pone(1.8+i*.85,6.85,.29)
    P('wooden_crate_01',6.3,3.3,10,.82,.8); P('wooden_bowl_01',6.3,3.85,0,.82); 
    for s in(-1,1): box(5.65+s*.13-.13,3.1,.82,5.65+s*.13+.13,3.45,.85,H('#f3e6c6',.9),.008)
    P('potted_plant_01',8.8,5.6,0,0,1.4); P('potted_plant_02',8.9,4.2,60,0,1.3); P('pachira_aquatica_01',2.1,2.1,0,.25,1.25,6); P('ceramic_pot',2.1,2.1,0,0,.95); P('potted_plant_02',1.8,5.4,0,0,1.0); P('island_tree_02',8.3,1.5,0,.3,.62) if 0 else None
    for x in(7.9,8.9): P('planter_box_02',x,2.6,90,0,1.0); [P(R.choice(PL[:3]),x,2.15+j*.42,j*70,.34,.6,j) for j in range(3)]
    [pone(x,y,0,1.5) for (x,y) in ((1.5,1.0),(2.9,1.1),(1.6,3.2),(2.6,5.5),(4.3,5.5),(6.4,5.6),(7.6,5.3),(7.0,1.0),(8.2,1.0),(9.0,1.2))]; P('wooden_bucket_02',4.1,1.5,0); P('wooden_bucket_01',5.0,1.2,30); P('wooden_stool_01',5.1,2.4,0,0,1.3)
    for (x,y) in ((3.2,6.3),(5.6,6.0),(7.6,6.4),(1.9,3.9)):
        for a in range(3): o=cyl(x+.14*math.cos(a*2.1),y+.14*math.sin(a*2.1),2.3,.004,1.0,HIE(),4)
        maceta(x,y,'fern_02',R.randrange(4),1.3,1.1,2.15)
    # valeriana (flores blancas) y la que llora
    for i in range(7): x,y=6.5+R.uniform(-.25,.25),4.0+R.uniform(-.15,.1); 
    for i in range(26): ball(6.55+R.uniform(-.22,.22),3.95+R.uniform(-.15,.15),1.25+R.uniform(0,.35),.022,H('#fbeef2',.6),sub=1)
    light(4.8,3.6,2.9,60,'#fff0cf',.3); light(1.2,4,2.6,30,'#d8ffe0',.3); faroles([(.1,.3,2.95),(.1,7.2,2.95)],.2,18); faroles([(.3,7.25,2.95),(9.4,7.25,2.95)],.22,24)
    pin('mesa',5.0,3.5,1.25);pin('grimorio',5.65,3.25,.95);pin('colgantes',5.6,6.0,2.4);pin('valeriana',6.55,3.95,1.6);pin('muerden',.55,3.0,1.25)
    gato(5.1,2.4,0.56,40,1.4); pin('gata',5.1,2.4,0.56+.2); render('invernadero',W,D,4.3,sol=3,warm='#eafff0')
def jardin():
    W,D=15,12; import random as rr
    ti=H('#6a4a30',.9); box(-.0,0,-.55,W,D,-.08,ti); past=tex('brown_mud_leaves_01',2.5,'#5f7d34',.62); 
    # estanque rectangular con borde de piedra (como en la ilustracion)
    X0,Y0,X1,Y1=5.2,1.3,11.8,5.0
    for (a,b,c_,d) in ((0,0,W,Y0),(0,Y1,W,D),(0,Y0,X0,Y1),(X1,Y0,W,Y1)): box(a,b,-.08,c_,d,0,past)
    pz=tex('granite_tile',1.3,'#c9b894',.45)
    for (a,b,c_,d) in ((X0-.35,Y0-.35,X1+.35,Y0),(X0-.35,Y1,X1+.35,Y1+.35),(X0-.35,Y0,X0,Y1),(X1,Y0,X1+.35,Y1)): box(a,b,-.05,c_,d,.14,pz,.02)
    box(X0,Y0,-.5,X1,Y1,-.48,tex('clean_pebbles',1.6,'#2f6a6a',.5)); ag,n,l,b=nodes('agua'); b.inputs['Base Color'].default_value=(*hx('#2f8f94'),1); b.inputs['Roughness'].default_value=.05; b.inputs['Alpha'].default_value=.72; no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.6; bu=n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.3; l.new(no.outputs[0],bu.inputs['Height']); l.new(bu.outputs[0],b.inputs['Normal']); box(X0,Y0,-.48,X1,Y1,-.02,ag)
    for (x,y,r,h) in ((7,2.6,30,'#f07a3a'),(8.1,3.9,160,'#fbf3ea'),(9.6,2.3,80,'#f0a23a'),(10.4,3.9,210,'#e8552f'),(6.3,3.9,-40,'#fbf3ea')): ball(x,y,-.03,.13,H(h,.4),sz=.28,sx=.42,sy=1.7,sub=3,rot=r); q=math.radians(r); ball(x+math.sin(q)*.27,y-math.cos(q)*.27,-.03,.07,H(h,.4),sz=.15,sx=1.1,sy=.9,rot=r)
    for (x,y,s) in ((10.9,1.9,1),(11.2,2.4,.7),(6.0,1.9,.8),(5.8,4.4,1),(6.4,4.6,.7)): cyl(x,y,-.01,.24*s,.015,H('#5f8a3f',.5),20)
    for (x,y) in ((11.0,2.0),(5.85,4.35)): [ball(x+.05*math.cos(a),y+.05*math.sin(a),.06,.045,H('#f3b6c8',.5),sz=1.4) for a in (0,1.26,2.5,3.77,5)]
    # fuente del dragon
    box(8.0,Y1+.1,.0,9.0,Y1+.75,1.35,pz,.03); box(7.9,Y1+.02,1.35,9.1,Y1+.85,1.5,pz,.02); P('lion_head',8.5,Y1-.02,0,.5,1.7); 
    for i in range(3): o=box(8.44+i*.04,Y1-.32,-.02,8.47+i*.04,Y1-.29,.72,glass('#e6fbfa',.6,.05,.5))
    # pasto
    gm=[H(h,.8) for h in('#5f8a3a','#79a049','#4f7a34')]
    v=[];f=[[],[],[]]; 
    libre=lambda x,y: not (X0-.5<x<X1+.5 and Y0-.5<y<Y1+1.0) and not(.4<x<4.1 and 5.3<y<8.1) and not (((x-2.3)/2.1)**2+((y-10)/1.9)**2<1) and not(8.0<x<9.0 and y>5.5) and not(12.3<x<14.9 and 5.5<y<11.9)
    for m in range(3):
        v=[];f=[]
        for _ in range(15000):
            x,y=R.uniform(.03,W-.03),R.uniform(.03,D-.03)
            if not libre(x,y): continue
            a=R.uniform(0,3.14); w=.011; h=R.uniform(.05,.14); c_,s_=math.cos(a)*w,math.sin(a)*w; k=len(v); v+=[(x-c_,y-s_,0),(x+c_,y+s_,0),(x+R.uniform(-.04,.04),y+R.uniform(-.04,.04),h)]; f.append((k,k+1,k+2))
        obj(v,f,gm[m])
    # sendero
    for i in range(11): y=6.15+i*.55; box(8.5-.38+R.uniform(-.1,.1),y-.2,.0,8.5+.38+R.uniform(-.1,.1),y+.2,.05,pz,.03,R.uniform(-9,9))
    for i in range(7): x=4.75-(i%2)*.15; box(x-.32,.5+i*.72,0,x+.0+.2,.95+i*.72,.05,pz,.03,R.uniform(-9,9))
    # arena zen
    box(.5,5.4,0,4.0,8.0,.05,tex('coast_sand_01',1.6,'#efe2c4',.5)); [box(a,b,0,c_,d,.11,MAD(),.01) for (a,b,c_,d) in((.42,5.32,4.08,5.4),(.42,8.0,4.08,8.08),(.42,5.4,.5,8.0),(4.0,5.4,4.08,8.0))]
    sa=H('#d9c69c',.9); ro=tex('dark_rock',1.0,'#8f918a',.3); pr_=[(1.4,6.3,.42),(3.0,7.2,.32),(2.7,6.0,.2)]
    for i in range(22): y=5.5+i*.11; [box(.55+j*.17,y+.02*math.sin(j*.9+i*.1),.05,.55+(j+1)*.17,y+.018+.02*math.sin(j*.9+i*.1),.062,sa) for j in range(20) if all((.63+j*.17-a)**2+(y-b_)**2>(c_+.28)**2 for a,b_,c_ in pr_)]
    for (a,b_,c_) in pr_:
        for k in(1,2): bpy.ops.mesh.primitive_torus_add(location=(a,b_,.05),major_radius=c_+k*.11,minor_radius=.014,major_segments=40,minor_segments=6); bpy.context.object.data.materials.append(sa)
        o=ball(a,b_,.1,c_,ro,sz=.9,sub=4); dm=o.modifiers.new('d','DISPLACE'); t=bpy.data.textures.new('n','CLOUDS'); t.noise_scale=.3; dm.texture=t; dm.strength=.2; dm.texture_coords='GLOBAL'
    # pabellon
    cx,cy=2.3,10.0; cyl(cx,cy,0,1.75,.22,pz,6,0,30); cyl(cx,cy,.22,1.6,.05,tex('hinoki_planks',1.2),6,0,30); rj=H('#8f3a2c',.5)
    V=[(cx+1.4*math.cos(math.radians(60*i+30)),cy+1.4*math.sin(math.radians(60*i+30))) for i in range(6)]
    for i,(x,y) in enumerate(V):
        cyl(x,y,.25,.075,2.1,rj,12); x2,y2=V[(i+1)%6]; 
        for z in(.72,2.2): 
            if z<1 and i in(3,4): continue
            dd=Vector((x2-x,y2-y,0)); o=box(0,-.03,0,dd.length,.03,.07,rj); o.location=(x,y,z); o.data.transform(Matrix.Translation((dd.length/2,0,0))); o.rotation_euler[2]=math.atan2(dd.y,dd.x)
    tj=tex('grey_roof_tiles',1.2,'#4f6f63',.45); prof=[(2.25,2.38),(2.2,2.34),(1.6,2.58),(1.0,2.95),(.5,3.4),(.12,3.85)]
    vv=[];ff=[]
    for (r,z) in prof: vv+=[(cx+r*(1.06 if r>2 else 1)*math.cos(math.radians(60*i+30)),cy+r*math.sin(math.radians(60*i+30)),z+(.12 if r>2 else 0)) for i in range(6)]
    for j in range(len(prof)-1): ff+=[(j*6+i,j*6+(i+1)%6,(j+1)*6+(i+1)%6,(j+1)*6+i) for i in range(6)]
    obj(vv,ff,tj); ball(cx,cy,3.95,.12,ORO(),sz=1.5); P('chinese_tea_table',cx,cy,0,.27,.75); P('tea_set_01',cx,cy,20,.64,.5); [almo(cx+d,cy-.1,d*60,.27,.45,'#d9a62e') for d in(-.75,.75)]; light(cx,cy,2.0,25)
    # cerezo
    def cerezo(x,y,s):
        br=tex('bamboo_wall_02',1,'#4a332a',.85); pts=[]
        def rama(p,d,L,r,k):
            q=p+d*L; o=lathe(0,0,0,[(r,0),(r*.68,L)],br,9); o.location=p; o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
            if k==0 or k==1: pts.append(q); pts.append((p+q)/2)
            if k: 
                for i in range(3): e=Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-.05,.6))); rama(q,(d*.75+e*.85).normalized(),L*.72,r*.62,k-1)
        rama(Vector((x,y,0)),Vector((.12,-.08,1)).normalized(),1.25*s,.17*s,4)
        fl=[H(h,.7) for h in('#f6b9cc','#fbd6e0','#ee93b0')]
        for m in range(3):
            v=[];f=[]
            for p in pts:
                for _ in range(26):
                    c_=p+Vector((R.gauss(0,.2),R.gauss(0,.2),R.gauss(.03,.16)))*s; a=Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1))).normalized(); b_=a.orthogonal().normalized()*.045; e=a.cross(b_).normalized()*.045; k=len(v); v+=[c_-b_,c_-e,c_+b_,c_+e]; f.append((k,k+1,k+2,k+3))
            obj(v,f,fl[m])
        v=[];f=[]
        for _ in range(500): px,py=x+R.gauss(0,1.2),y+R.gauss(0,1.2); k=len(v); v+=[(px-.03,py,.1),(px,py-.03,.1),(px+.03,py,.1),(px,py+.03,.1)]; f.append((k,k+1,k+2,k+3))
        obj(v,f,fl[1])
    cerezo(5.9,8.3,1.15)
    # arco de glicinas
    ma=tex('dark_wood',1)
    for x in(7.75,9.25):
        for y in(9.0,9.9): cyl(x,y,0,.06,2.2,ma,10)
    for y in(9.0,9.9):
        for i in range(12): a0,a1=math.pi*i/12,math.pi*(i+1)/12; p0=Vector((8.5+.75*math.cos(a0),y,2.2+.6*math.sin(a0))); p1=Vector((8.5+.75*math.cos(a1),y,2.2+.6*math.sin(a1))); o=cyl(0,0,0,.05,(p1-p0).length*1.1,ma,8); o.location=p0; o.rotation_euler=(p1-p0).to_track_quat('Z','Y').to_euler()
    gl=[H(h,.7) for h in('#9a84cf','#b9a6e3','#7f68b8')]; ho=[H(h,.7) for h in('#6f9440','#56803a')]
    for i in range(150):
        a=R.uniform(-.1,math.pi+.1); x=8.5+.82*math.cos(a); y=R.uniform(8.9,10.0); z=2.25+.62*math.sin(a); L=R.uniform(.25,.6)
        for j in range(12): t=j/12; r=.07*(1-t)+.012; ball(x+R.uniform(-r,r),y+R.uniform(-r,r)*1.0-.03,z-t*L,.046*(1.15-t*.6),gl[j%3],sub=1)
    v=[];f=[]
    for _ in range(1500): a=R.uniform(-.15,math.pi+.15); c_=Vector((8.5+R.gauss(.84,.06)*math.cos(a),R.uniform(8.8,10.1),2.25+R.gauss(.68,.06)*math.sin(a) if a>0 and a<math.pi else R.uniform(.6,2.2))); q=Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1))).normalized()*.05; e=q.orthogonal().normalized()*.03; k=len(v); v+=[c_-q,c_-e,c_+q,c_+e]; f.append((k,k+1,k+2,k+3))
    obj(v,f,ho[0])
    # camelias del padre
    def camelia(x,y,s,h='#c9304a'):
        v=[];f=[]
        for _ in range(900): d=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()*R.uniform(.72,1)*.55*s; c_=Vector((x,y,.5*s))+Vector((d.x,d.y,d.z*.9)); 
        for _ in range(1500): d=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()*R.uniform(.7,1)*.55*s; c_=Vector((x+d.x,y+d.y,max(.05,.5*s+d.z*.9))); q=Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-.4,1))).normalized()*.06; e=q.orthogonal().normalized()*.035; k=len(v); v+=[c_-q,c_-e,c_+q,c_+e]; f.append((k,k+1,k+2,k+3))
        obj(v,f,H('#2f5d34',.35))
        for _ in range(20): d=Vector((R.gauss(0,1),R.gauss(0,1)-.3,abs(R.gauss(0,1)))).normalized()*.56*s; ball(x+d.x,y+d.y,.5*s+d.z*.9,.06,H(h,.5),sz=.75,sub=2); ball(x+d.x*1.06,y+d.y*1.06,.5*s+d.z*.96+.02,.02,H('#f2c32e',.5),sub=1)
    for (x,y,s,h) in ((12.9,11.2,1.3,'#c9304a'),(13.9,10.5,1.5,'#d9485f'),(13.2,9.3,1.15,'#f3e3e3'),(14.2,8.6,1.3,'#c9304a'),(13.3,7.6,1.1,'#e88aa0'),(14.2,6.9,1.2,'#c9304a'),(13.3,6.1,1.0,'#f3e3e3')): camelia(x,y,s,h)
    # cuatro macetas vacias (una rota)
    for (x,y) in ((1.3,1.2),(3.0,1.2),(3.0,2.9)): P('planter_pot_clay',x,y,0,0,2.1)
    for i in range(7): o=(lambda a,b: box(a,b,.06,a+.2,b+.13,.09,H('#b5633c',.8),.004,R.uniform(0,180)))(1.2+R.uniform(-.25,.25),2.8+R.uniform(-.2,.2))
    # farol de piedra y demas
    def toro(x,y): cyl(x,y,0,.22,.1,pz,8); cyl(x,y,.1,.09,.6,pz,8); cyl(x,y,.7,.24,.08,pz,6); [box(x+a-.03,y+b_-.03,.78,x+a+.03,y+b_+.03,1.05,pz) for a in(-.13,.13) for b_ in(-.13,.13)]; ball(x,y,.9,.06,emis('#ffc56a',20)); lathe(x,y,1.05,[(.36,0),(.3,.07),(.08,.24),(.04,.34)],pz,6); light(x,y-.3,.9,8)
    toro(12.6,1.6); toro(4.7,9.9); P('outdoor_table_chair_set_01',11.0,7.7,70,0,1.05); P('tea_set_01',11.0,7.7,0,.78,.0001) if 0 else None
    P('garden_gnome',12.3,8.3,-20,0,.8); [P('fern_02',x,y,x*40,0,1.1,int(x)) for (x,y) in((4.4,5.6),(12.6,5.2),(4.6,1.0),(12.5,.7),(7.3,6.1),(10.0,6.0),(.6,8.7),(6.6,11.4))]; P('potted_plant_02',9.9,10.4,0,0,1.1); P('potted_plant_02',7.0,10.3,70,0,1.0); P('rock_moss_set_01',0,0) if 0 else None
    pin('fuente',8.5,5.1,1.0);pin('estanque',7.4,2.4,.05);pin('camelias',13.8,8.6,1.2);pin('macetas',1.5,2.5,.4);pin('cerezo',5.9,8.3,3.2);pin('arena',2.3,6.6,.3);pin('pabellon',2.3,10,2.9);pin('glicinas',8.5,9.2,2.5);pin('mesita',11.0,7.7,.8)
    gato(6.6,5.16,0.14,10,1.4); pin('gata',6.6,5.16,0.14+.2); render('jardin',W,D,4.3,res=1700,sol=3.6,sky=.7)
for a in sys.argv[1:]:
    if not a.startswith('-'): globals()[a]()
