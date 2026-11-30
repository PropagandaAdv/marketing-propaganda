"""Montaggio Reel Magface (F01 Website Showcase) — ffmpeg + Pillow.
Rieseguire:  python3 compose.py  (da questa cartella, dopo assemble_site.py che produce site_raw.mp4)
"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FD = os.environ.get('POPPINS_DIR', '/tmp/poppins/package/files/')  # npm pack @fontsource/poppins@5.0.8 e decomprimere in /tmp/poppins
def F(wt, sz): return ImageFont.truetype(FD + f'poppins-latin-{wt}-normal.woff', sz)

BLUE = (35, 61, 255); BLUE_L = (135, 148, 255); INK = (10, 10, 10); WHITE = (255, 255, 255)
FX, FY, FW, FH = 48, 484, 984, 869     # cornice del sito
SAFE_L, SAFE_R = 64, 920               # margini di sicurezza per i testi
OUT = '..'                              # out/<slug>/

# ---------- sfondo + ombra ----------
bg = Image.new('RGB', (W, H), INK)
glow = Image.new('RGB', (W, H), INK)
g = Image.new('L', (W, H), 0)
ImageDraw.Draw(g).ellipse((90, 420, 990, 1400), fill=95)
g = g.filter(ImageFilter.GaussianBlur(170))
bg = Image.composite(Image.new('RGB', (W, H), BLUE), bg, g)
sh = Image.new('L', (W, H), 0)
ImageDraw.Draw(sh).rounded_rectangle((FX + 6, FY + 26, FX + FW - 6, FY + FH + 34), 36, fill=190)
sh = sh.filter(ImageFilter.GaussianBlur(34))
bg = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), bg, sh)
bg.save('bg.png')

mask = Image.new('L', (FW, FH), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, FW - 1, FH - 1), 28, fill=255)
mask.save('mask.png')
border = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(border).rounded_rectangle((FX, FY, FX + FW - 1, FY + FH - 1), 28, outline=(255, 255, 255, 60), width=2)
border.save('border.png')

# ---------- helpers testo ----------
def layer(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))
def tw(txt, font): return font.getlength(txt)
def check(txt, font, x):
    assert x + tw(txt, font) <= SAFE_R + 1, f'testo fuori safe zone: {txt!r} {x + tw(txt, font):.0f}'

def hook(lines, y0, size, colors):
    im = layer(); d = ImageDraw.Draw(im); font = F(700, size)
    y = y0
    for line, col in zip(lines, colors):
        check(line, font, SAFE_L)
        d.text((SAFE_L, y), line, font=font, fill=col)
        y += int(size * 1.12)
    return im

hookA = hook(['Come spieghi', 'una tecnologia?'], 262, 84, [WHITE, WHITE]); hookA.save('hookA.png')
hookB = hook(['Con il sito', 'giusto.'], 262, 84, [WHITE, BLUE_L]); hookB.save('hookB.png')

# etichetta fissa in alto durante il tour
tag = layer(); d = ImageDraw.Draw(tag)
f1, f2 = F(600, 40), F(500, 34)
d.text((SAFE_L, 306), 'MAGFACE', font=f1, fill=WHITE)
d.text((SAFE_L, 354), 'Sito web per pavimenti e rivestimenti', font=f2, fill=(190, 196, 230))
check('Sito web per pavimenti e rivestimenti', f2, SAFE_L)
d.rounded_rectangle((SAFE_L, 408, SAFE_L + 120, 414), 3, fill=BLUE_L)
tag.save('tag.png')

# callout sotto la cornice
def pill(txt, name):
    im = layer(); d = ImageDraw.Draw(im); f = F(600, 50)
    w = int(tw(txt, f)) + 88; h = 84
    x = (W - w) // 2; y = 1376
    assert x >= SAFE_L and x + w <= SAFE_R + 80, (txt, x, x + w)
    d.rounded_rectangle((x, y, x + w, y + h), 42, fill=BLUE)
    d.text((x + 44, y + 11), txt, font=f, fill=WHITE)
    im.save(name)
CALL = ['Nuovo standard di posa', 'Prestazioni e compatibilità', 'Applicazioni']
for i, c in enumerate(CALL): pill(c, f'pill{i+1}.png')

# end card
ec = Image.new('RGB', (W, H), INK)
gl = Image.new('L', (W, H), 0); ImageDraw.Draw(gl).ellipse((-200, 1150, 1280, 2300), fill=120)
gl = gl.filter(ImageFilter.GaussianBlur(160))
ec = Image.composite(Image.new('RGB', (W, H), BLUE), ec, gl)
d = ImageDraw.Draw(ec)
fk, fb, fm, fp, fs = F(600, 34), F(700, 112), F(600, 64), F(700, 84), F(500, 44)
d.text((SAFE_L, 470), 'SITO WEB REALIZZATO DA', font=fk, fill=BLUE_L)
d.text((SAFE_L, 520), 'Propaganda', font=fb, fill=WHITE); check('Propaganda', fb, SAFE_L)
d.text((SAFE_L, 640), 'Adv', font=fb, fill=WHITE)
d.rounded_rectangle((SAFE_L, 790, SAFE_L + 120, 796), 3, fill=BLUE_L)
for i, l in enumerate(['Vuoi l’anteprima', 'del tuo nuovo sito?']):
    check(l, fm, SAFE_L); d.text((SAFE_L, 850 + i * 80), l, font=fm, fill=WHITE)
pw = int(tw('Scrivi SITO', fp)) + 96
d.rounded_rectangle((SAFE_L, 1080, SAFE_L + pw, 1080 + 128), 64, fill=WHITE)
d.text((SAFE_L + 48, 1080 + 16), 'Scrivi SITO', font=fp, fill=BLUE)
check('@propagandaadv____', fs, SAFE_L)
d.text((SAFE_L, 1290), '@propagandaadv____', font=fs, fill=(190, 196, 230))
ec.save('endcard.png')

# ---------- ffmpeg ----------
def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2500:]); raise SystemExit(1)

def ov(label_in, idx, a, b, y_slide=0, name='o', fi=0.25):
    """sovrappone l'input idx con fade in/out ed eventuale ingresso dal basso; restituisce (filtro, etichetta_uscita)."""
    fin = f"fade=t=in:st={a}:d={fi}:alpha=1," if fi > 0 else ""
    f = (f"[{idx}:v]format=rgba,{fin}fade=t=out:st={b-0.25}:d=0.25:alpha=1[{name}f];"
         f"[{label_in}][{name}f]overlay=x=0:y='{y_slide}*pow(1-min(1,max(0,(t-{a})/0.35)),3)':eof_action=pass:format=auto[{name}]")
    return f, name

