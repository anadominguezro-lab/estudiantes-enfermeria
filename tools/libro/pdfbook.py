"""Intérprete de páginas del libro: texto con posición/fuente/color por marca MCID, imágenes y trazos (artefactos)."""
import re, zlib, json, sys
WS = b' \t\r\n\x0c\x00'
DELIM = b'()<>[]{}/%'


class Ref:
    __slots__ = ('n',)

    def __init__(self, n):
        self.n = n

    def __repr__(self):
        return 'R%d' % self.n


class Name(str):
    pass


class Op(str):
    pass


def skip(b, i):
    n = len(b)
    while i < n:
        c = b[i]
        if c in WS:
            i += 1
        elif c == 37:  # %
            while i < n and b[i] not in b'\r\n':
                i += 1
        else:
            break
    return i


def parse_lit(b, i):
    i += 1
    depth = 1
    out = bytearray()
    esc = {110: 10, 114: 13, 116: 9, 98: 8, 102: 12}
    while i < len(b):
        c = b[i]
        if c == 92:
            n = b[i + 1]
            if n in esc:
                out.append(esc[n]); i += 2; continue
            if 48 <= n <= 55:
                j = i + 1; oc = b''
                while j < len(b) and len(oc) < 3 and 48 <= b[j] <= 55:
                    oc += bytes([b[j]]); j += 1
                out.append(int(oc, 8) & 255); i = j; continue
            if n in b'\r\n':
                i += 2
                if n == 13 and i < len(b) and b[i] == 10:
                    i += 1
                continue
            out.append(n); i += 2; continue
        if c == 40:
            depth += 1
        elif c == 41:
            depth -= 1
            if depth == 0:
                return bytes(out), i + 1
        out.append(c); i += 1
    return bytes(out), i


NUM = re.compile(rb'[-+]?(\d+\.?\d*|\.\d+)')
REFRE = re.compile(rb'(\d+)\s+(\d+)\s+R\b')


def parse_value(b, i):
    i = skip(b, i)
    c = b[i]
    if b[i:i + 2] == b'<<':
        i += 2; d = {}
        while True:
            i = skip(b, i)
            if b[i:i + 2] == b'>>':
                return d, i + 2
            k, i = parse_value(b, i)
            v, i = parse_value(b, i)
            d[str(k)] = v
    if c == 91:
        i += 1; a = []
        while True:
            i = skip(b, i)
            if b[i] == 93:
                return a, i + 1
            v, i = parse_value(b, i)
            a.append(v)
    if c == 40:
        return parse_lit(b, i)
    if c == 60:
        j = b.index(b'>', i)
        h = re.sub(rb'\s', b'', b[i + 1:j])
        if len(h) % 2:
            h += b'0'
        return bytes.fromhex(h.decode()), j + 1
    if c == 47:
        j = i + 1
        while j < len(b) and b[j] not in WS and b[j] not in DELIM:
            j += 1
        nm = re.sub(rb'#([0-9A-Fa-f]{2})', lambda m: bytes([int(m.group(1), 16)]), b[i + 1:j])
        return Name(nm.decode('latin-1')), j
    m = NUM.match(b, i)
    if m:
        m2 = REFRE.match(b, i)
        if m2:
            return Ref(int(m2.group(1))), m2.end()
        s = m.group(0)
        return (float(s) if b'.' in s else int(s)), m.end()
    j = i
    while j < len(b) and b[j] not in WS and b[j] not in DELIM:
        j += 1
    if j == i:
        j = i + 1
    w = b[i:j].decode('latin-1')
    if w == 'true':
        return True, j
    if w == 'false':
        return False, j
    if w == 'null':
        return None, j
    return Op(w), j


