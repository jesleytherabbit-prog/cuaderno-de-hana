# La fachada de la portada, armada con recortes de fotos (Poly Haven y ambientCG, CC0) y la ola de Hokusai.
import random,math,glob,json,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter,ImageOps,ImageChops,ImageEnhance
from hojas import piezas
A='/home/claude/assets/'; W='/home/claude/cuaderno-de-hana/casa-camberley/img/'; R=random.Random(11); CW,CH=1600,1130; J={}; X=.0
def foto(p,esc=1): i=Image.open(glob.glob(A+p)[0]).convert('RGB'); return i.resize((int(i.width*esc),int(i.height*esc)),Image.LANCZOS)
def tapiz(t,w,h):
    o=Image.new('RGB',(w,h)); [o.paste(t,(x,y)) for x in range(0,w,t.width) for y in range(0,h,t.height)]; return o
def tono(i,c,k): return Image.blend(i,ImageChops.multiply(i,Image.new('RGB',i.size,c)),k)
def brillo(i,b,s=1,c=1): return ImageEnhance.Contrast(ImageEnhance.Color(ImageEnhance.Brightness(i).enhance(b)).enhance(s)).enhance(c)
def masc(pol,k=2):
    m=Image.new('L',(CW*k,CH*k)); ImageDraw.Draw(m).polygon([(x*k,y*k) for x,y in pol],fill=255); return m.resize((CW,CH),Image.LANCZOS)
def tijera(pol,j=1.6,paso=38):   # borde cortado a mano
    o=[]
    for (a,b),(c,d) in zip(pol,pol[1:]+pol[:1]):
        n=max(1,int(math.hypot(c-a,d-b)/paso)); o+=[(a+(c-a)*i/n+R.uniform(-j,j),b+(d-b)*i/n+R.uniform(-j,j)) for i in range(n)]
    return o
def rasgado(pol,j=5):
    q=tijera(pol,0,6); f=[R.uniform(0,6.28) for _ in range(4)]; return [(x+j*(.6*math.sin(i*.31+f[0])+.5*math.sin(i*.83+f[1]))+R.uniform(-1.3,1.3),y+j*(.6*math.sin(i*.27+f[2])+.5*math.sin(i*.71+f[3]))+R.uniform(-1.3,1.3)) for i,(x,y) in enumerate(q)]
def capa(im,pol=None,m=None):
    b=im.convert('RGBA') if im.size==(CW,CH) else Image.new('RGBA',(CW,CH)); b.putalpha(m if m is not None else masc(pol)); return b
def borde(b,n=5,c=(255,253,246)):
    a=b.split()[3].point(lambda v:255 if v>80 else 0)
    e=Image.fromarray(cv2.dilate(np.array(a),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1)))).filter(ImageFilter.GaussianBlur(.8)); o=Image.new('RGBA',b.size,c+(0,)); o.putalpha(e); o.alpha_composite(b); return o
def sombra(base,pieza,x,y,d=3,bl=4,op=.42):   # pega una pieza con su sombra de papel
    x,y=int(x),int(y); p=Image.new('RGBA',base.size); p.paste(pieza,(x,y)); a=p.split()[3]; s=Image.new('RGBA',base.size,(30,22,10,0)); s.putalpha(ImageChops.offset(a,d,d+1).filter(ImageFilter.GaussianBlur(bl)).point(lambda v:int(v*op))); base.alpha_composite(s); base.alpha_composite(p)
def guarda(n,b,z=1,q=84):
    bb=b.getbbox(); b.crop(bb).save(W+'col_'+n+'.webp',quality=q); J[n]=[round(bb[0]/CW*100,2),round(bb[1]/CH*100,2),round((bb[2]-bb[0])/CW*100,2),round((bb[3]-bb[1])/CH*100,2)]; print(n,bb)