base = ("[1:v]scale=984:869:flags=lanczos,format=rgba,tpad=stop_mode=clone:stop_duration=2[s];"
        "[2:v]scale=984:869,format=gray[m];[s][m]alphamerge[sr];"
        f"[0:v][sr]overlay={FX}:{FY}:eof_action=pass[b1];[b1][3:v]overlay=0:0[b2]")

def inputs(extra):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-loop', '1', '-t', '18', '-i', 'bg.png', '-i', 'site_raw.mp4',
           '-loop', '1', '-framerate', '30', '-t', '18', '-i', 'mask.png', '-loop', '1', '-framerate', '30', '-t', '18', '-i', 'border.png']
    for f in extra: cmd += ['-loop', '1', '-framerate', '30', '-t', '18', '-i', f]
    return cmd

# versione con testi: hook 0–2 / 2–4, tag 4–16, callout su battute (4.5, 8.5, 12.5), end card 16–18
extra = ['hookA.png', 'hookB.png', 'tag.png', 'pill1.png', 'pill2.png', 'pill3.png', 'endcard.png']
chain = base; last = 'b2'
for i, (a, b, ys) in enumerate([(0.0, 2.0, 0), (2.0, 4.0, 26), (4.0, 16.0, 0), (4.5, 7.75, 34), (8.5, 11.75, 34), (12.5, 15.75, 34)]):
    f, last = ov(last, 4 + i, a, b, ys, name=f'o{i}', fi=(0 if i == 0 else 0.25)); chain += ';' + f
chain += f";[10:v]format=rgba,fade=t=in:st=16:d=0.08:alpha=1[ecf];[{last}][ecf]overlay=0:0:eof_action=pass:format=auto,format=yuv420p[v]"
run(inputs(extra) + ['-filter_complex', chain, '-map', '[v]', '-t', '18', '-r', '30', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17',
                     '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', f'{OUT}/video_9x16.mp4'])
# versione clean: solo sito in cornice, senza testi né end card
run(inputs([]) + ['-filter_complex', base + ';[b2]format=yuv420p[v]', '-map', '[v]', '-t', '16', '-r', '30', '-c:v', 'libx264', '-preset', 'slow',
                  '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', f'{OUT}/video_9x16_clean.mp4'])

# ---------- cover ----------
run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.6', '-i', 'site_raw.mp4', '-frames:v', '1', '-vf', 'scale=984:869:flags=lanczos', 'hero_still.png'])
cv = Image.open('bg.png').convert('RGB')
# sposta cornice e glow per la cover: ridisegna ombra/glow a y=700
cv = Image.new('RGB', (W, H), INK)
g2 = Image.new('L', (W, H), 0); ImageDraw.Draw(g2).ellipse((90, 650, 990, 1650), fill=95); g2 = g2.filter(ImageFilter.GaussianBlur(170))
cv = Image.composite(Image.new('RGB', (W, H), BLUE), cv, g2)
CY = 700
s2 = Image.new('L', (W, H), 0); ImageDraw.Draw(s2).rounded_rectangle((FX + 6, CY + 26, FX + FW - 6, CY + FH + 34), 36, fill=190); s2 = s2.filter(ImageFilter.GaussianBlur(34))
cv = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), cv, s2)
hs = Image.open('hero_still.png').convert('RGB'); cv.paste(hs, (FX, CY), mask)
ImageDraw.Draw(cv).rounded_rectangle((FX, CY, FX + FW - 1, CY + FH - 1), 28, outline=(70, 74, 110), width=2)
dc = ImageDraw.Draw(cv); fc = F(700, 92); fa = F(700, 76)
for i, (t, col, ft) in enumerate([('Come spieghi', WHITE, fc), ('una tecnologia?', WHITE, fc), ('Con il sito giusto.', BLUE_L, fa)]):
    check(t, ft, SAFE_L); dc.text((SAFE_L, 318 + i * 104 + (6 if i == 2 else 0)), t, font=ft, fill=col)
cv.save(f'{OUT}/cover.jpg', quality=93)
cv.crop((0, 285, 1080, 1635)).save(f'{OUT}/cover_grid.jpg', quality=93)
print('ok')
