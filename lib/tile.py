"""python3 tile.py <name> <cols> <per_sheet> <thumb_width>  -> 'Storyboard <name> N.jpg' from sb_<name>/s_*.png (render.py --stills output)."""
import json, glob, sys, textwrap
from PIL import Image, ImageDraw, ImageFont
which, cols, per, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
tl = json.load(open(f'vo_{which}.json')); meta = {s['id']: s for s in json.load(open(f'script_{which}.json'))['shots']}
fs = sorted(glob.glob(f'sb_{which}/s_*.png'))
im0 = Image.open(fs[0]); th = int(w * im0.height / im0.width)
f = ImageFont.load_default(size=19); fb = ImageFont.load_default(size=22); capH = 78
for p0 in range(0, len(fs), per):
    chunk = list(zip(fs[p0:p0 + per], tl['shots'][p0:p0 + per])); rows = (len(chunk) + cols - 1) // cols
    im = Image.new('RGB', (cols * w + (cols + 1) * 12, rows * (th + capH + 12) + 12), '#151515'); d = ImageDraw.Draw(im)
    for k, (p, sh) in enumerate(chunk):
        r, c = divmod(k, cols); x = 12 + c * (w + 12); y = 12 + r * (th + capH + 12)
        im.paste(Image.open(p).resize((w, th)), (x, y))
        t = ' '.join(l['text'] for l in sh['lines']) or meta[sh['id']].get('note', '')
        mm, ss = divmod(sh['start'], 60)
        d.text((x, y + th + 4), f"{sh['id']}  {int(mm)}:{ss:04.1f}", fill='#F2C230', font=fb)
        d.text((x, y + th + 30), '\n'.join(textwrap.wrap(t, int(w / 10.5))[:2]), fill='#ddd', font=f)
    n = f'Storyboard {which} {p0 // per + 1}.jpg'; im.save(n, quality=86); print(n)
