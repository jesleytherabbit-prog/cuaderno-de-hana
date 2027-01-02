const $=s=>document.querySelector(s), ORDEN=PLANOS.flatMap(p=>p.piezas.map(q=>q[0]));
const lienzo=$('#lienzo'), dlg=$('#cuarto'), quieto=matchMedia('(prefers-reduced-motion:reduce)').matches;
let planta=PLANOS[0], actual=null, vistas=new Set();
try{vistas=new Set(JSON.parse(localStorage.getItem('isis-camberley')||'[]').filter(k=>CASA[k]))}catch(e){}
function gatos(){const n=vistas.size,t=ORDEN.length;$('#cuenta').textContent=n===t?'Las encontraste todas. ':'Isis: '+n+' de '+t+'. ';
  $('#cuentatxt').textContent=n===t?'Ella ya lo sabía y no está impresionada.':'Mi gata está en todas las habitaciones a la vez. Búscala.'}
function pone(el,x,y,w,h,g){const p=planta;el.style.cssText=`left:${x/p.ancho*100}%;top:${y/p.alto*100}%;width:${w/p.ancho*100}%;height:${h/p.alto*100}%;transform:rotate(${g||0}deg)`}
function plegar(si){const p=planta,cx=(p.ancho-FUERA.w)/2,cy=(p.alto-FUERA.h)/2,kx=FUERA.w/p.ancho,ky=FUERA.h/p.alto;
  lienzo.classList.toggle('plegada',si);
  lienzo.querySelectorAll('[data-g]').forEach(el=>{const [x,y,w,h,g]=JSON.parse(el.dataset.g);si?pone(el,cx+x*kx,cy+y*ky,w*kx,h*ky,0):pone(el,x,y,w,h,g)});
  $('#plegar').textContent=si?'Desplegar la casa':'Ver cuánto mide por fuera'}
function dibuja(p,anima){planta=p;document.querySelectorAll('.solapas button').forEach(b=>{const s=b.dataset.id===p.id;b.setAttribute('aria-selected',s);b.tabIndex=s?0:-1});
  $('.notaplano').textContent=p.nota;lienzo.innerHTML='';lienzo.className='plano '+(p.suelto?'suelto ':'')+p.id;
  lienzo.style.cssText=`--mw:${p.ancho};--mh:${p.alto};aspect-ratio:${p.ancho}/${p.alto};width:min(100%,${Math.round(820*p.ancho/p.alto)}px)`;
  p.piezas.forEach(([k,x,y,w,h,g])=>{const b=document.createElement('button');b.type='button';b.className='pieza';b.dataset.g=JSON.stringify([x,y,w,h,g||0]);
    b.innerHTML=`<img src="img/${k}_plano.webp" alt=""><b>${CASA[k].nombre}</b>`;b.onclick=()=>abre(k);lienzo.append(b)});
  p.cerradas.forEach(([n,x,y,w,h,t])=>{const d=document.createElement('div');d.className='cerrada';d.dataset.g=JSON.stringify([x,y,w,h,0]);d.innerHTML=`<b>${n}</b><span>${t}</span>`;lienzo.append(d)});
  const af=p.id==='afuera';$('#plegar').hidden=af;
  const r=document.createElement('div');r.className='regla';r.innerHTML='<span>Lo que mide la casa por fuera</span>';pone(r,(p.ancho-FUERA.w)/2,(p.alto-FUERA.h)/2,FUERA.w,FUERA.h);lienzo.append(r);
  if(anima&&!af&&!quieto){plegar(true);lienzo.offsetWidth;setTimeout(()=>planta===p&&plegar(false),650)}else plegar(false)}
