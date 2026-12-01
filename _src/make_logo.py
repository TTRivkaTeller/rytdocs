#!/usr/bin/env python3
"""Draws logo.png (512x512, square): the wordmark on white, used as the organisation logo in the structured data (Google wants a square logo, not the wide social image)."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 512
im = Image.new('RGB', (S, S), (255, 255, 255)); d = ImageDraw.Draw(im)
F = r'C:\Windows\Fonts'
f_light = ImageFont.truetype(os.path.join(F, 'segoeuil.ttf'), 118); f_bold = ImageFont.truetype(os.path.join(F, 'seguisb.ttf'), 118)
w1 = d.textlength('ryt', font=f_bold); w2 = d.textlength('docs', font=f_light); x0 = (S - w1 - w2) / 2; y0 = 160
mask = Image.new('L', (S, S), 0); ImageDraw.Draw(mask).text((x0, y0), 'ryt', font=f_bold, fill=255)
grad = Image.new('RGB', (S, S)); gp = grad.load(); c1, c2, c3 = (217, 119, 6), (219, 39, 119), (124, 58, 237)
for x in range(S):
    t = max(0, min(1, (x - x0) / max(1, w1)))
    c = tuple(int(c1[i] + (c2[i] - c1[i]) * t * 2) if t < .5 else int(c2[i] + (c3[i] - c2[i]) * (t - .5) * 2) for i in range(3))
    for y in range(S): gp[x, y] = c
im.paste(grad, (0, 0), mask); ImageDraw.Draw(im).text((x0 + w1, y0), 'docs', font=f_light, fill=(30, 41, 59))
im.save(os.path.join(ROOT, 'logo.png'), optimize=True); print('logo.png', os.path.getsize(os.path.join(ROOT, 'logo.png')) // 1024, 'KB')
