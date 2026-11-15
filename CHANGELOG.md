# Registro de cambios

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
