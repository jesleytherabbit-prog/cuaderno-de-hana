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
        r: 16, n: 4, l: 0, f: 0, tema: "/t37852-votos-de-sangre-mision",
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
        trama: "Embarazada, asiste al funeral del druida Belenor cuando empiezan a despertar los fomorianos. Herida por los hechizos de hielo, al terminar la batalla decide ir a San Mungo para que la revisen a ella y al bebé." }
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

/* Logros de cada personaje: [ícono en img/, nombre, aventura, qué hizo, personaje] */
const LOGROS = [
  ["m_canon", "Al pie del cañón", "Los Hijos del Silencio", "Responder todos los turnos.", "hana"],
  ["m_herborista", "Herborista aficionado", "Los Hijos del Silencio", "Reconocer al menos una de las plantas mágicas de Staffa.", "hana"],
  ["m_mural", "Primus Custos, el sin rostro", "Los Hijos del Silencio", "Quedarme un momento mirando el mural del sótano.", "hana"],
  ["m_fantasma", "Diario de un fantasma", "Los Hijos del Silencio", "Encontrar el libro escondido en el sótano. Fui la única.", "hana"],
  ["m_te", "Un té para los caídos", "Los Hijos del Silencio", "Sacar una muestra viable de tejo negro.", "hana"],
  ["m_hojas", "Las tres lapsanas", "Los Hijos del Silencio", "Juntar una muestra en cada lugar donde crece.", "hana"],
  ["m_faro", "En el estómago de la bestia", "Los Hijos del Silencio", "Entrar al faro.", "hana"],
  ["m_olvido", "¡Espera! Me olvidé algo", "Los Hijos del Silencio", "Salir del faro después de haber entrado. ¿Sería por la estatua asesina?", "hana"],
  ["m_cristal", "El faro interior", "Los Hijos del Silencio", "Subir hasta lo alto del faro y ver lo que escondía el cristal de energía.", "hana"],
  ["m_espejito", "Espejito, espejito", "Los Hijos del Silencio", "Cruzar la puerta oculta tras el espejo sin romperla.", "hana"],
  ["m_espejo", "Frente al espejo", "Los Hijos del Silencio", "Contemplar el ritual corrupto del Espejo de la Verdad.", "hana"],
  ["m_hijos", "Los nuevos Hijos", "Los Hijos del Silencio", "Conseguir el epílogo al terminar con el ritual corrupto.", "hana"],
  ["m_manos", "La flor y nata", "Votos de Sangre", "Completar la aventura sin que me eliminen por ausencias.", "alain"],
  ["m_zapatos", "¿Me concede este baile?", "Votos de Sangre", "Bailar durante la celebración.", "alain"],
  ["m_arbol", "La sangre llama a la sangre", "Votos de Sangre", "Ganarme la confianza del doctor Hengrave y entrar a la reunión privada de los puristas. Fui el único.", "alain"],
  ["m_puerta", "El invitado indeseado", "Votos de Sangre", "Conseguir que me echen dos veces de la misma reunión.", "alain"],
  ["m_aldaba", "A la segunda va la vencida", "Votos de Sangre", "Lograr que Crispin vaya a la reunión de los puristas, aunque al principio no quería.", "alain"],
  ["m_abanico", "Detrás de todo gran hombre...", "Votos de Sangre", "Averiguar qué se tramaba contra el compromiso de los Alderwych.", "alain"],
  ["m_lupa", "Cherchez la femme", "Votos de Sangre", "Descubrir el papel de Celia Penruddock en los planes de los puristas.", "alain"],
  ["m_ojal", "El dilema del novio", "Votos de Sangre", "Que Crispin confiese lo que de verdad siente sobre su matrimonio.", "alain"],
  ["m_tazas", "Un poco de espacio", "Votos de Sangre", "Que Celia deje de exigirle a Crispin una respuesta inmediata.", "alain"],
  ["m_monio", "Dar la cara", "Votos de Sangre", "Hacerme cargo ante los Alderwych del retraso de Crispin para que Celia no tuviera que dar explicaciones.", "alain"],
  ["m_galera", "Un caballero de verdad", "Votos de Sangre", "Ganarme el agradecimiento de Celia cuando fracasaron sus planes de boda. Me la llevé de aliada.", "alain"],
  ["m_bolsillo", "Justo a tiempo", "Votos de Sangre", "Intervenir en el ala oriental para que los prometidos llegaran a tiempo al Voto de Sangre.", "alain"],
  ["m_reloj", "Giratiempos", "Sucesos en Londres", "Estar en todos los turnos.", "astrid"],
  ["m_llaves", "Ingenioso", "Sucesos en Londres", "Usar mis trasfondos.", "astrid"],
  ["m_yunque", "Forjando el destino", "Sucesos en Londres", "Usar un punto de destino.", "astrid"],
  ["m_escarapela", "¡La Convención!", "Sucesos en Londres", "Asistir al Simposio Internacional de Londres.", "astrid"],
  ["m_bolsa", "Chucherías por doquier", "Sucesos en Londres", "Comprar algo en el Simposio.", "astrid"],
  ["m_cuaderno", "Estudiante", "Sucesos en Londres", "Ir a tres charlas del Simposio.", "astrid"],
  ["m_atril", "Profesor", "Sucesos en Londres", "Dar una charla en el Simposio.", "astrid"],
  ["m_libros", "Coleccionista de libros", "Sucesos en Londres", "Volver con un libro nuevo para la biblioteca.", "astrid"],
  ["m_profeta", "Figura pública", "Sucesos en Londres", "Salir en el Profeta.", "astrid"],
  ["m_sobre", "Informante", "Sucesos en Londres", "Ayudar al Ministerio con el caso del Asesino de Londres.", "astrid"],
  ["m_martillo", "Historiador duende", "Sucesos en Londres", "Aprender la historia secreta de Grekto.", "astrid"],
  ["m_copa", "Arte duendigoniza", "Sucesos en Londres", "Aprender la historia completa de las reliquias de Gringotts.", "astrid"]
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
  escocia: { nombre: "Escocia", img: "mapa_escocia2", padre: "uk",
    zonas: [["hogwarts", "Hogwarts", 55, 15]],
    pines: [["Los Hijos del Silencio", 12, 32, "La isla de Staffa"],
            ["Ratas en el Laberinto", 77, 73, "Mansión Ashenhall, Valle de Glencoe, Highlands"],
            ["Magic Chef", 71, 45, "El Gran Pabellón de los Fogones, una carpa encantada a las afueras de Hogsmeade"],
            ["Oscuridad en la Arboleda", 79.5, 32, "La Arboleda de Feneas, cerca de Hogwarts"],
            ["Instituto Sawyer: Nuevos comienzos", 62, 47, "Instituto Sawyer de Magia Aplicada (I.S.M.A.), Hogsmeade"],
            ["Un alma nueva para el océano", 8.5, 54, "Algún punto de las islas escocesas"]] },
  hogwarts: { nombre: "Hogwarts", img: "mapa_hogwarts", padre: "escocia", zonas: [],
    pines: [["El estudio de Miss Morgana Blair", 50, 30, "Hogwarts"]] },
  londres: { nombre: "Londres", img: "mapa_londres", padre: "uk", zonas: [],
    pines: [["Sucesos en Londres", 85.5, 27, "El Simposio de Magia y el Hospital San Mungo"],
            ["Rastros obscuros", 87, 55, "Un local del Callejón Knockturn"]] },
  baires: { nombre: "Buenos Aires", img: "mapa_baires", padre: "mundo", zonas: [],
    pines: [["Las Manos del Ministro", 27, 42.5, "Universidad Mágica Nacional de Buenos Aires"]] }
};

