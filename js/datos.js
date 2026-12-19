/* =====================================================================
   DATOS DE LA PÁGINA
   Este es el único archivo que hay que tocar para sumar o corregir cosas.

   Turnos de cada aventura:
     r = rápidos   n = normales   l = lentos   f = faltas
     s = jugados sin desglose (cuando el máster no separa velocidades)

   Estados posibles: "Terminada", "En curso", "Próxima", "Abandonada", "Cerrada"

   Dibujos: cada personaje usa img/ID_1.webp (parado), ID_2 (ojos cerrados),
   ID_3 (saludando) e ID_4 (retrato), donde ID es su "id".
   ===================================================================== */

const FORO = "https://hp-avada-kedavra.foroactivo.com";

const PERSONAJES = [
  {
    id: "hana", nombre: "Hana Park", color: "#6B62AE",
    linea: "Sanadora en San Mungo, ex Hufflepuff. Fue mi primer personaje en el foro y con ella aprendí a jugar aventuras.",
    aventuras: [
      { nombre: "Oscuridad en la Arboleda", tipo: "Acontecimiento", estado: "Terminada", cuando: "mayo a agosto de 2025",
        r: 20, n: 0, l: 0, f: 0, tema: "/t36175-acontecimiento-oscuridad-en-la-arboleda",
        trama: "Un sueño la arrastra de noche a la Arboleda de Feneas, envenenada por los Druidas Negros. Casi termina convertida en árbol junto a Amanda y Herne, y se despierta en la enfermería." },
      { nombre: "Los Hijos del Silencio", tipo: "Misión de prueba", estado: "Terminada", cuando: "junio a septiembre de 2025",
        r: 17, n: 4, l: 0, f: 0, tema: "/t36276-mision-los-hijos-del-silencio",
        trama: "En la isla de Staffa sigue el rastro de una orden desaparecida, entre tejos negros y lapsana devoramagia. Al escapar de la gruta sufre una despartición y Elizabeth la salva." },
      { nombre: "El estudio de Miss Morgana Blair", tipo: "Misión", estado: "Abandonada", cuando: "octubre de 2025 a enero de 2026",
        r: 4, n: 5, l: 7, f: 5, tema: "/t36833-mision-el-estudio-de-miss-morgana-blair",
        trama: "Una alumna entra en trance en plena exposición y Hana la lleva a la enfermería con Woojin. La historia siguió sin ella." },
      { nombre: "Ratas en el Laberinto", tipo: "Misión de prueba", estado: "En curso", cuando: "desde noviembre de 2026",
        r: 5, n: 0, l: 0, f: 0, provisional: true, tema: "/t38018-ratas-en-el-laberinto-mision",
        trama: "Busca al señor Driftwood en la mansión Ashenhall. Está herida, habla con las plantas y hay algo en la casa que suena como un latido." }
    ]
  },
  {
    id: "alain", nombre: "Alain D. Balsan", color: "#A3000D",
    linea: "Gryffindor de séptimo y heredero francés. Va fracasando con estilo por la vida, y a mí me encanta jugarlo así.",
    aventuras: [
      { nombre: "Instituto Sawyer: Nuevos comienzos", tipo: "Acontecimiento", estado: "Terminada", cuando: "julio a noviembre de 2025",
        r: 13, n: 13, l: 3, f: 0, tema: "/t36439-instituto-sawyer-nuevos-comienzos-acontecimiento",
        trama: "Se anota en el campamento de verano porque queda bonito en el expediente y comparte cuarto con Gael. Sale con mejor pelo que notas." },
      { nombre: "Votos de Sangre", tipo: "Misión de prueba", estado: "Terminada", cuando: "octubre a diciembre de 2026",
        r: 19, n: 1, l: 0, f: 0, provisional: true, tema: "/t37852-votos-de-sangre-mision",
        trama: "Invitado al compromiso de Cordelia Pennifold y Crispin Alderwych, se pasa la fiesta detrás de una reunión de puristas que nunca llega a ver. Termina ofreciéndole una tregua a Galina." }
    ]
  },
  {
    id: "astrid", nombre: "Astrid Asplund", color: "#4F7F98",
    linea: "Arqueóloga e historiadora. Entre una aventura y otra se convirtió en la mamá de Augustus.",
    aventuras: [
      { nombre: "Sucesos en Londres", tipo: "Misión", estado: "Terminada", cuando: "mayo a diciembre de 2025",
        r: 24, n: 3, l: 4, f: 0, tema: "/t36211-sucesos-en-londres-mision",
        trama: "Hay un asesino suelto en pleno Simposio Internacional de Magia. Ella da su charla, cuida a Augustus en San Mungo y descifra un mapa de runas mientras la ciudad se complica." },
      { nombre: "Un alma nueva para el océano", tipo: "Acontecimiento", estado: "Terminada", cuando: "agosto a octubre de 2025",
        r: 1, n: 8, l: 7, f: 2, tema: "/t36480-acontecimiento-un-alma-nueva-para-el-oceano",
        trama: "Embarazada, asiste al funeral del druida Belenor cuando empiezan a despertar los fomorianos. Terminada la batalla, elige irse a San Mungo a cuidar a su hijo." }
    ]
  },
  {
    id: "david", nombre: "David E. Kang", color: "#4E7A5E",
    linea: "De la milicia de élite. Entró a su única aventura cubriéndole la espalda a su Jefe, y siempre andaba pensando en jugar Warhammer.",
    aventuras: [
      { nombre: "Rastros obscuros", tipo: "Acontecimiento", estado: "Cerrada", cuando: "julio a noviembre de 2025",
        r: 6, n: 6, l: 16, f: 1, nota: "Los primeros 17 son de la planilla del máster y los otros 12 los conté con su misma regla.", tema: "/t36402-rastros-obscuros-acontecimiento",
        trama: "Se infiltra en un local clandestino de Knockturn detrás de la obscura, una droga que no deja rastro. Quedó sin final en el foro y el máster contó después cómo seguía." }
    ]
  }
];

