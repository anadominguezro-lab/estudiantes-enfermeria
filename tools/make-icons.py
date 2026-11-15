#!/usr/bin/env python3
"""
Genera los iconos PNG de la PWA a partir de formas sencillas (un tapón de tubo
violeta sobre fondo claro). No necesita ninguna librería: escribe el PNG a mano.

Uso (desde la raíz del repo):
    python tools/make-icons.py

Produce: icon-192.png, icon-512.png, icon-maskable-512.png
El mismo dibujo está en tools/icon.svg por si se quiere retocar con un editor.
"""
import math
import struct
import zlib
import os

PAPER = (0xED, 0xF1, 0xEF)
INK = (0x13, 0x1E, 0x1A)
VIOLET = (0x6C, 0x4F, 0xA1)
VIOLET_LIGHT = (0x8E, 0x74, 0xBD)
VIOLET_DARK = (0x54, 0x3B, 0x82)
GLASS = (0xFF, 0xFF, 0xFF)
LIQUID = (0xB9, 0xA7, 0xDC)


def sd_round_box(px, py, cx, cy, hw, hh, r_tl, r_tr, r_br, r_bl):
    """Distancia con signo a un rectángulo redondeado (radio por esquina)."""
    x = px - cx
    y = py - cy
    if x >= 0:
        r = r_tr if y < 0 else r_br
    else:
        r = r_tl if y < 0 else r_bl
    qx = abs(x) - (hw - r)
    qy = abs(y) - (hh - r)
    outside = math.hypot(max(qx, 0.0), max(qy, 0.0))
    inside = min(max(qx, qy), 0.0)
    return outside + inside - r


def coverage(d):
    """Cobertura antialias a partir de la distancia con signo (en px)."""
    return min(1.0, max(0.0, 0.5 - d))


def blend(dst, src, a):
    if a <= 0:
        return dst
    if a >= 1:
        return src
    return tuple(int(round(dst[i] * (1 - a) + src[i] * a)) for i in range(3))


def draw(size, safe):
    """
    size: tamaño en px. safe: fracción de escala del dibujo (1.0 normal, ~0.72 maskable
    para que quepa en la zona segura circular del 80%).
    """
    s = size / 512.0
    cx = 256.0
    # Geometría en un lienzo de 512, escalada por `safe` alrededor del centro.
    def S(v):
        return 256.0 + (v - 256.0) * safe

    # Tapón
    cap_cx, cap_cy = cx, S(150.0)
    cap_hw, cap_hh = 92.0 * safe, 44.0 * safe
    cap_r = 22.0 * safe
    # Cuello del tapón (parte que entra en el tubo)
    neck_cx, neck_cy = cx, S(206.0)
    neck_hw, neck_hh = 66.0 * safe, 16.0 * safe
    # Tubo (cuerpo de cristal)
    tube_cx, tube_cy = cx, S(300.0)
    tube_hw, tube_hh = 74.0 * safe, 120.0 * safe
    tube_r_bottom = 74.0 * safe
    stroke = 13.0 * safe
    # Nivel del líquido (proporción del tubo llena)
    liquid_top = S(330.0)

    rows = []
    for j in range(size):
        row = bytearray()
        for i in range(size):
            px = (i + 0.5) / s
            py = (j + 0.5) / s
            col = PAPER

            # Cuerpo del tubo: contorno en tinta y relleno blanco
            d_tube = sd_round_box(px, py, tube_cx, tube_cy, tube_hw, tube_hh, 6 * safe, 6 * safe, tube_r_bottom, tube_r_bottom)
            col = blend(col, INK, coverage(d_tube * s))
            d_inner = d_tube + stroke
            inner_a = coverage(d_inner * s)
            col = blend(col, GLASS, inner_a)
            # Líquido: dentro del tubo, por debajo del nivel
            if py > liquid_top:
                d_liq = max(d_inner, liquid_top - py)
                col = blend(col, LIQUID, coverage(d_liq * s))
            # Brillo del cristal (línea vertical clara a la izquierda)
            d_shine = sd_round_box(px, py, tube_cx - tube_hw + stroke + 14 * safe, tube_cy + 4 * safe, 5 * safe, tube_hh - stroke - 26 * safe, 5 * safe, 5 * safe, 5 * safe, 5 * safe)
            col = blend(col, (0xFF, 0xFF, 0xFF), 0.55 * coverage(d_shine * s) * inner_a)

            # Cuello y tapón
            d_neck = sd_round_box(px, py, neck_cx, neck_cy, neck_hw, neck_hh, 4 * safe, 4 * safe, 10 * safe, 10 * safe)
            col = blend(col, VIOLET_DARK, coverage(d_neck * s))
            d_cap = sd_round_box(px, py, cap_cx, cap_cy, cap_hw, cap_hh, cap_r, cap_r, 10 * safe, 10 * safe)
            col = blend(col, VIOLET, coverage(d_cap * s))
            # Reborde superior más claro del tapón
            d_hi = sd_round_box(px, py, cap_cx, cap_cy - cap_hh + 14 * safe, cap_hw - 10 * safe, 8 * safe, 8 * safe, 8 * safe, 8 * safe, 8 * safe)
            col = blend(col, VIOLET_LIGHT, 0.85 * coverage(d_hi * s) * coverage(d_cap * s))

            row += bytes(col)
        rows.append(bytes(row))
    return rows


def write_png(path, size, rows):
    def chunk(tag, data):
        c = tag + data
        return struct.pack('>I', len(data)) + c + struct.pack('>I', zlib.crc32(c) & 0xFFFFFFFF)

    raw = b''.join(b'\x00' + r for r in rows)
    ihdr = struct.pack('>IIBBBBB', size, size, 8, 2, 0, 0, 0)  # 8 bits, RGB
    png = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    targets = [
        ('icon-192.png', 192, 1.0),
        ('icon-512.png', 512, 1.0),
        ('icon-maskable-512.png', 512, 0.72),
    ]
    for name, size, safe in targets:
        rows = draw(size, safe)
        out = os.path.join(root, name)
        write_png(out, size, rows)
        print('OK', name, size, 'px')


if __name__ == '__main__':
    main()