class PDF:
    def __init__(self, path):
        self.data = data = open(path, 'rb').read()
        self.objs = {}
        self.streams = {}
        for m in re.finditer(rb'(\d+)\s+(\d+)\s+obj\b', data):
            n = int(m.group(1))
            try:
                v, j = parse_value(data, m.end())
            except Exception:
                continue
            k = skip(data, j)
            if data[k:k + 6] == b'stream':
                k += 6
                if data[k:k + 2] == b'\r\n':
                    k += 2
                elif data[k:k + 1] in (b'\n', b'\r'):
                    k += 1
                L = v.get('Length') if isinstance(v, dict) else None
                if isinstance(L, Ref):
                    L = self.objs.get(L.n) if isinstance(self.objs.get(L.n), int) else None
                if isinstance(L, int) and data[k + L:k + L + 30].lstrip().startswith(b'endstream'):
                    raw = data[k:k + L]
                else:
                    e = data.index(b'endstream', k)
                    raw = data[k:e]
                    if raw.endswith(b'\r\n'):
                        raw = raw[:-2]
                    elif raw.endswith(b'\n') or raw.endswith(b'\r'):
                        raw = raw[:-1]
                self.streams[n] = raw
            self.objs[n] = v

    def get(self, v):
        while isinstance(v, Ref):
            v = self.objs.get(v.n)
        return v

    def stream(self, n):
        raw = self.streams.get(n, b'')
        d = self.objs.get(n, {})
        f = d.get('Filter') if isinstance(d, dict) else None
        if f == 'FlateDecode' or (isinstance(f, list) and 'FlateDecode' in f):
            try:
                return zlib.decompress(raw)
            except Exception:
                return zlib.decompressobj().decompress(raw)
        return raw

    def pages(self):
        root = None
        for m in re.finditer(rb'trailer\s*', self.data):
            t, _ = parse_value(self.data, m.end())
            root = t.get('Root')
        if root is None:
            for n, v in self.objs.items():
                if isinstance(v, dict) and v.get('Type') == 'Catalog':
                    root = Ref(n)
        out = []

        def walk(r):
            node = self.get(r)
            if node.get('Type') == 'Pages':
                for k in node['Kids']:
                    walk(k)
            else:
                out.append(r.n)
        walk(self.get(root)['Pages'])
        return out


FONTCACHE = {}


def font_info(pdf, ref):
    n = ref.n
    if n in FONTCACHE:
        return FONTCACHE[n]
    f = pdf.get(ref)
    base = str(f.get('BaseFont', '')).split('+')[-1]
    mp = {}
    tu = f.get('ToUnicode')
    if isinstance(tu, Ref):
        s = pdf.stream(tu.n)
        for blk in re.findall(rb'beginbfchar(.*?)endbfchar', s, re.S):
            for a, u in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
                mp[int(a, 16)] = bytes.fromhex(u.decode()).decode('utf-16-be', 'ignore')
        for blk in re.findall(rb'beginbfrange(.*?)endbfrange', s, re.S):
            for a, b_, u in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
                a, b_, u0 = int(a, 16), int(b_, 16), int(u, 16)
                for k in range(a, b_ + 1):
                    mp[k] = chr(u0 + k - a)
    two = f.get('Subtype') == 'Type0'
    widths = pdf.get(f.get('Widths')) or []
    info = {'base': base, 'map': mp, 'two': two, 'bold': 'Bold' in base, 'italic': 'Italic' in base,
            'sans': 'Liberation' in base, 'fc': f.get('FirstChar', 0), 'w': widths}
    FONTCACHE[n] = info
    return info


def decode(raw, fi):
    if fi['two']:
        return ''.join(fi['map'].get(int.from_bytes(raw[k:k + 2], 'big'), '') for k in range(0, len(raw) - 1, 2))
    return ''.join(fi['map'].get(c, chr(c)) for c in raw)


def width(raw, fi, size):
    if fi['two']:
        return 0
    w = 0
    for c in raw:
        k = c - fi['fc']
        w += (fi['w'][k] if 0 <= k < len(fi['w']) else 500)
    return w / 1000.0 * size


def mul(a, b):
    return [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]]


