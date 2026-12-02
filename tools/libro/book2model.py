"""Convierte paginas.json (salida de pdfbook.py) en un modelo estructurado del libro."""
import json, re, sys, html

SP = sys.argv[1]
pages = json.load(open(SP + '/libro/paginas.json', encoding='utf-8'))
GRAY_LABEL = (0.227, 0.227, 0.227)
GRAY_KICK = (0.431, 0.431, 0.431)
GRAY_MIN = (0.604, 0.604, 0.604)
SYMBOLS = {'▲': 'alerta', '●': 'truco', '?': 'verifica', '→': 'pregunta'}
PORTADILLAS = {8, 18, 26, 34, 40, 52, 64, 102, 122}
report = []


def col(it):
    return tuple(it['color'])


def lm_of(pn):
    return 42.65 if pn % 2 else 56.8


def build_lines(pn, p):
    lm = lm_of(pn)
    runs = [it for it in p['items'] if 'image' not in it and not it['art']]
    runs.sort(key=lambda r: (-r['y'], r['x']))
    lines = []
    for r in runs:
        placed = False
        for L in lines:
            if abs(L['y'] - r['y']) < 2.5 and abs(L['size'] - r['size']) < 3:
                L['runs'].append(r); placed = True; break
        if not placed:
            lines.append({'y': r['y'], 'size': r['size'], 'runs': [r]})
    for L in lines:
        L['runs'].sort(key=lambda r: r['x'])
        rs = [r for r in L['runs']]
        txt = ''.join(r['text'] for r in rs)
        L['text'] = txt
        L['cont'] = txt.endswith(' ') or txt.endswith(' ') or txt.endswith('-') or txt.endswith('—')
        first = next((r for r in rs if r['text'].strip()), rs[0])
        L['first'] = first
        L['dx'] = round(first['x'] - lm, 1)
        L['pn'] = pn
        L['top'] = L['y'] + L['size']
    imgs = []
    for it in p['items']:
        if 'image' in it:
            imgs.append({'pn': pn, 'image': it['image'], 'top': it['y'] + it['h'], 'y': it['y'], 'w': it['w'], 'h': it['h'], 'kind': 'image'})
    seq = lines + imgs
    seq.sort(key=lambda e: -e['top'])
    return seq


def classify(L):
    if L.get('kind') == 'image':
        return 'image'
    f = L['first']; s = L['size']; t = L['text'].strip(); dx = L['dx']
    c = col(f)
    if f['tag'] == 'Heading 1':
        return 'h1'
    if f['tag'] == 'Heading 2':
        return 'h2'
    if s == 8.5 and f['bold'] and f['sans'] and c == GRAY_KICK and t.startswith('BLOQUE'):
        return 'bloque'
    if s == 23.0:
        return 'bloque_titulo'
    if s == 11.0 and f['italic'] and f['sans']:
        return 'bloque_sub'
    if s == 8.5 and f['sans'] and c == GRAY_KICK and '·' in t:
        return 'bloque_meta'
    if s == 7.5 and f['sans'] and c == GRAY_KICK and t.startswith('TEMA'):
        return 'kicker'
    if s == 8.0 and c == GRAY_MIN and 'min de lectura' in t:
        return 'min'
    if s == 8.0 and c == GRAY_MIN and t.startswith('→'):
        return 'xref'
    if s == 8.0 and f['sans'] and f['bold'] and c == GRAY_KICK:
        return 'annex_kicker'
    if s == 11.5 and f['bold'] and f['sans']:
        return 'h3'
    if s == 10.0 and f['bold'] and f['sans'] and c == GRAY_LABEL:
        return 'h4'
    if s == 7.5 and f['bold'] and f['sans'] and t[:1] in SYMBOLS:
        return 'callout_label'
    if s == 9.5:
        return 'callout_text'
    if s == 8.5:
        return 'table'
    if s == 8.0:
        return 'caption'
    if s == 10.0 and c == GRAY_LABEL and 2 <= dx <= 7 and (t[:1] == '•' or re.match(r'^\d+\.', t)):
        return 'li'
    if s == 10.0 and 12 <= dx <= 18:
        return 'li_cont'
    if s == 10.0 and -1 <= dx <= 2:
        return 'p'
    return 'unknown'


