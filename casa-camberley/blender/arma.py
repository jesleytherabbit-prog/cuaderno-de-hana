import glob,os,json,re,shutil
from PIL import Image,ImageFilter
O='/home/claude/casa3d/out/'; W='/home/claude/cuaderno-de-hana/casa-camberley/'; M={}
def borde(im,n,c=(255,253,246),u=90):
    w,h=im.size; b=Image.new('RGBA',(w+2*n+4,h+2*n+4),(0,0,0,0)); b.paste(im,(n+2,n+2)); a=b.split()[3].point(lambda v:255 if v>u else 0)
    for _ in range(n//2): a=a.filter(ImageFilter.MaxFilter(5))
    a=a.filter(ImageFilter.GaussianBlur(1.1)); base=Image.new('RGBA',b.size,c+(0,)); base.putalpha(a); base.alpha_composite(b); return base
for f in glob.glob(O+'*.json'):
    n=os.path.basename(f)[:-5]
    if n.startswith('prev_'): continue
    d=json.load(open(f)); im=Image.open(O+n+'.png').convert('RGBA')
    if n.startswith('peg_'):
        im=im.crop(im.getbbox()); borde(im,8).save(W+'img/'+n+'.webp',quality=86); continue
    bb=im.getbbox(); w,h=im.size; N=10; c=borde(im.crop(bb),N,u=8 if n=='invernadero' else 90); M[n]=dict(w=c.size[0],h=c.size[1],pins={k:[round((x/100*w-bb[0]+N+2)/c.size[0]*100,1),round((y/100*h-bb[1]+N+2)/c.size[1]*100,1)] for k,(x,y) in d['pins'].items()})
    c.save(W+'img/'+n+'.webp',quality=86)
    t=O+n+'_top.png'
    if os.path.exists(t):
        q=Image.open(t).convert('RGBA'); g=Image.new('RGBA',q.size,(246,239,223,255)); g.alpha_composite(q); g.convert('RGB').save(W+'img/'+n+'_plano.webp',quality=82)
if 'huesped2' in M: M['huesped2']['pins']['colchon'][1]+=5.5
open(W+'medidas.js','w').write('const MEDIDAS='+json.dumps(M)+';\n')
A='/home/claude/assets/'
def tx(p,o,s=512,q=72,f=None):
    i=Image.open(glob.glob(p)[0]).convert('RGB').resize((s,s)); i=f(i) if f else i; i.save(W+'img/'+o,quality=q)
mez=lambda c,k:(lambda i:Image.blend(i,Image.new('RGB',i.size,c),k))
tx(A+'t-*/ribbed_corduroy/1k/*diff*','pana.webp',f=mez((214,152,28),.6)); tx(A+'t-*/rough_linen/1k/*diff*','papel.webp',f=mez((251,243,224),.93),q=60); tx(A+'t-*/gingham_check/1k/*diff*','tela1.webp',300,f=mez((217,160,43),.35)); tx(A+'t-*/floral_jacquard/1k/*diff*','tela2.webp',300,f=mez((132,114,181),.5))
# tipografias: solo los trozos que se usan
txt=set(''.join(open(W+x).read() for x in('index.html','datos.js','casa.js'))); css=''
for fam,ws in (('mali',(400,600)),('gowun-batang',(400,)),('special-elite',(400,))):
    P=glob.glob(f'/tmp/f/fontsource-{fam}-*/package/')[0]
    for w in ws:
        for b in re.findall(r'@font-face\s*{.*?}',open(P+f'{w}.css').read(),re.S):
            u=re.search(r'unicode-range:\s*([^;}]+)',b); fl=re.search(r'files/([^)]+?woff2)',b).group(1); ok=not u
            if u:
                for r in u.group(1).split(','):
                    r=r.strip()[2:].split('-'); a=int(r[0],16); z=int(r[-1],16); ok=ok or any(a<=ord(c)<=z and c not in' \n' for c in txt)
            if ok: shutil.copy(P+'files/'+fl,W+'fuentes/'); css+=re.sub(r'src:[^;]+;',f'src:url({fl}) format("woff2");',b)+'\n'
open(W+'fuentes/fuentes.css','w').write(css); print(sorted(M),len(css)); os.system('du -sh '+W+'img '+W+'fuentes; ls '+W+'fuentes')