def interpret(pdf, pn):
    page = pdf.get(Ref(pn))
    res = pdf.get(page.get('Resources')) or {}
    fonts = dict(pdf.get(res.get('Font')) or {})
    xobj = dict(pdf.get(res.get('XObject')) or {})
    props = dict(pdf.get(res.get('Properties')) or {})
    cont = page.get('Contents')
    cont = cont if isinstance(cont, list) else [cont]
    s = b'\n'.join(pdf.stream(c.n) for c in cont)
    i = 0
    stack = []
    gs = [{'ctm': [1, 0, 0, 1, 0, 0], 'fill': (0, 0, 0), 'stroke': (0, 0, 0), 'lw': 1.0, 'dash': []}]
    mc = []
    st = {'tm': [1, 0, 0, 1, 0, 0], 'tlm': [1, 0, 0, 1, 0, 0], 'font': None, 'size': 0, 'TL': 0}
    items = []
    graphics = []
    path = []

    def cur_mcid():
        for t, m in reversed(mc):
            if m is not None:
                return t, m
        return (mc[-1][0] if mc else None), None

    def emit(text, adv):
        tm = st['tm']
        c = gs[-1]['ctm']
        x, y = tm[4], tm[5]
        X = x * c[0] + y * c[2] + c[4]
        Y = x * c[1] + y * c[3] + c[5]
        tag, m = cur_mcid()
        f = st['font']
        items.append({'tag': tag, 'mcid': m, 'x': round(X, 2), 'y': round(Y, 2), 'x1': round(X + adv * c[0], 2),
                      'font': f['base'] if f else '', 'bold': bool(f and f['bold']), 'italic': bool(f and f['italic']),
                      'sans': bool(f and f['sans']), 'size': st['size'], 'color': gs[-1]['fill'], 'text': text,
                      'art': any(t == 'Artifact' for t, _ in mc)})

    while True:
        i = skip(s, i)
        if i >= len(s):
            break
        try:
            v, i = parse_value(s, i)
        except Exception:
            i += 1
            continue
        if not isinstance(v, Op):
            stack.append(v)
            continue
        op = str(v)
        a = stack
        stack = []
        g = gs[-1]
        if op == 'q':
            gs.append(dict(g, ctm=list(g['ctm']), dash=list(g['dash'])))
        elif op == 'Q':
            if len(gs) > 1:
                gs.pop()
        elif op == 'cm' and len(a) >= 6:
            g['ctm'] = mul([float(x) for x in a[-6:]], g['ctm'])
        elif op == 'w' and a:
            g['lw'] = float(a[-1])
        elif op == 'd' and len(a) >= 2:
            g['dash'] = [float(x) for x in a[-2]] if isinstance(a[-2], list) else []
        elif op == 'rg' and len(a) >= 3:
            g['fill'] = tuple(round(float(x), 3) for x in a[-3:])
        elif op == 'g' and a:
            g['fill'] = (round(float(a[-1]), 3),) * 3
        elif op == 'RG' and len(a) >= 3:
            g['stroke'] = tuple(round(float(x), 3) for x in a[-3:])
        elif op == 'G' and a:
            g['stroke'] = (round(float(a[-1]), 3),) * 3
        elif op == 'BT':
            st['tm'] = [1, 0, 0, 1, 0, 0]; st['tlm'] = [1, 0, 0, 1, 0, 0]
        elif op == 'Tf' and len(a) >= 2:
            fr = fonts.get(str(a[-2]))
            st['font'] = font_info(pdf, fr) if isinstance(fr, Ref) else None
            st['size'] = float(a[-1])
        elif op == 'TL' and a:
            st['TL'] = float(a[-1])
        elif op in ('Td', 'TD') and len(a) >= 2:
            tx, ty = float(a[-2]), float(a[-1])
            if op == 'TD':
                st['TL'] = -ty
            st['tlm'] = mul([1, 0, 0, 1, tx, ty], st['tlm']); st['tm'] = list(st['tlm'])
        elif op == 'Tm' and len(a) >= 6:
            st['tlm'] = [float(x) for x in a[-6:]]; st['tm'] = list(st['tlm'])
        elif op == 'T*':
            st['tlm'] = mul([1, 0, 0, 1, 0, -st['TL']], st['tlm']); st['tm'] = list(st['tlm'])
        elif op in ('Tj', "'", '"') and a and isinstance(a[-1], bytes) and st['font']:
            if op != 'Tj':
                st['tlm'] = mul([1, 0, 0, 1, 0, -st['TL']], st['tlm']); st['tm'] = list(st['tlm'])
            adv = width(a[-1], st['font'], st['size'])
            emit(decode(a[-1], st['font']), adv)
            st['tm'] = mul([1, 0, 0, 1, adv, 0], st['tm'])
        elif op == 'TJ' and a and isinstance(a[-1], list) and st['font']:
            txt = ''
            adv = 0.0
            for el in a[-1]:
                if isinstance(el, bytes):
                    txt += decode(el, st['font']); adv += width(el, st['font'], st['size'])
                else:
                    if el <= -1000:
                        txt += ' '
                    adv -= el / 1000.0 * st['size']
            emit(txt, adv)
            st['tm'] = mul([1, 0, 0, 1, adv, 0], st['tm'])
        elif op in ('BDC', 'BMC'):
            tag = str(a[0]) if a else ''
            m = None
            if op == 'BDC' and len(a) >= 2:
                p = a[1]
                if isinstance(p, Name):
                    p = pdf.get(props.get(str(p)))
                if isinstance(p, dict) and 'MCID' in p:
                    m = p['MCID']
            mc.append((tag, m))
        elif op == 'EMC':
            if mc:
                mc.pop()
        elif op == 'Do' and a:
            ref = xobj.get(str(a[-1]))
            c = g['ctm']
            tag, m = cur_mcid()
            if isinstance(ref, Ref):
                o = pdf.get(ref)
                if isinstance(o, dict) and o.get('Subtype') == 'Image':
                    items.append({'tag': tag, 'mcid': m, 'image': ref.n, 'x': round(c[4], 1), 'y': round(c[5], 1),
                                  'w': round(c[0], 1), 'h': round(c[3], 1)})
        elif op == 're' and len(a) >= 4:
            x, y, w, h = [float(t) for t in a[-4:]]
            path.append(('re', x, y, w, h))
        elif op == 'm' and len(a) >= 2:
            path.append(('m', float(a[-2]), float(a[-1])))
        elif op == 'l' and len(a) >= 2:
            path.append(('l', float(a[-2]), float(a[-1])))
        elif op in ('S', 's', 'f', 'F', 'f*', 'B', 'B*', 'b', 'b*', 'n'):
            if op != 'n' and path:
                c = g['ctm']

                def T(x, y):
                    return (round(x * c[0] + y * c[2] + c[4], 2), round(x * c[1] + y * c[3] + c[5], 2))
                kind = 'fill' if op in ('f', 'F', 'f*') else 'stroke' if op in ('S', 's') else 'both'
                last = None
                for p_ in path:
                    if p_[0] == 're':
                        x0, y0 = T(p_[1], p_[2])
                        x1, y1 = T(p_[1] + p_[3], p_[2] + p_[4])
                        sg = ('rect', min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
                    elif p_[0] == 'm':
                        last = T(p_[1], p_[2]); continue
                    else:
                        nxt = T(p_[1], p_[2])
                        sg = ('line', last[0], last[1], nxt[0], nxt[1]) if last else None
                        last = nxt
                        if sg is None:
                            continue
                    graphics.append({'kind': kind, 'shape': sg[0], 'x0': sg[1], 'y0': sg[2], 'x1': sg[3], 'y1': sg[4],
                                     'lw': round(g['lw'] * abs(c[0] or 1), 2), 'dash': g['dash'],
                                     'fill': g['fill'], 'stroke': g['stroke']})
            path = []
    mb = page.get('MediaBox')
    return {'items': items, 'graphics': graphics, 'size': [float(mb[2]), float(mb[3])] if mb else None}


if __name__ == '__main__':
    pdf = PDF(sys.argv[1])
    pages = pdf.pages()
    out = [interpret(pdf, pn) for pn in pages]
    json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False)
    print('paginas', len(out), 'items', sum(len(p['items']) for p in out), 'graficos', sum(len(p['graphics']) for p in out))
