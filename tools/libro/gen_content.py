"""Genera content-a..d.js y libro.js de la app a partir de modelo.json (libro M-30074-2026)."""
import json, re, sys, html, struct

SP, APP = sys.argv[1], sys.argv[2]
m = json.load(open(SP + '/libro/modelo.json', encoding='utf-8'))

BLOQUES = {  # n: (id, tapon, color, archivo)
    1: ('centro', 'celeste', '#2E7FC2', 'a'), 2: ('extracciones', 'lila', '#7B5EA7', 'a'),
    3: ('urgencias', 'rojo', '#C3443E', 'a'), 4: ('domicilios', 'verde', '#2C8A6B', 'a'),
    5: ('tecnicas', 'gris', '#63737C', 'b'), 6: ('pediatria', 'amarillo', '#C48C12', 'b'),
    7: ('cronicos', 'negro', '#33413C', 'c'), 8: ('heridas', 'rosa', '#B4527A', 'd'),
    9: ('comunidad', 'naranja', '#C9702A', 'b'),
}
# Identificadores de tema: se conservan los de la app para no perder el progreso guardado.
IDS = {
    '1.1': 'equipo', '1.2': 'actos', '1.3': 'registro', '1.4': 'confi', '1.5': 'contrato',
    '2.1': 'pre', '2.2': 'tecnica', '2.3': 'orden', '2.4': 'errores', '2.5': 'incidencias',
    '3.1': 'como', '3.2': 'carro', '3.3': 'svb', '3.4': 'situaciones',
    '4.1': 'quien', '4.2': 'prep', '4.3': 'valoracion', '4.4': 'seguridad-dom',
    '5.1': 'ta', '5.2': 'ecg', '5.3': 'espiro', '5.4': 'glucemia', '5.5': 'vacunas', '5.6': 'menores',
    '6.1': 'nino-sano', '6.2': 'somatometria', '6.3': 'vac-infantil', '6.4': 'fiebre', '6.5': 'lactancia',
    '7.1': 'hta-1', '7.2': 'hta-2', '7.3': 'hta-3', '7.4': 'hta-4', '7.5': 'dm2-1', '7.6': 'dm2-2', '7.7': 'dm2-3',
    '7.8': 'dm2-4', '7.9': 'epoc-1', '7.10': 'epoc-2', '7.11': 'epoc-3', '7.12': 'epoc-4', '7.13': 'epoc-5', '7.14': 'erc',
    '8.1': 'her-1', '8.2': 'her-2', '8.3': 'her-3', '8.4': 'her-4', '8.5': 'her-5', '8.6': 'her-6', '8.7': 'pie',
    '9.1': 'comunitaria', '9.2': 'cribados', '9.3': 'comunicacion',
}
# Etiquetas de aviso: el libro las imprime en mayúsculas; se recupera la forma de la app o se fija aquí.
src_app = ''.join(open(SP + '/libro/../../' if False else APP + '/respaldo-antes-del-libro/' + f, encoding='utf-8').read()
                  for f in ['content-a.js', 'content-b.js', 'content-c.js', 'content-d.js'])
LBL = {l.upper(): l for l in re.findall(r'<span class="lbl">([^<]+)</span>', src_app)}
LBL.update({
    'PREGUNTA EN TU CENTRO': 'Pregunta en tu centro', 'CAPTACIÓN OPORTUNISTA': 'Captación oportunista',
    'PREGÚNTALO EN LA PRIMERA VISITA': 'Pregúntalo en la primera visita', 'INDICADOR DE CALIDAD': 'Indicador de calidad',
    'CIFRAS DE CONTROL': 'Cifras de control', 'ALERTA': 'Alerta', 'CONSEJO': 'Consejo',
    'EL ANTIINFLAMATORIO': 'El antiinflamatorio', 'CIFRAS Y PERIODICIDAD': 'Cifras y periodicidad',
    'EL ABCD DE LA CURA': 'El ABCD de la cura', 'CLAVE CLÍNICA — RECIDIVA': 'Clave clínica — recidiva',
    'ANTES DEL APÓSITO, EL MECANISMO': 'Antes del apósito, el mecanismo',
    'SEÑALES DE ALARMA — DERIVACIÓN URGENTE': 'Señales de alarma — derivación urgente',
    'FIABILIDAD DE LA PALPACIÓN': 'Fiabilidad de la palpación', 'PARA PREGUNTAR EN EL CENTRO': 'Para preguntar en el centro',
    'QUÉ TABLA Y QUÉ UMBRALES': 'Qué tabla y qué umbrales',
})
# Bibliografía del libro (por áreas) -> bloques de la app
AREA_BLOQUES = {
    'Organización de los servicios y actividades preventivas': [1, 9],
    'Seguridad del paciente': [1],
    'Extracción de muestras': [2],
    'Urgencias y soporte vital': [3],
    'Atención domiciliaria y valoración': [4],
    'Técnicas de consulta': [5],
    'Procesos crónicos': [7],
    'Heridas crónicas y pie diabético': [8],
    'Pediatría': [6],
    'Comunidad, cribados y comunicación': [9],
}
tema_por_num = {t['num']: t for t in m['temas']}
problemas = []