const COMO_MASTER = [
  {
    nombre: "Lindenmere, 1924", tipo: "Acontecimiento cooperativo", estado: "Próxima", dibujo: "lindenmere",
    cuando: "Empieza el 23 de diciembre de 2026",
    trama: "Un grupo de curiosos va a ver a cientos de augureys reunidos en un valle inglés. Iba a ser una excursión de un día. Hay quien dice que, algunas tardes, todavía se escucha un vals.",
    datos: [["Género", "Misterio, drama e investigación"], ["Plazas", "De 6 a 9"], ["Turnos", "Miércoles y sábados"], ["Ambientado en", "Primavera de 2034"]],
    tema: "/t38080-lindenmere-1924-organizacion", enlace: "Ver la organización"
  },
  {
    nombre: "Magic Chef", tipo: "Acontecimiento", estado: "En curso", dibujo: "magicchef",
    cuando: "Desde octubre de 2026",
    trama: "Veinte concursantes, un jurado difícil y un concurso de cocina mágica en Hogsmeade que sale al aire con todos sus desastres.",
    datos: [["Género", "Comedia y competencia"], ["Concursantes", "20"], ["Turnos", "Martes y viernes"], ["Ambientado en", "Febrero de 2034"]],
    tema: "/t37947-magic-chef-acontecimiento", enlace: "Leer el acontecimiento"
  },
  {
    nombre: "Las Manos del Ministro", tipo: "Misión de prueba", estado: "Abandonada", dibujo: "ministro",
    cuando: "Agosto a noviembre de 2025",
    trama: "Una comitiva de Hogwarts visita la Universidad Mágica Nacional de Buenos Aires y alguien se lleva las manos de un ministro muerto. Cada turno tenía título de canción: Ciudad Mágica, Jijiji, Arde.",
    datos: [["Género", "Misterio político"], ["Jugadores", "5"], ["Publicados", "4 prólogos y 16 turnos"], ["Ambientado en", "Buenos Aires mágico"]],
    tema: "/t36518-mision-las-manos-del-ministro", enlace: "Leer la misión"
  }
];

const COMO_JUEGO = [
  ["Posteo apenas puedo", "En la Arboleda los 20 turnos entraron como rápidos, y en Votos de Sangre fueron 19 de 20. Si sale turno y estoy, respondo."],
  ["Presto atención a todo", "Si bien a veces mi personaje NO puede responder porque no es algo que mi personaje note, siempre le voy a comentar algo que me gustó en el privado, o cuando haga feedback."],
  ["No me da vergüenza fallar dados", "Una mala tirada me da algo para escribir. Con Alain es prácticamente el plan. Con David, una maldición XD."],
  ["Cuido la coherencia", "Jamás voy a metarrolear, es algo que me parece falta de etiqueta en el roleo. Por más de que algo me beneficie, nunca forzaré a mi personaje a hacer una acción que es fuera de personaje."],
  ["Dejo reseña cuando termina", "Digo lo que me gustó y también lo que mejoraría, con ejemplos. Es mi manera de agradecer el trabajo de quien dirige. Mis críticas siempre serán constructivas y jamás destructivas."],
  ["A veces no llego", "Tengo 8 faltas en 189 turnos. Cinco son de Morgana Blair, la única aventura que abandoné como jugadora."],
  ["PLANTAS", "Con Hana me encanta hacer tramas herbológicas, es mi pasión, xD no puedo evitarlo.", "flor"]
];

