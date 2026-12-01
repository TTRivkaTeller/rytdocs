#!/usr/bin/env python3
"""Draws og-image.png (1200x630), the social preview used by every page. Same look as the site: soft colour orbs, gradient 'ryt'."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1200, 630
im = Image.new('RGB', (W, H), (255, 255, 255))
orbs = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(orbs)
d.ellipse((-260, -300, 420, 380), fill=(251, 191, 36, 120)); d.ellipse((820, 300, 1500, 980), fill=(236, 72, 153, 90)); d.ellipse((380, 360, 1000, 980), fill=(139, 92, 246, 90))
orbs = orbs.filter(ImageFilter.GaussianBlur(90)); im.paste(orbs, (0, 0), orbs)
F = r'C:\Windows\Fonts'
def font(names, size):
    for n in names:
        try: return ImageFont.truetype(os.path.join(F, n), size)
        except Exception: pass
    return ImageFont.load_default()
light, semi, reg = ['segoeuil.ttf'], ['segoeuisl.ttf', 'seguisb.ttf'], ['segoeui.ttf']
d = ImageDraw.Draw(im)
def centered(text, f, y, fill):
    w = d.textlength(text, font=f); d.text(((W - w) / 2, y), text, font=f, fill=fill); return w
# logo: gradient "ryt" + dark "docs"
f1 = font(light, 150); f1b = font(['seguisb.ttf', 'segoeuib.ttf'], 150)
w_ryt = d.textlength('ryt', font=f1b); w_docs = d.textlength('docs', font=f1); x0 = (W - w_ryt - w_docs) / 2; y0 = 70
mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).text((x0, y0), 'ryt', font=f1b, fill=255)
grad = Image.new('RGB', (W, H)); gp = grad.load()
c1, c2, c3 = (217, 119, 6), (219, 39, 119), (124, 58, 237)
for x in range(W):
    t = max(0, min(1, (x - x0) / max(1, w_ryt)))
    c = tuple(int(c1[i] + (c2[i] - c1[i]) * t * 2) if t < .5 else int(c2[i] + (c3[i] - c2[i]) * (t - .5) * 2) for i in range(3))
    for y in range(H): gp[x, y] = c
im.paste(grad, (0, 0), mask); d = ImageDraw.Draw(im); d.text((x0 + w_ryt, y0), 'docs', font=f1, fill=(30, 41, 59))
centered('Documentation, websites & apps.', font(semi, 54), 290, (30, 41, 59))
centered('AI-native. Human-checked.', font(light, 40), 368, (71, 85, 105))
# pill
f = font(['seguisb.ttf', 'segoeuib.ttf'], 34); text = 'End-to-end documentation for your product'
tw = d.textlength(text, font=f); px, py = (W - tw - 80) / 2, 470
pill = Image.new('RGBA', (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
pd.rounded_rectangle((px, py, px + tw + 80, py + 80), radius=40, fill=(219, 39, 119, 255)); im.paste(pill, (0, 0), pill)
d = ImageDraw.Draw(im); d.text((px + 40, py + 17), text, font=f, fill=(255, 255, 255))
im.save(os.path.join(ROOT, 'og-image.png'), optimize=True); print('og-image.png', os.path.getsize(os.path.join(ROOT, 'og-image.png')) // 1024, 'KB')