def jpeg_size(path):
    d = open(path, 'rb').read()
    i = 2
    while i < len(d):
        if d[i] != 0xFF:
            i += 1; continue
        mk = d[i + 1]
        if mk in (0xC0, 0xC1, 0xC2, 0xC3):
            h, w = struct.unpack('>HH', d[i + 5:i + 9]); return w, h
        L = struct.unpack('>H', d[i + 2:i + 4])[0]; i += 2 + L
    return None


def attr(s):
    return html.escape(re.sub(r'<[^>]+>', '', s), quote=True)


def render(el, num):
    t = el['type']
    if t in ('h3', 'h4'):
        return '<%s>%s</%s>' % (t, el['html'], t)
    if t == 'p':
        return '<p>%s</p>' % el['html']
    if t in ('ul', 'ol'):
        return '<%s>\n%s\n</%s>' % (t, '\n'.join('<li>%s</li>' % x for x in el['items']), t)
    if t == 'table':
        rows = []
        for r in el['rows']:
            tag = 'th' if r['header'] else 'td'
            rows.append('<tr>' + ''.join('<%s>%s</%s>' % (tag, c, tag) for c in r['cells']) + '</tr>')
        return '<div class="tbl-scroll"><table>\n%s\n</table></div>' % '\n'.join(rows)
    if t == 'callout':
        label = LBL.get(el['label'])
        if label is None:
            problemas.append('etiqueta sin forma conocida: ' + el['label']); label = el['label'].capitalize()
        body = el['body']
        if len(body) == 1 and body[0]['t'] == 'p':
            inner = body[0]['html']
        else:
            parts = []; lis = []
            for b in body:
                if b['t'] == 'li':
                    lis.append('<li>%s</li>' % b['html']); continue
                if lis:
                    parts.append('<ul>%s</ul>' % ''.join(lis)); lis = []
                parts.append('<p>%s</p>' % b['html'])
            if lis:
                parts.append('<ul>%s</ul>' % ''.join(lis))
            inner = ''.join(parts)
        return '<div class="callout %s"><span class="lbl">%s</span> %s</div>' % (el['callout'], html.escape(label, quote=False), inner)
    if t == 'figure':
        fn = 'img/fig-%02d.jpg' % el['num']
        w, h = jpeg_size(APP + '/' + fn)
        cap = html.escape(el['caption'], quote=False)
        return ('<figure class="fig"><img src="./%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async">'
                '<figcaption><strong>Figura %d.</strong> %s</figcaption></figure>') % (fn, attr(el['caption']), w, h, el['num'], cap)
    if t == 'xref':
        txt = el['text']
        mt = re.search(r'en el tema (\d+)\.(\d+)', txt)
        txt = re.sub(r'\s*\(página \d+\)', '', txt).rstrip('.')
        if mt and ('%s.%s' % mt.groups()) in IDS:
            n = '%s.%s' % mt.groups(); bid = BLOQUES[int(mt.group(1))][0]
            return '<p class="ver">→ <a href="#/guia/%s/%s">%s</a>.</p>' % (bid, IDS[n], html.escape(txt, quote=False))
        problemas.append('remisión sin tema: ' + el['text'])
        return '<p class="ver">→ %s.</p>' % html.escape(txt, quote=False)
    problemas.append('elemento desconocido en %s: %s' % (num, t))
    return ''


