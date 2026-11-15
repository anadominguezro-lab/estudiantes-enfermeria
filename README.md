# Rotación AP · Guía de rotación en Atención Primaria

Aplicación web (PWA) con los apuntes de la rotación de Atención Primaria para estudiantes de enfermería. Está pensada para servir en cualquier centro de salud del SERMAS: no nombra ningún centro concreto y, donde hace falta un dato local, remite al protocolo del centro donde rota la alumna.

Funciona en el móvil sin conexión, se instala en la pantalla de inicio y no necesita servidor: todo el progreso se guarda en el propio teléfono.

Este README está pensado para la tutora, que mantiene el contenido y publica la app.

## Qué hay en la carpeta

| Archivo | Para qué sirve |
|---|---|
| `index.html`, `app.css`, `app.js` | La app (estructura, estilos y lógica). No hace falta tocarlos para cambiar textos. |
| `content-a.js` … `content-d.js` | **El contenido de la guía.** Cada archivo trae uno o varios bloques con sus temas. |
| `checklist.js` | **La checklist de competencias** con el nivel esperado (O / A / S). |
| `sw.js` | El "service worker": hace que la app funcione sin conexión. Aquí se cambia el número de versión para forzar actualizaciones. |
| `manifest.webmanifest`, `icon-*.png` | Nombre, colores e iconos con los que se instala en el móvil. |
| `tools/make-icons.py`, `tools/icon.svg` | Script y dibujo para regenerar los iconos (opcional). |
| `.nojekyll` | Archivo vacío que evita que GitHub procese la carpeta. No borrar. |
| `README.md`, `CHANGELOG.md` | Este documento y el registro de cambios. |

**No hace falta subir** el resto de lo que haya en la carpeta: `PROMPT_CLAUDE_CODE.md`, el `.zip`, la carpeta `imagenes libro`, `desktop.ini` (lo crea Windows) ni la carpeta `.claude`. La app no los usa.

## Publicar en GitHub Pages

1. Crea un repositorio en GitHub (por ejemplo `rotacion-ap`) y sube a la raíz, en la rama `main`, los archivos de la tabla anterior (incluida la carpeta `tools`).
2. En el repositorio: **Settings → Pages**.
3. En *Build and deployment*, elige **Source: Deploy from a branch**, rama **main**, carpeta **/ (root)**. Guarda.
4. En uno o dos minutos la app estará en `https://TU-USUARIO.github.io/rotacion-ap/`. Esa es la dirección que se envía a las alumnas.

Todas las rutas de la app son relativas, así que funciona igual en un subdirectorio de GitHub Pages que en la raíz de un dominio.

## Cambiar un texto de la guía

1. Localiza el bloque: `content-a.js` (bloques 1-4), `content-b.js` (5, 6 y 9), `content-c.js` (7) y `content-d.js` (8). La checklist está en `checklist.js`.
2. Edita el texto dentro del tema correspondiente (está entre las comillas invertidas `` ` `` de `html:`). Puedes usar `<p>`, `<h3>`, `<h4>`, `<ul>`, `<ol>`, `<strong>`, `<em>`, tablas y los avisos:
   - `<div class="callout alerta">…</div>` → ALERTA
   - `<div class="callout truco">…</div>` → CONSEJO
   - `<div class="callout verifica">…</div>` → COMPRUEBA EN EL CENTRO
   - `<div class="callout pregunta">…</div>` → PARA PENSAR
   Dentro del aviso, `<span class="lbl">Texto</span>` es la etiqueta corta que se ve junto a la categoría.
3. Sube el archivo cambiado al repositorio (en GitHub: abre el archivo → icono del lápiz → *Commit changes*).
4. **Importante:** para que los móviles que ya tienen la app descarguen el cambio, sube también la versión de la caché (siguiente apartado).

Consejo: no cambies el `id` de un tema ni de un ítem de la checklist que ya esté publicado. El progreso de cada alumna se guarda con esos identificadores; si cambian, lo marcado en ese tema o ítem desaparece. Si añades un tema nuevo, dale un `id` que no exista ya en ese bloque.

## Forzar la actualización en los móviles

La app guarda una copia completa en el teléfono para funcionar sin conexión. Para que las alumnas reciban una versión nueva:

1. Abre `sw.js`.
2. Cambia el número de la línea `var VERSION = 'rotacion-ap-v3';` por el siguiente (`'rotacion-ap-v4'`, después `v5`, y así sucesivamente).
3. Sube el archivo.

La próxima vez que abran la app con conexión verán un aviso "Hay una versión nueva · Actualizar". Al pulsarlo se recarga con el contenido nuevo. Si no lo pulsan, se actualizará sola la siguiente vez que cierren del todo la app y la vuelvan a abrir.

## Instrucciones de instalación para las alumnas

Texto listo para copiar en un mensaje:

> **Apuntes de la rotación (app)**
> Enlace: https://TU-USUARIO.github.io/rotacion-ap/
>
> Para tenerla como app en el móvil y que funcione sin conexión:
>
> **iPhone:** ábrela en Safari → toca el botón *Compartir* (el cuadrado con la flecha) → *Añadir a pantalla de inicio* → *Añadir*.
>
> **Android:** ábrela en Chrome → menú ⋮ (arriba a la derecha) → *Instalar app* o *Añadir a pantalla de inicio*.
>
> Ábrela una vez con conexión para que se descargue entera. Después funciona sin datos. Lo que marques (temas leídos y checklist) se guarda solo en tu teléfono.

## Exportar la checklist para la firma

En la pestaña *Checklist*, el botón **Exportar para firma (PDF)** abre una hoja imprimible en blanco y negro. Lleva líneas en blanco para alumna, tutora, centro de salud y fechas de rotación, que se rellenan a mano. Debajo va la lista completa con lo que la alumna ha marcado, el nivel esperado, una columna vacía "Validado tutora" y los espacios de firma. Se abre el diálogo de impresión del móvil u ordenador: ahí se elige **Guardar como PDF** o se imprime directamente.

## Probar la app en el ordenador

No hace falta instalar nada especial. Desde esta carpeta, con Python instalado:

```bash
python -m http.server 8765
```

y abre `http://localhost:8765/` en el navegador. (Con Node: `npx serve .`.) La app no funciona abriendo `index.html` directamente con doble clic, porque el modo sin conexión necesita un servidor.

## Regenerar los iconos (opcional)

Si quieres otro icono, edita `tools/icon.svg` como referencia y ajusta las formas en `tools/make-icons.py`, o simplemente sustituye `icon-192.png`, `icon-512.png` e `icon-maskable-512.png` por tus propias imágenes (cuadradas, sin transparencia). Para regenerar los actuales:

```bash
python tools/make-icons.py
```
