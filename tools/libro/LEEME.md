# Volcado del libro a la app

Scripts usados el 30 de noviembre de 2026 para generar `content-*.js` y `libro.js` a partir del PDF del libro (`imagenes libro/M-30074-2026.pdf`). No hacen falta para que la app funcione. Solo sirven para repetir el volcado si el libro cambia.

Solo necesitan Python 3, sin librerías. Se ejecutan en este orden, con una carpeta de trabajo (`TRABAJO`) que contenga una subcarpeta `libro/`:

```bash
python tools/libro/pdfbook.py "imagenes libro/M-30074-2026.pdf" TRABAJO/libro/paginas.json
python tools/libro/book2model.py TRABAJO
python tools/libro/gen_content.py TRABAJO .
python tools/libro/gen_libro.py TRABAJO .
python tools/libro/verificar.py TRABAJO .
```

1. `pdfbook.py` lee cada página del PDF: texto con posición, fuente y color, imágenes y líneas.
2. `book2model.py` reconstruye bloques, temas, títulos, párrafos, listas, tablas, avisos y figuras.
3. `gen_content.py` escribe `content-a.js` … `content-d.js`. Ahí están la tabla de identificadores de tema, que no se debe cambiar, y las etiquetas de los avisos. Lee las etiquetas antiguas de `respaldo-antes-del-libro/`.
4. `gen_libro.py` escribe `libro.js`.
5. `verificar.py` comprueba que el HTML está bien cerrado y que el texto de cada tema coincide con el del PDF. El informe queda en `TRABAJO/libro/verificacion.txt`. Las únicas diferencias esperadas son los números de las listas numeradas («1», «2»…), que la app pone sola.

Las imágenes se sacan con `extraer_imagenes.py`, después de `book2model.py`:

```bash
python tools/libro/extraer_imagenes.py "imagenes libro/M-30074-2026.pdf" TRABAJO .
```

Las figuras quedan tal cual, sin recomprimir, en `img/fig-NN.jpg`. Las portadillas quedan en `TRABAJO/libro/img-raw/` y se reducen a 960 px de ancho (calidad JPEG 76) con PowerShell y `System.Drawing` antes de copiarlas a `img/bloque-N.jpg`.

Si el libro cambia de maquetación, revisa la clasificación de estilos de `book2model.py`: tamaños de letra, colores y sangrías.
