import cv2,numpy as np
import glob
from PIL import Image
A='/home/claude/assets/'
def pares(n):
    c=glob.glob(A+f'x-*/{n}/2K-JPG/*_Color.jpg')[0]; return Image.open(c).convert('RGB'),Image.open(c.replace('_Color','_Opacity')).convert('L')
def piezas(n,mn=.004):
    c,o=pares(n); c=c.resize((1024,1024*c.height//c.width)); o=o.resize(c.size); a=np.array(o); k,l,s,_=cv2.connectedComponentsWithStats((a>110).astype('uint8')); R=[]
    for i in range(1,k):
        x,y,w,h,ar=s[i]
        if ar<mn*a.size: continue
        m=np.where(l==i,a,0).astype('uint8'); im=c.copy(); im.putalpha(Image.fromarray(m)); R.append(im.crop((x,y,x+w,y+h)))
    return R
if __name__=='__main__':
    o=Image.new('RGB',(1500,1500),'#9ab'); y=0
    for n in('LeafSet029','LeafSet017','LeafSet001','LeafSet015','LeafSet022','LeafSet018','LeafSet014','LeafSet024','Tape005','Tape006','Door001','Door002'):
        x=0; P=piezas(n); print(n,len(P),[p.size for p in P][:4])
        for p in P[:11]: p=p.copy(); p.thumbnail((130,120)); o.paste(p,(x,y),p); x+=135
        y+=122
    o.save('/tmp/a4.png')
    fs=sorted(glob.glob(A+'x-poly*/*/*2k.hdr')); r=Image.new('RGB',(1500,750*len(fs)//1))
    for i,f in enumerate(fs):
        h=cv2.imread(f,cv2.IMREAD_ANYDEPTH|cv2.IMREAD_COLOR); h=h/np.percentile(h,82)*.85; h=np.clip(h/(1+h*.35),0,1)**(1/2.2); m=Image.fromarray((h[:,:,::-1]*255).astype('uint8')); m.save(f'/tmp/pano{i}.png'); r.paste(m.resize((1500,750)),(0,750*i)); print(i,f)
    r.resize((900,450*len(fs))).save('/tmp/a5.png')
