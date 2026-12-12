# Registro de cambios

## v4 — 2026-12-12 · Instrucciones de instalación

- Inicio: la tarjeta «Instalar en el móvil» (iPhone y Android) vuelve a verse siempre. Antes desaparecía al abrir la app ya instalada; ahora, en ese caso, aparece plegada como «Ya está instalada en este móvil · Cómo instalarla en otro», para poder enseñársela a una compañera.
- Pasos más detallados: en iPhone, dónde está *Compartir* si no se ve (botón ···) y el último toque en *Añadir*. En Android, la confirmación final.
- «Sobre esta app»: nueva sección «Instalar en el móvil» con los mismos pasos, justo después de «Cómo usar esta app».
- Caché `rotacion-ap-v5`.

## v3 — 2026-11-30 · Contenido del libro

### Contenido (`content-*.js`)
- Regenerado a partir del PDF definitivo del libro *La rotación en Atención Primaria. Guía práctica para estudiantes de enfermería* (Ana Domínguez Rodríguez, ISBN 978-84-09-95552-7, depósito legal M-30074-2026). Se comprobó tema a tema que el texto coincide palabra por palabra con el del PDF.
- Estructura del libro: 53 temas (antes 57).
  - Bloque 1: el tema 1.5 pasa a «Cómo se mide lo que hacemos».
  - Bloque 7: «DM» en lugar de «DM2» en los títulos, «EPOC · Espirometría e interpretación» y tema nuevo 7.14 «ERC · Detección y seguimiento».
  - Bloque 8: 7 temas. «Lesiones relacionadas con la dependencia» sustituye a «Úlceras por presión», «Evaluación y registro», y los seis temas de pie diabético se unen en «Pie diabético · Exploración del pie en la consulta».
  - Subtítulos de bloque y tiempos de lectura, los del libro.
- Se conservan los identificadores de los temas que continúan, así que el progreso guardado se mantiene. Temas nuevos: `erc` y `pie`. Desaparecen `pie-1` … `pie-6`.
- Las tres remisiones del libro a otros temas («… en el tema 5.2 (página 42)») son enlaces al tema, sin el número de página.
- Las etiquetas de los avisos, que el libro imprime en mayúsculas, se escriben en minúscula como en la app.
- Cada bloque lleva su bibliografía (`fuentes`), tomada de «Bibliografía y fuentes» del libro y repartida por áreas: el área de organización de los servicios y actividades preventivas va en los bloques 1 y 9.

### App
- 17 figuras del libro en los temas (carpeta `img/`), extraídas del PDF sin recomprimir. Al tocarlas se abren a pantalla completa con opción de ampliar.
- Portadillas: banda apaisada casi transparente, teñida del color del tapón, en la cabecera de cada bloque, y la misma ilustración muy tenue en las tarjetas de la Guía.
- «Fuentes de este bloque» desplegable al final de cada tema (se imprime abierto).
- Página nueva «Sobre esta app» (`#/acerca`): datos del libro, «Cómo usar esta app» (adaptado de «Cómo leer este libro»), nota sobre las fuentes y declaración de uso de IA. Textos editables en `libro.js`.
- Portada: línea «Basada en el libro…» y aviso al pie con el texto del libro, sin mención al SERMAS.
- Al imprimir, las figuras se cargan antes de abrir el diálogo.
- Caché del service worker: `rotacion-ap-v4`, con las imágenes y `libro.js`.

### Checklist (`checklist.js`)
- Ítems nuevos (nivel A): `k09` cribado renal con filtrado y cociente albúmina/creatinina; `k10` automedicación con antiinflamatorios en la enfermedad renal; `h12` mecanismo de una lesión relacionada con la dependencia; `m08` cribado de función, fragilidad y caídas en la persona mayor.
- Ítems actualizados al libro (mismo identificador): `c09` y `k07` («acuerdo de gestión» en lugar de «Contrato Programa»); `h05` y `h06` («lesión por presión» y «categoría» en lugar de «UPP» y «estadio»); `h11` (documentación mínima de la cura en lugar de las escalas PUSH/RESVECH, que el libro ya no incluye).
- Total: 92 ítems.

### Copia de seguridad
- La versión anterior de la app está en `respaldo-antes-del-libro/`. No hace falta subirla a GitHub.

## v2 — 2026-11-15

### App
- La app ya no menciona ningún centro de salud concreto, para que sirva en cualquier centro del SERMAS:
  - Portada: nuevo eyebrow "Apuntes para estudiantes de enfermería · Atención Primaria" y nuevo aviso al pie ("Material docente elaborado por tu tutora…").
  - Hoja de firma de la checklist: "Tutora" y "Centro de salud" pasan a ser líneas en blanco para rellenar a mano, igual que "Alumna" y "Fechas de rotación". El pie de la hoja ya no nombra el centro.
  - Título de la página, descripción y nombre del manifest: "Rotación AP · Guía de rotación en Atención Primaria".
- Caché del service worker subida a `rotacion-ap-v3` para que los móviles que ya tenían la app descarguen el contenido nuevo. Se salta la v2 porque llegó a publicarse en GitHub con los archivos anteriores, y algún móvil podría tenerlos guardados con ese nombre.
- Accesibilidad: las vistas Guía, Checklist y Buscar tienen ahora un título principal para lectores de pantalla (no se ve en pantalla).
- README: indica qué archivos hay que subir a GitHub y cuáles no forman parte de la app.

### Archivos de contenido (`content-*.js`, `checklist.js`)
- Nueva versión entregada por la tutora. Se validó el HTML de los 57 temas (etiquetas bien cerradas) y no hizo falta corregir nada.
- `content-b.js`, a petición de la tutora, se quita la referencia a un centro concreto en dos frases de pediatría:
  - Subtítulo del bloque 6: "Más de la mitad del cupo de este centro." pasa a "Una parte importante del cupo." (se mantiene la segunda frase, "Aquí no se atiende a adultos pequeños.").
  - Tema 6.3 (Vacunación infantil), primera frase: "En este centro, la vacunación infantil tiene agenda propia." pasa a "La vacunación infantil tiene agenda propia."
  - Por eso `content-b.js` ya no coincide con el del zip `rotacion-ap-claude-code.zip`; son las dos únicas líneas distintas.
- Los identificadores de bloques, temas e ítems de la checklist son los mismos que en v1, así que el progreso guardado en los móviles se conserva.

## v1 — 2026-09-16

### App
- Primera versión de la PWA "Rotación AP": inicio con gradilla de progreso, guía de 9 bloques, lector de temas, checklist de competencias con exportación para firma, búsqueda sin conexión, tema oscuro, impresión en blanco y negro y funcionamiento offline (service worker `rotacion-ap-v1`).

### Archivos de contenido (`content-*.js`, `checklist.js`)
- **Sin cambios.** Se validó el HTML de los 57 temas (etiquetas bien cerradas) y no hizo falta corregir nada. Los textos de la tutora se muestran tal cual.
- Nota: las 4 tablas de los bloques 1-4 que venían sin `<div class="tbl-scroll">` se envuelven al renderizar (no se han editado en el archivo).