def hoja(p,t,rot,c=None,k=.9,al=1):
    p=p.copy(); p.thumbnail((t,t),Image.LANCZOS)
    if c:
        g=ImageOps.autocontrast(p.convert('L'),cutoff=3); q=ImageOps.colorize(g,c[0],c[2],mid=c[1]); q.putalpha(p.split()[3]); p=q
    if al!=1: r=brillo(p.convert('RGB'),al); r.putalpha(p.split()[3]); p=r
    return p.rotate(rot,expand=True,resample=Image.BICUBIC)
def montar(n,pts,hs,ts,cols=None,bor=0,base=None):
    b=base or Image.new('RGBA',(CW,CH)); 
    for (x,y) in pts:
        h=hoja(R.choice(hs),R.randint(*ts),R.uniform(0,360),R.choice(cols) if cols else None,al=R.uniform(.78,1.12))
        sub=Image.new('RGBA',(h.width+16,h.height+16)); sombra(sub,h,5,4,2,2.2,.5); px,py=int(x-sub.width/2),int(y-sub.height/2); tmp=Image.new('RGBA',b.size); tmp.paste(sub,(px,py)); b.alpha_composite(tmp)
    return b
# 1 cielo y arboleda
p=Image.open('/tmp/pano1.png'); c=p.crop((640,120,1960,640)); c=brillo(c,1.12,.92); f=Image.new('RGB',(CW,CH)); f.paste(c.resize((1500,800),Image.LANCZOS),(50,40)); guarda('cielo',borde(capa(f,rasgado([(70,60),(1530,46),(1540,815),(60,820)])),6),q=80)
# 2 pasto
g=tapiz(foto('x-ambientcg-materials-grass/Grass004/2K-JPG/*Color.jpg',.42),CW,CH); g=brillo(g,1.55,1.05); cur=[(30+i*77,800-62*math.sin(math.pi*i/20)+R.uniform(-3,3)) for i in range(21)]
ps=borde(capa(g,rasgado(cur+[(1565,1050),(1200,1092),(700,1104),(300,1090),(38,1040)],5)),6)
cam=brillo(tapiz(foto('t-stone/cobblestone_floor_08/1k/*diff*',.34),CW,CH),1.25,.7); cm=borde(capa(cam,tijera([(648,860),(722,860),(800,1000),(905,1100),(690,1104),(650,1000)],3)),4); sombra(ps,cm,0,0); guarda('pasto',ps,q=78)
# 3 casa
pi=foto('t-stone/coral_stone_wall/1k/*diff*',.62); pi=brillo(tono(pi,(255,236,200),.6),1.32,.85,.9); muro=tapiz(pi,CW,CH); casa=Image.new('RGBA',(CW,CH))
tj=brillo(tapiz(foto('x-ambientcg-materials-roofing-tiles/RoofingTiles005/2K-JPG/*Color.jpg',.3),CW,CH),.98,.8); tj2=tapiz(foto('x-ambientcg-materials-roofing-tiles/RoofingTiles003/2K-JPG/*Color.jpg',.32),CW,CH); cr=tono(foto('t-stone/coral_stone_wall/1k/*diff*',.3),(235,200,160),.8)
def pega(im,pol,n=4,**k): sombra(casa,borde(capa(im,tijera(pol)),n),0,0,**k)
lad=tapiz(brillo(cr,1.0,.9),CW,CH)
for (x,y,h) in ((1010,262,110),(1095,272,100),(560,262,110)): pega(lad,[(x,y),(x+52,y),(x+52,y+h),(x,y+h)]); pega(lad,[(x-8,y-14),(x+60,y-14),(x+60,y+4),(x-8,y+4)],3); [pega(lad,[(x+q,y-40),(x+q+14,y-40),(x+q+16,y-12),(x+q-2,y-12)],2) for q in(8,30)]
pega(brillo(muro,.93),[(880,470),(1172,470),(1172,884),(880,884)]); pega(tj,[(800,330),(1135,330),(1204,486),(870,486)])
pega(muro,[(462,440),(685,240),(908,440),(908,886),(462,886)])
blanco=brillo(tapiz(foto('t-wood-3/white_planks_clean/1k/*diff*',.5),CW,CH) if glob.glob(A+'t-wood-3/white_planks_clean/1k/*diff*') else Image.new('RGB',(CW,CH),(246,238,218)),1.08)
for pol in ([(428,462),(685,222),(685,256),(452,478)],[(942,462),(685,222),(685,256),(918,478)],[(452,655),(918,655),(918,672),(452,672)],[(452,872),(1180,872),(1180,892),(452,892)]): pega(blanco,pol,3)
guarda('casa',casa,q=82)
# 4 ventanas: marco de la puerta vidriada de verdad, blanqueado; adentro, la habitacion
d=piezas('Door001')[0]; d=d.crop((0,0,d.width,int(d.height*.70))); gr=ImageOps.colorize(ImageOps.autocontrast(d.convert('L')),(120,104,82),(255,250,236),mid=(238,228,204)); gr.putalpha(d.split()[3]); marco=gr
O='/home/claude/casa3d/out/'; tela=tapiz(foto('t-textiles-and-leather/gingham_check/1k/*diff*',.16),400,400); tela=tono(tela,(255,205,90),.6)
def adentro(k,cx,cy,an,w,h):
    im=Image.open(O+k+'.png').convert('RGBA'); f=Image.new('RGBA',im.size,(70,52,36,255)); f.alpha_composite(im); a=an*im.width; b=a*h/w; x,y=cx*im.width-a/2,cy*im.height-b/2; return brillo(f.convert('RGB').crop((int(x),int(y),int(x+a),int(y+b))).resize((w,h),Image.LANCZOS),1.12,1.1)
