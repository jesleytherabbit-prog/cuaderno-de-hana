# Cuaderno de Hana

Un sitio con forma de videojuego pixel art sobre Hana como jugadora y como máster en Avada Kedavra.

| Archivo | Qué tiene |
|---|---|
| `index.html` | Pantalla de título y menú |
| `yo.html` | Ficha de jugadora, huerta de turnos, habilidades y medallas |
| `jugadora.html` | Selección de personaje y registro de misiones |
| `archivo.html` | Archivo médico de San Mungo: expediente de cada personaje con diagrama del cuerpo, lesiones y tratamientos. Los datos están en `ARCHIVO`, dentro de `js/datos.js` |
| `casa-camberley/` | La casa de los Park: plano que se despliega y maquetas de cada habitación. Todos los textos están en `casa-camberley/datos.js`. En `blender/` están los scripts de las maquetas |
| `mapa.html` | Mapa que se agranda al tocar cada zona, con un pin por aventura. Los lugares se editan en `MAPA`, dentro de `js/datos.js` |
| `ficha.html` | Ficha de Hana: estantería de pociones, rituales, inventario y el Grimorio Silvano para hojear. Los datos están en `FICHA`, dentro de `js/datos.js` |
| `master.html` | Tablero de aventuras como máster |
| `js/datos.js` | **Todos los textos y números.** Es lo único que hay que editar |
| `js/juego.js` | Arma las páginas a partir de los datos |
| `css/juego.css` | Colores, tipografías y marcos |
| `img/` | Los dibujos ya recortados |
| `fuentes/` | Jersey 15 y VT323, con licencia libre (OFL) |

## Sumar una aventura

En `js/datos.js`, copiar un bloque de `aventuras` y cambiar los datos. Los porcentajes y las plantas se calculan solos. Las aventuras con estado `"En curso"` se muestran, pero no suman en los porcentajes.

El "8 faltas en 189 turnos" de `COMO_JUEGO` está escrito a mano: revisarlo al sumar una.

## Publicar en GitHub Pages

1. Subir todos los archivos al repositorio, respetando las carpetas.
2. En GitHub, ir a **Settings → Pages**, elegir **Deploy from a branch**, rama `main` y guardar.
3. En unos minutos queda en `https://USUARIO.github.io/REPOSITORIO/`. Si los archivos van dentro de una carpeta, se agrega su nombre al final.