# ---------------------------------------------------------------- inline
def runs_to_html(runs, base_bold=False):
    """Convierte runs (con bold/italic) en HTML inline, fusionando estilos contiguos."""
    segs = []
    for r in runs:
        t = r['text'].replace(' ', ' ')
        if not t:
            continue
        b = r['bold'] and not base_bold and not r['sans']
        i = r['italic'] and not r['sans']
        if segs and segs[-1][1] == b and segs[-1][2] == i:
            segs[-1][0] += t
        elif segs and not t.strip():
            segs[-1][0] += t
        else:
            segs.append([t, b, i])
    out = ''
    for t, b, i in segs:
        lead = t[:len(t) - len(t.lstrip())]
        trail = t[len(t.rstrip()):]
        core = html.escape(t.strip(), quote=False)
        if core and (b or i):
            if i:
                core = '<em>' + core + '</em>'
            if b:
                core = '<strong>' + core + '</strong>'
        out += lead + core + trail
    out = re.sub(r'[ \t]+', ' ', out)
    out = re.sub(r'</strong>(\s*)<strong>', r'\1', out)
    out = re.sub(r'</em>(\s*)<em>', r'\1', out)
    return out.strip()


def join_lines(lines, drop_first_label=False):
    runs = []
    for k, L in enumerate(lines):
        rs = list(L['runs'])
        if k == 0 and drop_first_label:
            rs = rs[1:]
        if runs and not (''.join(r['text'] for r in runs).endswith((' ', '-', '—'))):
            runs.append({'text': ' ', 'bold': False, 'italic': False, 'sans': False})
        runs.extend(rs)
    return runs


# ---------------------------------------------------------------- tablas
def build_table(rows_lines, page):
    runs = [r for L in rows_lines for r in L['runs'] if r['text'].strip() or r['text'] == ' ']
    ys = [L['y'] for L in rows_lines]
    ytop, ybot = max(ys) + 14, min(ys) - 6
    g = page['graphics']
    fills = sorted({(round(x['x0'], 1), round(x['x1'], 1), round(x['y0'], 1), round(x['y1'], 1)) for x in g
                    if x['kind'] == 'fill' and x['shape'] == 'rect' and tuple(x['fill']) == (0.949, 0.949, 0.949)
                    and x['y1'] >= ybot and x['y0'] <= ytop})
    hlines = sorted({round(x['y0'], 1) for x in g if x['shape'] == 'line' and abs(x['y0'] - x['y1']) < 0.5
                     and abs(x['x1'] - x['x0']) > 200 and ybot - 8 <= x['y0'] <= ytop + 8}, reverse=True)
    header_y = None
    if fills:
        hy0 = min(f[2] for f in fills); hy1 = max(f[3] for f in fills)
        top_y = max(f[3] for f in fills)
        cols = sorted({f[0] for f in fills if f[3] >= top_y - 1})
        header_y = (hy0, hy1)
    else:
        xs = sorted({round(r['x']) for L in rows_lines for r in L['runs'][:1]})
        cols = []
        for x in xs:
            if not cols or x - cols[-1] > 20:
                cols.append(x)
        cols = [c - 3 for c in cols]
    # filas: intervalos entre líneas horizontales
    bounds = [b for b in hlines]
    if not bounds or bounds[0] < max(ys):
        bounds = [max(ys) + 12] + bounds
    if bounds[-1] > min(ys):
        bounds.append(min(ys) - 8)
    nrows = len(bounds) - 1
    grid = [[[] for _ in cols] for _ in range(nrows)]
    for L in rows_lines:
        ri = next((k for k in range(nrows) if bounds[k] >= L['y'] > bounds[k + 1]), None)
        if ri is None:
            report.append('  ! fila no encontrada y=%s %s' % (L['y'], L['text'][:40]))
            continue
        for r in L['runs']:
            ci = max(k for k in range(len(cols)) if r['x'] >= cols[k] - 2) if r['x'] >= cols[0] - 2 else 0
            grid[ri][ci].append((L['y'], r))
    rows = []
    for ri, row in enumerate(grid):
        cells = []
        is_header = header_y is not None and header_y[0] - 1 <= (bounds[ri] + bounds[ri + 1]) / 2 <= header_y[1] + 1
        for cell in row:
            cell.sort(key=lambda t: (-t[0], t[1]['x']))
            # agrupar por línea, unir: con espacio final = continúa; sin él = salto de párrafo
            lines = []
            for y, r in cell:
                if lines and abs(lines[-1][0] - y) < 2.5:
                    lines[-1][1].append(r)
                else:
                    lines.append([y, [r]])
            parts = []
            cur = []
            for k, (y, rs) in enumerate(lines):
                txt = ''.join(r['text'] for r in rs)
                cur.extend(rs)
                if txt.endswith((' ', '-', '—')) and k < len(lines) - 1:
                    continue
                parts.append(runs_to_html(cur, base_bold=is_header)); cur = []
            if cur:
                parts.append(runs_to_html(cur, base_bold=is_header))
            cells.append('<br>'.join(p for p in parts if p))
        if any(cells):
            rows.append({'header': is_header, 'cells': cells})
    return {'type': 'table', 'rows': rows, 'cols': len(cols)}