def tpl(s):
    return s.replace('\\', '\\\\').replace('`', '\\`').replace('${', '\\${')


def js_str(s):
    return json.dumps(s, ensure_ascii=False)


# ---------- fuentes por bloque
bib = next(a for a in m['anexo'] if a['kicker'].startswith('PARA SEGUIR'))
fuentes_intro = ''
areas = []
for c in bib['content']:
    if c['type'] == 'h3':
        areas.append({'area': re.sub(r'<[^>]+>', '', c['html']), 'refs': []})
    elif c['type'] == 'p':
        if areas:
            areas[-1]['refs'].append(c['html'])
        else:
            fuentes_intro = c['html']
fuentes_bloque = {n: [] for n in BLOQUES}
for a in areas:
    if a['area'] not in AREA_BLOQUES:
        problemas.append('área de bibliografía sin bloque: ' + a['area']); continue
    for n in AREA_BLOQUES[a['area']]:
        fuentes_bloque[n].append(a)

# ---------- contenido por archivo
archivos = {'a': [], 'b': [], 'c': [], 'd': []}
for b in sorted(m['bloques'], key=lambda x: x['n']):
    n = b['n']; bid, tapon, color, f = BLOQUES[n]
    semana = b['meta'].split('·')[0].strip()
    temas = [t for t in m['temas'] if t['bloque'] == n]
    out = []
    out.append('window.BLOQUES.push({')
    out.append('  id: %s,' % js_str(bid))
    out.append('  n: %d,' % n)
    out.append('  tapon: %s,' % js_str(tapon))
    out.append('  color: %s,' % js_str(color))
    out.append('  titulo: %s,' % js_str(b['titulo']))
    out.append('  sub: %s,' % js_str(b['sub']))
    out.append('  semana: %s,' % js_str(semana))
    out.append('  imagen: %s,' % js_str('./img/bloque-%d.jpg' % n))
    out.append('  fuentes: [')
    for a in fuentes_bloque[n]:
        out.append('    { area: %s, refs: [' % js_str(a['area']))
        for r in a['refs']:
            out.append('      %s,' % js_str(r))
        out.append('    ] },')
    out.append('  ],')
    out.append('  temas: [')
    for t in temas:
        if t['num'] not in IDS:
            problemas.append('tema sin id: ' + t['num']); continue
        body = '\n'.join(x for x in (render(el, t['num']) for el in t['content']) if x)
        out.append('')
        out.append('  { id:%s, titulo:%s, min:%d, html:`' % (js_str(IDS[t['num']]), js_str(t['titulo']), t['min'] or 5))
        out.append(tpl(body))
        out.append('` },')
    out.append('  ]')
    out.append('});')
    archivos[f].append((n, '\n'.join(out)))

CABECERA = ('// Contenido de la guía. Fuente: «La rotación en Atención Primaria. Guía práctica para estudiantes\n'
            '// de enfermería», de Ana Domínguez Rodríguez (ISBN 978-84-09-95552-7).\n'
            '// Cada tema es HTML dentro de comillas invertidas. Para cambiar un texto, edítalo aquí y sube la\n'
            '// versión de la caché en sw.js. No cambies los id de bloques ni de temas: el progreso depende de ellos.\n')
for f, bloques in archivos.items():
    txt = CABECERA + 'window.BLOQUES = window.BLOQUES || [];\n\n' + '\n\n'.join(b for _, b in bloques) + '\n'
    open(APP + '/content-%s.js' % f, 'w', encoding='utf-8', newline='\n').write(txt)

# ---------- libro.js (datos del libro, declaración de IA, cómo usar la app)
ia = next(a for a in m['anexo'] if a['kicker'].startswith('NOTA'))
ia_html = '\n'.join(render(c, 'ia') for c in ia['content'] if c['type'] in ('p', 'h3'))
ia_html = ia_html.replace('<h3>', '<h4>').replace('</h3>', '</h4>')
open(SP + '/libro/ia.html', 'w', encoding='utf-8').write(ia_html)
open(SP + '/libro/fuentes_intro.html', 'w', encoding='utf-8').write(fuentes_intro)
print('problemas:', len(problemas))
for p in problemas:
    print('  -', p)