V=[('biblioteca',685,372,62,92,.47,.33,.14),('hana',576,540,92,138,.45,.42,.2),('pasillo',794,540,92,138,.53,.42,.14),('cocina',527,772,80,126,.27,.36,.2),('sala',843,772,80,126,.27,.42,.2),('huesped1',1030,570,84,126,.4,.45,.26),('despacho',1030,770,84,126,.42,.45,.24)]
VJ={}
for (k,x,y,w,h,cx,cy,an) in V:
    b=Image.new('RGBA',(CW,CH)); x0,y0=x-w//2,y-h//2; v=Image.new('RGBA',(w,h),(255,255,255,255)); v.paste(adentro(k,cx,cy,an,w,h),(0,0))
    for s in(0,1):
        pol=[(0,0),(w*.36,0),(w*.2,h*.55),(w*.08,h*.62),(0,h*.62)]; pol=[(w-a,c_) for a,c_ in pol] if s else pol; m=Image.new('L',(w,h)); ImageDraw.Draw(m).polygon(pol,fill=255); sm=m.filter(ImageFilter.GaussianBlur(4)).point(lambda q:int(q*.5)); v.paste(Image.new('RGB',(w,h),(40,26,10)),(0,0),sm); v.paste(tela.crop((0,0,w,h)),(0,0),m)
    fm=marco.resize((w+20,h+20),Image.LANCZOS); b.paste(v,(x0,y0)); sombra(b,fm,x0-10,y0-10,2,3,.5); b=borde(b,3)
    for (yy,e,hh) in ((y0-24,16,14),(y0+h+10,20,13)): al=capa(blanco,tijera([(x0-e,yy),(x0+w+e,yy),(x0+w+e,yy+hh),(x0-e,yy+hh)],1)); sombra(b,borde(al,2),0,0,2,3)
    guarda('v_'+k,b,q=88)
