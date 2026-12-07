# Gera os ícones do app (PWA) em docs/icones/. Rodar: python tools/icones.py
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S = 1024
SAIDA = os.path.join(os.path.dirname(__file__), '..', 'docs', 'icones')
os.makedirs(SAIDA, exist_ok=True)
FONTE = ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf', 100)

def fundo():
    im = Image.new('RGB', (S, S)); px = im.load()
    for y in range(S):
        for x in range(S):
            d = min((((x - S * .3) ** 2 + (y - S * .2) ** 2) ** .5) / (S * 1.1), 1)
            a, b = (92, 48, 190), (18, 10, 43)
            px[x, y] = tuple(int(a[i] + (b[i] - a[i]) * d) for i in range(3))
    return im.convert('RGBA')

im = fundo()
# tabuleiro creme 4x4 dentro da zona segura (80%)
x0, y0, x1, y1 = S * .17, S * .17, S * .83, S * .83
sombra = Image.new('RGBA', (S, S), (0, 0, 0, 0))
ImageDraw.Draw(sombra).rounded_rectangle((x0, y0 + 40, x1, y1 + 50), 90, fill=(0, 0, 0, 150))
im.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(30)))
d = ImageDraw.Draw(im)
d.rounded_rectangle((x0, y0 + 26, x1, y1 + 26), 90, fill=(164, 147, 230, 255))
d.rounded_rectangle((x0, y0, x1, y1), 90, fill=(255, 253, 247, 255))
letras = ['MPAR', 'CAÇA', 'LUSO', 'BIRE']
cel = (x1 - x0 - 60) / 4
ox, oy = x0 + 30, y0 + 30
cx = lambda c: ox + cel * (c + .5)
cy = lambda r: oy + cel * (r + .5)
marca = Image.new('RGBA', (S, S), (0, 0, 0, 0))
dm = ImageDraw.Draw(marca)
w = cel * .78
# marca-texto rosa na palavra CAÇA (linha 2) e verde na diagonal
dm.line((cx(0), cy(1), cx(3), cy(1)), fill=(255, 79, 163, 150), width=int(w))
for p in [(cx(0), cy(1)), (cx(3), cy(1))]: dm.ellipse((p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2), fill=(255, 79, 163, 150))
dm2 = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d2 = ImageDraw.Draw(dm2)
d2.line((cx(1), cy(0) + 0, cx(3), cy(2)), fill=(41, 216, 255, 120), width=int(w))
for p in [(cx(1), cy(0)), (cx(3), cy(2))]: d2.ellipse((p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2), fill=(41, 216, 255, 120))
im.alpha_composite(dm2); im.alpha_composite(marca)
d = ImageDraw.Draw(im)
for r, l in enumerate(letras):
    for c, ch in enumerate(l):
        d.text((cx(c), cy(r) + 6), ch, font=FONTE, fill=(42, 20, 94), anchor='mm')
im = im.convert('RGB')
for n in (512, 192, 180, 96):
    im.resize((n, n), Image.LANCZOS).save(os.path.join(SAIDA, f'icone-{n}.png'), optimize=True)
print('ok')
