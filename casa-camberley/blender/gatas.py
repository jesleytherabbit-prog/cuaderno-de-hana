import cv2,numpy as np
from PIL import Image,ImageFilter
B='/home/claude/assets/pets/'; W='/home/claude/cuaderno-de-hana/casa-camberley/img/'
G=dict(retrato=115,entrada=28,cocina=102,sala=45,despacho=117,pasillo=74,hana=109,huesped1=6,huesped2=11,biblioteca=66,laboratorio=124,ballet=113,onsen=72,invernadero=20,jardin=64)
T=[]
for k,n in G.items():
    im=cv2.imread(f'{B}images/Bengal_{n}.jpg'); t=cv2.imread(f'{B}annotations/trimaps/Bengal_{n}.png',0)
    m=np.full(t.shape,cv2.GC_BGD,np.uint8); m[t==3]=cv2.GC_PR_FGD; m[t==1]=cv2.GC_PR_FGD; er=cv2.erode((t==1).astype(np.uint8),np.ones((5,5))); m[er>0]=cv2.GC_FGD
    dil=cv2.dilate((t==1).astype(np.uint8),np.ones((3,3))); m[(t==3)&(dil==0)]=cv2.GC_PR_BGD
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
    a=((m==1)|(m==3)).astype(np.uint8); c,l,s,_=cv2.connectedComponentsWithStats(a); a=(l==1+np.argmax(s[1:,4])).astype(np.uint8)*255; a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3))); a=cv2.GaussianBlur(a,(0,0),1.3); a=np.clip((a.astype(float)-110)*3,0,255).astype(np.uint8)
    p=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)); p.putalpha(Image.fromarray(a)); p=p.crop(p.getbbox()); z=(460 if k=='retrato' else 300)/max(p.size); p=p.resize((int(p.width*z),int(p.height*z)),Image.LANCZOS)
    N=7; q=Image.new('RGBA',(p.width+2*N+4,p.height+2*N+4)); q.paste(p,(N+2,N+2)); e=q.split()[3].point(lambda v:255 if v>90 else 0)
    for _ in range(N//2): e=e.filter(ImageFilter.MaxFilter(5))
    b=Image.new('RGBA',q.size,(255,253,246,0)); b.putalpha(e.filter(ImageFilter.GaussianBlur(1))); b.alpha_composite(q); b.save(W+'isis_'+k+'.webp',quality=88); T.append((k,b))
o=Image.new('RGB',(1500,960),'#a7b99a')
for i,(k,b) in enumerate(T): b=b.copy(); b.thumbnail((290,310)); o.paste(b,((i%5)*300,(i//5)*320),b)
o.save('/tmp/c.png')