# 5 puerta: el marco de piedra por un lado, las dos hojas por el otro
d=piezas('Door002')[0]; d=d.resize((192,int(192*d.height/d.width)),Image.LANCZOS); a=np.array(d.convert('RGB')).astype(int); osc=((a.sum(2)<330)&(np.array(d)[:,:,3]>200)).astype('uint8'); osc=cv2.morphologyEx(osc,cv2.MORPH_CLOSE,np.ones((13,13))); k_,l,s,_=cv2.connectedComponentsWithStats(osc); i=1+np.argmax(s[1:,4]); mk=(l==i).astype('uint8')*255; cs,_=cv2.findContours(mk,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); mk[:]=0; cv2.drawContours(mk,cs,-1,255,-1); bx=s[i][:4]; print('hojas',d.size,bx)
dx,dy=685-d.width//2,886-d.height
mi=Image.fromarray(mk); marcoP=d.copy(); marcoP.putalpha(ImageChops.multiply(d.split()[3],ImageOps.invert(mi))); b=Image.new('RGBA',(CW,CH)); hall=adentro('entrada',.56,.4,.3,int(bx[2]),int(bx[3])); ho=Image.new('RGBA',d.size); ho.paste(hall,(int(bx[0]),int(bx[1]))); ho.putalpha(mi); fo=Image.new('RGBA',d.size); fo.alpha_composite(ho); fo.alpha_composite(marcoP); b.paste(fo,(dx,dy)); guarda('marco',borde(b,4),q=88)
hj=d.copy(); hj.putalpha(mi); mit=int(bx[0]+bx[2]/2)
for n,(u0,u1) in (('hojaizq',(bx[0],mit)),('hojader',(mit,bx[0]+bx[2]))): b=Image.new('RGBA',(CW,CH)); q=hj.crop((int(u0),int(bx[1]),int(u1),int(bx[1]+bx[3]-5))); b.paste(q,(dx+int(u0),dy+int(bx[1]))); guarda(n,b,q=90)
# 6 hiedra, hoja por hoja
H1=piezas('LeafSet029')[:7]+piezas('LeafSet017')[:4]
pts=[]
for _ in range(64): t=R.random(); pts.append((470+R.gauss(0,16)+26*math.sin(t*7),880-t*470+R.uniform(-8,8)))
for _ in range(34): t=R.random(); pts.append((470+t*190,470-t*150+R.gauss(0,13)))
for _ in range(24): a=R.uniform(.15*math.pi,.95*math.pi); pts.append((685+104*math.cos(a)+R.gauss(0,6),762-112*math.sin(a)+R.gauss(0,8)))
for _ in range(40): t=R.random(); pts.append((1172+R.gauss(0,15),884-t*330))
R.shuffle(pts); guarda('hiedra',montar('h',pts,H1,(24,44)),q=82)
# 7 cerezo: tronco de corteza, flores hechas con hojas de haya tenidas de rosa
co=tapiz(brillo(foto('t-wood-3/rosewood_veneer1/1k/*diff*',.3),.75,.7),CW,CH); tr=Image.new('RGBA',(CW,CH))
def rama(ps_,w0,w1):
    L=[];Q=[]; n=len(ps_)
    for i,(x,y) in enumerate(ps_): a=ps_[max(0,i-1)]; c_=ps_[min(n-1,i+1)]; ux,uy=c_[0]-a[0],c_[1]-a[1]; m=math.hypot(ux,uy); w=(w0+(w1-w0)*i/(n-1))/2; L.append((x-uy/m*w,y+ux/m*w)); Q.append((x+uy/m*w,y-ux/m*w))
    sombra(tr,borde(capa(co,L+Q[::-1]),3),0,0)
rama([(292,800),(300,730),(262,660),(190,600)],22,8); rama([(300,760),(350,690),(420,640)],20,7); rama([(268,925),(288,850),(296,770),(305,690),(296,600)],46,12)
F=piezas('LeafSet001')+piezas('LeafSet024')[:6]; ro=[((196,92,122),(246,170,192),(255,232,238)),((214,120,148),(250,196,210),(255,244,246)),((178,72,106),(238,146,174),(255,216,228))]
pts=[]
for (x,y,rx,ry,n) in ((300,575,128,92,190),(185,612,88,66,110),(415,630,76,58,84),(245,510,92,62,90),(350,505,76,56,70)):
    for _ in range(n): a=R.uniform(0,6.28); r=math.sqrt(R.random()); pts.append((x+rx*r*math.cos(a),y+ry*r*math.sin(a)))
