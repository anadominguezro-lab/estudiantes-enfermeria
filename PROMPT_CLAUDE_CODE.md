# Construye la app "Rotación AP" (PWA) a partir de los archivos de contenido de esta carpeta

Eres el desarrollador de una aplicación web progresiva (PWA) para estudiantes de enfermería que rotan por un centro de salud de Atención Primaria en Madrid. La tutora (Ana) ya ha escrito y validado todo el contenido clínico: está en los archivos `content-a.js`, `content-b.js`, `content-c.js`, `content-d.js` y `checklist.js`. **Tu trabajo es construir la app alrededor de ese contenido, no reescribirlo.**

Lee este documento entero antes de escribir código. Luego trabaja por fases, ejecuta las comprobaciones de cada fase y no pases a la siguiente hasta que la anterior funcione en un navegador real.

---

## 1. Qué es y para quién

- Público: estudiantes de enfermería de 20-21 años, en una rotación de 6 semanas, que consultan el material sobre todo **desde el móvil**, muchas veces en el pasillo del centro y **sin conexión fiable**.
- Autora: Ana Domínguez Rodríguez, enfermera de familia en Atención Primaria (SERMAS, Madrid). La tutora evalúa; la app no evalúa.
- **La app no debe mencionar ningún centro de salud concreto**: está pensada para servir en cualquier centro del SERMAS. Donde el contenido necesita un dato local (circuitos, carro de parada, codificación de citas), remite al protocolo del centro donde esté rotando la alumna.
- Objetivo: que el material resulte ameno, se lea bien en pantalla pequeña, funcione sin conexión y permita a la alumna saber qué se espera de ella y llevar la cuenta de lo que ya ha hecho.
- Se publica en **GitHub Pages** (la tutora ya sabe hacerlo). Debe poder instalarse en la pantalla de inicio de iPhone y Android y funcionar offline tras la primera carga.

## 2. Archivos que recibes (fuente de verdad, no modificar)

Cada archivo hace `window.BLOQUES = window.BLOQUES || []` y añade objetos con esta forma:

```js
{
  id: "extracciones",        // slug único
  n: 2,                      // número de bloque (content-a.js no lo trae: es el índice + 1 → bloques 1-4)
  tapon: "lila",             // nombre del color de tapón de tubo asociado
  color: "#7B5EA7",          // color del bloque (content-a.js trae "var(--t-lila)" en algunos; normalízalo a hex con la tabla de §4)
  titulo: "La sala de extracciones",
  sub: "Preanalítica, técnica, orden de tubos e incidencias.",
  semana: "Semanas 1-2",
  temas: [
    { id: "pre", titulo: "Fase preanalítica: donde se pierden las muestras", min: 6, html: `...` },
    ...
  ]
}
```

- `content-a.js` → bloques 1-4 (centro, extracciones, urgencias, domicilios).
- `content-b.js` → bloques 5, 6 y 9 (técnicas, pediatría, comunidad/cribados/comunicación).
- `content-c.js` → bloque 7 (crónicos).
- `content-d.js` → bloque 8 (heridas). **Ordena los bloques por `n`**, no por orden de carga.
- `checklist.js` → `window.CHECKLIST`: array de grupos `{ bloque, titulo, items:[{ id, texto, nivel }] }`, donde `nivel` es `"O"` (observar), `"A"` (hacer acompañada) o `"S"` (hacer con supervisión indirecta). Es el nivel esperado al final de la rotación.

El HTML de cada tema usa solo estas estructuras, que debes estilizar:
- `<h3>`, `<h4>`, `<p>`, `<ul>`, `<ol>`, `<strong>`, `<em>`, `<code>`, `<br>`
- `<div class="tbl-scroll"><table>…</table></div>` y también `<table>` suelto (envuélvelo tú en `.tbl-scroll` al renderizar).
- `<div class="callout alerta|truco|verifica|pregunta"><span class="lbl">Etiqueta</span> …contenido…</div>`. El contenido puede ser texto suelto, `<p>`, `<ul>`, `<ol>`.
- `<div class="draw-order">` con hijos `.d > .cap2 (style="--c:#hex") + .n + .t` (solo en el tema "orden" de extracciones): una fila horizontal de "tapones" con número y texto debajo.
- `<em class="term">` para términos destacados.

No toques los textos. Si detectas un error de HTML mal cerrado, corrígelo en el archivo de contenido con el cambio mínimo y anótalo en un `CHANGELOG.md`.

## 3. Estructura de la app