# ---------------------------------------------------------------- recorrido
seq = []
for pn, p in enumerate(pages, 1):
    for e in build_lines(pn, p):
        e['kind'] = classify(e)
        seq.append(e)

model = {'bloques': [], 'temas': [], 'anexo': [], 'front': {}}
cur_block = None
cur_topic = None
section = 'front'
i = 0
pending_fig = None


def topic_append(el):
    if cur_topic is not None:
        cur_topic['content'].append(el)
    elif section == 'anexo' and model['anexo']:
        model['anexo'][-1]['content'].append(el)
    else:
        report.append('  ! elemento fuera de tema p%s: %s' % (el.get('pn'), str(el)[:80]))


while i < len(seq):
    e = seq[i]
    k = e['kind']
    pn = e['pn']
    if pn <= 7:
        model['front'].setdefault('p%d' % pn, []).append({'kind': k, 'text': e.get('text', '').strip(), 'size': e.get('size'), 'dx': e.get('dx'), 'cont': e.get('cont'), 'image': e.get('image')})
        i += 1; continue
    if k == 'bloque':
        n = int(re.sub(r'\D', '', e['text']))
        cur_block = {'n': n, 'titulo': '', 'sub': '', 'meta': '', 'imagen': None, 'pn': pn}
        model['bloques'].append(cur_block); cur_topic = None; section = 'bloques'
        # imagen de portadilla: la imagen de esa página
        for x in seq:
            if x['pn'] == pn and x['kind'] == 'image':
                cur_block['imagen'] = x['image']
        i += 1; continue
    if k == 'bloque_titulo':
        cur_block['titulo'] = (cur_block['titulo'] + ' ' + e['text'].strip()).strip(); i += 1; continue
    if k == 'bloque_sub':
        cur_block['sub'] = (cur_block['sub'] + ' ' + e['text'].strip()).strip(); i += 1; continue
    if k == 'bloque_meta':
        cur_block['meta'] = e['text'].strip(); i += 1; continue
    if k == 'image' and pn in PORTADILLAS:
        i += 1; continue
    if k == 'kicker':
        m = re.search(r'(\d+)\.(\d+)', e['text'])
        cur_topic = {'num': '%s.%s' % m.groups(), 'bloque': int(m.group(1)), 'titulo': '', 'min': None, 'content': [], 'pn': pn}
        model['temas'].append(cur_topic); section = 'temas'
        i += 1; continue
    if k == 'annex_kicker':
        cur_topic = None; section = 'anexo'
        model['anexo'].append({'kicker': e['text'].strip(), 'titulo': '', 'content': [], 'pn': pn})
        i += 1; continue
    if k == 'h1':
        if section == 'anexo':
            model['anexo'][-1]['titulo'] = (model['anexo'][-1]['titulo'] + ' ' + e['text'].strip()).strip()
        elif cur_topic is not None and not cur_topic['content']:
            cur_topic['titulo'] = (cur_topic['titulo'] + ' ' + e['text'].strip()).strip()
        else:
            report.append('  ! h1 inesperado p%d: %s' % (pn, e['text'][:60]))
        i += 1; continue
    if k == 'min':
        cur_topic['min'] = int(re.search(r'\d+', e['text']).group(0)); i += 1; continue
    if k in ('h3', 'h2'):
        topic_append({'type': 'h3', 'html': runs_to_html(e['runs'], base_bold=True), 'pn': pn}); i += 1; continue
    if k == 'h4':
        topic_append({'type': 'h4', 'html': runs_to_html(e['runs'], base_bold=True), 'pn': pn}); i += 1; continue
    if k == 'image':
        pending_fig = {'type': 'figure', 'image': e['image'], 'w': e['w'], 'h': e['h'], 'caption': '', 'num': None, 'pn': pn}
        topic_append(pending_fig); i += 1; continue
    if k == 'caption':
        lines = [e]; j = i + 1
        while j < len(seq) and seq[j]['kind'] == 'caption' and seq[j]['pn'] == pn:
            lines.append(seq[j]); j += 1
        txt = re.sub(r'\s+', ' ', ' '.join(L['text'] for L in lines)).strip()
        m = re.match(r'Figura\s+(\d+)\.\s*(.*)', txt)
        if pending_fig is not None and m:
            pending_fig['num'] = int(m.group(1)); pending_fig['caption'] = m.group(2); pending_fig = None
        else:
            report.append('  ! pie sin figura p%d: %s' % (pn, txt[:80]))
        i = j; continue
    if k == 'callout_label':
        t = e['text'].strip()
        typ = SYMBOLS[t[0]]
        label = re.sub(r'\s+', ' ', t[1:]).strip()
        body = []  # bloques: {'p': runs} o {'li': runs}
        j = i + 1
        while j < len(seq) and seq[j]['size'] == 7.5 and seq[j]['first']['bold'] and seq[j]['first']['sans'] and tuple(seq[j]['first']['color']) == (0.0, 0.0, 0.0):
            label = (label + ' ' + seq[j]['text'].strip()).strip(); j += 1
        cur = None
        while j < len(seq) and seq[j]['kind'] == 'callout_text':
            L = seq[j]
            txt = L['text'].lstrip()
            rs = [dict(r) for r in L['runs']]
            # quitar espacio inicial del primer run
            if rs:
                rs[0]['text'] = rs[0]['text'].lstrip()
            if txt.startswith('•'):
                rs[0]['text'] = rs[0]['text'].lstrip('•').lstrip()
                cur = {'t': 'li', 'runs': rs}; body.append(cur)
            elif cur is not None and cur.get('open'):
                if not ''.join(r['text'] for r in cur['runs']).endswith((' ', '-', '—')):
                    cur['runs'].append({'text': ' ', 'bold': False, 'italic': False, 'sans': False})
                cur['runs'].extend(rs)
            else:
                cur = {'t': 'p', 'runs': rs}; body.append(cur)
            cur['open'] = L['cont']
            j += 1
        blocks = [{'t': b['t'], 'html': runs_to_html(b['runs'])} for b in body]
        topic_append({'type': 'callout', 'callout': typ, 'label': label, 'body': blocks, 'pn': pn})
        i = j; continue
    if k == 'xref':
        topic_append({'type': 'xref', 'text': re.sub(r'\s+', ' ', e['text'].strip().lstrip('→')).strip(), 'pn': pn}); i += 1; continue
    if k == 'callout_text':
        report.append('  ! texto de aviso sin etiqueta p%d: %s' % (pn, e['text'][:60]))
        topic_append({'type': 'p', 'html': runs_to_html(e['runs']), 'pn': pn}); i += 1; continue
    if k == 'table':
        rows_lines = [e]; j = i + 1
        while j < len(seq) and seq[j]['kind'] == 'table' and seq[j]['pn'] == pn:
            rows_lines.append(seq[j]); j += 1
        t = build_table(rows_lines, pages[pn - 1]); t['pn'] = pn
        topic_append(t); i = j; continue
    if k == 'li':
        # lista: ítems consecutivos (puede continuar en la página siguiente)
        items = []; ordered = bool(re.match(r'^\d+\.', e['text'].strip())); j = i
        while j < len(seq) and seq[j]['kind'] in ('li', 'li_cont'):
            L = seq[j]
            if L['kind'] == 'li':
                items.append({'lines': [L], 'label': L['first']['text'].strip()})
            else:
                prev = items[-1]['lines'][-1]
                if not prev['cont']:
                    items[-1].setdefault('breaks', set()).add(len(items[-1]['lines']))
                items[-1]['lines'].append(L)
            j += 1
        lis = []
        for it in items:
            parts = []; cur = []
            for idx, L in enumerate(it['lines']):
                rs = list(L['runs'])
                if idx == 0:
                    rs = rs[1:]
                if idx in it.get('breaks', set()) and cur:
                    parts.append(runs_to_html(cur)); cur = []
                if cur and not ''.join(r['text'] for r in cur).endswith((' ', '-', '—')):
                    cur.append({'text': ' ', 'bold': False, 'italic': False, 'sans': False})
                cur.extend(rs)
            parts.append(runs_to_html(cur))
            lis.append('<br>'.join(parts))
        topic_append({'type': 'ol' if ordered else 'ul', 'items': lis, 'labels': [it['label'] for it in items], 'pn': pn})
        i = j; continue
    if k == 'li_cont':
        report.append('  ! continuación de lista suelta p%d: %s' % (pn, e['text'][:60]))
        topic_append({'type': 'p', 'html': runs_to_html(e['runs']), 'pn': pn}); i += 1; continue
    if k == 'p':
        lines = [e]; j = i + 1
        while lines[-1]['cont'] and j < len(seq) and seq[j]['kind'] in ('p', 'li_cont', 'unknown') and seq[j]['size'] == 10.0:
            lines.append(seq[j]); j += 1
        # bibliografía: sangría francesa (dx 17) -> continúa la entrada
        while section == 'anexo' and j < len(seq) and seq[j]['kind'] in ('li_cont', 'unknown') and 15 <= seq[j]['dx'] <= 19:
            lines.append(seq[j]); j += 1
        topic_append({'type': 'p', 'html': runs_to_html(join_lines(lines)), 'pn': pn})
        i = j; continue
    report.append('  ? linea sin clasificar p%d [%s size=%s dx=%s]: %s' % (pn, k, e.get('size'), e.get('dx'), e.get('text', '')[:70]))
    i += 1

json.dump(model, open(SP + '/libro/modelo.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
summary = ['bloques: %d  temas: %d  anexo: %d' % (len(model['bloques']), len(model['temas']), len(model['anexo']))]
for b in model['bloques']:
    summary.append('B%d img=%s | %s | %s | %s' % (b['n'], b['imagen'], b['titulo'], b['sub'], b['meta']))
for t in model['temas']:
    kinds = {}
    for c in t['content']:
        kinds[c['type']] = kinds.get(c['type'], 0) + 1
    summary.append('T%-5s min=%s %-60s %s' % (t['num'], t['min'], t['titulo'][:60], kinds))
for a in model['anexo']:
    summary.append('ANEXO %s / %s: %d elementos' % (a['kicker'], a['titulo'], len(a['content'])))
open(SP + '/libro/modelo-resumen.txt', 'w', encoding='utf-8').write('\n'.join(summary + ['', 'INCIDENCIAS:'] + report))
print('\n'.join(summary[:1]), '| incidencias:', len(report))