R.shuffle(pts); tr=montar('c',pts,F,(26,46),ro,base=tr); tr=montar('s',[(R.uniform(140,470),R.uniform(925,990)) for _ in range(26)],F,(18,30),ro,base=tr); guarda('cerezo',tr,q=82)
# 8 invernadero: cinco puertas vidriadas en fila
inv=Image.new('RGBA',(CW,CH)); dd=piezas('Door001')[0]; gv=ImageOps.colorize(ImageOps.autocontrast(dd.convert('L')),(20,44,34),(150,188,160),mid=(66,112,88)); gv.putalpha(dd.split()[3]); pw,ph=72,240; gv=gv.resize((pw,ph),Image.LANCZOS); x0,yb=1176,892
vid=Image.new('RGB',(CW,CH),(196,216,206)); pr=Image.open('/tmp/pano1.png').crop((1300,300,1700,560)).resize((400,250)); 
fondo=capa(vid,[(x0,yb-ph),(x0+90,yb-ph-110),(x0+180,yb-ph),(x0+270,yb-ph-110),(x0+360,yb-ph),(x0+360,yb),(x0,yb)]); ve=[((18,52,30),(64,120,58),(168,206,120)),None]; base=Image.new('RGBA',(CW,CH)); base.alpha_composite(fondo)
pts=[(R.uniform(x0+12,x0+348),yb-60-abs(R.gauss(0,62))) for _ in range(120)]; ad=montar('i',pts,piezas('LeafSet022')+piezas('LeafSet014')+piezas('LeafSet018'),(40,74)); 
for n,x in (('planta2',x0+30),('cala',x0+120),('planta1',x0+215),('antu',x0+268)): q=Image.open(O+f'fr_{n}.png'); q=q.crop(q.getbbox()); q.thumbnail((120,150)); ad.alpha_composite(q,(x,yb-40-q.height))
ad.putalpha(ImageChops.multiply(ad.split()[3],fondo.split()[3])); base.alpha_composite(ad); base.alpha_composite(Image.merge('RGBA',[*Image.new('RGB',(CW,CH),(226,240,232)).split(),fondo.split()[3].point(lambda v:int(v*.2))]))
for i in range(5): sombra(base,gv,x0+i*pw,yb-ph,2,3,.5)
vm=tapiz(gv.convert('RGB').crop((8,ph-60,64,ph-10)),CW,CH)
def liston(a,c_,w): ux,uy=c_[0]-a[0],c_[1]-a[1]; m=math.hypot(ux,uy); nx,ny=-uy/m*w/2,ux/m*w/2; sombra(base,capa(vm,[(a[0]+nx,a[1]+ny),(c_[0]+nx,c_[1]+ny),(c_[0]-nx,c_[1]-ny),(a[0]-nx,a[1]-ny)]),0,0,2,3)
for x in(x0,x0+180):
    for q in(30,60,90,120,150): liston((x+q,yb-ph),(x+q,yb-ph-110*(1-abs(q-90)/90)),4)
    liston((x+45,yb-ph-55),(x+135,yb-ph-55),4); liston((x-6,yb-ph+4),(x+90,yb-ph-114),13); liston((x+186,yb-ph+4),(x+90,yb-ph-114),13)