Navegación por hash (`#/inicio`, `#/guia`, `#/guia/:bloque`, `#/guia/:bloque/:tema`, `#/checklist`, `#/buscar`). Sin frameworks: HTML + CSS + JS vanilla, sin build step, para que la tutora pueda editar un archivo y subirlo. Nada de dependencias externas salvo Google Fonts (ver §4) — y la app debe funcionar aunque las fuentes no carguen.

**Barra inferior fija con 4 pestañas** (estilo app nativa): Inicio · Guía · Checklist · Buscar. Barra superior fija con título contextual, botón "atrás" cuando proceda y botón de imprimir en los temas y en la checklist.

### Inicio
- Cabecera con eyebrow "Apuntes para estudiantes de enfermería · Atención Primaria", título "Tu rotación en Atención Primaria" (o similar, sin cursilería) y una frase corta.
- **Elemento distintivo: "la gradilla"** — una fila horizontal de 9 tubos de extracción dibujados en CSS, uno por bloque, con el tapón del color del bloque. El tubo "se llena" en proporción a los temas leídos de ese bloque. Cada tubo enlaza a su bloque. Debajo, una nota en monoespaciada: "Cada bloque lleva el color de un tapón. Los tubos se llenan a medida que lees." Es el único adorno de la app: el resto es sobrio.
- Cronograma de 6 semanas (tabla compacta, ver §7).
- Tarjeta "Instalar en el móvil" con instrucciones para iPhone (Safari → Compartir → Añadir a pantalla de inicio) y Android (menú → Instalar app / Añadir a pantalla de inicio). Ocúltala si la app ya está en modo standalone (`display-mode: standalone`).
- Aviso al pie: "Material docente elaborado por tu tutora. No sustituye los protocolos vigentes de tu centro ni del SERMAS. Dosis, cifras y calendarios son referencias de estudio: confírmalos siempre con el documento oficial en vigor."

### Guía
- Lista de los 9 bloques como tarjetas con barra de color a la izquierda, número, título, subtítulo, semana y progreso "3 de 5 temas leídos".
- Dentro de un bloque: cabecera del bloque + lista de temas con minutos de lectura y un check si está leído.
- **Lector de tema**: kicker "Bloque 2 · Tema 2.4", título grande, tiempo de lectura, regla de color corta, contenido, y al final:
  - casilla "He leído este tema" (guarda en localStorage y llena el tubo),
  - paginación anterior / siguiente tema (y salto al siguiente bloque al terminar uno),
  - botón "Imprimir este tema".

### Checklist
- Cabecera explicativa breve: "Esta lista te dice qué se espera que hayas observado o hecho al terminar. Márcala tú misma para llevar la cuenta; la evaluación la hace tu tutora."
- Leyenda de niveles: O = observar · A = hacer acompañada · S = hacer con supervisión indirecta.
- Tarjeta de progreso global (n de N, barra) y luego un grupo por bloque con sus ítems como checkboxes; cada ítem muestra su nivel esperado como una pequeña etiqueta.
- Estado en localStorage (clave `rotacion-ap:checklist:v1`, guardar `{ itemId: timestampISO }`).
- Botón **"Exportar para firma (PDF)"**: abre la versión imprimible (ver §6) y llama a `window.print()`. Botón secundario "Reiniciar lista" con confirmación.

### Buscar
- Búsqueda en cliente sobre título de bloque, título de tema y texto plano del HTML (strip tags), sin distinguir mayúsculas ni tildes (normaliza NFD). Resultados con bloque › tema y un fragmento con la coincidencia resaltada. Índice construido al cargar; debe responder al escribir sin lag perceptible en móvil.

## 4. Diseño

Sobrio, contemporáneo, "de app", no de web corporativa. Evita el aspecto genérico de plantilla (nada de gradientes morados de hero, nada de tarjetas con sombras exageradas).

**Color.** Base clara y fría, tinta casi negra verdosa. Los acentos son los colores de tapón de tubo, uno por bloque:

| Bloque | tapon | hex |
|---|---|---|
| 1 Cómo funciona el centro | celeste | #2E7FC2 |
| 2 La sala de extracciones | lila | #7B5EA7 |
| 3 Urgencias en el centro | rojo | #C3443E |
| 4 Avisos domiciliarios | verde | #2C8A6B |
| 5 Técnicas de consulta | gris | #63737C |
| 6 Pediatría en Primaria | amarillo | #C48C12 |
| 7 Crónicos | negro | #33413C |
| 8 Heridas y curas | rosa | #B4527A |
| 9 Comunidad, cribados y comunicación | naranja | #C9702A |