/* Aventuras menores de cada personaje (según su recordadora): gestas, ganchos, oficiales, eventos y clases.
   tipo: "gesta" | "gancho" | "oficial" | "evento" | "clase" | "quidditch". Opcionales: con, lugar, estado, materia, nota. */
const MATERIAS = {HyP: "Herbología y Pociones", EyT: "Encantamientos y Transformaciones", HM: "Historia de la Magia", MR: "Magia Ritual", AAA: "Adivinación, Astrología y Astronomía", EEMM: "Estudios Muggles", DCAO: "Defensa contra las Artes Oscuras", CCM: "Cuidado de Criaturas Mágicas"};
const MENORES = {
  hana: [
    {"tipo": "gesta", "nombre": "Perfectamente Imperturbable", "lugar": "Zona residencial, Hogsmeade", "cuando": "03.04.2032", "tema": "/t36133-gesta-perfectamente-imperturbable-sage", "con": "Sage Sawyer", "sitio": "hogsmeade"},
    {"tipo": "gesta", "nombre": "Volver a Feneas", "lugar": "La Arboleda de Feneas, cerca de Hogwarts", "cuando": "Septiembre 2032", "tema": "/t36675-gesta-volver-a-feneas-adolfina-amanda", "con": "Adolfina Doubtfire y Amanda Goldgrasp", "sitio": "feneas"},
    {"tipo": "gesta", "nombre": "¡Es una fiesta! Halloween Party", "lugar": "Casa de los Gritos, Hogsmeade", "cuando": "30.10.2032", "tema": "/t36832-gestaes-una-fiesta-halloween-party", "sitio": "hogsmeade"},
    {"tipo": "gancho", "nombre": "Zumbido", "lugar": "Hogsmeade, limpiando las calles", "cuando": "Mediados de noviembre 2033", "tema": "/t38001-ganchozumbido-o-woojin", "con": "Woojin Moon", "sitio": "hogsmeade"},
    {"tipo": "oficial", "nombre": "Viviendo el sueño o soñando la vida", "lugar": "Ocio nocturno, Londres", "cuando": "15.07.2032", "tema": "/t36065-oficial-viviendo-el-sueno-o-sonando-la-vida-hana-park", "con": "Daphne Callahan", "sitio": "ocio"},
    {"tipo": "oficial", "nombre": "Misterio en Thurso", "lugar": "Thurso", "cuando": "22.07.2032", "tema": "/t36215-oficial-misterio-en-thurso-ryker", "con": "Ryker Patrick", "sitio": "thurso"},
    {"tipo": "oficial", "nombre": "Bastión Feérico", "lugar": "Bastión Woodcroft, Highlands escocesas", "cuando": "01.11.2032", "tema": "/t36838-oficial-bastion-feerico-o-elizabeth-hazael", "con": "Elizabeth Atkinson y Hazael Grimhood", "sitio": "woodcroft"},
    {"tipo": "oficial", "nombre": "Vacaciones Familiares", "lugar": "La Cuna del Fénix, Bermudas", "cuando": "Navidad 2032", "tema": "/t36788-oficial-vacaciones-familiares-o-woojin", "con": "Woojin Moon", "sitio": "bermudas"},
    {"tipo": "oficial", "nombre": "Caso Aislado", "lugar": "Callejón Diagon", "cuando": "Octubre 2033", "tema": "/t37823-oficialcaso-aislado-katie-castairs", "con": "Katie Carstairs", "sitio": "diagon"},
    {"tipo": "oficial", "nombre": "Lacrimae Aurorae", "lugar": "Bastión Woodcroft, Highlands escocesas", "cuando": "Diciembre 2033", "tema": "/t38046-oficiallacrimae-aurorae-o-woojin", "con": "Woojin Moon", "sitio": "woodcroft"},
    {"tipo": "oficial", "nombre": "Reporte Anual", "lugar": "Hospital San Mungo", "cuando": "22.12.2033", "tema": "/t38060-oficialreporte-anual-o-irina", "con": "Irina Mills", "estado": "En curso", "sitio": "sanmungo"},
    {"tipo": "evento", "nombre": "Delegación Estudiantil", "lugar": "Nimara, en el desierto de Namib", "cuando": "22.08.2032", "tema": "/t36239-evento-delegacion-estudiantil-ryker", "con": "Ryker Patrick", "sitio": "nimara"},
    {"tipo": "clase", "nombre": "La poción más repugnante", "materia": "HyP", "cuando": "03.02.2032", "tema": "/t35860-febrero-2032-la-pocion-mas-repugnante", "nota": "Aceptable", "sitio": "invernaderos"},
    {"tipo": "clase", "nombre": "Las pruebas del cuervo", "materia": "EyT", "cuando": "01.03.2032", "tema": "/t35983-marzo-de-2031-las-pruebas-del-cuervo", "nota": "Aceptable", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Druidas", "materia": "HM", "cuando": "10.03.2032", "tema": "/t35965-marzo-2032-druidas", "nota": "Aceptable", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Portus Minima", "materia": "MR", "cuando": "11.03.2032", "tema": "/t36016-6-clase-mr-marzo-3032-portus-minima", "nota": "Extraordinario", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "¿A quién no le gustan las flores?", "materia": "HyP", "cuando": "11.03.2032", "tema": "/t35960-marzo-2032-a-quien-no-le-gustan-las-flores", "nota": "Extraordinario", "sitio": "invernaderos"},
    {"tipo": "clase", "nombre": "Equinoccios", "materia": "AAA", "cuando": "20.03.2032", "tema": "/t35966-aaa-clase-6-a-equinoccios", "nota": "Aceptable", "sitio": "torre"},
    {"tipo": "clase", "nombre": "La magia es el vínculo que enlaza todo", "materia": "EyT", "cuando": "01.04.2032", "tema": "/t36116-abril-de-2031-la-magia-es-el-vinculo-que-enlaza-todo", "nota": "Extraordinario", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Loqui ad me", "materia": "MR", "cuando": "07.04.2032", "tema": "/t36095-abril-de-2023-loqui-ad-me", "nota": "Supera las Expectativas", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Sensaciones en el bosque", "materia": "HyP", "cuando": "09.04.2032", "tema": "/t36096-abril-2032-sensaciones-en-un-bosque", "nota": "Extraordinario", "sitio": "invernaderos"},
    {"tipo": "clase", "nombre": "Mucho Arte", "materia": "EEMM", "cuando": "09.04.2032", "tema": "/t36079-eemm-abril-2032-mucho-arte", "nota": "Extraordinario", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Un par de huevos", "materia": "AAA", "cuando": "15.04.2032", "tema": "/t36077-aaa-clase-7-a-un-par-de-huevos", "nota": "Extraordinario", "sitio": "torre"},
    {"tipo": "clase", "nombre": "El Arte de la Ocultación", "materia": "EyT", "cuando": "Principios de mayo 2032", "tema": "/t36185-mayo-2032-el-arte-de-la-ocultacion", "nota": "Supera las Expectativas", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Mago, Muggle o Squib", "materia": "HM", "cuando": "03.05.2032", "tema": "/t36171-hm-clase-8-mago-muggle-o-squib", "nota": "Aceptable", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Ritual de la Autopsia", "materia": "MR", "cuando": "04.05.2032", "tema": "/t36172-mr-mayo-del-2032-ritual-de-la-autopsia", "nota": "Extraordinario", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Burbujas Peligrosas", "materia": "HyP", "cuando": "06.05.2032", "tema": "/t36169-mayo-2032-burbujas-peligrosas", "nota": "Aceptable", "sitio": "invernaderos"},
    {"tipo": "clase", "nombre": "Lo que los muggles deben seguir ignorando", "materia": "EEMM", "cuando": "07.05.2032", "tema": "/t36176-eemm-mayo-2032-lo-que-los-muggles-deben-seguir-ignorando", "nota": "Extraordinario", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Lee mis labios", "materia": "AAA", "cuando": "13.05.2032", "tema": "/t36162-aaa-clase-8-a-lee-mis-labios", "nota": "Supera las Expectativas", "sitio": "torre"},
    {"tipo": "clase", "nombre": "Oscuridad Total", "materia": "DCAO", "cuando": "28.05.2032", "tema": "/t36181-dcao-oscuridad-total-mayo-2032", "nota": "Extraordinario", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Examen final de Magia Ritual", "materia": "MR", "cuando": "04.06.2032", "nota": "Extraordinario", "tema": "/t36261-junio-2032-examen-de-magia-ritual", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Examen final de Historia de la Magia", "materia": "HM", "cuando": "07.06.2032", "nota": "Aceptable", "tema": "/t36250-hm-clase-9-examenes", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Examen final de Adivinación, Astrología y Astronomía", "materia": "AAA", "cuando": "10.06.2032", "nota": "Supera las Expectativas", "tema": "/t36258-aaa-clase-9-a-examenes-generales", "sitio": "torre"},
    {"tipo": "clase", "nombre": "Examen final de Defensa contra las Artes Oscuras", "materia": "DCAO", "cuando": "14.06.2032", "nota": "Extraordinario", "tema": "/t36252-junio-32-examenes-finales-dcao", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Examen final de Herbología y Pociones", "materia": "HyP", "cuando": "15.06.2032", "nota": "Supera las Expectativas", "tema": "/t36264-junio-2032-examenes-finales-herbologia-y-pociones", "sitio": "invernaderos"},
    {"tipo": "clase", "nombre": "Examen final de Estudios Muggles", "materia": "EEMM", "cuando": "16.06.2032", "nota": "Extraordinario", "tema": "/t36254-eemm-junio-2032-examen-final", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Examen final de Encantamientos y Transformaciones", "materia": "EyT", "cuando": "23.06.2032", "nota": "Extraordinario", "tema": "/t36279-eyt-clase-9-a-examenes-generales", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Límites y Fundamentos", "materia": "DCAO", "cuando": "02.09.2032", "tema": "/t36656-dcao-sep-32-grupo-u-limites-y-fundamentos", "nota": "Supera las Expectativas", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Flujos de Energía", "materia": "MR", "cuando": "02.09.2032", "tema": "/t36661-mr-septiembre-2032-flujos-de-energia", "nota": "Extraordinario", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Una Ayuda Menos Sangrienta", "materia": "HyP", "cuando": "06.09.2032", "tema": "/t36663-septiembre-2032-una-ayuda-menos-sangrienta", "nota": "Supera las Expectativas", "sitio": "invernaderos"},
    {"tipo": "clase", "nombre": "Morfóndula", "materia": "CCM", "cuando": "06.09.2032", "tema": "/t36651-ccm-morfondula-septiembre", "nota": "Supera las Expectativas", "sitio": "terrenos"},
    {"tipo": "clase", "nombre": "Contrahechizos", "materia": "EyT", "cuando": "08.09.2032", "tema": "/t36649-eyt-contrahechizos-sept", "nota": "Extraordinario", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "La Magia Defensiva", "materia": "DCAO", "cuando": "02.10.2032", "tema": "/t36814-dcao-octubre-32-grupo-b-la-magia-defensiva", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Gytrash", "materia": "CCM", "cuando": "04.10.2032", "tema": "/t36794-ccm-octubre-gytrash-5-7", "sitio": "terrenos"},
    {"tipo": "clase", "nombre": "Fumigación Profesional", "materia": "MR", "cuando": "11.10.2032", "tema": "/t36810-mr-octubre-2032-fumigacion-profesional", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "A por ese imbécil", "materia": "HyP", "cuando": "14.10.2032", "tema": "/t36795-octubre-2032-a-por-ese-imbecil", "sitio": "invernaderos"},
    {"tipo": "clase", "nombre": "Básicos II", "materia": "EyT", "cuando": "22.10.2032", "tema": "/t36804-eyt-basicos-ii-oct", "sitio": "aulas"}
  ],
  alain: [
    {"tipo": "clase", "nombre": "Clase 7: Colegios Mágicos en el Mundo", "materia": "HM", "cuando": "2032", "tema": "/t36097-hm-clase-7-colegios-magicos-en-el-mundo", "sitio": "aulas"},
    {"tipo": "oficial", "nombre": "De varitas y misterios", "con": "James Kenway", "cuando": "2032", "tema": "/t36089-oficial-de-varitas-y-misterios-james", "sitio": "layfield", "lugar": "Hotel Layfield, Londres"},
    {"tipo": "evento", "nombre": "Incluso aquí estas cosas suceden", "con": "Grigori Tears", "cuando": "2032", "tema": "/t36222-evento-incluso-aqui-estas-cosas-suceden-alain-d-balsan", "sitio": "nimara", "lugar": "Nimara, en el desierto de Namib"},
    {"tipo": "clase", "nombre": "Examen de Cuidado de Criaturas Mágicas", "materia": "CCM", "cuando": "Junio 2032", "tema": "/t36274-junio-2032-examen-de-cuidado-de-criaturas-magicas", "sitio": "terrenos"},
    {"tipo": "oficial", "nombre": "La moda no consiste en destacar, sino en ser recordado", "con": "Daphne Callahan", "cuando": "2032", "estado": "Abandonada", "tema": "/t36315-oficial-la-moda-no-consiste-en-destacar-sino-en-ser-recordado-alain", "sitio": "ministerio", "lugar": "Inmediaciones del Ministerio de Magia, Londres"},
    {"tipo": "clase", "nombre": "Clase 1: Egipto Antiguo", "materia": "HM", "cuando": "2032", "tema": "/t36653-hm-clase-1-egipto-antiguo", "sitio": "aulas"},
    {"tipo": "quidditch", "nombre": "Partido de Prueba", "lugar": "Campo de quidditch de Hogwarts", "cuando": "Octubre 2032", "tema": "/t36689-partido-de-prueba-octubre-2032", "sitio": "quidditch", "con": "los equipos de Hogwarts"},
    {"tipo": "clase", "nombre": "Leyenda Negra Británica", "materia": "HM", "cuando": "2032", "tema": "/t36811-2%C2%AAa-clase-hm-leyenda-negra-britanica", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Examen Sorpresa", "materia": "HyP", "con": "la clase de Blake K. Thornton", "cuando": "Octubre 2033", "tema": "/t37862-octubre-2033-examen-sorpresa", "sitio": "invernaderos"},
    {"tipo": "oficial", "nombre": "Margen de serpiente", "con": "Seokjin Moon", "cuando": "2033", "tema": "/t38075-oficialmargen-de-serpiente-o-alain-seokjin", "sitio": "castillo", "lugar": "Hogwarts"}
  ],
  astrid: [
    {"tipo": "oficial", "nombre": "El Tiempo que Dormía", "con": "Lyall Clark", "lugar": "Edale", "cuando": "07.07.2032", "tema": "/t36124-oficial-el-tiempo-que-dormia-18-lyall-clark", "sitio": "edale"},
    {"tipo": "evento", "nombre": "Bitácora Errante", "con": "Lyall Clark y Avrenim Hatebad", "lugar": "Nimara, en el desierto de Namib", "cuando": "15.08.2032", "tema": "/t36226-evento-bitacora-errante-lyall-avrenim", "sitio": "nimara"},
    {"tipo": "oficial", "nombre": "Obsesionario Familiar", "con": "Lyall Clark", "lugar": "Aberdeen", "cuando": "04.11.2032", "tema": "/t36539-oficial-obsesionario-familiar-lyall", "sitio": "aberdeen"},
    {"tipo": "oficial", "nombre": "Bienvenidos al Mercado", "con": "Visas Starfrost", "lugar": "Hogsmeade", "cuando": "", "tema": "/t36578-oficial-bienvenidos-al-mercado-visas", "sitio": "hogsmeade"},
    {"tipo": "gesta", "nombre": "Justicia y Reparación", "lugar": "Hogsmeade", "cuando": "", "tema": "/t36865-gesta-justicia-y-reparacion-astrid", "sitio": "hogsmeade"},
    {"tipo": "gancho", "nombre": "De buena fe", "lugar": "Londres", "cuando": "", "tema": "/t38103-gancho-de-buena-fe-astrid", "sitio": "londres"},
    {"tipo": "clase", "nombre": "Clase 7: Colegios Mágicos en el Mundo", "materia": "HM", "rol": "La di como profesora", "cuando": "Abril 2032", "tema": "/t36097-hm-clase-7-colegios-magicos-en-el-mundo", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Clase 8: Mago, Muggle o Squib", "materia": "HM", "rol": "La di como profesora", "cuando": "Mayo 2032", "tema": "/t36171-hm-clase-8-mago-muggle-o-squib", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Clase 9: Exámenes", "materia": "HM", "rol": "La di como profesora", "cuando": "Junio 2032", "tema": "/t36250-hm-clase-9-examenes", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Clase 1: Egipto Antiguo", "materia": "HM", "rol": "La di como profesora", "cuando": "Curso 2032-2033", "tema": "/t36653-hm-clase-1-egipto-antiguo", "sitio": "aulas"},
    {"tipo": "clase", "nombre": "Clase 3: La Alquimia y la Búsqueda de la Piedra Filosofal", "materia": "HM", "rol": "La di como profesora", "cuando": "Curso 2032-2033", "tema": "/t36905-hm-clase-3-la-alquimia-y-la-busqueda-de-la-piedra-filosofal", "sitio": "aulas"}
  ],
  david: [
    {"tipo": "oficial", "nombre": "El soldado y el mecenas", "con": "Himmel", "lugar": "Australia", "cuando": "", "tema": "/t36348-oficial-el-soldado-y-el-mecenas-himmel", "sitio": "australia"},
    {"tipo": "evento", "nombre": "Una misión más", "con": "Spencer", "lugar": "Nimara, en el desierto de Namib", "cuando": "", "tema": "/t36314-evento-una-mision-mas-spencer", "sitio": "nimara"},
    {"tipo": "oficial", "nombre": "Feria de las Mil Pruebas", "con": "Dal", "lugar": "Hogsmeade", "cuando": "", "tema": "/t36549-oficial-feria-de-las-mil-pruebas-dal", "sitio": "hogsmeade"}
  ]
};

/* Dónde va cada grupo de aventuras menores en el mapa: [nivel, nombre del lugar, x, y].
   Cada aventura menor elige su lugar con "sitio". Las que no tienen sitio van al cofre. */
const SITIOS = {
  nimara: ["mundo", "Nimara, la ciudad errante", 53.5, 66],
  bermudas: ["mundo", "La Cuna del Fénix, Bermudas", 32.5, 39],
  australia: ["mundo", "Australia", 86, 72],
  aberdeen: ["uk", "Aberdeen", 57, 26],
  edale: ["uk", "Edale", 63, 56],
  hogsmeade: ["escocia", "Hogsmeade", 52, 51],
  feneas: ["escocia", "La Arboleda de Feneas", 84, 27],
  woodcroft: ["escocia", "Bastión Woodcroft", 24, 68],
  thurso: ["escocia", "Thurso", 36, 19],
  aulas: ["hogwarts", "Aulas del castillo", 42, 42],
  castillo: ["hogwarts", "Interior del castillo", 57, 40],
  torre: ["hogwarts", "Torre de Astronomía", 65, 20],
  invernaderos: ["hogwarts", "Invernaderos", 21, 46],
  terrenos: ["hogwarts", "Terrenos y criaturas", 68, 72],
  quidditch: ["hogwarts", "Campo de quidditch", 84, 32],
  diagon: ["londres", "Callejón Diagon", 52, 46],
  sanmungo: ["londres", "Hospital San Mungo", 79, 20],
  ministerio: ["londres", "Ministerio de Magia", 17, 30],
  layfield: ["londres", "Hotel Layfield", 40, 38],
  ocio: ["londres", "Ocio nocturno", 30, 78],
  londres: ["londres", "Calles de Londres", 64, 74]
};

/* Ficha de cada personaje: pociones, rituales, objetos y grimorio.
   img = archivo en img/ (sin .webp). nivel: "Básica", "Intermedia", "Avanzada". */
const FICHA = {
  hana: {
    tema: "/t35865-park-hana",
    pociones: [
      { img: "po_antiverita", nombre: "Antídoto contra Veritaserum", nivel: "Básica", tipo: "Contrahechizo", efecto: "Anula las pociones de la verdad. Se puede tomar hasta 24 horas antes o mientras se sufren sus efectos, que se cancelan al instante." },
      { img: "po_calmante", nombre: "Poción calmante", nivel: "Básica", tipo: "Utilidad", efecto: "Quita los nervios y los errores propios del miedo o el estrés: +2 a Frialdad y Empatía durante la escena siguiente." },
      { img: "po_memoria", nombre: "Poción de la memoria", nivel: "Básica", tipo: "Utilidad", efecto: "Aclara los recuerdos y agudiza la memoria. Muy usada contra pociones olvidadizas (y por estudiantes tramposos en época de exámenes)." },
      { img: "po_pimentonica", nombre: "Poción pimentónica", nivel: "Básica", tipo: "Sanación", req: "Medimago 1", efecto: "Remedio clásico contra el resfriado. Anula venenos y pociones básicas, salvo que exista una poción específica contra ellos." },
      { img: "po_vigorizante", nombre: "Poción vigorizante", nivel: "Básica", tipo: "Sanación", req: "Medimago 2", efecto: "Restablece la salud con una agradable sensación de calor. Estabiliza una Herida sin tirar Medicina, aunque no la cura." },
      { img: "po_descurainia", nombre: "Reactivo de Descurainia sophia", nivel: "Básica", tipo: "Sanación", req: "Medimago 2", efecto: "Sabor horrible, subidón inmediato, como una dosis enorme de cafeína. Recupera la mitad de los PA perdidos recientemente." },
      { img: "po_herbicida", nombre: "Poción herbicida", nivel: "Básica", tipo: "Utilidad", efecto: "Cuida los jardines de ingredientes y contrarresta plantas peligrosas, como un lazo del diablo. Además da Puntos de Pociones extra según Herbología." },
      { img: "po_saberhagen", nombre: "Test de Saberhagen", nivel: "Básica", tipo: "Utilidad", efecto: "Unas gotas de sangre revelan cómo es una persona o criatura: su raza, su categoría, datos biográficos y hasta su estado al tomar la muestra." },
      { img: "po_antidoto", nombre: "Antídoto", nivel: "Intermedia", tipo: "Sanación", req: "Poción pimentónica", efecto: "Remedio tosco pero eficaz: contrarresta cualquier poción nociva básica o intermedia, salvo que tenga un antídoto específico." },
      { img: "po_lapsana", nombre: "Decocción de Lapsana Devoramagia", nivel: "Intermedia", tipo: "Recompensa de misión", req: "Medimago 2", efecto: "Receta propia, creada con Elizabeth tras Staffa. Disipa todos los efectos mágicos activos sobre quien la bebe; −2 a Poder el resto del combate." },
      { img: "po_centinodia", nombre: "Concentrado de Centinodia", nivel: "Intermedia", tipo: "Sanación", req: "Reactivo de Descurainia sophia", efecto: "La versión potente del reactivo, igual de desagradable. Recupera todos los PA perdidos recientemente." },
      { img: "po_dictamo", nombre: "Esencia de Díctamo", nivel: "Intermedia", tipo: "Sanación", req: "Poción vigorizante", efecto: "Trata heridas de mediano calibre: estabiliza tres Heridas, aunque no las cura." },
      { img: "po_vitalis", nombre: "Elixir Vitalis", nivel: "Avanzada", tipo: "Sanación", req: "Esencia de Díctamo", efecto: "La poción curativa más poderosa que existe: cierra heridas de maldiciones importantes y cura por completo una Herida." }
    ],
    rituales: [
      { img: "rit_sanatoremin", nombre: "Sanatore Mínima", nivel: "Básico", tipo: "Sanación", req: "Medimago 1", efecto: "Una pequeña aura blanca envuelve al herido; tras unos turnos cura por completo una Herida." },
      { img: "rit_herbivicus", nombre: "Herbivicus", nivel: "Básico", tipo: "Utilidad", efecto: "Ritual de jardinería que hace crecer las plantas más sanas y fuertes. Encantar el alijo de ingredientes da Puntos de Pociones extra." },
      { img: "rit_exlibris", nombre: "Ex Libris", nivel: "Básico", tipo: "Utilidad", efecto: "Sobre una biblioteca o un archivo: revela todos sus tomos y su contenido. En la propia, convoca los libros a la mano." },
      { img: "rit_sanatore", nombre: "Sanatore", nivel: "Intermedio", tipo: "Sanación", req: "Sanatore Mínima", efecto: "Un aura blanca brillante que, al terminar, cura por completo dos Heridas." },
      { img: "rit_plantavitae", nombre: "Planta Vitae", nivel: "Intermedio", tipo: "Utilidad", efecto: "Hace germinar y crecer semillas a ritmo acelerado, listas para pociones y herbología." }
    ],
    objetos: [
      { img: "ob_grimorio", nombre: "Grimorio Silvano", nivel: "Avanzado", tipo: "Objeto inventado", efecto: "Todo lo que Hana sabe de plantas orientales y occidentales. Empezó como un proyecto de padre e hija y terminó siendo uno de sus mayores orgullos.", grimorio: true },
      { img: "ob_maletin", nombre: "Maletín del Pocionista Inquieto", nivel: "Avanzado", efecto: "Un pequeño laboratorio portátil con fuego, caldero e ingredientes, protegido del agua. Permite preparar cualquier poción en plena misión y duplica los Puntos de Pociones." },
      { img: "ob_cinturon", nombre: "Cinturón del Herbalista", nivel: "Avanzado", efecto: "Lleva branquialgas, díctamo, bezoar, moly y un trozo de madera de Wiggentree, cada uno con su efecto." },
      { img: "ob_jade", nombre: "Flor de Jade Lunar", nivel: "Especial", efecto: "Encerrada en ámbar. Absorbe influencias negativas sobre la mente: una vez por aventura anula un penalizador emocional de hasta −2." },
      { img: "ob_saco", nombre: "Saco de piel de Moke", nivel: "Intermedio", efecto: "Parece un saco y guarda lo que un baúl. Si alguien lo fuerza, Hana puede saber dónde está, a cualquier distancia." },
      { img: "ob_camilla", nombre: "Camilla plegable levitante", nivel: "Básico", efecto: "Traslada heridos o inconscientes. Mientras van en ella, los dolores menguan y los daños menores se curan poco a poco." },
      { img: "ob_libro", nombre: "Libro Infinito", nivel: "Básico", efecto: "Un tomo pequeño que guarda muchos libros en uno: toda su biblioteca, desde cualquier lugar." },
      { img: "ob_lechuza", nombre: "Lechuza mecánica", nivel: "Básico", efecto: "Autómata lleno de engranajes. Se le susurra un mensaje y lo lleva casi al instante, aunque haya barreras antiaparición." }
    ],
    grimorio: [
      { img: "pl_mugunghwa", nombre: "Mugunghwa", ko: "무궁화", sentido: "«la flor que no se acaba»", alias: "Rosa de Sharon. Flor nacional de Corea", lamina: "Lám. III. Rama en flor con capullo.", pag: 12,
        cita: [["하루만 피지만 매일 핀다.", "Cada flor dura un día, pero florece todos los días.", "M. Park"], ["엄마 꽃의 씨앗에서.", "La mía viene de una semilla de la flor de mamá.", "Hana"]],
        descripcion: "Arbusto de ramas finas y torcidas con flores rosa pálido de cinco pétalos y un centro carmesí, el dansim, «corazón fiel». Cada flor abre al amanecer y se cierra al atardecer, pero la planta florece sin parar del verano al otoño.",
        efectos: "Por sí sola no es mágica, pero sobrevive donde otras plantas mueren, y esa capacidad de aguantar y limpiar pasa a sus preparados. Con Audire Plantae habla poco, con voz suave y firme.",
        uso: "Poción de descontaminación mágica (receta de M. Park): a base de pétalos frescos, para exposición alta a magia negra.",
        notas: [["아우디레 플란테: 말했다! \"광합성 하느라 바쁘다.\"", "Audire Plantae: ¡habló! Dice que está ocupada haciendo fotosíntesis."], ["날 볼 때마다 엄마 생각한다고. 괜찮다고. 피하지 말라고.", "Dice que cada vez que la miro pienso en mamá. Que está bien. Que no lo evite."]] },
      { img: "pl_jade", hallada: { aventura: "Delegación Estudiantil", lugar: "Nimara, en el desierto de Namib", tema: "/t36239-evento-delegacion-estudiantil-ryker" }, nombre: "Flor de Jade Lunar", ko: "월옥화", sentido: "«flor de jade de la luna»", alias: "La flor que guarda secretos", lamina: "Lám. XVII. Flor abierta, capullo y cápsulas maduras.", pag: 89,
        cita: [["그림으로만 봤다. 언젠가 꼭.", "Solo la vi en grabados. Algún día, seguro.", "M. Park"], ["봤어요, 아빠. 살아 있었어요.", "La vi, papá. Estaba viva.", "Hana"]],
        descripcion: "Flor grande de pétalos ondulados, verde esmeralda en el centro y azulada en los bordes, que de noche parecen encendidos. Sus cápsulas se abren como farolillos y muestran semillas como perlas. Si alguien le susurra, se cierra.",
        efectos: "Calma la mente y la protege: el miedo, la angustia y la confusión se aflojan, como si la flor los absorbiera.",
        uso: "Preparado de Nimara (receta propia): pétalos y semillas molidas. Un líquido verde con reflejos dorados que devuelve los recuerdos borrados.",
        notas: [["라이커가 몰래 따 준 열매. 씨앗은 작은 병에.", "El fruto que se cortó a escondidas para mí. Las semillas, en un frasquito."], ["누군가 우리 기억을 지웠다. 이 꽃이 돌려줬다.", "Alguien nos borró la memoria. Esta flor nos la devolvió."]] },
      { img: "pl_lapsana", hallada: { aventura: "Los Hijos del Silencio", lugar: "isla de Staffa", tema: "/t36276-mision-los-hijos-del-silencio" }, nombre: "Lapsana Devoramagia", ko: "마법 먹는 풀", sentido: "«hierba que come magia»", alias: "Herba nullifera. Lengua del vacío", lamina: "Lám. XXIX. Ejemplar trepador en flor, Staffa.", pag: 103,
        cita: [["가까이 가면 텅 빈 느낌.", "De cerca se siente vacío.", "Hana"]],
        descripcion: "Trepadora parasitaria que parece una lapsana marchita, de hojas casi negras con vetas plateadas que palpitan cerca de la magia. Florece muy pocas veces, con flores violeta oscuro que huelen a ozono.",
        efectos: "Un sumidero de magia: todo lo mágico que tiene cerca se va vaciando sin que se note, y lo guarda en su savia.",
        uso: "Decocción de Lapsana Devoramagia, desarrollada por H. Park y E. Atkinson tras estudiar la flora de Staffa: disipa todos los efectos mágicos activos.",
        notas: [["스타파는 피로 갚았다. 꺾꽂이는 무사.", "Staffa me costó sangre. El esqueje llegó entero."], ["절대 정원에 심지 말 것.", "Jamás plantarla en un jardín."]] },
      { img: "pl_abismo", hallada: { aventura: "Vacaciones Familiares", lugar: "La Cuna del Fénix, Bermudas", tema: "/t36788-oficial-vacaciones-familiares-o-woojin" }, nombre: "Flor del Abismo", ko: "심연화", sentido: "«flor del abismo»", alias: "Flor de obsidiana", lamina: "Lám. XXXI. Ejemplar solitario, cueva costera.", pag: 112,
        cita: [["습기는 일정하게. 빛은 주지 마라.", "Humedad constante. No le des luz.", "M. Park"], ["알아요, 아빠. 상자 고마워요.", "Ya sé, papá. Gracias por la caja.", "Hana"]],
        descripcion: "Flor solitaria de pétalos negros como la obsidiana, terminados en garras, con venas de azul eléctrico que laten como un corazón. A su alrededor la luz se apaga: no brilla, se come la claridad.",
        efectos: "Traga la luz que la rodea y la guarda en sus venas. Tocarlas da un cosquilleo como de electricidad estática.",
        uso: "Velos de invisibilidad temporales, que envuelven a quien los toma en la misma penumbra de la flor.",
        notas: [["동굴은 우진이 등 위에서 찾았다.", "La cueva la encontré desde la espalda de Woojin."], ["새 품종. 내 이름으로.", "Una cepa nueva. Con mi nombre."]] },
      { img: "pl_hienas", hallada: { aventura: "Zumbido", lugar: "Hogsmeade", tema: "/t38001-ganchozumbido-o-woojin" }, nombre: "Árbol de las Hienas", ko: "웃음나무", sentido: "«árbol de la risa»", alias: "Aliotsi o risero", lamina: "Lám. XXIII. Ejemplar adulto en flor.", pag: 147,
        cita: [["꽃은 예쁘지만 믿지 마라.", "La flor es bonita, pero no te fíes de ella.", "M. Park"], ["알아요, 아빠.", "Ya lo sé, papá.", "Hana"]],
        descripcion: "Árbol de tronco nudoso y hojas tan verdes que a la luz de las velas parecen negras. Sus flores color crema huelen como el agua de un florero olvidado.",
        efectos: "Masticar la hoja provoca una risa histérica que no se puede detener, aunque no haga ninguna gracia.",
        uso: "Ingrediente principal del Preparado del árbol de las hienas: −4 a Coordinación, Oratoria y Seducción. Lo cura el Antídoto común; la melaza de glumbumble la calma.",
        notas: [["절대 맨손으로 만지지 말 것.", "Nunca tocarla con las manos desnudas."], ["2033년 11월. 호그스미드. 학생들한테 판다.", "Noviembre de 2033. Hogsmeade. Se lo venden a estudiantes."]] },
      { img: "pl_seta", hallada: { aventura: "Lacrimae Aurorae", lugar: "Bastión Woodcroft", tema: "/t38046-oficiallacrimae-aurorae-o-woojin" }, nombre: "Seta Faelumínica", ko: "진주버섯", sentido: "«seta perla»", alias: "Perla del anillo o seta de las hadas", lamina: "Lám. XXXI. Ejemplar entero, con sus raicillas, en el borde del anillo.", pag: 162,
        cita: [["손대기 전에 먼저 물어봐라.", "Antes de tocar, pregunta.", "M. Park"], ["물어봤어요, 아빠.", "Pregunté, papá.", "Hana"]],
        descripcion: "Seta nacarada que cambia de tono según desde dónde se la mire, con un destello como de perla bajo el sombrero. Crece solo en el borde de los círculos de hadas, y nunca hay más de una.",
        efectos: "Analiza las intenciones de quien se acerca: no se deja arrancar, se entrega o no se entrega. A la fuerza, deja la mano morada durante una semana.",
        uso: "No se usa en pociones. Hace de mediadora: en un ritual sobre plantas, ayuda a que la planta entienda lo que se le pide.",
        notas: [["감옥이 아니다. 약속이다.", "No es una jaula. Es un pacto."], ["울었다. 언제부터인지 모르겠다.", "Lloré. No sé desde cuándo."]] },
      { img: "pl_lagrima", hallada: { aventura: "Lacrimae Aurorae", lugar: "Bastión Woodcroft", tema: "/t38046-oficiallacrimae-aurorae-o-woojin" }, nombre: "Lágrima de Alba", ko: "새벽눈물", sentido: "«lágrima del alba»", alias: "×Lavandorosa lacrimae-aurorae Park, nom. prov.", lamina: "Lám. XXXII. Mata entera, con las lágrimas en la base de las brácteas.", pag: 163,
        cita: [["수액 하나, 물 셋.", "Una de savia, tres de agua.", "Hana"]],
        descripcion: "Cantueso sembrado como cebo por cazadores furtivos en el Bastión Woodcroft y mutado por la magia del lugar y el polen de rosa de las hadas. Florece en pleno invierno, con la salida del sol.",
        efectos: "Su savia dorada, diluida en tres partes de agua, neutraliza el veneno de los doxys. Al amanecer crea una tregua entre hadas y doxys.",
        uso: "No debe cultivarse fuera de reserva: su aroma altera a las criaturas cercanas.",
        notas: [["일곱. 날개가 부러져 있었다.", "Siete. Con las alas rotas."], ["고마워.", "Gracias."]] }
    ]
  }
};

/* Archivo médico de San Mungo: lo que le pasó a cada personaje.
   aventura = nombre exacto (fecha, lugar y link se toman de la aventura).
   lesion = ícono img/les_<lesion>.webp · zona = dónde va el marcador en el diagrama [x%, y%]
   marca = cruz | herida | estrella | maldicion · sello = alta | resucitada | observacion
   tratamiento = [[ícono tr_*, texto], …] */
const ARCHIVO = {
  hana: [
    { aventura: "Oscuridad en la Arboleda", lesion: "arbol", titulo: "Transformación vegetal parcial", zona: [30, 56], marca: "maldicion", heridas: 0,
      relato: "Un sueño la arrastró a la Arboleda de Feneas, envenenada por los Druidas Negros. Dueló con un licántropo y sobrevivió, cayó sobre una pila de huesos y la madera empezó a trepar por el cuerpo de todos. Casi termina convertida en árbol junto a Amanda y Herne.",
      tratamiento: [["cama", "Willas Mint detuvo el avance y despertó en la enfermería de Hogwarts, con sabor a madera y algún intento de fotosíntesis."]], sello: "alta" },
    { aventura: "Los Hijos del Silencio", lesion: "desparticion", titulo: "Despartición", zona: [50, 50], marca: "herida", heridas: 1,
      relato: "Para escapar de la gruta de Staffa, que se venía abajo, se apareció en un espacio restringido y se desparticionó.",
      tratamiento: [["varita", "Elizabeth corrió a atenderla y la salvó."]], sello: "alta" },
    { aventura: "Misterio en Thurso", lesion: "resurreccion", titulo: "Asfixia · paro", zona: [50, 35], marca: "estrella", heridas: 0, muerte: true,
      relato: "En el enfrentamiento con Velkan Razvan, traficante de libros prohibidos y cómplice de Chavdar, murió asfixiada.",
      tratamiento: [["varita", "Ryker la revivió con lo que había aprendido en San Mungo."], ["cama", "El ritual de su padre la llevó a San Mungo para que la cuidaran."]], sello: "resucitada" },
    { aventura: "Delegación Estudiantil", lesion: "memoria", titulo: "Pérdida de memoria", zona: [50, 17], marca: "maldicion", heridas: 0,
      relato: "En Nimara les robaron la memoria a ella y a Ryker y los envolvieron en una falsa rutina tan dulce que no sabían cuándo había empezado. Al volver, el dolor fue punzante, como una espina clavada en la memoria.",
      tratamiento: [["mortero", "Preparado de Nimara con Flor de Jade Lunar: les devolvió los recuerdos."]], sello: "alta" },
    { aventura: "Ratas en el Laberinto", lesion: "corte", titulo: "Cortes en la pierna izquierda", zona: [58, 80], marca: "herida", heridas: 1,
      relato: "Al atravesar el panel de vidrio del invernadero de Ashenhall, la mansión intentó retenerla: la pierna izquierda le quedó cubierta de cortes y sangrando.",
      tratamiento: [["venda", "Vendaje y primeros auxilios, que no alcanzaron."], ["pocion", "La Poción Vigorizante le estabilizó la herida."], ["varita", "El ritual Sanatore Mínima la curó por completo al cuarto turno."]], sello: "alta" }
  ],
  alain: [
    { aventura: "Instituto Sawyer: Nuevos comienzos", lesion: "mordida", titulo: "Dos heridas en la carrera de fallasus", zona: [62, 62], marca: "herida", heridas: 2,
      relato: "En plena carrera contra los fallasus, las criaturas de lomo nudoso del corral del Instituto, terminó con dos heridas.",
      tratamiento: [["venda", "Siguió compitiendo con −2 a todas sus tiradas hasta que se las estabilizaran."]], sello: "alta" },
    { aventura: "Partido de Prueba", lesion: "desmayo", titulo: "Golpe de bludger", zona: [64, 42], marca: "cruz", heridas: 0,
      relato: "Kaelen Baker, de Hufflepuff, le mandó una bludger con toda la fuerza. Dolió, pero la respuesta sería recordada: se la devolvió.",
      tratamiento: [], sello: "alta" }
  ],
  astrid: [
    { aventura: "Un alma nueva para el océano", lesion: "corte", titulo: "Dos heridas por hechizos de hielo", zona: [50, 50], marca: "herida", heridas: 2,
      relato: "Embarazada, en plena batalla contra los fomorianos, intentó un hechizo protector y no llegó a tiempo: los hechizos de hielo la alcanzaron.",
      tratamiento: [["venda", "Zia le conjuró vendas y le estabilizó las heridas, y Avrenim la ayudó con primeros auxilios."], ["cama", "Terminada la batalla, decidió ir a San Mungo para que la revisaran a ella y al bebé."]], sello: "alta" }
  ],
  david: [
    { aventura: "Rastros obscuros", lesion: "quemadura", titulo: "Quemaduras · dos heridas", zona: [38, 50], marca: "herida", heridas: 2,
      relato: "En el local clandestino de Knockturn lo alcanzó una lluvia de llamas antes de que el grupo levantara un muro de agua.",
      tratamiento: [["varita", "Derek le curó las heridas, de forma increíblemente eficaz."]], sello: "alta" },
    { aventura: "Rastros obscuros", lesion: "veneno", titulo: "Consumo de obscura", zona: [50, 22], marca: "maldicion", heridas: 0,
      relato: "Se bebió un vial de obscura, la droga que no deja rastro, antes de que Derek pudiera tomarla en su lugar. Le potenciaba cada hechizo, con efectos que nunca terminaron de revelarse.",
      tratamiento: [], sello: "observacion" }
  ]
};