liston((x0-6,yb-ph),(x0+366,yb-ph),12); guarda('invernadero',borde(base,5),q=82)
# 9 estanque con la ola de Hokusai
ola=Image.open('/home/claude/codes/ukiyo-mar.webp').convert('RGBA'); of=Image.new('RGBA',ola.size,(214,222,206,255)); of.alpha_composite(ola); of=of.convert('RGB'); of=of.crop((0,470,430,760)); dob=Image.new('RGB',(860,290)); dob.paste(of,(0,0)); dob.paste(ImageOps.mirror(of),(430,0)); of=dob.resize((640,216),Image.LANCZOS); ag=Image.new('RGB',(CW,CH),(60,110,140)); ag.paste(of,(930,905)); es=Image.new('RGBA',(CW,CH)); 
gp=brillo(tapiz(foto('t-stone/granite_tile/1k/*diff*',.3),CW,CH),1.35,.6); E=[(968,926),(1470,926),(1530,1070),(930,1070)]; B=[(945,905),(1492,905),(1562,1094),(898,1094)]
sombra(es,borde(capa(gp,tijera(B,2)),5),0,0); 
for i in range(1,11): ImageDraw.Draw(es).line([(945+i*50,905),(968+i*46,926)],fill=(120,108,90,255),width=2); ImageDraw.Draw(es).line([(898+i*60,1094),(930+i*54.5,1070)],fill=(120,108,90,255),width=2)
es.alpha_composite(capa(ag,tijera(E,1.5))); s=Image.new('RGBA',(CW,CH)); ImageDraw.Draw(s).line([E[0],E[1]],fill=(10,20,30,150),width=16); s=s.filter(ImageFilter.GaussianBlur(7)); s.putalpha(ImageChops.multiply(s.split()[3],masc(E))); es.alpha_composite(s); es=montar('n',[(1040,1040),(1066,1050),(1420,955),(1440,968),(1400,966)],piezas('LeafSet018'),(44,58),base=es); guarda('estanque',es,q=84)
# 10 cosas sueltas
def suelta(n,f,x,yb_,h):
    q=Image.open(O+f'fr_{f}.png'); q=q.crop(q.getbbox()); q=q.resize((int(q.width*h/q.height),h),Image.LANCZOS); b=Image.new('RGBA',(CW,CH)); b.paste(q,(int(x-q.width/2),int(yb_-h))); guarda(n,borde(b,5),q=88)
suelta('leon','leon',1216,930,120); suelta('mac1','planta1',590,936,118); suelta('mac2','planta2',790,938,96); suelta('gnomo','gnomo',470,1010,112); suelta('farol','farol',915,930,104)
# camelias: hojas de laurel y petalos rojos
ca=montar('k',[(560*0+min(1548,1502+R.gauss(0,34)),842+R.gauss(0,34)) for _ in range(70)],piezas('LeafSet022')[1:4]+piezas('LeafSet001'),(34,56),[((14,40,26),(44,92,58),(120,160,96))]); rj=[((110,10,30),(200,38,62),(246,140,146))]
for (x,y) in ((1482,812),(1520,838),(1494,868),(1534,800),(1460,850)):
    for j in range(7): a=j*.9; h=hoja(F[6+j%6],30,math.degrees(-a)+90,rj[0]); z=Image.new('RGBA',(CW,CH)); sombra(z,h,x+10*math.cos(a)-h.width/2,y+10*math.sin(a)-h.height/2,1,2,.5); ca.alpha_composite(z)
    ImageDraw.Draw(ca).ellipse((x-5,y-5,x+5,y+5),fill=(244,196,60,255))
guarda('camelias',ca,q=84)
# cinta de papel de verdad para las etiquetas
for i,q in enumerate(piezas('Tape005')[1:4]): q=q.rotate(90,expand=True).resize((420,92),Image.LANCZOS); q.save(W+f'cinta{i+1}.webp',quality=84)
ORD=['cielo','pasto','invernadero','casa']+['v_'+v[0] for v in V]+['marco','hojaizq','hojader','hiedra','camelias','cerezo','estanque','leon','mac1','mac2','gnomo','farol']
o=Image.new('RGBA',(CW,CH),(246,239,223,255))
for n in ORD: q=Image.open(W+f'col_{n}.webp').convert('RGBA'); z=Image.new('RGBA',(CW,CH)); z.paste(q,(round(J[n][0]*CW/100),round(J[n][1]*CH/100))); sombra(o,z,0,0,3,5,.35)
o.convert('RGB').save('/tmp/col.png')
json.dump(dict(pos=J,orden=ORD),open('/tmp/col.json','w'))