Tokens sugeridos: `--paper:#EDF1EF; --surface:#FFFFFF; --ink:#131E1A; --ink-soft:#4C5C56; --ink-faint:#7C8B85; --line:#D6DFDB; --violet:#6C4FA1` (el violeta es el acento de interfaz: pestaña activa, checkbox marcado, botones primarios). Añade tema oscuro con `prefers-color-scheme: dark` manteniendo contraste AA.

**Tipografía.** Google Fonts con fallback de sistema y `font-display: swap`:
- Títulos: *Bricolage Grotesque* 600/800 (fallback: system-ui, sans-serif).
- Cuerpo: *Source Serif 4* 400/600 (fallback: Georgia, serif), 17px, interlineado 1.6. Un serif en el cuerpo se lee mejor en textos largos en móvil y distingue la app de una web genérica.
- Etiquetas, kickers, códigos: *IBM Plex Mono* 400/600 (fallback: ui-monospace).

**Avisos (`.callout`)** — en pantalla: fondo suave del color de la categoría y etiqueta en mono mayúsculas. En impresión (ver §6) no puede depender del color.
- `alerta` → rojo suave, marca ▲, etiqueta "ALERTA"
- `truco` → verde suave, marca ●, etiqueta "CONSEJO"
- `verifica` → ámbar suave, marca ?, etiqueta "COMPRUEBA EN EL CENTRO"
- `pregunta` → violeta suave, marca →, etiqueta "PARA PENSAR"
La etiqueta propia del contenido (`.lbl`) se muestra a continuación de la categoría, separada por " · ", salvo si repite la categoría.

**Listas numeradas** (`ol`): numerar con mono en el color del bloque, dentro de una pequeña caja con borde, estilo "pasos".

**Tablas**: cabecera en mayúsculas pequeñas, filas con línea fina, contenedor con scroll horizontal; el cuerpo de la página nunca hace scroll lateral.

**Accesibilidad**: contraste AA, foco visible, checkboxes reales (no divs), `aria-current` en la pestaña activa, `prefers-reduced-motion` respetado, tamaño de toque ≥44px.

## 5. Estado y almacenamiento

Todo en `localStorage`, con try/catch en cada lectura y escritura, y la app debe funcionar aunque el almacenamiento esté vacío o bloqueado:
- `rotacion-ap:leidos:v1` → `{ "bloqueId/temaId": timestampISO }`
- `rotacion-ap:checklist:v1` → `{ itemId: timestampISO }`
Nunca hay servidor: el progreso es privado y vive en el teléfono. Dilo en un texto pequeño en la checklist.

## 6. Impresión (importante: la tutora solo tiene impresora en blanco y negro)

Hoja de estilos `@media print`:
- Oculta barras, tubos, botones, paginación y casillas de "leído".
- Cuerpo en negro sobre blanco, 11-11,5 pt; títulos en la sans; márgenes 16 mm; `@page { size: A4; margin: 16mm }`.
- **Los avisos no se distinguen por color.** Cada tipo se distingue por borde y por su marca textual, exactamente así:
  - ALERTA ▲: borde izquierdo grueso (4-5 px) negro y fino en el resto.
  - CONSEJO ●: solo líneas arriba y abajo.
  - COMPRUEBA EN EL CENTRO ?: borde doble.
  - PARA PENSAR →: borde discontinuo.
  Sin fondos de color (o gris muy claro como máximo). Las tablas: cabecera con línea gruesa, filas con línea fina.
- Al imprimir un tema, la página lleva una cabecera "Guía de rotación en Atención Primaria · Bloque n · Tema n.m" y un pie "Material docente · No sustituye los protocolos vigentes". Evita cortar avisos y filas de tabla (`break-inside: avoid`).
- **Exportación de la checklist**: una vista de impresión específica con: título "Checklist de competencias · Rotación de Atención Primaria", líneas para "Alumna: ____", "Tutora: ____", "Centro de salud: ____", "Fechas de rotación: ____"; la leyenda de niveles; la lista completa por bloque con una casilla impresa ☐/☑ según el estado de la alumna, el nivel esperado y una columna vacía "Validado tutora"; y al final dos bloques de firma ("Firma de la alumna" / "Firma de la tutora") con fecha. Todo en blanco y negro.
- El botón "Exportar para firma (PDF)" simplemente abre esa vista y lanza `window.print()`; el usuario elige "Guardar como PDF" en el diálogo. Documenta esto en la interfaz con una línea.

## 7. Cronograma (para la portada)

