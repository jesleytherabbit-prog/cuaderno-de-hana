{
const $ = s => document.querySelector(s);
const esc = t => String(t).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const quieto = matchMedia("(prefers-reduced-motion:reduce)").matches;
/* letra, nombre, dibujo: flor = rápido, capullo = normal, brote = lento, planta = sin desglose, hoyo = falta */
const TIPOS = [["r","rápidos","flor"],["n","normales","capullo"],["l","lentos","brote"],["s","sin desglose","planta"],["f","faltas","hoyo"]];
const UNO = {r:"rápido",n:"normal",l:"lento",f:"falta"};
const pct = (a,b) => (100*a/b).toLocaleString("es-AR",{maximumFractionDigits:1}) + " %";
const suma = avs => avs.reduce((t,a) => { TIPOS.forEach(([k]) => t[k] += a[k]||0); return t; }, {r:0,n:0,l:0,s:0,f:0});
const total = c => TIPOS.reduce((t,[k]) => t + (c[k]||0), 0);
const cerradas = p => p.aventuras.filter(a => a.estado !== "En curso");
const frase = c => TIPOS.filter(([k]) => c[k]).map(([k,n]) => k === "s" ? c[k] + " jugados, sin desglose" : c[k] === 1 ? "1 " + UNO[k] : c[k] + " " + n).join(", ");
const matas = (p,n,d=0) => Array.from({length:n}, (_,i) => `<i class="p ${p}" style="--i:${d+i}"></i>`).join("");
const habs = datos => datos.map(([a,b,i="estrella"]) => `<li><img src="img/${i}.webp" alt=""><h3>${esc(a)}</h3><p>${esc(b)}</p></li>`).join("");
const marco = (id,c) => `<div class="retrato" style="--c:${c}"><div><img src="img/${id}_4.webp" alt=""></div><img src="img/marco.webp" alt=""></div>`;

/* Si una imagen falla por mala señal, la vuelve a pedir hasta cuatro veces */
const otra = i => {
  const n = +(i.dataset.intento || 0); if (n >= 4 || !i.getAttribute("src")) return;
  i.dataset.intento = n+1;
  setTimeout(() => {
    const u = t => t.split("?")[0] + "?r=" + (n+1), f = i.closest("picture")?.querySelector("source");
    if (f) f.srcset = u(f.getAttribute("srcset"));
    i.src = u(i.getAttribute("src"));
  }, 700 * 2**n);
};
addEventListener("error", e => { if (e.target instanceof HTMLImageElement) { e.target.style.visibility = "hidden"; otra(e.target); } }, true);
addEventListener("load", e => { if (e.target instanceof HTMLImageElement) e.target.style.visibility = ""; }, true);
document.querySelectorAll("img[src]").forEach(i => { if (i.complete && !i.naturalWidth) { i.style.visibility = "hidden"; otra(i); } });

/* Título: flechas para moverse por el menú */
if ($(".inicio")) {
  const ops = [...document.querySelectorAll(".menu nav a")];
  addEventListener("keydown", e => {
    const d = {ArrowDown:1,ArrowUp:-1}[e.key]; if (!d) return;
    e.preventDefault();
    const i = ops.indexOf(document.activeElement);
    ops[i < 0 ? (d > 0 ? 0 : ops.length-1) : (i+d+ops.length) % ops.length].focus();
  });
}

/* Yo */
if ($("#huerta")) {
  const todas = PERSONAJES.flatMap(p => p.aventuras), avs = PERSONAJES.flatMap(cerradas).filter(a => !a.s), c = suma(avs), t = total(c);
  $("#retrato").innerHTML = marco("hana", "#8a7c9d");
  $("#total").textContent = t;
  $("#datos").innerHTML = [["Personajes",PERSONAJES.length],["Aventuras jugadas",todas.length],["Aventuras menores",Object.values(typeof MENORES=="object"?MENORES:{}).flat().length],["Aventuras dirigidas",COMO_MASTER.length],["Turnos en la huerta",t]].map(([a,b]) => `<div><dt>${a}</dt><dd>${b}</dd></div>`).join("");
  let d = 0;
  $("#huerta").innerHTML = TIPOS.filter(x => x[0] !== "s").map(([k,n,p]) => { const h = `<div class="cantero"><h3><b>${c[k]}</b>${n}, ${pct(c[k],t)}</h3><div class="surco">${matas(p,c[k],d)}</div></div>`; d += c[k]; return h; }).join("");
  $("#regar").addEventListener("click", () => { const h = $("#huerta"); h.classList.remove("regando"); void h.offsetWidth; h.classList.add("regando"); });
  $("#habilidades").innerHTML = habs(COMO_JUEGO);
  $("#gusta").innerHTML = ME_GUSTA.map(x => `<li>${esc(x)}</li>`).join("");
  { const conL = PERSONAJES.filter(p => LOGROS.some(l => l[4] === p.id));
    const pinta = id => { document.querySelectorAll("#med-pj [data-pj]").forEach(b => b.setAttribute("aria-pressed", b.dataset.pj === id));
      $("#medallas").innerHTML = LOGROS.filter(l => l[4] === id).map(([i,a,b,x]) => `<div><img src="img/${i}.webp" alt=""><h3>${esc(a)}</h3><p>${esc(x)}<small>${esc(b)}</small></p></div>`).join(""); };
    $("#med-pj").innerHTML = conL.map(p => `<button type="button" class="btn" data-pj="${p.id}">${esc(p.nombre.split(" ")[0])} <span>${LOGROS.filter(l => l[4] === p.id).length}</span></button>`).join("");
    $("#med-pj").addEventListener("click", e => { const b = e.target.closest("[data-pj]"); if (b) pinta(b.dataset.pj); });
    pinta(conL[0].id); }
  /* Diálogo que se escribe solo; el botón completa la frase o pasa a la siguiente */
  const caja = $("#frase"); let n = 0, reloj = 0;
  const escribe = () => {
    const txt = DIALOGO[n]; let i = 0; clearInterval(reloj);
    if (quieto) { caja.textContent = txt; reloj = 0; return; }
    caja.textContent = "";
    reloj = setInterval(() => { caja.textContent = txt.slice(0, ++i); if (i >= txt.length) { clearInterval(reloj); reloj = 0; } }, 22);
  };
  $("#seguir").addEventListener("click", () => {
    if (reloj) { clearInterval(reloj); reloj = 0; caja.textContent = DIALOGO[n]; return; }
    n = (n+1) % DIALOGO.length; escribe();
  });
  escribe();
}

/* Jugadora */
if ($("#elige")) {
  const el = $("#elige");
  el.innerHTML = PERSONAJES.map(p => `<button type="button" role="tab" data-id="${p.id}" aria-controls="detalle"><span class="mono"><img src="img/${p.id}_1.webp" alt=""><span class="parpadeo"><img src="img/${p.id}_2.webp" alt=""></span></span>${esc(p.nombre.split(" ")[0])}</button>`).join("");
  const abre = id => {
    const p = PERSONAJES.find(x => x.id === id) || PERSONAJES[0], c = suma(cerradas(p)), t = total(c), hay = TIPOS.filter(([k]) => c[k]);
    el.querySelectorAll("button").forEach(b => {
      const si = b.dataset.id === p.id; b.setAttribute("aria-selected", si); b.tabIndex = si ? 0 : -1;
      /* Alain no usa la pose de saludo: ahí el dibujo le cambia la ropa */
      b.querySelector(".mono>img").src = `img/${b.dataset.id}_${si && p.id !== "alain" ? 3 : 1}.webp`;
      b.querySelector(".parpadeo").hidden = si && p.id !== "alain";
    });
    $("#detalle").innerHTML = `<div class="ficha" style="--c:${p.color}"><div>${marco(p.id, `color-mix(in srgb,${p.color} 45%,#c9bfe3)`)}<div class="cinta"><h2>${esc(p.nombre)}</h2></div></div>
      <div><p>${esc(p.linea)}</p><div class="barra" role="img" aria-label="${esc(t + " turnos: " + frase(c))}">${hay.map(([k]) => `<i class="${k}" style="width:${100*c[k]/t}%"></i>`).join("")}</div>
      <div class="leyenda"><span>${t} turnos</span>${hay.map(([k,n]) => `<span><i class="${k}"></i>${pct(c[k],t)} ${n}</span>`).join("")}</div></div></div>`;
    $("#misiones").innerHTML = p.aventuras.map(a => `<article class="mision"><div><h3>${esc(a.nombre)} <span class="estado">${esc(a.estado)}</span></h3><p class="meta">${esc(a.tipo)}, ${esc(a.cuando)}</p><p>${esc(a.trama)}</p><a href="${FORO + esc(a.tema)}" target="_blank" rel="noopener">Leer en el foro</a></div>
      <div><div class="surco">${TIPOS.map(([k,,d]) => matas(d, a[k]||0)).join("")}</div><p class="meta" style="margin-top:8px">${total(a)} turnos: ${frase(a)}.${a.provisional ? (a.estado === "En curso" ? " Todavía no suma en los porcentajes." : " Cuenta mía, faltan las recompensas oficiales.") : ""}${a.nota ? " " + esc(a.nota) : ""}</p></div></article>`).join("");
    menores(p);
  };
  /* Aventuras menores: filtros por tipo y fichitas */
  const TM = {gesta: ["Gestas", "i_gesta", "Gesta"], gancho: ["Ganchos", "i_gancho", "Gancho"], oficial: ["Oficiales", "i_oficial", "Oficial"], evento: ["Eventos", "i_evento", "Evento"], clase: ["Clases", "i_clase", "Clase"], quidditch: ["Quidditch", "i_quidditch", "Quidditch"], libre: ["Roles libres", "i_libre", "Rol libre"]};
  /* Ícono de cada fichita: exámenes y clases dadas como profesora tienen el suyo */
  const icono = m => m.tipo === "clase" && m.rol ? "i_profesora" : m.tipo === "clase" && /examen/i.test(m.nombre) ? "i_examen" : TM[m.tipo][1];
  const NOTA = {"Extraordinario": "E", "Supera las Expectativas": "S", "Aceptable": "A"};
  let filtro = "todas";
  const menores = p => {
    const L = (typeof MENORES == "object" && MENORES[p.id]) || [], sec = $("#menores-sec");
    sec.hidden = !L.length; if (!L.length) return;
    const tipos = Object.keys(TM).filter(t => L.some(m => m.tipo === t));
    if (filtro !== "todas" && !tipos.includes(filtro)) filtro = "todas";
    $("#filtros").innerHTML = [["todas", `Todas`, L.length], ...tipos.map(t => [t, TM[t][0], L.filter(m => m.tipo === t).length])]
      .map(([k, t, n]) => `<button type="button" data-f="${k}" aria-pressed="${filtro === k}">${t} <b>${n}</b></button>`).join("");
    $("#menores").innerHTML = L.filter(m => filtro === "todas" || m.tipo === filtro).map(m => `<a class="menor t-${m.tipo}" href="${FORO + esc(m.tema)}" target="_blank" rel="noopener">
      <img src="img/${icono(m)}.webp" alt=""><span class="tipo">${esc(TM[m.tipo][2])}${m.materia ? " · " + esc(m.materia) : ""}</span>
      <strong>${esc(m.nombre)}</strong>
      <span class="det">${[m.materia && MATERIAS[m.materia] ? MATERIAS[m.materia] : m.lugar, m.con && "con " + m.con, m.rol].filter(Boolean).map(esc).join("<br>")}</span>
      <span class="pie">${esc(m.cuando)}${m.nota ? ` <em class="nota n-${NOTA[m.nota]}"><img src="img/nota_${NOTA[m.nota].toLowerCase()}.webp" alt="">${esc(m.nota)}</em>` : ""}${m.estado ? ` <span class="estado">${esc(m.estado)}</span>` : ""}</span></a>`).join("");
  };
  $("#filtros").addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; filtro = b.dataset.f; menores(PERSONAJES.find(x => x.id === (el.querySelector("[aria-selected=true]") || {}).dataset?.id) || PERSONAJES[0]); });
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (b) { abre(b.dataset.id); try { history.replaceState(null, "", "#" + b.dataset.id); } catch {} } });
  el.addEventListener("keydown", e => {
    const d = {ArrowRight:1,ArrowLeft:-1}[e.key]; if (!d) return;
    const bs = [...el.children], b = bs[(bs.indexOf(document.activeElement)+d+bs.length) % bs.length]; b.focus(); b.click();
  });
  addEventListener("hashchange", () => abre(location.hash.slice(1)));
  abre(location.hash.slice(1));
}

/* Máster */
if ($("#tablero")) {
  $("#tablero").innerHTML = COMO_MASTER.map((a,i) => `<section class="${i%2 ? "panel2" : "panel"}"><article class="encargo"><div class="cuadro"><img src="img/${a.dibujo}.webp" alt="" width="616" height="621" loading="lazy"></div><div><h2>${esc(a.nombre)}</h2><p class="meta">${esc(a.tipo)}. ${esc(a.cuando)} <span class="estado">${esc(a.estado)}</span></p><p>${esc(a.trama)}</p><dl>${a.datos.map(([k,v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join("")}</dl><a class="btn m" href="${FORO + esc(a.tema)}" target="_blank" rel="noopener">${esc(a.enlace)}</a></div></article></section>`).join("");
  $("#dirijo").innerHTML = habs(COMO_DIRIJO);
}
}

/* Mapa */
if (document.querySelector("#mapa")) {
  const $ = s => document.querySelector(s);
  const esc = t => String(t).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  const quieto = matchMedia("(prefers-reduced-motion:reduce)").matches;
  /* Busca la aventura por nombre entre los personajes y las de máster */
  const todas = [...PERSONAJES.flatMap(p => p.aventuras.map(a => ({a, p}))), ...COMO_MASTER.map(a => ({a, p: null}))];
  const busca = n => todas.find(x => x.a.nombre.toLowerCase() === n.toLowerCase());
  const pinDe = p => p ? `pin_${p.id}` : "pin_estrella";
  const ubicadas = new Set(Object.values(MAPA).flatMap(n => n.pines.map(x => x[0].toLowerCase())));
  const cuenta = id => MAPA[id].pines.length + sitiosDe(id).reduce((t, [k]) => t + enSitio(k).length, 0) + MAPA[id].zonas.reduce((t, z) => t + cuenta(z[0]), 0);
  /* Aventuras menores agrupadas por lugar */
  const MEN = PERSONAJES.flatMap(p => ((typeof MENORES == "object" && MENORES[p.id]) || []).map(m => ({m, p})));
  const SIT = typeof SITIOS == "object" ? SITIOS : {};
  const IM = {gesta: "i_gesta", gancho: "i_gancho", oficial: "i_oficial", evento: "i_evento", clase: "i_clase", quidditch: "i_quidditch", libre: "i_libre"};
  const TIPO = {gesta: "Gesta", gancho: "Gancho", oficial: "Oficial", evento: "Evento", clase: "Clase", quidditch: "Quidditch", libre: "Rol libre"};
  const icoM = m => m.tipo === "clase" && m.rol ? "i_profesora" : m.tipo === "clase" && /examen/i.test(m.nombre) ? "i_examen" : IM[m.tipo] || "i_oficial";
  const enSitio = k => MEN.filter(x => x.m.sitio === k);
  const sitiosDe = id => Object.entries(SIT).filter(([k, v]) => v[0] === id && enSitio(k).length);
  let nivel = "mundo", sel = null;

  const dibuja = () => {
    const n = MAPA[nivel], cadena = [];
    for (let k = nivel; k; k = MAPA[k].padre) cadena.unshift(MAPA[k].nombre);
    $("#ruta").innerHTML = cadena.map((t, i) => i === cadena.length-1 ? `<b>${esc(t)}</b>` : esc(t)).join(" › ");
    $("#volver").hidden = !n.padre;
    $("#fondo").srcset = `img/${n.img}-chico.webp 836w, img/${n.img}.webp 1672w`;
    $("#fondo").src = `img/${n.img}.webp`;
    $("#fondo").alt = `Mapa pixel art: ${n.nombre}`;
    $("#pines").innerHTML =
      n.zonas.map(([id, t, x, y]) => `<button type="button" class="pin zona" data-zona="${id}" style="left:${x}%;top:${y}%" aria-label="Acercarse a ${esc(t)}, ${cuenta(id)} aventuras"><img src="img/lupa.webp" alt=""><b>${cuenta(id)}</b><span>${esc(t)}</span></button>`).join("") +
      sitiosDe(nivel).map(([k, [, t, x, y]], i) => { const L = enSitio(k), varios = new Set(L.map(e => e.p.id)).size > 1; return `<button type="button" class="pin grupo${x < 22 ? " izq" : x > 78 ? " der" : ""}" data-sitio="${k}" style="left:${x}%;top:${y}%;--d:-${i*.3}s" aria-pressed="${sel === "s:" + k}" aria-label="${esc(t)}: ${L.length} aventuras menores"><img src="img/${varios ? "pin_varios" : "pin_grupo"}.webp" alt=""><b>${L.length}</b><span>${esc(t)}</span></button>`; }).join("") +
      n.pines.map(([nom, x, y], i) => { const f = busca(nom); return `<button type="button" class="pin${x < 22 ? " izq" : x > 78 ? " der" : ""}" data-av="${esc(nom)}" style="left:${x}%;top:${y}%;--d:-${i*.4}s" aria-pressed="${sel === nom}" aria-label="${esc(nom)}"><img src="img/${pinDe(f && f.p)}.webp" alt=""><span>${esc(nom)}</span></button>`; }).join("");
  };
  const ficha = (nom, lugar) => {
    const f = busca(nom); if (!f) return;
    const {a, p} = f, c = p ? p.color : "#C98FA8";
    sel = nom;
    document.querySelectorAll(".pin[data-av]").forEach(b => b.setAttribute("aria-pressed", b.dataset.av === nom));
    $("#ficha-mapa").innerHTML = `<div class="quien" style="--c:${c}">${p ? `<img src="img/${p.id}_4.webp" alt="">` : `<img src="img/pin_estrella.webp" alt="" style="object-fit:contain;box-shadow:none">`}<div><p class="meta">${p ? esc(p.nombre) : "Como máster"}</p><h2>${esc(a.nombre)} <span class="estado">${esc(a.estado)}</span></h2></div></div>
      <p class="lugar"><img src="img/${lugar ? "pin_bandera" : "cofre"}.webp" alt="">${lugar ? esc(lugar) : "Todavía sin pin en el mapa"}</p>
      <p class="meta">${esc(a.tipo)}, ${esc(a.cuando)}</p><p>${esc(a.trama)}</p>
      <a class="btn${p ? "" : " m"}" style="margin-top:14px" href="${FORO + esc(a.tema)}" target="_blank" rel="noopener">${p ? "Leer en el foro" : esc(a.enlace || "Ver en el foro")}</a>`;
  };
  const fichaSitio = k => {
    const [, t] = SIT[k], L = enSitio(k);
    sel = "s:" + k;
    document.querySelectorAll(".pin[data-av], .pin[data-sitio]").forEach(b => b.setAttribute("aria-pressed", b.dataset.sitio === k));
    const porPj = PERSONAJES.map(p => [p, L.filter(e => e.p === p).map(e => e.m)]).filter(x => x[1].length);
    $("#ficha-mapa").innerHTML = `<div class="quien"><img src="img/pin_grupo.webp" alt="" style="object-fit:contain;box-shadow:none"><div><p class="meta">Aventuras menores</p><h2>${esc(t)}</h2></div></div>
      <p class="meta">${L.length} ${L.length === 1 ? "aventura" : "aventuras"} en este lugar.</p>
      ${porPj.map(([p, ms]) => `<h3 class="quien-mini" style="--c:${p.color}">${esc(p.nombre)} <b>${ms.length}</b></h3><div class="chips">${ms.map(m => `<a class="chip" style="--c:${p.color}" href="${FORO + esc(m.tema)}" target="_blank" rel="noopener"><img src="img/${icoM(m)}.webp" alt=""><span><strong>${esc(m.nombre)}</strong><small>${esc(TIPO[m.tipo] || "")}${m.cuando ? " · " + esc(m.cuando) : ""}${m.nota ? " · " + esc(m.nota) : ""}</small></span></a>`).join("")}</div>`).join("")}`;
  };
  const ir = (id, desde) => {
    if (!MAPA[id] || id === nivel) return;
    sel = null; $("#ficha-mapa").innerHTML = "";
    const m = $("#mapa"), img = $("#fondo");
    if (quieto) { nivel = id; dibuja(); return; }
    /* Acerca la vista al punto tocado, cambia de dibujo y aparece el nuevo */
    img.style.transformOrigin = desde ? `${desde[0]}% ${desde[1]}%` : "50% 50%";
    img.style.transform = desde ? "scale(2.6)" : "scale(.85)";
    m.classList.add("sale");
    setTimeout(() => {
      nivel = id; img.style.transform = ""; m.classList.remove("sale"); m.classList.add("entra");
      dibuja();
      const listo = () => requestAnimationFrame(() => requestAnimationFrame(() => m.classList.remove("entra")));
      img.complete ? listo() : (img.onload = listo, setTimeout(listo, 1500));
    }, 450);
    try { history.replaceState(null, "", "#" + id); } catch {}
  };
  $("#pines").addEventListener("click", e => {
    const b = e.target.closest(".pin"); if (!b) return;
    if (b.dataset.sitio) { fichaSitio(b.dataset.sitio); $("#ficha-mapa").scrollIntoView({behavior: quieto ? "auto" : "smooth", block: "nearest"}); return; }
    if (b.dataset.zona) { const z = MAPA[nivel].zonas.find(z => z[0] === b.dataset.zona); ir(z[0], [z[2], z[3]]); }
    else { const p = MAPA[nivel].pines.find(p => p[0] === b.dataset.av); ficha(p[0], p[3]); $("#ficha-mapa").scrollIntoView({behavior: quieto ? "auto" : "smooth", block: "nearest"}); }
  });
  $("#volver").addEventListener("click", () => ir(MAPA[nivel].padre));
  $("#ley").innerHTML = [...PERSONAJES.map(p => [pinDe(p), p.nombre.split(" ")[0]]), ["pin_estrella", "Como máster"], ["pin_grupo", "Aventuras menores"], ["pin_varios", "Menores de varios"], ["lupa", "Acercarse"]].map(([i, t]) => `<span><img src="img/${i}.webp" alt="">${esc(t)}</span>`).join("");
  $("#cofre").innerHTML = todas.filter(x => !ubicadas.has(x.a.nombre.toLowerCase())).map(({a, p}) => `<button type="button" data-av="${esc(a.nombre)}" style="--c:${p ? p.color : "#C98FA8"}"><img src="img/${pinDe(p)}.webp" alt="">${esc(a.nombre)}</button>`).join("")+
    MEN.filter(x => !x.m.sitio || !SIT[x.m.sitio]).map(({m, p}) => `<a class="chip" style="--c:${p.color}" href="${FORO + esc(m.tema)}" target="_blank" rel="noopener"><img src="img/${icoM(m)}.webp" alt=""><span><strong>${esc(m.nombre)}</strong><small>${esc(p.nombre.split(" ")[0])} · ${esc(TIPO[m.tipo])}${m.lugar ? " · " + esc(m.lugar) : ""}</small></span></a>`).join("");
  $("#cofre").closest("section").hidden = !$("#cofre").children.length;
  $("#cofre").addEventListener("click", e => { const b = e.target.closest("button"); if (b) { ficha(b.dataset.av, null); $("#ficha-mapa").scrollIntoView({behavior: quieto ? "auto" : "smooth", block: "nearest"}); } });
  const h = location.hash.slice(1); nivel = MAPA[h] ? h : "mundo";
  dibuja();
}

/* Ficha: pociones, rituales, inventario y grimorio */
if (document.querySelector("#vista")) {
  const $ = s => document.querySelector(s);
  const esc = t => String(t).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  const F = FICHA[PERSONAJES[0].id];
  $("#ver-ficha").href = FORO + F.tema;
  let tab = "pociones", hoja = 0;
  const info = x => `<div class="info-in"><img src="img/${x.img}.webp" alt=""><div><h3>${esc(x.nombre)}</h3><p class="meta">${[x.nivel, x.tipo, x.req && "Requiere " + x.req].filter(Boolean).map(esc).join(" · ")}</p><p>${esc(x.efecto)}</p>${x.grimorio ? `<button type="button" class="btn m" data-abrir>Abrir el grimorio</button>` : ""}</div></div>`;
  const marca = (sel, i) => document.querySelectorAll(sel).forEach((b, k) => b.setAttribute("aria-pressed", k === i));
  /* Estantería: 13 frascos en 4 estantes */
  const ESTANTES = [31.5, 48.5, 64.5, 81], FILAS = [4, 3, 3, 3];
  const vistas = {
    pociones: () => { let k = 0; return `<div class="estante"><img src="img/fondo_estante.webp" alt="Estantería de pociones" width="1672" height="941">${FILAS.map((n, f) => Array.from({length: n}, (_, c) => { const p = F.pociones[k]; if (!p) return ""; const x = 20 + (c + .5) * 60 / n; return `<button type="button" class="frasco" data-i="${k++}" style="left:${x}%;top:${ESTANTES[f]}%" aria-label="${esc(p.nombre)}"><img src="img/${p.img}.webp" alt=""></button>`; }).join("")).join("")}</div><p class="meta pista">Tocá un frasco para ver qué hace.</p>`; },
    rituales: () => `<div class="sellos">${F.rituales.map((r, i) => `<button type="button" data-i="${i}"><img src="img/${r.img}.webp" alt=""><span>${esc(r.nombre)}</span></button>`).join("")}</div>`,
    objetos: () => `<div class="inventario">${F.objetos.map((o, i) => `<button type="button" data-i="${i}" aria-label="${esc(o.nombre)}"><img src="img/${o.img}.webp" alt=""><span>${esc(o.nombre)}</span></button>`).join("")}</div>`,
    grimorio: () => { const g = F.grimorio[hoja]; return `<div class="libro"><img class="libro-fondo" src="img/fondo_grimorio.webp" alt="" width="1672" height="941">
      <div class="pagina izq"><p class="encab">Grimorio Silvano · H. Park</p><img class="lamina" src="img/${g.img}.webp" alt="${esc(g.nombre)}"><h3>${esc(g.nombre)}</h3><p class="ko">${esc(g.ko)} · ${esc(g.sentido)}</p><p class="alias">${esc(g.alias)}</p><p class="pie-lam">${esc(g.lamina)}</p>${g.hallada ? `<p class="hallada">Hallada en ${g.hallada.tema ? `<a href="${FORO}${g.hallada.tema}" target="_blank" rel="noopener">${esc(g.hallada.aventura)}</a>` : `<b>${esc(g.hallada.aventura)}</b>`}<span>${esc(g.hallada.lugar)}</span></p>` : ""}
        ${g.cita.map(([ko, es, de]) => `<blockquote class="${de === "Hana" ? "cita-h" : "cita-p"}"><span lang="ko">${esc(ko)}</span>${esc(es)}<cite>— ${esc(de)}</cite></blockquote>`).join("")}</div>
      <div class="pagina der"><h4>Descripción</h4><p>${esc(g.descripcion)}</p><h4>Efectos</h4><p>${esc(g.efectos)}</p><h4>Uso</h4><p>${esc(g.uso)}</p><h4>notas de H.</h4>${g.notas.map(([ko, es]) => `<p class="nota-h"><span lang="ko">${esc(ko)}</span>${esc(es)}</p>`).join("")}<p class="num">— ${g.pag} —</p></div></div>
      <div class="hojear"><button type="button" class="btn" data-h="-1" ${hoja ? "" : "disabled"}>‹ Anterior</button><span>${hoja + 1} / ${F.grimorio.length}</span><button type="button" class="btn" data-h="1" ${hoja < F.grimorio.length - 1 ? "" : "disabled"}>Siguiente ›</button></div>
      <div class="indice">${F.grimorio.map((p, i) => `<button type="button" data-g="${i}" aria-pressed="${i === hoja}"><img src="img/${p.img}.webp" alt=""><span>${esc(p.nombre)}</span></button>`).join("")}</div>
      <p class="meta pista">Fragmentos del <a href="${FORO}/t38063-grimorio-silvano" target="_blank" rel="noopener">Grimorio Silvano completo</a>, que está en el foro.</p>`; }
  };
  const lista = {pociones: F.pociones, rituales: F.rituales, objetos: F.objetos};
  const muestra = t => {
    tab = t; document.querySelectorAll("[data-tab]").forEach(b => b.setAttribute("aria-selected", b.dataset.tab === t));
    $("#vista").innerHTML = vistas[t](); $("#vista").className = "vista-" + t;
    $("#info").innerHTML = t === "grimorio" ? "" : info(lista[t][0]); marca("#vista [data-i]", 0);
    try { history.replaceState(null, "", "#" + t + (t === "grimorio" ? "-" + (hoja + 1) : "")); } catch {}
  };
  document.querySelector(".pestanas").addEventListener("click", e => { const b = e.target.closest("[data-tab]"); if (b) muestra(b.dataset.tab); });
  $("#vista").addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.i != null) { $("#info").innerHTML = info(lista[tab][+b.dataset.i]); marca("#vista [data-i]", +b.dataset.i); if (innerWidth < 760) $("#info").scrollIntoView({behavior: "smooth", block: "nearest"}); }
    if (b.dataset.h) { hoja += +b.dataset.h; muestra("grimorio"); }
    if (b.dataset.g) { hoja = +b.dataset.g; muestra("grimorio"); }
  });
  $("#info").addEventListener("click", e => { if (e.target.closest("[data-abrir]")) { hoja = 0; muestra("grimorio"); $("#vista").scrollIntoView({behavior: "smooth"}); } });
  const h = location.hash.slice(1).split("-");
  if (h[0] === "grimorio") hoja = Math.min(Math.max((+h[1] || 1) - 1, 0), F.grimorio.length - 1);
  muestra(vistas[h[0]] ? h[0] : "pociones");
}

/* Archivo médico */
if (document.querySelector("#expediente")) {
  const $ = s => document.querySelector(s);
  const esc = t => String(t).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  const SELLO = {alta: "Alta", resucitada: "Resucitada", observacion: "En observación"};
  const aventura = (pj, nombre) => pj.aventuras.find(a => a.nombre === nombre) || (MENORES[pj.id] || []).find(m => m.nombre === nombre) || {};
  let pac = PERSONAJES[0].id, sel = -1;
  $(".carpetas").innerHTML = PERSONAJES.map(p => `<button type="button" role="tab" data-p="${p.id}" style="--c:${p.color}"><img src="img/cama_${p.id}_4.webp" alt=""><span>${esc(p.nombre.split(" ")[0])}</span><b>${ARCHIVO[p.id].length}</b></button>`).join("");
  const pinta = () => {
    const pj = PERSONAJES.find(p => p.id === pac), L = ARCHIVO[pac];
    document.querySelectorAll("[data-p]").forEach(b => b.setAttribute("aria-selected", b.dataset.p === pac));
    const heridas = L.reduce((s, x) => s + (x.heridas || 0), 0), muertes = L.filter(x => x.muerte).length;
    $("#expediente").innerHTML = `<div class="exp" style="--c:${pj.color}">
      <div class="exp-izq">
        <div class="paciente"><div class="cama-anim"><img src="img/cama_${pac}_1.webp" alt="${esc(pj.nombre)} en una cama de San Mungo"><img class="parpado" src="img/cama_${pac}_2.webp" alt=""></div>
          <div><p class="meta">Paciente</p><h2>${esc(pj.nombre)}</h2>
          <dl class="cifras"><div><dt>Ingresos</dt><dd>${L.length}</dd></div><div><dt>Heridas</dt><dd>${heridas}</dd></div><div><dt>Muertes</dt><dd>${muertes}</dd></div></dl></div></div>
        <div class="diagrama"><img src="img/diagrama.webp" alt="Diagrama del cuerpo" width="1086" height="1448">
          ${L.map((x, i) => `<button type="button" class="marca m-${x.marca}" data-i="${i}" style="left:${x.zona[0]}%;top:${x.zona[1]}%" aria-label="${i + 1}. ${esc(x.titulo)}"><img src="img/mk_${x.marca === "herida" ? "herida" : x.marca}.webp" alt=""><b>${i + 1}</b></button>`).join("")}
        </div>
      </div>
      <ol class="ingresos">${L.length ? L.map((x, i) => { const a = aventura(pj, x.aventura); return `<li data-i="${i}" tabindex="-1">
        <img class="les" src="img/les_${x.lesion}.webp" alt="">
        <div><p class="meta"><b>${i + 1}</b> · ${a.tema ? `<a href="${FORO}${a.tema}" target="_blank" rel="noopener">${esc(x.aventura)}</a>` : esc(x.aventura)}${a.cuando ? " · " + esc(a.cuando) : ""}</p>
        <h3>${esc(x.titulo)}</h3><p>${esc(x.relato)}</p>
        ${x.tratamiento.length ? `<ul class="trat">${x.tratamiento.map(([ic, t]) => `<li><img src="img/tr_${ic}.webp" alt="">${esc(t)}</li>`).join("")}</ul>` : ""}</div>
        <span class="sello s-${x.sello}">${SELLO[x.sello]}</span></li>`; }).join("") :
        `<li class="limpio"><img src="img/cama_${pac}_3.webp" alt=""><div><h3>Expediente limpio</h3><p>No hay ingresos registrados en San Mungo. Por ahora.</p></div><img class="curita" src="img/mk_curita.webp" alt=""></li>`}</ol>
    </div>`;
    try { history.replaceState(null, "", "#" + pac); } catch {}
  };
  const marca = i => { sel = i; document.querySelectorAll("#expediente [data-i]").forEach(e => e.classList.toggle("activo", +e.dataset.i === i)); };
  $(".carpetas").addEventListener("click", e => { const b = e.target.closest("[data-p]"); if (b) { pac = b.dataset.p; pinta(); } });
  $("#expediente").addEventListener("click", e => {
    const m = e.target.closest(".marca"); if (m) { marca(+m.dataset.i); const li = $(`.ingresos li[data-i="${m.dataset.i}"]`); li.scrollIntoView({behavior: "smooth", block: "nearest"}); li.focus({preventScroll: true}); return; }
    const li = e.target.closest(".ingresos li[data-i]"); if (li && !e.target.closest("a")) marca(+li.dataset.i);
  });
  const h = location.hash.slice(1); if (ARCHIVO[h]) pac = h;
  pinta();
}
