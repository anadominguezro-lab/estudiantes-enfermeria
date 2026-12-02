"""Extrae del PDF las figuras (a img/fig-NN.jpg, sin recomprimir) y las portadillas (a TRABAJO/libro/img-raw/).

Uso:  python tools/libro/extraer_imagenes.py "imagenes libro/M-30074-2026.pdf" TRABAJO .
Requiere haber ejecutado antes pdfbook.py y book2model.py (usa TRABAJO/libro/modelo.json).
Las portadillas se reducen después a 960 px de ancho (ver LEEME.md).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdfbook

pdf_path, trabajo, app = sys.argv[1], sys.argv[2], sys.argv[3]
pdf = pdfbook.PDF(pdf_path)
model = json.load(open(os.path.join(trabajo, 'libro', 'modelo.json'), encoding='utf-8'))
os.makedirs(os.path.join(app, 'img'), exist_ok=True)
os.makedirs(os.path.join(trabajo, 'libro', 'img-raw'), exist_ok=True)
n = 0
for t in model['temas']:
    for c in t['content']:
        if c['type'] == 'figure':
            raw = pdf.streams[c['image']]
            assert raw[:2] == b'\xff\xd8', 'la figura %s no es JPEG' % c['num']
            open(os.path.join(app, 'img', 'fig-%02d.jpg' % c['num']), 'wb').write(raw); n += 1
for b in model['bloques']:
    raw = pdf.streams[b['imagen']]
    open(os.path.join(trabajo, 'libro', 'img-raw', 'bloque-%d.jpg' % b['n']), 'wb').write(raw)
print('%d figuras y %d portadillas extraídas' % (n, len(model['bloques'])))