| Semana | Foco | Hito |
|---|---|---|
| 1 | Cómo funciona el centro, confidencialidad, sala de extracciones en observación | Conoces circuitos, carro de parada, DEA y circuito de accidente biológico |
| 2 | Extracciones acompañada, urgencias, primer domicilio | Extraes con supervisión directa |
| 3 | Técnicas de consulta: TA, ECG, espirometría, vacunas | Realizas técnicas acompañada |
| 4 | Pediatría: niño sano, vacunación infantil, fiebre | Participas en la agenda de vacunación |
| 5 | Crónicos, curas, cribados, comunidad | Llevas parte de una consulta programada |
| 6 | Consolidación con supervisión indirecta | Revisión conjunta de la checklist y cierre |

## 8. PWA y offline

- `manifest.webmanifest`: `name: "Rotación AP · Guía de rotación en Atención Primaria"`, `short_name: "Rotación AP"`, `start_url: "./"`, `scope: "./"`, `display: "standalone"`, `background_color: "#EDF1EF"`, `theme_color: "#EDF1EF"`, `lang: "es"`, iconos 192 y 512 (normal y `maskable`). Genera los PNG con un script (Node o Python) a partir de un SVG sencillo: un tapón de tubo violeta sobre fondo claro. Guarda el script en el repo.
- `sw.js`: precache de todos los archivos de la app (HTML, CSS, JS, manifest, iconos) con nombre de caché versionado (`rotacion-ap-v1`), estrategia cache-first para lo propio, y **runtime cache** para `fonts.googleapis.com` y `fonts.gstatic.com` (stale-while-revalidate) para que las fuentes queden disponibles offline tras la primera visita. En `activate`, borra cachés antiguas. Registra el SW desde `index.html` con rutas relativas (la app vive en un subdirectorio de GitHub Pages).
- Todas las rutas relativas (`./app.css`, `./sw.js`…). Nada de rutas absolutas desde `/`.
- Meta `apple-mobile-web-app-capable`, `apple-touch-icon` y `viewport-fit=cover`; respeta `env(safe-area-inset-*)` en barras fijas.
- Muestra un pequeño aviso no intrusivo cuando haya una versión nueva del SW esperando ("Hay una versión nueva · Actualizar").

## 9. Entrega y publicación

- Estructura plana en la raíz del repo: `index.html`, `app.css`, `app.js`, `content-a.js`…`content-d.js`, `checklist.js`, `manifest.webmanifest`, `sw.js`, `icon-192.png`, `icon-512.png`, `icon-maskable-512.png`, `tools/make-icons.*`, `README.md`, `CHANGELOG.md`.
- `README.md` en español, para la tutora, con: cómo publicar en GitHub Pages (Settings → Pages → branch main, carpeta raíz), cómo cambiar un texto (editar el `content-*.js` correspondiente y subir el cambio), cómo forzar la actualización en los móviles (subir el número de versión de la caché en `sw.js`), y las instrucciones de instalación para iPhone y Android que puedan pegarse en un mensaje a las alumnas.
- Añade un `.nojekyll` vacío en la raíz para que GitHub Pages no procese nada.

## 10. Comprobaciones antes de dar por terminado

1. `npx serve .` (o Python `http.server`) y abrir en Chrome escritorio y en modo dispositivo móvil (390×844). Todas las rutas navegan sin recarga; el botón atrás del navegador funciona.
2. Lighthouse en móvil: PWA instalable, sin errores de consola, accesibilidad ≥ 95.
3. Desconectar la red tras la primera carga: la app sigue abriendo cualquier tema y la checklist.
4. Marcar temas y ítems, recargar: el estado persiste; los tubos de la portada reflejan el progreso.
5. Buscar "hemólisis", "Barthel", "monofilamento": aparecen resultados en el bloque correcto.
6. Vista previa de impresión de un tema y de la checklist en **escala de grises**: los cuatro tipos de aviso se distinguen entre sí; nada queda cortado por el borde; no hay barras ni botones impresos.
7. Los tres `h3` de un tema del bloque 7 y las tablas anchas del bloque 8 se ven completas en 390 px de ancho con scroll horizontal solo dentro de la tabla.
8. Revisa que ningún texto de contenido haya sido alterado: `git diff` sobre los `content-*.js` debe estar vacío salvo lo anotado en `CHANGELOG.md`.

Cuando termines, resume en pocas líneas qué has construido, qué comprobaciones has pasado y qué queda a criterio de la tutora (por ejemplo, el icono o los textos de la portada).