const nav=$('.solapas');PLANOS.forEach(p=>{const b=document.createElement('button');b.type='button';b.role='tab';b.dataset.id=p.id;b.textContent=p.solapa;b.onclick=()=>dibuja(p,true);nav.append(b)});
nav.onkeydown=e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(!d)return;const i=(PLANOS.indexOf(planta)+d+PLANOS.length)%PLANOS.length;dibuja(PLANOS[i],true);nav.children[i].focus()};
$('#plegar').onclick=()=>plegar(!lienzo.classList.contains('plegada'));
const TRAZO=['M8 27C6 10 24 3 38 8 52 13 53 36 40 46 26 55 8 46 7 30 6 18 16 8 30 6','M12 14C26 1 50 8 52 27 54 46 32 56 17 47 2 38 4 18 20 9 28 5 36 6 41 9','M30 5C46 4 56 18 51 34 46 50 26 55 13 45 1 35 5 12 24 7 32 5 40 8 45 13'];
function marca(k){document.querySelectorAll('#anillos button,#cnotas li').forEach(e=>e.classList.toggle('on',e.dataset.k===k))}
function abre(k,sinHash){const c=CASA[k],m=MEDIDAS[k];actual=k;$('#cnombre').textContent=c.nombre;$('#cintro').textContent=c.intro;
  const im=$('#cimg');im.src=`img/${k}.webp`;im.width=m.w;im.height=m.h;im.alt='Maqueta abierta: '+c.nombre;$('.maqueta').style.setProperty('--ar',m.w/m.h);
  const A=$('#anillos'),L=$('#cnotas');A.innerHTML='';L.innerHTML='';
  const anillo=(q,i,t)=>{const b=document.createElement('button');b.type='button';b.dataset.k=q;b.setAttribute('aria-label',t);b.style.left=m.pins[q][0]+'%';b.style.top=m.pins[q][1]+'%';b.innerHTML=`<svg viewBox="0 0 58 54"><path d="${TRAZO[i%3]}"/></svg>`;A.append(b);return b};
  c.notas.forEach(([q,t],i)=>{const li=document.createElement('li');li.textContent=t;li.dataset.k=q;L.append(li);li.onmouseenter=li.onclick=()=>marca(q);
    const b=anillo(q,i,t);b.onmouseenter=b.onfocus=()=>marca(q);b.onclick=()=>{marca(q);if(innerWidth<861)li.scrollIntoView({block:'center',behavior:quieto?'auto':'smooth'})}});
  const nota=()=>{const li=document.createElement('li');li.className='gato';li.dataset.k='gata';li.textContent='Aquí está Isis.';L.append(li)};
  const g=anillo('gata',1,'Isis');g.innerHTML=`<img src="img/isis_${k}.webp" alt="">`;g.style.setProperty('--gw',k==='jardin'?6:k==='invernadero'||k==='ballet'?5.5:7.5);g.classList.add('gata');if(vistas.has(k)){g.classList.add('vista');nota()}
  g.onclick=()=>{if(!vistas.has(k)){vistas.add(k);g.classList.add('vista');nota();gatos();try{localStorage.setItem('isis-camberley',JSON.stringify([...vistas]))}catch(e){}}marca('gata')};
  const l=$('#clinks');l.innerHTML=c.rol?`<a href="${FORO+c.rol[1]}" target="_blank" rel="noopener">Sale en el rol "${c.rol[0]}"</a>`:'';
  const cp=document.createElement('button');cp.type='button';cp.textContent='Copiar el enlace a esta habitación';cp.onclick=async()=>{const u=location.href.split('#')[0]+'#'+k;try{await navigator.clipboard.writeText(u);cp.textContent='Enlace copiado'}catch(e){cp.textContent=u}};l.append(cp);
  const i=ORDEN.indexOf(k),n=ORDEN.length,a=ORDEN[(i+n-1)%n],s=ORDEN[(i+1)%n];$('#ant').textContent='← '+CASA[a].nombre;$('#ant').onclick=()=>abre(a);$('#sig').textContent=CASA[s].nombre+' →';$('#sig').onclick=()=>abre(s);
  const M=$('#magia');M.className='';M.innerHTML='';
  const puff=(n,f)=>{for(let j=0;j<n;j++){const e=document.createElement('i');f(e,j);M.append(e)}};
  if(k==='onsen'){M.className='vapor';puff(11,(e,j)=>{e.style.cssText=`left:${24+(j*37%45)}%;top:${34+(j*23%26)}%;animation-delay:${-j*.9}s`})}
  if(k==='jardin'){M.className='petalos';puff(16,(e,j)=>{e.style.cssText=`left:${44+(j*29%18)}%;top:${16+(j*17%16)}%;animation-delay:${-j*.55}s`})}
  if(!dlg.open)dlg.showModal();dlg.scrollTop=0;dlg.classList.remove('sube');dlg.offsetWidth;dlg.classList.add('sube');
  if(!sinHash)history.replaceState(null,'','#'+k);[a,s].forEach(z=>{new Image().src=`img/${z}.webp`})}
$('.cerrar').onclick=()=>dlg.close();
dlg.onclose=()=>{const p=PLANOS.find(p=>p.piezas.some(q=>q[0]===actual));if(p&&p!==planta)dibuja(p);history.replaceState(null,'',location.pathname+location.search);lienzo.querySelectorAll('.pieza')[planta.piezas.findIndex(q=>q[0]===actual)]?.focus({preventScroll:true})};
dlg.onkeydown=e=>{if(e.key==='ArrowRight')$('#sig').click();if(e.key==='ArrowLeft')$('#ant').click()};
const mira=()=>{const k=decodeURIComponent(location.hash.slice(1));if(CASA[k])abre(k,true)};addEventListener('hashchange',mira);
gatos();dibuja(PLANOS[0]);mira();
if(!quieto&&!dlg.open){plegar(true);new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){o.disconnect();setTimeout(()=>plegar(false),700)}},{threshold:.35}).observe(lienzo)}
/* portada: la puerta se abre y el collage se mueve apenas con el mouse */
const col=$('.collage'),pu=$('.puerta');
pu.onclick=()=>{pu.classList.add('abierta');setTimeout(()=>abre('entrada'),quieto?0:950)};
dlg.addEventListener('close',()=>pu.classList.remove('abierta'));
if(!quieto&&matchMedia('(hover:hover)').matches)col.onpointermove=e=>{const r=col.getBoundingClientRect();col.style.setProperty('--mx',((e.clientX-r.left)/r.width-.5)*-2);col.style.setProperty('--my',((e.clientY-r.top)/r.height-.5)*-2)};
