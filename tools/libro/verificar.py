"""Verifica los content-*.js generados: HTML bien cerrado, y texto idéntico al del PDF tema a tema."""
import re, sys, json, html, difflib, unicodedata
from html.parser import HTMLParser

SP, APP = sys.argv[1], sys.argv[2]
VOID = {'br', 'img', 'hr', 'input', 'meta', 'link', 'wbr', 'col'}


class Checker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.stack = []; self.errors = []; self.tags = {}
    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get('class')
        k = tag + ('.' + cls if cls else '')
        self.tags[k] = self.tags.get(k, 0) + 1
        if tag in VOID:
            return
        if tag in ('p', 'ul', 'ol', 'div', 'table', 'h3', 'h4', 'figure') and self.stack and self.stack[-1] == 'p':
            self.errors.append('<%s> dentro de <p> sin cerrar' % tag); self.stack.pop()
        self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.stack and self.stack[-1] == tag:
            self.stack.pop(); return
        self.errors.append('cierre </%s> inesperado (pila %s)' % (tag, self.stack[-3:]))
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                pass
    def close(self):
        super().close()
        for t in self.stack:
            self.errors.append('<%s> sin cerrar' % t)


def words(s):
    s = unicodedata.normalize('NFC', s)
    return re.findall(r'\w+', s.lower())


pdf_pages = json.load(open(SP + '/libro/paginas.json', encoding='utf-8'))
# texto del PDF por tema, a partir de las propias líneas (incluye pies de figura y remisiones)
model = json.load(open(SP + '/libro/modelo.json', encoding='utf-8'))
temas_pdf = {}
starts = [(t['pn'], t['num']) for t in model['temas']]
cur = None
for pn, p in enumerate(pdf_pages, 1):
    runs = [it for it in p['items'] if 'image' not in it and not it['art']]
    runs.sort(key=lambda r: (-round(r['y'], 1), r['x']))
    for r in runs:
        t = r['text']
        if r['size'] == 7.5 and tuple(r['color']) == (0.431, 0.431, 0.431) and t.strip().startswith('TEMA'):
            cur = re.search(r'(\d+\.\d+)', t).group(1); temas_pdf[cur] = []; continue
        if (r['size'] == 8.5 and tuple(r['color']) == (0.431, 0.431, 0.431)) or r['size'] in (23.0,) or (r['size'] == 11.0 and r['italic']):
            cur = None; continue
        if r['size'] == 8.0 and tuple(r['color']) == (0.431, 0.431, 0.431):
            cur = None; continue
        if cur:
            temas_pdf[cur].append(t)

total_err = 0
informe = []
src = ''
for f in ['content-a.js', 'content-b.js', 'content-c.js', 'content-d.js']:
    src += open(APP + '/' + f, encoding='utf-8').read() + '\n'
temas_app = []
for mt in re.finditer(r'\{ id:"([^"]+)", titulo:("(?:[^"\\]|\\.)*"), min:(\d+), html:`(.*?)` \}', src, re.S):
    body = mt.group(4).replace('\\`', '`').replace('\\${', '${').replace('\\\\', '\\')
    temas_app.append((mt.group(1), json.loads(mt.group(2)), int(mt.group(3)), body))
informe.append('temas en la app: %d' % len(temas_app))
sys.path.insert(0, SP + '/libro')
import os
_g = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_content.py'), encoding='utf-8').read()
_ids_src = 'IDS = ' + _g.split('IDS = ', 1)[1].split('\n}\n', 1)[0] + '\n}\n'
_ns = {}
exec(_ids_src, _ns)
IDS = _ns['IDS']
num_de = {v: k for k, v in IDS.items()}
for (tid, titulo, mins, body) in temas_app:
    num = num_de[tid]
    c = Checker(); c.feed(body); c.close()
    if c.errors:
        total_err += len(c.errors); informe.append('[%s %s] HTML: %s' % (num, tid, '; '.join(c.errors[:4])))
    plain = html.unescape(re.sub(r'<[^>]+>', ' ', body))
    a = words(titulo + ' ' + plain)
    b = words(' '.join(temas_pdf.get(num, [])))
    # el PDF incluye "min de lectura", "Figura" y "(página n)" de las remisiones; se descuentan
    b_txt = ' '.join(b)
    b_txt = re.sub(r'\b\d+ min de lectura\b', ' ', b_txt)
    b_txt = re.sub(r'\bpágina \d+\b', ' ', b_txt)
    b = b_txt.split()
    import collections
    ca = collections.Counter(a); cb = collections.Counter(w for w in b if not w.isdigit() or ca[w] > 0)
    falta = cb - ca; sobra = ca - cb
    sobra = collections.Counter({w: n for w, n in sobra.items() if not w.isdigit()})
    if falta or sobra:
        informe.append('[%s %s] RECUENTO faltan=%s sobran=%s' % (num, tid, dict(falta.most_common(12)), dict(sobra.most_common(12))))
        total_err += sum(falta.values()) + sum(sobra.values())
    continue
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    diffs = [(op, ' '.join(a[i1:i2]), ' '.join(b[j1:j2])) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != 'equal']
    if diffs:
        informe.append('[%s %s] %d diferencias de texto: %s' % (num, tid, len(diffs), ' | '.join('%s app=%r pdf=%r' % d for d in diffs[:5])))
        total_err += len(diffs)
tags = {}
c = Checker()
for _, _, _, body in temas_app:
    c.feed(body)
for k, v in c.tags.items():
    tags[k] = tags.get(k, 0) + v
informe.append('etiquetas: ' + ', '.join('%s=%d' % kv for kv in sorted(tags.items())))
open(SP + '/libro/verificacion.txt', 'w', encoding='utf-8').write('\n'.join(informe))
print('incidencias:', total_err, '| temas', len(temas_app))
