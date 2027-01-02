import json,re
d=json.load(open('/tmp/col.json')); J=d['pos']; W='/home/claude/cuaderno-de-hana/casa-camberley/'
Z=dict(cielo=-.5,pasto=.25,invernadero=.3,hiedra=.1,camelias=.7,cerezo=.8,estanque=.7,leon=.8,mac1=.5,mac2=.5,gnomo=1,farol=.6)
N=dict(biblioteca='La biblioteca',hana='Mi habitación',pasillo='El pasillo',cocina='La cocina',sala='La sala',huesped1='Habitación de huéspedes 1',despacho='El despacho de mi padre',invernadero='El invernadero',jardin='El jardín')
h=''
def est(n,ex=''): x,y,w,a=J[n]; return f'style="left:{x}%;top:{y}%;width:{w}%;height:{a}%;--z:{Z.get(n,0)}{ex}"'
for n in d['orden']:
    if n in('hojaizq','hojader'): continue
    im=f'<img src="img/col_{n}.webp" alt="">'
    if n=='marco':
        h+=f'<div class="r" {est(n)}>{im}</div>\n'; a,b=J['hojaizq'],J['hojader']; x,y,w,t=a[0],a[1],a[2]+b[2],max(a[3],b[3])
        h+=f'<button class="r puerta" type="button" aria-label="Abrir la puerta" style="left:{x}%;top:{y}%;width:{w}%;height:{t}%;--z:0"><img src="img/col_hojaizq.webp" alt=""><img src="img/col_hojader.webp" alt=""></button>\n'
    elif n.startswith('v_'): k=n[2:]; h+=f'<a class="r vent" href="#{k}" aria-label="{N[k]}" {est(n)}>{im}</a>\n'
    elif n=='invernadero': h+=f'<a class="r" href="#invernadero" aria-label="El invernadero" {est(n)}>{im}</a>\n'
    elif n=='estanque': h+=f'<a class="r" href="#jardin" aria-label="El jardín" {est(n)}>{im}</a>\n'
    else: h+=f'<div class="r quieta" {est(n)}>{im}</div>\n'
et=[(3,6.5,'-3','cinta1','Camberley, tal como la ve el cartero'),(3.5,85.5,'2','cinta2','Florece cuando quiere'),(39,94,'-1.5','cinta3','Toca la puerta')]
for x,y,g,c,t in et: h+=f'<p class="rotulo" style="left:{x}%;top:{y}%;--g:{g}deg;background-image:url(img/{c}.webp)">{t}</p>\n'
s=open(W+'index.html').read(); i=s.index('<header'); j=s.index('</header>')
s=s[:i]+f'''<header class="hoja portada">
  <div class="collage" role="group" aria-label="Collage de la casa de los Park: fachada de piedra con hiedra, cerezo, invernadero y estanque. Las ventanas y la puerta se tocan.">
{h}  </div>
  <div class="titulo"><div><p class="han" lang="ko">박씨네 집</p><h1>La casa de los Park</h1></div>
  <div><p class="mano">Por fuera tiene dos pisos y nueve metros de frente. Mi padre empezó a medirla por dentro un sábado y el martes se quedó sin cinta.</p>
  <a class="etiqueta" href="#plano">Abrir el plano</a></div></div>
'''+s[j:]
s=s.replace('Maquetas hechas en Blender. Muebles, plantas y telas de <a href="https://polyhaven.com">Poly Haven</a> (CC0). Los cuadros son estampas ukiyo-e.','Maquetas hechas en Blender con muebles, plantas y telas de <a href="https://polyhaven.com">Poly Haven</a> (CC0). La fachada es un collage de fotos de Poly Haven y <a href="https://ambientcg.com">ambientCG</a> (CC0); el agua del estanque es de Hokusai.')
open(W+'index.html','w').write(s)
c=open(W+'casa.css').read()
i=c.index('.portada{'); j=c.index('.han{')
c=c[:i]+'''.portada{padding:clamp(20px,3vw,40px) clamp(18px,3vw,44px) clamp(30px,4vw,52px)}
.collage{position:relative;aspect-ratio:1600/1130;max-width:1120px;margin:0 auto;--mx:0;--my:0}
.r{position:absolute;display:block;padding:0;border:0;background:none;transform:translate(calc(var(--mx)*var(--z)*9px),calc(var(--my)*var(--z)*6px));filter:drop-shadow(0 3px 4px #2a1c0866);transition:transform .25s ease-out,filter .2s}
.r img{display:block;width:100%;height:100%}.quieta{pointer-events:none}
a.r{cursor:pointer}a.r:hover,a.r:focus-visible{filter:drop-shadow(0 0 3px #ffd65a) drop-shadow(0 5px 7px #2a1c0888) brightness(1.08)}.vent:hover{transform:translateY(-3px) scale(1.07);z-index:6}
.puerta{cursor:pointer;perspective:520px;filter:none}.puerta img{position:absolute;top:0;width:50%;height:100%;transition:transform .9s cubic-bezier(.5,0,.3,1)}
.puerta img:first-child{left:0;transform-origin:0 50%}.puerta img:last-child{right:0;transform-origin:100% 50%}
.puerta:hover img:first-child{transform:rotateY(-16deg)}.puerta:hover img:last-child{transform:rotateY(16deg)}
.puerta.abierta img:first-child{transform:rotateY(-104deg)}.puerta.abierta img:last-child{transform:rotateY(104deg)}
.rotulo{position:absolute;margin:0;padding:.55em 1.5em .5em;background-size:100% 100%;font:600 clamp(.62rem,1.35vw,1.02rem)/1.2 var(--mano);color:#2b1a10;transform:rotate(var(--g));filter:drop-shadow(0 2px 2px #2a1c0855);pointer-events:none}
.titulo{display:grid;grid-template-columns:auto 1fr;gap:clamp(20px,4vw,64px);align-items:end;max-width:1120px;margin:clamp(18px,2.4vw,30px) auto 0}
.titulo .mano{max-width:34em}
'''+c[j:]
c=re.sub(r'h1\{[^}]*\}','h1{font:400 clamp(2.3rem,4.6vw,3.7rem)/1.04 var(--serif);margin:.1em 0 0;text-wrap:balance;letter-spacing:-.01em}',c,1)
c=c.replace('.portada{grid-template-columns:1fr;padding-bottom:64px}','.portada{padding:16px 16px 30px}.collage{margin:0 -4px}.titulo{grid-template-columns:1fr;gap:14px}')
open(W+'casa.css','w').write(c)
q=open(W+'casa.js').read()
q+='''/* portada: la puerta se abre y el collage se mueve apenas con el mouse */
const col=$('.collage'),pu=$('.puerta');
pu.onclick=()=>{pu.classList.add('abierta');setTimeout(()=>abre('entrada'),quieto?0:950)};
dlg.addEventListener('close',()=>pu.classList.remove('abierta'));
if(!quieto&&matchMedia('(hover:hover)').matches)col.onpointermove=e=>{const r=col.getBoundingClientRect();col.style.setProperty('--mx',((e.clientX-r.left)/r.width-.5)*-2);col.style.setProperty('--my',((e.clientY-r.top)/r.height-.5)*-2)};
'''
open(W+'casa.js','w').write(q)
