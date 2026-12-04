"""Convierte la fuente bitmap de Minecraft (client.jar 26.3) a TTF/WOFF2 para la web.
Uso: python3 mc_a_ttf.py <carpeta assets/minecraft extraida del client.jar> <salida sin extension>"""
import json, sys, os
from PIL import Image
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib.removeOverlaps import removeOverlaps

base, salida = sys.argv[1], sys.argv[2]
PX = 128                      # unidades por pixel
EM = 8 * PX                   # 8 pixeles de alto = 1 em, como en el juego
prov = json.load(open(os.path.join(base, 'font/include/default.json')))['providers']

glyphs = {}                   # char -> (lista de rects, avance)
for p in prov:                # el primer proveedor que tiene el caracter gana
    if p['type'] != 'bitmap':
        continue
    img = Image.open(os.path.join(base, 'textures', p['file'].split(':')[1])).convert('RGBA')
    filas = p['chars']
    cw, ch = img.width // len(filas[0]), img.height // len(filas)
    alto = p.get('height', 8); asc = p['ascent']
    esc = alto / ch
    for r, fila in enumerate(filas):
        for c, car in enumerate(fila):
            if car in ('\u0000', ' ') or car in glyphs:
                continue
            px = [[img.getpixel((c*cw+x, r*ch+y))[3] > 0 for x in range(cw)] for y in range(ch)]
            cols = [x for x in range(cw) if any(px[y][x] for y in range(ch))]
            if not cols:
                continue
            ancho = max(cols) + 1
            rects = []
            for y in range(ch):
                x = 0
                while x < cw:
                    if px[y][x]:
                        x0 = x
                        while x < cw and px[y][x]: x += 1
                        top = (asc - y * esc) * PX
                        rects.append((x0*esc*PX, top - esc*PX, x*esc*PX, top))
                    else:
                        x += 1
            glyphs[car] = (rects, round((ancho*esc + 1) * PX))

orden = ['.notdef', 'space'] + [f'u{ord(c):04X}' for c in glyphs]
cmap = {32: 'space'}; cmap.update({ord(c): f'u{ord(c):04X}' for c in glyphs})
fb = FontBuilder(EM, isTTF=True)
fb.setupGlyphOrder(orden); fb.setupCharacterMap(cmap)
dib, met = {}, {}
def vacio():
    return TTGlyphPen(None).glyph()
dib['.notdef'] = vacio(); met['.notdef'] = (4*PX, 0)
dib['space'] = vacio(); met['space'] = (4*PX, 0)
for c, (rects, av) in glyphs.items():
    pen = TTGlyphPen(None)
    for x0, y0, x1, y1 in rects:
        x0, y0, x1, y1 = map(round, (x0, y0, x1, y1))
        pen.moveTo((x0, y0)); pen.lineTo((x0, y1)); pen.lineTo((x1, y1)); pen.lineTo((x1, y0)); pen.closePath()
    n = f'u{ord(c):04X}'; dib[n] = pen.glyph(); met[n] = (av, min((r[0] for r in rects), default=0))
fb.setupGlyf(dib); fb.setupHorizontalMetrics({k: (v[0], round(v[1])) for k, v in met.items()})
fb.setupHorizontalHeader(ascent=8*PX, descent=-2*PX)
fb.setupNameTable({'familyName': 'Minecraft Vanilla', 'styleName': 'Regular'})
fb.setupOS2(sTypoAscender=8*PX, sTypoDescender=-2*PX, sTypoLineGap=0, usWinAscent=10*PX, usWinDescent=3*PX)
fb.setupPost()
removeOverlaps(fb.font)
fb.save(salida + '.ttf')
fb.font.flavor = 'woff2'; fb.save(salida + '.woff2')
print(len(glyphs), 'glifos')