const ME_GUSTA = [
  "Poder deducir cosas sin que haya una tirada para cada pista.",
  "Que un fallo abra otra puerta en vez de dejarme en el mismo pasillo.",
  "Los PNJ con voz propia, que contestan y tienen sus límites.",
  "Que se pueda hablar con quien dirige. Prefiero un máster contento y un turno tarde.",
  "Las historias que se entienden aunque no hayas jugado las anteriores."
];

const LOGROS = [
  ["m_canon", "Al pie del cañón", "Los Hijos del Silencio", "Responder todos los turnos."],
  ["m_reloj", "Giratiempos", "Sucesos en Londres", "Estar en todos los turnos."],
  ["m_hojas", "Las tres lapsanas", "Los Hijos del Silencio", "Juntar una muestra en cada lugar donde crece."],
  ["m_fantasma", "Diario de un fantasma", "Los Hijos del Silencio", "Encontrar el libro escondido en el sótano. Fui la única."],
  ["m_atril", "Profesor", "Sucesos en Londres", "Dar una charla en el Simposio."],
  ["m_libros", "Coleccionista de libros", "Sucesos en Londres", "Volver con un libro nuevo para la biblioteca."]
];

const COMO_DIRIJO = [
  ["La historia sale de lo que escriben", "Los dados orientan, pero narro a partir de lo que cada jugador hizo en su post. Sus personajes son suyos: yo solo muevo a los PNJ."],
  ["Cada PNJ tiene su voz", "Y también su color, para que se sepa quién habla sin tener que buscarlo."],
  ["Las reglas están desde el primer día", "Plazos, turnos rápidos y lentos, ausencias y avisos de contenido van en la organización antes de empezar."],
  ["Armo herramientas", "Hago trackers para seguir turnos y recursos, y fichas que se completan sin saber nada de código. Mi tracker se usó en Votos de Sangre, El castillo de cristal y El hospital de la memoria."]
];

const DIALOGO = [
  "¡Hola! Soy Hana. Estoy en el foro desde febrero de 2025 y este es mi cuaderno de partidas.",
  "Juego con Hana Park, Alain Balsan y Astrid Asplund. Mi otra cuenta, David Kang, por ahora está desactivada.",
  "Cuando no estoy jugando en aventuras, estoy creando mis propias aventuras, participando en tramas del foro, diseñando, o haciendo algún código.",
  "Más abajo está mi huerta: cada turno que jugué es una planta. Si querés, regala.",
  "Posteo en horario de Argentina: UTC -3, Argentina Time (ART)."
];

/* Mapa: cada nivel tiene su dibujo (img/NOMBRE.webp), las zonas que se agrandan y los pines de aventuras.
   Las posiciones van en porcentaje del dibujo: [izquierda, arriba]. */
const MAPA = {
  mundo: { nombre: "El mundo", img: "mapa_mundo",
    zonas: [["uk", "Reino Unido", 45.8, 21], ["baires", "Buenos Aires", 29.6, 73]], pines: [] },
  uk: { nombre: "Reino Unido", img: "mapa_uk", padre: "mundo",
    zonas: [["escocia", "Escocia", 49.5, 22], ["londres", "Londres", 71, 68]],
    pines: [["Votos de Sangre", 62, 83, "Residencia de los Pennifold, a las afueras de Shere, Surrey"],
            ["Lindenmere, 1924", 60, 64, "Un valle de la campiña inglesa"]] },
  escocia: { nombre: "Escocia", img: "mapa_escocia", padre: "uk", zonas: [],
    pines: [["Los Hijos del Silencio", 13, 38, "La isla de Staffa"],
            ["Ratas en el Laberinto", 88, 39, "Mansión Ashenhall, Valle de Glencoe, Highlands"],
            ["Magic Chef", 53, 50, "El Gran Pabellón de los Fogones, una carpa encantada a las afueras de Hogsmeade"],
            ["El estudio de Miss Morgana Blair", 63, 22, "Hogwarts"],
            ["Oscuridad en la Arboleda", 76, 31, "La Arboleda de Feneas, cerca de Hogwarts"],
            ["Instituto Sawyer: Nuevos comienzos", 45, 44, "Instituto Sawyer de Magia Aplicada (I.S.M.A.), Hogsmeade"],
            ["Un alma nueva para el océano", 9, 63, "Algún punto de las islas escocesas"]] },
  londres: { nombre: "Londres", img: "mapa_londres", padre: "uk", zonas: [],
    pines: [["Sucesos en Londres", 85.5, 27, "El Simposio de Magia y el Hospital San Mungo"],
            ["Rastros obscuros", 87, 55, "Un local del Callejón Knockturn"]] },
  baires: { nombre: "Buenos Aires", img: "mapa_baires", padre: "mundo", zonas: [],
    pines: [["Las Manos del Ministro", 27, 42.5, "Universidad Mágica Nacional de Buenos Aires"]] }
};
